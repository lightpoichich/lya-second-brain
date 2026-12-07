# Importer des documents et des projets

Claude propose un classement et attend votre validation avant d'écrire dans le vault.

## Importer un dossier

Un export Notion, un dossier Drive téléchargé ou d'anciennes notes s'importent en une fois.

1. Écrire « importe ce dossier », avec l'emplacement du dossier ou de l'archive `.zip`. Claude écrit un tableau de reprise dans `00-Inbox/`, avec une ligne par document.
2. Corriger une ligne, ou donner une règle générale : « tout `Clients/Acme/` va dans le projet Acme ».
3. Valider le tableau. Claude exécute les lignes une par une.

Une session interrompue reprend par « reprends l'import ». Relancer le même import ne crée aucun doublon.

| Action du tableau | Effet |
|---|---|
| Copier | Le document est classé dans le vault et relié à ses fiches. |
| Distiller | Les décisions, les faits et les dates vont dans la fiche concernée, sans le texte entier. |
| Renvoyer | Le vault garde un lien et une ligne de contexte. C'est la règle pour un document confidentiel. |
| Ignorer | Le document n'entre pas dans le vault. |

Par défaut, seul ce qui sert un projet ou un domaine actif est importé.

## Reprendre l'historique Claude.ai

À l'installation, Lya propose de lire la mémoire de Claude et, quand l'app le permet, de chercher dans les conversations passées. Pour reprendre tout l'historique, demander l'export du compte : Lya se charge ensuite du classement.

## Importer un projet Claude.ai

1. Écrire « rapatrie mes projets Claude ». Claude donne un texte à copier.
2. Coller ce texte dans une nouvelle conversation du projet, sur Claude.ai.
3. Copier la réponse dans la session du vault, avec la phrase « importe cette passation dans le projet Acme ».

## Importer tous les projets Claude.ai

1. Sur Claude.ai ou dans l'app de bureau, ouvrir **Settings** (réglages), puis **Privacy** (confidentialité), et cliquer sur **Export data** (exporter les données).
2. Ouvrir le mail reçu et télécharger chaque archive en entier. Un lien expire au bout de 24 heures et peut ne servir qu'une fois.
3. Réunir les archives dans un même dossier.
4. Écrire « importe cet export », avec l'emplacement du dossier.

L'export ne dit pas à quel projet appartient chaque conversation : Claude le propose dans le tableau de reprise. Dans une organisation Team ou Enterprise, un propriétaire doit d'abord autoriser l'export.
