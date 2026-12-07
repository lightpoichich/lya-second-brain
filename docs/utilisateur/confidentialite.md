# Protéger les données

## Emplacement des notes

Le vault est un dossier de l'ordinateur. Les notes sont des fichiers texte, lisibles sans Claude ni Lya. Lya n'envoie aucune donnée à devLC.

Les notes que Claude lit pendant une session sont transmises à Anthropic, dans les conditions de votre abonnement Claude. Placé dans un dossier OneDrive, iCloud ou Google Drive, le vault est aussi copié chez ce fournisseur.

## Documents confidentiels

Un document signalé confidentiel à l'import reste à son emplacement d'origine. Le vault garde un lien, une ligne de contexte et un symbole de cadenas. Les règles de confidentialité se modifient dans `_Meta/governance.md`.

## Retirer Lya

Désinstaller le plug-in **lya** conserve le vault. Pour effacer aussi les données :

1. Supprimer le dossier du vault.
2. Retirer de `~/.claude/CLAUDE.md` les encarts ajoutés à l'installation.
3. Supprimer les copies de sauvegarde, dans `~/.local/state/second-cerveau` et `~/.cache/second-cerveau`.
