# Carte des fichiers

[Index](index.md)

Chaque fichier suivi par git (hors `preuves/` et `data/`) avec son rôle en une ligne et pourquoi il compte.
Généré par `python3 outils/explicabilite.py carte`, contrôlé par `python3 outils/explicabilite.py verif-carte`.

## Arborescence

```
./
00-DIRECTION/
00-DIRECTION/mission/
00-DIRECTION/mission/dashboard/
contrats/
docs/
docs/initialisation/
docs/modules/
docs/phases/
docs/video/
notebooks/
notebooks/demo-corpus/
outils/
rag/
rag/static/
tests/
```


## racine

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `.gitignore` | Liste ce que git ignore : .venv, data, corpus, sorties vidéo. | Garde les données et les chemins personnels hors du dépôt. |

## 00-DIRECTION

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `00-DIRECTION/bascule-gemma-verdict.md` | Verdict officiel du vérificateur pour bascule-gemma. | Source unique des chiffres officiels. |
| `00-DIRECTION/bascule-gemma-verif-task.md` | Mandat du vérificateur pour bascule-gemma. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/checklist-state.js` | État lu par checklist.html. | Alimente la checklist. |
| `00-DIRECTION/checklist.html` | Checklist visuelle de la mission. | Montre l'état des étapes. |
| `00-DIRECTION/colab-cellule-jeton.md` | Contrat, plan ou checklist gelés de la mission finale. | Le SHA gelé empêche de changer les règles en cours. |
| `00-DIRECTION/explicabilite-report.md` | Rapport de l'exécutant pour explicabilite. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/explicabilite-task.md` | Mandat de l'exécutant pour explicabilite. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/final-b-task.md` | Mandat de l'exécutant pour final-b. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/final-report.md` | Rapport de l'exécutant pour final. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/final-task.md` | Mandat de l'exécutant pour final. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/journal-decisions.md` | Journal des décisions et de leurs sources. | Explique pourquoi chaque choix a été fait. |
| `00-DIRECTION/mission/FINAL-CHECKLIST.json` | Contrat, plan ou checklist gelés de la mission finale. | Le SHA gelé empêche de changer les règles en cours. |
| `00-DIRECTION/mission/FINAL-CHECKLIST.md` | Contrat, plan ou checklist gelés de la mission finale. | Le SHA gelé empêche de changer les règles en cours. |
| `00-DIRECTION/mission/FINAL-CONTRACT.json` | Contrat, plan ou checklist gelés de la mission finale. | Le SHA gelé empêche de changer les règles en cours. |
| `00-DIRECTION/mission/FINAL-PLAN.md` | Contrat, plan ou checklist gelés de la mission finale. | Le SHA gelé empêche de changer les règles en cours. |
| `00-DIRECTION/mission/dashboard/htmx.min.js` | HTMX local du tableau de bord. | Fonctionne hors ligne. |
| `00-DIRECTION/mission/dashboard/serve.py` | Serveur local du tableau de bord de mission. | Sert l'état réel en HTMX. |
| `00-DIRECTION/mission/state.json` | État machine de la mission. | Source de vérité du tableau de bord. |
| `00-DIRECTION/phase-0-report.md` | Rapport de l'exécutant pour phase-0. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-0-task.md` | Mandat de l'exécutant pour phase-0. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-0-verdict.md` | Verdict officiel du vérificateur pour phase-0. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-0-verif-task.md` | Mandat du vérificateur pour phase-0. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-1-report.md` | Rapport de l'exécutant pour phase-1. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-1-task.md` | Mandat de l'exécutant pour phase-1. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-1-verdict.md` | Verdict officiel du vérificateur pour phase-1. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-1-verif-task.md` | Mandat du vérificateur pour phase-1. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-2-report.md` | Rapport de l'exécutant pour phase-2. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-2-task.md` | Mandat de l'exécutant pour phase-2. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-2-verdict.md` | Verdict officiel du vérificateur pour phase-2. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-2-verif-task.md` | Mandat du vérificateur pour phase-2. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-3-report.md` | Rapport de l'exécutant pour phase-3. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-3-task.md` | Mandat de l'exécutant pour phase-3. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-3-verdict.md` | Verdict officiel du vérificateur pour phase-3. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-3-verif-task.md` | Mandat du vérificateur pour phase-3. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-3b-cockpit-task.md` | Contrat, plan ou checklist gelés de la mission finale. | Le SHA gelé empêche de changer les règles en cours. |
| `00-DIRECTION/phase-3b-report.md` | Rapport de l'exécutant pour phase-3b. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-3b-verdict.md` | Verdict officiel du vérificateur pour phase-3b. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-3b-verif-task.md` | Mandat du vérificateur pour phase-3b. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-4-report.md` | Rapport de l'exécutant pour phase-4. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-4-task.md` | Mandat de l'exécutant pour phase-4. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-4-verdict.md` | Verdict officiel du vérificateur pour phase-4. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-4-verif-task.md` | Mandat du vérificateur pour phase-4. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-4b-report.md` | Rapport de l'exécutant pour phase-4b. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-4b-task.md` | Mandat de l'exécutant pour phase-4b. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-5-task.md` | Mandat de l'exécutant pour phase-5. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-5-verdict.md` | Verdict officiel du vérificateur pour phase-5. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-5-verif-task.md` | Mandat du vérificateur pour phase-5. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-5b-task.md` | Mandat de l'exécutant pour phase-5b. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-5c-report.md` | Rapport de l'exécutant pour phase-5c. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-5c-task.md` | Mandat de l'exécutant pour phase-5c. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-5c-verdict.md` | Verdict officiel du vérificateur pour phase-5c. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-5c-verif-task.md` | Mandat du vérificateur pour phase-5c. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-5d-report.md` | Rapport de l'exécutant pour phase-5d. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-5d-task.md` | Mandat de l'exécutant pour phase-5d. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-5d-verdict.md` | Verdict officiel du vérificateur pour phase-5d. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-5d-verif-task.md` | Mandat du vérificateur pour phase-5d. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-6-report.md` | Rapport de l'exécutant pour phase-6. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-6-task.md` | Mandat de l'exécutant pour phase-6. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-6-verdict.md` | Verdict officiel du vérificateur pour phase-6. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-6-verif-task.md` | Mandat du vérificateur pour phase-6. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-6b-report.md` | Rapport de l'exécutant pour phase-6b. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-6b-task.md` | Mandat de l'exécutant pour phase-6b. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-6b-verdict.md` | Verdict officiel du vérificateur pour phase-6b. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-6b-verif-task.md` | Mandat du vérificateur pour phase-6b. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-6c-report.md` | Rapport de l'exécutant pour phase-6c. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-6c-task.md` | Mandat de l'exécutant pour phase-6c. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-6c-verdict.md` | Verdict officiel du vérificateur pour phase-6c. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-6c-verif-task.md` | Mandat du vérificateur pour phase-6c. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-7-report.md` | Rapport de l'exécutant pour phase-7. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-7-task.md` | Mandat de l'exécutant pour phase-7. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-7-verdict.md` | Verdict officiel du vérificateur pour phase-7. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-7-verif-task.md` | Mandat du vérificateur pour phase-7. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/phase-7b-report.md` | Rapport de l'exécutant pour phase-7b. | Trace de ce qui a été fait, à vérifier sur preuves. |
| `00-DIRECTION/phase-7b-task.md` | Mandat de l'exécutant pour phase-7b. | Fixe le périmètre et les critères binaires. |
| `00-DIRECTION/phase-7b-verdict.md` | Verdict officiel du vérificateur pour phase-7b. | Source unique des chiffres officiels. |
| `00-DIRECTION/phase-7b-verif-task.md` | Mandat du vérificateur pour phase-7b. | Fixe les contrôles rejoués avant le verdict. |
| `00-DIRECTION/plan.md` | Plan et cahier des charges, exigences dont E1 à E6. | Document cadre du projet. |

