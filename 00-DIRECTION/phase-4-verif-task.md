# Phase 4 : mandat du vérificateur
VÉRIFICATEUR distinct. Signe le début : agent-sign.py start `--role verificateur --paths /Users/bf/orca/workspaces/rag-reference/marron/00-DIRECTION/phase-4-verdict.md,/Users/bf/orca/workspaces/rag-reference/marron/preuves/phase-4/verif,/Users/bf/orca/workspaces/rag-reference/marron/preuves/phase-0/jeu-or-historique.csv,/Users/bf/orca/workspaces/rag-reference/marron/preuves/phase-0/jeu-or.csv`. Écris toi-même ton verdict. Rejoue, ne crois pas les rapports (phase-4-report.md, phase-4b-report.md).
1. Recalcule fidélité, citations strictes, refus depuis `preuves/phase-4/final/resultats.jsonl` et `preuves/phase-4b/final/` ; compare aux metriques.json.
2. Décide chaque ligne de `preuves/phase-4/or-pages-alternatives-proposition.csv` : ouvre la page proposée et la page or, accepte seulement si la page proposée contient la réponse complète. Si accepté : copie la ligne d'origine dans `preuves/phase-0/jeu-or-historique.csv` (avec date et raison), puis modifie `jeu-or.csv` (page ajoutée sous la forme `14|21` si l'évaluateur la gère, sinon note-le). Écris la raison.
3. Recalcule les citations avec ta décision, en partant des résultats existants (pas de nouvel appel au modèle).
4. Vérifie `preuves/phase-4/demo.md` : 10 questions, au moins 1 réponse dont la source est de type image ; ouvre 3 sources citées et confirme.
5. Les 4 décisions du journal ont 2 sources ou sont marquées annulées.
6. Tests code 0.
Verdict : PASS seulement si fidélité ≥ 0,90, citations ≥ 0,95 et refus ≥ 0,90 ; sinon PARTIEL avec chiffres exacts et ids en cause.
