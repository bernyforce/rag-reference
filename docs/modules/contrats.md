# Module `contrats`

[Index](../index.md) | Code : `rag/contrats.py`

## But
Valide un objet selon `contrats/contrats.json`.

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
`contrats.valider('passage', objet)`

## Contrat
Entrée : nom de contrat et objet. Sortie : l'objet, ou `ValueError`. Contrats : fichier, vision, unite, passage, resultat, reponse.

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Sans objet : ce module n'appelle aucun modèle.
