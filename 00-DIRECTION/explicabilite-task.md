# Mandat : explicabilité du RAG de référence (lot 8)

Planificateur-vérificateur : Bref (Claude Opus 5.5). Exécutant : agent distinct. Vérificateur de la vidéo : Gemini 4 Néon (Antigravity), distinct de l'exécutant.
Point de départ : commit e069b33, dépôt privé github.com/bernyforce/rag-reference.

## Effet final recherché

Un débutant ouvre le README sur GitHub, clique sur le badge « Open in Colab », et rejoue tout le projet phase par phase dans le navigateur.
Chaque phase y montre son code clé, son emplacement exact et son explication.
La vidéo montre en vraies captures chaque étape décisive, dont le cockpit et la page de changement de modèle.

## Lots, dans l'ordre

### L1. Carte des fichiers (structure et rôle)
- docs/carte-des-fichiers.md et .html : arborescence, rôle de chaque fichier en une ligne, et en quoi il est déterminant.
- Critère : 100 % des fichiers suivis par git (hors preuves/ et data/) figurent dans la carte, vérifié par un script qui compare `git ls-files` à la carte.

### L2. Code clé par phase
- Dans chaque docs/phases/phase-N.md : section « Code déterminant » avec 1 à 3 extraits, chemin:ligne exacts, et explication en français facile.
- Critère : chaque extrait correspond octet pour octet au fichier à ce commit (script de contrôle) ; 1 extrait au moins par phase.

### L3. Captures réelles
- Captures headless de : cockpit (onglet Question), onglet Modèles (modèle actif, état, mémoire, charger, décharger), requête « actif le », bascule de modèle, structure des fichiers, sortie de chaque commande clé (connect, update, disconnect, ask, eval, rejouer.sh).
- Critère : 1 capture au moins par phase et par élément listé ; aucune image noire (luminance moyenne mesurée > 10) ; liste dans preuves/captures/index.json.

### L4. Carnet Google Colab
- notebooks/rag-reference.ipynb, ouvert par défaut avec le GPU (métadonnée `accelerator: GPU`, `gpuType: T4`).
- Une cellule par phase : rappel du but, emplacement du code (chemin:ligne), explication, puis commande qui rejoue le test de la phase.
- Une cellule installe tout comme sur une machine cible : clonage du dépôt, `install.sh`, téléchargement des modèles par ollama dans le terminal de Colab.
- Le Colab gratuit (GPU T4 de 15 Go) ne peut pas charger gemma-4-26B. Il bascule donc en une ligne de modeles.yaml vers un petit modèle (ex. famille gemma ou qwen de moins de 4 milliards de paramètres), et le carnet le dit et le montre : c'est la démonstration du changement de modèle.
- Corpus de démonstration public ou fabriqué (jamais les documents du cours, droits d'auteur et vie privée), avec au moins un scan pour la vision.
- Critère : exécution complète du carnet de haut en bas sans erreur (nbconvert --execute en local sur CPU, avec le petit modèle) ; preuve de sortie dans preuves/colab/.

### L5. README GitHub
- Badge « Open in Colab » en haut, schéma de l'architecture, démarrage en 3 commandes, lien vers la carte des fichiers, les phases, la vidéo et le rapport.
- Critère : le lien du badge pointe vers notebooks/rag-reference.ipynb sur main ; liens internes tous valides (script de contrôle).

### L6. Documents mis à jour
- Plan (00-DIRECTION/plan.md, document cadre et cahier des charges) : ajout des exigences d'explicabilité E1 à E6 ci-dessous.
- Rapport final (document de synthèse) et docs/presentation.md et .html (diapositives de présentation, une par phase, avec capture) : ajout du carnet, de la carte des fichiers et des captures.
- Critère : chaque exigence E1 à E6 apparaît dans les 3 documents (grep).

### L7. Vidéo refaite
- Script revu : une scène par phase avec capture réelle, le code clé à l'écran, le cockpit, la page des modèles, la carte des fichiers, le carnet Colab qui tourne.
- Vérification de la vidéo par Gemini 4 Néon (Antigravity) : il regarde la vidéo et confirme scène par scène la présence de chaque élément de la liste L3 et L4 ; son rapport va dans preuves/video/verif-gemini.md.
- Critère : 100 % des éléments de la liste vus par Gemini ; durée entre 10 et 15 minutes ; sous-titres alignés ; ffprobe sans erreur.

## Exigences d'explicabilité à ajouter au cahier des charges

- E1 Carte des fichiers avec rôle et importance.
- E2 Code déterminant par phase, avec chemin:ligne et explication.
- E3 Capture réelle de chaque étape décisive.
- E4 Carnet Colab rejouable, GPU par défaut, installation comme sur une machine cible.
- E5 README avec badge Colab.
- E6 Vidéo vérifiée par Gemini 4 Néon.

## Interdits

- Pas de document du cours dans le dépôt ni dans le carnet.
- Pas de secret ; gitleaks avant chaque commit.
- Pas de mise en public du dépôt sans l'accord de Bernard.
- Commits au seul nom de Bernard.
- 3 tentatives au plus par lot, puis STOP et rapport d'écart.

## Checklist de conformité

- [ ] L1 carte complète (script : 0 fichier manquant)
- [ ] L2 extraits exacts (script : 0 écart)
- [ ] L3 captures non noires, une par élément
- [ ] L4 carnet exécuté sans erreur
- [ ] L5 liens valides
- [ ] L6 E1 à E6 présents dans les 3 documents
- [ ] L7 vidéo vérifiée par Gemini 4 Néon à 100 %
- [ ] gitleaks 0, commit au nom de Bernard, push sur main
