"""Mesure des modèles de vision Ollama en CPU seul (num_gpu=0) sur les images ratées par tesseract."""
import base64, json, subprocess, sys, time, urllib.request

def rss_ollama():
    out = subprocess.run(["ps", "-axo", "rss=,command="], capture_output=True, text=True).stdout
    return max([int(l.split()[0]) for l in out.splitlines() if "ollama" in l and "runner" in l or ("llama-server" in l and "Ollama.app" in l)] or [0])

modele, jeu = sys.argv[1], json.load(open(sys.argv[2]))
res = []
for q in jeu:
    img = base64.b64encode(open(q["chemin"], "rb").read()).decode()
    corps = {"model": modele, "stream": False, "keep_alive": "5m", "options": {"num_gpu": 0, "temperature": 0},
             "messages": [{"role": "user", "content": q["question"] + " Réponds brièvement.", "images": [img]}]}
    t = time.time()
    req = urllib.request.Request("http://127.0.0.1:11434/api/chat", json.dumps(corps).encode(), {"Content-Type": "application/json"})
    rep = json.loads(urllib.request.urlopen(req, timeout=1500).read())["message"]["content"]
    d = round(time.time() - t, 2)
    res.append({"id": q["id"], "attendue": q["attendue"], "reponse": rep[:300], "trouve": q["attendue"].lower() in rep.lower(), "duree_s": d, "rss_ko": rss_ollama()})
    print(json.dumps(res[-1], ensure_ascii=False), flush=True)
json.dump(res, open(sys.argv[3], "w"), ensure_ascii=False, indent=1)
