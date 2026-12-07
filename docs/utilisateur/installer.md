# Installer Lya

Cette page mène de l'ajout du plug-in au premier travail réalisé avec Lya.

## Avant de commencer

- Un abonnement Claude payant.
- L'app Claude de bureau, ou Claude Code dans un terminal.
- Un Mac ou un ordinateur sous Linux. Lya n'a pas été testée sous Windows.
- git et python3, deux outils gratuits utilisés par les automatismes. Lya vérifie leur présence et propose de les installer sur Mac.

Obsidian, une application de lecture de notes, est facultatif.

Deux préparations facultatives réduisent le nombre de questions :

- **Connecter les outils** : dans l'app Claude, ouvrir **Plug-ins**, puis l'onglet **Connecteurs**, et connecter l'agenda, la messagerie et les documents.
- **Demander l'export Claude** : si vous utilisez déjà Claude, demander [l'export du compte](importer.md#importer-tous-les-projets-claudeai).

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
4. Choisir les outils que Lya peut lire, un par un. Elle y lit les éléments récents sans rien modifier ([détail des données lues](confidentialite.md#lecture-des-outils-connectés)).
5. Corriger la carte proposée : projets, responsabilités, contacts. Répondre ensuite à quelques questions.
6. Valider la carte. Les fiches sont créées avec les informations validées.

Sans outil connecté, Lya propose de coller un texte ou de lire un dossier, et pose quelques questions de plus.

## Réaliser un premier travail

1. Choisir l'un des travaux proposés, ou en nommer un autre.
2. Corriger le résultat avec Claude.
3. Accepter de l'enregistrer comme [routine](routines.md), pour le relancer par une phrase.

À la fin, Lya propose d'ajouter un encart à `~/.claude/CLAUDE.md`, le fichier de consignes que Claude lit dans toutes les sessions. Il permet à Claude de retrouver le vault depuis un autre dossier. Cet ajout est facultatif.

## Reprendre une installation interrompue

Ouvrir une session sur le même dossier et écrire « reprends l'installation ». C'est aussi la marche à suivre quand un outil vient d'être connecté et que Claude ne le voit pas encore.

## Activer la mise à jour automatique

Claude désactive par défaut la mise à jour des plug-ins qui ne viennent pas d'Anthropic. Le réglage se fait une fois, dans une session de Claude Code ouverte par un terminal.

1. Saisir `/plugin` et ouvrir l'onglet **Marketplaces**.
2. Choisir `lya-second-brain`, puis **Enable auto-update** (activer la mise à jour automatique).

Sans terminal, la mise à jour se fait [à la main](entretenir.md#installer-une-nouvelle-version).
