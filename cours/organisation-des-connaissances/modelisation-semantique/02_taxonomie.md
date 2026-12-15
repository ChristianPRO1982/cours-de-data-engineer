# 02 · Taxonomie

Une taxonomie organise des concepts dans une hiérarchie. Dans notre catalogue, chaque lien parent-enfant va d’un sujet plus général à un sujet plus précis. Le lien décrit un classement documentaire. Les concepts et leurs libellés sont ceux du glossaire.

## Lire les chemins du catalogue

```text
Documents français [collection]
├── Examens [C-EXAMENS]
│   ├── Examens liés à la conduite [C-EX-CONDUITE]
│   │   ├── Épreuve du code [C-CODE]
│   │   └── Épreuve pratique du permis [C-PRATIQUE]
│   └── Examens de langue [C-EX-LANGUE]
└── Démarches de conduite [C-DEM-CONDUITE]
    └── Titre de conduite [C-TITRE]
```

**Documents français** est le nom de la collection. Les autres entrées décrivent les sujets utilisés pour classer les documents. Le lien de la collection vers les rubriques sert à la navigation. Les liens hiérarchiques entre concepts sont stockés dans leur propre table.

| Parent | Enfant |
| --- | --- |
| `C-EXAMENS` | `C-EX-CONDUITE` |
| `C-EXAMENS` | `C-EX-LANGUE` |
| `C-EX-CONDUITE` | `C-CODE` |
| `C-EX-CONDUITE` | `C-PRATIQUE` |
| `C-DEM-CONDUITE` | `C-TITRE` |

Dans cette table, une ligne stocke une relation directe. Les lignes dont le parent est `C-EXAMENS` donnent ses deux enfants directs, `C-EX-CONDUITE` et `C-EX-LANGUE`. En suivant la première branche, on atteint `C-CODE` après deux liens. À l’inverse, remonter de `C-CODE` à `C-EXAMENS` donne un fil d’Ariane qui permet de situer l’épreuve.

La lecture des liens dépend de la convention adoptée. Une hiérarchie générique peut exprimer « est une sorte de », comme une épreuve de langue parmi les examens. D’autres classements organisent des parties d’un ensemble, comme une annexe au sein d’un dossier. Le catalogue du cours emploie la relation plus générale « rubrique spécialisée de ». Les deux épreuves y sont voisines. Un ordre de passage demanderait une autre relation.

## Ajouter un deuxième parent

L’équipe envisage un accès direct à **Examens liés à la conduite** depuis **Démarches de conduite**. Dans cette variante, elle ajoute la ligne suivante à la table.

| Parent | Enfant |
| --- | --- |
| `C-DEM-CONDUITE` | `C-EX-CONDUITE` |

Le concept `C-EX-CONDUITE` possède alors deux parents. On peut atteindre `C-CODE` par **Examens → Examens liés à la conduite → Épreuve du code** et par **Démarches de conduite → Examens liés à la conduite → Épreuve du code**. Il s’agit d’une **polyhiérarchie**. Les deux chemins partagent les mêmes identifiants de concepts et les mêmes documents indexés. Le thésaurus du chapitre suivant reprend le classement initial pour garder l’exemple court.

La deuxième branche exprime un choix de navigation documentaire. Depuis « Démarches de conduite », le catalogue oriente le lecteur vers les documents utiles sur les examens. Une relation de sous-classe porterait sur les entités du domaine et signifierait que chaque examen lié à la conduite est une démarche. C’est une affirmation distincte du choix de ranger les fiches à cet endroit.

En data engineering, une table de concepts et une table de liens acceptent naturellement plusieurs parents. Pour cette navigation, on contrôle que parent et enfant existent, que chaque paire est unique et que les liens restent sans cycle. Ajouter `C-CODE` comme parent de `C-EXAMENS` créerait par exemple le cycle `C-EXAMENS → C-EX-CONDUITE → C-CODE → C-EXAMENS`.

## Infographie

![Fiche 2 sur la taxonomie](KOS%20-%20fiche%202.png)

[Glossaire et vocabulaire contrôlé](01_glossaire.md) **⇐** [PLAN](00_plan.md) **⇒** [Thésaurus](03_thesaurus.md)

[Faire le quiz](../../../quiz/organisation-des-connaissances/modelisation-semantique/02_taxonomie_quiz_01.md)
