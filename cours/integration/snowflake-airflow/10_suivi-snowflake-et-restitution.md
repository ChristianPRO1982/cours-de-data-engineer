# 10 · Auditer le chargement et l’exploitation

**Objectif.** Relier un run Airflow aux preuves de chargement, d’accès et de consommation Snowflake.

## Rapprocher les preuves

Relève l’identifiant du run, sa fenêtre UTC, le fichier, le statut de copie et les compteurs. Interroge l’historique sous le rôle propriétaire de la table et un rôle doté du privilège global `MONITOR USAGE` ou `ACCOUNTADMIN` pour mesurer la consommation.

```sql
SELECT file_name, last_load_time, row_count, row_parsed, status
FROM TABLE(ORDERS_LAB.INFORMATION_SCHEMA.COPY_HISTORY(
  TABLE_NAME => 'ORDERS_LAB.RAW.ORDERS',
  START_TIME => DATEADD('day', -1, CURRENT_TIMESTAMP())
))
ORDER BY last_load_time DESC;

SELECT start_time, end_time, credits_used_compute, credits_used_cloud_services
FROM TABLE(ORDERS_LAB.INFORMATION_SCHEMA.WAREHOUSE_METERING_HISTORY(
  DATE_RANGE_START => DATEADD('day', -1, CURRENT_TIMESTAMP()),
  DATE_RANGE_END => CURRENT_TIMESTAMP(),
  WAREHOUSE_NAME => 'ORDERS_LAB_WH'
))
ORDER BY start_time DESC;
```

Élargis la fenêtre selon la date réelle du chargement et les limites de l’historique. Une copie ignorée lors d’un rejeu se vérifie avec le journal client et les compteurs RAW. Une consommation horaire peut inclure plusieurs requêtes et arriver avec un délai. Indique la fenêtre et le warehouse dans ta preuve. [Historique de copie](https://docs.snowflake.com/en/sql-reference/functions/copy_history) · [Mesure de la consommation](https://docs.snowflake.com/en/sql-reference/functions/warehouse_metering_history)

## Exercice · restituer un chargement vérifiable

Avec l’identité de service, vérifie que la lecture de `ORDERS_LAB.MARTS.FCT_ORDERS` réussit et que la lecture de `ORDERS_LAB.PRIVATE.ACCESS_PROBE` échoue. Dans Snowsight, utilise le rôle d’installation pour exécuter une agrégation sur la table de faits, puis ouvre son profil. Identifie la lecture et, si la requête est calculée, les étapes de filtrage et d’agrégation.

**Corrigé.** Présente le dernier chargement effectif et un rejeu, les trois lignes publiées et le total de 70 €, puis les deux essais d’accès. Associe la mesure de calcul à sa fenêtre horaire. Si le profil correspond à un résultat réutilisé, relève cette information et recommence dans la session de TP après `ALTER SESSION SET USE_CACHED_RESULT = FALSE;`.

[Précédent](09_analyse-metier-sql.md) · [Plan](00_plan.md)
