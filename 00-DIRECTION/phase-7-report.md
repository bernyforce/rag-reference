# Phase 7 : rapport exécutant (tentative 1)
Clone : scratchpad/froid, base 78ab748. Copiés : modeles.yaml, install.sh, rejouer.sh, REJOUER.md, outils/docs_gen.py, docs/modules/, 00-DIRECTION/phase-*-verdict.md ; plus dossiers.yaml (ordre de REJOUER.md).
- K1 PASS : install.sh code 0, dernière ligne PASS (preuves/phase-7/k1.log).
- K2 PASS : 0,1,2,3b,5 PASS ; 3,4 PARTIEL, identiques au worktree (k2.json, k2-diff.txt). Code rejouer.sh 1 (PARTIEL attendu).
  Écart noté : 1er `rejouer.sh tout` donne phase 2 FAIL (data/ vide dans le clone, update indexe 36+4 fichiers, traites != 0 ; k2-tentative-a.log). 2e passage (update 2e fois, comme REJOUER.md phase 2) : phase 2 PASS.
- K3 PASS : 25 tests, OK, code 0 (k3.log).
- K4 PASS : aucun modèle disparu (llama et ollama ; k4.txt, memoire-apres.json). Aucun déchargement ni kill.
- K5 PASS : inventaire recréé, total 28276, 40 pris en charge, CSV identique (k5.txt, inv/). Chemin corpus : Formation/Collège BDEB/Aut. 2026.
Points fragiles : le 1er passage à froid de `tout` échoue en phase 2 (REJOUER.md ne le dit pas) ; la regex de k4 sur memoire-avant ne voit que 2 modèles, avant est tronqué.
