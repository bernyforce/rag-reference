#!/usr/bin/env python3
"""Explicabilité : carte des fichiers, code déterminant par phase, et leurs contrôles.
Usage : python3 outils/explicabilite.py carte|code|verif-carte|verif-code|verif-liens|verif-exigences|verif-captures
Chaque verif-* imprime une ligne de verdict et sort en code 0 seulement si tout est conforme."""
import json
import re
import subprocess
import sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "outils"))
from docs_gen import ecrire  # noqa: E402

COMMIT = "e069b33"  # commit de départ du mandat explicabilité

# ---------------- L1 : carte des fichiers ----------------
ROLES = {
    ".gitignore": ("Liste ce que git ignore : .venv, data, corpus, sorties vidéo.", "Garde les données et les chemins personnels hors du dépôt."),
    "AGENTS.md": ("Consignes courtes pour tout agent qui reprend le projet.", "Fixe les rôles séparés et les interdits."),
    "README.md": ("Page d'accueil GitHub : badge Colab, schéma, démarrage en 3 commandes.", "C'est la porte d'entrée du débutant."),
    "REJOUER.md": ("Rejeu du projet pas à pas, phase par phase.", "Permet de refaire chaque mesure soi-même."),
    "config.yaml": ("Réglages généraux : extensions, découpage, top_k, seuil de refus.", "Un réglage ici change la qualité des réponses."),
    "modeles.yaml": ("Un bloc par rôle (réponse, embeddings, vision, reranker) : fournisseur, adresse, modèle.", "Changer de modèle, c'est changer une ligne ici."),
    "dossiers.example.yaml": ("Exemple de liste des dossiers branchés (le vrai fichier reste hors dépôt).", "Montre le format sans révéler de chemin personnel."),
    "contrats/contrats.json": ("Schémas JSON échangés entre modules (fichier, unite, passage, resultat, reponse).", "Chaque module vérifie ce qu'il reçoit et rend."),
    "install.sh": ("Installation en une commande, sans sudo : .venv, outils système, Ollama, sondes des modèles.", "Rend le projet installable sur une machine neuve."),
    "rag.sh": ("Lanceur de la CLI : ./rag.sh connect|update|ask|serve...", "Point d'entrée unique de l'utilisateur."),
    "rejouer.sh": ("Rejoue les preuves légères de chaque phase et compare au verdict officiel.", "Prouve que les chiffres se retrouvent."),
    "requirements.txt": ("Dépendances Python directes.", "Liste courte, bibliothèques standard d'abord."),
    "requirements.lock": ("Versions exactes des dépendances.", "Rend l'installation identique d'une machine à l'autre."),
    "rag/README.md": ("Commandes de démarrage des serveurs de modèles en CPU seul.", "Explique comment lancer les modèles locaux."),
    "rag/__init__.py": ("Déclare le paquet rag.", "Rappelle que tout passe par les contrats."),
    "rag/cli.py": ("Commandes connect, disconnect, update, status, ask, search, serve, export, import.", "Orchestre tous les modules."),
    "rag/client.py": ("Client unique compatible OpenAI, 3 essais réseau.", "Seul module qui parle au réseau : changer de fournisseur ne touche que modeles.yaml."),
    "rag/cockpit.py": ("Interface web locale : onglet Question et onglet Modèles (état, mémoire, charger, décharger, bascule, actif le).", "Permet de voir et de changer les modèles sans terminal."),
    "rag/config.py": ("Lit config.yaml, modeles.yaml, dossiers.yaml et tient le journal.", "Toutes les variables RAG_* passent par lui."),
    "rag/contrats.py": ("Valide un objet selon contrats/contrats.json.", "Arrête tôt une donnée mal formée."),
    "rag/decoupage.py": ("Découpe le texte en passages de 1200 caractères (chevauchement 200).", "La taille des passages règle ce que voit le modèle."),
    "rag/extraction.py": ("Lit PDF, Word, PowerPoint, texte et images en unités de texte.", "Sans extraction, rien n'est indexé."),
    "rag/index.py": ("Base SQLite par collection : passages, vecteurs, FTS5, meta.", "Stocke tout l'index, sans serveur."),
    "rag/ingestion.py": ("Parcourt un dossier et calcule le SHA-256 de chaque fichier.", "Le SHA-256 évite de retraiter un fichier inchangé."),
    "rag/interface.py": ("Ancien point d'entrée de l'interface, renvoie vers le cockpit.", "Garde la compatibilité."),
    "rag/recherche.py": ("Recherche hybride cosinus + BM25, fusion RRF.", "Trouve les bons passages : c'est le coeur du RAG."),
    "rag/reclassement.py": ("Reranker optionnel, inactif par défaut.", "Mesuré sans gain en phase 4."),
    "rag/reponse.py": ("Réponse citée [n] ou refus sous le seuil.", "Garantit des sources et le refus hors corpus."),
    "rag/static/htmx.min.js": ("Bibliothèque HTMX servie en local au cockpit.", "Le cockpit marche sans Internet."),
    "rag/vision.py": ("Image vers texte : tesseract, puis modèle de vision si actif.", "Rend les scans interrogeables."),
    "outils/capture_cockpit.py": ("Captures headless du cockpit et contraste du lien Retour en haut.", "Preuve visuelle de la phase 5."),
    "outils/captures.py": ("Captures réelles de chaque étape décisive (cockpit, modèles, commandes, carte).", "Preuve visuelle de l'explicabilité (E3)."),
    "outils/compare_vision.py": ("Compare tesseract et Qwen sur 20 pages PDF.", "A fondé le choix de la vision en phase 0."),
    "outils/demo.py": ("Pose 10 questions du jeu d'or et écrit la démo.", "Montre des réponses réelles avec leurs sources."),
    "outils/docs_gen.py": ("Génère docs/ en Markdown et HTML à 5 thèmes.", "Les chiffres viennent des verdicts, pas de la mémoire."),
    "outils/evaluer.py": ("Évalue fidélité, citations et refus sur le jeu d'or.", "Produit les métriques des verdicts."),
    "outils/explicabilite.py": ("Carte des fichiers, code déterminant par phase et contrôles de l'explicabilité.", "Vérifie par script les lots L1, L2, L5 et L6."),
    "outils/gitleaks.toml": ("Configuration de gitleaks pour ce dépôt.", "Scan des secrets avant chaque commit."),
    "outils/inventaire.py": ("Inventaire du corpus en lecture seule.", "Compte tout, pour que rien ne disparaisse sans trace."),
    "outils/migration.py": ("Preuve de migration : export, import --remap, mêmes sources.", "Montre qu'on peut déplacer l'index."),
    "outils/rappel.py": ("Mesure le rappel@6 des embeddings.", "A départagé bge-m3 et Qwen3-Embedding."),
    "outils/rejouer.py": ("Rejoue les critères de chaque phase et écrit preuves/rejeu-<date>.json.", "Moteur de rejouer.sh."),
    "outils/vision_cpu.py": ("Mesure les modèles de vision Ollama en CPU seul.", "A fondé le choix du modèle de vision CPU."),
    "tests/faux_serveur.py": ("Faux serveur OpenAI pour les tests, sans vrai modèle.", "Les tests tournent partout, vite."),
    "tests/outils_tests.py": ("Environnement isolé commun aux tests.", "Les tests n'écrivent jamais dans les vraies données."),
    "notebooks/rag-reference.ipynb": ("Carnet Colab : installation, une cellule par phase, bascule vers un petit modèle.", "Rejoue tout le projet dans le navigateur (E4)."),
    "notebooks/demo-corpus/fabriquer.py": ("Fabrique le corpus de démonstration public (texte, PDF et un scan).", "Évite tout document du cours."),
    "notebooks/fabriquer_carnet.py": ("Écrit le carnet Colab cellule par cellule.", "Le carnet se régénère, il n'est pas édité à la main."),
    "notebooks/demo-corpus/jeu-demo.csv": ("Jeu d'or de démonstration : 6 questions sur le corpus inventé.", "Permet de mesurer sans le corpus du cours."),
    "docs/video/rag-reference.mp4": ("Vidéo explicative finale, une scène par phase.", "Montre le projet en vraies captures (E6)."),
    "docs/video/fabriquer.sh": ("Refait toute la vidéo : narration, images, sous-titres, montage.", "La vidéo se régénère depuis le script."),
    "docs/video/montage.py": ("Montage de la vidéo à partir de script.md.", "Lie chaque scène à ses captures et à sa narration."),
    "docs/video/script.md": ("Source unique de la vidéo : une scène par phase.", "Le texte dit et montré vient d'ici."),
    "docs/video/sous-titres.srt": ("Sous-titres alignés sur la narration.", "Rend la vidéo lisible sans le son."),
}
ROLES_DOCS = {"carte-des-fichiers": "Carte des fichiers", "presentation": "Diapositives de présentation, une par phase",
              "rapport-final": "Rapport final", "index": "Index de la documentation", "sources": "Sources citées",
              "decision-skill": "Décision sur le skill"}


