# Phase 4b : Essai vision sur toutes les images (T4)

[Index](../index.md)

## But
Mesurer l'effet de `vision_toujours`.

## Fait et métriques réelles
- Avant : fidélité 0,9643, citations 0,8929, refus 1,0.
- Après T4 : 0,8214 / 0,8214 / 1,0.
- T4 rejetée, index et config restaurés. Pas de verdict du vérificateur dans le dépôt (rapport de l'exécutant seulement).

## Preuve
Dossier : `preuves/phase-4b/`

## Verdict officiel
T4 rejetée (rapport exécutant, `phase-4b-report.md`). Source : `00-DIRECTION/phase-4b-report.md`.

<!-- code-determinant:debut -->
## Code déterminant

Emplacement : `rag/vision.py:45-55`

```python
    b = config.modeles().get("vision") or {}
    if b.get("actif"):
        try:
            toujours = bool(reglages.get("vision_toujours", False))
            avec_texte = toujours or len(texte) < reglages["vision_si_ocr_moins_de"]
            t2, desc = _analyser(chemin_image, avec_texte)
            if toujours:
                ocr_texte, texte = texte, t2
            elif avec_texte and t2:
                texte = t2
            modele = b["modele"]
```

Explication : Avec `vision_toujours`, le modèle de vision relit TOUTES les images, même quand tesseract a déjà du texte. Mesuré : moins bon (0,8214), donc rejeté.

<!-- code-determinant:fin -->
