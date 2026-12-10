# Phase 2 : mandat de l'exécutant (plug and play sur le corpus réel)

Rapport : `00-DIRECTION/phase-2-report.md`. Preuves : `preuves/phase-2/`. Signe début et fin avec agent-sign.py (`--role executant`).
Dépôt : `/Users/bf/orca/workspaces/rag-reference/marron`. Corpus en LECTURE SEULE : `$CORPUS`.
Utilise uniquement la CLI `./rag.sh` livrée en phase 1, sans modifier le code. Si la CLI a un défaut, STOP et décris-le (fichier, ligne, sortie) dans le rapport.

## Étapes (chaque sortie complète dans un fichier de preuves/phase-2/, code de sortie noté)
0. `preuves/memoire-avant.json` : sortie de `curl -s 127.0.0.1:8000/v1/models`, `ollama ps`, `ps -axo pid,rss,command | grep -E "llama-server|ollama" | grep -v grep`, `vm_stat`, `memory_pressure | tail -1`. Ne décharge rien sauf si la mémoire libre est sous 20 %.
1. Sous-dossier A = `420-A62-BB PROJET DE SYNTHÈSE` (dans le corpus). Sous-dossier B = `420-A61-BB PRÉPARATION DE LA SOLUTION D'IA POUR LA MISE...`. Branche A puis B : `./rag.sh connect "<corpus>/<A>"`, idem B. Preuve : `dossiers.yaml` copié dans `connect.txt`.
2. `./rag.sh update` -> `update1.txt`. Critère 100 % : pour chaque collection, `pris_en_charge` de la sortie = nombre de lignes `pris_en_charge` de `preuves/phase-0/inventaire.csv` dont le chemin commence par le sous-dossier ; et `traites + illisibles = pris_en_charge`. Écris le calcul dans `couverture.json` avec `"PASS": true|false`.
3. `./rag.sh update` une seconde fois -> `update2.txt`. Critère : `traites` = 0 pour chaque collection.
4. `./rag.sh status` -> `status.txt`. `./rag.sh search "Flask" --json` -> `search-avant.json`.
5. `./rag.sh disconnect "<corpus>/<A>"` -> `disconnect.txt`. Puis requête directe en SQLite sur toutes les bases restantes : nombre de passages dont la collection est A = 0, et le dossier `data/collections/<A>` n'existe plus -> `disconnect-preuve.json`. Vérifie aussi que le nombre de passages de B est inchangé.
6. Rebranche A et refais `./rag.sh update` (pour la phase 4) -> `update3.txt`.
7. `preuves/phase-2/metriques.json` : les trois critères avec valeur mesurée et PASS ou FAIL.

## Interdits
Aucun commit, aucune écriture dans le corpus, aucune modification du code `rag/`.
