# Phase 3 : mandat du vérificateur
VÉRIFICATEUR distinct. Dépôt : `/Users/bf/orca/workspaces/rag-reference/marron`. Signe le début : `--role verificateur --paths 00-DIRECTION/phase-3-verdict.md,preuves/phase-3/verificateur.log`. Verdict écrit par toi dans `00-DIRECTION/phase-3-verdict.md` (sinon `preuves/phase-3/verificateur.log`). Rejoue, ne crois pas le rapport.
1. Tests `.venv/bin/python -m unittest discover -s tests` code 0 ; `./rag.sh search "Flask" --json` rend du JSON valide.
2. Recalcule depuis `preuves/phase-3/**/resultats.jsonl` les métriques fidélité, citations, refus de chaque candidat et compare aux `metriques.json`.
3. Contrôle 5 lignes de citations ratées : la page or contient-elle la réponse, et la page citée aussi ? (dit si l'or est trop strict).
4. Choix vision : rejoue tesseract sur l'image de Q24 et Q28 et confirme que la réponse manque ; confirme que `modeles.yaml` reflète les choix et ne contient aucune clé.
5. Chaque décision du journal a 2 sources dans `docs/sources.md`.
Verdict : PASS si les mesures sont exactes et honnêtes, même si les seuils ne sont pas atteints (la phase 3 est un choix mesuré) ; liste les écarts.
