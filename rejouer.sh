#!/usr/bin/env bash
# Rejeu des preuves légères. Usage : ./rejouer.sh [N|tout] [--complet]  (--complet : ajoute l'évaluation, longue)
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHONPATH="$DIR${PYTHONPATH:+:$PYTHONPATH}" exec "$DIR/.venv/bin/python" "$DIR/outils/rejouer.py" "$@"
