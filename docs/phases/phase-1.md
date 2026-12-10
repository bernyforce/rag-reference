# Phase 1 : Construction

[Index](../index.md)

## But
Construire les modules, `modeles.yaml`, le client unique, la CLI et les tests.

## Fait et métriques réelles
- 14 tests, code 0.
- 13 modules, imports autorisés.
- gitleaks : 0 fuite.

## Preuve
Dossier : `preuves/phase-1/`

## Verdict officiel
PASS. Source : `00-DIRECTION/phase-1-verdict.md`.

<!-- code-determinant:debut -->
## Code déterminant

Emplacement : `rag/client.py:18-40`

```python
def _post(b, chemin, corps):
    url = b["base_url"].rstrip("/") + chemin
    entetes = {"Content-Type": "application/json"}
    if b.get("cle_env"):
        valeur = os.environ.get(b["cle_env"], "")
        if valeur:
            entetes["Authorization"] = "Bearer " + valeur
    donnees = json.dumps(corps).encode("utf-8")
    derniere = None
    for essai in range(3):
        try:
            req = urllib.request.Request(url, data=donnees, headers=entetes, method="POST")
            with urllib.request.urlopen(req, timeout=600) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429:
                raise RuntimeError(f"HTTP {e.code} sur {url}") from e
            derniere = e
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            derniere = e
        if essai < 2:
            time.sleep(1 + essai)  # attente croissante : 1 s puis 2 s
    raise RuntimeError(f"échec réseau après 3 essais sur {url}: {derniere}")
```

Explication : C'est le seul endroit qui parle au réseau. La clé n'est jamais écrite : on lit seulement le NOM de la variable d'environnement. En cas de panne, 3 essais avec une attente de 1 s puis 2 s.

<!-- code-determinant:fin -->
