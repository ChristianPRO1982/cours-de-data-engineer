# Architecture médaillon

Ce parcours s’adresse aux data engineers qui veulent expliquer et défendre un découpage en couches lors d’une discussion de projet. Il commence par Bronze, Silver et Gold, puis suit les décisions qui font évoluer les noms, le nombre de couches et les produits publiés. Les cas et les données sont fictifs. Chaque relevé contient les éléments nécessaires pour suivre le raisonnement par la seule lecture.

**Prérequis.** Savoir lire un tableau et comprendre ce que représentent une source de données, une table et un tableau de bord. Le RAG et le graphe de connaissances sont introduits au moment de leur utilisation.

| Ordre de lecture | Ce que tu sauras expliquer | Ce qui te permettra de le vérifier |
| --- | --- | --- |
| [01 · Bronze, Silver et Gold](01_bronze-silver-gold.md) | La responsabilité des trois couches et ce que représente une ligne dans chacune. | Quatre lignes reçues, trois commandes et deux totaux quotidiens. |
| [02 · Conventions de nommage](02_conventions-de-nommage.md) | Comment comparer deux vocabulaires à partir des responsabilités des couches. | Deux découpages appliqués aux mêmes canaux de vente et des exemples documentés de Microsoft et Google Cloud. |
| [03 · BI et décisions métier](03_bi-et-decisions-metier.md) | Comment une décision métier détermine la définition, la date et la publication d’un indicateur. | Deux tableaux de bord mensuels issus des mêmes commandes, factures et avoirs. |
| [04 · Nombre de couches](04_nombre-de-couches.md) | Quand regrouper des étapes, ajouter un étage ou publier plusieurs sorties. | Un cas « Super Gold » et des variantes à deux, trois et quatre couches. |
| [05 · Pilotage opérationnel](05_pilotage-operationnel.md) | Comment un même socle peut alimenter une liste d’actions et un bilan hebdomadaire. | Un statut de livraison tardif, deux listes successives et un bilan par dépôt. |
| [06 · RAG et graphe de connaissances](06_rag-et-graphe-de-connaissances.md) | Comment transposer la logique des couches à des documents et à leurs relations. | Trois pages fictives suivies jusqu’aux passages sourcés et aux relations du graphe. |
| [07 · Synthèse des choix d’architecture](07_synthese.md) | Relier la responsabilité d’une couche, les attentes du consommateur et les dates utilisées. | Des comparaisons entre les cas de vente, de livraison et de collecte web. |

Commence par [les trois couches dans un cas de vente](01_bronze-silver-gold.md) pour repérer ce que chaque couche fournit et à qui, avant de comparer d’autres découpages.

[Catalogue des cours](../../../README.md#choisir-un-cours)

[Faire le quiz](../../../quiz/architecture/architecture-medaillon/00_plan_quiz_01.md)
