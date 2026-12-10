"""Évaluateur du RAG. Usage : python outils/evaluer.py --jeu preuves/phase-0/jeu-or.csv --sortie <dossier>
Pour chaque question : `rag ask --json` (et `rag search --json` pour retrouver les passages cités).
Mesures : fidélité (juge Qwen4-35B, OUI/NON), citations exactes, refus, temps. Les variables RAG_* sont héritées."""
import argparse
import csv
import json
import os
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
JUGE_URL = os.environ.get("JUGE_URL", "http://127.0.0.1:8000/v1/chat/completions")
JUGE_MODELE = os.environ.get("JUGE_MODELE", "Qwen4-35B-A3B-UD-Q4_K_M")
QUESTION_JUGE = ("La réponse générée contient-elle l'information attendue sans la contredire "
                 "ni ajouter de fait absent des passages cités ? Réponds seulement par OUI ou NON.")


def _rag(*args):
    r = subprocess.run([str(RACINE / "rag.sh"), *args], capture_output=True, text=True, timeout=1800)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip()[-300:])
    return json.loads(r.stdout.strip().splitlines()[-1])


def juger(question, attendue, reponse, passages):
    texte = (f"Question : {question}\nInformation attendue : {attendue}\n\nPassages cités :\n" + "\n---\n".join(passages)
             + f"\n\nRéponse générée : {reponse}\n\n{QUESTION_JUGE}")
    corps = {"model": JUGE_MODELE, "temperature": 0, "max_tokens": 5,
             "chat_template_kwargs": {"enable_thinking": False},
             "messages": [{"role": "user", "content": texte}]}
    req = urllib.request.Request(JUGE_URL, data=json.dumps(corps).encode(), headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        sortie = json.loads(r.read())["choices"][0]["message"]["content"].strip().upper()
    return sortie.startswith("OUI")


def citation_exacte(sources, fichier_or, page_or):
    for s in sources:
        if fichier_or.replace("\\", "/").endswith(s["fichier"]) and str(s["page"]) == str(page_or):
            return True
    return False


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--jeu", required=True)
    p.add_argument("--sortie", required=True)
    a = p.parse_args()
    sortie = Path(a.sortie)
    sortie.mkdir(parents=True, exist_ok=True)
    lignes = list(csv.DictReader(open(a.jeu, encoding="utf-8")))
    res = []
    with open(sortie / "resultats.jsonl", "w", encoding="utf-8") as fo:
        for q in lignes:
            t0 = time.time()
            r = {"id": q["id"], "categorie": q["categorie"]}
            try:
                rep = _rag("ask", q["question"], "--json")
                r["temps_s"] = round(time.time() - t0, 4)
                r["refus"] = bool(rep["refus"])
                r["texte"] = rep["texte"]
                r["sources"] = rep["sources"]
                if q["categorie"] != "hors_corpus":
                    r["citation_exacte"] = citation_exacte(rep["sources"], q["fichier"], q["page"])
                    if r["refus"]:
                        r["fidele"] = False
                    else:
                        resultats = _rag("search", q["question"], "--json")
                        passages = [resultats[s["n"] - 1]["texte"] for s in rep["sources"] if s["n"] <= len(resultats)]
                        r["fidele"] = juger(q["question"], q["reponse_attendue"], rep["texte"], passages)
            except Exception as e:
                r["erreur"] = str(e)[:300]
                r["temps_s"] = round(time.time() - t0, 4)
                if q["categorie"] != "hors_corpus":
                    r["citation_exacte"], r["fidele"] = False, False
                else:
                    r["refus"] = False
            res.append(r)
            fo.write(json.dumps(r, ensure_ascii=False) + "\n")
            fo.flush()
    def taux(cat_non_hors, cle):
        l = [r for r in res if (r["categorie"] != "hors_corpus") == cat_non_hors]
        return round(sum(1 for r in l if r.get(cle)) / len(l), 4) if l else None
    hors = [r for r in res if r["categorie"] == "hors_corpus"]
    temps = [r["temps_s"] for r in res]
    m = {"n_questions": len(res), "n_avec_source": sum(1 for r in res if r["categorie"] != "hors_corpus"),
         "fidelite": taux(True, "fidele"), "citations_exactes": taux(True, "citation_exacte"),
         "refus": round(sum(1 for r in hors if r.get("refus")) / len(hors), 4) if hors else None,
         "temps_moyen_s": round(sum(temps) / len(temps), 4), "temps_total_s": round(sum(temps), 4),
         "erreurs": sum(1 for r in res if "erreur" in r)}
    (sortie / "metriques.json").write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(m, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
