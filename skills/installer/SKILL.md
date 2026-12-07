---
name: installer
description: >-
  Installe un second cerveau en une commande, dans le dossier du futur vault : entretien de
  cartographie de l'activité, plan à valider, puis structure du vault (arborescence PARA, Schema,
  gouvernance, fiches vides, persona Chief of Staff et son brief), encarts du CLAUDE.md global
  posés avec accord, puis rapatriement facultatif de l'historique (projets Claude.ai, exports de
  notes). Reprend là où l'installation s'est arrêtée. S'utilise quand l'utilisateur dit
  « installe mon second cerveau », « crée mon vault », « mets mon vault à niveau », ou par la
  commande /lya:installer.
---

# Installer

Une commande, deux phases et un point d'arrêt entre elles, puis une phase facultative de
rapatriement de l'historique. L'entretien produit
`00-Inbox/plan-vault.md` ; le dirigeant le relit et le valide ; la structure l'exécute. Le plan est
le seul passage entre les deux phases : une installation coupée reprend depuis lui.

Le dirigeant n'est pas un développeur. Chaque phase porte ses règles de langue (section « Langue »
de `references/entretien.md`, section « Langue du dirigeant » de `references/structure.md`,
`references/changements-expliques.md` pour la mise à niveau), avec les anglicismes à remplacer dans
`references/langue-dirigeant.md`.

## Procédure

### 1. Situer l'installation
Vérifier d'abord l'ordinateur, en lecture seule, sans lancer python3 ni git sur un Mac nu (macOS
ouvrirait une fenêtre d'installation) : `uname -s` ; sur Mac, `xcode-select -p`, puis
`command -v python3 git`.
- Tout est présent : ne rien en dire.
- python3 ou git manque : expliquer en une phrase que les automatismes de Lya en ont besoin, proposer
  l'installation (`xcode-select --install` sur Mac, une fenêtre à valider) et la lancer sur accord.
  Sur refus, continuer en signalant que les fiches ne se mettront pas à jour seules.
- Windows : prévenir que Lya n'y a pas été testé et demander s'il faut continuer.

Le dossier courant est la racine du futur vault : le confirmer en une phrase et noter son chemin
absolu. Puis reprendre là où l'on en est :

| État du dossier | Suite |
|---|---|
| ni `00-Inbox/plan-vault.md` ni `_Meta/Schema.md` | phase 1, l'entretien |
| `00-Inbox/plan-vault.md` présent, pas de `_Meta/Schema.md` | point d'arrêt : proposer de relire le plan, puis phase 2 sur go |
| `_Meta/Schema.md` présent | vault déjà installé : proposer la mise à niveau (`references/mise-a-niveau.md`), compléter ce qui manque sans rien écraser (phase 2 en ré-exécution), ou `audit-vault` pour un contrôle |

Un dossier déjà rempli de fichiers sans rapport avec un vault se signale avant de commencer.

### 2. Phase 1 : l'entretien
Dérouler `references/entretien.md` : matière première, interview en quatre phases, cas d'usage,
profil de ton, écriture du plan. Cette phase n'écrit que dans `00-Inbox/`. La question de l'historique
Claude.ai se pose dès le cadre : l'export du compte se demande au début, et sa mémoire oriente
l'entretien et pré-remplit les premiers fichiers, fait par fait confirmés.

### 3. Point d'arrêt : valider le plan
Résumer le plan et demander sa relecture. Rien n'est structuré sans un go explicite du dirigeant ;
une correction du plan se fait dans le fichier, puis on reprend ici.

### 4. Phase 2 : la structure
Dérouler `references/structure.md` : arborescence, couche `_Meta`, `CLAUDE.md` racine, réglages des
garde-fous, fiches vides d'areas et de projets, Resources, persona Chief of Staff, compte-rendu
d'installation et encarts du `~/.claude/CLAUDE.md` global proposés.

### 5. Phase 3 : rapatrier l'historique (facultative)
Proposer une fois de rapatrier l'historique cité dans `notes-actuelles.md` : dérouler
`references/migration.md` (une voie par source, règles du lot tirées du plan, tableau de reprise
validé, mode lot de `ranger`). Le dirigeant peut refuser ou reporter ; un tableau en cours se
reprend dans une session suivante.

### 6. Passer la main
Après la synthèse, orienter vers l'usage : ouvrir une session sur le dossier
`_personas/cos` dans l'app Claude (ou taper `cos` dans un terminal) pour le Chief of Staff et son brief ; dire
« nouvelle persona » ou « crée un skill pour mon Chief of Staff » pour étendre l'équipe
(`assistants`) ; dire « importe cette note » pour faire entrer un contenu (`ranger`).

Vérifier ensuite la mise à jour automatique du plugin, en lecture seule : clé `autoUpdate` de
l'entrée `lya-second-brain` dans `~/.claude/plugins/known_marketplaces.json`, ou dans
`extraKnownMarketplaces` de `~/.claude/settings.json`. Si elle n'est pas à `true`, guider le
dirigeant : dans l'app Claude, menu **Plug-ins**, **Ajouter**, **Gérer les marketplaces**, si le
réglage y figure ; sinon, dans une session du terminal, `/plugin`, onglet **Marketplaces**, `lya-second-brain`, puis
**Enable auto-update**. Le réglage vaut aussi pour les sessions locales de l'app Claude. Ne jamais
écrire dans ces fichiers : le réglage reste un geste du dirigeant.

## Garde-fous
- **Rien d'inventé** : la structure vient du plan et de la matière première du dirigeant, jamais de
  l'environnement de l'auteur du skill.
- **Non destructif** : en ré-exécution, compléter sans écraser une fiche existante sans
  confirmation, et tout signaler dans le compte-rendu.
- **Écritures hors du vault limitées** au raccourci `cos`, à l'approbation des imports et aux
  encarts du `~/.claude/CLAUDE.md` acceptés par le dirigeant.

## Références
- `references/entretien.md` : phase 1, déroulé de l'interview et écriture du plan.
- `references/cartographie-guide.md` : réservoirs d'Areas, heuristiques Resources, types de fiches,
  gouvernance, cas d'usage, dérivation des compétences.
- `references/plan-vault-contract.md` : gabarit du plan et règles de remplissage, interface entre
  les deux phases.
- `references/structure.md` : phase 2, de l'arborescence au compte-rendu.
- `references/migration.md` : phase 3 facultative, voie par source, règles du lot tirées du plan.
- `references/plan-vault-format.md` : lecture du plan par la phase 2, défauts quand une section
  manque.
- `references/langue-dirigeant.md` : anglicismes à remplacer, termes internes à taire, exemples.
- `references/imports-et-hooks.md` : `@imports` et leur approbation, hooks du plugin et
  `hooks.conf`, sync git facultatif.
- `references/compte-rendu.md` : gabarit de `00-Inbox/compte-rendu-installation.md` et des encarts.
- `references/mise-a-niveau.md` : mise à niveau d'un vault installé (fiche d'installation, cas par fichier et par
  bloc, migrations, fusion assistée).
- `references/changements-expliques.md` : comment expliquer chaque changement de la mise à niveau au
  dirigeant, avec un texte de départ par changement.
- `assets/` : gabarits du vault, réglages des hooks, persona Chief of Staff et `brief-du-jour`.
