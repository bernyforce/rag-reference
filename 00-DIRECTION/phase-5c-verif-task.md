# Vérification phase 5c (tentative 2 sur 3)

Rejoue toi-même chaque critère C1 à C6 de `00-DIRECTION/phase-5c-task.md`, sans te fier à `phase-5c-report.md`.
Contrôle en plus :
- C7 : sur clone propre, `NON_REJOUABLE_SANS_CORPUS` n'apparaît que si `dossiers.yaml` est absent (fais un essai avec le fichier présent dans le worktree).
- C8 : `outils/docs_gen.py`, s'il est relancé, ne retire pas le lien vers interface (sinon l'écart est noté FAIL C8).
- C9 : gitleaks 0 fuite, aucun courriel dans les fichiers modifiés.
Preuves dans `preuves/phase-5/verif2/`. Verdict PASS, PARTIEL ou FAIL par critère, puis global, écrit par toi dans `00-DIRECTION/phase-5c-verdict.md` (chemin absolu déclaré dans `agent-sign.py start --role verificateur --paths`). Si le hook bloque, écris-le dans `preuves/phase-5/verif2/verificateur.log`.
