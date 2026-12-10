# Vérification phase 7b

Clone neuf à toi dans un dossier temporaire, même copie de fichiers de travail que `phase-7-report.md`. Ne lis le rapport de l'exécutant qu'après tes mesures.
- N1 : un seul `./rejouer.sh tout` : 0,1,2,3b,5 PASS ; 3,4 PARTIEL.
- N2 : l'amorçage de `rejouer.sh` ne se déclenche que si `data/collections` est vide (lis le code, puis teste dans le worktree : `./rejouer.sh 2` PASS sans réindexer tout le corpus).
- N3 : `REJOUER.md` annonce le code 1 attendu et `.venv/bin/python` pour les tests.
- N4 : `preuves/phase-7/corr/memoire-complete.json` liste au moins les modèles servis par 8000 et 11434 (compte-les).
- N5 : `git diff --stat` : seuls `rejouer.sh`, `REJOUER.md` changent en plus des fichiers déjà validés en phases 5 et 6 ; `preuves/rejeu-2026-12-10.json` réécrit est un JSON valide.
Verdict par critère et global dans `00-DIRECTION/phase-7b-verdict.md` (chemin absolu dans `--paths`), preuves dans `preuves/phase-7/verif2/`. Aucune checklist fermée, aucun modèle déchargé.
