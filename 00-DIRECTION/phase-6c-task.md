# Phase 6c : correction de vérité (tentative 3 sur 3, dernière)

Source : `00-DIRECTION/phase-6b-verdict.md` (FAIL G5, G6 non prouvé).

## Verdicts à annoncer, mot pour mot, et rien d'autre
| Phase | Verdict |
|---|---|
| 0, 1, 2, 3b | PASS |
| 3 | PARTIEL (citations sous le seuil) |
| 4 | PARTIEL (citations 0,8929 sous 0,95) |
| 5 | PASS après 3 tentatives |
| 6 | en vérification |
| 7 | à faire |

## Cibles autorisées
`docs/video/` seulement, preuves `preuves/phase-6/corr2/`, rapport `00-DIRECTION/phase-6c-report.md`.

## Étapes
1. Avant toute écriture : `shasum -a 256 docs/video/script.md docs/video/sous-titres.srt docs/video/audio/*` → `corr2/sha-avant.txt`, et `safe-backup.py` sur chaque fichier modifié (chemins des copies dans le rapport).
2. Remplacer chaque « PASS » erroné de la phase 3 (script lignes 58, 67, 141 environ ; srt ligne 247 environ) par PARTIEL. Refaire la narration Bf_voice des seules scènes touchées, les sous-titres, l'assemblage.
3. `corr2/sha-apres.txt` et la liste des fichiers changés.

## Critères
- H1 : `grep -niE "phase (3|trois)[^0-9b].{0,40}PASS" docs/video/script.md docs/video/sous-titres.srt` ne trouve rien → `h1.txt`.
- H2 : chaque ligne du tableau ci-dessus retrouvée dans le script → `h2.txt`.
- H3 : `/bin/bash -n` code 0, `ffprobe -v error` muet, 1920x1080, 480 à 720 s, 9 chapitres → `h3.txt`.
- H4 : dernier sous-titre à moins de 3 s de la fin, 0 chevauchement → `h4.txt`.
- H5 : `sha-avant` et `sha-apres` ne diffèrent que pour les scènes touchées → `h5.txt`.
