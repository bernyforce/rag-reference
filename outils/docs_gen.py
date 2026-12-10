#!/usr/bin/env python3
"""Génère la documentation (docs/modules, docs/phases, docs/index, docs/rapport-final) en .md et .html (5 thèmes).
Les chiffres sont recopiés des verdicts 00-DIRECTION/phase-*-verdict.md. Usage : python outils/docs_gen.py"""
import html
import re
from pathlib import Path

R = Path(__file__).resolve().parent.parent
D = R / "docs"

THEMES = [("win98", "98"), ("winxp", "XP"), ("macos", "Mac"), ("linuxmint", "Mint"), ("void", "Void")]
CSS = """
:root,[data-theme=macos]{--bg:#f5f5f7;--fg:#1d1d1f;--card:#fff;--ac:#0058b8;--bd:#d2d2d7;--f:-apple-system,sans-serif;--lk:#0058b8}
[data-theme=win98]{--bg:#008080;--fg:#000;--card:#c0c0c0;--ac:#000080;--bd:#808080;--f:Tahoma,Arial,sans-serif;--lk:#ffffff}
[data-theme=winxp]{--bg:#3a6ea5;--fg:#000;--card:#ece9d8;--ac:#0b58d0;--bd:#7a96df;--f:Tahoma,Verdana,sans-serif;--lk:#ffffff}
[data-theme=linuxmint]{--bg:#e8e8e8;--fg:#2e3436;--card:#fafafa;--ac:#2f6b2f;--bd:#c4c4c4;--f:Ubuntu,sans-serif;--lk:#1d5c1d}
[data-theme=void]{--bg:#0d1117;--fg:#e6edf3;--card:#161b22;--ac:#58a6ff;--bd:#30363d;--f:system-ui,sans-serif;--lk:#79b8ff}
body{background:var(--bg);color:var(--fg);font-family:var(--f);margin:0;padding:1rem;line-height:1.55}
a{color:var(--lk)}main{max-width:62rem;margin:auto}
article{background:var(--card);border:1px solid var(--bd);padding:1rem 1.4rem;margin:.8rem 0;color:var(--fg)}
article a{color:var(--ac)}
pre{background:rgba(127,127,127,.15);padding:.6rem;overflow:auto}code{font-family:ui-monospace,Menlo,monospace}
table{border-collapse:collapse;width:100%;display:block;overflow-x:auto}td,th{border:1px solid var(--bd);padding:.3rem .5rem;text-align:left;vertical-align:top}
.theme-selector{display:flex;gap:.4rem;flex-wrap:wrap}.theme-selector button{font:inherit;padding:.3rem .7rem;cursor:pointer}
.theme-selector button.on{outline:2px solid var(--ac)}
"""
JS = """(function(){var t='macos';try{t=localStorage.getItem('odtheme')||'macos'}catch(e){}
document.documentElement.setAttribute('data-theme',t);
window.setTheme=function(n){document.documentElement.setAttribute('data-theme',n);try{localStorage.setItem('odtheme',n)}catch(e){}
document.querySelectorAll('.theme-selector button').forEach(function(b){b.classList.toggle('on',b.dataset.t===n)})};
document.addEventListener('DOMContentLoaded',function(){setTheme(document.documentElement.getAttribute('data-theme'))});})();"""


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    def lien(m):
        cible = re.sub(r"\.md($|#)", r".html\1", m.group(2))
        return '<a href="' + cible + '">' + m.group(1) + "</a>"
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lien, t)


