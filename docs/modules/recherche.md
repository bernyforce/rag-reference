# Module `recherche`

[Index](../index.md) | Code : `rag/recherche.py`

## But
Recherche hybride : cosinus (top 30) et BM25 FTS5 (top 30), fusion RRF (k=60), sur toutes les collections.

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
`./rag.sh search "question" --json`

## Contrat
Sortie : liste de contrat `resultat` (score RRF, cosinus).

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Rôle embeddings : Dans `modeles.yaml`, changer la ligne `modele:` du bloc `embeddings` (et `base_url:` si le fournisseur change). Exemple : `modele: Qwen3.8-27B-UD-Q4_K_M`.
