# Vérification vidéo : Antigravity (Gemini 4 Néon)

Vérification réalisée sans commande shell (Tour 2 du mandat), à partir de `preuves/video/planches/scene-01.jpg` à `scene-14.jpg`, `preuves/video/planches/chapitres.json`, `docs/video/sous-titres.srt`, `preuves/phase-6/controles.json`, `docs/video/script.md`, `docs/video/sortie/plan-images.json`, `preuves/captures/index.json` et des images sources de `docs/video/sortie/images/`.

| élément | scène | horodatage | présent (OUI/NON) | remarque |
|---|---|---|---|---|
| Scène Phase 0 | Scène 1 | 00:00,00 - 01:06,79 | OUI | `docs/phases/phase-0.html`, `./rejouer.sh 0` (PASS), `phase-0.html@900`, `phase-0.png`. |
| Scène Phase 1 | Scène 2 | 01:06,79 - 02:10,49 | OUI | `docs/phases/phase-1.html`, `./rejouer.sh 1` (PASS), `unittest` (25 tests OK), `phase-1.png`, `cmd-rejouer.png`. |
| Scène Phase 2 | Scène 4 | 02:47,41 - 03:46,92 | OUI | `docs/phases/phase-2.html`, `./rejouer.sh 2` (PASS), `phase-2.png`, `cmd-connect.png`, `cmd-disconnect.png`. |
| Scène Phase 3 | Scène 5 | 03:46,92 - 04:59,55 | OUI | `docs/phases/phase-3.html`, `./rejouer.sh 3` (PARTIEL), `phase-3.html@900`, `phase-3.png`. |
| Scène Phase 3b | Scène 6 | 04:59,55 - 06:00,02 | OUI | Présente, mais décalée dans la vidéo : `s6-1.png` et `s6-2.png` absents de `scene-06.jpg`, et `modeles-onglet.png` / `bascule.png` (Scène 7) apparaissent dès la vignette 8 (~05:35). |
| Scène Phase 4 | Scène 8 | 06:38,01 - 07:55,88 | OUI | `docs/phases/phase-4.html`, `./rejouer.sh 4` (PARTIEL), `phase-4.png`, `cmd-eval.png`. |
| Scène Phase 4b | Scène 9 | 07:55,88 - 08:29,31 | OUI | `docs/phases/phase-4b.html`, `phase-4b.png`, `./rejouer.sh 4b`. |
| Scène Phase 5 | Scène 10 | 08:29,31 - 09:33,78 | OUI | `docs/phases/phase-5.html`, `./rejouer.sh 5` (PASS), `docs/index.html`, `phase-5.png`. |
| Scène Phase 6 | Scène 11 | 09:33,78 - 10:09,10 | OUI | `docs/phases/phase-6.html`, `phase-6.png`. |
| Scène Phase 7 | Scène 12 | 10:09,10 - 10:50,26 | OUI | Présente, mais narration contradictoire : dit « phase non faite » et « dossier inexistant », alors que `phase-7.html` affiche `PARTIEL puis PASS en 7b` et `ls preuves/phase-7` liste 13 éléments (code 0). |
| Capture L3 `cockpit-question` | Scène 6 | ~05:25 - 05:35 | OUI | Visible sur `scene-06.jpg` (vignettes 6-7, `s6-5.png`) : question « Quand la serre ouvre-t-elle ? », réponse « Le 15 avril. » et 5 sources. |
| Capture L3 `modeles-onglet` | Scène 7 | 06:00,02 - 06:12,68 | OUI | Visible sur `scene-07.jpg` (vignettes 1-4, `s7-1.png`) : modèle actif, état, mémoire, boutons Charger/Décharger/Redémarrer/Basculer. Déborde aussi en fin de `scene-06.jpg` (vignettes 8-9). |
| Capture L3 `bascule` | Scène 7 | 06:12,68 - 06:25,35 | OUI | Visible sur `scene-07.jpg` (vignettes 5-8, `s7-2.png`) : « Bascule de reponse vers qwen2.5:1.5b écrite. ». Déborde aussi en fin de `scene-06.jpg` (vignettes 10-12). |
| Capture L3 `actif-le` | Scène 7 | 06:25,35 - 06:38,01 | OUI | Visible sur `scene-07.jpg` (vignettes 9-12, `s7-3.png`) : requête `2026-12-10T08:02:42` et résultat `reponse : qwen2.5:1.5b`. |
| Capture L3 `structure-fichiers` | Scène 3 | 02:10,49 - 02:35,10 | OUI | `structure-carte.png` (`s3-1.png`, vignettes 1-4) et `structure-arbre.png` (`s3-2.png`, vignettes 5-8) visibles sur `scene-03.jpg`. |
| Capture L3 `cmd-connect` | Scène 4 | ~03:23 - 03:35 | OUI | Visible sur `scene-04.jpg` (vignettes 8-10, `s4-4.png`) : `./rag.sh connect ...`, code de sortie 0. |
| Capture L3 `cmd-update` ou `cmd-ask` | Aucune | - | NON | Ni `preuves/captures/cmd-update.png` ni `preuves/captures/cmd-ask.png` n'est intégrée dans `script.md`, `plan-images.json` ou les planches. Seule la capture Colab L4 `s13-3.png` (Scène 13) exécute `./rag.sh ask` dans le notebook. |
| Capture L3 `cmd-eval` | Scène 8 | ~07:36 - 07:55 | OUI | Visible sur `scene-08.jpg` (vignettes 10-12, `s8-4.png`) : `outils/evaluer.py`, `fidelite: 1.0`, `citations_exactes: 1.0`, `refus: 1.0`, code de sortie 0. |
| Capture L3 `cmd-disconnect` | Scène 4 | ~03:35 - 03:46 | OUI | Visible sur `scene-04.jpg` (vignettes 11-12, `s4-5.png`) : `./rag.sh disconnect ... && ./rag.sh status`, code de sortie 0. |
| Capture L3 `cmd-rejouer` | Scène 2 | ~01:57 - 02:10 | OUI | Visible sur `scene-02.jpg` (vignettes 11-12, `s2-5.png`) : `./rejouer.sh 1`, `phase 1 : obtenu PASS, attendu PASS`, code de sortie 0. |
| Capture L3 `phase-0` | Scène 1 | ~00:50 - 01:06 | OUI | Visible sur `scene-01.jpg` (vignettes 10-12, `s1-4.png`). |
| Capture L3 `phase-1` | Scène 2 | ~01:45 - 01:57 | OUI | Visible sur `scene-02.jpg` (vignettes 8-10, `s2-4.png`). |
| Capture L3 `phase-2` | Scène 4 | ~03:11 - 03:23 | OUI | Visible sur `scene-04.jpg` (vignettes 6-7, `s4-3.png`). |
| Capture L3 `phase-3` | Scène 5 | ~04:41 - 04:59 | OUI | Visible sur `scene-05.jpg` (vignettes 10-12, `s5-4.png`). |
| Capture L3 `phase-3b` | Scène 6 | ~05:10 - 05:25 | OUI | Visible sur `scene-06.jpg` (vignettes 3-5, `s6-4.png`). |
| Capture L3 `phase-4` | Scène 8 | ~07:17 - 07:36 | OUI | Visible sur `scene-08.jpg` (vignettes 7-9, `s8-3.png`). |
| Capture L3 `phase-4b` | Scène 9 | ~08:07 - 08:18 | OUI | Visible sur `scene-09.jpg` (vignettes 5-8, `s9-2.png`). |
| Capture L3 `phase-5` | Scène 10 | ~09:17 - 09:33 | OUI | Visible sur `scene-10.jpg` (vignettes 10-12, `s10-4.png`). |
| Capture L3 `phase-6` | Scène 11 | ~09:51 - 10:09 | OUI | Visible sur `scene-11.jpg` (vignettes 7-12, `s11-2.png`). |
| Capture L3 `phase-7` | Scène 12 | ~10:40 - 10:50 | OUI | Visible sur `scene-12.jpg` (vignettes 10-12, `s12-4.png`). |
| Code déterminant visible (toutes phases) | Scènes 1, 2, 4, 5, 6, 8, 9, 10, 11, 12 | 00:00,00 - 10:50,26 | OUI | Extraits avec `chemin:ligne` visibles sur les 10 phases (`outils/inventaire.py:12-29`, `rag/client.py:18-40`, `rag/cli.py:21-46`, `rag/recherche.py:45-51`, `rag/reponse.py:10-13`, `rag/cockpit.py:175-188`, `outils/evaluer.py:40-44`, `rag/vision.py:45-55`, `rag/cli.py:235-245`, `docs/video/montage.py:20-26`, `rejouer.sh:8-14`). |
| Carte des fichiers | Scène 3 | 02:10,49 - 02:47,41 | OUI | `docs/carte-des-fichiers.html` et arborescence visibles ; anomalie sur `s3-3.png` où `verif-carte` rejoué hors dépôt `.git` réel affiche `{"fichiers_suivis": 2, "manquants": []}`. |
| Onglet Modèles | Scènes 6 et 7 | 04:59,55 - 06:38,01 | OUI | Visible en clip live (`s6-3.mp4`, thèmes Mac et XP sur `scene-06.jpg`) et en 3 captures détaillées sur `scene-07.jpg` (`modeles-onglet`, `bascule`, `actif-le`). |
| Carnet Colab en exécution (L4) | Scène 13 | 10:50,26 - 11:27,50 | OUI | 5 captures réelles dans Google Colab (GPU T4) : installation `PASS` (`s13-1`), bascule `gemma-4-26B` vers `qwen2.5:1.5b` (`s13-2`), `ask` + refus hors corpus (`s13-3`), `evaluer.py` 1.0/1.0/1.0 (`s13-4`), `rejouer.sh 1` PASS (`s13-5`). |
| Durée entre 600 et 900 s | Toutes | 00:00,00 - 12:57,85 | OUI | `777,85 s` (`chapitres.json` fin à `777.853083 s`, `controles.json` `duree_entre_600_et_900: true`). |
| Sous-titres alignés (écart fin < 2 s) | Toutes | 00:00,00 - 12:57,05 | OUI | 172 cues dans `sous-titres.srt`, débuts des 14 scènes alignés sur `chapitres.json`, fin du dernier cue à `777,052 s`, écart `0,80 s` (< 2 s), piste sous-titres présente (`controles.json`). |
| `ffprobe` sans erreur | Toutes | 00:00,00 - 12:57,85 | OUI | `controles.json` : `ffprobe_v_error_sortie: ""`, `ffprobe_sans_sortie: true`, H.264 `1920x1080`, 14 chapitres, luminance moyenne > 20 pour toutes les images. |