def md2html(md):
    out, lst, tab, code = [], False, [], None
    def fin():
        nonlocal lst, tab
        if lst:
            out.append("</ul>"); lst = False
        if tab:
            rows = [r for r in tab if not re.match(r"^\|[\s:|-]+\|$", r)]
            h = "".join(f"<th>{inline(c.strip())}</th>" for c in rows[0].strip("|").split("|"))
            b = "".join("<tr>" + "".join(f"<td>{inline(c.strip())}</td>" for c in r.strip("|").split("|")) + "</tr>" for r in rows[1:])
            out.append(f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"); tab = []
    for l in md.splitlines():
        if l.startswith("```"):
            if code is None:
                fin(); code = []
            else:
                out.append("<pre><code>" + html.escape("\n".join(code)) + "</code></pre>"); code = None
            continue
        if code is not None:
            code.append(l); continue
        if l.startswith("|"):
            if lst:
                fin()
            tab.append(l); continue
        fin()
        m = re.match(r"^(#{1,4}) (.*)", l)
        if m:
            out.append(f"<h{len(m.group(1))}>{inline(m.group(2))}</h{len(m.group(1))}>")
        elif re.match(r"^(- |\d+\. )", l):
            if not lst:
                out.append("<ul>"); lst = True
            out.append("<li>" + inline(re.sub(r"^(- |\d+\. )", "", l)) + "</li>")
        elif l.strip():
            out.append(f"<p>{inline(l)}</p>")
    fin()
    return "\n".join(out)


def ecrire(chemin, titre, md, ecrire_md=True):
    chemin.parent.mkdir(parents=True, exist_ok=True)
    if ecrire_md:
        chemin.write_text(md.strip() + "\n", encoding="utf-8")
    th = "".join(f'<button data-t="{k}" onclick="setTheme(\'{k}\')">{v}</button>' for k, v in THEMES)
    page = (f'<!doctype html><html lang="fr" data-theme="macos"><head><meta charset="utf-8"><title>{html.escape(titre)}</title>'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}</style><script>{JS}</script></head>'
            f'<body id="top"><main><div class="theme-selector">{th}</div><article>{md2html(md)}</article>'
            f'<p><a href="#top">Retour en haut</a></p></main></body></html>')
    chemin.with_suffix(".html").write_text(page, encoding="utf-8")


