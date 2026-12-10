# Phase 0 : Cadrage

[Index](../index.md)

## But
Cadrer : inventaire du corpus, comparaison de 2 modèles de vision sur 20 pages, sources, jeu d'or, décision sur le skill.

## Fait et métriques réelles
- Inventaire : 28276 fichiers = `find` ; 40 pris en charge, 28207 dossier_code, 19 extension, 10 cache.
- Vision sur 20 pages : tesseract 0,9699, qwen 0,9989.
- Jeu d'or : 33 lignes (23 texte, 5 image, 5 hors corpus). 8 sources.

## Preuve
Dossier : `preuves/phase-0/`

## Verdict officiel
PASS. Source : `00-DIRECTION/phase-0-verdict.md`.

<!-- code-determinant:debut -->
## Code déterminant

Emplacement : `outils/inventaire.py:12-29`

```python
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
```

Explication : Chaque fichier reçoit un statut et une raison : exclu, illisible ou pris en charge. Rien n'est jeté en silence, tout est compté, c'est ce qui permet de dire 28276 fichiers égaux à `find`.

<!-- code-determinant:fin -->
