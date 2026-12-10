# Vérification phase 6b

Remesure F1 à F4 de `00-DIRECTION/phase-6b-task.md` toi-même.
Contrôle en plus :
- G5 : vérité. Phase 3 a été classée PARTIEL par le coordinateur (seuil citations non atteint) et phase 4 est PARTIEL. Tout texte du script ou des sous-titres qui dit « phase 3 PASS » (même « avec écarts ») est un FAIL G5. Liste chaque verdict annoncé par phase et compare.
- G6 : l'exécutant a modifié les scènes 7 et 9 : seules ces scènes ont changé (compare avec `.backups/`).
- G7 : `/bin/bash -n docs/video/fabriquer.sh` code 0.
Règle : tu ne fermes pas la checklist et tu ne modifies rien hors `preuves/phase-6/verif2/` et ton verdict `00-DIRECTION/phase-6b-verdict.md` (chemin absolu dans `--paths`).
