#!/usr/bin/env python3
"""Captures headless du cockpit (onglet Modèles, 5 thèmes) et contraste WCAG du lien « Retour en haut » (couleurs lues par getComputedStyle).
Usage : python3 outils/capture_cockpit.py  (Playwright du python3 système). Sorties : preuves/phase-5/cockpit/*.png, preuves/phase-5/contraste.json"""
import json
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import sync_playwright

R = Path(__file__).resolve().parent.parent
THEMES = ["win98", "winxp", "macos", "linuxmint", "void"]
JS_COULEURS = """() => {
  const a = [...document.querySelectorAll('a')].find(x => x.textContent.trim() === 'Retour en haut');
  const m = s => (s.match(/[\\d.]+/g) || []).map(Number);
  let el = a, bg = [0,0,0,0];
  while (el) { const c = m(getComputedStyle(el).backgroundColor); if (c.length < 4) c.push(1); if (c[3] > 0) { bg = c; break; } el = el.parentElement; }
  return {fg: m(getComputedStyle(a).color).slice(0,3), bg: bg.slice(0,3), visible: a.getBoundingClientRect().height > 0};
}"""


def lum(c):
    f = [(v / 255) / 12.92 if v / 255 <= 0.03928 else (((v / 255) + 0.055) / 1.055) ** 2.4 for v in c]
    return 0.2126 * f[0] + 0.7152 * f[1] + 0.0722 * f[2]


def rapport(fg, bg):
    a, b = sorted((lum(fg), lum(bg)), reverse=True)
    return round((a + 0.05) / (b + 0.05), 2)


def main():
    s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
    srv = subprocess.Popen([str(R / "rag.sh"), "serve", "--port", str(port)], cwd=R, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    sortie = R / "preuves/phase-5/cockpit"; sortie.mkdir(parents=True, exist_ok=True)
    mesures = []
    try:
        for _ in range(50):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=1).read(1); break
            except Exception:
                time.sleep(0.2)
        pages = [("cockpit", f"http://127.0.0.1:{port}/")] + [(f"docs-{n}", (R / "docs" / n).as_uri()) for n in ("index.html", "rapport-final.html", "modules/cockpit.html", "phases/phase-5.html")]
        with sync_playwright() as pw:
            nav = pw.chromium.launch()
            for nom, url in pages:
                for th in THEMES:
                    pg = nav.new_page(viewport={"width": 1100, "height": 900})
                    pg.goto(url)
                    pg.evaluate(f"setTheme('{th}')")
                    if nom == "cockpit":
                        pg.click("text=Modèles")
                        pg.wait_for_selector(".card", timeout=15000)
                        pg.fill("input[name=date]", "2026-12-10T12:00:00")
                        pg.click("text=Voir")
                        pg.wait_for_timeout(800)
                        if th == "macos":
                            pg.screenshot(path=str(sortie / "modeles.png"), full_page=True)
                        pg.screenshot(path=str(sortie / f"theme-{th}.png"), full_page=True)
                    c = pg.evaluate(JS_COULEURS)
                    r = rapport(c["fg"], c["bg"])
                    mesures.append({"page": nom, "theme": th, "couleur_lien": c["fg"], "fond": c["bg"], "rapport": r, "PASS": r >= 4.5 and c["visible"]})
                    pg.close()
            nav.close()
    finally:
        srv.terminate()
    res = {"seuil": 4.5, "methode": "WCAG 2.x, couleurs lues par getComputedStyle (lien et premier fond opaque ancêtre)", "mesures": mesures,
           "minimum": min(m["rapport"] for m in mesures), "PASS": all(m["PASS"] for m in mesures)}
    (R / "preuves/phase-5/contraste.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("PASS" if res["PASS"] else "FAIL", "minimum", res["minimum"])
    return 0 if res["PASS"] else 1


if __name__ == "__main__":
    sys.exit(main())
