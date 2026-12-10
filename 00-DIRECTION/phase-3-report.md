# Rapport phase 3 (exécutant)
- A : `rag/cli.py` (search --json, illisibles dans data/journal.jsonl), `tests/test_phase3.py`, `.gitignore` (.backups/). Tests : 16 OK (`preuves/phase-3/tests-final.log`).
- B : `outils/evaluer.py` (+ `outils/rappel.py`, `outils/vision_cpu.py`).
- C : chiffres dans `preuves/phase-3/synthese.json`. Embeddings bge-m3 0,9286 contre Qwen3-Emb 0,8571. Réponse 35B : fidélité 0,9643, citations 0,8571, refus 1,0 ; 4B : 0,7857 / 0,75 / 1,0. Vision : tesseract + qwen2.5vl:3b (2/2), granite 0/2.
- Écart : aucun candidat ne passe citations >= 0,95 (retrieval : Q11, Q12, Q26, Q28). 35B retenu comme meilleur.
- Écart : llama-server Homebrew ne charge pas Qwen4 ; build /Users/bf/ai-stack/llama-qwen4 lancé en -ngl 0. Embeddings mesurés via llama-server CPU, réponses évaluées sur l'index de production (bge-m3 Ollama).
- Modèle Ollama créé : qwen2.5vl-3b-cpu (num_gpu 0). Mémoire libre min 21 %, pas de déchargement. Serveurs lancés tous arrêtés. Aucun commit.
