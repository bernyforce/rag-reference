# Phase 7 : rejeu à froid (tentative 1 sur 3)

Agent sans contexte. Seule source : `REJOUER.md` et `AGENTS.md` du clone.

## Étapes
1. `git clone /Users/bf/orca/workspaces/rag-reference/marron <scratch>/froid` (branche courante, état commité `78ab748`).
2. Copier dans le clone les fichiers de travail non commités suivants seulement : `modeles.yaml`, `install.sh`, `rejouer.sh`, `REJOUER.md`, `outils/docs_gen.py`, `docs/modules/`, `00-DIRECTION/phase-*-verdict.md` (ils seront commités ensuite). Note la liste dans le rapport.
3. Suivre `REJOUER.md` à la lettre : `./install.sh`, puis `cp` du `dossiers.yaml` du worktree, puis `./rejouer.sh tout`.
4. `python -m unittest discover -s tests` dans le clone.
5. Mémoire : `curl -s http://127.0.0.1:8000/v1/models` et `curl -s http://127.0.0.1:11434/api/tags` → `preuves/phase-7/memoire-apres.json` ; comparer la liste des modèles à `preuves/memoire-avant.json` (un modèle disparu = FAIL). Ne décharge rien, ne tue rien.

## Interdits
Aucune écriture dans le worktree hors `preuves/phase-7/` et `00-DIRECTION/phase-7-report.md`. Corpus en lecture seule. Pas de commit, pas de push, pas de sudo, pas de kill.

## Critères
- K1 : `install.sh` code 0 → `k1.log`.
- K2 : le JSON du rejeu à froid donne le même verdict par phase que le worktree (0,1,2,3b,5 PASS ; 3,4 PARTIEL) → `k2.json` + `k2-diff.txt`.
- K3 : 25 tests, code 0 → `k3.log`.
- K4 : aucun modèle disparu entre avant et après → `k4.txt`.
- K5 : `inventaire.csv` recréé par `outils/inventaire.py` dans le clone, comptes identiques au résumé JSON de phase 0 → `k5.txt`.
