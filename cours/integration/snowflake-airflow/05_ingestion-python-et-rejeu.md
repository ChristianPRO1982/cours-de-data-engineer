# 05 · Ingestion automatisée et rejeu

**Objectif.** Distinguer l’idempotence d’un chargement de fichier et la déduplication d’une entité métier.

Un chargeur mensuel associe une période à un fichier. Il vérifie la présence de l’entrée, trace le dépôt et la copie, puis rend le statut disponible pour l’orchestrateur. Une absence de fichier attendu est une erreur de traitement. Un fichier reconnu comme déjà chargé peut être ignoré lors du rejeu.

| Passage simulé | Lignes de janvier en RAW | Lignes de février en RAW | Effet de la copie |
| --- | ---: | ---: | --- |
| Après janvier | 4 | 0 | Quatre lignes ajoutées |
| Premier chargement de février | 4 | 2 | Deux lignes ajoutées |
| Rejeu du même fichier de février | 4 | 2 | Zéro ligne ajoutée |

L’**idempotence** signifie ici que le même chargement, rejoué dans les conditions prévues, aboutit au même état RAW. Les deux versions de `101` existent toujours. Le choix de la version publiée relève de la transformation métier.

Dans Snowflake, l’historique de chargement est lié à une table et sa disponibilité est limitée dans le temps. Un suivi durable peut consigner l’identité du lot, son empreinte et son statut. Un fichier corrigé mérite une règle explicite, notamment lorsque son nom est réutilisé. [Métadonnées de chargement Snowflake](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table)

[Dépôt, formats et provenance dans RAW](04_raw-stage-et-copy.md) **⇐** [PLAN](00_plan.md) **⇒** [Airflow, intervalles et dépendances](06_airflow-et-calendrier.md)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/05_ingestion-python-et-rejeu_quiz_01.md)
