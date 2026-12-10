# Cahier des charges : RAG de référence

## Exigences fonctionnelles
| ID | Exigence | Métrique mesurable | Seuil |
|---|---|---|---|
| E1 | Branchement plug and play (`rag connect`, `disconnect`, `update`) | fichiers indexés = pris en charge moins illisibles | égalité exacte |
| E1b | Synchro par SHA-256 | fichiers retraités au 2e `update` sans changement | 0 |
| E2 | Vision locale sur images et pages PDF sans texte | pages lues avec citation fichier et page | 100 % des pages du jeu de test |
| E3 | Modules séparés reliés par `contrats/contrats.json` | tests de contrat | code retour 0 |
| E4 | Installation en une commande et migration | `./install.sh` puis `rag export` / `rag import` | index identique (SHA-256) |
| E5a | Fidélité des réponses | score sur le jeu d'or | ≥ 0,90 |
| E5b | Citations exactes | score sur le jeu d'or | ≥ 0,95 |
| E5c | Refus hors corpus | score sur questions pièges | ≥ 0,90 |
| E6 | Documentation et rejeu | `rejouer.sh` ; gitleaks | code 0 ; 0 fuite |
| E7 | Vidéo explicative | durée ; scènes ; sous-titres | 8 à 12 min ; 8/8 ; .srt aligné |

## Exigences d'explicabilité
| ID | Exigence | Métrique | Seuil |
|---|---|---|---|
| X1 | Carte des fichiers | fichiers git présents dans la carte | 100 % |
| X2 | Code déterminant par phase | extraits identiques octet pour octet | 100 %, au moins 1 par phase |
| X3 | Captures réelles | étapes décisives capturées dans preuves/captures/index.json | 100 % |
| X4 | Carnet Colab rejouable | exécution complète | sans erreur |

## Exigences non fonctionnelles
- Temps de réponse local mesuré et noté en phase 3.
- Aucune donnée personnelle ni index dans git.

Version 1, 2026-12-10. Statut : initialisation.
