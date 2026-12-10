# Phase 3 : Choix des modèles en CPU seul

[Index](../index.md)

## But
Choisir les modèles légers sur le jeu d'or, en CPU seul.

## Fait et métriques réelles
- Embeddings : bge-m3 rappel@6 0,9286 contre Qwen3-Embedding-0.6B 0,8571.
- Réponse 4B : fidélité 22/28=0,7857, citations 21/28=0,75, refus 5/5=1,0.
- Réponse 35B : fidélité 27/28=0,9643, citations 24/28=0,8571, refus 5/5=1,0.
- Écart : seuil citations 0,95 non atteint (0,8571), accepté par le mandat. Or trop strict sur Q11 et Q12.
- 16 tests OK.

## Preuve
Dossier : `preuves/phase-3/`

## Verdict officiel
PARTIEL (le fichier de verdict écrit : PASS avec écarts ; citations 0,8571 < 0,95). Source : `00-DIRECTION/phase-3-verdict.md`.

<!-- code-determinant:debut -->
## Code déterminant

Emplacement : `rag/recherche.py:45-51`

```python
    dense.sort(key=lambda t: -t[0])
    lexical.sort(key=lambda t: t[0])
    rrf = {}
    for rang, (_, nom, id_) in enumerate(dense[:CANDIDATS]):
        rrf[(nom, id_)] = rrf.get((nom, id_), 0.0) + 1.0 / (K_RRF + rang + 1)
    for rang, (_, nom, id_) in enumerate(lexical[:CANDIDATS]):
        rrf[(nom, id_)] = rrf.get((nom, id_), 0.0) + 1.0 / (K_RRF + rang + 1)
```

Explication : Fusion RRF : chaque passage gagne 1/(60 + rang) dans la liste par sens (cosinus) et dans la liste par mots (BM25). Un passage bien classé dans les deux listes passe devant.

Emplacement : `rag/reponse.py:10-13`

```python
def repondre(question, resultats, reglages):
    """Rend {texte, refus, sources}. Refus si rien n'est trouvé ou si le cosinus max est sous le seuil."""
    if not resultats or max(r["cosinus"] for r in resultats) < reglages["seuil_refus"]:
        return valider("reponse", {"texte": REFUS, "refus": True, "sources": []})
```

Explication : Le refus est décidé avant d'appeler le modèle : si le meilleur cosinus est sous `seuil_refus`, la réponse est « Non couvert par les documents indexés. »

<!-- code-determinant:fin -->
