# Rapport final

[Index](index.md)

Chiffres recopiés des verdicts du vérificateur, sans arrondi. Phases 3 et 4 : PARTIEL (citations sous 0,95). Phase 7 : PARTIEL puis PASS en 7b, mémoire avant incomplète. Les autres phases sont PASS. Fichiers de verdict dans `00-DIRECTION/`.

## Phase 0 : Cadrage
Verdict : PASS.

- Inventaire : 28276 fichiers = `find` ; 40 pris en charge, 28207 dossier_code, 19 extension, 10 cache.
- Vision sur 20 pages : tesseract 0,9699, qwen 0,9989.
- Jeu d'or : 33 lignes (23 texte, 5 image, 5 hors corpus). 8 sources.
- Preuve : `preuves/phase-0/` ([détail](phases/phase-0.md))

## Phase 1 : Construction
Verdict : PASS.

- 14 tests, code 0.
- 13 modules, imports autorisés.
- gitleaks : 0 fuite.
- Preuve : `preuves/phase-1/` ([détail](phases/phase-1.md))

## Phase 2 : Plug and play
Verdict : PASS.

- Couverture : écart 0 (A61 36/36, A62 4/4).
- `update` : traites=0 pour A61 et A62.
- Disconnect sur copie : A61 137 passages puis supprimée, A62 111 inchangé.
- Preuve : `preuves/phase-2/` ([détail](phases/phase-2.md))

## Phase 3 : Choix des modèles en CPU seul
Verdict : PARTIEL (le fichier de verdict écrit : PASS avec écarts ; citations 0,8571 < 0,95).

- Embeddings : bge-m3 rappel@6 0,9286 contre Qwen3-Embedding-0.6B 0,8571.
- Réponse 4B : fidélité 22/28=0,7857, citations 21/28=0,75, refus 5/5=1,0.
- Réponse 35B : fidélité 27/28=0,9643, citations 24/28=0,8571, refus 5/5=1,0.
- Écart : seuil citations 0,95 non atteint (0,8571), accepté par le mandat. Or trop strict sur Q11 et Q12.
- 16 tests OK.
- Preuve : `preuves/phase-3/` ([détail](phases/phase-3.md))

## Phase 3b : Cockpit
Verdict : PASS.

- 4 tests du cockpit et suite de 25 tests, code 0.
- 5 routes en 200, bind 127.0.0.1, 5 thèmes appliqués.
- Bascule sur copie : sauvegarde créée, journal ajouté, vrai `modeles.yaml` inchangé.
- Preuve : `preuves/phase-3b/` ([détail](phases/phase-3b.md))

## Phase 4 : Indexation Aut. 2026 et mesure
Verdict : PARTIEL (citations 0,8929 < 0,95).

- Fidélité 0,9643 (hors : Q28), citations 0,8929 (Q11, Q12, Q28), refus 1,0.
- Seuils : fidélité PASS, refus PASS, citations FAIL.
- Démo de 10 questions, dont Q24 avec source image : confirmée.
- Journal des décisions : ÉCHEC du vérificateur (T1, T2, T3 sans 2 sources).
- 21 tests OK.
- Preuve : `preuves/phase-4/` ([détail](phases/phase-4.md))

## Phase 4b : Essai vision sur toutes les images (T4)
Verdict : T4 rejetée (rapport exécutant, `phase-4b-report.md`).

