# Vidéo explicative : le RAG de référence

Ce fichier est la source unique de la vidéo. `fabriquer.sh` le lit et refait tout : narration, images, sous-titres, montage.
Format de chaque scène : un titre `## Scène N : ...`, puis les lignes `Commande`, `Preuve`, `Images` et le bloc `Narration`.
Les images sont réelles : pages HTML de `docs/` capturées par Playwright, sorties de commandes rejouées pour de vrai et rendues en texte sur fond sombre.
Les verdicts sont ceux des fichiers de verdict, sans arrondi flatteur.

## Scène 1 : Phase 0, le cadrage
But : savoir ce qu'on indexe avant de construire.
Ce qu'on fait : on compte les fichiers, on choisit le moteur de lecture des images, on écrit un jeu de questions d'or.
Commande : `./rejouer.sh 0`
Preuve : PASS. 28276 fichiers comptés égaux à `find`, 40 fichiers pris en charge, jeu d'or de 33 lignes.
Images: page:docs/phases/phase-0.html ; cmd:./rejouer.sh 0 ; page:docs/phases/phase-0.html@900
Narration:
Voici le RAG de référence. Un RAG, c'est un outil qui lit vos documents, puis répond à vos questions en citant la source. Le mot veut dire génération augmentée par la recherche.
Dans cette vidéo, je passe en revue chaque phase du projet, avec la preuve réelle de chacune. Les commandes que vous allez voir ont été rejouées pour de vrai, pour la vidéo.
Je commence par la phase zéro, le cadrage. Avant de construire, je veux savoir ce que je vais indexer.
Je compte d'abord ce qu'il y a dans le dossier du cours. Il y a vingt-huit mille deux cent soixante-seize fichiers, mais seulement quarante sont des documents que je sais lire : des PDF, des documents Word, des présentations et des images.
Le reste, c'est du code, des caches et des extensions. Je le laisse de côté, mais je le compte, pour que rien ne disparaisse sans trace.
Je teste ensuite deux lecteurs d'images sur vingt pages. Tesseract obtient zéro virgule neuf six neuf neuf. Le modèle Qwen obtient zéro virgule neuf neuf huit neuf. Je retiens Qwen.
J'écris enfin un jeu de trente-trois questions avec la bonne réponse : vingt-trois sur du texte, cinq sur des images, et cinq dont la réponse n'est pas dans les documents. C'est la règle du jeu, fixée avant de mesurer quoi que ce soit.
La commande de rejeu confirme que vingt-huit mille deux cent soixante-seize égale vingt-huit mille deux cent soixante-seize, et que le jeu d'or a bien trente-trois lignes. Verdict officiel : PASS.

## Scène 2 : Phase 1, la construction
But : écrire le code du RAG, en petits modules simples.
Ce qu'on fait : treize modules, quatorze tests, aucun secret dans les fichiers.
Commande : `.venv/bin/python -m unittest discover -s tests`
Preuve : PASS. 14 tests, code 0 ; 13 modules ; gitleaks 0 fuite. Rejeu d'aujourd'hui : suite complète de 25 tests, OK.
Images: page:docs/phases/phase-1.html ; cmd:./rejouer.sh 1 ; cmd:.venv/bin/python -m unittest discover -s tests 2>&1 | tail -n 6
Narration:
Phase un : la construction.
Le code tient en treize modules. Chacun fait une seule chose : découper les documents, chercher, répondre, lire une image, parler au modèle, ou tenir le journal.
Seul le module client a le droit d'appeler le réseau. Ça évite les surprises, et ça rend le code facile à relire.
Les modèles se changent dans un seul fichier, qui s'appelle modeles point yaml. Changer de fournisseur, c'est changer un bloc de ce fichier, rien d'autre. Aucune clé secrète n'est écrite dans le dépôt : le fichier ne contient que le nom de la variable d'environnement.
L'installation tient dans un script, sans droits d'administrateur.
À l'époque, le vérificateur, un agent distinct de moi, a relancé quatorze tests, avec le code de sortie zéro. Il a aussi passé gitleaks, l'outil qui cherche les secrets oubliés dans le code : zéro fuite.
Depuis, d'autres phases ont ajouté des tests. Vous voyez à l'écran la suite complète d'aujourd'hui, rejouée pour cette vidéo : vingt-cinq tests, tous OK. Verdict officiel de la phase : PASS.

