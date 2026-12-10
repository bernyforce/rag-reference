# Module `vision`

[Index](../index.md) | Code : `rag/vision.py`

## But
Image vers texte : tesseract d'abord, puis un modèle de vision si `actif: true`.

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
Activé par le bloc `vision` de `modeles.yaml`

## Contrat
Sortie : contrat `vision` {texte, description, modele}.

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Dans `modeles.yaml`, changer la ligne `modele:` du bloc `vision` (et `base_url:` si le fournisseur change). Exemple : `modele: Qwen3.8-27B-UD-Q4_K_M`.
