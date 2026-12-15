# Référentiels versionnés et seeds

**Objectif.** Reconnaître une donnée de référence adaptée à un seed et expliquer l’effet de sa clé sur une jointure.

Un **seed** dbt représente un petit fichier CSV versionné dont les valeurs sont chargées sous forme de relation. Il convient à une nomenclature stable que l’équipe souhaite relire avec les transformations. Les données opérationnelles régulièrement alimentées ont leur propre mécanisme d’ingestion.

| Code | Libellé de référence | Commandes associées |
| --- | --- | --- |
| `paid` | Payée | 101 et 103 |
| `pending` | En attente | 102 |

Dans une jointure gauche depuis les commandes, l’absence d’un code dans le référentiel laisse la commande visible avec un libellé nul. Si `paid` apparaît deux fois dans le référentiel, les deux commandes correspondantes produisent chacune deux lignes. Un contrôle d’unicité sur le code prévient cet écart de grain. [Seeds dbt](https://docs.getdbt.com/docs/build/seeds)

[Réutiliser une expression SQL avec une macro](08_macros.md) **⇐** [PLAN](00_plan.md) **⇒** [Historiser les changements avec un snapshot](10_snapshots.md)

[Faire le quiz](../../../quiz/integration/dbt/09_seeds_quiz_01.md)
