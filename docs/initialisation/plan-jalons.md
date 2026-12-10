# Plan par jalons : RAG de référence

| Jalon | But | Critère binaire de sortie | Preuve |
|---|---|---|---|
| J0 | Cadrer : modèles, inventaire, jeu d'or ≥ 30 | inventaire = `find` ; jeu d'or validé | preuves/phase-0/ |
| J1 | Construire modules, CLI, tests | tests unitaires code 0 | preuves/phase-1/ |
| J2 | Plug and play sur un sous-ensemble réel | 2e update : traités = 0 | preuves/phase-2/ |
| J3 | Choisir les modèles légers en CPU | plus petit modèle qui passe les seuils | preuves/phase-3/ |
| J4 | Indexer Aut. 2026 et mesurer | fidélité ≥ 0,90 ; citations ≥ 0,95 ; refus ≥ 0,90 | preuves/phase-4/ |
| J5 | Rendre rejouable et documenter | rejouer.sh code 0 ; gitleaks 0 | preuves/phase-5/ |
| J6 | Vidéo explicative | 8 à 12 min, 8 scènes, .srt | preuves/phase-6/ |
| J7 | Rejeu à froid sur clone propre | même verdict | preuves/phase-7/ |
| J8 | Explicabilité (lot 8) | X1 à X4 au vert | preuves/captures/ |

Chaque jalon se ferme sur un PASS du vérificateur, rendu sur preuve machine.

Version 1, 2026-12-10. Statut : initialisation.
