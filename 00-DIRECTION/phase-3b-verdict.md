# Verdict phase 3b : PASS
| # | Critère | Preuve | Résultat |
|---|---|---|---|
| 1 | test_cockpit (4) + suite (25), code 0 | preuves/phase-3b/verif/t1.log, t-all.log | PASS |
| 2 | serve port libre, 5 routes 200, capture, arrêt | cockpit.png (24 Ko), aucun port ouvert après arrêt | PASS |
| 3 | actif le date (journal copie) : fév=A, avr=B | curl /fragment/actif | PASS |
| 4 | bascule sur copie RAG_MODELES : modele: Ztest, .bak créé, journal ajouté, vrai modeles.yaml sha inchangé | curl POST /bascule | PASS |
| 5 | 5 thèmes appliqués (data-theme), bind 127.0.0.1 (cockpit.py:334), aucun kill -9/sudo (grep vide) | Playwright + grep | PASS |
