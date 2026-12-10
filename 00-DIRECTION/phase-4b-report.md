# Rapport phase 4b (exécutant)
- Code : `rag/vision.py` (vision_toujours, unité `[OCR]/[Texte lu par le modèle]/[Description]`), `config.yaml` `vision_toujours` (false = avant), `tests/test_vision_toujours.py` (2 tests, faux serveur). Suite complète : 21 OK (`preuves/phase-4b/tests.txt`).
- Avant (phase 4) : fidélité 0,9643, citations 0,8929, refus 1,0, 21,0116 s par question. Après T4 : 0,8214 / 0,8214 / 1,0, 19,6768 s (`preuves/phase-4b/final/metriques.json`).
- Indexation : 685 s après T4 (A61 138 -> 156 passages) ; temps avant non enregistré en phase 4.
- Écarts : Q24 et Q25 refusées, Q11 et Q12 non fidèles. Q28 non analysée plus loin.
- Décision : T4 rejetée. Index et config restaurés (`vision_toujours: false`), modeles.yaml restauré, serveur 8104 arrêté. demo.md non régénéré. Aucun commit.
