# Rapport phase 6 (exécutant)
- Vidéo : `docs/video/sortie/rag-reference.mp4`, 585,1 s, H.264 1920x1080, 9 chapitres, sous-titres en piste et dans `docs/video/sous-titres.srt`.
- Source : `docs/video/script.md` (9 scènes : phases 0, 1, 2, 3, 3b, 4, 5, 7 + effet final). Reconstruction : `docs/video/fabriquer.sh` (code : `docs/video/montage.py`).
- Voix Bf_voice (Voicebox) : 9 pistes, 1 essai chacune, journal `preuves/phase-6/audio.log` ; VoiceStudio écarté avec `VB_VS_CLI=/inexistant`.
- Images réelles : pages `docs/` par Playwright, commandes rejouées dans une copie du dépôt (sorties brutes dans `preuves/phase-6/sorties/`), clip du vrai cockpit (scène 5).
- Contrôles : `preuves/phase-6/controles.json`, verdict PASS (9 scènes, durée 585,09 s, ffprobe sans sortie, 9 chapitres, écart sous-titre 1,0 s, luminance minimale 60,2).
- Écarts honnêtes : phase 5 annoncée sans verdict officiel, phase 7 annoncée non faite, phase 4 PARTIEL. Réponse Q24 lue dans `preuves/phase-4/demo.md` (le `ask` n'a pas été relancé, serveur 35B éteint) ; la recherche de la scène 9 est rejouée.
- Incident : un premier `./rejouer.sh 0` lancé dans le dépôt a réécrit `preuves/rejeu-2026-12-10.json` ; restauré aussitôt par `git checkout` de ce seul fichier. Les rejeux suivants tournent dans une copie. Les autres modifications suivies du dépôt ne sont pas de moi.
- `docs/video/sortie/` (106 Mo) ajouté à `.gitignore`. Aucun commit.
