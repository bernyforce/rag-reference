# Phase 3b : mandat du vérificateur
VÉRIFICATEUR distinct. Signe le début : agent-sign.py start --role verificateur --paths /Users/bf/orca/workspaces/rag-reference/marron/00-DIRECTION/phase-3b-verdict.md,/Users/bf/orca/workspaces/rag-reference/marron/preuves/phase-3b/verif. Écris toi-même ton verdict. Rejoue.
1. .venv/bin/python -m unittest tests.test_cockpit -v puis toute la suite : code 0.
2. Lance rag serve sur un port libre, curl les routes (code 200), capture headless Playwright dans preuves/phase-3b/verif/, puis arrête-le.
3. Sur un journal de test (copie temporaire), la requête actif le <date> rend la bonne réponse.
4. La bascule via la page écrit modeles.yaml et une sauvegarde : fais-le sur une copie (RAG_MODELES temporaire), jamais sur le vrai.
5. 5 thèmes présents, écoute 127.0.0.1 seulement (grep du code), aucun kill -9 ni sudo.
Verdict PASS ou FAIL avec tableau.
