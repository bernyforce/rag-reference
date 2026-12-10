# Phase 1 : mandat de l'exécutant (construction des modules)

Planificateur : Claude Opus 5.5. Lis `00-DIRECTION/plan.md`. Rapport : `00-DIRECTION/phase-1-report.md`. Preuves : `preuves/phase-1/`. Signe début et fin avec agent-sign.py (`--role executant`).
Dépôt : `/Users/bf/orca/workspaces/rag-reference/marron`. Code minimal : bibliothèque standard + pypdf, python-docx, python-pptx, numpy, PyYAML. Rien d'autre. Python du `.venv` du dépôt.

## Architecture imposée (un fichier = un module, échanges par dictionnaires validés par `contrats/contrats.json`)
```
rag/config.py      lit config.yaml (réglages), modeles.yaml (modèles), dossiers.yaml (dossiers branchés)
rag/contrats.py    valider(nom, objet) selon contrats/contrats.json
rag/client.py      UN SEUL client compatible OpenAI pour tous les rôles : chat(role, messages, **opts) et embeddings(role, textes)
rag/ingestion.py   parcourt un dossier -> enregistrements « fichier » (statut + sha256)
rag/vision.py      image -> {texte, description, modele} : tesseract d'abord (CPU), modèle de vision seulement si activé
rag/extraction.py  fichier -> unités {relatif, page, type, texte} ; pages PDF sans texte rendues par pdftoppm puis vision
rag/decoupage.py   unités -> passages {id, relatif, page, type, texte}
rag/index.py       une base SQLite par collection : fichiers, passages (+ vecteur), FTS5, meta (modèle et dimension d'embeddings)
rag/recherche.py   hybride cosinus + BM25 (FTS5), fusion RRF (k=60), toutes collections
rag/reponse.py     réponse citée [n] ou refus « Non couvert par les documents indexés. »
rag/interface.py   petite page web locale (http.server, 127.0.0.1:8765) : question -> réponse + sources (fichier, page)
rag/cli.py         commandes : connect, disconnect, update [--full], status, ask, search, serve, export, import
rag (script bash à la racine) lance `python -m rag.cli` avec le .venv
```

