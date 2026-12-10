# Phase 3b : Cockpit

[Index](../index.md)

## But
Interface web locale avec onglet Modèles.

## Fait et métriques réelles
- 4 tests du cockpit et suite de 25 tests, code 0.
- 5 routes en 200, bind 127.0.0.1, 5 thèmes appliqués.
- Bascule sur copie : sauvegarde créée, journal ajouté, vrai `modeles.yaml` inchangé.

## Preuve
Dossier : `preuves/phase-3b/`

## Verdict officiel
PASS. Source : `00-DIRECTION/phase-3b-verdict.md`.

<!-- code-determinant:debut -->
## Code déterminant

Emplacement : `rag/cockpit.py:175-188`

```python
def basculer(role, modele, qui="cockpit"):
    """Change `modele:` du bloc du rôle dans modeles.yaml (commentaires conservés), sauvegarde horodatée avant."""
    modele = modele.strip()
    if not re.fullmatch(r"[\w./:@+-]+", modele):
        raise ValueError("nom de modèle invalide")
    f = config.fichier_modeles()
    if role not in config.modeles():
        raise KeyError(f"rôle inconnu : {role}")
    rep = f.parent / ".backups"
    rep.mkdir(exist_ok=True)
    sauve = rep / f"{f.name}.bak-{datetime.datetime.now():%Y%m%d-%H%M%S-%f}"
    shutil.copy2(f, sauve)
    if sauve.read_bytes() != f.read_bytes():
        raise RuntimeError("sauvegarde non conforme, modification annulée")
```

Explication : Avant de changer de modèle, le cockpit copie `modeles.yaml` dans `.backups/` et vérifie la copie octet pour octet. Si la copie diffère, rien n'est modifié.

Emplacement : `rag/cockpit.py:51-57`

```python
def actif_le(date_heure):
    """Dernier événement « bascule » par rôle, à la date donnée ou avant (ISO). Rend {role: modele}."""
    res = {}
    for e in sorted(evenements(), key=lambda e: e["horodatage"]):
        if e.get("action") == "bascule" and e["horodatage"] <= date_heure:
            res[e["role"]] = e["modele"]
    return res
```

Explication : La requête « actif le » relit le journal des bascules et rend, pour chaque rôle, le dernier modèle actif à la date demandée.

<!-- code-determinant:fin -->
