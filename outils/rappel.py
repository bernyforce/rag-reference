"""Rappel@6 (fichier ET page de l'or parmi les 6 premiers résultats) sur les questions avec source.
Usage : RAG_DATA=... RAG_MODELES=... python outils/rappel.py --jeu jeu-or.csv --sortie rappel.json"""
import argparse
import csv
import json
import subprocess
import sys
import time
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--jeu", required=True)
    p.add_argument("--sortie", required=True)
    a = p.parse_args()
    lignes = [q for q in csv.DictReader(open(a.jeu, encoding="utf-8")) if q["fichier"]]
    ok, detail = 0, []
    t0 = time.time()
    for q in lignes:
        r = subprocess.run([str(RACINE / "rag.sh"), "search", q["question"], "--json"], capture_output=True, text=True, timeout=600)
        res = json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 else []
        trouve = any(q["fichier"].endswith(x["relatif"]) and str(x["page"]) == q["page"] for x in res[:6])
        ok += trouve
        detail.append({"id": q["id"], "trouve": trouve})
    m = {"n": len(lignes), "rappel_at_6": round(ok / len(lignes), 4), "temps_total_s": round(time.time() - t0, 4), "detail": detail}
    Path(a.sortie).write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: m[k] for k in ("n", "rappel_at_6", "temps_total_s")}))


if __name__ == "__main__":
    sys.exit(main())
