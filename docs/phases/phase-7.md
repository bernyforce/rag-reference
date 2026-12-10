# Phase 7 : Rejeu à froid

[Index](../index.md)

## But
Session neuve sur clone propre, même verdict.

## Fait et métriques réelles
- Phase 7 : PARTIEL. K1 PASS (install.sh code 0), K2 PARTIEL (`rejouer.sh tout` code 1, phase 2 FAIL au 1er passage), K3 PASS (25 tests avec .venv/bin/python), K4 PARTIEL (memoire-avant.json avec 2 modèles seulement : LFM3-1.7B, Qwen3.8-27B).
- Phase 7b : PASS. N1 (phases 0, 1, 2, 3b, 5 PASS ; 3 et 4 PARTIEL ; code 1 attendu), N2, N3, N4 (8 modèles port 8000, 4 port 11434), N5.
- Réserve ouverte : la mémoire avant n'est complète que pour 2 modèles.
- Preuves : `preuves/phase-7/verif/`, `preuves/phase-7/verif2/`.

## Preuve
Dossier : `preuves/phase-7/`

## Verdict officiel
PARTIEL puis PASS en 7b ; mémoire avant incomplète (2 modèles). Source : `00-DIRECTION/phase-7-verdict.md et phase-7b-verdict.md`.
