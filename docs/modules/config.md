# Module `config`

[Index](../index.md) | Code : `rag/config.py`

## But
Lit `config.yaml`, `modeles.yaml`, `dossiers.yaml` et tient le journal `data/journal.jsonl`.

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
`from rag import config; config.modeles()`

## Contrat
Sortie : dictionnaires de réglages. Variables relues à chaque appel : `RAG_RACINE`, `RAG_DATA`, `RAG_CONFIG`, `RAG_MODELES`, `RAG_DOSSIERS`.

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Sans objet : ce module n'appelle aucun modèle.