# ---------------- modules ----------------
INSTALL = "Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo."
CPU = "Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`."
SANS_MODELE = "Sans objet : ce module n'appelle aucun modèle."
UNE_LIGNE = "Dans `modeles.yaml`, changer la ligne `modele:` du bloc `{role}` (et `base_url:` si le fournisseur change). Exemple : `modele: Qwen3.8-27B-UD-Q4_K_M`."
EXISTANTS = ("interface",)
MODULES = {
    "config": ("Lit `config.yaml`, `modeles.yaml`, `dossiers.yaml` et tient le journal `data/journal.jsonl`.", "`from rag import config; config.modeles()`",
               "Sortie : dictionnaires de réglages. Variables relues à chaque appel : `RAG_RACINE`, `RAG_DATA`, `RAG_CONFIG`, `RAG_MODELES`, `RAG_DOSSIERS`.", SANS_MODELE),
    "contrats": ("Valide un objet selon `contrats/contrats.json`.", "`contrats.valider('passage', objet)`",
                 "Entrée : nom de contrat et objet. Sortie : l'objet, ou `ValueError`. Contrats : fichier, vision, unite, passage, resultat, reponse.", SANS_MODELE),
    "client": ("Client unique compatible OpenAI pour les rôles reponse, embeddings, vision. 3 essais, attente 1 s puis 2 s.", "`client.chat('reponse', messages)`, `client.embeddings('embeddings', textes)`",
               "Entrée : rôle et messages ou textes. Sortie : texte ou liste de vecteurs. Le fournisseur vient du bloc du rôle dans `modeles.yaml`.", "Toutes les lignes de `modeles.yaml` passent par lui. " + UNE_LIGNE.format(role="reponse")),
    "ingestion": ("Parcourt un dossier et calcule le SHA-256 de chaque fichier.", "`./rag.sh connect <dossier>`",
                  "Sortie : contrat `fichier` {collection, chemin, relatif, sha256, taille, statut}.", SANS_MODELE),
    "vision": ("Image vers texte : tesseract d'abord, puis un modèle de vision si `actif: true`.", "Activé par le bloc `vision` de `modeles.yaml`",
               "Sortie : contrat `vision` {texte, description, modele}.", UNE_LIGNE.format(role="vision")),
    "extraction": ("Fichier vers unités de texte. Une page PDF sans texte est rendue par `pdftoppm` puis passe par la vision.", "Appelé par `./rag.sh update`",
                   "Sortie : liste de contrat `unite` {relatif, page, type, texte}.", "Utilise le rôle vision : " + UNE_LIGNE.format(role="vision")),
    "decoupage": ("Découpe les unités en passages (1200 caractères, chevauchement 200) avec l'en-tête `[relatif, page N]`.", "Appelé par `./rag.sh update` ; réglages `decoupage_taille` et `decoupage_chevauchement` de `config.yaml`",
                  "Sortie : liste de contrat `passage` {id, relatif, page, type, texte}.", SANS_MODELE),
    "index": ("Une base SQLite par collection : fichiers, passages (vecteur float32 normalisé), FTS5, meta (modèle et dimension).", "`./rag.sh update [--full]`",
              "Entrée : fichier, passages, vecteurs. Sortie : lignes SQLite. Un changement de modèle d'embeddings impose `update --full` (code 2 sinon).", "Rôle embeddings : " + UNE_LIGNE.format(role="embeddings")),
    "recherche": ("Recherche hybride : cosinus (top 30) et BM25 FTS5 (top 30), fusion RRF (k=60), sur toutes les collections.", "`./rag.sh search \"question\" --json`",
                  "Sortie : liste de contrat `resultat` (score RRF, cosinus).", "Rôle embeddings : " + UNE_LIGNE.format(role="embeddings")),
    "reclassement": ("Réordonne les meilleurs candidats avec un reranker. Inactif par défaut (mesure de la phase 4 : sans gain).", "Bloc `reranker` de `modeles.yaml`, `actif: true`",
                     "Entrée : question et résultats. Sortie : résultats réordonnés.", UNE_LIGNE.format(role="reranker")),
    "reponse": ("Réponse citée `[n]`, ou refus `Non couvert par les documents indexés.` si le cosinus max est sous `seuil_refus` (0,45).", "`./rag.sh ask \"question\" --json`",
                "Sortie : contrat `reponse` {texte, refus, sources}.", UNE_LIGNE.format(role="reponse")),
    "cockpit": ("Interface web locale (`127.0.0.1:8765`) : onglet Question, onglet Modèles (état, mémoire, charger, décharger, redémarrer, bascule, requête « actif le »), 5 thèmes.", "`./rag.sh serve`",
                "Journal `data/journal-modeles.jsonl` en ajout seul ; sauvegarde `.backups/` avant toute bascule.", "Onglet Modèles, champ « nouveau modèle » puis Basculer, ou : " + UNE_LIGNE.format(role="reponse")),
    "cli": ("Point d'entrée : `connect`, `disconnect`, `update [--full] [--collection X]`, `status`, `ask`, `search`, `serve`, `export`, `import [--remap A=B]`.", "`./rag.sh <commande>`",
            "Sortie JSON sur stdout. Codes : 0 succès, 1 erreur, 2 `update` refusé (modèle d'embeddings changé, relancer avec `--full`).", "Voir les modules reponse, embeddings (index) et vision."),
}


def doc_module(nom, d):
    but, usage, contrat, modele = d
    return f"""# Module `{nom}`

[Index](../index.md) | Code : `rag/{nom}.py`

## But
{but}

## Installation
{INSTALL}

## Usage
{usage}

## Contrat
{contrat}

## Commande CPU seul
{CPU}

## Changer de modèle en une ligne
{modele}
"""