## Scène 3 : Phase 2, brancher et débrancher un dossier
But : que l'outil soit prêt à l'emploi, sans réglage.
Ce qu'on fait : on indexe deux dossiers, on relance sans rien changer, on en retire un.
Commande : `./rejouer.sh 2`
Preuve : PASS. Couverture 40 sur 40 (A61 36 sur 36, A62 4 sur 4) ; update à 0 traité ; retrait d'un dossier sur copie, l'autre intact.
Images: page:docs/phases/phase-2.html ; cmd:./rejouer.sh 2
Narration:
Phase deux : brancher et débrancher.
Le but est que l'outil soit prêt à l'emploi. On lui donne un dossier, il s'occupe du reste.
Je branche deux dossiers de cours. L'outil lit les quarante fichiers pris en charge : trente-six pour le premier, quatre pour le second. L'écart avec l'inventaire de la phase zéro est de zéro.
Ensuite je relance la mise à jour sans rien changer. Elle ne retraite aucun fichier : zéro traité. L'outil ne refait pas le travail pour rien, et il ne perd pas de temps.
Enfin je débranche un dossier, sur une copie de sécurité, pour ne pas toucher aux vraies données. Ses cent trente-sept passages disparaissent de l'index. L'autre dossier garde ses cent onze passages, intacts.
Un passage, c'est un morceau de document, par exemple quelques paragraphes d'une page. C'est l'unité que l'outil retrouve et cite.
La sortie à l'écran vient du rejeu réel de cette phase. Verdict officiel : PASS.

## Scène 4 : Phase 3, choisir les modèles sur processeur seul
But : choisir les modèles qui tournent sans carte graphique.
Ce qu'on fait : on compare deux modèles d'embeddings, puis deux modèles de réponse, sur les mêmes questions.
Commande : `./rejouer.sh 3`
Preuve : PARTIEL (citations sous le seuil). 35B : fidélité 27 sur 28 = 0,9643, citations 24 sur 28 = 0,8571, refus 5 sur 5. Seuil de citations 0,95 non atteint.
Images: page:docs/phases/phase-3.html ; cmd:./rejouer.sh 3 ; page:docs/phases/phase-3.html@900
Narration:
Phase trois : les modèles, sur processeur seul.
Mon ordinateur n'a pas de carte graphique dédiée. Je dois donc choisir des modèles qui tournent sur le processeur, et je le mesure.
Pour retrouver les bons passages, je compare deux modèles d'embeddings, c'est-à-dire des modèles qui transforment le texte en nombres pour mesurer la ressemblance. BGE-M3 retrouve la bonne page dans zéro virgule neuf deux huit six des cas, contre zéro virgule huit cinq sept un pour l'autre. Je garde BGE-M3.
Pour rédiger la réponse, je compare un petit modèle de quatre milliards de paramètres et un grand de trente-cinq milliards.
Le petit est fidèle dans vingt-deux cas sur vingt-huit, et il cite la bonne source vingt et une fois sur vingt-huit. Le grand est fidèle vingt-sept fois sur vingt-huit, soit zéro virgule neuf six quatre trois.
Les deux refusent correctement les cinq questions hors corpus : cinq sur cinq.
Mais les citations du grand modèle restent à vingt-quatre sur vingt-huit, soit zéro virgule huit cinq sept un, pour un seuil de zéro virgule neuf cinq. Je ne cache pas cet écart, et je ne l'arrange pas. Le vérificateur a conclu : PARTIEL, parce que les citations restent sous le seuil.

