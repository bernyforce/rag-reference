#!/usr/bin/env python3
"""Écrit notebooks/rag-reference.ipynb (carnet Colab, GPU T4 par défaut). Usage : python3 notebooks/fabriquer_carnet.py
Mode local de test (nbconvert sur CPU) : RAG_NB_SOURCE=<dépôt local> RAG_NB_TRAVAIL=<dossier> RAG_NB_PORT=<port libre>."""
import json
from pathlib import Path

ICI = Path(__file__).resolve().parent
DEPOT = "https://github.com/bernyforce/rag-reference"
BADGE = f"https://colab.research.google.com/github/bernyforce/rag-reference/blob/main/notebooks/rag-reference.ipynb"
cellules = []


def md(t):
    cellules.append({"cell_type": "markdown", "metadata": {}, "source": t.strip("\n").splitlines(keepends=True)})


def code(t):
    cellules.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": t.strip("\n").splitlines(keepends=True)})


def phase(n, titre, but, emplacement, explication, commande):
    md(f"## Phase {n} : {titre}\n\n**But.** {but}\n\n**Code déterminant.** `{emplacement}` "
       f"([voir la page de la phase]({DEPOT}/blob/main/docs/phases/phase-{n}.md))\n\n**Explication.** {explication}\n\n"
       "La cellule suivante rejoue le test de la phase.")
    code(commande.replace("%%bash\n", "%%bash\nset -e -o pipefail\n", 1))


md(f"""# RAG de référence : rejouer tout le projet, phase par phase

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({BADGE})

Un RAG lit vos documents puis répond à vos questions en citant la source (fichier et page).
Ce carnet installe le projet comme sur une machine neuve, puis rejoue chaque phase : le but, le code qui compte, et un test réel.

- Le carnet s'ouvre avec un GPU T4 (menu Exécution, Modifier le type d'exécution, si besoin).
- Le corpus est un petit jeu **inventé** (jardin partagé) : aucun document du cours n'est utilisé.
- Le Colab gratuit ne peut pas charger gemma-4-26B. Le carnet bascule donc le rôle réponse vers `qwen2.5:1.5b` : c'est la démonstration du changement de modèle.""")

md("""## Installation comme sur une machine cible

Ce qui se passe : clonage du dépôt, outils système (tesseract, poppler), Ollama, téléchargement des modèles, puis `install.sh`.
Deux serveurs Ollama tournent : le port 11434 (embeddings `bge-m3`) et le port 8000 (rôle réponse, comme `modeles.yaml` l'attend).""")
code("""import os, subprocess
SOURCE = os.environ.get("RAG_NB_SOURCE", "")          # vide sur Colab : on clone GitHub
TRAVAIL = os.environ.get("RAG_NB_TRAVAIL", "/content")
PORT = os.environ.get("RAG_NB_PORT", "8000")          # port du rôle réponse
PETIT = "qwen2.5:1.5b"                                # petit modèle, moins de 4 milliards de paramètres
DEPOT = os.path.join(TRAVAIL, "rag-reference")
os.environ.update(RAG_NB_SOURCE=SOURCE, RAG_NB_TRAVAIL=TRAVAIL, RAG_NB_PORT=PORT, PETIT=PETIT, DEPOT=DEPOT)
print("dépôt :", DEPOT, "| port réponse :", PORT, "| petit modèle :", PETIT)""")
code(f"""%%bash
set -e -o pipefail
mkdir -p "$RAG_NB_TRAVAIL" && cd "$RAG_NB_TRAVAIL"
if [ -n "$RAG_NB_SOURCE" ]; then
  rsync -a --delete --exclude .venv --exclude data --exclude .backups --exclude preuves --exclude docs/video/sortie --exclude dossiers.yaml "$RAG_NB_SOURCE/" rag-reference/
else
  [ -d rag-reference ] || git clone -q {DEPOT}.git
  apt-get -qq update >/dev/null && apt-get -qq install -y tesseract-ocr tesseract-ocr-fra poppler-utils zstd python3-venv "python$(python3 -c 'import sys;print(\"%d.%d\"%sys.version_info[:2])')-venv" >/dev/null
  command -v ollama >/dev/null || (curl -fsSL https://ollama.com/install.sh | sh >/dev/null)
fi
curl -s -o /dev/null http://127.0.0.1:11434/api/tags || (nohup ollama serve >"$RAG_NB_TRAVAIL/ollama.log" 2>&1 &)
curl -s -o /dev/null http://127.0.0.1:$RAG_NB_PORT/api/tags || (OLLAMA_HOST=127.0.0.1:$RAG_NB_PORT nohup ollama serve >"$RAG_NB_TRAVAIL/ollama-$RAG_NB_PORT.log" 2>&1 &)
sleep 5
ollama pull bge-m3 >/dev/null 2>&1 && ollama pull "$PETIT" >/dev/null 2>&1 && echo "modèles téléchargés : bge-m3, $PETIT"
cd rag-reference && ( [ -x .venv/bin/pip ] || python3 -m venv --clear .venv ) && ./install.sh 2>&1 | grep -v -e notice -e 'pip install'""")

