# Décision sur le skill dossier-vers-rag

Aucun fichier du skill n'a été copié dans le dépôt. Lecture seule de `~/.claude/skills/dossier-vers-rag/` (rag.py 300 lignes, rag.sh, verify.sh, requirements.txt).

| Élément | Gardé, réécrit ou remplacé | Pourquoi | Mesure |
|---|---|---|---|
| Service d'embeddings `127.0.0.1:8001/v1/embeddings` | Remplacé par Ollama bge-m3 (11434, /api/embed) | Le service 8001 ne répond pas. | `curl -s -m3 127.0.0.1:8001/v1/models` : code HTTP 000, curl rc=7 (connexion refusée). Ollama `/api/tags` : 200. |
| Stockage vecteurs lancedb 0.42.1 | Remplacé par SQLite (vecteurs + FTS5) | Une collection SQLite par dossier, sans dépendance lourde, recherche hybride dans un seul fichier. | `import lancedb` : ModuleNotFoundError, sur python3 système et sur `.venv` du dépôt. |
| Lecture PDF, DOCX, PPTX (pypdf, python-docx, python-pptx) | Réécrit | Il faut les numéros de page et de diapositive pour les citations, et la lecture d'images. | Le skill garde .pdf .docx .pptx .html .htm .md .txt .ipynb .py .csv et ne lit aucune image (grep ocr/vision/image : aucun traitement d'image). |
| Images et pages PDF sans texte | Ajouté (absent du skill) | Exigence E2. | Vision : voir `preuves/phase-0/vision-comparaison.json`. |
| Découpage 800/150 caractères | Réécrit (paramétrable, par page) | Citer le fichier et la page. | Valeurs lues dans SKILL.md. |
| Synchro par fichier | Réécrit en SHA-256 par collection | Exigence E1, brancher et débrancher un dossier. | Non mesuré en phase 0. |
| Appel LLM local `127.0.0.1:8000` (Qwen3.8-27B par défaut) | Gardé en principe, modèle changé en Qwen4-35B-A3B | Seul modèle local testé qui accepte une image. | `modeles.json` : 8000 répond avec 8 modèles dont Qwen4-35B-A3B-UD-Q4_K_M. |
| Refus d'indexer hors du dossier source, index hors git | Gardé comme règle | Bonne règle de sécurité. | Lue dans SKILL.md. |
| `gitleaks` en prérequis | Gardé | Exigence E6. | Non mesuré en phase 0. |
