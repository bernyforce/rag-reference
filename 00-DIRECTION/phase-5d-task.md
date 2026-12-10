# Phase 5d : correction C8 (tentative 3 sur 3, dernière)

Source : `00-DIRECTION/phase-5c-verdict.md` (FAIL C8 seul).

## Cible autorisée
- `outils/docs_gen.py` seulement, puis sa régénération de `docs/modules/index.md` et `.html`.
- Preuves dans `preuves/phase-5/corr3/`. Rapport `00-DIRECTION/phase-5d-report.md`.

## Interdits
Tout autre fichier, `docs/video/`, commit, push. Sauvegarde `safe-backup.py` avant de modifier.

## Correction
`docs_gen.py` doit inclure le module `interface` dans la liste des modules et écrire son lien dans les index. La page `docs/modules/interface.*` existante ne doit pas être écrasée par une page plus pauvre.

## Critères
- D1 : lancer `docs_gen.py` deux fois de suite, le lien interface est présent dans `index.md` et `index.html` après chaque passage → `d1.txt`.
- D2 : `md5` de `docs/modules/interface.md` identique avant et après la régénération, ou contenu au moins aussi complet → `d2.txt`.
- D3 : `python -m unittest` code 0 → `d3.log`.
