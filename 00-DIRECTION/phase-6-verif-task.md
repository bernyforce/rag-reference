# Vérification phase 6 (vidéo)

Ne te fie pas à `phase-6-report.md` ni à `preuves/phase-6/controles.json` : remesure tout.
- V1 : `ffprobe` du MP4 `docs/video/sortie/rag-reference.mp4` : 1920x1080, durée entre 480 et 720 s, `ffprobe -v error` sans sortie.
- V2 : 9 chapitres présents, un par scène de `docs/video/script.md`, chaque phase 0 à 7 a sa scène.
- V3 : sous-titres : dernier cue à moins de 3 s de la fin, aucun cue chevauchant, le texte suit le script.
- V4 : luminance : extrais 1 image par chapitre, moyenne > 20 (pas d'écran noir).
- V5 : vérité : la vidéo ne déclare aucun PASS non prouvé. Compare les verdicts annoncés avec les fichiers `00-DIRECTION/phase-*-verdict.md`. Phase 5 est maintenant PASS (`phase-5d-verdict.md`) : note l'écart si le script dit autre chose (PARTIEL attendu sur ce point, pas FAIL).
- V6 : `git diff` de `.gitignore` n'ajoute que `docs/video/sortie/`. `gitleaks` 0 fuite sur `docs/video/`, aucun courriel.
- V7 : `docs/video/fabriquer.sh` : `bash -n` code 0 (pas de rejeu complet requis).
Travaille en lecture, preuves dans `preuves/phase-6/verif/`. Verdict par critère et global, écrit par toi dans `00-DIRECTION/phase-6-verdict.md`, chemin absolu déclaré dans `--paths`.
