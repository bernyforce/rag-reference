# Exécution du carnet dans le vrai Google Colab (2026-12-10, 08:22 à 08:27, GPU T4)

Source : texte de la page Colab relu par l'agent après « Tout exécuter », onglet Chrome de la session de Bernard.
Dépôt public cloné : https://github.com/bernyforce/rag-reference (commit 30ada50, correctif venv).

- Installation : `modèles téléchargés : bge-m3, qwen2.5:1.5b`, install.sh `PASS` (avertissement reranker attendu).
- Bascule : `modele: gemma-4-26B-A4B-heretic-Q4_K_M` devient `modele: qwen2.5:1.5b`, sauvegarde dans .backups/.
- Phase 0 : inventaire `total 5`, `critere_total_egal_find: true`, jeu de 6 questions.
- Phase 1 : `Ran 25 tests` `OK`.
- Phase 2 : premier update `traites 5`, second update `traites 0, inchanges 5`.
- Phase 3 : réponse `24` citée guide-jardin.md page 1 ; hors corpus `refus: true`.
- Phase 3b : cockpit HTTP 200, actif le `reponse : qwen2.5:1.5b`.
- Phase 4 : `fidelite 1.0, citations_exactes 1.0, refus 1.0, erreurs 0`.
- Phase 4b : scan PNG `Le 15 avril.`, PDF scanné `18 octobre.`, sources exactes.
- Phase 5 : export 5 fichiers, import --remap `fichiers_verifies 5`.
- Phase 6 : script lu depuis main (9 scènes au moment du run, avant la nouvelle vidéo).
- Phase 7 : `phase 1 : obtenu PASS, attendu PASS`.

Captures : colab-reel-*.jpg. Échec antérieur prouvé : colab-clone-prive-echec.jpg (dépôt privé), colab-clone-public-ok-install-echec.jpg (venv sans ensurepip, corrigé).
