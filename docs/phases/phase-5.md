# Phase 5 : Rejouable et documenté

[Index](../index.md)

## But
Rendre le dépôt rejouable (export, import, installation, rejeu) et documenter.

## Fait et métriques réelles
- Verdict de la 3e tentative (5d) : D1 PASS (2 passages, code 0, lien interface dans index.md et index.html), D2 PASS (md5 interface.md identique avant et après), D3 PASS avec réserve (unittest code 0 mais 0 test découvert), V4 PASS, V5 PASS.
- Export puis import avec `--remap` : `preuves/phase-5/migration.json`.
- Installation propre : `preuves/phase-5/install.txt`.
- gitleaks : `preuves/phase-5/gitleaks.txt`.
- Contraste du lien Retour en haut : `preuves/phase-5/contraste.json`.
- Vérifications du vérificateur : `preuves/phase-5/verif3/`.

## Preuve
Dossier : `preuves/phase-5/`

## Verdict officiel
PASS (3e tentative, réserve D3). Source : `00-DIRECTION/phase-5d-verdict.md`.

<!-- code-determinant:debut -->
## Code déterminant

Emplacement : `rag/cli.py:235-245`

```python
    with tempfile.TemporaryDirectory() as tmp:
        with tarfile.open(a.fichier, "r:gz") as t:
            for m in t.getmembers():
                if not m.isfile() or m.name.startswith("/") or ".." in Path(m.name).parts:
                    print(f"Membre refusé: {m.name}", file=sys.stderr)
                    return 1
            t.extractall(tmp, filter="data")
        manifeste = json.loads((Path(tmp) / "MANIFEST.json").read_text(encoding="utf-8"))
        for nom, sha in manifeste.items():
            if not (Path(tmp) / nom).is_file() or _sha(Path(tmp) / nom) != sha:
                print(f"Manifeste invalide pour {nom}", file=sys.stderr)
```

Explication : L'import refuse toute archive dangereuse : chemin absolu, `..`, ou SHA-256 différent du manifeste. On peut déplacer l'index sans risque.

<!-- code-determinant:fin -->
