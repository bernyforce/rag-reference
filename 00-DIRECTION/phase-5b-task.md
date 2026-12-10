# Phase 5b : mandat de l'exécutant (correctifs avant vérification de la phase 5)
Rapport : `00-DIRECTION/phase-5-report.md` (le rapport de phase 5 manquant, complété par ces correctifs). Signe début et fin (`--role executant`). Sauvegarde safe-backup.py avant modification. Pas de push.

Constats du planificateur sur le commit 39f076d (non poussé) :
A. Données personnelles suivies par git : 10 fichiers contiennent le chemin Drive avec l'adresse courriel (`git grep -l bernynoussi`), et deux index `.db` (`preuves/phase-4/index-1200/*.db`) contiennent le texte du corpus, dont un CV et une reconnaissance de dette.
B. `rejouer.sh tout` sort en code 0 alors que les phases 3 et 4 sont PARTIEL. Exigence : code 0 seulement si tout est PASS.

Correctifs :
1. Retire de git (pas du disque) tous les `*.db`, `*.sqlite` et tout fichier de preuves contenant du texte extrait du corpus ; ajoute `*.db *.sqlite preuves/**/index-*/` à `.gitignore`.
2. Dans tous les fichiers suivis, remplace le chemin absolu du corpus par `$CORPUS` (et documente dans REJOUER.md : `export CORPUS="<chemin du dossier Aut. 2026>"`). Les scripts lisent `CORPUS` dans l'environnement. Vérifie : `git grep -c bernynoussi` vide.
3. `rejouer.sh` : code 0 seulement si toutes les phases rejouées sont PASS ; code 1 si au moins une est PARTIEL ou FAIL. La sortie JSON garde le détail par phase. Mets REJOUER.md et docs à jour (le rejeu actuel doit sortir en 1, honnêtement).
4. Réécris le commit 39f076d pour qu'aucune donnée personnelle ne reste dans l'historique : `git reset --soft 5f857dd`, puis un seul commit propre (même identité, aucune mention d'agent). Vérifie : `git log -p | grep -c bernynoussi` = 0 et `git log --stat | grep -cE "\.db"` = 0.
5. gitleaks sur le dépôt et sur l'historique (`gitleaks detect --source . --redact`), 0 fuite -> `preuves/phase-5/gitleaks.txt`.
6. `dossiers.yaml` hors git avec `dossiers.example.yaml` : décision retenue, ajoute-la au journal de décisions.
Interdits : pas de push, pas de suppression sur disque des preuves, corpus intact.
