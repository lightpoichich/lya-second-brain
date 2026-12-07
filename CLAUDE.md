# Lya

Plugin Claude Code grand public, dérivé de `vault-skills`.

- `docs/utilisateur/` : aide publique (skill `devlc-core:doc-utilisateur`), construite par `bash scripts/construire-aide.sh`. Un changement visible de l'utilisateur met la page concernée à jour dans la même PR.
- `docs/reference-technique.md` : hooks, réglages, scripts.
- Tests : `for t in dev/tests/test_*.py; do python3 "$t"; done`, puis `claude plugin validate .`.
- Les balises `socle second-cerveau` et les dossiers d'état `second-cerveau` gardent leur nom, pour reprendre les correctifs de `vault-skills` par `git cherry-pick`.
