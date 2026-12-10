"""Rejeu des preuves légères de chaque phase. Usage : python outils/rejouer.py [N|tout] [--complet]
Chaque phase a un verdict officiel attendu (PASS ou PARTIEL, lu dans 00-DIRECTION/phase-N-verdict.md). Le rejeu mesure,
déclare ce qu'il obtient et compare. Code 0 seulement si TOUTES les phases rejouées obtiennent PASS ; code 1 si au moins une est PARTIEL ou FAIL (le détail par phase reste dans le JSON). Écrit preuves/rejeu-<date>.json."""
import csv
import datetime
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

R = Path(__file__).resolve().parent.parent
PY = str(R / ".venv" / "bin" / "python")
SEUILS = {"fidelite": 0.90, "citations": 0.95, "refus": 0.90}
OFFICIEL = {  # recopié des verdicts 00-DIRECTION/phase-*-verdict.md
    "3": {"fidelite": 0.9643, "citations": 0.8571, "refus": 1.0, "fichier": "preuves/phase-3/eval-35b/metriques.json"},
    "4": {"fidelite": 0.9643, "citations": 0.8929, "refus": 1.0, "fichier": "preuves/phase-4/final/metriques.json"},
}
ATTENDU = {"0": "PASS", "1": "PASS", "2": "PASS", "3": "PARTIEL", "3b": "PASS", "4": "PARTIEL", "5": "PASS"}
cr = []


def run(cmd, env=None, timeout=3600):
    r = subprocess.run(cmd, cwd=R, capture_output=True, text=True, env=env, timeout=timeout)
    return r.returncode, (r.stdout + r.stderr)


def crit(phase, nom, valeur, ok):
    cr.append({"phase": phase, "critere": nom, "valeur": valeur, "resultat": "PASS" if ok else "FAIL"})


def p0():
    d = json.load(open(R / "preuves/phase-0/inventaire-resume.json"))
    n = len(list(csv.DictReader(open(R / "preuves/phase-0/inventaire.csv", encoding="utf-8"))))
    crit("0", "inventaire.csv = total find enregistré", f"{n} = {d['total_find']}", n == d["total_find"] == d["total"])
    n = len(list(csv.DictReader(open(R / "preuves/phase-0/jeu-or.csv", encoding="utf-8"))))
    crit("0", "jeu d'or >= 30 lignes", n, n >= 30)


def p1():
    c, o = run([PY, "-m", "unittest", "discover", "-s", "tests"])
    crit("1", "tests unitaires code 0", f"code {c} ; " + o.strip().splitlines()[-1], c == 0)


def p2():
    sorties = [json.loads(l) for l in run(["./rag.sh", "update"])[1].splitlines() if l.startswith("{")]
    crit("2", "update : traites=0 partout", [s["traites"] for s in sorties], bool(sorties) and all(s["traites"] == 0 for s in sorties))
    inv = list(csv.DictReader(open(R / "preuves/phase-0/inventaire.csv", encoding="utf-8")))
    pris = sum(1 for l in inv if l.get("statut") == "pris_en_charge")
    crit("2", "couverture : fichiers indexés = pris en charge", f"{sum(s['pris_en_charge'] for s in sorties)} = {pris}",
         sum(s["pris_en_charge"] for s in sorties) == pris and all(s["illisibles"] == 0 for s in sorties))
    tmp = Path(tempfile.mkdtemp(prefix="rejeu-disc-")).resolve()
    shutil.copytree(R / "data", tmp / "data")
    shutil.copy(R / "dossiers.yaml", tmp / "dossiers.yaml")
    env = dict(os.environ, RAG_DATA=str(tmp / "data"), RAG_DOSSIERS=str(tmp / "dossiers.yaml"))
    chemin = [l.split("chemin:", 1)[1].strip() for l in (R / "dossiers.yaml").read_text(encoding="utf-8").splitlines()
              if l.startswith("- chemin:")]
    # le chemin YAML peut couvrir deux lignes : on prend le dossier connecté A61 depuis status
    st = json.loads(run(["./rag.sh", "status"], env=env)[1])
    a61 = [c for c in st["collections"] if "A61" in c["collection"]][0]
    c, o = run(["./rag.sh", "disconnect", a61["chemin"]], env=env)
    st2 = json.loads(run(["./rag.sh", "status"], env=env)[1])
    reste = [c2["collection"] for c2 in st2["collections"]]
    crit("2", "disconnect sur copie : A61 retirée, A62 intacte", reste, c == 0 and a61["collection"] not in reste and len(reste) == 1)
    shutil.rmtree(tmp, ignore_errors=True)


