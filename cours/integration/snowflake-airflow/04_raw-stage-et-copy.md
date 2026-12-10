# 04 · Charger un Parquet et un CSV dans RAW

**Objectif.** Déposer deux fichiers dans un stage, charger les données selon leur format et vérifier la provenance des lignes.

## Préparer les objets RAW

Dans Snowsight, exécute ce DDL sous `SYSADMIN`. Le Parquet associe les colonnes par nom et fournit des types logiques. Le CSV est chargé ici par position, après son en-tête. Les colonnes de provenance ajoutent le nom de fichier, le numéro de ligne et l’instant du scan. [Commande COPY INTO](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table)

```sql
USE ROLE SYSADMIN;
USE WAREHOUSE ORDERS_LAB_WH;
USE SCHEMA ORDERS_LAB.RAW;

CREATE FILE FORMAT IF NOT EXISTS PARQUET_FMT TYPE = PARQUET USE_LOGICAL_TYPE = TRUE;
CREATE FILE FORMAT IF NOT EXISTS CHANNEL_CSV TYPE = CSV SKIP_HEADER = 1;
CREATE STAGE IF NOT EXISTS LANDING;

CREATE TABLE IF NOT EXISTS ORDERS (
  order_id NUMBER(38, 0), ordered_on DATE, channel_code VARCHAR,
  amount NUMBER(12, 2), updated_at TIMESTAMP_NTZ,
  source_file VARCHAR, source_row NUMBER, scanned_at TIMESTAMP_LTZ
);
CREATE TABLE IF NOT EXISTS CHANNELS (
  channel_code VARCHAR, channel_label VARCHAR, source_file VARCHAR,
  source_row NUMBER, scanned_at TIMESTAMP_LTZ
);
GRANT READ ON STAGE LANDING TO ROLE ORDERS_RUNNER;
GRANT WRITE ON STAGE LANDING TO ROLE ORDERS_RUNNER;
GRANT USAGE ON FILE FORMAT PARQUET_FMT TO ROLE ORDERS_RUNNER;
GRANT USAGE ON FILE FORMAT CHANNEL_CSV TO ROLE ORDERS_RUNNER;
GRANT INSERT, SELECT ON TABLE ORDERS TO ROLE ORDERS_RUNNER;
GRANT INSERT, SELECT ON TABLE CHANNELS TO ROLE ORDERS_RUNNER;
```

## Transférer et charger depuis le poste local

Teste le chargement du référentiel puis de janvier. Le connecteur transmet les fichiers accessibles depuis ton poste. `AUTO_COMPRESS=FALSE` conserve les noms utilisés dans `FILES` et Snowflake reconnaît le fichier déjà chargé dans la table cible. La commande CSV emploie une projection pour ajouter les métadonnées.

```python
from pathlib import Path

from connection import connect

with connect() as connection, connection.cursor() as cursor:
    for name in ("channels.csv", "orders_2025-01.parquet"):
        path = (Path("data") / name).resolve().as_posix()
        print(cursor.execute(
            f"PUT 'file://{path}' @LANDING AUTO_COMPRESS=FALSE OVERWRITE=FALSE"
        ).fetchall())

    print(cursor.execute("""
        COPY INTO CHANNELS
        FROM (
          SELECT $1, $2, METADATA$FILENAME, METADATA$FILE_ROW_NUMBER,
                 METADATA$START_SCAN_TIME
          FROM @LANDING
        )
        FILES = ('channels.csv')
        FILE_FORMAT = (FORMAT_NAME = 'CHANNEL_CSV')
        ON_ERROR = ABORT_STATEMENT
    """).fetchall())

    print(cursor.execute("""
        COPY INTO ORDERS FROM @LANDING
        FILES = ('orders_2025-01.parquet')
        FILE_FORMAT = (FORMAT_NAME = 'PARQUET_FMT')
        MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE
        INCLUDE_METADATA = (
          source_file = METADATA$FILENAME, source_row = METADATA$FILE_ROW_NUMBER,
          scanned_at = METADATA$START_SCAN_TIME
        )
        ON_ERROR = ABORT_STATEMENT
    """).fetchall())
```

## Exercice · vérifier les lignes et leurs types

Sous `SYSADMIN`, dans Snowsight, compare les résultats de la copie aux compteurs suivants.

```sql
SELECT source_file, COUNT(*) AS rows_loaded, COUNT(DISTINCT source_row) AS source_rows,
       MIN(ordered_on), MAX(ordered_on)
FROM ORDERS_LAB.RAW.ORDERS GROUP BY source_file;
SELECT channel_code, channel_label, source_file FROM ORDERS_LAB.RAW.CHANNELS;
```

**Corrigé.** Janvier contient quatre lignes, quatre numéros de ligne source distincts et des dates du 5 au 11 janvier. Le référentiel contient `WEB` et `STORE`. Les deux versions de `101` et le montant négatif de `103` restent visibles en RAW. Compare aussi `updated_at` avec le fichier local pour vérifier l’interprétation du timestamp.

[Précédent](03_roles-et-authentification.md) · [Plan](00_plan.md) · [Suite · Automatiser l’ingestion](05_ingestion-python-et-rejeu.md)