def role(f):
    if f in ROLES:
        return ROLES[f]
    p = Path(f)
    m = re.match(r"00-DIRECTION/(phase-\w+?|final|final-b|bascule-gemma|explicabilite)(-verif)?-(task|report|verdict)\.md$", f)
    if m:
        n = m.group(1)
        if m.group(3) == "verdict":
            return (f"Verdict officiel du vérificateur pour {n}.", "Source unique des chiffres officiels.")
        if m.group(3) == "report":
            return (f"Rapport de l'exécutant pour {n}.", "Trace de ce qui a été fait, à vérifier sur preuves.")
        if m.group(2):
            return (f"Mandat du vérificateur pour {n}.", "Fixe les contrôles rejoués avant le verdict.")
        return (f"Mandat de l'exécutant pour {n}.", "Fixe le périmètre et les critères binaires.")
    if f.startswith("00-DIRECTION/"):
        autres = {"plan.md": ("Plan et cahier des charges, exigences dont E1 à E6.", "Document cadre du projet."),
                  "journal-decisions.md": ("Journal des décisions et de leurs sources.", "Explique pourquoi chaque choix a été fait."),
                  "final-report.md": ("Rapport final de synthèse.", "Résume les verdicts de toutes les phases."),
                  "checklist.html": ("Checklist visuelle de la mission.", "Montre l'état des étapes."),
                  "checklist-state.js": ("État lu par checklist.html.", "Alimente la checklist."),
                  "mission/dashboard/serve.py": ("Serveur local du tableau de bord de mission.", "Sert l'état réel en HTMX."),
                  "mission/dashboard/htmx.min.js": ("HTMX local du tableau de bord.", "Fonctionne hors ligne."),
                  "mission/state.json": ("État machine de la mission.", "Source de vérité du tableau de bord.")}
        k = f[len("00-DIRECTION/"):]
        if k in autres:
            return autres[k]
        return ("Contrat, plan ou checklist gelés de la mission finale.", "Le SHA gelé empêche de changer les règles en cours.")
    if f.startswith("docs/"):
        if p.suffix == ".html":
            return (f"Version HTML (5 thèmes) de {p.with_suffix('.md').name}.", "Lecture confortable dans le navigateur.")
        if f.startswith("docs/initialisation/"):
            return (f"Initialisation du projet : {p.stem.replace('-', ' ')}.", "Fixe le cadre et les critères avant de construire.")
        if f.startswith("docs/modules/"):
            return (f"Documentation du module {p.stem}.", "Dit quoi, comment l'appeler et comment changer son modèle.")
        if f.startswith("docs/phases/"):
            return (f"Documentation de la {p.stem} : but, métriques, verdict, code déterminant.", "Relie la phase à son code et à sa preuve.")
        if p.stem in ROLES_DOCS:
            return (ROLES_DOCS[p.stem] + ".", "Document de référence pour le lecteur.")
    if f.startswith("tests/test_"):
        return (f"Tests unitaires : {p.stem[5:].replace('_', ' ')}.", "Un test rouge bloque la livraison.")
    raise KeyError(f)


