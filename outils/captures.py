#!/usr/bin/env python3
"""Captures headless réelles de chaque étape décisive (lot L3 du mandat explicabilité).
Usage : python3 outils/captures.py <dossier_demo>   (Playwright du python3 système, PIL du .venv pour la luminance).
Tout tourne sur le corpus de démonstration inventé (notebooks/demo-corpus), dans un environnement isolé
(RAG_DATA, RAG_DOSSIERS, RAG_MODELES dans <dossier_demo>) : le vrai modeles.yaml et le corpus du cours ne sont pas touchés.
Sorties : preuves/captures/*.png et preuves/captures/index.json."""
import datetime
import html
import json
import os
import shutil
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parent.parent
OUT = R / "preuves" / "captures"
PETIT = "qwen2.5:1.5b"
REQUIS = ["cockpit-question", "modeles-onglet", "actif-le", "bascule", "structure-fichiers",
          "cmd-connect", "cmd-update", "cmd-ask", "cmd-eval", "cmd-disconnect", "cmd-rejouer"] + \
         [f"phase-{p}" for p in ("0", "1", "2", "3", "3b", "4", "4b", "5", "6", "7")]
captures = []


def luminance(p):
    code = "import sys;from PIL import Image,ImageStat;print(ImageStat.Stat(Image.open(sys.argv[1]).convert('L')).mean[0])"
    return round(float(subprocess.run([str(R / ".venv/bin/python"), "-c", code, str(p)], capture_output=True, text=True, check=True).stdout), 2)


def noter(element, fichier, quoi):
    captures.append({"element": element, "fichier": str(fichier.relative_to(R)), "quoi": quoi, "luminance": luminance(fichier)})


def terminal(page, element, nom, cmd, env, cwd=R, timeout=1800):
    r = subprocess.run(cmd, shell=True, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout)
    texte = f"$ {cmd}\n{r.stdout}{r.stderr}[code de sortie {r.returncode}]"
    (OUT / f"{nom}.txt").write_text(texte, encoding="utf-8")
    page.set_content("<html><body style='margin:0;background:#0d1117'><pre style='color:#e6edf3;font:20px Menlo,monospace;"
                     f"padding:28px;white-space:pre-wrap;word-break:break-all'>{html.escape(texte)}</pre></body></html>")
    f = OUT / f"{nom}.png"
    page.screenshot(path=str(f), full_page=True)
    noter(element, f, f"sortie réelle de : {cmd}")
    return r


