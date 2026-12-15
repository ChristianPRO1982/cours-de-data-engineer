# Comprendre un pipeline de commandes avec Snowflake et Airflow

Snowflake stocke et transforme les données d’exemple. Airflow représente le calendrier et les dépendances du traitement. Le parcours suit six lignes de commandes fictives depuis le contrat source jusqu’aux indicateurs et aux preuves d’exploitation. Les tableaux et relevés nécessaires figurent dans les chapitres. La lecture suppose de connaître les notions de filtre, de jointure et d’agrégat.

| Chapitre | Ce que tu sauras expliquer |
| --- | --- |
| [01 · Contrat et audit des sources](01_audit-des-sources.md) | Le grain d’un fichier, ses types et les écarts à son contrat |
| [02 · Architecture Snowflake](02_architecture-snowflake.md) | La séparation du stockage et du calcul, et le rôle de chaque couche |
| [03 · Identités et accès](03_roles-et-authentification.md) | La différence entre authentification, autorisation et propriété |
| [04 · Chargement RAW](04_raw-stage-et-copy.md) | Le rôle du stage, du format de lecture et des métadonnées |
| [05 · Ingestion et rejeu](05_ingestion-python-et-rejeu.md) | La différence entre idempotence du chargement et déduplication métier |
| [06 · Airflow et calendrier](06_airflow-et-calendrier.md) | Le lien entre intervalle, fichier et dépendances des tâches |
| [07 · Transformations](07_transformations-snowflake.md) | Les décisions qui transforment six lignes brutes en trois commandes |
| [08 · Publication et qualité](08_marts-et-qualite.md) | Le rôle d’un contrôle bloquant et la portée d’une transaction |
| [09 · Indicateurs](09_analyse-metier-sql.md) | L’effet du grain sur les totaux et les moyennes |
| [10 · Exploitation](10_suivi-snowflake-et-restitution.md) | Ce que prouvent les journaux, les essais de droits et les mesures de calcul |

Commence par le [contrat et l’audit des sources](01_audit-des-sources.md) pour repérer ce que représente chaque ligne du fichier de commandes avant de suivre son chargement.

[Catalogue des cours](../../../README.md#choisir-un-cours)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/00_plan_quiz_01.md)