def suivis():
    out = subprocess.run(["git", "ls-files"], cwd=R, capture_output=True, text=True, check=True).stdout.split()
    nouveaux = subprocess.run(["git", "ls-files", "--others", "--exclude-standard"], cwd=R, capture_output=True, text=True).stdout.split()
    soi = ["docs/carte-des-fichiers.md", "docs/carte-des-fichiers.html"]
    return sorted(f for f in set(out + nouveaux + soi) if not f.startswith(("preuves/", "data/")))


def carte():
    lignes = ["# Carte des fichiers", "", "[Index](index.md)", "",
              "Chaque fichier suivi par git (hors `preuves/` et `data/`) avec son rôle en une ligne et pourquoi il compte.",
              "Généré par `python3 outils/explicabilite.py carte`, contrôlé par `python3 outils/explicabilite.py verif-carte`.", "",
              "## Arborescence", "", "```"]
    fichiers = suivis()
    dossiers = sorted({str(Path(f).parent) for f in fichiers if "/" in f})
    lignes += ["./"] + [f"{d}/" for d in dossiers] + ["```", ""]
    groupe = None
    for f in fichiers:
        g = f.split("/")[0] if "/" in f else "racine"
        if g != groupe:
            lignes += ["", f"## {g}", "", "| Fichier | Rôle | Pourquoi il compte |", "|---|---|---|"]
            groupe = g
        r, i = role(f)
        lignes.append(f"| `{f}` | {r} | {i} |")
    ecrire(R / "docs/carte-des-fichiers.md", "Carte des fichiers", "\n".join(lignes))
    print(f"carte : {len(fichiers)} fichiers")


