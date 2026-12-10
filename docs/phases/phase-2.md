# Phase 2 : Plug and play

[Index](../index.md)

## But
Brancher le sous-ensemble réel et vérifier connect, update, disconnect.

## Fait et métriques réelles
- Couverture : écart 0 (A61 36/36, A62 4/4).
- `update` : traites=0 pour A61 et A62.
- Disconnect sur copie : A61 137 passages puis supprimée, A62 111 inchangé.

## Preuve
Dossier : `preuves/phase-2/`

## Verdict officiel
PASS. Source : `00-DIRECTION/phase-2-verdict.md`.

<!-- code-determinant:debut -->
## Code déterminant

Emplacement : `rag/cli.py:21-46`

```python
def cmd_connect(a):
    chemin = Path(a.dossier).expanduser().resolve()
    if not chemin.is_dir():
        print(f"Dossier introuvable: {chemin}", file=sys.stderr)
        return 1
    liste = config.dossiers()
    nom = config.nom_collection(chemin)
    if not any(d["chemin"] == str(chemin) for d in liste):
        liste.append({"chemin": str(chemin), "collection": nom})
        config.ecrire_dossiers(liste)
    _sortie({"connecte": str(chemin), "collection": nom})
    return 0


def cmd_disconnect(a):
    chemin = str(Path(a.dossier).expanduser().resolve())
    liste = config.dossiers()
    cible = [d for d in liste if d["chemin"] == chemin]
    if not cible:
        print(f"Dossier non branché: {chemin}", file=sys.stderr)
        return 0
    config.ecrire_dossiers([d for d in liste if d["chemin"] != chemin])
    for d in cible:
        shutil.rmtree(config.dossier_collection(d["collection"]), ignore_errors=True)
    _sortie({"deconnecte": chemin, "collections_supprimees": [d["collection"] for d in cible]})
    return 0
```

Explication : `connect` ajoute le dossier à `dossiers.yaml`, `disconnect` le retire et efface sa collection, et elle seule. C'est ce qui rend l'outil prêt à l'emploi.

<!-- code-determinant:fin -->
