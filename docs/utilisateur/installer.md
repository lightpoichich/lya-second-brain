# Installer Lya

Cette page mène de l'ajout du plug-in au premier brief.

## Avant de commencer

- Un abonnement Claude payant.
- L'app Claude de bureau, ou Claude Code dans un terminal.
- Un Mac ou un ordinateur sous Linux. Lya n'a pas été testée sous Windows.
- git et python3, deux outils gratuits utilisés par les automatismes. Lya vérifie leur présence et propose de les installer sur Mac.

Obsidian, une application de lecture de notes, est facultatif. Aucun connecteur (agenda, messagerie, Notion) n'est requis.

Si vous utilisez déjà Claude, demander dès maintenant [l'export du compte](importer.md#importer-tous-les-projets-claudeai) : l'entretien d'installation part alors de ce que Claude sait déjà de votre activité.

## Ajouter le plug-in

### Dans l'app Claude

1. Dans la barre de gauche, cliquer sur **Plug-ins**.
2. En haut à droite, cliquer sur **Ajouter**, puis **Ajouter une marketplace**.
3. Coller l'adresse `https://github.com/lightpoichich/lya-second-brain` et valider.
4. Installer le plug-in **lya**.

### Dans un terminal

1. Ouvrir Claude Code et saisir les deux commandes :

    ```
    /plugin marketplace add https://github.com/lightpoichich/lya-second-brain
    /plugin install lya@lya-second-brain
    ```

2. Relancer Claude Code, puis saisir `/`. Les commandes qui commencent par `lya:` s'affichent.

## Créer le vault

1. Créer un dossier vide sur l'ordinateur, par exemple `vault` dans le dossier personnel.
2. Ouvrir une session locale de Claude sur ce dossier, dans l'onglet Code de l'app ou par un terminal. Les sessions cloud ne chargent pas les plug-ins.
3. Écrire « installe mon second cerveau ».
4. Répondre à l'entretien sur les projets, les responsabilités et les outils. Claude écrit ensuite un plan dans `00-Inbox/plan-vault.md`.
5. Relire le plan, demander les corrections, puis écrire « c'est bon, monte le vault ». Les dossiers, les fiches vides et un premier assistant, le Chief of Staff, sont créés.
6. Accepter ou refuser l'ajout de deux encarts à `~/.claude/CLAUDE.md`, le fichier de consignes que Claude lit dans toutes les sessions. Ils lui permettent de retrouver le vault depuis un autre dossier.
7. Accepter ou reporter la [reprise de l'historique](importer.md).

Une installation interrompue après l'écriture du plan reprend à sa relecture : rouvrir le même dossier et écrire à nouveau « installe mon second cerveau ».

## Obtenir le premier brief

1. Ouvrir une session sur le dossier `_personas/cos` du vault.
2. Écrire « mon brief ». Le brief s'enregistre dans `00-Inbox/briefs/`.

## Activer la mise à jour automatique

Claude désactive par défaut la mise à jour des plug-ins qui ne viennent pas d'Anthropic. Le réglage se fait une fois, dans une session de Claude Code ouverte par un terminal.

1. Saisir `/plugin` et ouvrir l'onglet **Marketplaces**.
2. Choisir `lya-second-brain`, puis **Enable auto-update** (activer la mise à jour automatique).

Sans terminal, la mise à jour se fait [à la main](entretenir.md#installer-une-nouvelle-version).
