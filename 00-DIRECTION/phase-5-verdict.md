# Verdict vérificateur phase 5 : FAIL

| # | Critère | Résultat | Preuve |
|---|---|---|---|
| 1 | Commit unique, auteur, secrets, gitleaks | PASS | 1 commit au-dessus de 5f857dd, auteur Bernard Feugang Noussi, aucun .db suivi, gitleaks no leaks, git grep adresse vide 0 |
| 2 | Clone propre + install.sh code 0 | FAIL | code 1 : bloc "reponse" 127.0.0.1:8104 refuse la connexion (preuves/phase-5/verif/inst.log) |
| 3 | rejouer.sh tout code 1, JSON cohérent | PARTIEL | Worktree : code 1, phases 0/1/2/3b/5 PASS, 3 et 4 PARTIEL, cohérent. Clone propre : plantage FileNotFoundError sur data/ (phase 2), data/ non suivi (rej.log) |
| 4 | Migration, 3 questions rejouées | PASS | Q01, Q05, Q24 : sources de migration.json incluses dans la recherche après import neuf (search plus large que ask) |
| 5 | Docs MD+HTML, liens, thèmes, contraste | PARTIEL | 60 liens, 0 cassé, 5 thèmes, #top, odtheme présents ; contraste void 9,11 recalculé depuis les couleurs mesurées, non remesuré en navigateur ; pas de page module pour rag/interface.py |
| 6 | Captures cockpit | PASS | 6 PNG (modèles + 5 thèmes), luminance 27 à 248, aucune noire |
| 7 | REJOUER.md | PASS | phases 0 à 7, commande + sortie + critère ; 6 et 7 déclarées non faites |

Écarts : (a) install.sh doit passer sans serveur 8104 allumé, ou la cause doit être documentée ; (b) rejouer.sh doit marcher sur clone propre (phase 2 sans data/) ; (c) module interface sans doc dédiée.
Note : 5 commits orca@users.noreply sont des refs refs/orca/checkpoints, hors branche.
