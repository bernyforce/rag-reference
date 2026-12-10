# Phase 0 : mandat de l'exécutant (cadrage)

Planificateur : Claude Opus 5.5. Lis aussi `00-DIRECTION/plan.md`. Écris ton rapport dans `00-DIRECTION/phase-0-report.md` (court, structuré).

## Constantes
- Dépôt : `/Users/bf/orca/workspaces/rag-reference/marron`
- Corpus (LECTURE SEULE, ne jamais écrire, renommer ni supprimer) : `$CORPUS`
- Toutes les preuves vont dans `preuves/phase-0/`. Les scripts que tu écris vont dans `outils/`.

## Étapes
0. Signe le début : `PYTHONDONTWRITEBYTECODE=1 python3 ~/knowledge-share/projets-dev/agent-ledger/agent-sign.py start --agent "<ton modèle>" --role executant --paths "<dépôt>" --summary "phase 0 cadrage" --project "<dépôt>" --machine $(hostname -s)`. Garde l'id.
1. Modèles : écris `preuves/phase-0/modeles.json` avec la sortie de `curl -s 127.0.0.1:8000/v1/models`, `curl -s 127.0.0.1:11434/api/tags` et l'empreinte (digest) de `bge-m3`.
2. Inventaire : écris `outils/inventaire.py` (Python standard seulement). Il parcourt TOUT le corpus (os.walk, sans suivre les liens), et pour chaque fichier écrit une ligne CSV `chemin_relatif,extension,taille,statut,raison` dans `preuves/phase-0/inventaire.csv`. Règle de statut, dans cet ordre :
   - `exclu` raison `dossier_code` si un composant du chemin est dans : .venv venv env site-packages node_modules .git __pycache__ .dvc dist build .ipynb_checkpoints ;
   - `exclu` raison `cache` si le nom commence par `.` ou `~$` ;
   - `exclu` raison `extension` si l'extension n'est pas dans : .pdf .docx .pptx .md .txt .png .jpg .jpeg ;
   - `illisible` raison `vide` si taille 0, ou `erreur_<type>` si la lecture complète échoue ;
   - `exclu` raison `taille` si > 50 Mo ;
   - sinon `pris_en_charge` (lecture complète réussie).
   Test de lecture réel : lis le fichier en entier pour les pris en charge, lis les 4 premiers Ko pour les autres. Écris aussi `preuves/phase-0/inventaire-resume.json` : total, compte par statut et raison, et `total_find` = sortie de `find "<corpus>" -type f | wc -l`. Critère : total == total_find.
   Sous-ensemble fixe : `preuves/phase-0/sous-ensemble.txt` = les fichiers `pris_en_charge` triés par chemin relatif, les 200 premiers (tous s'il y en a moins ; dis-le).
3. Comparaison vision (au plus 2 modèles, 20 pages) : écris `outils/compare_vision.py`. Prends 20 pages de PDF du corpus qui ont une couche texte (pypdf, au moins 200 caractères), choisies par règle écrite (par ex. pages dans l'ordre des PDF triés par nom). Rends chaque page en PNG avec `pdftoppm -r 110`. Vérité = mots (3 lettres ou plus, minuscules, sans accents) du texte pypdf. Modèle A = `tesseract -l fra+eng`. Modèle B = `Qwen4-35B-A3B-UD-Q4_K_M` sur `http://127.0.0.1:8000/v1/chat/completions` (image en data URL, `temperature` 0, `chat_template_kwargs.enable_thinking=false`, consigne : recopier tout le texte visible). Score par page = part des mots de la vérité retrouvés. Écris `preuves/phase-0/vision-comparaison.json` (scores par page, moyennes, durée). Règle de décision écrite d'avance : Qwen retenu si sa moyenne est au moins égale à celle de tesseract moins 5 points (il décrit aussi les schémas) ; sinon tesseract pour l'OCR et Qwen seulement pour la description. Note la décision.
   Installe au besoin les paquets Python dans `.venv` du dépôt (`python3 -m venv .venv`), pas ailleurs. Ajoute `.gitignore` avec au moins : `.venv/ data/ exports/ __pycache__/ *.pyc .DS_Store .agent-ledger.jsonl`.
4. Registre des sources : `docs/sources.md`. Au moins 8 sources d'experts, chacune RÉELLEMENT ouverte par toi (WebFetch) : titre, auteur ou organisme, lien, date de publication, date de consultation (2026-12-10), ce que j'en retiens en une phrase, décision qu'elle appuie. Couvre au moins : BGE-M3 (article arXiv), recherche hybride et fusion RRF (article Cormack et al. ou doc d'un moteur), Contextual Retrieval d'Anthropic, SQLite FTS5 (doc officielle), API embed d'Ollama, une métrique de fidélité RAG (Ragas ou équivalent), une source sur l'OCR par modèle de vision. Pas de lien que tu n'as pas ouvert.
5. Jeu d'or : `preuves/phase-0/jeu-or.csv` avec colonnes `id,categorie,question,reponse_attendue,fichier,page`. Au moins 30 lignes : au moins 20 `texte`, exactement 5 `image` (la réponse n'existe que dans une image PNG/JPG ou une page scannée ; regarde l'image toi-même avec l'outil Read), exactement 5 `hors_corpus` (fichier et page vides). Chaque réponse attendue est courte et vérifiable ; `fichier` = chemin relatif au corpus, `page` = numéro de page PDF, de diapositive PPTX, ou 1 pour docx, md, txt et image. Lis réellement le passage source avant d'écrire la ligne. Couvre plusieurs dossiers et types de fichier. Évite les données personnelles sensibles (CV, reconnaissance de dette) comme sujet de question.
6. Skill dossier-vers-rag (`~/.claude/skills/dossier-vers-rag/`) : écris `docs/decision-skill.md` avec un tableau « élément / gardé, réécrit ou remplacé / pourquoi / mesure ». Mesure au moins : `curl -s -m3 127.0.0.1:8001/v1/models` (service d'embeddings du skill) et ses dépendances (lancedb). Ne copie aucun fichier du skill sans le dire.

## Interdits
- Aucune écriture dans le corpus. Aucun commit. Aucun secret dans aucun fichier.
- Pas d'élargissement : si un point est ambigu ou bloque, STOP et écris-le dans le rapport.

## Rapport attendu (`00-DIRECTION/phase-0-report.md`)
Pour chaque étape : fait ou pas fait, chiffre clé, chemin de la preuve, commande pour la rejouer. Puis signe la fin avec le même outil agent-sign.py, sous-commande de fin, avec ton id, un outcome honnête (PASS, PARTIEL ou FAIL) et action-type creation.
