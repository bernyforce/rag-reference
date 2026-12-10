# Module `reclassement`

[Index](../index.md) | Code : `rag/reclassement.py`

## But
Réordonne les meilleurs candidats avec un reranker. Inactif par défaut (mesure de la phase 4 : sans gain).

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
Bloc `reranker` de `modeles.yaml`, `actif: true`

## Contrat
Entrée : question et résultats. Sortie : résultats réordonnés.

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Dans `modeles.yaml`, changer la ligne `modele:` du bloc `reranker` (et `base_url:` si le fournisseur change). Exemple : `modele: Qwen3.8-27B-UD-Q4_K_M`.
