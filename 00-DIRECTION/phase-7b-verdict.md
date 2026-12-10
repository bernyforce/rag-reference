# Verdict phase 7b (vérificateur)
Clone neuf : scratchpad/froid-verif2 (base 78ab748 + fichiers du rapport 7).
- N1 PASS : install.sh puis `./rejouer.sh tout` : 0,1,2,3b,5 PASS ; 3,4 PARTIEL ; code 1 (preuves/phase-7/verif2/n1-tout.log).
- N2 PASS : amorçage gardé par `[ -z "$(ls -A data/collections)" ]` ; worktree (2 entrées) : `./rejouer.sh 2` PASS, code 0, sans amorçage (n2.log).
- N3 PASS : REJOUER.md dit code 1 attendu et `.venv/bin/python`.
- N4 PASS : 8 modèles port 8000 et 4 port 11434, identiques aux réponses en direct.
- N5 PASS : diff limité aux fichiers validés plus rejouer.sh et REJOUER.md ; rejeu-2026-12-10.json JSON valide.
Réserve : install.sh doit précéder `tout` (venv), déjà dans REJOUER.md.
Global : PASS
