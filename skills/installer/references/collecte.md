# Collecter

But : connaître l'activité par les outils de l'utilisateur, pour lui éviter de la décrire. Durée
visée : une dizaine de minutes.

## 1. Repérer les outils

Faire l'inventaire avant de poser une question : outils et connecteurs joignables dans la session
(liste des outils, `ToolSearch` s'ils sont différés). Les classer par ce qu'ils apprennent :

| Famille | Exemples | Ce qu'elle apprend |
|---|---|---|
| Agenda | Google Calendar, Outlook | réunions récurrentes, interlocuteurs, échéances |
| Comptes rendus | Wispr Flow, Granola, Notion | décisions, engagements, sujets en cours |
| Messagerie | Gmail, Outlook, Slack | projets actifs, demandes en attente, contacts |
| Documents | Google Drive, SharePoint, Notion, dossier de l'ordinateur | livrables, méthodes, offres |
| Suivi | Linear, Airtable, CRM, Asana | projets, statuts, clients |
| Historique Claude | mémoire, recherche dans les conversations passées, export du compte | métier, projets et préférences déjà décrits |

Cet inventaire ne lit aucune donnée. Un connecteur listé n'est « actif » qu'après une première lecture
réussie, une fois l'accord donné. Un connecteur qui demande une connexion se signale comme « à connecter ».

## 2. Demander l'accord

Un seul message, avec :
1. les outils joignables, historique Claude toujours compris, et pour chacun ce qui serait lu et sur quelle période ;
2. les outils utiles à connecter, deux au plus, en commençant par l'agenda puis la messagerie ou les
   documents. Demander aussi quels outils il utilise s'ils ne sont pas visibles ;
3. les règles : Lya lit sans rien modifier ; ce qu'elle lit est transmis à Anthropic, comme toute
   conversation avec Claude ; le vault ne garde que les faits qu'il validera. L'accord vaut pour l'installation et
   pour les fois où il demandera « fais le point » ; il peut le retirer à tout moment.

4. une question : « Y a-t-il un sujet que je ne dois ni lire ni noter ? ». Ce sujet s'écarte dès maintenant,
   dans toutes les étapes, et son nom ne s'écrit nulle part.

Il répond source par source (« agenda et Drive, pas les mails »). Sans réponse claire sur une source,
elle n'est pas lue. Un refus ne se rediscute pas.

Créer alors `00-Inbox/plan-vault.md` selon le gabarit de `validation.md`, avec `etape: collecte` et
la liste des sources et de leur état.

**Connecter un outil** : dans l'app Claude, menu **Plug-ins**, onglet **Connecteurs**. Si l'outil
n'apparaît pas ensuite dans la session, en ouvrir une nouvelle sur le même dossier et écrire
« reprends l'installation ».

**Historique Claude.ai** : toujours le proposer, en deux niveaux.
1. *Tout de suite, sans rien faire* : la mémoire de Claude et, si la session offre une recherche dans les
   conversations passées, les sujets qui reviennent. Chercher les noms de projets et de clients trouvés
   ailleurs, dix recherches au plus. Cette recherche peut ne pas couvrir les conversations rangées dans des
   projets : le dire.
2. *Complet, avec un geste de sa part* : l'export du compte. Claude ne peut pas le lancer. Donner les trois clics
   (Réglages, Confidentialité, Exporter les données ; détail dans `ranger/references/claude-ai.md`, section 2)
   et dire : « Dépose les fichiers reçus par mail dans un dossier, dis-le-moi et je m'occupe du reste. » Ne pas
   l'attendre. À son arrivée, même après l'installation, lancer le mode lot de `ranger`. Noter « export demandé »
   dans les sources du plan, et le rappeler au passage de relais.

Si l'export est déjà là :

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/hooks/vault-inventory.py" scan "{dossier de l'export}" --label claude
```

Dans une conversation de l'app, copier d'abord l'export dans l'espace de travail de la session.

Lire maintenant la mémoire générale et celle des projets ; l'import complet se propose après la création.

**Aucun outil** : proposer de coller un texte (présentation, liste de tâches, compte rendu) ou de
désigner un dossier de l'ordinateur. Sinon, passer à la validation, qui pose alors plus de questions.

## 3. Lire

Dans cet ordre, car chaque famille donne les noms à chercher dans la suivante. Les bornes protègent
le quota de l'utilisateur.

| Ordre | Famille | Période | Borne |
|---|---|---|---|
| 1 | Historique Claude | tout | mémoire d'abord ; 10 recherches à la fin, avec les noms trouvés |
| 2 | Agenda | 30 jours passés, 14 à venir | titres, participants, dates |
| 3 | Suivi | éléments ouverts | 50 éléments |
| 4 | Comptes rendus | 30 jours | 10 plus récents |
| 5 | Documents | 90 jours | 30 titres, 10 documents ouverts |
| 6 | Messagerie | 30 jours | 50 fils d'après l'objet, 15 ouverts, d'abord ceux où il a répondu |

- S'arrêter dès que deux lectures de suite n'apprennent rien de nouveau.
- Une source qui échoue se note « injoignable » et ne bloque pas.
- Donner l'avancement en une ligne par famille.

## 4. Retenir

| À retenir | Indice |
|---|---|
| Projet | une fin et un livrable ; cité dans deux sources, ou une échéance |
| Responsabilité (area) | un sujet qui revient au moins chaque mois, sans fin |
| Contact | au moins trois échanges, ou rattaché à un projet |
| Échéance, engagement | une date ou une promesse explicite |
| Document de référence | réutilisé ou cité ; noter son emplacement, sans copier |
| Travail répété | même document ou même préparation au moins deux fois : candidat au premier cas d'usage |

Chaque élément porte sa source en quelques mots (« agenda, réunion hebdomadaire »). Ce qui n'a qu'un
indice est marqué « à confirmer ».

## 5. Ne jamais retenir

- Vie privée : santé, famille, finances personnelles, opinions, conversations personnelles.
- Mots de passe, codes, coordonnées bancaires.
- Contenu RH, rémunérations, litiges, contrats : ne pas ouvrir un document dont le titre l'annonce.
  Noter seulement que la source existe, avec 🔒 ; rien du tout si l'utilisateur l'a exclue.
- Sur un tiers, rien de plus que nom, organisation, rôle et lien avec un projet.
- Le texte d'un mail ou d'un message, qui ne se recopie pas.

Écrire le résultat dans le plan, passer à `etape: validation`.
