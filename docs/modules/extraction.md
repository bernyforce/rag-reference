# Module `extraction`

[Index](../index.md) | Code : `rag/extraction.py`

## But
Fichier vers unités de texte. Une page PDF sans texte est rendue par `pdftoppm` puis passe par la vision.

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
Appelé par `./rag.sh update`

## Contrat
Sortie : liste de contrat `unite` {relatif, page, type, texte}.

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Utilise le rôle vision : Dans `modeles.yaml`, changer la ligne `modele:` du bloc `vision` (et `base_url:` si le fournisseur change). Exemple : `modele: Qwen3.8-27B-UD-Q4_K_M`.
