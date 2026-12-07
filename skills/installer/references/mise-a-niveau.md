# Mettre à niveau un vault installé

Une nouvelle version de Lya peut améliorer les règles et les réglages posés dans le vault. Cette
procédure les apporte sans toucher à ce que l'utilisateur a écrit, avec `hooks/vault-upgrade.py` et la
fiche `_Meta/installation.md`.

Sont gérés : `_Meta/hooks.conf`, les blocs `carte` et `regles` du `CLAUDE.md` racine, le bloc
`conventions` de `_Meta/Schema.md`. Le texte hors des balises `socle second-cerveau` n'est jamais touché.

Elle se fait dans l'onglet Code ou un terminal : dans une conversation de l'app, le script ne voit pas le dossier. Le
dire et indiquer comment ouvrir le dossier dans l'onglet Code.

## 1. Dresser l'état

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/hooks/vault-upgrade.py" check --vault "{vault}"
```

| Cas | Suite |
|---|---|
| à jour ; personnalisé, gabarit inchangé | rien |
| remplaçable, nouveau | appliqué à l'étape 2 |
| fusion, inconnu, balises absentes | revu à l'étape 3 |
| absent, retiré du gabarit | respecté : c'est le choix de l'utilisateur ou du plug-in |

## 2. Proposer et appliquer
Simuler par `vault-upgrade.py apply --vault "{vault}"`. Expliquer chaque changement par son effet : ce
qu'il apporte, ce qui ne bouge pas, quand il se verra. Aucune sortie du script ne se recopie. Attendre
l'accord, puis relancer avec `--apply`. Le script garde hors du vault une copie des fichiers touchés.
Un ajout refusé se note par `vault-upgrade.py accept --vault "{vault}" --apply {unité}`.

## 3. Fusionner
Pour chaque unité à revoir : montrer ce que la version apporte et ce que l'utilisateur avait changé,
proposer un texte qui garde les deux, écrire sur accord, puis `accept`. Garder sa version est un choix
valable, à noter aussi par `accept`.

Un vault sans `_Meta/activite.md` : proposer l'entretien (`references/entretien.md`), sans les réglages déjà
faits, puis créer la fiche depuis son gabarit et ajouter son import au `CLAUDE.md`, sur accord.

## 4. Rendre compte
Ce qui a changé et où le voir, en quelques lignes.
