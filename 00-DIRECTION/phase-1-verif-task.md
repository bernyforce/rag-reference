# Phase 1 : mandat du vérificateur
Tu es le VÉRIFICATEUR, distinct de l'exécutant. Dépôt : `/Users/bf/orca/workspaces/rag-reference/marron`. Signe début et fin avec agent-sign.py (`--role verificateur`) ; si un hook bloque la fin, note-le.
Critères binaires (commande rejouée, sortie courte, PASS ou FAIL) :
1. `.venv/bin/python -m unittest discover -s tests -v` code 0, au moins 14 tests, dont bascule de modèle par rôle, plug and play, export/import.
2. Chaque module listé dans `00-DIRECTION/phase-1-task.md` existe et n'importe aucun paquet hors liste autorisée (grep des imports).
3. Aucun appel réseau hors `rag/client.py` (grep urllib/requests dans rag/).
4. `modeles.yaml` ne contient aucune clé, seulement des noms de variables (`cle_env`).
5. Lis le code de `update` : retrait des fichiers disparus, refus sans `--full` si l'embedding change, journal des illisibles. Signale tout défaut avec fichier:ligne.
6. `bash -n install.sh` et absence de `sudo`.
7. `gitleaks detect --no-git --source . --redact` sans fuite (exclure .venv).
Sortie : `00-DIRECTION/phase-1-verdict.md` (tableau puis verdict global), brut dans `preuves/phase-1/verif/`. Ne modifie aucun code.
