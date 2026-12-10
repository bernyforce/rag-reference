#!/usr/bin/env python3
"""Inventaire du corpus (lecture seule). Usage: inventaire.py [<corpus>] <dossier_sortie> (sans <corpus> : variable d'environnement CORPUS)"""
import os, sys, csv, json, subprocess
from concurrent.futures import ThreadPoolExecutor
CODE = {".venv","venv","env","site-packages","node_modules",".git","__pycache__",".dvc","dist","build",".ipynb_checkpoints"}
EXT = {".pdf",".docx",".pptx",".md",".txt",".png",".jpg",".jpeg"}
MAX = 50*1024*1024
def lire(p, tout):
    with open(p,"rb") as f:
        if not tout: f.read(4096); return
        while f.read(1<<20): pass
def classer(args):
    rel, full = args
    parts = rel.split(os.sep)
    nom = parts[-1]
    ext = os.path.splitext(nom)[1].lower()
    try: taille = os.lstat(full).st_size
    except OSError as e: return (rel,ext,-1,"illisible","erreur_"+type(e).__name__,)
    if any(c in CODE for c in parts[:-1]) or nom in CODE: return (rel,ext,taille,"exclu","dossier_code")
    def sonde(tout):
        try: lire(full,tout); return None
        except Exception as e: return type(e).__name__
    if nom.startswith(".") or nom.startswith("~$"): sonde(False); return (rel,ext,taille,"exclu","cache")
    if ext not in EXT: sonde(False); return (rel,ext,taille,"exclu","extension")
    if taille == 0: return (rel,ext,taille,"illisible","vide")
    if taille > MAX: sonde(False); return (rel,ext,taille,"exclu","taille")
    err = sonde(True)
    if err: return (rel,ext,taille,"illisible","erreur_"+err)
    return (rel,ext,taille,"pris_en_charge","")
def main():
    corpus, out = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else (os.environ["CORPUS"], sys.argv[1])
    items=[]; liens=0
    for r,d,fs in os.walk(corpus, followlinks=False):
        for n in fs:
            full=os.path.join(r,n)
            if os.path.islink(full): liens+=1; continue  # find -type f ne compte pas les liens
            items.append((os.path.relpath(full,corpus),full))
    with ThreadPoolExecutor(16) as ex: rows=list(ex.map(classer, items))
    rows.sort(key=lambda x:x[0])
    with open(os.path.join(out,"inventaire.csv"),"w",newline="") as f:
        w=csv.writer(f); w.writerow(["chemin_relatif","extension","taille","statut","raison"]); w.writerows(rows)
    st,ra={},{}
    for r in rows:
        st[r[3]]=st.get(r[3],0)+1; k=r[3]+":"+r[4]; ra[k]=ra.get(k,0)+1
    tf=int(subprocess.run(f'find "{corpus}" -type f | wc -l',shell=True,capture_output=True,text=True).stdout.strip())
    json.dump({"total":len(rows),"par_statut":st,"par_statut_raison":ra,"total_find":tf,"liens_symboliques_ignores":liens,"critere_total_egal_find":len(rows)==tf},open(os.path.join(out,"inventaire-resume.json"),"w"),indent=1,ensure_ascii=False)
    ok=sorted(r[0] for r in rows if r[3]=="pris_en_charge")
    with open(os.path.join(out,"sous-ensemble.txt"),"w") as f: f.write("\n".join(ok[:200])+"\n")
    print(len(rows),tf,st)
main()
