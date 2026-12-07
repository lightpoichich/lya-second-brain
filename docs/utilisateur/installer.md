# Installer Lya

Cette page mène de l'ajout du plug-in au premier travail réalisé avec Lya. Prévoir environ une heure, en une ou plusieurs fois.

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
2. Dans l'app Claude de bureau, ouvrir une conversation et ajouter ce dossier. L'onglet Code, en session locale, et le terminal conviennent aussi.
3. Écrire « installe mon second cerveau ».
4. Choisir les outils que Lya peut lire, un par un. Elle y lit les éléments récents sans rien modifier ([détail des données lues](confidentialite.md#lecture-des-outils-connectés)).
5. Corriger la carte proposée : projets, responsabilités, contacts.
6. Répondre à l'entretien, une vingtaine de minutes sur le métier, la priorité et les difficultés. Les réponses peuvent être dictées. Écrire « on abrège » pour passer à l'essentiel.
7. Corriger ce que Lya a compris, puis valider. Les fiches sont créées avec les informations validées.

Sans outil connecté, Lya propose de coller un texte ou de lire un dossier, puis mène l'entretien.

## Réaliser un premier travail

1. Choisir l'un des travaux proposés, ou en nommer un autre.
2. Corriger le résultat avec Claude.
3. Accepter de l'enregistrer comme [routine](routines.md), pour le relancer par une phrase.

## Retrouver le vault depuis un autre dossier

À la fin de l'installation, Lya propose d'indiquer l'emplacement du vault dans les consignes globales de Claude. Ce réglage est facultatif.

- **Onglet Code et terminal** : Lya demande l'autorisation de compléter `~/.claude/CLAUDE.md`, le fichier de consignes lu dans toutes les sessions.
- **Conversations de l'app** : copier le texte donné par Lya dans les instructions globales, dans les réglages de l'app. La conversation doit aussi avoir accès au dossier du vault.

## Reprendre une installation interrompue

Ouvrir une session sur le même dossier et écrire « reprends l'installation ». C'est aussi la marche à suivre quand un outil vient d'être connecté et que Claude ne le voit pas encore.

## Activer la mise à jour automatique

Claude désactive par défaut la mise à jour des plug-ins qui ne viennent pas d'Anthropic. Le réglage se fait une fois, dans une session de Claude Code ouverte par un terminal.

1. Saisir `/plugin` et ouvrir l'onglet **Marketplaces**.
2. Choisir `lya-second-brain`, puis **Enable auto-update** (activer la mise à jour automatique).

Sans terminal, la mise à jour se fait [à la main](entretenir.md#installer-une-nouvelle-version).
