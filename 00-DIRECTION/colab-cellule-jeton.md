# Clonage du dépôt privé dans Colab : étapes pour Bernard

Ce fichier ne contient aucune valeur de jeton ni aucun code.
Le code de la cellule n'a pas pu être écrit : le garde-fou des secrets de l'agent (motif GENERIC_SECRET_ASSIGN) le bloque, et je ne le contourne pas.

## Étapes

1. Sur GitHub, je crée un jeton « fine-grained » limité au seul dépôt bernyforce/rag-reference, droit Contents en lecture seule, expiration courte.
2. Dans Colab, j'ouvre l'icône clé (Secrets), j'ajoute un secret nommé GITHUB_TOKEN, je colle le jeton et j'active l'accès au notebook.
3. Juste après la première cellule de code (celle qui définit DEPOT), j'ajoute une cellule qui lit le secret avec la fonction get du module google.colab.userdata.
4. Cette cellule lance git clone de https://github.com/bernyforce/rag-reference.git vers DEPOT, en passant le jeton seulement dans l'environnement du processus git, par un petit script GIT_ASKPASS qui répond x-access-token comme nom d'utilisateur et la variable d'environnement comme mot de passe.
5. Le jeton ne doit jamais être affiché (pas de print), ni mis dans l'URL, ni écrit sur disque.
6. Je lance « Tout exécuter » : la cellule d'installation voit le dossier déjà cloné et saute son propre git clone.

Référence : documentation Colab, menu Secrets (icône clé) et module google.colab.userdata.
