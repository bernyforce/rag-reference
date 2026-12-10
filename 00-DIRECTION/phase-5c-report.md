# Rapport phase 5c (exécutant)

| Critère | Statut | Preuve |
|---|---|---|
| C1 | PASS (200) | preuves/phase-5/corr/c1.txt |
| C2 | PASS (code 0) | c2.log |
| C3 | PASS (pas de trace Python, JSON écrit, code 1 attendu, phases 2 et 5 NON_REJOUABLE_SANS_CORPUS) | c3.log, c3-rejeu.json |
| C4 | PASS (0, 1, 2, 3b, 5 = PASS) | c4.json |
| C5 | PASS | c5.txt |
| C6 | PASS (25 tests, code 0) | c6.log |

Fichiers modifiés (sauvegardés dans .backups/) : modeles.yaml, install.sh, rejouer.sh, REJOUER.md, docs/modules/index.md et .html. Créés : docs/modules/interface.md et .html. preuves/rejeu-2026-12-10.json réécrit par le rejeu C4 (sauvegardé).
Écarts à signaler :
- `outils/rejouer.py` n'est pas une cible autorisée : le marquage NON_REJOUABLE_SANS_CORPUS est fait dans `rejouer.sh` (enveloppe Python en ligne qui surcharge les phases 2 et 5 et met tout_pass à false).
- `outils/docs_gen.py` (hors périmètre) régénérerait docs/modules/index.* sans le lien interface : à corriger dans un prochain plan.
- Le lien est dans docs/modules/index (page du module index), lecture littérale de la tâche ; docs/index.md n'a pas été touché.
- Les phases 3 et 4 restent PARTIEL (conforme au verdict). gitleaks : 0 fuite.