# ---------------- phases ----------------
PHASES = [
    ("0", "Cadrage", "Cadrer : inventaire du corpus, comparaison de 2 modèles de vision sur 20 pages, sources, jeu d'or, décision sur le skill.",
     ["Inventaire : 28276 fichiers = `find` ; 40 pris en charge, 28207 dossier_code, 19 extension, 10 cache.",
      "Vision sur 20 pages : tesseract 0,9699, qwen 0,9989.", "Jeu d'or : 33 lignes (23 texte, 5 image, 5 hors corpus). 8 sources."],
     "preuves/phase-0/", "PASS", "phase-0-verdict.md"),
    ("1", "Construction", "Construire les modules, `modeles.yaml`, le client unique, la CLI et les tests.",
     ["14 tests, code 0.", "13 modules, imports autorisés.", "gitleaks : 0 fuite."], "preuves/phase-1/", "PASS", "phase-1-verdict.md"),
    ("2", "Plug and play", "Brancher le sous-ensemble réel et vérifier connect, update, disconnect.",
     ["Couverture : écart 0 (A61 36/36, A62 4/4).", "`update` : traites=0 pour A61 et A62.", "Disconnect sur copie : A61 137 passages puis supprimée, A62 111 inchangé."],
     "preuves/phase-2/", "PASS", "phase-2-verdict.md"),
    ("3", "Choix des modèles en CPU seul", "Choisir les modèles légers sur le jeu d'or, en CPU seul.",
     ["Embeddings : bge-m3 rappel@6 0,9286 contre Qwen3-Embedding-0.6B 0,8571.",
      "Réponse 4B : fidélité 22/28=0,7857, citations 21/28=0,75, refus 5/5=1,0.",
      "Réponse 35B : fidélité 27/28=0,9643, citations 24/28=0,8571, refus 5/5=1,0.",
      "Écart : seuil citations 0,95 non atteint (0,8571), accepté par le mandat. Or trop strict sur Q11 et Q12.", "16 tests OK."],
     "preuves/phase-3/", "PARTIEL (le fichier de verdict écrit : PASS avec écarts ; citations 0,8571 < 0,95)", "phase-3-verdict.md"),
    ("3b", "Cockpit", "Interface web locale avec onglet Modèles.",
     ["4 tests du cockpit et suite de 25 tests, code 0.", "5 routes en 200, bind 127.0.0.1, 5 thèmes appliqués.", "Bascule sur copie : sauvegarde créée, journal ajouté, vrai `modeles.yaml` inchangé."],
     "preuves/phase-3b/", "PASS", "phase-3b-verdict.md"),
    ("4", "Indexation Aut. 2026 et mesure", "Indexer et mesurer contre les seuils fidélité 0,90, citations 0,95, refus 0,90.",
     ["Fidélité 0,9643 (hors : Q28), citations 0,8929 (Q11, Q12, Q28), refus 1,0.", "Seuils : fidélité PASS, refus PASS, citations FAIL.",
      "Démo de 10 questions, dont Q24 avec source image : confirmée.", "Journal des décisions : ÉCHEC du vérificateur (T1, T2, T3 sans 2 sources).", "21 tests OK."],
     "preuves/phase-4/", "PARTIEL (citations 0,8929 < 0,95)", "phase-4-verdict.md"),
    ("4b", "Essai vision sur toutes les images (T4)", "Mesurer l'effet de `vision_toujours`.",
     ["Avant : fidélité 0,9643, citations 0,8929, refus 1,0.", "Après T4 : 0,8214 / 0,8214 / 1,0.", "T4 rejetée, index et config restaurés. Pas de verdict du vérificateur dans le dépôt (rapport de l'exécutant seulement)."],
     "preuves/phase-4b/", "T4 rejetée (rapport exécutant, `phase-4b-report.md`)", "phase-4b-report.md"),
    ("5", "Rejouable et documenté", "Rendre le dépôt rejouable (export, import, installation, rejeu) et documenter.",
     ["Verdict de la 3e tentative (5d) : D1 PASS (2 passages, code 0, lien interface dans index.md et index.html), D2 PASS (md5 interface.md identique avant et après), D3 PASS avec réserve (unittest code 0 mais 0 test découvert), V4 PASS, V5 PASS.",
      "Export puis import avec `--remap` : `preuves/phase-5/migration.json`.", "Installation propre : `preuves/phase-5/install.txt`.", "gitleaks : `preuves/phase-5/gitleaks.txt`.",
      "Contraste du lien Retour en haut : `preuves/phase-5/contraste.json`.", "Vérifications du vérificateur : `preuves/phase-5/verif3/`."],
     "preuves/phase-5/", "PASS (3e tentative, réserve D3)", "phase-5d-verdict.md"),
    ("6", "Vidéo explicative", "8 scènes, 8 à 12 minutes, sous-titres .srt.",
     ["Verdict de la 3e tentative (6c) : PASS, H1 à H5, I6, I7 remesurés. Réserve : H2 contrôlé à l'oeil (tableau du script l.135-140, cues 131-136 du .srt).",
      "Vidéo muette 1920x1080, durée 600,818 s, 9 chapitres, 136 cues sous-titres, 0 chevauchement (H3, H4).",
      "Vidéo : `docs/video/sortie/rag-reference.mp4` (hors dépôt, régénérable par `docs/video/fabriquer.sh`). Sous-titres : `docs/video/sous-titres.srt`.",
      "Mesures : `preuves/phase-6/verif3/mesures.txt`."],
     "preuves/phase-6/", "PASS (3e tentative)", "phase-6c-verdict.md"),
    ("7", "Rejeu à froid", "Session neuve sur clone propre, même verdict.",
     ["Phase 7 : PARTIEL. K1 PASS (install.sh code 0), K2 PARTIEL (`rejouer.sh tout` code 1, phase 2 FAIL au 1er passage), K3 PASS (25 tests avec .venv/bin/python), K4 PARTIEL (memoire-avant.json avec 2 modèles seulement : LFM3-1.7B, Qwen3.8-27B).",
      "Phase 7b : PASS. N1 (phases 0, 1, 2, 3b, 5 PASS ; 3 et 4 PARTIEL ; code 1 attendu), N2, N3, N4 (8 modèles port 8000, 4 port 11434), N5.",
      "Réserve ouverte : la mémoire avant n'est complète que pour 2 modèles.",
      "Preuves : `preuves/phase-7/verif/`, `preuves/phase-7/verif2/`."],
     "preuves/phase-7/", "PARTIEL puis PASS en 7b ; mémoire avant incomplète (2 modèles)", "phase-7-verdict.md et phase-7b-verdict.md"),
]


