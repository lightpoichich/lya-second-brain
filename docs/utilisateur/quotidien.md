# Utiliser Lya au quotidien

Les demandes se font en langage courant. Les phrases entre guillemets sont des exemples ; une formulation proche fonctionne aussi.

## Lancer une routine

Écrire la phrase de la routine, par exemple « prépare mon prochain rendez-vous ». La création est décrite dans [Créer des routines](routines.md).

## Ranger une note

1. Ouvrir une session dans le vault.
2. Coller le texte, ou donner l'adresse du document, et écrire « importe cette note dans le projet Acme ».

La note s'enregistre dans le dossier du projet, reliée à sa fiche.

## Suivre un projet

Une fiche de projet porte son état, ses décisions, ses tâches et son journal.

| Objectif | Demande |
|---|---|
| Ouvrir un projet | « créer le projet Acme » |
| Compléter une fiche | « complète le projet Acme » |
| Clore un projet | « archive le projet Acme » |
| Créer un domaine de responsabilité | « crée une area Finance » |
| Renommer, scinder ou fusionner un domaine | « renomme l'area Finance », « scinde l'area Finance » |

Un projet archivé est déplacé dans `40-Archive/` et reste consultable.

## Travailler depuis le dossier d'un projet

Le vault suit aussi le travail mené dans un autre dossier de l'ordinateur, par exemple un dossier OneDrive ou le code d'un client.

1. Ouvrir une session dans ce dossier.
2. Écrire « créer le projet Acme », ou « complète le projet Acme » si la fiche existe. Claude relie le dossier à la fiche.

En fin de session, Claude met à jour cette fiche seule. Ce qui concerne d'autres fiches est noté dans sa section « À répercuter ».

## Mettre à jour les fiches

Claude reporte de lui-même les décisions, les statuts, les tâches et les contacts dans les fiches, après au moins 20 minutes d'échange. Quand rien n'a changé, il répond « Rien à répercuter. ».

Pour lancer la mise à jour à tout moment, écrire « sync le vault ».

## Réutiliser une méthode

Après plusieurs travaux du même type, écrire « fais-en une trame ». Claude en tire un modèle, le soumet à validation, puis l'enregistre dans `30-Resources/`.
