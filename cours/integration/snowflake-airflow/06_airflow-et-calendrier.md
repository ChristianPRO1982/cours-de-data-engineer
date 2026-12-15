# 06 · Airflow, intervalles et dépendances

**Objectif.** Expliquer comment une exécution est rattachée à une période et comment les tâches s’enchaînent.

Un **DAG** représente un ensemble de tâches et leurs dépendances. Une **exécution du DAG** correspond à un passage du traitement. Le calendrier du cas découpe le temps en mois UTC. L’intervalle couverte par une exécution fournit la période des données, tandis que l’heure de démarrage réel dépend de l’ordonnanceur et des ressources disponibles. [Exécutions et intervalles Airflow](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/dag-run.html)

```mermaid
flowchart LR
    a["Déterminer la période"] --> b["Charger le fichier"]
    b --> c["Transformer et contrôler"]
    c --> d["Publier"]
```

| Intervalle de données UTC | Début d’éligibilité | Fichier associé |
| --- | --- | --- |
| Du 1er janvier au 1er février 2025 | 1er février | `orders_2025-01.parquet` |
| Du 1er février au 1er mars 2025 | 1er mars | `orders_2025-02.parquet` |

Le début de l’intervalle désigne le mois du lot dans ce cas. Une exécution retardée ou une relance peut donc traiter janvier en février ou plus tard. Le journal d’exécution distingue la période des données, le fichier retenu, le statut de chaque tâche et l’heure de traitement. Un fichier absent fait échouer le chargement. Avec des dépendances sur succès, la publication ne se déclenche pas pour ce passage.

[Ingestion automatisée et rejeu](05_ingestion-python-et-rejeu.md) **⇐** [PLAN](00_plan.md) **⇒** [Normalisation, rejets et versions de commandes](07_transformations-snowflake.md)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/06_airflow-et-calendrier_quiz_01.md)
