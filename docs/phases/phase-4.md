# Phase 4 : Indexation Aut. 2026 et mesure

[Index](../index.md)

## But
Indexer et mesurer contre les seuils fidélité 0,90, citations 0,95, refus 0,90.

## Fait et métriques réelles
- Fidélité 0,9643 (hors : Q28), citations 0,8929 (Q11, Q12, Q28), refus 1,0.
- Seuils : fidélité PASS, refus PASS, citations FAIL.
- Démo de 10 questions, dont Q24 avec source image : confirmée.
- Journal des décisions : ÉCHEC du vérificateur (T1, T2, T3 sans 2 sources).
- 21 tests OK.

## Preuve
Dossier : `preuves/phase-4/`

## Verdict officiel
PARTIEL (citations 0,8929 < 0,95). Source : `00-DIRECTION/phase-4-verdict.md`.

<!-- code-determinant:debut -->
## Code déterminant

Emplacement : `outils/evaluer.py:40-44`

```python
def citation_exacte(sources, fichier_or, page_or):
    for s in sources:
        if fichier_or.replace("\\", "/").endswith(s["fichier"]) and str(s["page"]) == str(page_or):
            return True
    return False
```

Explication : Une citation est exacte seulement si le fichier ET la page correspondent à la réponse d'or. C'est cette règle stricte qui donne 0,8929.

Emplacement : `rag/reponse.py:14-22`

```python
    contexte = "\n\n".join(f"[{i}] {r['texte']}" for i, r in enumerate(resultats, start=1))
    systeme = ("Réponds seulement à partir des passages fournis. Cite [n] après chaque phrase. "
               f"Si les passages ne permettent pas de répondre, écris exactement : {REFUS}")
    msgs = [{"role": "system", "content": systeme},
            {"role": "user", "content": f"Passages :\n{contexte}\n\nQuestion : {question}"}]
    opts = {"temperature": 0}
    if client.bloc("reponse").get("fournisseur") == "local":
        opts["chat_template_kwargs"] = {"enable_thinking": False}
    texte = client.chat("reponse", msgs, **opts).strip()
```

Explication : Le modèle reçoit les passages numérotés, doit citer [n] après chaque phrase, avec une température 0 pour des réponses stables.

<!-- code-determinant:fin -->