md("""## Le changement de modèle, en une ligne de `modeles.yaml`

`modeles.yaml` a un bloc par rôle. Changer de modèle, c'est changer la ligne `modele:` du bloc.
Ici, la fonction `basculer` du cockpit (`rag/cockpit.py:175`) le fait : elle sauvegarde d'abord le fichier dans `.backups/`, change la ligne, puis note la bascule dans le journal.""")
code("""%%bash
cd "$DEPOT"
echo "AVANT :"; grep -n -A3 '^reponse:' modeles.yaml
PYTHONPATH=. .venv/bin/python -c "from rag import cockpit; print(cockpit.basculer('reponse', '$PETIT', qui='carnet'))"
# Test local seulement : le port 8000 de la machine est déjà pris, l'adresse suit le port choisi.
[ "$RAG_NB_PORT" = "8000" ] || sed -i.bak "s#127.0.0.1:8000/v1#127.0.0.1:$RAG_NB_PORT/v1#" modeles.yaml
echo "APRÈS :"; grep -n -A3 '^reponse:' modeles.yaml""")

phase("0", "Cadrage", "Savoir ce qu'on indexe avant de construire : compter les fichiers et écrire un jeu de questions d'or.",
      "outils/inventaire.py:12-29",
      "Chaque fichier reçoit un statut (pris en charge, exclu, illisible) et une raison. Rien ne disparaît sans trace.",
      """%%bash
cd "$DEPOT" && .venv/bin/python notebooks/demo-corpus/fabriquer.py demo-corpus
mkdir -p /tmp/inventaire && .venv/bin/python outils/inventaire.py demo-corpus /tmp/inventaire
cat /tmp/inventaire/inventaire-resume.json; echo; echo "jeu d'or de démonstration :"; cat notebooks/demo-corpus/jeu-demo.csv""")
phase("1", "Construction", "Écrire le RAG en petits modules testés, sans secret.",
      "rag/client.py:18-40",
      "Seul ce client parle au réseau. La clé n'est jamais écrite : `modeles.yaml` porte seulement le nom de la variable d'environnement.",
      """%%bash
cd "$DEPOT" && .venv/bin/python -m unittest discover -s tests 2>&1 | tail -n 4""")
phase("2", "Brancher et débrancher un dossier", "Un dossier se branche, s'indexe et se débranche sans réglage.",
      "rag/cli.py:21-46",
      "`connect` ajoute le dossier à `dossiers.yaml`, `update` l'indexe (le second update traite 0 fichier), `disconnect` le retire.",
      """%%bash
cd "$DEPOT"
./rag.sh connect demo-corpus
./rag.sh update
echo "second update (doit traiter 0 fichier) :"; ./rag.sh update
./rag.sh status""")
phase("3", "Recherche et refus", "Trouver les bons passages et refuser hors corpus.",
      "rag/recherche.py:45-51 et rag/reponse.py:10-13",
      "La recherche fusionne le sens (cosinus) et les mots (BM25) par RRF. Sous le seuil de cosinus, la réponse est un refus.",
      """%%bash
cd "$DEPOT"
./rag.sh ask "Combien de parcelles compte le jardin des Érables ?" --json
echo; echo "hors corpus (refus attendu) :"
./rag.sh ask "Quelle est la capitale de l'Australie ?" --json""")
phase("3b", "Cockpit", "Voir et changer les modèles dans une page web locale.",
      "rag/cockpit.py:51-57",
      "La requête « actif le » relit le journal des bascules et rend le modèle actif par rôle à une date.",
      """%%bash
cd "$DEPOT"
(nohup ./rag.sh serve --port 8765 >/tmp/cockpit.log 2>&1 &) ; sleep 3
curl -s -o /dev/null -w "page du cockpit : HTTP %{http_code}\\n" http://127.0.0.1:8765/
curl -s "http://127.0.0.1:8765/fragment/actif?date=2100-01-01T00:00:00"; echo
curl -s http://127.0.0.1:8765/etat.json | .venv/bin/python -c "import json,sys; [print(e['role'], e['modele'], 'répond' if e['repond'] else 'ne répond pas') for e in json.load(sys.stdin)]"
pkill -f "rag.cli serve --port 8765" || true""")
phase("4", "Mesure", "Mesurer fidélité, citations et refus sur le jeu d'or.",
      "outils/evaluer.py:40-44",
      "Une citation est exacte seulement si le fichier ET la page sont les bons. Le juge est ici le petit modèle.",
      """%%bash
cd "$DEPOT"
JUGE_URL=http://127.0.0.1:$RAG_NB_PORT/v1/chat/completions JUGE_MODELE=$PETIT \\
  .venv/bin/python outils/evaluer.py --jeu notebooks/demo-corpus/jeu-demo.csv --sortie /tmp/eval-demo""")
