# Résoudre un problème

| Constat | Quoi faire |
|---|---|
| « installe mon second cerveau » ne lance pas l'entretien. | Vérifier que le plug-in **lya** est installé, relancer Claude, puis ouvrir une session locale et saisir `/lya:installer`. |
| Un message signale que python3 ou git manque. | Sur Mac, accepter l'installation proposée par Claude, puis relancer la session. |
| « mon brief » ne produit rien. | Ouvrir la session sur le dossier `_personas/cos`. |
| La commande `cos` est introuvable. | Ouvrir un nouveau terminal, ou ouvrir le dossier `_personas/cos` dans l'app Claude. |
| Les fiches ne se mettent pas à jour en fin de session. | Vérifier que la session est ouverte dans le vault et a duré au moins 20 minutes, ou écrire « sync le vault ». |
| Claude répond souvent « Rien à répercuter. ». | Augmenter [`SYNC_MIN_MINUTES`](entretenir.md#changer-les-réglages). |
| Depuis un autre dossier, Claude ne trouve pas le vault. | Vérifier que les encarts de `00-Inbox/compte-rendu-installation.md` figurent dans `~/.claude/CLAUDE.md`. |
| Claude ne connaît pas encore les fichiers posés dans le vault. | Écrire une fois « mets mon vault à niveau » dans le vault. |
| Autre problème | Ouvrir un [signalement sur GitHub](https://github.com/lightpoichich/lya-second-brain/issues), avec le message affiché. |

## Glossaire

- **Area** : domaine de responsabilité sans date de fin, comme la finance.
- **Chief of Staff** : assistant créé à l'installation, qui rédige le brief.
- **Connecteur** : accès de Claude à un autre outil, comme un agenda.
- **Fiche** : note principale d'un projet ou d'un domaine.
- **Plug-in** : extension ajoutée à Claude. Lya en est un.
- **Skill** : procédure que Claude sait exécuter. Une routine d'assistant est un skill.
- **Trame** : modèle tiré d'un travail déjà réalisé plusieurs fois.
- **Vault** : dossier de notes créé par Lya. Son [organisation](comprendre.md) suit la méthode PARA.
