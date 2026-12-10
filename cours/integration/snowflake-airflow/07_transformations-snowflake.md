# 07 · Normaliser et qualifier les commandes

**Objectif.** Expliquer le sort de chaque ligne brute et rendre le choix de version reproductible.

Installe les deux vues dans Snowsight sous `SYSADMIN`. L’exemple normalise le canal, compare la date de commande au mois du fichier et contrôle le montant. Après élimination des lignes invalides, il retient la mise à jour la plus récente pour chaque commande. À horodatage égal, le nom de fichier et le numéro de ligne départagent les versions. Ce choix technique demande une règle métier supplémentaire si deux versions de même horodatage se contredisent.

```sql
USE ROLE SYSADMIN;
USE WAREHOUSE ORDERS_LAB_WH;

CREATE OR REPLACE VIEW ORDERS_LAB.STAGING.STG_ORDERS AS
SELECT order_id, ordered_on, UPPER(TRIM(channel_code)) AS channel_code,
       amount, updated_at, source_file, source_row,
       TRY_TO_DATE(REGEXP_SUBSTR(source_file, '[0-9]{4}-[0-9]{2}') || '-01')
         AS lot_month
FROM ORDERS_LAB.RAW.ORDERS;

CREATE OR REPLACE VIEW ORDERS_LAB.INTERMEDIATE.ORDER_DECISIONS AS
WITH flagged AS (
  SELECT o.*,
         CASE
           WHEN order_id IS NULL OR updated_at IS NULL THEN 'CLE_OU_VERSION_ABSENTE'
           WHEN amount IS NULL OR amount < 0 THEN 'MONTANT_INVALIDE'
           WHEN ordered_on IS NULL OR lot_month IS NULL
             OR DATE_TRUNC('MONTH', ordered_on) <> lot_month THEN 'PERIODE_INVALIDE'
           WHEN NOT EXISTS (
             SELECT 1 FROM ORDERS_LAB.RAW.CHANNELS c
             WHERE c.channel_code = o.channel_code
           ) THEN 'CANAL_INCONNU'
         END AS reject_reason
  FROM ORDERS_LAB.STAGING.STG_ORDERS o
), ranked AS (
  SELECT flagged.*,
         ROW_NUMBER() OVER (
           PARTITION BY order_id, (reject_reason IS NULL)
           ORDER BY updated_at DESC NULLS LAST, source_file DESC, source_row DESC
         ) AS version_rank
  FROM flagged
)
SELECT order_id, ordered_on, channel_code, amount, updated_at,
       source_file, source_row, lot_month, reject_reason,
       CASE
         WHEN reject_reason IS NOT NULL THEN 'REJECTED'
         WHEN version_rank > 1 THEN 'DUPLICATE'
         ELSE 'ACCEPTED'
       END AS decision
FROM ranked;
```

## Exercice · réconcilier la source et les décisions

```sql
SELECT order_id, updated_at, amount, decision, reject_reason
FROM ORDERS_LAB.INTERMEDIATE.ORDER_DECISIONS ORDER BY order_id, updated_at;
SELECT lot_month, decision, COUNT(*) AS rows_count
FROM ORDERS_LAB.INTERMEDIATE.ORDER_DECISIONS
GROUP BY lot_month, decision ORDER BY lot_month, decision;
```

**Corrigé.** Janvier donne deux commandes acceptées (`101` à 24 € et `102` à 16 €), un doublon (`101` à 20 €) et un rejet (`103`, montant invalide). Février donne une commande acceptée (`201` à 30 €) et un rejet (`202`, canal inconnu). Le total des trois catégories doit retrouver exactement les six lignes RAW.

[Précédent](06_airflow-et-calendrier.md) · [Plan](00_plan.md) · [Suite · Contrôler et publier](08_marts-et-qualite.md)