- Avant : fidélité 0,9643, citations 0,8929, refus 1,0.
- Après T4 : 0,8214 / 0,8214 / 1,0.
- T4 rejetée, index et config restaurés. Pas de verdict du vérificateur dans le dépôt (rapport de l'exécutant seulement).
- Preuve : `preuves/phase-4b/` ([détail](phases/phase-4b.md))

## Phase 5 : Rejouable et documenté
Verdict : PASS (3e tentative, réserve D3).

- Verdict de la 3e tentative (5d) : D1 PASS (2 passages, code 0, lien interface dans index.md et index.html), D2 PASS (md5 interface.md identique avant et après), D3 PASS avec réserve (unittest code 0 mais 0 test découvert), V4 PASS, V5 PASS.
- Export puis import avec `--remap` : `preuves/phase-5/migration.json`.
- Installation propre : `preuves/phase-5/install.txt`.
- gitleaks : `preuves/phase-5/gitleaks.txt`.
- Contraste du lien Retour en haut : `preuves/phase-5/contraste.json`.
- Vérifications du vérificateur : `preuves/phase-5/verif3/`.
- Preuve : `preuves/phase-5/` ([détail](phases/phase-5.md))

## Phase 6 : Vidéo explicative
Verdict : PASS (3e tentative).

- Verdict de la 3e tentative (6c) : PASS, H1 à H5, I6, I7 remesurés. Réserve : H2 contrôlé à l'oeil (tableau du script l.135-140, cues 131-136 du .srt).
- Vidéo muette 1920x1080, durée 600,818 s, 9 chapitres, 136 cues sous-titres, 0 chevauchement (H3, H4).
- Vidéo : `docs/video/sortie/rag-reference.mp4` (hors dépôt, régénérable par `docs/video/fabriquer.sh`). Sous-titres : `docs/video/sous-titres.srt`.
- Mesures : `preuves/phase-6/verif3/mesures.txt`.
- Preuve : `preuves/phase-6/` ([détail](phases/phase-6.md))

## Phase 7 : Rejeu à froid
Verdict : PARTIEL puis PASS en 7b ; mémoire avant incomplète (2 modèles).

- Phase 7 : PARTIEL. K1 PASS (install.sh code 0), K2 PARTIEL (`rejouer.sh tout` code 1, phase 2 FAIL au 1er passage), K3 PASS (25 tests avec .venv/bin/python), K4 PARTIEL (memoire-avant.json avec 2 modèles seulement : LFM3-1.7B, Qwen3.8-27B).
- Phase 7b : PASS. N1 (phases 0, 1, 2, 3b, 5 PASS ; 3 et 4 PARTIEL ; code 1 attendu), N2, N3, N4 (8 modèles port 8000, 4 port 11434), N5.
- Réserve ouverte : la mémoire avant n'est complète que pour 2 modèles.
- Preuves : `preuves/phase-7/verif/`, `preuves/phase-7/verif2/`.
- Preuve : `preuves/phase-7/` ([détail](phases/phase-7.md))

## Bascule vers gemma-4-26B (choix de Bernard)
Verdict : PASS (B1, B2, B3, B5) ; seuil citations non atteint (B4).

- Rôle réponse : gemma-4-26B-A4B-heretic-Q4_K_M sur 127.0.0.1:8000, ligne « bascule » dans `data/journal-modeles.jsonl`.
- top_k 6 : fidélité 0,8929, citations 0,9286, refus 1,0, 2,58 s par question, RAM max 16,57 Go.
- Essai unique top_k 12 (sources : Anthropic « Contextual Retrieval » 2024-09-19, Liu et al. arXiv:2307.03172) : fidélité 0,9286, citations 0,9286, refus 1,0, 4,77 s par question. Retenu.
- Citations sous 0,95 : Q11 et Q12 citent la bonne leçon à la mauvaise page.
- Preuve : `preuves/bascule-gemma/metriques.md`, verdict `00-DIRECTION/bascule-gemma-verdict.md`.

## Explicabilité (lot 8)
Exigences ajoutées au cahier des charges (`00-DIRECTION/plan.md`) :

- E1 Carte des fichiers avec rôle et importance : [carte des fichiers](carte-des-fichiers.md).
- E2 Code déterminant par phase, avec chemin:ligne et explication : section « Code déterminant » de chaque page de phase.
- E3 Capture réelle de chaque étape décisive : `preuves/captures/index.json` (cockpit, onglet Modèles, actif le, bascule, commandes).
- E4 Carnet Colab rejouable, GPU par défaut, installation comme sur une machine cible : `notebooks/rag-reference.ipynb`, preuve `preuves/colab/`.
- E5 README avec badge Colab : `README.md` à la racine.
- E6 Vidéo vérifiée par Gemini 4 Néon : `preuves/video/verif-gemini.md`.
- Présentation, une diapositive par phase avec capture : [présentation](presentation.md).

## Démo de 10 questions (phase 4)
Réponses et sources de `preuves/phase-4/demo.md` (page, fichier, type de source). Vidéo : [rag-reference.mp4](video/sortie/rag-reference.mp4).

#### Q01 (texte) : Quelle est l'aide maximale de l'Offensive Tr@ns Num de l'ADRIQ ?

Réponse : L'aide maximale de l'Offensive Tr@ns Num de l'ADRIQ est de **25 000 $** pour 50 % des dépenses, avec un maximum de **125 heures de consultation** [1].

- [1] 420-A61/Atelier ExplorAI_Prêts et subventions IA.pdf, page 6, type texte

### Q02 (texte) : Quel est le maximum de l'Essor volet 1B (diagnostics numériques) ?

Réponse : Le maximum de l'Essor volet 1B pour la réalisation de diagnostics numériques est de **20 000 $**, couvrant 50 % des dépenses [1].

- [1] 420-A61/Atelier ExplorAI_Prêts et subventions IA.pdf, page 6, type texte

### Q03 (texte) : Combien d'heures par projet au maximum la mesure MFOR de Services Québec finance-t-elle ?

Réponse : La mesure MFOR de Services Québec finance un maximum de **80 heures par projet**, au taux horaire de 150 $, avec un maximum de 1 à 2 projets par an [1].

- [1] 420-A61/Atelier ExplorAI_Prêts et subventions IA.pdf, page 6, type texte

### Q04 (texte) : Quelle est la subvention minimale du programme Innovation Bois ?

Réponse : La subvention minimale du programme Innovation Bois est de **100 000 $**, pour un projet d'un minimum de 200 000 $, avec un maximum de 2,5 M$ par entreprise [1].

- [1] 420-A61/Atelier ExplorAI_Prêts et subventions IA.pdf, page 7, type texte

### Q05 (texte) : Quelle valeur de soutien offre le Podium Manufacturier ?

Réponse : Le Podium Manufacturier offre un soutien flexible à la réalisation de projets d'amélioration avec la collaboration d'experts externes, d'une valeur se situant entre **60 000 $ et 70 000 $** [1][3].

- [1] 420-A61/Atelier ExplorAI_Prêts et subventions IA.pdf, page 7, type texte
- [3] 420-A61/Atelier ExplorAI_Prêts et subventions IA.pdf, page 7, type texte

### Q06 (texte) : Quel montant par projet offre Défi-Québec de la Ville de Québec ?

Réponse : Le programme **Défi-Québec** de la Ville de Québec offre **50 000 $ par projet** [1]. Il s'agit d'appels de projets innovants, avec deux appels par an [1].

- [1] 420-A61/Atelier ExplorAI_Prêts et subventions IA.pdf, page 8, type texte

### Q07 (texte) : Jusqu'à quel montant par projet le programme DÉPART peut-il aller ?

Réponse : Le programme DÉPART peut aller jusqu'à **150 000 $ par projet**, couvrant 50 % des dépenses admissibles, avec un maximum de deux projets par entreprise [1].

- [1] 420-A61/Atelier ExplorAI_Prêts et subventions IA.pdf, page 8, type texte

### Q24 (image) : Quel thème est sélectionné dans la liste déroulante de la capture theme_win98.png ?

Réponse : Le thème sélectionné dans la liste déroulante de la capture **theme_win98.png** est **Windows 98** [3].

- [3] 420-A61/cours01_flask/tutoriel_interactif/theme_win98.png, page 1, type image

### Q28 (image) : Dans la capture screenshot_void.png, quelle valeur de Budget TV (k$) est saisie dans le simulateur ?

Réponse : Non couvert par les documents indexés.

Sources : aucune (refus)


### Q29 (hors_corpus) : Quel est le tarif mensuel de l'abonnement Trello Premium ?

Réponse : Non couvert par les documents indexés.

Sources : aucune (refus)
