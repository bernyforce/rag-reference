# Plan : RAG de référence local (rag-reference)

Version 1, 2026-12-10. Planificateur-vérificateur : Claude Opus 5.5. Exécutant et vérificateur : sous-agents distincts (Sonnet), mandatés par fichier.

## Exigences
- E1 Branchement plug and play : `dossiers.yaml` unique ; `rag connect <dossier>`, `rag disconnect <dossier>`, `rag update [--full]` ; une collection SQLite par dossier ; synchro par SHA-256.
- E2 Vision locale : images et pages PDF sans texte lues par un modèle local (OCR + description), citées fichier et page.
- E3 Modules séparés : ingestion, vision, extraction, découpage, index, recherche, réponse, interface, reliés par `contrats/contrats.json`, tests de contrat.
- E4 `./install.sh` en une commande ; `rag export` / `rag import` pour migrer index et config.
- E5 Qualité : fidélité ≥ 90 %, citations exactes ≥ 95 %, refus hors corpus ≥ 90 %.
- E6 Registre de sources ouvertes, docs MD + HTML 5 thèmes, REJOUER.md, rejouer.sh, AGENTS.md, gitleaks propre, commits au nom de Bernard.
- E7 Vidéo explicative 8 à 12 min, voix Bf_voice, sous-titres, chapitres.
- Le corpus Aut. 2026 est en lecture seule. Index, exports et données personnelles restent hors git.

## Exigences d'explicabilité (lot 8, mandat 00-DIRECTION/explicabilite-task.md)
Ces E1 à E6 complètent les exigences ci-dessus ; elles portent sur l'explication du projet à un débutant.
- E1 Carte des fichiers avec rôle et importance (docs/carte-des-fichiers.md et .html).
- E2 Code déterminant par phase, avec chemin:ligne et explication (docs/phases/phase-N.md).
- E3 Capture réelle de chaque étape décisive (preuves/captures/index.json).
- E4 Carnet Colab rejouable, GPU par défaut, installation comme sur une machine cible (notebooks/rag-reference.ipynb).
- E5 README avec badge Colab.
- E6 Vidéo vérifiée par Gemini 4 Néon (preuves/video/verif-gemini.md).

## Phases (version 2, après consignes du 2026-12-10)
| Phase | But | Métriques binaires | Preuve |
|---|---|---|---|
| 0 | Cadrer : modèles en service, inventaire 100 %, vision 2 modèles × 20 pages, sources, jeu d'or ≥ 30, décision skill | inventaire = find ; jeu d'or validé par le vérificateur | preuves/phase-0/ |
| 1 | Construire les modules, modeles.yaml, client unique, CLI, tests | tests unitaires code 0, dont bascule de modèle par rôle | preuves/phase-1/ |
| 2 | Plug and play sur le sous-ensemble réel | connect+update : indexés = pris en charge − illisibles écrits ; disconnect : 0 passage ; 2e update : traites=0 | preuves/phase-2/ |
| 3 | Choisir les modèles légers en CPU seul (≤ 2 candidats par rôle) | qualité jeu d'or, temps CPU, RAM, disque ; plus petit qui passe les seuils | preuves/phase-3/ |
| 4 | Indexer Aut. 2026 et mesurer | fidélité ≥ 0,90 ; citations ≥ 0,95 ; refus ≥ 0,90 ; démo 10 questions dont 1 image | preuves/phase-4/ |
| 5 | Rendre rejouable et documenter | export/import identique ; rejouer.sh code 0 ; gitleaks 0 ; README MD+HTML par module et par phase ; docs/index | preuves/phase-5/ |
| 6 | Vidéo explicative | 8 scènes sur 8 ; 8 à 12 min ; .srt aligné ; ffprobe sans erreur | preuves/phase-6/ |
| 7 | Rejeu à froid | session neuve sur clone propre, même verdict | preuves/phase-7/ |

Mémoire : avant les mesures lourdes, état noté dans preuves/memoire-avant.json ; déchargement seulement par commandes prévues si la mémoire libre passe sous 20 % ; rechargement identique prouvé dans preuves/memoire-apres.json.
Améliorations : acceptées seulement avec 2 sources ouvertes et une mesure avant/après, consignées dans 00-DIRECTION/journal-decisions.md.

## Règles d'arrêt
Trois tentatives par phase, puis STOP avec rapport d'écart. Le vérificateur rejoue les commandes ; le planificateur ne marque jamais « Validé » sans son verdict.

## Décisions de départ (à confirmer par mesure en phase 0)
- Plongements : bge-m3 via Ollama (11434), car le service 8001 du skill ne répond pas (mesure du 2026-12-10).
- Réponse et vision : Qwen4-35B-A3B (8000), seul modèle local qui accepte une image (gemma-4 refuse : « image input is not supported »).
- Stockage : SQLite (vecteurs + FTS5), sans base vectorielle externe.