## Scène 5 : Phase 3b, le cockpit
But : une page simple pour poser une question et changer de modèle.
Ce qu'on fait : un petit serveur local, cinq thèmes, une bascule de modèle sécurisée.
Commande : `./rejouer.sh 3b`
Preuve : PASS. 4 tests du cockpit et 25 tests au total, code 0 ; 5 routes en 200 ; bascule sur copie avec sauvegarde.
Images: page:docs/phases/phase-3b.html ; cmd:./rejouer.sh 3b ; clip:cockpit
Narration:
Phase trois b : le cockpit.
C'est une page web locale, qui n'écoute que sur mon ordinateur, à l'adresse un deux sept point zéro point zéro point un. Personne d'autre sur le réseau ne peut s'y connecter.
On y pose une question, et on voit quel modèle est actif à une date donnée.
Vous voyez ici la vraie page, en train de tourner, filmée pour cette vidéo. Elle propose cinq thèmes, de Windows quatre-vingt-dix-huit jusqu'à un thème sombre. Le choix se garde d'une visite à l'autre.
Pour changer de modèle, le cockpit fait d'abord une sauvegarde du fichier, puis il écrit une ligne dans un journal. On peut donc toujours revenir en arrière, et savoir qui a changé quoi.
Le vérificateur a testé cette bascule sur une copie : le vrai fichier de configuration n'a pas bougé, son empreinte est restée identique.
Quatre tests du cockpit, vingt-cinq tests au total, code zéro, et cinq routes qui répondent. Verdict officiel : PASS.

## Scène 6 : Phase 4, la mesure sur le dossier Automne 2026
But : mesurer la qualité sur les vrais documents du cours.
Ce qu'on fait : on indexe le dossier, on pose les vingt-huit questions, on compare aux seuils.
Commande : `./rejouer.sh 4`
Preuve : PARTIEL. Fidélité 0,9643 PASS, refus 1,0 PASS, citations 0,8929 FAIL (seuil 0,95). Essai 4b rejeté : 0,8214 / 0,8214 / 1,0.
Images: page:docs/phases/phase-4.html ; cmd:./rejouer.sh 4 ; page:docs/phases/phase-4b.html
Narration:
Phase quatre : la mesure sur le dossier de l'automne deux mille vingt-six.
Ici, on passe aux vrais documents du cours. J'indexe le dossier, je pose les questions du jeu d'or, et je compare aux seuils que j'avais fixés avant de mesurer.
La fidélité est de zéro virgule neuf six quatre trois. Les refus, quand la réponse n'est pas dans les documents, sont parfaits : un virgule zéro.
Mais les citations n'atteignent que zéro virgule huit neuf deux neuf. Le seuil était de zéro virgule neuf cinq. Trois questions sont en cause : la onze, la douze et la vingt-huit.
J'aurais pu modifier la bonne réponse pour coller au système. Je ne l'ai pas fait, ce serait tricher. Le verdict officiel est donc PARTIEL, pas PASS.
J'ai ensuite tenté un essai, la phase quatre b : lire toutes les images avec le modèle de vision. Les trois chiffres ont baissé, à zéro virgule huit deux un quatre pour la fidélité et pour les citations. J'ai rejeté l'essai et restauré l'index d'origine.
Un fait reste utile : la question vingt-quatre, posée sur une image, reçoit la bonne réponse, avec la capture comme source. Le journal des décisions, lui, a échoué au contrôle du vérificateur, et le rapport final le dit.

## Scène 7 : Phase 5, rejouable et documenté
But : que n'importe qui refasse tout, depuis zéro.
Ce qu'on fait : export et import, rejeu automatique, documentation en deux versions, recherche de secrets.
Commande : `./rejouer.sh 5`
Preuve : verdict PASS après 3 tentatives (`00-DIRECTION/phase-5d-verdict.md`). Migration : 10 questions sur 10 avec les mêmes sources. Export code 0, gitleaks 0 fuite.
Images: page:docs/phases/phase-5.html ; cmd:./rejouer.sh 5 ; page:docs/index.html
Narration:
Phase cinq : rejouable et documenté.
Le but, c'est que n'importe qui refasse tout, depuis zéro, et obtienne les mêmes preuves.
J'exporte tout l'index dans une archive de sept fichiers vérifiés. Je l'importe dans un dossier neuf. Puis je pose les dix questions de la démo aux deux endroits : les sources citées sont identiques, dix sur dix.
La commande rejouer, que vous voyez tourner, relance les preuves légères de chaque phase. Elle sort en erreur tant qu'une phase n'est pas entièrement PASS. La phase quatre est donc annoncée PARTIEL, parce que le seuil de citations n'y est pas atteint. Je ne la maquille pas.
La documentation existe en deux versions, Markdown et HTML, avec un petit sélecteur de cinq thèmes et un bouton pour remonter en haut de page. Il y a une page par module et une page par phase.
Gitleaks ne trouve aucune fuite, et les données personnelles ont été retirées de git.
Le vérificateur a rendu son verdict : PASS, après trois tentatives. Il a signalé une réserve, aucun test unitaire n'est découvert par la commande de test.

