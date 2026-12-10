# Module `decoupage`

[Index](../index.md) | Code : `rag/decoupage.py`

## But
Découpe les unités en passages (1200 caractères, chevauchement 200) avec l'en-tête `[relatif, page N]`.

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
Appelé par `./rag.sh update` ; réglages `decoupage_taille` et `decoupage_chevauchement` de `config.yaml`

## Contrat
Sortie : liste de contrat `passage` {id, relatif, page, type, texte}.

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Sans objet : ce module n'appelle aucun modèle.
