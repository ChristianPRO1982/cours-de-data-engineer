# Gabarits du cours magistral

Remplace les indications entre chevrons par le contenu du cours. Le sommaire doit couvrir tout le parcours. La structure interne des chapitres et des fiches s’adapte aux notions expliquées.

## Plan de lecture · `00_plan.md`

```markdown
# <Titre du cours>

<Présente le public, l’objectif de lecture et le fil du parcours.>

**Prérequis.** <Indique ce que le lecteur est censé connaître.>

| Ordre de lecture | Ce que tu sauras expliquer | Ce qui te permettra de le vérifier |
| --- | --- | --- |
| [01 · <Titre du chapitre>](01_<nom-du-chapitre>.md) | <Notion ou décision à expliquer> | <Exemple résolu, tableau ou schéma commenté> |

Commence par [<intitulé du premier support>](01_<nom-du-chapitre>.md) pour <apport de cette lecture>.

[Catalogue des cours](../../../README.md#choisir-un-cours)
```

Ajoute une ligne par support dans l’ordre de lecture. Si une fiche de départ précède le premier chapitre, place-la en première ligne et pointe vers elle dans le paragraphe « Commence par… ». Garde ce paragraphe avant les liens de fin de page. Lorsqu’un quiz est disponible, son lien « Faire le quiz » vient en dernier.

## Chapitre · `01_<nom-du-chapitre>.md`

```markdown
# <Titre du chapitre>

<Situe la notion et explique le besoin auquel elle répond.>

## <Titre lié à la notion>

<Définis la notion et explique les distinctions dont le lecteur a besoin.>

## <Titre de l’exemple résolu>

<Présente la situation fictive, les entrées et les conditions du cas.>

| <Entrée> | <Donnée utile au raisonnement> |
| --- | --- |
| <Élément du cas> | <Valeur ou observation> |

<Explique les étapes qui mènent au résultat. Présente la sortie et indique ce qu’elle permet de comprendre.>

[Parcours de lecture](00_plan.md)
```

Ajoute les sections nécessaires selon le sujet. Un tableau, un schéma ou un court extrait commenté peut remplacer le tableau d’exemple si cela facilite la lecture. Chaque exemple va jusqu’au résultat. Si une section s’ouvre sur une question pédagogique, son explication apporte la réponse sur la même page.

## Fiche facultative

Suis la même structure de titre et de navigation. Une fiche de départ présente le contexte et les données de référence. Une synthèse relie les notions ou les décisions du parcours avec des explications déjà rédigées. Inscris la fiche dans le plan à sa place dans l’ordre de lecture.
