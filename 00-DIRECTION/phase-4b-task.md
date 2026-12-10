# Phase 4b : mandat de l'exécutant (tentative T4 : vision sur toutes les images)
Rapport : `00-DIRECTION/phase-4b-report.md`. Preuves : `preuves/phase-4b/`. Signe début et fin (`--role executant`). Sauvegarde safe-backup.py avant chaque modification.
Cause mesurée en phase 4 : pour Q28, tesseract rend plus de 40 caractères mais rate « 230.1 », donc la vision n'est jamais appelée.
1. Dans `rag/vision.py` : quand le bloc vision est actif, le modèle de vision est TOUJOURS appelé pour les images et les pages scannées ; l'unité garde le texte tesseract ET le texte du modèle (`[OCR] ...\n[Texte lu par le modèle] ...\n[Description] ...`). Réglage `config.yaml` `vision_toujours: true` (false = comportement d'avant). Test unitaire avec faux serveur.
2. `./rag.sh update --full`, puis évaluation stricte avec `outils/evaluer.py` -> `preuves/phase-4b/final/`. Même modèle de réponse que la phase 4. Note temps d'indexation avant/après.
3. Retiens si citations strictes montent sans baisse de fidélité ni de refus ; sinon restaure et note « rejetée ». Ligne dans `00-DIRECTION/journal-decisions.md` avec 2 sources (déjà dans docs/sources.md ou nouvelles ouvertes).
4. Régénère `preuves/phase-4/demo.md` par `outils/demo.py` si T4 est retenue (copie l'ancien en `demo-avant-T4.md`).
Interdits : pas de commit, pas d'écriture dans le corpus, ne touche pas au jeu d'or ni à la proposition d'alternatives.
