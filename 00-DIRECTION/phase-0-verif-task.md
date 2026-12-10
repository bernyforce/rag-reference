# Phase 0 : mandat du vérificateur

Tu es le VÉRIFICATEUR, distinct de l'exécutant. Tu ne crois aucune affirmation du rapport : tu rejoues et tu regardes les fichiers.
Dépôt : `/Users/bf/orca/workspaces/rag-reference/marron`. Corpus en lecture seule : voir `00-DIRECTION/phase-0-task.md`.
Signe le début avec agent-sign.py start, `--role verificateur`, et signe la fin avec la sous-commande de fin (outcome = ton verdict, action-type lecture).

## Critères binaires (chacun PASS ou FAIL, avec la commande rejouée et sa sortie courte)
1. `preuves/phase-0/inventaire.csv` a autant de lignes de données que `find "<corpus>" -type f | wc -l` ; aucune ligne sans statut. Rejoue `outils/inventaire.py` dans un dossier temporaire du scratchpad (pas dans preuves/) et compare les comptes par statut.
2. `sous-ensemble.txt` = exactement les fichiers `pris_en_charge` triés (ou les 200 premiers).
3. `vision-comparaison.json` : 20 pages, 2 modèles, moyennes cohérentes avec les scores par page (recalcule), décision conforme à la règle écrite.
4. `docs/sources.md` : au moins 8 sources ; ouvre toi-même au moins 4 liens au hasard (WebFetch) et confirme que titre et date correspondent.
5. Jeu d'or : au moins 30 lignes, 5 `image`, 5 `hors_corpus`. Pour au moins 12 lignes `texte` tirées au hasard et les 5 `image`, ouvre la source (pypdf, python-docx, python-pptx dans `.venv`, ou outil Read pour les images) et confirme que la réponse attendue s'y trouve à la page indiquée. Pour les 5 `image`, confirme que la réponse n'est PAS dans un texte extractible ailleurs (pas de couche texte). Pour les 5 `hors_corpus`, cherche 2 mots-clés dans le texte extrait du corpus et confirme l'absence.
6. `docs/decision-skill.md` : rejoue `curl -s -m3 127.0.0.1:8001/v1/models` et confirme le constat.
7. Aucune modification du corpus : compare la date de dernière modification la plus récente du corpus à l'heure de début de mission (2026-12-10 00:56) ; liste les fichiers modifiés après, s'il y en a.

## Sortie
`00-DIRECTION/phase-0-verdict.md` : tableau critère / commande / résultat / PASS-FAIL, puis verdict global PASS ou FAIL, puis la liste des lignes du jeu d'or à corriger (id et raison). Sorties brutes utiles dans `preuves/phase-0/verif/`.
