---
name: routines
description: >-
  Enregistre un travail répété comme une routine que Claude sait refaire dans le vault, ou corrige une
  routine existante : déclencheur, sources, étapes, résultat attendu. S'utilise quand l'utilisateur
  dit « fais-en une routine », « je refais ça chaque semaine », « apprends à faire mon compte rendu »,
  « crée un skill », « corrige ma routine X », « quelles sont mes routines », ou en fin
  d'installation. Pour tirer un modèle de document réutilisable, voir ranger.
---

# Routines

Une routine est un skill du vault : `{vault}/.claude/skills/{nom}/SKILL.md`. Elle naît d'un travail
réel, déjà fait une fois avec l'utilisateur.

## Procédure

### 1. Localiser le vault
`python3 "${CLAUDE_PLUGIN_ROOT}/hooks/vault-resolve.py" "$PWD"` rend `vault` (racine). Dans une conversation de l'app, le dossier de
l'utilisateur est joint à distance et le shell ne le voit pas : ne pas lancer le script, chercher `_Meta/` avec les
outils de fichiers du dossier joint. Si
`CLAUDE_PLUGIN_ROOT` est inconnu, remonter jusqu'à un dossier contenant `_Meta/`, sinon prendre le
chemin déclaré dans `~/.claude/CLAUDE.md`. Sans vault, orienter vers `installer`. Lire
`_Meta/Schema.md`, `governance.md` et `sources.md`.

Chercher une routine proche dans `.claude/skills/` : la corriger plutôt qu'en créer une seconde. « Mes
routines » : les lister avec la phrase qui lance chacune, et s'arrêter là.

### 2. Partir d'un cas réel
- **Le travail vient d'être fait dans la session** : reprendre ses sources, ses étapes et les
  corrections de l'utilisateur.
- **Il reste à faire** : le faire d'abord, sur un cas réel, jusqu'à un résultat qui convient.

### 3. Confirmer
En cinq lignes : ce que la routine produit, la phrase qui la lance, ce qu'elle lit, où va le résultat,
ce qu'elle ne fait jamais. Attendre l'accord, sauf s'il vient d'être donné.

### 4. Écrire
Nom en minuscules avec tirets, identique pour le dossier et `name`.

```markdown
---
name: {nom}
description: >-
  {Ce que la routine produit.} S'utilise quand l'utilisateur dit « {phrase} », « {variante} ».
---

# {Titre}

## Sources
- {zone du vault, ou outil déclaré dans _Meta/sources.md} : {quoi y lire, période}

## Étapes
1. {…}

## Résultat
{Format, longueur, emplacement}

## Règles
- {Corrections de l'utilisateur, généralisées}
```

- Généraliser : le cas réel sert d'exemple, ses noms et ses dates ne restent pas.
- Une source injoignable se signale et se remplace par un collage ; la routine n'invente rien.
- Un résultat destiné à un tiers va dans `00-Inbox/_drafts/` (type `draft`). Une routine n'envoie
  rien et ne modifie aucun outil externe, sauf si l'utilisateur l'a demandé, avec sa validation à
  chaque fois.
- Un élément 🔒 ne se copie pas.

### 5. Essayer
Proposer un essai sur un autre cas, maintenant ou à la prochaine occasion. Si la routine n'est pas
reconnue dans la session, en ouvrir une nouvelle. Une correction à l'usage se reporte dans la routine.

### 6. Confirmer
Deux lignes : la routine enregistrée et la phrase qui la lance.
