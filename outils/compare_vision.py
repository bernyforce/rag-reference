#!/usr/bin/env python3
"""Compare tesseract et Qwen4-35B sur 20 pages PDF avec couche texte.
Regle de choix des pages : PDF du corpus tries par nom de fichier, sauf documents personnels
(Lettre_de_recherche, Respect_de_lentente) ; pages dans l'ordre ; on garde celles dont pypdf donne >= 200 caracteres ; les 20 premieres.
Usage: compare_vision.py <corpus> <sous-ensemble.txt> <sortie.json> <dossier_png_temp>"""
import sys, os, re, json, time, subprocess, base64, unicodedata, urllib.request, glob
import pypdf
corpus, sub, out, tmp = sys.argv[1:5]
os.makedirs(tmp, exist_ok=True)
def mots(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return set(re.findall(r"[a-z]{3,}", t))
pdfs = sorted([l.strip() for l in open(sub) if l.strip().endswith(".pdf") and not re.search(r"Lettre_de_recherche|Respect_de_lentente", l)], key=lambda p: os.path.basename(p))
pages = []
for rel in pdfs:
    r = pypdf.PdfReader(os.path.join(corpus, rel))
    for i, p in enumerate(r.pages, 1):
        t = p.extract_text() or ""
        if len(t) >= 200: pages.append((rel, i, t))
        if len(pages) == 20: break
    if len(pages) == 20: break
def qwen(png):
    b = base64.b64encode(open(png, "rb").read()).decode()
    body = {"model": "Qwen4-35B-A3B-UD-Q4_K_M", "temperature": 0, "max_tokens": 3000, "chat_template_kwargs": {"enable_thinking": False},
            "messages": [{"role": "user", "content": [{"type": "text", "text": "Recopie tout le texte visible sur cette image, sans rien ajouter."},
                                                        {"type": "image_url", "image_url": {"url": "data:image/png;base64," + b}}]}]}
    rq = urllib.request.Request("http://127.0.0.1:8000/v1/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(rq, timeout=600))["choices"][0]["message"]["content"]
res = []; dur = {"tesseract": 0.0, "qwen": 0.0}
for k, (rel, n, t) in enumerate(pages):
    pref = os.path.join(tmp, f"p{k:02d}")
    subprocess.run(["pdftoppm", "-r", "110", "-png", "-f", str(n), "-l", str(n), "-singlefile", os.path.join(corpus, rel), pref], check=True)
    png = pref + ".png"; v = mots(t)
    t0 = time.time(); a = subprocess.run(["tesseract", png, "-", "-l", "fra+eng"], capture_output=True, text=True).stdout; dur["tesseract"] += time.time() - t0
    t0 = time.time()
    try: b = qwen(png)
    except Exception as e: b = ""; print("erreur qwen", k, e, file=sys.stderr)
    dur["qwen"] += time.time() - t0
    sc = lambda x: round(len(v & mots(x)) / max(1, len(v)), 4)
    res.append({"fichier": rel, "page": n, "mots_verite": len(v), "tesseract": sc(a), "qwen": sc(b)})
    print(k, res[-1]["tesseract"], res[-1]["qwen"], flush=True)
ma = sum(r["tesseract"] for r in res) / len(res); mb = sum(r["qwen"] for r in res) / len(res)
dec = ("Qwen retenu pour OCR et description" if mb >= ma - 0.05 else "tesseract pour l'OCR, Qwen seulement pour la description")
json.dump({"regle_decision": "Qwen retenu si moyenne >= moyenne tesseract - 0.05, sinon tesseract pour l'OCR et Qwen pour la description",
           "n_pages": len(res), "moyenne_tesseract": round(ma, 4), "moyenne_qwen": round(mb, 4), "duree_s": {k: round(v, 1) for k, v in dur.items()},
           "decision": dec, "pages": res}, open(out, "w"), indent=1, ensure_ascii=False)
print(ma, mb, dec)
