# Valider

But : transformer la collecte en une carte que l'utilisateur reconnaît comme la sienne.

## 1. Montrer la carte

Dans la conversation, en une page : projets (sept au plus), responsabilités (sept au plus, aucune si rien ne l'indique), contacts
principaux (dix au plus), chacun en une ligne. Les éléments « à confirmer » sont regroupés à la fin.
Demander : « Qu'est-ce qui est faux, terminé ou absent, y compris ce qui n'est dans aucun outil ? ».
Corriger le plan d'après sa réponse libre. Une correction qui ne désigne aucun élément avec certitude :
dire comment elle a été comprise et continuer.

Un sujet avec une fin et un livrable est un projet, sinon une responsabilité. Le classement se
propose, sans faire la leçon. Une responsabilité qui n'a qu'un indice attend.

## 2. Compléter, quatre questions au plus

Une question à la fois. Sauter celle dont la collecte donne la réponse.

1. Quel est ton rôle, et que doit couvrir cet espace (tout, le travail seulement, une entreprise) ?
2. Qu'est-ce qui ne doit jamais entrer ici ?
3. Comment veux-tu que je te parle : tutoiement ou vouvoiement, court ou détaillé, et est-ce que je
   propose ou est-ce que j'agis puis te rends compte ?
4. Qu'est-ce que tu dois produire cette semaine et que tu refais souvent ?

Sans aucune source lue, deux questions s'ajoutent au début : « Sur quoi travailles-tu en ce moment,
et pour quand ? » et « De quoi es-tu responsable en permanence ? ».

« Je ne sais pas » est une réponse : appliquer le défaut et avancer. Défauts : travail seulement ;
documents RH, contrats et finances en lien seulement ; tutoiement, court, propose avant d'agir.

## 3. Obtenir l'accord

Avec la dernière question, montrer la carte corrigée et demander : « Je crée ton espace avec ça ? ». Sur
accord, passer à
`etape: creation`.

## Gabarit de `00-Inbox/plan-vault.md`

Une section sans matière reste vide.

```markdown
---
type: plan
etape: { collecte | validation | creation | premier-cas | termine }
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

## Réglages
- Rôle : {…}
- Périmètre : {…}
- Exclu ou confidentiel : {…}
- Ton : {…}

## À confirmer
- {élément} : {indice}
```

Les slugs sont en minuscules, sans accent, avec des tirets, et uniques dans tout le plan.
