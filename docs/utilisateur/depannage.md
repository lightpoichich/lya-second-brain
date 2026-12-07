# Résoudre un problème

| Constat | Quoi faire |
|---|---|
| « installe mon second cerveau » ne lance pas l'installation. | Vérifier que le plug-in **lya** est installé, relancer Claude, puis ouvrir une conversation sur le dossier du vault et saisir `/lya:installer`. |
| Un message signale que python3 ou git manque. | Sur Mac, accepter l'installation proposée par Claude, puis relancer la session. |
| Lya ne voit pas un outil connecté. | Ouvrir une nouvelle session sur le même dossier et écrire « reprends l'installation ». |
| Claude ne reconnaît pas une routine. | Ouvrir une nouvelle session dans le vault, puis écrire « quelles sont mes routines ». |
| Les fiches ne se mettent pas à jour en fin de session. | Écrire « mets à jour mes fiches ». La mise à jour complète n'est automatique que dans l'onglet Code et le terminal, après 20 minutes d'échange. |
| Les fiches ignorent un mail ou un rendez-vous récent. | Écrire « fais le point ». |
| Claude dit ne pas pouvoir modifier ou supprimer un fichier. | Lui demander de redemander l'autorisation, puis l'accepter dans la fenêtre de l'app. |
| Claude répond souvent « Rien à répercuter. ». | Augmenter [`SYNC_MIN_MINUTES`](entretenir.md#changer-les-réglages). |
| Depuis un autre dossier, Claude ne trouve pas le vault. | Vérifier que `~/.claude/CLAUDE.md` contient l'emplacement du vault, ou demander à Claude de l'ajouter depuis une session ouverte dans le vault. |
| Claude ne connaît pas encore les fichiers posés dans le vault. | Écrire une fois « mets mon vault à niveau » dans le vault. |
| Autre problème | Ouvrir un [signalement sur GitHub](https://github.com/lightpoichich/lya-second-brain/issues), avec le message affiché. |

## Glossaire

- **Area** : domaine de responsabilité sans date de fin, comme la finance.
- **Connecteur** : accès de Claude à un autre outil, comme un agenda.
- **Fiche** : note principale d'un projet ou d'un domaine.
- **Plug-in** : extension ajoutée à Claude. Lya en est un.
- **Routine** : travail que Claude sait refaire sur demande.
- **Trame** : modèle tiré d'un travail déjà réalisé plusieurs fois.
- **Vault** : dossier de notes créé par Lya. Son [organisation](comprendre.md) suit la méthode PARA.
