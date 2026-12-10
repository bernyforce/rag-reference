"""Démo : pose 10 questions du jeu d'or et écrit un fichier Markdown (question, réponse, sources fichier/page/type).
Règle de choix, écrite : 7 questions texte = les 7 premières par id ; 2 questions image = Q24 et Q28 (celles que tesseract
seul rate, preuves/phase-3/synthese.json) ; 1 hors corpus = la première par id.
Usage : python outils/demo.py --jeu preuves/phase-0/jeu-or.csv --sortie preuves/phase-4/demo.md"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
IMAGES = ["Q24", "Q28"]


def choisir(lignes):
    texte = [l for l in lignes if l["categorie"] == "texte"][:7]
    images = [l for l in lignes if l["id"] in IMAGES]
    hors = [l for l in lignes if l["categorie"] == "hors_corpus"][:1]
    return texte + images + hors


def _rag(*args):
    r = subprocess.run([str(RACINE / "rag.sh"), *args], capture_output=True, text=True, timeout=1800)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip()[-300:])
    return json.loads(r.stdout.strip().splitlines()[-1])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--jeu", required=True)
    p.add_argument("--sortie", required=True)
    a = p.parse_args()
    lignes = list(csv.DictReader(open(a.jeu, encoding="utf-8")))
    out = ["# Démo du RAG (10 questions du jeu d'or)\n"]
    for q in choisir(lignes):
        out.append(f"## {q['id']} ({q['categorie']}) : {q['question']}\n")
        try:
            rep = _rag("ask", q["question"], "--json")
            res = _rag("search", q["question"], "--json") if rep["sources"] else []
            out.append(f"Réponse : {rep['texte']}\n")
            if rep["refus"]:
                out.append("Sources : aucune (refus)\n")
            for s in rep["sources"]:
                typ = res[s["n"] - 1]["type"] if s["n"] <= len(res) else "?"
                out.append(f"- [{s['n']}] {s['fichier']}, page {s['page']}, type {typ}")
            out.append("")
        except Exception as e:
            out.append(f"Erreur : {e}\n")
    Path(a.sortie).write_text("\n".join(out), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