## Liste des écarts

- Capture L3 `cmd-update` ou `cmd-ask` absente de la vidéo : ni `preuves/captures/cmd-update.png` ni `preuves/captures/cmd-ask.png` ne figure dans `docs/video/script.md`, `docs/video/sortie/plan-images.json` ou les planches extraites (la commande `./rag.sh ask` n'est visible que dans la capture Colab L4 `s13-3.png` de la Scène 13).
- Décalage de montage vidéo en Scène 6 (`04:59,55 - 06:00,02`) : sur `preuves/video/planches/scene-06.jpg`, les deux premiers visuels prévus (`s6-1.png` `docs/phases/phase-3b.html` et `s6-2.png` `./rejouer.sh 3b`) n'apparaissent pas, la scène démarre directement sur `s6-3.mp4`, et les captures de la Scène 7 (`modeles-onglet.png` et `bascule.png`) empiètent sur les 5 dernières vignettes du chapitre 6 (à partir d'environ 05:35).
- Contradiction entre narration/sous-titres et images en Scène 12 (`10:09,10 - 10:50,26`) et Scène 14 (`12:55 - 12:57`) : la narration affirme que la phase 7 n'est pas faite et que `preuves/phase-7` n'existe pas (« comme vous le voyez avec la commande ls »), alors que les images affichées montrent `Verdict officiel : PARTIEL puis PASS en 7b` (`phase-7.html`, `phase-7.png`) et 13 fichiers/dossiers existants dans `ls preuves/phase-7` (`s12-3.png`, code de sortie 0).
- Sortie tronquée de `verif-carte` en Scène 3 (`02:35 - 02:47`, `s3-3.png`) : le terminal affiché à l'écran indique `{"fichiers_suivis": 2, "manquants": []}` au lieu de l'ensemble des fichiers suivis par git (conséquence du rejeu dans `docs/video/sortie/copie` sans dépôt `.git` complet).

VERDICT_GEMINI ECARTS n=4
