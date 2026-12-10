# Module `client`

[Index](../index.md) | Code : `rag/client.py`

## But
Client unique compatible OpenAI pour les rôles reponse, embeddings, vision. 3 essais, attente 1 s puis 2 s.

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
`client.chat('reponse', messages)`, `client.embeddings('embeddings', textes)`

## Contrat
Entrée : rôle et messages ou textes. Sortie : texte ou liste de vecteurs. Le fournisseur vient du bloc du rôle dans `modeles.yaml`.

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Toutes les lignes de `modeles.yaml` passent par lui. Dans `modeles.yaml`, changer la ligne `modele:` du bloc `reponse` (et `base_url:` si le fournisseur change). Exemple : `modele: Qwen3.8-27B-UD-Q4_K_M`.
