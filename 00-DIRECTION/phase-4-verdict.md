# Phase 4 : verdict du vérificateur
Verdict : PARTIEL (citations 0,8929 < 0,95).
1. Recalcul sur resultats.jsonl : phase-4/final fidélité 0,9643 (hors : Q28), citations 0,8929 (Q11 Q12 Q28), refus 1,0 ; phase-4b/final 0,8214 / 0,8214 / 1,0. Identique aux metriques.json. Seuils : fidélité PASS, refus PASS, citations FAIL.
2. Q11 refusée : p14 dit « Prévoir un plan B » sans la liste (autre source, périmètre réduit, solution non IA), qui n'est qu'en p7. Q12 refusée : p21 décrit le cadre de l'équipe, la définition de Kanban (visualisation et pilotage du flux) est en p6 ; changer l'or pour coller au système serait truquer. jeu-or.csv et jeu-or-historique.csv inchangés.
3. Citations avec ma décision : 0,8929 (aucun changement). Reste Q28 : refus alors que l'image est indexée.
4. demo.md : 10 questions, Q24 a une source image ; ouvert Q06 p8, Q05 p7, Q24 theme_win98.png (Windows 98) : confirmés. OK.
5. Journal : ECHEC. T1 (source #16 seule, et #16 vise llama-server ailleurs), T2 et T3 (« — ») n'ont pas 2 sources et ne sont pas marqués annulés ; T4 a 2 sources.
6. Tests : 21 OK, code 0 avec .venv/bin/python (preuves/phase-4/verif/tests.txt). Avec python3 système : 2 erreurs PIL absent (environnement, pas le code).
Corrections demandées : récupération de Q28 ; 2 sources pour T1 T2 T3 ; Q11 Q12 restent en erreur de récupération.
