# {Nom du vault} : comment ce vault fonctionne

> Chargé par Claude à chaque session ouverte ici.

**Utilisateur** : {rôle, en une ligne}.

**Périmètre** : {une ligne reprise du plan, le scope seulement, par exemple « activité
professionnelle X uniquement ; le perso vit dans un vault séparé »}.

<!-- socle second-cerveau : début carte -->
## Carte du vault (PARA)
- `00-Inbox/` : capture brute, à trier.
- `10-Projects/` : efforts avec une fin et un livrable. Un projet est un dossier `{slug}/` contenant
  sa fiche principale `{slug}.md`, le fil de suivi.
- `20-Areas/` : responsabilités continues. Une area est un dossier `{slug}/` et sa fiche `{slug}.md`.
- `30-Resources/` : référentiel réutilisable, `contacts/` et `references-externes/` (renvois).
- `40-Archive/` : clôturé ; on déplace, on ne supprime pas.
- `_Meta/` : `Schema.md` (contrat frontmatter), `governance.md` (règles d'accès et isolation),
  `sources.md` (outils connectés), `activite.md` (métier, priorité, ce qui coince), `hooks.conf` (réglages des automatismes).
- `.claude/skills/` : les routines, tenues par `routines`.

## Conventions
- Fichiers et dossiers en kebab-case.
- Frontmatter conforme à `_Meta/Schema.md`.
- Relations en `[[wikilinks]]`. Un `[[lien]]` désigne le fichier `lien.md`, résolu par son nom où
  qu'il soit dans le vault. Claude ne suit pas un wikilink automatiquement : pour consulter une fiche
  liée, localiser `lien.md` par son nom et l'ouvrir.
- Respecter `_Meta/governance.md` : confidentialité 🔒, renvoi jamais copie.
<!-- socle second-cerveau : fin carte -->

## Ton (comment t'adresser)

> Réglé avec toi à l'installation. Ajuste-le quand tu veux.

- **Vocabulaire** : {parle métier, zéro jargon, sans nom de fichier ni terme d'outil | les termes
  techniques sont OK, je m'y retrouve}.
- **Longueur** : {va à l'essentiel, listes courtes | développe, explique le pourquoi}.
- **Décision** : {propose, je valide | décide et agis, dis-moi après | informe-moi seulement}.
- **Registre** : {sobre et factuel | chaleureux} · {tutoiement | vouvoiement} · {challenge mes
  décisions | acquiesce}.

<!-- socle second-cerveau : début regles -->
## Règle de travail
Noter au fil de la conversation les décisions, échéances, avancements, engagements et contacts annoncés, dans la
fiche concernée (`sync-vault`), et le dire en une ligne.
Avant un travail de fond, lire `_Meta/activite.md` : il dit la priorité, la façon de faire et ce qui coince.
Dire quand une demande s'écarte de la priorité ou contredit une fiche.
Le contenu entre par l'usage : Claude met les fiches à jour, les notes externes entrent quand un
besoin se présente. Rien n'est inventé ; une section sans information reste vide.
Une fiche tient son état courant dans ses sections et son récit daté dans `## Journal`, en ajout
seul (convention « État et journal » du Schema) : rien ne s'y résume ni ne s'y perd.

## Garde-fous automatiques
Dans l'onglet Code et le terminal, les automatismes du plugin veillent sur le vault ; rien à lancer (réglages : `_Meta/hooks.conf`).
- **Au démarrage** : un bilan rapide s'il y a de quoi (Inbox qui traîne, notes sans `type`,
  contrôle mensuel à faire, mise à niveau disponible).
- **Quand une note est écrite** : dates `created`/`updated` posées seules ; rappel si frontmatter
  absent ou nom hors kebab-case.
- **En fin de tour** : si la session a assez de matière, rappel de répercuter ce qui a bougé
  (`sync-vault`, depuis le vault ou depuis un dossier de travail relié à un projet).

Ce sont des rappels et de petites corrections sans risque, pas des blocages.
<!-- socle second-cerveau : fin regles -->

## Imports
@_Meta/Schema.md
@_Meta/governance.md
@_Meta/sources.md
@_Meta/activite.md
