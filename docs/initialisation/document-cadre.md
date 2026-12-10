# Document cadre : RAG de référence

## But
Je construis un RAG local de référence qui répond aux questions sur un dossier de cours, avec la source exacte (fichier et page).

## Contexte
Le dépôt privé est github.com/bernyforce/rag-reference.
Le plan maître est `00-DIRECTION/plan.md` ; le lot d'explicabilité est cadré par `00-DIRECTION/explicabilite-task.md`.
Le corpus Aut. 2026 reste en lecture seule.

## Périmètre
- Inclus : ingestion par dossier, vision locale (OCR et description), index SQLite par dossier, recherche, réponse citée, interface, export et import.
- Inclus : documentation MD et HTML, carnet Colab, vidéo explicative.
- Exclu : envoi des données vers un service cloud, modification du corpus source.

## Parties prenantes
| Rôle | Qui |
|---|---|
| Propriétaire | Bernard Feugang Noussi |
| Planificateur-vérificateur | Claude Opus 5.5 |
| Exécutant | sous-agent distinct, mandaté par fichier |
| Vérificateur vidéo | Gemini 4 Néon (Antigravity) |

## Contraintes
- Tout tourne en local (modèles sur 127.0.0.1).
- Aucun secret dans le dépôt ; gitleaks propre avant chaque commit.
- Commits au seul nom de Bernard Feugang Noussi.

## Risques
| Risque | Parade |
|---|---|
| Modèle de vision trop lourd en CPU | comparer 2 candidats en phase 3, garder le plus petit qui passe |
| Citations inexactes | jeu d'or de 30 questions au moins, seuil 95 % |
| Mémoire saturée | mesure avant et après dans preuves/memoire-*.json |

Version 1, 2026-12-10. Statut : initialisation.
