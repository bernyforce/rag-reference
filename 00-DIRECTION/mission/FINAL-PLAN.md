# Plan de mission : RAG de référence local

## But
Je construis un RAG local, modulaire et reproductible sur le dossier Aut. 2026 (lecture seule).

## Exigences
- E1 Branchement : `rag connect`, `rag disconnect`, `rag update [--full]`, config unique `dossiers.yaml`, une collection par dossier, synchro SHA-256.
- E2 Vision locale (Qwen4-35B, port 8000) : OCR et description des images et des pages PDF sans texte, citées fichier et page.
- E3 Modules séparés (ingestion, vision, découpage, index, recherche, réponse, interface) reliés par contrats JSON, avec tests de contrat.
- E4 Installation en une commande, export/import de l'index et de la config.
- E5 Métriques : fidélité ≥ 90 %, citations exactes ≥ 95 %, refus hors corpus ≥ 90 %, connect+update 100 %, disconnect 0 passage, second update 0 fichier retraité.
- E6 Registre de sources d'experts ouvertes, docs MD + HTML 5 thèmes, gitleaks propre, commits au nom de Bernard.

## Critères binaires de PASS
Chaque critère est une commande rejouable rangée dans preuves/phase-N/ avec son code de sortie.
