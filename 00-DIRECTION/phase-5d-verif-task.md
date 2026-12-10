# Vérification phase 5d (dernière tentative)

Rejoue D1, D2, D3 de `00-DIRECTION/phase-5d-task.md` sur une COPIE du dépôt (`git worktree` ou `cp -R` dans un dossier temporaire), jamais dans le worktree.
Contrôle aussi :
- V4 : `docs/modules/index.md` et `.html` du worktree ont le même md5 que ceux que régénère la copie (la restauration faite en 5c est bonne).
- V5 : `git diff --stat` ne touche que les cibles autorisées des tâches 5c et 5d (hors docs/video et 00-DIRECTION).
Preuves dans `preuves/phase-5/verif3/`. Verdict par critère et global (le PASS de phase 5 couvre aussi C1 à C7 et C9 déjà validés en 5c), écrit par toi dans `00-DIRECTION/phase-5d-verdict.md`, chemin absolu déclaré dans `--paths`.
