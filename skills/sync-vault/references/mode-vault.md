# Mode vault

Procédure de `sync-vault` quand la session tourne dans le vault (`mode: vault`). Le skill agit sur
toutes les fiches que la session a touchées, traite ce que les sessions de projet ont déposé et
tient le sas et les Resources. Les commits récents du vault, s'il a un dépôt git,
complètent la conversation sans être requis.

## 1. Repérer ce qui a bougé et ce qui dérive
- Les mouvements du travail : décisions, changements de statut, deadlines, todos nés ou faits, faits
  et contacts nouveaux.
- Les sections `## À répercuter` des fiches projet (`Grep` sur `10-Projects/`), déposées par le mode
  projet : chaque ligne vise une autre fiche (contact, area, ressource). Les traiter, puis
  retirer la section une fois vide.
- Les fiches qui se sont chargées : sections redondantes, informations périmées, todos faits depuis
  longtemps, verbiage.
- Une source externe à réconcilier (un transcript, par exemple) : lire `_Meta/sources.md` et
  appliquer sa règle de résolution. Tenir le registre vrai dans les deux sens, sur joignabilité
  constatée dans la session : `curation.md`, section 4.

## 2. Réconcilier, consolider et écrire
Pour chaque fiche concernée (`Glob` ou `Grep` pour la retrouver, `_Meta/Schema.md` pour son type) :
appliquer la curation de `curation.md`, sections 1 à 3, puis écrire directement : frontmatter mis à
jour, sections réécrites ou fusionnées, élagages.

## 3. Curer le sas `00-Inbox/_drafts/`
Les drafts sont des livrables sortants, pas du savoir. `sync-vault` gère leur sortie du sas
(archiver l'envoyé en trace sur son `lien`, archiver l'abandonné), jamais leur validation ni leur
envoi. États, seuils et gestes : `curation.md`, section 6.

## 4. Veiller sur `30-Resources/`
Tenue de registre autonome : `_index.md` cochés, wikilinks cassés réparés, liens bidirectionnels
maintenus sur les ressources touchées par la session. Le reste (candidats à trame, orphelines,
renvois périmés) se signale au compte rendu sans action. Détail dans `curation.md`, section 5.

## 5. Rendre compte
En langage courant et en quelques lignes : fiches mises à jour, sections « À répercuter » vidées, drafts
sortis du sas, signalements. La première fois dans ce vault, dire en une phrase que cette mise à jour
est automatique en fin de session.
