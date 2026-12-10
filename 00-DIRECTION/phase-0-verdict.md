# Phase 0 : verdict du vérificateur

| # | Critère | Commande rejouée | Résultat | Verdict |
|---|---|---|---|---|
| 1 | Inventaire | find corpus -type f, wc -l ; relance de outils/inventaire.py (scratchpad) | find 28276 = 28276 lignes ; comptes par statut identiques (28207 dossier_code, 19 extension, 10 cache, 40 pris_en_charge) ; 0 statut vide | PASS |
| 2 | Sous-ensemble | comparaison aux pris_en_charge triés | 40 = 40, identiques | PASS |
| 3 | Vision | recalcul des moyennes | 20 pages distinctes, 2 modèles, tesseract 0,9699 et qwen 0,9989 recalculés ; règle (qwen >= tesseract - 0,05) donne Qwen retenu, conforme | PASS |
| 4 | Sources | WebFetch de 4 liens (BGE-M3, Contextual Retrieval, Ragas arXiv, olmOCR) | 8 sources ; titres et dates confirmés (2024-02-05, 2024-09-19, 2023-09-26, 2025-02-25), 49 % et 67 % confirmés | PASS |
| 5 | Jeu d'or | pypdf/docx/pptx sur 12 textes au hasard (seed 7) ; lecture de 4 images ; recherche de mots-clés | 33 lignes (23 texte, 5 image, 5 hors_corpus) ; 12/12 réponses retrouvées (Q18 : "15 min" dans le docx) ; images : réponses visibles (Windows 98, Windows XP, macOS Cupertino, 0.188530, 230.1) et absentes du texte extrait des 26 fichiers texte ; hors_corpus : mots-clés absents | PASS |
| 6 | decision-skill | curl -s -m3 127.0.0.1:8001/v1/models | code HTTP 000, aucune réponse ; lancedb absent (python3 et .venv) ; conforme au constat | PASS |
| 7 | Corpus intact | find -newer 2026-12-10 00:56 | 0 fichier ; dernière modification 00:50:20 | PASS |

## Verdict global : PASS

## Lignes du jeu d'or à corriger
Aucune obligatoire. Remarque : Q29 (Trello Premium) : le mot "Trello" figure dans un PDF (Seance_5), mais ni "premium" ni de tarif ; la ligne reste valide.

Preuves brutes : preuves/phase-0/verif/ (c1-find.txt, c5-texte.txt, c5-image-horscorpus.txt).
