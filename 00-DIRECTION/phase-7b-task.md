# Phase 7b : rejeu à froid en un seul passage (tentative 2 sur 3)

Source : `00-DIRECTION/phase-7-verdict.md`.

## Cibles autorisées
`rejouer.sh`, `REJOUER.md`, `preuves/phase-7/corr/`, rapport `00-DIRECTION/phase-7b-report.md`. Sauvegarde `safe-backup.py` avant modification.

## Corrections
1. `rejouer.sh`, phase 2 : si l'index est absent, faire d'abord un `update` d'amorçage, puis mesurer le second `update` (traites=0), connect et disconnect. Un seul passage de `tout` doit suffire sur clone neuf.
2. `REJOUER.md` : dire que le code de sortie 1 est attendu tant que les phases 3 et 4 sont PARTIEL, et que les tests se lancent avec `.venv/bin/python`.
3. Mémoire : ne rien inventer pour « avant ». Ajouter dans le rapport la liste complète actuelle (port 8000 et 11434) dans `preuves/phase-7/corr/memoire-complete.json` pour servir de référence future. K4 reste PARTIEL, c'est un fait, pas à corriger.

## Interdits
Corpus, verdicts, `docs/video/`, commit, push, décharger ou tuer un modèle.

## Critères
- M1 : clone neuf (copie des fichiers de travail comme en phase 7), un seul `./rejouer.sh tout` : 0,1,2,3b,5 PASS et 3,4 PARTIEL → `m1.json`.
- M2 : dans le worktree avec index existant, `./rejouer.sh 2` toujours PASS → `m2.log`.
- M3 : `REJOUER.md` contient les deux phrases du point 2 → `m3.txt`.
