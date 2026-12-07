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
<tr><td><b>Installation à partir de vos outils</b></td><td>Lya lit l'agenda, les mails et les documents que vous autorisez, puis propose la carte de vos projets. Vous corrigez, elle crée les fiches.</td></tr>
<tr><td><b>Entretien sur votre métier</b></td><td>Une vingtaine de minutes sur votre façon de travailler, votre priorité et ce qui vous coûte du temps.</td></tr>
<tr><td><b>Fiches tenues à jour</b></td><td>« Fais le point » relit vos outils, met les fiches à jour et propose les prochaines actions.</td></tr>
<tr><td><b>Premier travail réalisé à l'installation</b></td><td>Lya propose des travaux qui répondent à vos difficultés et en réalise un avec vous.</td></tr>
<tr><td><b>Reprise de l'existant</b></td><td>Vos projets Claude.ai, vos notes et vos documents sont classés dans un tableau que vous validez avant l'import.</td></tr>
<tr><td><b>Routines</b></td><td>Un travail qui revient s'enregistre et se relance par une phrase.</td></tr>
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

3. Ouvrez une conversation, ajoutez un dossier vide de votre ordinateur et écrivez :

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
| « fais le point » | relit vos outils et propose les prochaines actions |
| « prépare mon prochain rendez-vous » | rassemble l'historique, les points ouverts et les objectifs |
| « fais-en une routine » | enregistre le travail qui vient d'être fait, pour le refaire sur demande |
| « importe cette note dans le projet Acme » | range la note et la relie à la fiche du projet |
| « créer le projet Acme » | ouvre une fiche avec son état, ses décisions et ses tâches |
| « fais-en une trame » | tire un modèle réutilisable de vos travaux précédents |
| « rapatrie mes projets Claude » | reprend vos projets Claude.ai |
| « vérifie mon espace » | contrôle les notes et propose des corrections |

## Fonctionnement

```mermaid
flowchart LR
    C["Vos conversations<br/>avec Claude"] -->|"décisions, tâches, contacts"| V["Votre dossier de notes"]
    D["Vos outils connectés<br/>et documents"] -->|"informations validées"| V
    V -->|"contexte"| C
    V --> B["Vos routines"]
```

Le dossier suit la méthode PARA, qui sépare les projets en cours, les responsabilités permanentes, les références et les archives. Claude ouvre la fiche concernée par votre demande, puis les notes liées si nécessaire : [organisation du dossier](docs/utilisateur/comprendre.md).

**Confidentialité** : Lya n'envoie aucune donnée à devLC. Les notes que Claude lit sont transmises à Anthropic, dans les conditions de votre abonnement. [En savoir plus](docs/utilisateur/confidentialite.md)

## Documentation

| Page | Contenu |
|---|---|
| [Installer Lya](docs/utilisateur/installer.md) | De l'ajout du plug-in au premier travail |
| [Utiliser Lya au quotidien](docs/utilisateur/quotidien.md) | Notes, projets, mise à jour des fiches |
| [Importer](docs/utilisateur/importer.md) | Dossiers, exports, projets Claude.ai |
| [Créer des routines](docs/utilisateur/routines.md) | Travaux que Claude sait refaire |
| [Résoudre un problème](docs/utilisateur/depannage.md) | Constats courants et glossaire |
| [Référence technique](docs/reference-technique.md) | Automatismes, réglages et scripts |

## Second cerveau d'entreprise

Lya est conçue pour une personne. Pour une équipe, devLC construit un socle de connaissances partagé par tous les assistants IA de l'entreprise : [découvrir l'offre](https://devlc.co/second-cerveau-entreprise?utm_source=github&utm_medium=readme&utm_campaign=lya).

## Contribuer

Les problèmes et les idées se signalent dans les [issues](https://github.com/lightpoichich/lya-second-brain/issues), sans information confidentielle.

## Licence

[MIT](LICENSE)
