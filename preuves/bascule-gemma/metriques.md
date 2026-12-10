# Bascule gemma-4-26B : mesures (33 questions du jeu d'or)

| Mesure | Qwen4-35B (phase 4) | gemma top_k 6 | gemma top_k 12 (retenu) | Seuil |
|---|---|---|---|---|
| Fidélité | 0,9643 | 0,8929 | 0,9286 | 0,90 |
| Citations exactes | 0,8929 | 0,9286 | 0,9286 | 0,95 |
| Refus hors corpus | 1,0 | 1,0 | 1,0 | 0,90 |
| Temps moyen par question | 22,32 s | 2,58 s | 4,77 s | — |
| RAM max du serveur gemma | non mesurée en phase 4 | 16,57 Go (rss.txt) | non remesurée, même modèle | — |

Sources : eval/metriques.json, essai-topk12/metriques.json, rss.txt, preuves/phase-4/final/metriques.json pour la colonne Qwen.
Citations : seuil 0,95 non atteint (Q11 et Q12 citent la bonne leçon à la mauvaise page).
