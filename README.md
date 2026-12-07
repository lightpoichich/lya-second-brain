# Lya

Lya donne à Claude la mémoire de votre activité. Vos projets, vos décisions et vos contacts sont tenus dans un dossier de notes sur votre ordinateur, que Claude lit et met à jour pendant vos conversations.

Lya s'adresse aux dirigeants, managers et consultants qui utilisent Claude. Elle fonctionne en français.

## Fonctions

- **Mise en place par entretien** : Claude vous interroge sur votre activité, propose une organisation et la crée après votre validation.
- **Mise à jour des fiches** : en fin de session, Claude reporte les décisions, les tâches et les échéances dans les fiches concernées.
- **Brief du matin** : un assistant, le Chief of Staff, rassemble vos priorités, vos alertes et les éléments à valider.
- **Reprise de l'existant** : vos projets Claude.ai, vos notes et vos documents sont importés après votre accord.

## Prérequis

- Un abonnement Claude payant.
- L'app Claude de bureau, ou Claude Code dans un terminal.
- Un Mac ou un ordinateur sous Linux. Lya n'a pas été testée sous Windows.
- git et python3. Lya vérifie leur présence et propose leur installation sur Mac.

## Installer Lya

Dans l'app Claude :

1. Ouvrez le menu **Plug-ins**, puis **Ajouter** et **Ajouter une marketplace**.
2. Collez cette adresse : `https://github.com/lightpoichich/lya-second-brain`
3. Installez le plug-in **lya**.
4. Créez un dossier vide sur votre ordinateur et ouvrez-y une session locale dans l'onglet Code.
5. Écrivez : « installe mon second cerveau ».

<details>
<summary>Installation dans un terminal</summary>

Dans Claude Code :

```
/plugin marketplace add https://github.com/lightpoichich/lya-second-brain
/plugin install lya@lya-second-brain
```

Relancez Claude Code dans un dossier vide, puis saisissez `/lya:installer`.

</details>

## Confidentialité

Vos notes restent dans un dossier de votre ordinateur. Claude transmet à Anthropic les notes qu'il lit, dans les conditions de votre abonnement. Lya n'envoie aucune donnée à devLC.

## Documentation

- [Guide d'utilisation](docs/guide.md)
- [Organisation du dossier de notes](docs/comprendre-para.md)
- [Référence technique](docs/reference-technique.md)
- [Signaler un problème](https://github.com/lightpoichich/lya-second-brain/issues)

## Second cerveau d'entreprise

Lya est conçue pour une personne. Pour une équipe, devLC construit un socle de connaissances partagé, utilisé par tous les assistants IA de l'entreprise : [découvrir l'offre](https://devlc.co/second-cerveau-entreprise?utm_source=github&utm_medium=readme&utm_campaign=lya).

## Licence

[MIT](LICENSE). Le skill `assistants` adapte en partie le `skill-creator` d'Anthropic, sous [licence Apache 2.0](skills/assistants/LICENSE.txt).
