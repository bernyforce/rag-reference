# Phase 3b : mandat de l'exécutant (cockpit des modèles)

Rapport : `00-DIRECTION/phase-3b-report.md`. Preuves : `preuves/phase-3b/`. Signe début et fin avec agent-sign.py (`--role executant`).
Remplace la page isolée `rag/interface.py` par un cockpit unique (même serveur, bibliothèque standard + HTMX servi localement, 127.0.0.1 seulement, sélecteur 5 thèmes win98 winxp macos linuxmint void, clé localStorage `odtheme`).

## Fonctions
1. Onglet Question : question -> réponse + sources (fichier, page).
2. Onglet Modèles : pour chaque rôle de `modeles.yaml` : modèle actif, état (répond ou non, mesuré par requête), mémoire (RSS du processus serveur ou `ollama ps`), paramètres du bloc.
3. Boutons charger, décharger, redémarrer par rôle, via les seules commandes prévues : Ollama `keep_alive` 0 ou requête courte de chargement ; llama-server routeur du port 8000 via ses routes de gestion si elles existent (vérifie `/models/load` et `/models/unload` sur le serveur réel), sinon bouton désactivé avec la raison. Jamais kill -9 ni sudo.
4. Bascule de modèle : formulaire qui écrit `modeles.yaml` (sauvegarde horodatée avant, dans `.backups/`), même format que la main.
5. Journal en ajout seul `data/journal-modeles.jsonl` : `{horodatage, role, modele, action, qui}` écrit à chaque bascule, chargement, déchargement. Requête « actif le <date heure> » : dernier événement de bascule par rôle avant cette date.
6. `rag serve` lance le cockpit.

## Tests et preuves
- `tests/test_cockpit.py` (faux serveur) : charger, décharger, recharger un modèle et constater l'état ; « actif le » sur un journal de test à 3 bascules donne la bonne réponse ; la bascule écrit modeles.yaml et une sauvegarde.
- `preuves/phase-3b/tests.txt` (code 0), `cockpit.png` capture headless Playwright (python), `http.txt` codes 200 des routes.
- `rag/README.md` mis à jour. Ajoute dans `00-DIRECTION/journal-decisions.md` une ligne par amélioration choisie, avec 2 sources ouvertes, sinon aucune amélioration.

## Interdits
Aucun commit, aucune écriture dans le corpus, aucun déchargement réel du port 8000 pendant les tests (faux serveur seulement).
