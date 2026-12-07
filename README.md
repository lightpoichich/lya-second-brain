<p align="center">
  <img src="assets/banniere.svg" alt="Lya, le second cerveau pour Claude" width="100%">
</p>

<p align="center">
  <a href="https://lightpoichich.github.io/lya-second-brain/"><img src="https://img.shields.io/badge/Aide-en_ligne-4c8481?style=for-the-badge" alt="Aide en ligne"></a>
  <a href="#installation"><img src="https://img.shields.io/badge/Plug--in-Claude-c06030?style=for-the-badge" alt="Plug-in Claude"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/Licence-MIT-303135?style=for-the-badge" alt="Licence MIT"></a>
  <a href="https://devlc.co"><img src="https://img.shields.io/badge/Par-devLC-191106?style=for-the-badge" alt="Par devLC"></a>
</p>

**Lya donne à Claude la mémoire de votre activité.** Vos projets, vos décisions et vos contacts sont tenus dans un dossier de notes sur votre ordinateur. Claude les lit avant de vous répondre et les met à jour pendant vos conversations.

Lya s'adresse aux dirigeants, managers et consultants, et fonctionne en français.

<table>
<tr><td><b>Mise en place par entretien</b></td><td>Claude vous interroge sur votre activité, propose une organisation et la crée après votre validation.</td></tr>
<tr><td><b>Fiches tenues à jour</b></td><td>En fin de session, les décisions, les tâches et les échéances sont reportées dans les fiches concernées.</td></tr>
<tr><td><b>Brief du matin</b></td><td>Un assistant, le Chief of Staff, rassemble vos priorités, vos alertes et les éléments à valider.</td></tr>
<tr><td><b>Reprise de l'existant</b></td><td>Vos projets Claude.ai, vos notes et vos documents sont classés dans un tableau que vous validez avant l'import.</td></tr>
<tr><td><b>Assistants à votre mesure</b></td><td>Vous créez un assistant RH ou commercial en décrivant le travail à lui confier.</td></tr>
<tr><td><b>Notes sur votre ordinateur</b></td><td>Les notes sont des fichiers Markdown, lisibles dans Obsidian ou tout éditeur de texte.</td></tr>
</table>

---

## Installation

Dans l'app Claude :

1. Ouvrez **Plug-ins**, puis **Ajouter** et **Ajouter une marketplace**.
2. Collez cette adresse, puis installez le plug-in **lya** :

   ```
   https://github.com/lightpoichich/lya-second-brain
   ```

3. Ouvrez une session locale sur un dossier vide, dans l'onglet Code, et écrivez :

   ```
   installe mon second cerveau
   ```

<details>
<summary><b>Dans un terminal</b></summary>

```
/plugin marketplace add https://github.com/lightpoichich/lya-second-brain
/plugin install lya@lya-second-brain
```

Relancez Claude Code dans un dossier vide, puis saisissez `/lya:installer`.

</details>

**Prérequis** : un abonnement Claude payant, un Mac ou Linux, git et python3. Lya n'a pas été testée sous Windows. Détail dans [Installer Lya](docs/utilisateur/installer.md).

## Exemples de demandes

| Vous écrivez | Claude |
|---|---|
| « mon brief » | rédige le brief du jour, depuis le Chief of Staff |
| « importe cette note dans le projet Acme » | range la note et la relie à la fiche du projet |
| « créer le projet Acme » | ouvre une fiche avec son état, ses décisions et ses tâches |
| « fais-en une trame » | tire un modèle réutilisable de vos travaux précédents |
| « rapatrie mes projets Claude » | reprend vos projets Claude.ai |
| « audit du vault » | contrôle les notes et propose des corrections |

## Fonctionnement

```mermaid
flowchart LR
    C["Vos conversations<br/>avec Claude"] -->|"décisions, tâches, contacts"| V["Votre dossier de notes"]
    D["Vos documents<br/>et projets Claude.ai"] -->|"import validé"| V
    V -->|"contexte"| C
    V --> B["Brief du matin"]
```

Le dossier suit la méthode PARA, qui sépare les projets en cours, les responsabilités permanentes, les références et les archives. Claude ouvre la fiche concernée par votre demande, puis les notes liées si nécessaire : [organisation du dossier](docs/utilisateur/comprendre.md).

**Confidentialité** : Lya n'envoie aucune donnée à devLC. Les notes que Claude lit sont transmises à Anthropic, dans les conditions de votre abonnement. [En savoir plus](docs/utilisateur/confidentialite.md)

## Documentation

| Page | Contenu |
|---|---|
| [Installer Lya](docs/utilisateur/installer.md) | De l'ajout du plug-in au premier brief |
| [Utiliser Lya au quotidien](docs/utilisateur/quotidien.md) | Brief, notes, projets, mise à jour des fiches |
| [Importer](docs/utilisateur/importer.md) | Dossiers, exports, projets Claude.ai |
| [Créer des assistants](docs/utilisateur/assistants.md) | Assistants spécialisés et routines |
| [Résoudre un problème](docs/utilisateur/depannage.md) | Constats courants et glossaire |
| [Référence technique](docs/reference-technique.md) | Automatismes, réglages et scripts |

## Second cerveau d'entreprise

Lya est conçue pour une personne. Pour une équipe, devLC construit un socle de connaissances partagé par tous les assistants IA de l'entreprise : [découvrir l'offre](https://devlc.co/second-cerveau-entreprise?utm_source=github&utm_medium=readme&utm_campaign=lya).

## Contribuer

Les problèmes et les idées se signalent dans les [issues](https://github.com/lightpoichich/lya-second-brain/issues), sans information confidentielle.

## Licence

[MIT](LICENSE). Le skill `assistants` adapte en partie le `skill-creator` d'Anthropic, sous [licence Apache 2.0](skills/assistants/LICENSE.txt).
