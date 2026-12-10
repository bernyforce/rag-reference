# Livraison finale b : retirer l'inventaire de phase 7

Constat (vérificateur) : `git ls-files` montre `preuves/phase-7/inv/inventaire.csv` et `preuves/phase-7/inv/sous-ensemble.txt` dans le commit 3d0b01c. Ils portent des noms de fichiers personnels.

## Actions
1. `git rm --cached -r preuves/phase-7/inv/` (fichiers gardés sur disque), ajout de `preuves/**/inventaire.csv` et `preuves/**/sous-ensemble.txt` au `.gitignore` (sauvegarde avant).
2. `git commit --amend --no-edit` (rien n'est poussé), auteur inchangé, aucun trailer.
3. Preuves dans `preuves/final/b/` : `git ls-files | grep -cE "inventaire.csv|sous-ensemble.txt"` = 0 ; `git show --stat HEAD` ; gitleaks 0.
Rapport : ajouter une section « b » à `00-DIRECTION/final-report.md`. Pas de push.
