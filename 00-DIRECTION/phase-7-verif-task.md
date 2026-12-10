# Vérification phase 7

Remesure K1 à K5 de `00-DIRECTION/phase-7-task.md` sur un clone neuf à toi (pas celui de l'exécutant), dans un dossier temporaire, avec la même copie de fichiers de travail.
Points imposés :
- L1 : premier `./rejouer.sh tout` sur clone neuf : note le code et le verdict par phase TEL QUEL. Si la phase 2 échoue au premier passage, c'est un écart de rejouabilité : K2 vaut PARTIEL au mieux, même si un second passage réussit. Dis si `REJOUER.md` annonce clairement les deux passages.
- L2 : `preuves/memoire-avant.json` : combien de modèles contient-il vraiment ? Si la comparaison avant/après ne porte que sur 2 modèles, K4 vaut PARTIEL.
- L3 : 25 tests via `unittest discover -s tests`, code 0.
Règle : tu ne fermes aucune checklist, tu n'écris que dans `preuves/phase-7/verif/` et `00-DIRECTION/phase-7-verdict.md` (chemin absolu dans `--paths`). Ne décharge et ne tue aucun modèle.
