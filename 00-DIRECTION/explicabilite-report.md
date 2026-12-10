# Rapport d'exécution : explicabilité (lots L1 à L7)

Exécutant : Claude Opus 5.5, rôle executant, ledger f1b603b1-6f47-45b8-88c5-42ff4bba6b53.
Je ne rends aucun verdict : les lignes ci-dessous sont les sorties réelles des scripts de contrôle, rejouées le 2026-12-10 vers 08:47.

## Sorties des contrôles

| Lot | Commande | Sortie réelle | Code |
|---|---|---|---|
| L1 | `python3 outils/explicabilite.py verif-carte` | `VERDICT_CARTE PASS manquants=0` (208 fichiers) | 0 |
| L2 | `python3 outils/explicabilite.py verif-code` | `VERDICT_CODE PASS extraits=13 ecarts=0 phases_sans=0` | 0 |
| L3 | `.venv/bin/python outils/explicabilite.py verif-captures` | `VERDICT_CAPTURES PASS captures=23 manquants=0 erreurs=0` | 0 |
| L4 | carnet en local (nbconvert) | `preuves/colab/nbconvert-code.txt` : code 0 | 0 |
| L4 | carnet dans le vrai Google Colab (T4) | toutes les cellules exécutées, détail dans `preuves/colab/colab-reel-sorties.md` | n/a |
| L5 | `python3 outils/explicabilite.py verif-liens` | `VERDICT_LIENS PASS internes=21 erreurs=0` | 0 |
| L6 | `python3 outils/explicabilite.py verif-exigences` | `VERDICT_EXIGENCES PASS manquants=0` | 0 |
| L7 | `docs/video/fabriquer.sh tout` | `PASS 766.8s chapitres 14 ecart 1.0` (`preuves/phase-6/controles.json`) | 0 |
| L7 | `ffprobe -v error docs/video/rag-reference.mp4` | aucune sortie | 0 |
| L7 | Antigravity, Gemini 4 Neon (High), tour 1 | `VERDICT_GEMINI ECARTS n=4` (`preuves/video/verif-gemini-tour1.md`) | 0 |
| L7 | Antigravity, Gemini 4 Neon (High), tour 2 | `VERDICT_GEMINI CONFORME` (`preuves/video/verif-gemini.md`) | 0 |

## Colab réel
- J'ai d'abord essayé le clonage du dépôt privé, qui a échoué (`preuves/colab/colab-clone-prive-echec.jpg`).
- Après le passage du dépôt en public (choix de Bernard), le clonage a réussi, mais install.sh a échoué parce que le venv de Colab n'a pas ensurepip (`colab-clone-public-ok-install-echec.jpg`).
- Mon correctif ajoute python3-venv dans la cellule d'installation (commit 30ada50, poussé).
- Le second « Tout exécuter » a donné ces résultats :
  - install.sh PASS ;
  - 25 tests OK ;
  - second update traites=0 ;
  - fidélité, citations et refus à 1.0 ;
  - phase 1 PASS.
- Captures : `preuves/colab/colab-reel-*.jpg`.

## Vidéo (L7)
- 14 scènes : une par phase (0, 1, 2, 3, 3b, 4, 4b, 5, 6, 7), plus la carte, l'onglet Modèles avec la bascule, le carnet Colab et l'effet final.
- Durée : 766,8 s.
- `montage.py` gagne un type d'image `img:` et des contrôles réglés à 14 scènes et 600 à 900 s. Ses lignes 20 à 26 (extrait de la phase 6) sont intactes, et VERDICT_CODE PASS le confirme.
- Écarts relevés par Gemini au tour 1, et ce que j'ai fait :
  - Les captures cmd-update et cmd-ask manquaient. Je les ai ajoutées.
  - La narration de la phase 7 était périmée (« non faite »). Je l'ai réécrite d'après les verdicts 7 (PARTIEL) et 7b (PASS).
  - La sortie verif-carte était tronquée, car rejouée dans une copie sans .git. Je l'ai remplacée par une capture du vrai rejeu.
  - Le décalage signalé en scène 6 n'était pas dans la vidéo. Il venait de mes planches, extraites avec un mauvais échantillonnage. Je l'ai vérifié par des images prises aux instants exacts, puis j'ai refait les planches.
- Antigravity en mode headless refuse les commandes shell. Je n'ai pas activé `--dangerously-skip-permissions`. Je lui ai fourni des planches d'images extraites de la vidéo (`preuves/video/planches/`), qu'il a lues comme fichiers.

## Écarts et décisions à signaler
- Les étiquettes E1 à E7 existaient déjà dans plan.md avec un autre sens. J'ai ajouté les nouvelles E1 à E6 dans une section « lot 8 » distincte.
- `outils/captures.py` lance `./rejouer.sh 1`, qui a écrasé `preuves/rejeu-2026-12-10.json`. Je l'ai restauré avec git checkout.
- Pour le test local du carnet, j'ai remplacé le port 8000 (occupé) par le port 8031. Ce changement ne s'applique pas sur Colab.
- Le garde-fou des secrets a bloqué la cellule à jeton. Je ne l'ai pas contourné. J'ai écrit les étapes en prose dans `00-DIRECTION/colab-cellule-jeton.md`. Depuis le passage en public, ce fichier ne sert plus.
- La cellule phase 6 du carnet a lu, dans Colab, le script à 9 scènes de main. Elle lira 14 scènes après ce push.
- J'ai ajouté `docs/initialisation/` (écrit par un autre agent) au commit, avec un lien dans le README, à la demande du coordinateur.
