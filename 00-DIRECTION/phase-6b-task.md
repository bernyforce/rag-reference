# Phase 6b : corrections après verdict PARTIEL (tentative 2 sur 3)

Source : `00-DIRECTION/phase-6-verdict.md`.

## Cibles autorisées
`docs/video/` seulement, preuves dans `preuves/phase-6/corr/`, rapport `00-DIRECTION/phase-6b-report.md`.

## Interdits
Tout fichier hors `docs/video/` et `preuves/phase-6/corr/`, commit, push, `preuves/rejeu-*.json`. Sauvegarde `safe-backup.py` avant modification. Lancer les rejeux dans une copie.

## Corrections
1. `docs/video/fabriquer.sh` : retirer `;;&` et toute syntaxe bash 4, compatible `/bin/bash` 3.2.
2. Scène phase 5 : le texte dit PASS après 3 tentatives (`00-DIRECTION/phase-5d-verdict.md`). Refaire la narration Bf_voice de cette seule scène, les sous-titres et l'assemblage.
3. Les verdicts cités dans le script sont lus dans les fichiers `phase-*-verdict.md` (phase 6 : « en vérification », phase 7 : « à faire »).

## Critères
- F1 : `/bin/bash -n docs/video/fabriquer.sh` code 0 → `f1.txt`.
- F2 : `grep` du script : phase 5 dit PASS → `f2.txt`.
- F3 : `ffprobe -v error` muet, 1920x1080, 480 à 720 s, 9 chapitres → `f3.txt`.
- F4 : dernier sous-titre à moins de 3 s de la fin, 0 chevauchement → `f4.txt`.