def verif_carte():
    t = (R / "docs/carte-des-fichiers.md").read_text(encoding="utf-8")
    h = (R / "docs/carte-des-fichiers.html").read_text(encoding="utf-8")
    fichiers = suivis()
    manque = [f for f in fichiers if f"`{f}`" not in t or f"<code>{f}</code>" not in h]
    print(json.dumps({"fichiers_suivis": len(fichiers), "manquants": manque}, ensure_ascii=False))
    print(f"VERDICT_CARTE {'PASS' if not manque else 'FAIL'} manquants={len(manque)}")
    return 0 if not manque else 1


# ---------------- L2 : code déterminant ----------------
EXTRAITS = {
    "0": [("outils/inventaire.py", 12, 29, "Chaque fichier reçoit un statut et une raison : exclu, illisible ou pris en charge. Rien n'est jeté en silence, tout est compté, c'est ce qui permet de dire 28276 fichiers égaux à `find`.")],
    "1": [("rag/client.py", 18, 40, "C'est le seul endroit qui parle au réseau. La clé n'est jamais écrite : on lit seulement le NOM de la variable d'environnement. En cas de panne, 3 essais avec une attente de 1 s puis 2 s.")],
    "2": [("rag/cli.py", 21, 46, "`connect` ajoute le dossier à `dossiers.yaml`, `disconnect` le retire et efface sa collection, et elle seule. C'est ce qui rend l'outil prêt à l'emploi.")],
    "3": [("rag/recherche.py", 45, 51, "Fusion RRF : chaque passage gagne 1/(60 + rang) dans la liste par sens (cosinus) et dans la liste par mots (BM25). Un passage bien classé dans les deux listes passe devant."),
          ("rag/reponse.py", 10, 13, "Le refus est décidé avant d'appeler le modèle : si le meilleur cosinus est sous `seuil_refus`, la réponse est « Non couvert par les documents indexés. »")],
    "3b": [("rag/cockpit.py", 175, 188, "Avant de changer de modèle, le cockpit copie `modeles.yaml` dans `.backups/` et vérifie la copie octet pour octet. Si la copie diffère, rien n'est modifié."),
           ("rag/cockpit.py", 51, 57, "La requête « actif le » relit le journal des bascules et rend, pour chaque rôle, le dernier modèle actif à la date demandée.")],
    "4": [("outils/evaluer.py", 40, 44, "Une citation est exacte seulement si le fichier ET la page correspondent à la réponse d'or. C'est cette règle stricte qui donne 0,8929."),
          ("rag/reponse.py", 14, 22, "Le modèle reçoit les passages numérotés, doit citer [n] après chaque phrase, avec une température 0 pour des réponses stables.")],
    "4b": [("rag/vision.py", 45, 55, "Avec `vision_toujours`, le modèle de vision relit TOUTES les images, même quand tesseract a déjà du texte. Mesuré : moins bon (0,8214), donc rejeté.")],
    "5": [("rag/cli.py", 235, 245, "L'import refuse toute archive dangereuse : chemin absolu, `..`, ou SHA-256 différent du manifeste. On peut déplacer l'index sans risque.")],
    "6": [("docs/video/montage.py", 20, 26, "La vidéo part d'un seul fichier, `script.md`. Chaque titre « Scène N » ouvre une scène avec ses images et sa narration : on refait la vidéo en relançant le script.")],
    "7": [("rejouer.sh", 8, 14, "Sur un clone neuf, l'index n'existe pas. Le rejeu fait d'abord un update d'amorçage, puis mesure : le second update doit traiter 0 fichier.")],
}
DEBUT, FIN = "<!-- code-determinant:debut -->", "<!-- code-determinant:fin -->"


def lignes_au_commit(chemin, a, b):
    t = subprocess.run(["git", "show", f"{COMMIT}:{chemin}"], cwd=R, capture_output=True, check=True).stdout
    return b"".join(t.splitlines(keepends=True)[a - 1:b])


