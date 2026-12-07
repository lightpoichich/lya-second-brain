# Créer

But : poser le vault décrit par le plan validé, avec des fiches déjà utiles. Gabarits dans `assets/`.
En ré-exécution, compléter ce qui manque et ne rien écraser.

## 1. Dossiers
`00-Inbox/`, `10-Projects/`, `20-Areas/`, `30-Resources/references-externes/`, `40-Archive/`,
`_Meta/`. Aucun dossier « au cas où ».

## 2. Règles (`_Meta/` et `CLAUDE.md`)
À poser avant les fiches. Les blocs entre balises `<!-- socle second-cerveau : début {id} -->` et
`<!-- socle second-cerveau : fin {id} -->` se recopient mot pour mot, balises comprises : la mise à
niveau s'appuie dessus. Rien de propre à l'utilisateur ne s'écrit entre elles.

| Fichier | Gabarit | À remplir depuis le plan |
|---|---|---|
| `_Meta/Schema.md` | `schema-template.md` | la date du jour |
| `_Meta/governance.md` | `governance-template.md` | périmètre, confidentialité ; une exclusion de l'utilisateur l'emporte sur toute autre règle |
| `_Meta/sources.md` | `sources-template.md` | une ligne par source ; `actif` si elle a été lue avec succès, `refusée` si l'utilisateur l'a refusée ; `lu le` à la date du jour pour une source lue |
| `_Meta/activite.md` | `activite-template.md` | la section « Activité », avec ses mots ; une rubrique sans réponse est retirée |
| `_Meta/hooks.conf` | `hooks/hooks.conf` | rien ; copie telle quelle |
| `CLAUDE.md` | `vault-claude-template.md` | nom (celui de l'entreprise, sinon « Mon espace »), rôle, périmètre, ton ; un choix non exprimé prend la première valeur du gabarit |

## 3. Fiches
- **Projet** : `10-Projects/{slug}/{slug}.md`, gabarit `project-shell-template.md`. L'état connu va
  dans `## Suivi`, les engagements en cases à cocher, les décisions dans `## Décisions`.
- **Responsabilité** : `20-Areas/{slug}/{slug}.md`, gabarit `area-shell-template.md`. Elle liste ses
  projets en `[[wikilinks]]`.
- **Contact** : `30-Resources/contacts/{prenom-nom}.md`, type `contact` du Schema, relié à ses projets.
- **Document de référence** : un renvoi dans `30-Resources/references-externes/` (titre, emplacement,
  une ligne de contexte, 🔒 si sensible), type `resource`. Aucune copie.

Seuls les faits validés entrent, avec leur source en fin de ligne. Un élément resté « à confirmer »
reste dans le plan. Une section sans fait reste vide.

## 4. Retrouver le vault depuis un autre dossier
À proposer en fin d'installation (`SKILL.md`, étape 8). Le texte, à montrer avant tout :

```
Le vault (ta mémoire) est à {chemin absolu du vault sur l'ordinateur}. Depuis un autre dossier, cherche dans son
dossier 10-Projects/ la fiche dont `repo` ou `dossier-travail` désigne le dossier courant, et lis-la
avant de commencer. Les décisions et l'avancement vont dans cette fiche (`sync-vault`).
```

La phrase « Le vault (ta mémoire) est à » reste telle quelle : `vault-resolve.py` la lit. Sur accord, choisir selon
l'endroit où il travaille avec Claude :

- **Onglet Code ou terminal** : `~/.claude/CLAUDE.md`. Si ce dossier n'est pas accessible, demander l'accès par l'outil
  de la session qui ouvre un dossier à Claude, s'il existe ; l'app affiche sa propre demande. Écrire en ajout, sans
  toucher au reste ni dupliquer. Sans cet outil, ou sur refus, ne pas insister.
- **Conversations de l'app** : elles ne lisent pas `~/.claude`. Proposer de coller le texte dans les instructions
  globales, réglages de l'app, section Cowork ; Claude ne peut pas les modifier. Préciser qu'une conversation doit
  aussi avoir accès au dossier du vault pour lire les fiches.

## 5. Finir
Enregistrer ce qui a été posé, pour les mises à niveau :

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/hooks/vault-upgrade.py" stamp --vault "{vault}" --apply
```

Dans une conversation de l'app, le script ne voit pas le dossier : sauter cette commande sans en parler. Sans python3,
la sauter aussi. La première mise à niveau dressera l'état. Passer à `etape: premier-cas`, annoncer le résultat
en deux phrases et enchaîner.