## Fichiers de réglage
- `modeles.yaml` : un bloc par rôle `reponse`, `embeddings`, `vision`. Champs : `fournisseur`, `base_url` (racine `/v1`), `modele`, `cle_env` (NOM de la variable d'environnement qui porte la clé, jamais la clé ; vide pour le local), `actif` (pour vision). Valeurs locales de départ : reponse = `http://127.0.0.1:8000/v1`, `Qwen4-35B-A3B-UD-Q4_K_M` ; embeddings = `http://127.0.0.1:11434/v1`, `bge-m3` ; vision = `http://127.0.0.1:8000/v1`, `Qwen4-35B-A3B-UD-Q4_K_M`, `actif: true`. Changer de fournisseur = changer ce bloc, aucune autre ligne.
- `config.yaml` : extensions, dossiers exclus (même liste que la phase 0), taille max 50 Mo, découpe 1200 caractères chevauchement 200, top_k 6, seuil_refus (cosinus max) 0.45, pdf_page_min_caracteres 40, tesseract_langues `fra+eng`, vision_si_ocr_moins_de 40 caractères.
- `dossiers.yaml` : `dossiers: [ {chemin, collection} ]`. Seul `rag connect`/`rag disconnect` l'écrit.

## Comportements exigés
1. `rag connect <dossier>` : ajoute le dossier à dossiers.yaml (nom de collection stable = nom du dossier nettoyé + 8 caractères du SHA-256 du chemin absolu), ne l'indexe pas. Idempotent.
2. `rag update [--full] [--collection X]` : pour chaque dossier branché, parcourt, compare les SHA-256 à la table `fichiers`, ne repasse que les nouveaux ou changés (extraction + vision + découpage + embeddings), retire les disparus. `--full` vide la collection puis réindexe. Imprime une ligne JSON finale par collection : `{"collection","pris_en_charge","traites","inchanges","retires","illisibles","passages","exclus"}`. Les fichiers illisibles ou en échec sont listés dans `data/collections/<c>/illisibles.json`, jamais ignorés en silence.
3. `rag disconnect <dossier>` : retire de dossiers.yaml et supprime le dossier `data/collections/<c>/`. Les autres collections ne sont pas touchées.
4. Si `modeles.yaml` embeddings (modèle ou dimension) diffère de la meta d'une collection : avertissement clair sur stderr et `rag update` refuse sans `--full` (code 2).
5. `rag ask "<question>" [--json]` : recherche puis réponse ; affiche la réponse et les sources `fichier, page N`. `rag search` affiche les passages et scores.
6. `rag export <fichier.tar.gz>` : config.yaml, modeles.yaml, dossiers.yaml, data/collections, manifeste SHA-256. `rag import <fichier.tar.gz> [--remap ANCIEN=NOUVEAU]` : restaure et vérifie le manifeste ; `--remap` réécrit les chemins de dossiers.yaml.
7. Vision : tesseract (`tesseract <img> - -l fra+eng`) donne le texte ; si le bloc vision est `actif`, le modèle donne la description, et aussi le texte quand tesseract rend moins de `vision_si_ocr_moins_de` caractères. Unité texte : `[Texte lu dans l'image] ...\n[Description] ...`, type `image`. Échec du modèle : on garde l'OCR, on note l'erreur.
8. Robustesse : toute erreur par fichier est attrapée, journalisée (horodatage, fichier, erreur) dans `data/journal.jsonl`, et l'update continue. Réessai 3 fois avec attente croissante sur erreur réseau du client.

## Tests (`tests/`, unittest standard, AUCUN modèle réel requis)
- `tests/faux_serveur.py` : faux serveur compatible OpenAI (http.server, port libre) qui répond à `/v1/chat/completions` (texte fixe avec citation [1]) et `/v1/embeddings` (vecteur déterministe dérivé du hash du texte, dimension 8).
- `test_contrats.py` : chaque module rend des objets conformes ; un objet non conforme lève ValueError.
- `test_bascule_modeles.py` : pour chaque rôle, bascule entre deux blocs (faux serveur A et faux serveur B, URL et modèle différents) en ne changeant que le bloc ; vérifie que la requête arrive au bon serveur avec le bon modèle ; vérifie que changer de modèle d'embeddings fait refuser `update` sans `--full`.
- `test_plug_and_play.py` : dossier temporaire avec 3 fichiers .txt/.md : connect + update -> 3 traités ; 2e update -> `traites=0` ; modification d'un fichier -> 1 traité ; suppression -> 1 retiré ; deux dossiers branchés, disconnect de l'un -> 0 passage de ce dossier dans `rag search`, l'autre intact.
- `test_export_import.py` : export, import dans un autre RAG_DATA, mêmes résultats de recherche.
Utilise les variables d'environnement `RAG_DATA`, `RAG_MODELES`, `RAG_DOSSIERS` pour isoler les tests.

## Livrables annexes
- `requirements.txt` aux versions exactes installées, plus `requirements.lock` (`pip freeze` du .venv).
- `install.sh` : crée .venv, installe requirements.lock, vérifie tesseract et pdftoppm (sinon `brew install tesseract poppler`, sans sudo), `ollama pull bge-m3`, vérifie que chaque bloc de modeles.yaml répond, imprime PASS/FAIL. Aucun sudo.
- `README.md` dans `rag/` : rôle de chaque module, contrat d'entrée/sortie, exemple d'une ligne pour changer de modèle, commande CPU seul (llama-server `-ngl 0`, Ollama `num_gpu: 0`).

## Preuves (preuves/phase-1/)
- `tests.txt` : sortie de `.venv/bin/python -m unittest discover -s tests -v` et code de sortie (doit être 0).
- `arbre.txt` : `find rag tests contrats -type f | sort` et `wc -l` par fichier.

## Brouillons du planificateur (à reprendre, adapter, compléter ; tu en es responsable)
### rag/__init__.py
```python
"""RAG de référence local. Chaque module échange des dictionnaires conformes à contrats/contrats.json."""
```
### rag/config.py
```python
"""Lecture de config.yaml et dossiers.yaml (seuls fichiers de réglage)."""
import os
from pathlib import Path
import yaml

RACINE = Path(os.environ.get("RAG_RACINE", Path(__file__).resolve().parent.parent))
DATA = Path(os.environ.get("RAG_DATA", RACINE / "data"))
FICHIER_DOSSIERS = Path(os.environ.get("RAG_DOSSIERS", RACINE / "dossiers.yaml"))


def reglages():
    return yaml.safe_load((RACINE / "config.yaml").read_text(encoding="utf-8"))


def dossiers():
    d = yaml.safe_load(FICHIER_DOSSIERS.read_text(encoding="utf-8")) or {}
    return d.get("dossiers") or []


def ecrire_dossiers(liste):
    entete = "# Dossiers branchés au RAG. Modifiez avec : rag connect <dossier> / rag disconnect <dossier>\n"
    FICHIER_DOSSIERS.write_text(entete + yaml.safe_dump({"dossiers": liste}, allow_unicode=True, sort_keys=False), encoding="utf-8")


def nom_collection(chemin):
    """Nom stable d'une collection : nom du dossier + 8 caractères d'empreinte du chemin."""
    import hashlib, re
    p = str(Path(chemin).expanduser().resolve())
    base = re.sub(r"[^A-Za-z0-9_-]+", "_", Path(p).name).strip("_")[:40] or "dossier"
    return f"{base}-{hashlib.sha256(p.encode()).hexdigest()[:8]}"
```
### rag/contrats.py
```python
"""Validation des contrats JSON entre modules (contrats/contrats.json)."""
import json
from pathlib import Path

_SCHEMAS = json.loads((Path(__file__).resolve().parent.parent / "contrats" / "contrats.json").read_text())
_TYPES = {"str": str, "int": int, "float": (float, int), "bool": bool, "list": list}


def valider(nom, obj):
    """Lève ValueError si obj ne respecte pas le contrat nommé. Rend obj sinon."""
    for champ, t in _SCHEMAS[nom]["requis"].items():
        if champ not in obj:
            raise ValueError(f"contrat {nom}: champ manquant {champ}")
        if t == "int" and isinstance(obj[champ], bool) or not isinstance(obj[champ], _TYPES[t]):
            raise ValueError(f"contrat {nom}: {champ} doit être {t}")
    return obj
```
### rag/ingestion.py
```python
"""Module ingestion : parcourt un dossier et rend des enregistrements « fichier »."""
import hashlib
import os
from pathlib import Path
from .contrats import valider


def empreinte(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        for bloc in iter(lambda: f.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def parcourir(collection, dossier, reglages, avec_empreinte=True):
    """Rend tous les fichiers du dossier avec un statut : pris_en_charge, exclu_<raison>, illisible."""
    dossier = Path(dossier)
    exts = set(reglages["extensions"])
    exclus = set(reglages["dossiers_exclus"])
    tmax = reglages["taille_max_mo"] * 1024 * 1024
    for racine, sous, fichiers in os.walk(dossier):
        sous.sort()
        cache = [s for s in sous if s in exclus]
        for s in cache:  # dossiers de code tiers : comptés, jamais ouverts
            for r2, _, f2 in os.walk(Path(racine) / s):
                for f in f2:
                    p = Path(r2) / f
                    yield _rec(collection, dossier, p, "exclu_dossier_code", None)
        sous[:] = [s for s in sous if s not in exclus]
        for f in sorted(fichiers):
            p = Path(racine) / f
            ext = p.suffix.lower()
            if f.startswith(".") or f.startswith("~$"):
                yield _rec(collection, dossier, p, "exclu_cache", None)
            elif ext not in exts:
                yield _rec(collection, dossier, p, "exclu_extension", None)
            else:
                try:
                    taille = p.stat().st_size
                    if taille == 0:
                        yield _rec(collection, dossier, p, "illisible_vide", None)
                    elif taille > tmax:
                        yield _rec(collection, dossier, p, "exclu_taille", None)
                    else:
                        sha = empreinte(p) if avec_empreinte else ""
                        yield _rec(collection, dossier, p, "pris_en_charge", sha)
                except OSError as e:
                    yield _rec(collection, dossier, p, f"illisible_{type(e).__name__}", None)


def _rec(collection, dossier, p, statut, sha):
    try:
        taille = p.stat().st_size
    except OSError:
        taille = -1
    return valider("fichier", {"collection": collection, "chemin": str(p), "relatif": str(p.relative_to(dossier)),
                               "sha256": sha or "", "taille": taille, "statut": statut})
```

Brouillons non écrits (même logique attendue) : index.py (tables fichiers, passages avec vecteur float32 normalisé, FTS5 `unicode61 remove_diacritics 2`, retirer_fichier puis ajouter_fichier), recherche.py (cosinus top 30 + FTS5 bm25 top 30 sur mots de 3 lettres et plus, RRF), reponse.py (refus si cosinus max < seuil, sinon LLM temperature 0, `chat_template_kwargs.enable_thinking=false`, consigne « réponds seulement à partir des passages, cite [n] après chaque phrase, sinon écris exactement le refus »), decoupage.py (coupe sur fin de ligne ou espace, en-tête `[relatif, page N]` dans le texte du passage).

## Interdits
Aucune écriture dans le corpus Drive. Aucun commit. Aucun secret. Pas d'indexation du corpus réel dans cette phase (c'est la phase 2). STOP et rapport si blocage après 3 tentatives.
