# Rejouer le projet, phase par phase

Tout se lance depuis la racine du dépôt. Avant tout, définir le dossier du corpus : `export CORPUS="<chemin du dossier Aut. 2026>"` (aucun chemin personnel n'est écrit dans le dépôt ; `dossiers.yaml` reste hors git, modèle : `dossiers.example.yaml`). Le lanceur est `./rag.sh` (le nom `rag` est pris par le paquet Python). Raccourci : `./rejouer.sh tout` rejoue les preuves légères et écrit `preuves/rejeu-<date>.json` ; `./rejouer.sh 4` rejoue une seule phase ; `./rejouer.sh tout --complet` ajoute l'évaluation longue (environ 12 minutes).

Règle de lecture : le rejeu compare ce qu'il mesure au verdict officiel de la phase. Les phases 3 et 4 ont un verdict PARTIEL (citations sous 0,95) : le rejeu les déclare PARTIEL (avec l'écart « conforme » au verdict officiel dans le JSON) et sort en code 1. Le code 0 n'existe que si toutes les phases rejouées obtiennent PASS : PARTIEL ou FAIL donne le code 1. Le détail par phase reste dans `preuves/rejeu-<date>.json`. Le code de sortie 1 est attendu tant que les phases 3 et 4 sont PARTIEL. Les tests se lancent avec `.venv/bin/python`.

## Avant de commencer
1. Lancer `./install.sh`. Sortie attendue : `PASS` en dernière ligne, code 0. Critère : code 0.
2. Démarrer le serveur de réponse (CPU seul) : `llama-server -m <Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf> -ngl 0 --port 8104 --jinja -c 8192` (build `llama-qwen4`, voir `rag/README.md`). Critère : `curl -s 127.0.0.1:8104/v1/models` répond.
3. Ollama doit servir `bge-m3` et `qwen2.5vl-3b-cpu` : `curl -s 127.0.0.1:11434/api/tags`.

## Phase 0 : cadrage
1. `python3 outils/inventaire.py "$CORPUS" preuves/phase-0/rejeu` (lecture seule du corpus). Sortie attendue : `inventaire-resume.json` avec `critere_total_egal_find: true`. Critère PASS : `total` = `find "$CORPUS" -type f | wc -l`.
2. `./rejouer.sh 0`. Sortie attendue : `phase 0 : obtenu PASS, attendu PASS`. Critère : jeu d'or d'au moins 30 lignes (33 attendues).

## Phase 1 : modules et tests
1. `.venv/bin/python -m unittest discover -s tests`. Sortie attendue : `OK`, code 0 (le nombre de tests a grandi depuis la phase 1, 14 tests à l'époque). Critère : code 0.
2. `./rejouer.sh 1`. Sortie attendue : `phase 1 : obtenu PASS, attendu PASS`.

## Phase 2 : brancher, mettre à jour, débrancher
1. `./rag.sh connect "<dossier>"` puis `./rag.sh update`. Sortie attendue : une ligne JSON par collection.
2. `./rag.sh update` une seconde fois. Sortie attendue : `"traites": 0` partout. Critère : traites = 0.
3. `./rejouer.sh 2` : couverture (fichiers indexés = pris en charge, 40) et disconnect sur une copie de `data/`. Critère : A61 retirée, A62 intacte, vrai `data/` inchangé.

## Phase 3 : choix des modèles (verdict officiel PARTIEL pour les citations)
1. `python outils/evaluer.py --jeu preuves/phase-0/jeu-or.csv --sortie preuves/phase-3/rejeu` (long). Sortie attendue : `metriques.json`.
2. `./rejouer.sh 3`. Sortie attendue : fidélité 0,9643, citations 0,8571, refus 1,0, et `phase 3 : obtenu PARTIEL, attendu PARTIEL`. Critère : chiffres identiques au verdict, citations sous 0,95 déclarées.

## Phase 3b : cockpit
1. `./rag.sh serve` puis ouvrir `http://127.0.0.1:8765`. Sortie attendue : onglets Question et Modèles, 5 thèmes.
2. `./rejouer.sh 3b`. Critère : `tests.test_cockpit` code 0.
3. Captures : `python3 outils/capture_cockpit.py`. Sortie attendue : `PASS minimum 4.77`, images dans `preuves/phase-5/cockpit/`.

## Phase 4 : indexation et mesure (verdict officiel PARTIEL)
1. `./rag.sh update --full` puis `python outils/evaluer.py --jeu preuves/phase-0/jeu-or.csv --sortie preuves/phase-4/rejeu` (long, environ 12 minutes).
2. `python outils/demo.py --jeu preuves/phase-0/jeu-or.csv --sortie preuves/phase-4/demo-rejeu.md`. Sortie attendue : 10 questions avec sources.
3. `./rejouer.sh 4`. Sortie attendue : fidélité 0,9643, citations 0,8929, refus 1,0, `obtenu PARTIEL, attendu PARTIEL`.

## Phase 5 : rejouable et documenté
1. `./rag.sh export exports/rag.tar.gz`. Sortie attendue : `{"export": ..., "fichiers": 7}`.
2. `python outils/migration.py --jeu preuves/phase-0/jeu-or.csv --archive exports/rag.tar.gz --sortie preuves/phase-5/migration.json`. Sortie attendue : `PASS 10 / 10`. Critère : mêmes sources citées pour les 10 questions.
3. `python3 outils/docs_gen.py` régénère `docs/`. Ouvrir `docs/index.html`.
4. `gitleaks detect --source . --redact --config outils/gitleaks.toml`. Sortie attendue : `no leaks found`, code 0.
5. `./rejouer.sh 5`. Sortie attendue : `phase 5 : obtenu PASS, attendu PASS`.

## Phase 6 : vidéo explicative
Non faite à ce jour. Aucun rejeu possible. Critères du plan : 8 scènes, 8 à 12 minutes, `.srt` aligné, `ffprobe` sans erreur.

## Phase 7 : rejeu à froid
Non faite à ce jour. Critère du plan : session neuve sur un clone propre (`git clone`, `./install.sh`, `./rejouer.sh tout`) avec le même verdict.

Clone propre sans corpus : `./rejouer.sh tout` crée `data/` et marque les phases 2 et 5 « NON_REJOUABLE_SANS_CORPUS » (code 1, JSON écrit). `install.sh` donne un avertissement, pas un échec, si un serveur de modèle ne répond pas.
