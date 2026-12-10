# Verdict vérificateur phase 6 (vidéo)
Preuves : /Users/bf/orca/workspaces/rag-reference/marron/preuves/phase-6/verif/ (v1.txt, chap.txt, srt.txt, lum.txt)
- V1 PASS : 1920x1080, 585,09 s, ffprobe -v error sans sortie.
- V2 PASS : 9 chapitres = 9 scènes du script (phases 0,1,2,3,3b,4,5,7 + final). Pas de scène phase 6 (la vidéo elle-même), notée.
- V3 PASS : 132 cues, 0 chevauchement, dernier cue finit à 584,09 s (fin 585,09, écart 1,0 s). Début du texte conforme au script (échantillon).
- V4 PASS : luminance moyenne 61,0 à 71,7 sur 9 images (une par chapitre), tous > 20.
- V5 PARTIEL : le script dit « phase cinq en cours de vérification » alors que phase-5d-verdict.md donne PASS. Phases 0,1,2,3b PASS, 3 PASS avec écarts, 4 PARTIEL : conformes. Aucun PASS non prouvé.
- V6 PASS : .gitignore n'ajoute que docs/video/sortie/ ; gitleaks no leaks found ; aucun courriel (grep).
- V7 FAIL : `bash -n docs/video/fabriquer.sh` code 2 (ligne 25, `;;&` demande bash 4, /bin/bash macOS = 3.2.57). Correction : remplacer `;;&` ou lancer sous bash 4+.
Verdict global : PARTIEL (V7 FAIL, V5 écart attendu).