def metriques(phase):
    o = OFFICIEL[phase]
    m = json.load(open(R / o["fichier"]))
    crit(phase, "métriques enregistrées = verdict officiel",
         {k: m[k] if k in m else m.get("citations_exactes") for k in ("fidelite", "citations")} | {"refus": m["refus"]},
         all(abs((m.get(k) if k in m else m["citations_exactes"]) - o[k]) < 1e-4 for k in ("fidelite", "citations", "refus")))
    cit = m.get("citations", m.get("citations_exactes"))
    crit(phase, "seuil citations >= 0,95 (FAIL attendu : verdict PARTIEL)", cit, cit >= SEUILS["citations"])
    return cit >= SEUILS["citations"]


def p3():
    metriques("3")


def p3b():
    c, o = run([PY, "-m", "unittest", "tests.test_cockpit"])
    crit("3b", "test_cockpit code 0", f"code {c}", c == 0)


def p4():
    metriques("4")


def p5():
    tmp = Path(tempfile.mkdtemp(prefix="rejeu-mig-")).resolve()
    arch = tmp / "rag.tar.gz"
    c, o = run(["./rag.sh", "export", str(arch)])
    crit("5", "export code 0", o.strip()[-120:], c == 0 and arch.exists())
    out = tmp / "m.json"
    c, o = run([PY, "outils/migration.py", "--jeu", "preuves/phase-0/jeu-or.csv", "--archive", str(arch), "--sortie", str(out), "--recherche-seule"])
    crit("5", "migration : mêmes sources (recherche) 10/10", o.strip()[-60:], c == 0)
    c, o = run(["gitleaks", "detect", "--source", ".", "--redact", "--no-banner", "--config", "outils/gitleaks.toml"])
    crit("5", "gitleaks 0 fuite", o.strip()[-100:], c == 0)
    shutil.rmtree(tmp, ignore_errors=True)


PHASES = {"0": p0, "1": p1, "2": p2, "3": p3, "3b": p3b, "4": p4, "5": p5}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    complet = "--complet" in sys.argv
    cible = args[0] if args else "tout"
    liste = list(PHASES) if cible == "tout" else [cible]
    for p in liste:
        if p not in PHASES:
            print(f"phase {p} : pas de rejeu léger (phases 6 et 7 non faites à ce jour)")
            continue
        PHASES[p]()
    if complet:
        sortie = R / "preuves" / f"rejeu-eval-{datetime.date.today()}"
        c, o = run([PY, "outils/evaluer.py", "--jeu", "preuves/phase-0/jeu-or.csv", "--sortie", str(sortie)], timeout=7200)
        crit("4", "évaluation complète (--complet) code 0", f"code {c}", c == 0)
    bilan, ok = {}, True
    for p in liste:
        if p not in PHASES:
            continue
        mes = [x for x in cr if x["phase"] == p and "FAIL attendu" not in x["critere"]]
        seuil = [x for x in cr if x["phase"] == p and "FAIL attendu" in x["critere"]]
        obtenu = "PASS" if all(x["resultat"] == "PASS" for x in mes + seuil) else ("PARTIEL" if all(x["resultat"] == "PASS" for x in mes) else "FAIL")
        bilan[p] = {"obtenu": obtenu, "attendu": ATTENDU[p], "conforme": obtenu == ATTENDU[p]}
        ok &= obtenu == ATTENDU[p]
    tout_pass = bool(bilan) and all(b["obtenu"] == "PASS" for b in bilan.values())
    sortie = {"date": datetime.datetime.now().isoformat(timespec="seconds"), "criteres": cr, "phases": bilan, "global": "OK" if ok else "ECART", "tout_pass": tout_pass}
    f = R / "preuves" / f"rejeu-{datetime.date.today()}.json"
    f.write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")
    for p, b in bilan.items():
        print(f"phase {p} : obtenu {b['obtenu']}, attendu {b['attendu']}")
    print(sortie["global"], str(f))
    return 0 if tout_pass else 1


if __name__ == "__main__":
    sys.exit(main())
