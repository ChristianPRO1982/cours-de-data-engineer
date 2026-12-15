# 07 · Normalisation, rejets et versions de commandes

**Objectif.** Expliquer comment une ligne brute reçoit une décision et comment une version est retenue.

Normaliser un code de canal consiste par exemple à retirer les espaces et à uniformiser la casse. La validation compare ensuite la ligne au contrat source. Il faut une clé et une date de mise à jour, un montant valide, une période cohérente et un canal connu. Dans ce cas, une règle sépare les rejets métier avant de classer les versions valides. La version la plus récente l’emporte. En cas d’égalité, la provenance peut fournir un ordre stable, tandis qu’un conflit métier demande une règle de décision explicite.

| Ligne brute | Montant | Décision | Motif |
| --- | ---: | --- | --- |
| 101 à 10 h | 20 € | Doublon écarté | Une version plus récente est valide |
| 101 à 11 h | 24 € | Acceptée | Dernière version valide |
| 102 | 16 € | Acceptée | Données conformes |
| 103 | −5 € | Rejetée | Montant invalide |
| 201 | 30 € | Acceptée | Données conformes |
| 202 | 12 € | Rejetée | Canal inconnu |

Le total des catégories réconcilie les six lignes brutes. Trois lignes sont acceptées, deux sont rejetées et une est écartée comme doublon. Une décision par ligne permet d’expliquer l’écart entre le grain de RAW et celui de la table de faits.

[Airflow, intervalles et dépendances](06_airflow-et-calendrier.md) **⇐** [PLAN](00_plan.md) **⇒** [Marts et contrôles de publication](08_marts-et-qualite.md)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/07_transformations-snowflake_quiz_01.md)
