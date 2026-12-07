# Protéger les données

## Emplacement des notes

Le vault est un dossier de l'ordinateur. Les notes sont des fichiers texte, lisibles sans Claude ni Lya. Lya n'envoie aucune donnée à devLC.

Les notes que Claude lit pendant une session sont transmises à Anthropic, dans les conditions de votre abonnement Claude. Placé dans un dossier OneDrive, iCloud ou Google Drive, le vault est aussi copié chez ce fournisseur.

## Lecture des outils connectés

Lya lit seulement les outils que vous autorisez, sans rien y modifier.

| Outil | Ce que Lya lit à l'installation |
|---|---|
| Agenda | Titres, participants et dates, sur les 30 jours passés et les 14 jours à venir |
| Messagerie | Objets récents, et 15 échanges ouverts au plus, sur 30 jours |
| Documents | Titres récents, et 10 documents ouverts au plus, sur 90 jours |
| Comptes rendus | Les 10 plus récents, sur 30 jours |
| Suivi de projets | Les éléments ouverts |
| Historique Claude | La mémoire de Claude, et 10 recherches au plus dans les conversations passées |

Les informations trouvées sont d'abord notées dans `00-Inbox/plan-vault.md`, sur votre ordinateur, puis archivées avec ce plan. Les fiches ne reçoivent que celles que vous validez. Lya a pour consigne d'écarter la vie privée, les mots de passe, les rémunérations et le texte des messages : relire la carte avant de la valider.

Ensuite, Lya relit ces outils quand vous écrivez « fais le point », et une routine lit ceux dont elle a besoin. Pour retirer un accès, demander à Claude de ne plus lire l'outil : il le note dans `_Meta/sources.md`.

## Entretien d'installation

Le résumé de l'entretien est enregistré dans `_Meta/activite.md`, sur votre ordinateur. Il se relit et se modifie à tout moment.

## Documents confidentiels

Un document signalé confidentiel à l'import reste à son emplacement d'origine. Le vault garde un lien, une ligne de contexte et un symbole de cadenas. Les règles de confidentialité se modifient dans `_Meta/governance.md`.

## Retirer Lya

Désinstaller le plug-in **lya** conserve le vault. Pour effacer aussi les données :

1. Supprimer le dossier du vault.
2. Retirer de `~/.claude/CLAUDE.md` les encarts ajoutés à l'installation.
3. Supprimer les copies de sauvegarde, dans `~/.local/state/second-cerveau` et `~/.cache/second-cerveau`.
