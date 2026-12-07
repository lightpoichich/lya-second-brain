# Valider la carte

But : transformer la collecte en une carte que l'utilisateur reconnaît comme la sienne.

## Montrer la carte

Dans la conversation, en une page : projets (sept au plus), responsabilités (sept au plus, aucune si rien
ne l'indique), contacts principaux (dix au plus), chacun en une ligne, puis les documents de
référence et les travaux répétés en une ligne chacun. Les éléments « à confirmer » sont
limités à trois, les plus importants.

Demander : « Qu'est-ce qui est faux ou terminé ? Et quel est le sujet qui t'occupe le plus l'esprit en ce
moment : il est dans cette liste ? ». La seconde question fait ressortir ce qu'aucun outil ne montre ; une
réponse du type « tout est vrai » n'y répond pas, la reposer une fois.

Corriger le plan d'après sa réponse. Une correction qui ne désigne aucun élément avec certitude : dire
comment elle a été comprise et continuer.

Un sujet avec une fin et un livrable est un projet, sinon une responsabilité. Le classement se propose, sans
faire la leçon.

**Sujet confidentiel** : s'il en confie un, demander sous quel nom neutre le suivre, ou s'il faut l'oublier. Le vrai
nom, les parties et les montants ne s'écrivent nulle part.

**Nom, entreprise ou rôle inconnus** : les demander avec la carte.

**Sans aucune source lue**, demander d'abord : « Sur quoi travailles-tu en ce moment, et pour quand ? » puis
« De quoi es-tu responsable en permanence ? ».

Passer à `etape: entretien`.

## Gabarit de `00-Inbox/plan-vault.md`

Une section sans matière reste vide.

```markdown
---
type: plan
etape: { collecte | validation | entretien | creation | premier-cas | termine }
date: {YYYY-MM-DD}
---

# Plan de l'espace

## Sources
- {outil} : { accordée | refusée | à connecter } ; { lue | à lire | injoignable } ; {période}

## Projets
- **{nom}** (`{slug}`) : {livrable} ; échéance {date ou « à préciser »} ; avec {personnes} ; responsabilité `{slug}`
  - État : {où on en est} (source : {outil, date})
  - À faire : {engagement, échéance} (source : {outil, date})

## Responsabilités
- **{nom}** (`{slug}`) : {ce qui revient, à quel rythme, avec quels outils} (source : {outil})

## Contacts
- **{nom}** (`{prenom-nom}`) : {organisation}, {rôle} ; lié à `{slug}`

## Documents de référence
- {nom} : {usage} ; {emplacement} {🔒 si sensible}

## Travaux répétés
- {travail} : {fréquence, prochaine échéance, sources nécessaires}

## Activité
- Métier : {…}
- Déroulé d'un dossier : {…}
- Priorité : {…}
- Ce qui coince : {tension ; exemple ; coût ; cause ; piste}
- Façon de faire : {…}
- Vocabulaire : {…}

## Réglages
- Nom, entreprise et rôle : {…}
- Périmètre : {…}
- Exclu ou confidentiel : {sans nommer un sujet secret}
- Accès : {seul, ou dossier partagé avec …}
- Ton : {…}

## À confirmer
- {élément} : {indice}
```

Les slugs sont en minuscules, sans accent, avec des tirets, et uniques dans tout le plan.
