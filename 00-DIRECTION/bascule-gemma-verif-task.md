# Vérification bascule gemma-4-26B

Remesure sans te fier au rapport :
- B1 : `modeles.yaml` bloc reponse = gemma-4-26B-A4B-heretic-Q4_K_M, sauvegarde existante dans `.backups/`, ligne « bascule » dans `data/journal-modeles.jsonl`.
- B2 : rejoue `.venv/bin/python outils/evaluer.py --jeu preuves/phase-0/jeu-or.csv --sortie preuves/bascule-gemma/verif/eval` avec `config.yaml` actuel (top_k 12) : fidélité, citations, refus, temps comparés à `preuves/bascule-gemma/essai-topk12/metriques.json` (écart > 0,04 = FAIL).
- B3 : `preuves/bascule-gemma/metriques.md` ne contient aucun chiffre absent des fichiers JSON ou de rss.txt.
- B4 : seuils : dis tel quel lesquels sont atteints (fidélité 0,90, citations 0,95, refus 0,90).
- B5 : les 2 sources citées dans `00-DIRECTION/journal-decisions.md` (dernière ligne) existent (ouvre-les).
Verdict par critère et global dans `00-DIRECTION/bascule-gemma-verdict.md` (chemin absolu dans `agent-sign.py start --role verificateur --paths`), preuves dans `preuves/bascule-gemma/verif/`. Pas de commit, aucune checklist fermée, aucun modèle déchargé.
