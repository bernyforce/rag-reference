# Verdict bascule gemma-4-26B (vérificateur)
- B1 PASS : modeles.yaml reponse = gemma-4-26B-A4B-heretic-Q4_K_M ; sauvegarde .backups/modeles.yaml.bak-20261210-020744 ; ligne bascule dans journal-modeles.jsonl.
- B2 PASS sur qualité : rejeu verif/eval = fidélité 0,9286, citations 0,9286, refus 1,0, 0 erreur (écart 0 vs essai-topk12). Temps moyen 7,25 s contre 4,77 s (machine plus chargée, non qualité).
- B3 FAIL : metriques.md porte « ~21 s » et « 29,6 Go » (colonne Qwen) absents des JSON (phase-4 donne temps_moyen_s 12,7094, aucun 29,6 Go de RAM). Les autres chiffres concordent.
- B4 : fidélité 0,90 atteint (0,9286) ; refus 0,90 atteint (1,0) ; citations 0,95 NON atteint (0,9286).
- B5 PASS : arXiv 2307.03172 ouvert (Lost in the Middle) ; Anthropic Contextual Retrieval ouvert (top-20 vs top-10 et top-5 présents).
Global : FAIL (B3). Correction demandée : retirer ou sourcer les deux chiffres Qwen.

## Rejeu B3
B3 PASS : chaque chiffre de metriques.md retrouvé dans un fichier source (phase-4/final/metriques.json : 0,9643, 0,8929, 1,0, 22,3193 soit 22,32 s ; eval, essai-topk12, rss.txt pour gemma). La RAM Qwen est déclarée « non mesurée », sans chiffre.
Verdict global : PASS pour B1, B2, B3, B5. B4 reste constaté tel quel : citations 0,9286 sous le seuil 0,95.
