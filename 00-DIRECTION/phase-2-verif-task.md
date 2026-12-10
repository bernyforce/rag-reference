# Phase 2 : mandat du vérificateur
Tu es le VÉRIFICATEUR distinct. Dépôt : `/Users/bf/orca/workspaces/rag-reference/marron`. Signe le début : agent-sign.py start `--role verificateur --paths 00-DIRECTION/phase-2-verdict.md,preuves/phase-2/verificateur.log`. Écris ton verdict toi-même dans `00-DIRECTION/phase-2-verdict.md` ; si un hook le bloque, écris-le dans `preuves/phase-2/verificateur.log` et dis-le. Ne recopie rien du rapport : rejoue.
Critères (commande rejouée, sortie courte, PASS ou FAIL) :
1. Couverture : pour chaque collection, compare la table `fichiers` de `data/collections/<c>/index.sqlite` aux lignes `pris_en_charge` de `preuves/phase-0/inventaire.csv` du sous-dossier ; écart = 0.
2. `./rag.sh update` maintenant : `traites` = 0 pour chaque collection.
3. Disconnect : dans un RAG_DATA et RAG_DOSSIERS temporaires (copie de data/ et dossiers.yaml dans le scratchpad), lance disconnect de A et constate 0 passage de A et B inchangé. Ne touche pas au data/ réel.
4. Note l'écart `search --json` (défaut CLI) comme constat, sans le bloquer.
5. Corpus intact : aucun fichier modifié après 2026-12-10 00:56.
Verdict global PASS ou FAIL.