def section_code(phase):
    out = [DEBUT, "## Code déterminant", ""]
    for chemin, a, b, expl in EXTRAITS[phase]:
        lang = "bash" if chemin.endswith(".sh") else "python"
        out += [f"Emplacement : `{chemin}:{a}-{b}`", "", f"```{lang}", lignes_au_commit(chemin, a, b).decode("utf-8").rstrip("\n"), "```", "", f"Explication : {expl}", ""]
    out.append(FIN)
    return "\n".join(out)


def code():
    for phase in EXTRAITS:
        f = R / "docs/phases" / f"phase-{phase}.md"
        t = f.read_text(encoding="utf-8")
        t = re.sub(re.escape(DEBUT) + r".*?" + re.escape(FIN) + r"\n?", "", t, flags=re.S).rstrip("\n")
        t += "\n\n" + section_code(phase) + "\n"
        f.write_text(t, encoding="utf-8")
        ecrire(f, f"Phase {phase}", t.replace(DEBUT, "").replace(FIN, ""), ecrire_md=False)
    print(f"code déterminant écrit pour {len(EXTRAITS)} phases")


def verif_code():
    ecarts, n, sans = [], 0, []
    for f in sorted((R / "docs/phases").glob("phase-*.md")):
        t = f.read_text(encoding="utf-8")
        blocs = re.findall(r"Emplacement : `([^`:]+):(\d+)-(\d+)`\n\n```\w*\n(.*?)\n```", t, flags=re.S)
        if not blocs:
            sans.append(f.name)
        for chemin, a, b, txt in blocs:
            n += 1
            attendu = lignes_au_commit(chemin, int(a), int(b)).rstrip(b"\n")
            actuel = b"".join((R / chemin).read_bytes().splitlines(keepends=True)[int(a) - 1:int(b)]).rstrip(b"\n")
            if txt.encode("utf-8") != attendu:
                ecarts.append(f"{f.name} {chemin}:{a}-{b} différent du commit {COMMIT}")
            if actuel != attendu:
                ecarts.append(f"{f.name} {chemin}:{a}-{b} différent du fichier courant")
    print(json.dumps({"extraits": n, "phases_sans_extrait": sans, "ecarts": ecarts}, ensure_ascii=False))
    ok = not ecarts and not sans
    print(f"VERDICT_CODE {'PASS' if ok else 'FAIL'} extraits={n} ecarts={len(ecarts)} phases_sans={len(sans)}")
    return 0 if ok else 1


# ---------------- L5 : liens du README ----------------
def verif_liens():
    t = (R / "README.md").read_text(encoding="utf-8")
    bad = []
    badge = "https://colab.research.google.com/github/bernyforce/rag-reference/blob/main/notebooks/rag-reference.ipynb"
    if badge not in t or "colab-badge.svg" not in t:
        bad.append("badge Colab absent ou mauvaise cible")
    liens = re.findall(r"\]\(([^)\s]+)\)", t) + re.findall(r'(?:src|href)="([^"]+)"', t)
    internes = [l for l in liens if not l.startswith(("http://", "https://", "#", "mailto:"))]
    for l in internes:
        if not (R / l.split("#")[0]).exists():
            bad.append(f"lien cassé : {l}")
    print(json.dumps({"liens_internes": len(internes), "erreurs": bad}, ensure_ascii=False))
    print(f"VERDICT_LIENS {'PASS' if not bad else 'FAIL'} internes={len(internes)} erreurs={len(bad)}")
    return 0 if not bad else 1


# ---------------- L6 : exigences E1 à E6 ----------------
def verif_exigences():
    docs = ["00-DIRECTION/plan.md", "docs/rapport-final.md", "docs/presentation.md"]
    mots = {1: "Carte des fichiers", 2: "Code déterminant", 3: "Capture réelle", 4: "Carnet Colab", 5: "badge Colab", 6: "Gemini 4 Néon"}
    manque = [f"{d}:E{i}" for d in docs for i in range(1, 7)
              if not (R / d).exists() or not re.search(rf"\bE{i} [^\n]*{mots[i]}", (R / d).read_text(encoding="utf-8"))]
    print(json.dumps({"documents": docs, "manquants": manque}, ensure_ascii=False))
    print(f"VERDICT_EXIGENCES {'PASS' if not manque else 'FAIL'} manquants={len(manque)}")
    return 0 if not manque else 1