def doc_phase(p):
    n, titre, but, faits, preuve, verdict, vf = p
    lst = "\n".join(f"- {f}" for f in faits)
    return f"""# Phase {n} : {titre}

[Index](../index.md)

## But
{but}

## Fait et métriques réelles
{lst}

## Preuve
Dossier : `{preuve}`

## Verdict officiel
{verdict}. Source : `00-DIRECTION/{vf}`.
"""


def demo():
    t = (R / "preuves/phase-4/demo.md").read_text(encoding="utf-8")
    return re.sub(r"^# .*\n", "", t).replace("\n## ", "\n### ").lstrip().replace("## ", "### ", 1)


def main():
    for nom, d in MODULES.items():
        md = doc_module(nom, d)
        if nom == "index":
            md += "\nInterface web : [interface](interface.md).\n"
        ecrire(D / "modules" / f"{nom}.md", f"Module {nom}", md)
    for nom in EXISTANTS:  # page écrite à la main : le .md n'est jamais écrasé, seul le .html est régénéré
        ecrire(D / "modules" / f"{nom}.md", f"Module {nom}", (D / "modules" / f"{nom}.md").read_text(encoding="utf-8"), ecrire_md=False)
    for p in PHASES:
        ecrire(D / "phases" / f"phase-{p[0]}.md", f"Phase {p[0]}", doc_phase(p))
    idx = ["# Documentation du RAG de référence", "", "Point d'entrée : [rapport final](rapport-final.md). Rejeu pas à pas : `REJOUER.md` à la racine.", "", "## Modules"]
    idx += [f"- [{n}](modules/{n}.md)" for n in [*MODULES, *EXISTANTS]]
    idx += ["", "## Phases"] + [f"- [Phase {p[0]} : {p[1]}](phases/phase-{p[0]}.md)" for p in PHASES]
    idx += ["", "## Autres", "- [Carte des fichiers](carte-des-fichiers.md)", "- [Présentation par phase](presentation.md)", "- [Décision sur le skill](decision-skill.md)", "- [Sources](sources.md)"]
    ecrire(D / "index.md", "Documentation RAG", "\n".join(idx))
    rf = ["# Rapport final", "", "[Index](index.md)", "", "Chiffres recopiés des verdicts du vérificateur, sans arrondi. Phases 3 et 4 : PARTIEL (citations sous 0,95). Phase 7 : PARTIEL puis PASS en 7b, mémoire avant incomplète. Les autres phases sont PASS. Fichiers de verdict dans `00-DIRECTION/`.", ""]
    for p in PHASES:
        rf += [f"## Phase {p[0]} : {p[1]}", f"Verdict : {p[5]}.", ""] + [f"- {f}" for f in p[3]] + [f"- Preuve : `{p[4]}` ([détail](phases/phase-{p[0]}.md))", ""]
    rf += ["## Bascule vers gemma-4-26B (choix de Bernard)", "Verdict : PASS (B1, B2, B3, B5) ; seuil citations non atteint (B4).", "",
           "- Rôle réponse : gemma-4-26B-A4B-heretic-Q4_K_M sur 127.0.0.1:8000, ligne « bascule » dans `data/journal-modeles.jsonl`.",
           "- top_k 6 : fidélité 0,8929, citations 0,9286, refus 1,0, 2,58 s par question, RAM max 16,57 Go.",
           "- Essai unique top_k 12 (sources : Anthropic « Contextual Retrieval » 2024-09-19, Liu et al. arXiv:2307.03172) : fidélité 0,9286, citations 0,9286, refus 1,0, 4,77 s par question. Retenu.",
           "- Citations sous 0,95 : Q11 et Q12 citent la bonne leçon à la mauvaise page.",
           "- Preuve : `preuves/bascule-gemma/metriques.md`, verdict `00-DIRECTION/bascule-gemma-verdict.md`.", ""]
    rf += ["## Explicabilité (lot 8)", "Exigences ajoutées au cahier des charges (`00-DIRECTION/plan.md`) :", "",
           "- E1 Carte des fichiers avec rôle et importance : [carte des fichiers](carte-des-fichiers.md).",
           "- E2 Code déterminant par phase, avec chemin:ligne et explication : section « Code déterminant » de chaque page de phase.",
           "- E3 Capture réelle de chaque étape décisive : `preuves/captures/index.json` (cockpit, onglet Modèles, actif le, bascule, commandes).",
           "- E4 Carnet Colab rejouable, GPU par défaut, installation comme sur une machine cible : `notebooks/rag-reference.ipynb`, preuve `preuves/colab/`.",
           "- E5 README avec badge Colab : `README.md` à la racine.",
           "- E6 Vidéo vérifiée par Gemini 4 Néon : `preuves/video/verif-gemini.md`.",
           "- Présentation, une diapositive par phase avec capture : [présentation](presentation.md).", ""]
    rf += ["## Démo de 10 questions (phase 4)", "Réponses et sources de `preuves/phase-4/demo.md` (page, fichier, type de source). Vidéo : [rag-reference.mp4](video/sortie/rag-reference.mp4).", "", demo()]
    ecrire(D / "rapport-final.md", "Rapport final", "\n".join(rf))
    for nom in ("decision-skill", "sources"):  # fichiers existants : seule la version HTML est ajoutée
        ecrire(D / f"{nom}.md", nom, (D / f"{nom}.md").read_text(encoding="utf-8"), ecrire_md=False)
    print("docs générés")


if __name__ == "__main__":
    main()