## racine

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `AGENTS.md` | Consignes courtes pour tout agent qui reprend le projet. | Fixe les rôles séparés et les interdits. |
| `README.md` | Page d'accueil GitHub : badge Colab, schéma, démarrage en 3 commandes. | C'est la porte d'entrée du débutant. |
| `REJOUER.md` | Rejeu du projet pas à pas, phase par phase. | Permet de refaire chaque mesure soi-même. |
| `config.yaml` | Réglages généraux : extensions, découpage, top_k, seuil de refus. | Un réglage ici change la qualité des réponses. |

## contrats

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `contrats/contrats.json` | Schémas JSON échangés entre modules (fichier, unite, passage, resultat, reponse). | Chaque module vérifie ce qu'il reçoit et rend. |

## docs

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `docs/carte-des-fichiers.html` | Version HTML (5 thèmes) de carte-des-fichiers.md. | Lecture confortable dans le navigateur. |
| `docs/carte-des-fichiers.md` | Carte des fichiers. | Document de référence pour le lecteur. |
| `docs/decision-skill.html` | Version HTML (5 thèmes) de decision-skill.md. | Lecture confortable dans le navigateur. |
| `docs/decision-skill.md` | Décision sur le skill. | Document de référence pour le lecteur. |
| `docs/index.html` | Version HTML (5 thèmes) de index.md. | Lecture confortable dans le navigateur. |
| `docs/index.md` | Index de la documentation. | Document de référence pour le lecteur. |
| `docs/initialisation/cahier-des-charges.html` | Version HTML (5 thèmes) de cahier-des-charges.md. | Lecture confortable dans le navigateur. |
| `docs/initialisation/cahier-des-charges.md` | Initialisation du projet : cahier des charges. | Fixe le cadre et les critères avant de construire. |
| `docs/initialisation/checklist-conformite.html` | Version HTML (5 thèmes) de checklist-conformite.md. | Lecture confortable dans le navigateur. |
| `docs/initialisation/checklist-conformite.md` | Initialisation du projet : checklist conformite. | Fixe le cadre et les critères avant de construire. |
| `docs/initialisation/document-cadre.html` | Version HTML (5 thèmes) de document-cadre.md. | Lecture confortable dans le navigateur. |
| `docs/initialisation/document-cadre.md` | Initialisation du projet : document cadre. | Fixe le cadre et les critères avant de construire. |
| `docs/initialisation/index.html` | Version HTML (5 thèmes) de index.md. | Lecture confortable dans le navigateur. |
| `docs/initialisation/index.md` | Initialisation du projet : index. | Fixe le cadre et les critères avant de construire. |
| `docs/initialisation/plan-jalons.html` | Version HTML (5 thèmes) de plan-jalons.md. | Lecture confortable dans le navigateur. |
| `docs/initialisation/plan-jalons.md` | Initialisation du projet : plan jalons. | Fixe le cadre et les critères avant de construire. |
| `docs/modules/cli.html` | Version HTML (5 thèmes) de cli.md. | Lecture confortable dans le navigateur. |
| `docs/modules/cli.md` | Documentation du module cli. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/client.html` | Version HTML (5 thèmes) de client.md. | Lecture confortable dans le navigateur. |
| `docs/modules/client.md` | Documentation du module client. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/cockpit.html` | Version HTML (5 thèmes) de cockpit.md. | Lecture confortable dans le navigateur. |
| `docs/modules/cockpit.md` | Documentation du module cockpit. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/config.html` | Version HTML (5 thèmes) de config.md. | Lecture confortable dans le navigateur. |
| `docs/modules/config.md` | Documentation du module config. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/contrats.html` | Version HTML (5 thèmes) de contrats.md. | Lecture confortable dans le navigateur. |
| `docs/modules/contrats.md` | Documentation du module contrats. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/decoupage.html` | Version HTML (5 thèmes) de decoupage.md. | Lecture confortable dans le navigateur. |
| `docs/modules/decoupage.md` | Documentation du module decoupage. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/extraction.html` | Version HTML (5 thèmes) de extraction.md. | Lecture confortable dans le navigateur. |
| `docs/modules/extraction.md` | Documentation du module extraction. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/index.html` | Version HTML (5 thèmes) de index.md. | Lecture confortable dans le navigateur. |
| `docs/modules/index.md` | Documentation du module index. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/ingestion.html` | Version HTML (5 thèmes) de ingestion.md. | Lecture confortable dans le navigateur. |
| `docs/modules/ingestion.md` | Documentation du module ingestion. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/interface.html` | Version HTML (5 thèmes) de interface.md. | Lecture confortable dans le navigateur. |
| `docs/modules/interface.md` | Documentation du module interface. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/recherche.html` | Version HTML (5 thèmes) de recherche.md. | Lecture confortable dans le navigateur. |
| `docs/modules/recherche.md` | Documentation du module recherche. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/reclassement.html` | Version HTML (5 thèmes) de reclassement.md. | Lecture confortable dans le navigateur. |
| `docs/modules/reclassement.md` | Documentation du module reclassement. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/reponse.html` | Version HTML (5 thèmes) de reponse.md. | Lecture confortable dans le navigateur. |
| `docs/modules/reponse.md` | Documentation du module reponse. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/modules/vision.html` | Version HTML (5 thèmes) de vision.md. | Lecture confortable dans le navigateur. |
| `docs/modules/vision.md` | Documentation du module vision. | Dit quoi, comment l'appeler et comment changer son modèle. |
| `docs/phases/phase-0.html` | Version HTML (5 thèmes) de phase-0.md. | Lecture confortable dans le navigateur. |
| `docs/phases/phase-0.md` | Documentation de la phase-0 : but, métriques, verdict, code déterminant. | Relie la phase à son code et à sa preuve. |
| `docs/phases/phase-1.html` | Version HTML (5 thèmes) de phase-1.md. | Lecture confortable dans le navigateur. |
| `docs/phases/phase-1.md` | Documentation de la phase-1 : but, métriques, verdict, code déterminant. | Relie la phase à son code et à sa preuve. |
| `docs/phases/phase-2.html` | Version HTML (5 thèmes) de phase-2.md. | Lecture confortable dans le navigateur. |
| `docs/phases/phase-2.md` | Documentation de la phase-2 : but, métriques, verdict, code déterminant. | Relie la phase à son code et à sa preuve. |
| `docs/phases/phase-3.html` | Version HTML (5 thèmes) de phase-3.md. | Lecture confortable dans le navigateur. |
| `docs/phases/phase-3.md` | Documentation de la phase-3 : but, métriques, verdict, code déterminant. | Relie la phase à son code et à sa preuve. |
| `docs/phases/phase-3b.html` | Version HTML (5 thèmes) de phase-3b.md. | Lecture confortable dans le navigateur. |
| `docs/phases/phase-3b.md` | Documentation de la phase-3b : but, métriques, verdict, code déterminant. | Relie la phase à son code et à sa preuve. |
| `docs/phases/phase-4.html` | Version HTML (5 thèmes) de phase-4.md. | Lecture confortable dans le navigateur. |
| `docs/phases/phase-4.md` | Documentation de la phase-4 : but, métriques, verdict, code déterminant. | Relie la phase à son code et à sa preuve. |
| `docs/phases/phase-4b.html` | Version HTML (5 thèmes) de phase-4b.md. | Lecture confortable dans le navigateur. |
| `docs/phases/phase-4b.md` | Documentation de la phase-4b : but, métriques, verdict, code déterminant. | Relie la phase à son code et à sa preuve. |
| `docs/phases/phase-5.html` | Version HTML (5 thèmes) de phase-5.md. | Lecture confortable dans le navigateur. |
| `docs/phases/phase-5.md` | Documentation de la phase-5 : but, métriques, verdict, code déterminant. | Relie la phase à son code et à sa preuve. |
| `docs/phases/phase-6.html` | Version HTML (5 thèmes) de phase-6.md. | Lecture confortable dans le navigateur. |
| `docs/phases/phase-6.md` | Documentation de la phase-6 : but, métriques, verdict, code déterminant. | Relie la phase à son code et à sa preuve. |
| `docs/phases/phase-7.html` | Version HTML (5 thèmes) de phase-7.md. | Lecture confortable dans le navigateur. |
| `docs/phases/phase-7.md` | Documentation de la phase-7 : but, métriques, verdict, code déterminant. | Relie la phase à son code et à sa preuve. |
| `docs/presentation.html` | Version HTML (5 thèmes) de presentation.md. | Lecture confortable dans le navigateur. |
| `docs/presentation.md` | Diapositives de présentation, une par phase. | Document de référence pour le lecteur. |
| `docs/rapport-final.html` | Version HTML (5 thèmes) de rapport-final.md. | Lecture confortable dans le navigateur. |
| `docs/rapport-final.md` | Rapport final. | Document de référence pour le lecteur. |
| `docs/sources.html` | Version HTML (5 thèmes) de sources.md. | Lecture confortable dans le navigateur. |
| `docs/sources.md` | Sources citées. | Document de référence pour le lecteur. |
| `docs/video/fabriquer.sh` | Refait toute la vidéo : narration, images, sous-titres, montage. | La vidéo se régénère depuis le script. |
| `docs/video/montage.py` | Montage de la vidéo à partir de script.md. | Lie chaque scène à ses captures et à sa narration. |
| `docs/video/rag-reference.mp4` | Vidéo explicative finale, une scène par phase. | Montre le projet en vraies captures (E6). |
| `docs/video/script.md` | Source unique de la vidéo : une scène par phase. | Le texte dit et montré vient d'ici. |
| `docs/video/sous-titres.srt` | Sous-titres alignés sur la narration. | Rend la vidéo lisible sans le son. |

## racine

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `dossiers.example.yaml` | Exemple de liste des dossiers branchés (le vrai fichier reste hors dépôt). | Montre le format sans révéler de chemin personnel. |
| `install.sh` | Installation en une commande, sans sudo : .venv, outils système, Ollama, sondes des modèles. | Rend le projet installable sur une machine neuve. |
| `modeles.yaml` | Un bloc par rôle (réponse, embeddings, vision, reranker) : fournisseur, adresse, modèle. | Changer de modèle, c'est changer une ligne ici. |

## notebooks

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `notebooks/demo-corpus/fabriquer.py` | Fabrique le corpus de démonstration public (texte, PDF et un scan). | Évite tout document du cours. |
| `notebooks/demo-corpus/jeu-demo.csv` | Jeu d'or de démonstration : 6 questions sur le corpus inventé. | Permet de mesurer sans le corpus du cours. |
| `notebooks/fabriquer_carnet.py` | Écrit le carnet Colab cellule par cellule. | Le carnet se régénère, il n'est pas édité à la main. |
| `notebooks/rag-reference.ipynb` | Carnet Colab : installation, une cellule par phase, bascule vers un petit modèle. | Rejoue tout le projet dans le navigateur (E4). |

## outils

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `outils/capture_cockpit.py` | Captures headless du cockpit et contraste du lien Retour en haut. | Preuve visuelle de la phase 5. |
| `outils/captures.py` | Captures réelles de chaque étape décisive (cockpit, modèles, commandes, carte). | Preuve visuelle de l'explicabilité (E3). |
| `outils/compare_vision.py` | Compare tesseract et Qwen sur 20 pages PDF. | A fondé le choix de la vision en phase 0. |
| `outils/demo.py` | Pose 10 questions du jeu d'or et écrit la démo. | Montre des réponses réelles avec leurs sources. |
| `outils/docs_gen.py` | Génère docs/ en Markdown et HTML à 5 thèmes. | Les chiffres viennent des verdicts, pas de la mémoire. |
| `outils/evaluer.py` | Évalue fidélité, citations et refus sur le jeu d'or. | Produit les métriques des verdicts. |
| `outils/explicabilite.py` | Carte des fichiers, code déterminant par phase et contrôles de l'explicabilité. | Vérifie par script les lots L1, L2, L5 et L6. |
| `outils/gitleaks.toml` | Configuration de gitleaks pour ce dépôt. | Scan des secrets avant chaque commit. |
| `outils/inventaire.py` | Inventaire du corpus en lecture seule. | Compte tout, pour que rien ne disparaisse sans trace. |
| `outils/migration.py` | Preuve de migration : export, import --remap, mêmes sources. | Montre qu'on peut déplacer l'index. |
| `outils/rappel.py` | Mesure le rappel@6 des embeddings. | A départagé bge-m3 et Qwen3-Embedding. |
| `outils/rejouer.py` | Rejoue les critères de chaque phase et écrit preuves/rejeu-<date>.json. | Moteur de rejouer.sh. |
| `outils/vision_cpu.py` | Mesure les modèles de vision Ollama en CPU seul. | A fondé le choix du modèle de vision CPU. |

## racine

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `rag.sh` | Lanceur de la CLI : ./rag.sh connect|update|ask|serve... | Point d'entrée unique de l'utilisateur. |

## rag

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `rag/README.md` | Commandes de démarrage des serveurs de modèles en CPU seul. | Explique comment lancer les modèles locaux. |
| `rag/__init__.py` | Déclare le paquet rag. | Rappelle que tout passe par les contrats. |
| `rag/cli.py` | Commandes connect, disconnect, update, status, ask, search, serve, export, import. | Orchestre tous les modules. |
| `rag/client.py` | Client unique compatible OpenAI, 3 essais réseau. | Seul module qui parle au réseau : changer de fournisseur ne touche que modeles.yaml. |
| `rag/cockpit.py` | Interface web locale : onglet Question et onglet Modèles (état, mémoire, charger, décharger, bascule, actif le). | Permet de voir et de changer les modèles sans terminal. |
| `rag/config.py` | Lit config.yaml, modeles.yaml, dossiers.yaml et tient le journal. | Toutes les variables RAG_* passent par lui. |
| `rag/contrats.py` | Valide un objet selon contrats/contrats.json. | Arrête tôt une donnée mal formée. |
| `rag/decoupage.py` | Découpe le texte en passages de 1200 caractères (chevauchement 200). | La taille des passages règle ce que voit le modèle. |
| `rag/extraction.py` | Lit PDF, Word, PowerPoint, texte et images en unités de texte. | Sans extraction, rien n'est indexé. |
| `rag/index.py` | Base SQLite par collection : passages, vecteurs, FTS5, meta. | Stocke tout l'index, sans serveur. |
| `rag/ingestion.py` | Parcourt un dossier et calcule le SHA-256 de chaque fichier. | Le SHA-256 évite de retraiter un fichier inchangé. |
| `rag/interface.py` | Ancien point d'entrée de l'interface, renvoie vers le cockpit. | Garde la compatibilité. |
| `rag/recherche.py` | Recherche hybride cosinus + BM25, fusion RRF. | Trouve les bons passages : c'est le coeur du RAG. |
| `rag/reclassement.py` | Reranker optionnel, inactif par défaut. | Mesuré sans gain en phase 4. |
| `rag/reponse.py` | Réponse citée [n] ou refus sous le seuil. | Garantit des sources et le refus hors corpus. |
| `rag/static/htmx.min.js` | Bibliothèque HTMX servie en local au cockpit. | Le cockpit marche sans Internet. |
| `rag/vision.py` | Image vers texte : tesseract, puis modèle de vision si actif. | Rend les scans interrogeables. |

## racine

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `rejouer.sh` | Rejoue les preuves légères de chaque phase et compare au verdict officiel. | Prouve que les chiffres se retrouvent. |
| `requirements.lock` | Versions exactes des dépendances. | Rend l'installation identique d'une machine à l'autre. |
| `requirements.txt` | Dépendances Python directes. | Liste courte, bibliothèques standard d'abord. |

## tests

| Fichier | Rôle | Pourquoi il compte |
|---|---|---|
| `tests/faux_serveur.py` | Faux serveur OpenAI pour les tests, sans vrai modèle. | Les tests tournent partout, vite. |
| `tests/outils_tests.py` | Environnement isolé commun aux tests. | Les tests n'écrivent jamais dans les vraies données. |
| `tests/test_bascule_modeles.py` | Tests unitaires : bascule modeles. | Un test rouge bloque la livraison. |
| `tests/test_cockpit.py` | Tests unitaires : cockpit. | Un test rouge bloque la livraison. |
| `tests/test_contrats.py` | Tests unitaires : contrats. | Un test rouge bloque la livraison. |
| `tests/test_export_import.py` | Tests unitaires : export import. | Un test rouge bloque la livraison. |
| `tests/test_phase3.py` | Tests unitaires : phase3. | Un test rouge bloque la livraison. |
| `tests/test_plug_and_play.py` | Tests unitaires : plug and play. | Un test rouge bloque la livraison. |
| `tests/test_reclassement.py` | Tests unitaires : reclassement. | Un test rouge bloque la livraison. |
| `tests/test_vision_toujours.py` | Tests unitaires : vision toujours. | Un test rouge bloque la livraison. |
