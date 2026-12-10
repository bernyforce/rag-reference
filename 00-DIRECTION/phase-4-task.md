# Phase 4 : mandat de l'exécutant (index complet, amélioration des citations, mesure, démo)
Rapport : `00-DIRECTION/phase-4-report.md`. Preuves : `preuves/phase-4/`. Signe début et fin (`--role executant`). Dépôt : `/Users/bf/orca/workspaces/rag-reference/marron`. Corpus en lecture seule. Sauvegarde safe-backup.py avant toute modification de fichier existant.

## Étapes
1. Avant : `./rag.sh update --full` avec les modèles retenus en phase 3 (vision tesseract puis qwen2.5vl:3b). Évalue avec `outils/evaluer.py` -> `preuves/phase-4/avant/`.
2. Amélioration des citations (seuil 0,95), au plus 3 tentatives, chacune mesurée avant/après avec l'évaluateur, sur le même index :
   - T1 reclassement (reranking) des 30 meilleurs candidats par un reranker CPU léger : `bge-reranker-v2-m3` (`/Users/bf/ai-stack/models/rerank/bge-reranker-v2-m3-Q8_0.gguf`, déjà servi sur `http://127.0.0.1:8092`, route `/v1/rerank` ; vérifie). Ajoute un rôle `reranker` à `modeles.yaml` (bloc activable, `actif: false` = comportement d'avant) et un module `rag/reclassement.py` appelé par `recherche.py`. Passe par `rag/client.py` (ajoute une méthode rerank). Test unitaire avec le faux serveur.
   - T2 si besoin : citer le numéro de page dans la consigne de réponse et exiger que chaque phrase cite le passage qui contient le chiffre ou le nom donné.
   - T3 si besoin : passages plus petits (800 caractères), avec `update --full`.
   Pour chaque tentative retenue : 2 sources d'experts ouvertes dans `docs/sources.md` et une ligne dans `00-DIRECTION/journal-decisions.md` (avant, après, chemin de la preuve). Une tentative qui n'améliore pas est retirée (restauration) et notée « rejetée ».
3. Mesure finale `preuves/phase-4/final/metriques.json` : fidélité, citations, refus, temps par question, valeurs brutes à 4 décimales.
4. Démo : `outils/demo.py` pose 10 questions du jeu d'or (au moins 2 de catégorie image, au moins 1 hors corpus, le reste texte, choisies par règle écrite) et écrit `preuves/phase-4/demo.md` : question, réponse, sources (fichier, page, type). Au moins une réponse tirée d'une image ou d'un scan.
5. Tests unitaires code 0 -> `preuves/phase-4/tests.txt`.
Si un seuil reste manqué après 3 tentatives : écris l'écart avec les ids en cause et la cause probable, et continue.

## Interdits
Aucun commit. Aucune écriture dans le corpus. Ne modifie pas le jeu d'or.

## Ajouts après le verdict de la phase 3
- Le vérificateur a constaté que l'or est trop strict pour Q11 et Q12 : les pages citées contiennent aussi la réponse. Ne modifie pas `jeu-or.csv`. Crée `preuves/phase-4/or-pages-alternatives.csv` (`id,fichier,page,extrait`) seulement pour des pages où tu as lu toi-même la réponse, avec l'extrait exact ; l'évaluateur accepte ces pages en plus et publie les deux chiffres (strict et avec alternatives). Le vérificateur de la phase 4 validera chaque ligne.
- Complète `docs/sources.md` pour que les décisions plongements Ollama, llama-server, rôles et Qwen4-35B du journal aient chacune 2 sources ouvertes.

## Ajouts du coordinateur (priment sur ce qui précède)
1. Seuil citations 0,95 inchangé. Tu ne corriges pas le jeu d'or : tu PROPOSES seulement, dans `preuves/phase-4/or-pages-alternatives-proposition.csv` (id, page proposée, extrait exact lu). Le vérificateur décide, écrit la raison et garde l'ancienne ligne dans un historique. Publie le chiffre strict comme chiffre officiel.
2. Les 4 décisions sans 2 sources (plongements Ollama, llama-server, rôles, Qwen4-35B) sont sourcées ou marquées « annulée » dans le journal avant la fin de la phase.
3. Mesure aussi un modèle de réponse intermédiaire déjà servi sur le port 8000 : gemma-4-26B-A4B-heretic-Q4_K_M (ou Qwen3.8-27B si gemma échoue), mêmes métriques (fidélité, citations, refus, temps, RAM, disque), sur le même index final. Retiens le plus léger qui atteint les seuils et mets `modeles.yaml` à jour.
4. Écris dans `rag/README.md` le problème llama-server Homebrew et Qwen4, sa preuve (chemin du log) et le contournement.
