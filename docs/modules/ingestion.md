# Module `ingestion`

[Index](../index.md) | Code : `rag/ingestion.py`

## But
Parcourt un dossier et calcule le SHA-256 de chaque fichier.

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
`./rag.sh connect <dossier>`

## Contrat
Sortie : contrat `fichier` {collection, chemin, relatif, sha256, taille, statut}.

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Sans objet : ce module n'appelle aucun modèle.
