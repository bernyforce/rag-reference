# Phase 3 : mandat de l'exécutant (corrections + choix des modèles légers en CPU seul)
Rapport : `00-DIRECTION/phase-3-report.md`. Preuves : `preuves/phase-3/`. Signe début et fin (`--role executant`). Dépôt : `/Users/bf/orca/workspaces/rag-reference/marron`. Corpus en lecture seule.

## A. Corrections (sauvegarde safe-backup.py avant chaque fichier modifié)
1. `rag/cli.py` : `search` accepte `--json`. Les illisibles sont aussi écrits dans `data/journal.jsonl`. Ajoute un test pour chacun. Tests code 0.
2. `.gitignore` : ajoute `.backups/`.

## B. Évaluateur (outil réutilisable, phase 4 aussi)
`outils/evaluer.py --jeu preuves/phase-0/jeu-or.csv --sortie <dossier>` : pour chaque question, `rag ask --json`. Mesures :
- fidélité (questions texte et image) : juge = Qwen4-35B (port 8000, temperature 0, enable_thinking false), réponse fermée OUI/NON à « la réponse générée contient-elle l'information attendue sans la contredire ni ajouter de fait absent des passages cités ? ». fidélité = OUI / nb.
- citations exactes (texte et image) : une citation a même fichier (fin du chemin relatif) ET même page que l'or. taux = questions avec citation exacte / nb.
- refus (hors corpus) : refus = vrai. taux = refus / 5.
- temps par question, sortie `resultats.jsonl` et `metriques.json` (valeurs brutes, 4 décimales, sans arrondi flatteur).

## C. Choix des modèles en CPU seul (au plus 2 candidats par rôle, retenir le plus petit qui passe les seuils fidélité ≥ 0,90, citations ≥ 0,95, refus ≥ 0,90)
CPU forcé : llama-server de Homebrew (`/opt/homebrew/bin/llama-server -ngl 0 --port 81xx --jinja`) avec le fichier GGUF, ou Ollama avec `options.num_gpu=0`. Ne touche pas aux serveurs déjà lancés. Mesure pour chaque candidat : qualité, temps, RSS du processus (ps), taille sur disque. Arrête chaque serveur que tu lances.
- Embeddings : bge-m3 (Ollama) contre Qwen3-Embedding-0.6B (`/Users/bf/ai-stack/models/embeddings/Qwen3-Embedding-0.6B-Q8_0.gguf`, `--embedding --pooling last`). Qualité = rappel@6 du fichier et de la page or sur les 28 questions avec source (index séparés via RAG_DATA temporaire, `update --full`).
- Réponse : Qwen3.8-4B (`/Users/bf/ai-stack/models/chat-distill/Qwen3.8-4B-Q4_K_M.gguf`) contre Qwen4-35B-A3B (fichier dans `/Users/bf/ai-stack/config/models.ini`), CPU seul, sur le jeu d'or complet avec l'évaluateur.
- Vision : tesseract d'abord. Mesure ce qu'il rate sur les 5 questions image (réponse présente ou non dans l'OCR). Pour ce qu'il rate, compare au plus 2 petits modèles de vision Ollama tirés par `ollama pull` (par ex. `qwen2.5vl:3b` et `granite3.2-vision:2b`, vérifie qu'ils existent), CPU seul, sur ces images : réponse retrouvée oui/non, temps, RAM, disque. Retiens le plus petit qui retrouve tout ; sinon le meilleur, et écris l'écart.
- Appuie chaque choix sur 2 sources d'experts ouvertes (ajoute-les à `docs/sources.md`) et écris une ligne par décision dans `00-DIRECTION/journal-decisions.md` avec la preuve.
- Mets à jour `modeles.yaml` avec les modèles retenus (sauvegarde avant), et écris dans `rag/README.md` la commande de démarrage CPU seul de chacun.
Si la mémoire libre passe sous 20 % (`memory_pressure`), note `preuves/memoire-avant.json`, décharge par `ollama stop` ou keep_alive 0 seulement, puis recharge et prouve dans `preuves/memoire-apres.json`.

## Interdits
Aucun commit. Aucune écriture dans le corpus. Pas de kill -9, pas de sudo. Trois tentatives par blocage puis rapport d'écart.