def main(demo):
    demo = Path(demo).resolve()
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.rmtree(demo, ignore_errors=True)
    demo.mkdir(parents=True)
    py = str(R / ".venv/bin/python")
    subprocess.run([py, str(R / "notebooks/demo-corpus/fabriquer.py"), str(demo / "corpus")], check=True)
    # Copie de modeles.yaml : seule l'adresse du rôle réponse pointe vers Ollama ; le modèle reste gemma-4-26B (absent d'Ollama).
    t = (R / "modeles.yaml").read_text(encoding="utf-8").replace("base_url: http://127.0.0.1:8000/v1", "base_url: http://127.0.0.1:11434/v1", 1)
    (demo / "modeles.yaml").write_text(t, encoding="utf-8")
    env = dict(os.environ, RAG_DATA=str(demo / "data"), RAG_DOSSIERS=str(demo / "dossiers.yaml"), RAG_MODELES=str(demo / "modeles.yaml"),
               JUGE_URL="http://127.0.0.1:11434/v1/chat/completions", JUGE_MODELE=PETIT)
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
    srv = subprocess.Popen([str(R / "rag.sh"), "serve", "--port", str(port)], cwd=R, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    base = f"http://127.0.0.1:{port}"
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(base + "/", timeout=1); break
            except Exception:
                time.sleep(0.2)
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1600, "height": 1000})
            # Structure des fichiers : carte + arborescence réelle
            pg.goto((R / "docs/carte-des-fichiers.html").as_uri()); pg.wait_for_timeout(300)
            f = OUT / "structure-carte.png"; pg.screenshot(path=str(f)); noter("structure-fichiers", f, "docs/carte-des-fichiers.html")
            terminal(pg, "structure-fichiers", "structure-arbre", "git ls-files | grep -v -e '^preuves/' -e '^data/' | cut -d/ -f1-2 | sort -u | head -n 40", env)
            # Commandes clés sur le corpus de démonstration
            terminal(pg, "cmd-connect", "cmd-connect", f"./rag.sh connect {demo / 'corpus'}", env)
            terminal(pg, "cmd-update", "cmd-update", "./rag.sh update", env)
            # Onglet Modèles avant bascule (gemma-4-26B absent d'Ollama : ne répond pas)
            pg.goto(base + "/"); pg.wait_for_timeout(800)
            pg.click("text=Modèles"); pg.wait_for_selector("text=Basculer"); pg.wait_for_timeout(1500)
            f = OUT / "modeles-onglet.png"; pg.screenshot(path=str(f), full_page=True)
            noter("modeles-onglet", f, "onglet Modèles : modèle actif, état, mémoire, boutons charger/décharger")
            # Bascule du rôle réponse vers le petit modèle, par le formulaire du cockpit
            carte = pg.locator("div.card", has_text="reponse :").first
            carte.locator("input[name=modele]").fill(PETIT)
            carte.locator("text=Basculer").click(); pg.wait_for_timeout(2500)
            f = OUT / "bascule.png"; pg.screenshot(path=str(f), full_page=True)
            noter("bascule", f, f"bascule du rôle reponse vers {PETIT} depuis le cockpit")
            # Requête « actif le » à l'instant présent
            pg.fill("input[name=date]", datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S"))
            pg.click("text=Voir"); pg.wait_for_timeout(1000)
            pg.locator("#actif").scroll_into_view_if_needed()
            f = OUT / "actif-le.png"; pg.screenshot(path=str(f), full_page=True)
            noter("actif-le", f, "requête « actif le » : modèle actif par rôle à une date")
            # Onglet Question
            pg.click("text=Question"); pg.wait_for_selector("input[name=q]")
            pg.fill("input[name=q]", "Quand la serre ouvre-t-elle ?"); pg.click("text=Demander")
            pg.wait_for_selector("text=Sources", timeout=120000); pg.wait_for_timeout(300)
            f = OUT / "cockpit-question.png"; pg.screenshot(path=str(f), full_page=True)
            noter("cockpit-question", f, "onglet Question : réponse citée et sources (fichier, page)")
            terminal(pg, "cmd-ask", "cmd-ask", "./rag.sh ask \"Quelle est la date de la corvée d'automne ?\" --json", env)
            terminal(pg, "cmd-eval", "cmd-eval", f".venv/bin/python outils/evaluer.py --jeu notebooks/demo-corpus/jeu-demo.csv --sortie {demo / 'eval'}", env)
            terminal(pg, "cmd-disconnect", "cmd-disconnect", f"./rag.sh disconnect {demo / 'corpus'} && ./rag.sh status", env)
            terminal(pg, "cmd-rejouer", "cmd-rejouer", "./rejouer.sh 1 2>&1 | tail -n 12", dict(os.environ))
            # Une capture par phase : la section « Code déterminant » de docs/phases/phase-N.html
            for ph in ("0", "1", "2", "3", "3b", "4", "4b", "5", "6", "7"):
                pg.goto((R / f"docs/phases/phase-{ph}.html").as_uri()); pg.wait_for_timeout(200)
                pg.locator("h2", has_text="Code déterminant").scroll_into_view_if_needed()
                f = OUT / f"phase-{ph}.png"; pg.screenshot(path=str(f))
                noter(f"phase-{ph}", f, f"docs/phases/phase-{ph}.html, section Code déterminant")
            b.close()
    finally:
        srv.terminate()
    (OUT / "index.json").write_text(json.dumps({"genere": datetime.datetime.now().isoformat(timespec="seconds"),
                                                "elements_requis": REQUIS, "captures": captures}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(captures)} captures dans {OUT.relative_to(R)}")


if __name__ == "__main__":
    main(sys.argv[1])
