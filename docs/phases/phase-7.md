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

<!-- code-determinant:debut -->
## Code déterminant

Emplacement : `rejouer.sh:8-14`

```bash
# Phase 2 sur clone neuf : si l'index est absent, un update d'amorçage précède la mesure (traites=0 au second update).
CIBLE="$(printf '%s\n' "$@" | grep -v '^--' | head -n 1)"
if { [ -z "$CIBLE" ] || [ "$CIBLE" = "tout" ] || [ "$CIBLE" = "2" ]; } && { [ -f "$DIR/dossiers.yaml" ] || [ -n "${RAG_DOSSIERS:-}" ]; } \
   && [ -z "$(ls -A "$DIR/data/collections" 2>/dev/null)" ]; then
  echo "index absent : update d'amorçage" >&2
  "$DIR/rag.sh" update >/dev/null || echo "amorçage en échec" >&2
fi
```

Explication : Sur un clone neuf, l'index n'existe pas. Le rejeu fait d'abord un update d'amorçage, puis mesure : le second update doit traiter 0 fichier.

<!-- code-determinant:fin -->
