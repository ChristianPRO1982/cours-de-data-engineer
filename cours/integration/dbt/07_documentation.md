# Documentation et traçabilité des modèles

**Objectif.** Lire une fiche de modèle et expliquer l’origine d’un indicateur.

Une fiche précise ce que représente une ligne, le sens des colonnes et, si nécessaire, les unités et les conventions. Le **lineage** représente les dépendances entre sources et transformations. Il aide à comprendre l’origine d’une donnée et à repérer les usages touchés par une modification.

| Champ de la fiche | Extrait commenté |
| --- | --- |
| Modèle | `orders_by_status` |
| Grain | Une ligne par statut normalisé |
| Métrique | `order_count` compte les lignes du modèle de préparation |
| Amont direct | `stg_orders` normalise les statuts |
| Origine | `incoming.orders` représente la table reçue |

Si le résultat contient deux commandes `paid`, la fiche explique ce qui est compté. Le graphe permet ensuite de remonter à la transformation de casse et à la source. Une inspection des jointures et du grain reste utile pour savoir si le nombre de lignes correspond bien au nombre d’entités souhaité. [Documentation dbt](https://docs.getdbt.com/docs/build/documentation)

[Distinguer tests de données et tests unitaires](06_tests.md) **⇐** [PLAN](00_plan.md) **⇒** [Réutiliser une expression SQL avec une macro](08_macros.md)

[Faire le quiz](../../../quiz/integration/dbt/07_documentation_quiz_01.md)
