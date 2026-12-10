# Module `index`

[Index](../index.md) | Code : `rag/index.py`

## But
Une base SQLite par collection : fichiers, passages (vecteur float32 normalisé), FTS5, meta (modèle et dimension).

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
`./rag.sh update [--full]`

## Contrat
Entrée : fichier, passages, vecteurs. Sortie : lignes SQLite. Un changement de modèle d'embeddings impose `update --full` (code 2 sinon).

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Rôle embeddings : Dans `modeles.yaml`, changer la ligne `modele:` du bloc `embeddings` (et `base_url:` si le fournisseur change). Exemple : `modele: Qwen3.8-27B-UD-Q4_K_M`.

Interface web : [interface](interface.md).
