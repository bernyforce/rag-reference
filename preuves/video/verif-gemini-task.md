# Mandat de vérification vidéo pour Antigravity (Gemini 4 Néon)

Rôle : vérificateur indépendant. Je ne modifie aucun fichier, sauf ton rapport `preuves/video/verif-gemini.md`.

## Ce que je fournis
- Vidéo : `docs/video/rag-reference.mp4` (et sous-titres `docs/video/sous-titres.srt`).
- Script source : `docs/video/script.md` (14 scènes).
- Images de chaque scène : `docs/video/sortie/images/` et `docs/video/sortie/plan-images.json`.
- Contrôles machine : `preuves/phase-6/controles.json`.
- Cahier des charges : `00-DIRECTION/explicabilite-task.md`, lots L3, L4 et L7.
- Index des captures : `preuves/captures/index.json`.

## Ce que tu vérifies, scène par scène
1. Une scène par phase : 0, 1, 2, 3, 3b, 4, 4b, 5, 6, 7.
2. Présence des captures réelles (L3) : cockpit-question, modeles-onglet, actif-le, bascule, structure-fichiers, cmd-connect, cmd-update ou cmd-ask, cmd-eval, cmd-disconnect, cmd-rejouer, et une capture phase-N par phase.
3. Le code déterminant visible, la carte des fichiers, l'onglet Modèles, et le carnet Colab en exécution (L4).
4. Durée entre 600 et 900 s, sous-titres alignés (écart fin < 2 s), ffprobe sans erreur.

## Format du rapport `preuves/video/verif-gemini.md`
- Un tableau : élément, scène, horodatage, présent (OUI/NON), remarque.
- La liste des écarts, un par ligne.
- Dernière ligne exacte : `VERDICT_GEMINI CONFORME` ou `VERDICT_GEMINI ECARTS n=<nombre>`.

## Tour 2 du mandat (mode sans commande)
Le mode headless refuse les commandes shell : tu ne lances aucune commande.
Tu lis les fichiers : `preuves/video/planches/scene-NN.jpg` (12 images par scène, prises aux instants exacts s+d*(k+0.5)/12 de chaque chapitre, dans l ordre de lecture gauche-droite puis haut-bas), `preuves/video/planches/chapitres.json` (titres et horodatages ffprobe), `docs/video/sous-titres.srt`, `preuves/phase-6/controles.json`, et `docs/video/sortie/images/` si un détail est illisible.
