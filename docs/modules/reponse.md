# Module `reponse`

[Index](../index.md) | Code : `rag/reponse.py`

## But
Réponse citée `[n]`, ou refus `Non couvert par les documents indexés.` si le cosinus max est sous `seuil_refus` (0,45).

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
`./rag.sh ask "question" --json`

## Contrat
Sortie : contrat `reponse` {texte, refus, sources}.

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Dans `modeles.yaml`, changer la ligne `modele:` du bloc `reponse` (et `base_url:` si le fournisseur change). Exemple : `modele: Qwen3.8-27B-UD-Q4_K_M`.
