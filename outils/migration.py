"""Preuve de migration : export, import --remap dans un environnement temporaire, 10 questions de la démo dans les deux, mêmes sources citées.
Usage : python outils/migration.py --jeu preuves/phase-0/jeu-or.csv --archive exports/rag.tar.gz --sortie preuves/phase-5/migration.json"""
import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "outils"))
from demo import choisir  # noqa: E402


def _rag(env, *args):
    r = subprocess.run([str(RACINE / "rag.sh"), *args], capture_output=True, text=True, timeout=1800, env=env)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip()[-300:])
    return json.loads(r.stdout.strip().splitlines()[-1])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--jeu", required=True)
    p.add_argument("--archive", required=True)
    p.add_argument("--sortie", required=True)
    p.add_argument("--recherche-seule", action="store_true", help="compare search --json au lieu de ask (rapide)")
    a = p.parse_args()
    tmp = Path(tempfile.mkdtemp(prefix="migration-")).resolve()
    env2 = dict(os.environ, RAG_DATA=str(tmp / "data"), RAG_DOSSIERS=str(tmp / "dossiers.yaml"),
                RAG_CONFIG=str(tmp / "config.yaml"), RAG_MODELES=str(tmp / "modeles.yaml"))
    env1 = dict(os.environ)
    ancien = "/Users/bf/Library/CloudStorage"
    imp = _rag(env2, "import", a.archive, "--remap", f"{ancien}={tmp}/CloudStorage")
    lignes = list(csv.DictReader(open(a.jeu, encoding="utf-8")))
    res, ok = [], 0
    for q in choisir(lignes):
        ligne = {"id": q["id"]}
        try:
            if a.recherche_seule:
                r1 = {"refus": False, "sources": _rag(env1, "search", q["question"], "--json")}
                r2 = {"refus": False, "sources": _rag(env2, "search", q["question"], "--json")}
            else:
                r1 = _rag(env1, "ask", q["question"], "--json")
                r2 = _rag(env2, "ask", q["question"], "--json")
            s1 = sorted({(s.get("fichier") or s.get("relatif"), s["page"]) for s in r1["sources"]})
            s2 = sorted({(s.get("fichier") or s.get("relatif"), s["page"]) for s in r2["sources"]})
            ligne.update(refus_origine=r1["refus"], refus_import=r2["refus"], sources_origine=s1, sources_import=s2,
                         identiques=(s1 == s2 and r1["refus"] == r2["refus"]))
        except Exception as e:
            ligne.update(erreur=str(e), identiques=False)
        ok += ligne["identiques"]
        res.append(ligne)
    sortie = {"import": imp, "questions": len(res), "identiques": ok, "verdict": "PASS" if ok == len(res) == 10 else "FAIL",
              "details": res}
    Path(a.sortie).write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")
    print(sortie["verdict"], ok, "/", len(res))
    return 0 if sortie["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