## Scène 8 : Phase 7, le rejeu à froid
But : un clone propre, une session neuve, le même verdict.
Ce qu'on fait : rien encore.
Commande : `./rejouer.sh 7`
Preuve : non faite. Aucun dossier `preuves/phase-7/`.
Images: page:docs/phases/phase-7.html ; cmd:./rejouer.sh 7 ; cmd:ls preuves/phase-7
Narration:
Phase sept : le rejeu à froid.
Le but est simple. Je prends un clone propre du dépôt, dans une session neuve, sans rien de ma machine, et je dois obtenir le même verdict que dans les autres phases.
C'est le test le plus honnête du projet, parce qu'il vérifie que tout ce qui est écrit suffit vraiment à refaire le travail.
Cette phase n'est pas faite. La commande de rejeu le dit elle-même : pas de rejeu léger pour cette phase. Et le dossier de preuves n'existe pas, comme vous le voyez avec la commande ls.
Je préfère vous le montrer tel quel. Une phase non faite reste marquée non faite, même dans une vidéo qui présente le projet. Je ne la remplace pas par une promesse.
Quand elle sera faite, elle aura son verdict, signé par un vérificateur distinct de l'exécutant, avec des preuves sur disque.

## Scène 9 : L'effet final
But : montrer ce que l'outil donne à un utilisateur.
Ce qu'on fait : brancher un dossier, poser une question, voir la source citée.
Commande : `./rag.sh search "theme_win98 thème sélectionné liste déroulante"`
Verdicts officiels :
| Phase | Verdict |
|---|---|
| 0, 1, 2, 3b | PASS |
| 3 | PARTIEL (citations sous le seuil) |
| 4 | PARTIEL (citations 0,8929 sous 0,95) |
| 5 | PASS après 3 tentatives |
| 6 | en vérification |
| 7 | à faire |
Preuve : la recherche renvoie la capture `theme_win98.png` ; la réponse de la question 24, enregistrée en phase 4, cite cette image (type image).
Images: page:docs/rapport-final.html ; cmd:./rag.sh search "theme_win98 thème sélectionné liste déroulante" 2>&1 | cut -c1-170 | head -n 9 ; cmd:grep -A4 "^## Q24" preuves/phase-4/demo.md
Narration:
Voici l'effet final, du point de vue d'un utilisateur.
Premier geste : je branche un dossier avec une seule commande, rag connect, suivie du chemin du dossier. L'outil lit les documents, les images aussi, et construit son index. Il ne demande aucun réglage.
Deuxième geste : je pose une question. Par exemple, quel thème est sélectionné dans la capture theme win98 ?
Troisième geste : je lis la réponse, et surtout sa source. Ici, la recherche, rejouée en direct, trouve la capture elle-même, dans le dossier du cours. C'est une image, pas un texte. Le modèle de vision a lu le texte écrit dans la capture, et c'est ce texte qui a été indexé.
La réponse complète a été enregistrée en phase quatre. Elle dit : le thème sélectionné est Windows quatre-vingt-dix-huit. Elle cite le fichier theme win98 point png, page un, de type image.
C'est la promesse du RAG de référence : un dossier, une question, une réponse, et la source à vérifier.
Pour finir, les chiffres de cette vidéo viennent tous des verdicts. Phases zéro, un, deux et trois b : PASS. Phase trois : PARTIEL, citations sous le seuil. Phase quatre : PARTIEL, citations zéro virgule huit neuf deux neuf, sous zéro virgule neuf cinq. Phase cinq : PASS après trois tentatives. Phase six : en vérification. Phase sept : à faire.
