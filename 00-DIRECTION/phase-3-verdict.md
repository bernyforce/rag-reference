# Verdict phase 3 (vérificateur)
VERDICT GLOBAL : PASS (mesures exactes et honnêtes), avec écarts. Interventions ledger : 870a6dae-c81a-4cb2-8aec-e16cf778273c, 2e360ca0-482f-4dd5-906f-898a6c34015b.

| # | Critère | Commande | Résultat | Verdict |
|---|---|---|---|---|
| 1a | Tests code 0 | `.venv/bin/python -m unittest discover -s tests` | 16 tests OK, rc=0 | PASS |
| 1b | JSON valide | `./rag.sh search "Flask" --json` puis `json.load` | liste de 6 éléments | PASS |
| 2 | Métriques recalculées = metriques.json | script Python sur `preuves/phase-3/eval-*/resultats.jsonl` | 4B : fidélité 22/28=0,7857, citations 21/28=0,75, refus 5/5=1,0 ; 35B : 27/28=0,9643, 24/28=0,8571, refus 5/5=1,0 ; temps et erreurs identiques | PASS |
| 3 | 5 citations ratées contrôlées | pypdf sur les pages or et citées | Q06 : p6 citée sans « Défi », or p8 correcte, vrai raté. Q11 : p3 et p14 citées parlent du plan B, or p7. Q12 : p21 et p22 citées parlent de Kanban, or p6. | PASS (or trop strict sur Q11, Q12) |
| 4a | Tesseract rate Q24, Q28 | `tesseract <png> - -l fra` | « 98 » absent (Q24), « 230 » absent (Q28) | PASS |
| 4b | modeles.yaml cohérent, sans clé | lecture + grep clés | 35B, bge-m3, qwen2.5vl-3b-cpu ; cle_env vide ; 0 correspondance secret | PASS |
| 5 | 2 sources par décision du journal | lecture journal + sources.md | embeddings #9 #10, vision #12 #13, SQLite FTS5 + RRF : 2 sources. Plongements Ollama : 1 source locale. llama-server Homebrew : « — ». Décisions de rôle : sans source. Choix 35B : preuves de mesure, pas 2 sources. | PASS avec écart |

Écarts : (1) seuil citations 0,95 non atteint (0,8571), accepté par le mandat ; (2) or trop strict sur Q11 et Q12 ; (3) journal incomplet en sources pour 4 décisions.