phase("4b", "Lire les scans", "Rendre interrogeables les images et les PDF scannés.",
      "rag/vision.py:45-55",
      "Tesseract lit d'abord l'image. Le modèle de vision n'est appelé que s'il est actif. L'essai « vision sur toutes les images » a été mesuré moins bon, donc rejeté.",
      """%%bash
cd "$DEPOT"
./rag.sh ask "Quand la serre ouvre-t-elle ?" --json
echo; ./rag.sh ask "Quelle est la date de la corvée d'automne ?" --json""")
phase("5", "Rejouable : export et import", "Déplacer l'index d'une machine à l'autre sans risque.",
      "rag/cli.py:235-245",
      "L'import refuse un chemin absolu, un `..` ou un SHA-256 différent du manifeste.",
      """%%bash
cd "$DEPOT"
./rag.sh export /tmp/index-demo.tar.gz
rm -rf /tmp/ailleurs && mkdir -p /tmp/ailleurs
export RAG_DATA=/tmp/ailleurs/data RAG_CONFIG=/tmp/ailleurs/config.yaml RAG_MODELES=/tmp/ailleurs/modeles.yaml RAG_DOSSIERS=/tmp/ailleurs/dossiers.yaml
./rag.sh import /tmp/index-demo.tar.gz --remap "$(realpath demo-corpus)=/tmp/ailleurs/corpus"
./rag.sh status""")
phase("6", "Vidéo explicative", "Expliquer chaque phase en vidéo, à partir d'un seul script.",
      "docs/video/montage.py:20-26",
      "Chaque titre « Scène N » du script ouvre une scène avec ses images et sa narration.",
      """%%bash
cd "$DEPOT"
echo "scènes du script : $(grep -c '^## Scène' docs/video/script.md)"
echo "sous-titres : $(grep -c -- '-->' docs/video/sous-titres.srt) répliques"
grep '^## Scène' docs/video/script.md""")
phase("7", "Rejeu à froid", "Retrouver les mêmes verdicts sur un clone neuf.",
      "rejouer.sh:8-14",
      "Sur un clone neuf, un update d'amorçage précède la mesure. Ici, seule la phase 1 est rejouée : les autres demandent le corpus du cours, absent de Colab.",
      """%%bash
cd "$DEPOT" && mkdir -p preuves && ./rejouer.sh 1 2>&1 | tail -n 8""")

md("""## Fin

Toutes les phases ont été rejouées sur le corpus de démonstration, avec le petit modèle.
Pour revenir au modèle d'origine : remettre `modele: gemma-4-26B-A4B-heretic-Q4_K_M` dans le bloc `reponse` de `modeles.yaml`.""")

nb = {"nbformat": 4, "nbformat_minor": 5, "cells": cellules,
      "metadata": {"accelerator": "GPU", "colab": {"gpuType": "T4", "provenance": []},
                   "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                   "language_info": {"name": "python"}}}
for i, c in enumerate(cellules):
    c["id"] = f"c{i:02d}"
(ICI / "rag-reference.ipynb").write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(f"{len(cellules)} cellules écrites")
