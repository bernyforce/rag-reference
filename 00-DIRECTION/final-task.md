# Livraison finale : rapport et commit

## 1. Rapport final
Mettre à jour `docs/rapport-final.md` et `.html` (5 thèmes, retour en haut) avec, par phase, le verdict officiel et ses chiffres lus dans les fichiers de verdict, plus un lien vers chaque preuve :
| Phase | Verdict officiel | Fichier |
|---|---|---|
| 0, 1, 2 | PASS | phase-0/1/2-verdict.md |
| 3 | PARTIEL | phase-3-verdict.md |
| 3b | PASS | phase-3b-verdict.md |
| 4 | PARTIEL (citations 0,8929) | phase-4-verdict.md |
| 5 | PASS (3e tentative) | phase-5d-verdict.md |
| 6 | PASS (3e tentative) | phase-6c-verdict.md |
| 7 | PARTIEL puis PASS en 7b ; mémoire avant incomplète (2 modèles) | phase-7-verdict.md, phase-7b-verdict.md |
Inclure la démo 10 questions (`preuves/phase-4/demo.md`) et le lien vers la vidéo. Aucun chiffre hors fichiers.

## 2. Commit
- `git rm --cached preuves/phase-0/inventaire.csv preuves/phase-0/sous-ensemble.txt` (fichiers gardés sur disque) et ajout au `.gitignore`.
- `git add` de tout le reste suivi ou nouveau, sauf ce que `.gitignore` exclut (vidéo `docs/video/sortie/`, data, .backups).
- Avant commit : `gitleaks detect --source . --redact --config outils/gitleaks.toml` 0 fuite → `preuves/final/gitleaks.txt` ; `git diff --cached | grep -ciE "[a-z0-9._-]+@gmail"` = 0 → `preuves/final/courriel.txt` ; aucun `.db`, `.sqlite`, `.mp4` dans l'index.
- Commit unique, auteur git déjà configuré (Bernard Feugang Noussi), message en français, AUCUNE mention d'agent, d'IA ni de Co-authored-by. Pas de push.
- `git log -n1 --format='%an %ae%n%B'` → `preuves/final/commit.txt`.

## Interdits
Corpus, verdicts, jeu d'or, push, modification de la config git.