# ---------------- L3 : captures ----------------
def verif_captures():
    from PIL import Image, ImageStat
    idx = json.loads((R / "preuves/captures/index.json").read_text(encoding="utf-8"))
    bad = []
    for c in idx["captures"]:
        p = R / c["fichier"]
        if not p.exists():
            bad.append(f"absente {c['fichier']}"); continue
        lum = ImageStat.Stat(Image.open(p).convert("L")).mean[0]
        if lum <= 10:
            bad.append(f"noire {c['fichier']} {lum:.1f}")
        if abs(lum - c["luminance"]) > 0.5:
            bad.append(f"luminance différente de l'index {c['fichier']}")
    elements = {c["element"] for c in idx["captures"]}
    manque = [e for e in idx["elements_requis"] if e not in elements]
    print(json.dumps({"captures": len(idx["captures"]), "elements_manquants": manque, "erreurs": bad}, ensure_ascii=False))
    ok = not bad and not manque
    print(f"VERDICT_CAPTURES {'PASS' if ok else 'FAIL'} captures={len(idx['captures'])} manquants={len(manque)} erreurs={len(bad)}")
    return 0 if ok else 1


# ---------------- L6 : présentation, une diapositive par phase ----------------
DIAPOS = [("0", "Cadrage", "Compter tout le corpus et fixer le jeu d'or avant de mesurer."),
          ("1", "Construction", "Des modules simples, un seul client réseau, aucun secret."),
          ("2", "Brancher et débrancher", "connect, update, disconnect : un dossier, une collection."),
          ("3", "Choix des modèles en CPU seul", "Recherche hybride RRF et refus sous le seuil."),
          ("3b", "Cockpit", "Onglet Modèles : état, mémoire, bascule sauvegardée, requête « actif le »."),
          ("4", "Mesure", "Fidélité 0,9643, citations 0,8929, refus 1,0 : verdict PARTIEL."),
          ("4b", "Vision sur toutes les images", "Essai mesuré moins bon (0,8214), donc rejeté."),
          ("5", "Rejouable et documenté", "Export, import sûr, installation en une commande."),
          ("6", "Vidéo explicative", "Une vidéo refaite depuis un seul script."),
          ("7", "Rejeu à froid", "Un clone neuf retrouve les mêmes verdicts.")]


def presentation():
    l = ["# Présentation du RAG de référence", "", "[Index](index.md)", "",
         "Une diapositive par phase, avec une capture réelle (`preuves/captures/`). Le carnet Colab rejoue chaque phase.", "",
         "## Ce qui rend le projet explicable", "",
         "- E1 Carte des fichiers avec rôle et importance : [carte](carte-des-fichiers.md).",
         "- E2 Code déterminant par phase, avec chemin:ligne et explication.",
         "- E3 Capture réelle de chaque étape décisive : `preuves/captures/index.json`.",
         "- E4 Carnet Colab rejouable, GPU par défaut, installation comme sur une machine cible : `notebooks/rag-reference.ipynb`.",
         "- E5 README avec badge Colab.",
         "- E6 Vidéo vérifiée par Gemini 4 Néon : `preuves/video/verif-gemini.md`.", ""]
    for n, titre, idee in DIAPOS:
        ch, a, b, _ = EXTRAITS[n][0]
        l += [f"## Diapositive phase {n} : {titre}", "", idee, "", f"Code déterminant : `{ch}:{a}-{b}`. Détail : [phase {n}](phases/phase-{n}.md).", "",
              f"![Capture phase {n}](../preuves/captures/phase-{n}.png)", ""]
    l += ["## Diapositive : cockpit et changement de modèle", "",
          "![Onglet Modèles](../preuves/captures/modeles-onglet.png)", "", "![Bascule](../preuves/captures/bascule.png)", "",
          "## Diapositive : carnet Colab", "", "Le carnet bascule vers `qwen2.5:1.5b` en une ligne de `modeles.yaml`, puis rejoue chaque phase.", "",
          "![Carnet Colab](../preuves/captures/carnet-colab.png)", ""]
    md = "\n".join(l)
    f = R / "docs/presentation.md"
    ecrire(f, "Présentation du RAG de référence", md)
    h = f.with_suffix(".html").read_text(encoding="utf-8")
    h = re.sub(r'!<a href="([^"]+)">([^<]+)</a>', r'<img src="\1" alt="\2" style="max-width:100%;border:1px solid var(--bd)">', h)
    f.with_suffix(".html").write_text(h, encoding="utf-8")
    print("présentation écrite")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    f = {"carte": carte, "code": code, "verif-carte": verif_carte, "verif-code": verif_code, "verif-liens": verif_liens,
         "verif-exigences": verif_exigences, "verif-captures": verif_captures, "presentation": presentation}.get(cmd)
    if not f:
        print(__doc__); sys.exit(2)
    sys.exit(f() or 0)
