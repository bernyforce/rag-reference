# RAG de référence

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/bernyforce/rag-reference/blob/main/notebooks/rag-reference.ipynb)

RAG autonome et reproductible sur n'importe quel dossier, tout en local.
Un RAG lit vos documents, puis répond à vos questions en citant la source (fichier et page).

Le badge ouvre le carnet Colab : il installe le projet comme sur une machine neuve et rejoue chaque phase dans le navigateur, avec un GPU T4.

## Architecture

```mermaid
flowchart LR
  D[Dossier branché] --> I[ingestion<br>SHA-256]
  I --> E[extraction<br>PDF, Word, PPT, texte]
  E -->|image ou scan| V[vision<br>tesseract puis modèle]
  V --> E
  E --> C[découpage<br>1200 caractères]
  C --> X[(index SQLite<br>vecteurs + FTS5)]
  Q[Question] --> R[recherche hybride<br>cosinus + BM25, RRF]
  X --> R
  R --> P[réponse citée n<br>ou refus]
  M[modeles.yaml<br>un bloc par rôle] -.-> CL[client unique]
  CL -.-> V
  CL -.-> R
  CL -.-> P
  K[cockpit web<br>Question, Modèles] --> P
  K -.->|bascule| M
```

Le même schéma en texte :

```
dossier -> ingestion -> extraction (+ vision) -> découpage -> index SQLite
question -> recherche hybride (cosinus + BM25, RRF) -> réponse citée [n] ou refus
modeles.yaml -> client unique (seul accès réseau) -> modèles de réponse, embeddings, vision
```

## Démarrage en 3 commandes

```bash
./install.sh                      # .venv, outils système, Ollama, sonde des modèles
./rag.sh connect <dossier> && ./rag.sh update
./rag.sh ask "Votre question" --json      # ou ./rag.sh serve pour le cockpit
```

Changer de modèle : modifier la ligne `modele:` du rôle dans [modeles.yaml](modeles.yaml), ou utiliser l'onglet Modèles du cockpit.

## Pour comprendre le projet

- [Carte des fichiers](docs/carte-des-fichiers.md) : chaque fichier, son rôle et pourquoi il compte.
- [Présentation, une diapositive par phase](docs/presentation.md).
- [Rapport final](docs/rapport-final.md) et [index de la documentation](docs/index.md).
- [Initialisation du projet](docs/initialisation/index.md).
- [Rejouer pas à pas](REJOUER.md), et le [carnet Colab](notebooks/rag-reference.ipynb).
- [Vidéo explicative](docs/video/rag-reference.mp4), son [script](docs/video/script.md) et ses [sous-titres](docs/video/sous-titres.srt).

## Les phases

| Phase | Sujet | Page |
|---|---|---|
| 0 | Cadrage : inventaire, jeu d'or | [phase-0](docs/phases/phase-0.md) |
| 1 | Construction des modules | [phase-1](docs/phases/phase-1.md) |
| 2 | Brancher et débrancher un dossier | [phase-2](docs/phases/phase-2.md) |
| 3 | Choix des modèles en CPU seul | [phase-3](docs/phases/phase-3.md) |
| 3b | Cockpit | [phase-3b](docs/phases/phase-3b.md) |
| 4 | Indexation et mesure | [phase-4](docs/phases/phase-4.md) |
| 4b | Essai vision sur toutes les images | [phase-4b](docs/phases/phase-4b.md) |
| 5 | Rejouable et documenté | [phase-5](docs/phases/phase-5.md) |
| 6 | Vidéo explicative | [phase-6](docs/phases/phase-6.md) |
| 7 | Rejeu à froid | [phase-7](docs/phases/phase-7.md) |

Chaque page de phase montre son code déterminant avec le chemin et les lignes exacts.

## Sécurité

Aucun secret dans le dépôt : `modeles.yaml` ne porte que le nom de la variable d'environnement d'une clé.
Aucun document du cours n'est dans le dépôt ni dans le carnet : la démonstration utilise un petit corpus inventé (`notebooks/demo-corpus/`).
