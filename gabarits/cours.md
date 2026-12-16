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

[<Titre du support précédent>](<fichier-précédent>.md) **⇐** [PLAN](00_plan.md) **⇒** [<Titre du support suivant>](<fichier-suivant>.md)

[Faire le quiz](../../../quiz/<thème>/<cours>/01_<nom-du-chapitre>_quiz_01.md)
```

Les liens précédent et suivant reprennent les titres et les fichiers des supports voisins dans l’ordre du plan. Au premier ou au dernier support, omets le lien qui n’a pas de voisin et son séparateur. Garde toujours le lien « PLAN ». Si le quiz existe, place « Faire le quiz » sur la dernière ligne, après une ligne vide. La seconde étape ajoute ce lien lorsque le quiz est créé.

Ajoute les sections nécessaires selon le sujet. Un tableau ou un schéma commenté peut remplacer le tableau d’exemple si cela facilite la lecture. Chaque exemple va jusqu’au résultat. Si une section s’ouvre sur une question pédagogique, son explication apporte la réponse sur la même page.

## Fichiers dans un exemple résolu

Quand le cours étudie des fichiers, présente d’abord l’architecture et l’arborescence de référence. Dans chaque chapitre concerné, rappelle les composants utiles, la racine du projet et les chemins des fichiers qu’il faut lire. Les explications citent uniquement les fragments qui éclairent la décision. Les fichiers complets figurent dans une section de référence du même chapitre, avant les liens de navigation, y compris si un autre chapitre les reproduit déjà.

````markdown
## <Décision expliquée>

Dans `<chemin du fichier dans l’arborescence>` <rôle du passage et version si plusieurs sont étudiées>.

```<langage>
<Fragment du fichier ciblé>
```

<Entrées, effet des lignes citées et résultat observé dans le cas.>

## Arborescence et fichiers complets du chapitre

<Composants utiles à cette lecture et rôle de leurs liens.>

```text
<Partie utile de l’arborescence, depuis la racine>
```

### `<chemin du fichier dans l’arborescence>` · fichier complet

```<langage>
<Contenu complet du fichier dans la version présentée>
```
````

Répète le bloc « fichier complet » pour chaque fichier nécessaire. Si le chapitre compare deux versions d’un même fichier, nomme chaque version dans les citations et dans la section de référence. Les fichiers reproduits pour une même version gardent le même contenu. Décris un projet déjà en place, avec des résultats fournis et commentés.

## Fiche facultative

Suis la même structure de titre et de navigation. Une fiche de départ présente le contexte et les données de référence. Une synthèse relie les notions ou les décisions du parcours avec des explications déjà rédigées. Inscris la fiche dans le plan à sa place dans l’ordre de lecture.
