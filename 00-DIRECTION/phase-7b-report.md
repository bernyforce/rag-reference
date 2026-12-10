# Phase 7b : rapport exécutant (tentative 2)
Clone neuf : scratchpad/froid-7b, base 78ab748, mêmes fichiers que phase 7 (modeles.yaml, install.sh, rejouer.sh, REJOUER.md, outils/docs_gen.py, docs/modules/, verdicts, dossiers.yaml). Sauvegardes dans .backups/.
- Écart : la logique de phase 2 est dans outils/rejouer.py (hors cibles). Correction faite dans rejouer.sh : update d'amorçage avant le lancement si data/collections est vide (cibles tout ou 2).
- M1 : install code 0, un seul `./rejouer.sh tout` : 0,1,2,3b,5 PASS ; 3,4 PARTIEL ; code 1 attendu (preuves/phase-7/corr/m1.json, m1.log).
- M2 : worktree, `./rejouer.sh 2` PASS, code 0 (m2.log). Note : réécrit preuves/rejeu-2026-12-10.json du worktree.
- M3 : REJOUER.md contient les deux phrases (m3.txt).
- Mémoire : memoire-complete.json écrit (8 modèles port 8000, 4 port 11434). K4 reste PARTIEL.
Aucun commit, aucun déchargement.
