# Phase 3 : Choix des modèles en CPU seul

[Index](../index.md)

## But
Choisir les modèles légers sur le jeu d'or, en CPU seul.

## Fait et métriques réelles
- Embeddings : bge-m3 rappel@6 0,9286 contre Qwen3-Embedding-0.6B 0,8571.
- Réponse 4B : fidélité 22/28=0,7857, citations 21/28=0,75, refus 5/5=1,0.
- Réponse 35B : fidélité 27/28=0,9643, citations 24/28=0,8571, refus 5/5=1,0.
- Écart : seuil citations 0,95 non atteint (0,8571), accepté par le mandat. Or trop strict sur Q11 et Q12.
- 16 tests OK.

## Preuve
Dossier : `preuves/phase-3/`

## Verdict officiel
PARTIEL (le fichier de verdict écrit : PASS avec écarts ; citations 0,8571 < 0,95). Source : `00-DIRECTION/phase-3-verdict.md`.
