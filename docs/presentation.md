# Présentation du RAG de référence

[Index](index.md)

Une diapositive par phase, avec une capture réelle (`preuves/captures/`). Le carnet Colab rejoue chaque phase.

## Ce qui rend le projet explicable

- E1 Carte des fichiers avec rôle et importance : [carte](carte-des-fichiers.md).
- E2 Code déterminant par phase, avec chemin:ligne et explication.
- E3 Capture réelle de chaque étape décisive : `preuves/captures/index.json`.
- E4 Carnet Colab rejouable, GPU par défaut, installation comme sur une machine cible : `notebooks/rag-reference.ipynb`.
- E5 README avec badge Colab.
- E6 Vidéo vérifiée par Gemini 4 Néon : `preuves/video/verif-gemini.md`.

## Diapositive phase 0 : Cadrage

Compter tout le corpus et fixer le jeu d'or avant de mesurer.

Code déterminant : `outils/inventaire.py:12-29`. Détail : [phase 0](phases/phase-0.md).

![Capture phase 0](../preuves/captures/phase-0.png)

## Diapositive phase 1 : Construction

Des modules simples, un seul client réseau, aucun secret.

Code déterminant : `rag/client.py:18-40`. Détail : [phase 1](phases/phase-1.md).

![Capture phase 1](../preuves/captures/phase-1.png)

## Diapositive phase 2 : Brancher et débrancher

connect, update, disconnect : un dossier, une collection.

Code déterminant : `rag/cli.py:21-46`. Détail : [phase 2](phases/phase-2.md).

![Capture phase 2](../preuves/captures/phase-2.png)

## Diapositive phase 3 : Choix des modèles en CPU seul

Recherche hybride RRF et refus sous le seuil.

Code déterminant : `rag/recherche.py:45-51`. Détail : [phase 3](phases/phase-3.md).

![Capture phase 3](../preuves/captures/phase-3.png)

## Diapositive phase 3b : Cockpit

Onglet Modèles : état, mémoire, bascule sauvegardée, requête « actif le ».

Code déterminant : `rag/cockpit.py:175-188`. Détail : [phase 3b](phases/phase-3b.md).

![Capture phase 3b](../preuves/captures/phase-3b.png)

## Diapositive phase 4 : Mesure

Fidélité 0,9643, citations 0,8929, refus 1,0 : verdict PARTIEL.

Code déterminant : `outils/evaluer.py:40-44`. Détail : [phase 4](phases/phase-4.md).

![Capture phase 4](../preuves/captures/phase-4.png)

## Diapositive phase 4b : Vision sur toutes les images

Essai mesuré moins bon (0,8214), donc rejeté.

Code déterminant : `rag/vision.py:45-55`. Détail : [phase 4b](phases/phase-4b.md).

![Capture phase 4b](../preuves/captures/phase-4b.png)

## Diapositive phase 5 : Rejouable et documenté

Export, import sûr, installation en une commande.

Code déterminant : `rag/cli.py:235-245`. Détail : [phase 5](phases/phase-5.md).

![Capture phase 5](../preuves/captures/phase-5.png)

## Diapositive phase 6 : Vidéo explicative

Une vidéo refaite depuis un seul script.

Code déterminant : `docs/video/montage.py:20-26`. Détail : [phase 6](phases/phase-6.md).

![Capture phase 6](../preuves/captures/phase-6.png)

## Diapositive phase 7 : Rejeu à froid

Un clone neuf retrouve les mêmes verdicts.

Code déterminant : `rejouer.sh:8-14`. Détail : [phase 7](phases/phase-7.md).

![Capture phase 7](../preuves/captures/phase-7.png)

## Diapositive : cockpit et changement de modèle

![Onglet Modèles](../preuves/captures/modeles-onglet.png)

![Bascule](../preuves/captures/bascule.png)

## Diapositive : carnet Colab

Le carnet bascule vers `qwen2.5:1.5b` en une ligne de `modeles.yaml`, puis rejoue chaque phase.

![Carnet Colab](../preuves/captures/carnet-colab.png)
