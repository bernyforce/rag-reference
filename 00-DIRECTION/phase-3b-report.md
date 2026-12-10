# Rapport phase 3b (exécutant)
- Créé : rag/cockpit.py, rag/static/htmx.min.js, tests/test_cockpit.py ; modifiés (sauvegardés) : rag/interface.py (réexport), rag/README.md. cli.py inchangé (`rag serve` appelle interface.servir = cockpit).
- Preuves : preuves/phase-3b/tests.txt (code 0, 4 tests ; suite complète 25 OK), http.txt (6 routes 200), cockpit.png.
- Mesure réelle : port 8000 = routeur, POST /models/unload existe (400 sur modèle inconnu), /models/load = 404 ; chargement par requête courte. Ports 8104 et 8092 = serveurs simples : boutons désactivés avec raison. Aucun déchargement réel fait.
- journal-decisions.md : aucune amélioration choisie, donc aucune ligne ajoutée (non modifié).
- Fragilités : le chargement routeur par requête courte n'est pas testé sur le vrai port 8000 ; la détection routeur sonde POST /models/unload avec un modèle bidon (400 attendu).
