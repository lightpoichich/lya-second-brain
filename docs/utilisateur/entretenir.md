# Contrôler et mettre à jour le vault

## Contrôler le vault chaque mois

Claude rappelle le contrôle après 30 jours, au démarrage dans l'onglet Code et le terminal, ou dans la réponse à « fais le point ».

1. Ouvrir une session dans le vault et écrire « vérifie mon espace ». Claude relève les liens cassés, les projets à clore, les domaines inactifs, les routines à corriger et les fiches trop lourdes, puis écrit un rapport dans `00-Inbox/`.
2. Valider les corrections simples en une fois, les autres une par une.

## Installer une nouvelle version

Avec la [mise à jour automatique](installer.md#activer-la-mise-à-jour-automatique), une nouvelle version est active à la session suivante. Sans elle, dans un terminal :

1. Saisir `claude plugin marketplace update lya-second-brain`.
2. Saisir `claude plugin update lya@lya-second-brain`.
3. Relancer Claude.

## Mettre le vault à niveau

Une nouvelle version peut améliorer les règles et les réglages posés dans le vault. Claude le signale au démarrage, dans l'onglet Code et le terminal.

1. Ouvrir le dossier du vault dans l'onglet Code de l'app ou dans un terminal, et écrire « mets mon vault à niveau ».
2. Lire les changements proposés et les valider.

- Un fichier jamais modifié est remplacé. Une copie de l'ancien est gardée hors du vault.
- Un fichier personnalisé n'est changé qu'avec votre accord, en gardant vos ajouts.
- Les routines ne sont pas modifiées.

## Changer les réglages

Ces réglages concernent les automatismes de l'onglet Code et du terminal.

Les réglages sont dans `_Meta/hooks.conf`, une ligne `CLÉ=valeur` par réglage. Claude les modifie sur demande.

| Réglage | Effet | Valeur de départ |
|---|---|---|
| `SYNC_NUDGE=0` | Supprime la mise à jour automatique des fiches | active |
| `SYNC_MIN_MINUTES` | Durée minimale entre deux mises à jour automatiques, en minutes | 20 |
| `INBOX_STALE_DAYS` | Âge d'une note à trier avant signalement, en jours | 14 |
| `AUDIT_REMINDER_DAYS` | Âge du dernier contrôle avant rappel, en jours ; `0` supprime le rappel | 30 |
| `UPGRADE_REMINDER=0` | Supprime l'annonce d'une mise à niveau | active |

Les autres réglages sont dans la [référence technique](https://github.com/lightpoichich/lya-second-brain/blob/main/docs/reference-technique.md).
