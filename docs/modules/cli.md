# Module `cli`

[Index](../index.md) | Code : `rag/cli.py`

## But
Point d'entrée : `connect`, `disconnect`, `update [--full] [--collection X]`, `status`, `ask`, `search`, `serve`, `export`, `import [--remap A=B]`.

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
`./rag.sh <commande>`

## Contrat
Sortie JSON sur stdout. Codes : 0 succès, 1 erreur, 2 `update` refusé (modèle d'embeddings changé, relancer avec `--full`).

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Voir les modules reponse, embeddings (index) et vision.
