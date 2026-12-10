# Module `cockpit`

[Index](../index.md) | Code : `rag/cockpit.py`

## But
Interface web locale (`127.0.0.1:8765`) : onglet Question, onglet Modèles (état, mémoire, charger, décharger, redémarrer, bascule, requête « actif le »), 5 thèmes.

## Installation
Depuis la racine du dépôt : `./install.sh` (crée `.venv`, installe `requirements.lock`, vérifie tesseract, Ollama et les blocs de `modeles.yaml`). Aucun sudo.

## Usage
`./rag.sh serve`

## Contrat
Journal `data/journal-modeles.jsonl` en ajout seul ; sauvegarde `.backups/` avant toute bascule.

## Commande CPU seul
Tous les serveurs de modèles tournent sans GPU : `llama-server -m <modele.gguf> --port <port> -ngl 0 --jinja`, ou Ollama avec `PARAMETER num_gpu 0`.

## Changer de modèle en une ligne
Onglet Modèles, champ « nouveau modèle » puis Basculer, ou : Dans `modeles.yaml`, changer la ligne `modele:` du bloc `reponse` (et `base_url:` si le fournisseur change). Exemple : `modele: Qwen3.8-27B-UD-Q4_K_M`.
