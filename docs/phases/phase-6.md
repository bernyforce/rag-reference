# Phase 6 : Vidéo explicative

[Index](../index.md)

## But
8 scènes, 8 à 12 minutes, sous-titres .srt.

## Fait et métriques réelles
- Verdict de la 3e tentative (6c) : PASS, H1 à H5, I6, I7 remesurés. Réserve : H2 contrôlé à l'oeil (tableau du script l.135-140, cues 131-136 du .srt).
- Vidéo muette 1920x1080, durée 600,818 s, 9 chapitres, 136 cues sous-titres, 0 chevauchement (H3, H4).
- Vidéo : `docs/video/sortie/rag-reference.mp4` (hors dépôt, régénérable par `docs/video/fabriquer.sh`). Sous-titres : `docs/video/sous-titres.srt`.
- Mesures : `preuves/phase-6/verif3/mesures.txt`.

## Preuve
Dossier : `preuves/phase-6/`

## Verdict officiel
PASS (3e tentative). Source : `00-DIRECTION/phase-6c-verdict.md`.

<!-- code-determinant:debut -->
## Code déterminant

Emplacement : `docs/video/montage.py:20-26`

```python
def lire_script():
    scenes, cur = [], None
    for ligne in (HERE / "script.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"## Scène (\d+) : (.*)", ligne)
        if m:
            cur = {"n": int(m.group(1)), "titre": m.group(2), "images": [], "narration": [], "commande": "", "preuve": ""}
            scenes.append(cur)
```

Explication : La vidéo part d'un seul fichier, `script.md`. Chaque titre « Scène N » ouvre une scène avec ses images et sa narration : on refait la vidéo en relançant le script.

<!-- code-determinant:fin -->
