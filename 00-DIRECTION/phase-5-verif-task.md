# Phase 5 : mandat du vérificateur
VÉRIFICATEUR distinct. Signe le début : agent-sign.py start --role verificateur --paths /Users/bf/orca/workspaces/rag-reference/marron/00-DIRECTION/phase-5-verdict.md,/Users/bf/orca/workspaces/rag-reference/marron/preuves/phase-5/verif. Écris toi-même ton verdict. Rejoue, ne crois pas les rapports.
1. git log -n3 ; un seul commit au-dessus de 5f857dd, auteur Bernard Feugang Noussi, aucune mention d'agent ni Co-authored-by ; aucun .db ni texte extrait du corpus suivi ; git grep sur l'adresse courriel vide ; gitleaks (dépôt et historique, .venv et .backups exclus) 0 fuite.
2. Clone local propre dans le scratchpad, ./install.sh : code 0.
3. ./rejouer.sh tout : code 1 attendu tant que les phases 3 et 4 sont PARTIEL, JSON cohérent avec les verdicts.
4. Migration : rejoue 3 des 10 questions dans un RAG_DATA importé et compare les sources à preuves/phase-5/migration.json.
5. Docs : un README MD+HTML par module et par phase, docs/index relie tout (liens existants), 5 thèmes, bouton retour en haut ; recalcule le contraste du lien en thème void (au moins 4,5).
6. Captures preuves/phase-5/cockpit/ : onglet Modèles et 5 thèmes présents, non noires (luminance moyenne mesurée).
7. REJOUER.md : chaque phase a commande, sortie attendue, critère PASS.
Verdict PASS ou FAIL avec tableau.
