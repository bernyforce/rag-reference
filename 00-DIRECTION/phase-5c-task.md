# Phase 5c : corrections après verdict FAIL (tentative 2 sur 3)

Source : `00-DIRECTION/phase-5-verdict.md`.

## Cibles autorisées
- `modeles.yaml`, `install.sh`, `rejouer.sh`, `REJOUER.md`, `rag/cli.py` (si besoin), `docs/modules/interface.md` et `.html` (création), `docs/modules/index.md` et `.html`, `preuves/phase-5/corr/`.

## Interdits
- Corpus, verdicts, `preuves/phase-0/jeu-or.csv`, `docs/video/`, commit, push, kill -9, sudo.
- Sauvegarde `safe-backup.py` avant chaque modification de fichier existant.

## Corrections
1. `modeles.yaml` bloc reponse : `base_url` passe à `http://127.0.0.1:8000/v1` (8104 ne répond pas, 8000 répond 200).
2. `install.sh` : un serveur de modèle injoignable donne un avertissement clair, pas un code 1 ; le code 1 reste pour une dépendance Python ou système manquante.
3. `rejouer.sh` sur clone propre : crée `data/` si absent et, sans `dossiers.yaml`, marque les phases qui demandent le corpus « NON_REJOUABLE_SANS_CORPUS » au lieu de planter.
4. Page `docs/modules/interface.md` et `.html` (5 thèmes, retour en haut), lien depuis l'index des modules.

## Critères binaires et preuves
- C1 : `curl` sur le base_url du bloc reponse = 200 → `preuves/phase-5/corr/c1.txt`.
- C2 : clone propre, `./install.sh` code 0 → `c2.log` avec code.
- C3 : clone propre, `./rejouer.sh tout` ne plante pas (pas de trace Python), JSON écrit → `c3.log`.
- C4 : worktree, `./rejouer.sh tout` produit un JSON où 0,1,2,3b,5 valent PASS → `c4.json`.
- C5 : `test -s docs/modules/interface.html` et lien présent dans l'index → `c5.txt`.
- C6 : tests `python -m unittest` code 0 → `c6.log`.

Rapport : `00-DIRECTION/phase-5c-report.md`. Signature ledger start et end, rôle executant.
