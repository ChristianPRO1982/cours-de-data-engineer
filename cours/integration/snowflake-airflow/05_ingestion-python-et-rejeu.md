# 05 · Automatiser l’ingestion et vérifier le rejeu

**Objectif.** Charger un fichier mensuel explicitement choisi et distinguer l’idempotence du chargement de la déduplication des commandes.

Crée `load_month.py` dans le dossier de pratique. Le paramètre désigne le fichier local et le filtre `FILES` du chargement. Les chemins relatifs sont résolus à côté du script, y compris si Airflow lance celui-ci depuis un autre répertoire.

```python
import argparse
import re
from pathlib import Path

from connection import connect


def load_month(month):
    if not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", month):
        raise ValueError("Mois attendu au format AAAA-MM")

    name = f"orders_{month}.parquet"
    path = Path(__file__).resolve().parent / "data" / name
    if not path.is_file():
        raise FileNotFoundError(path)

    with connect() as connection, connection.cursor() as cursor:
        print(cursor.execute(
            f"PUT 'file://{path.as_posix()}' @LANDING AUTO_COMPRESS=FALSE OVERWRITE=FALSE"
        ).fetchall())
        print(cursor.execute(f"""
            COPY INTO ORDERS FROM @LANDING
            FILES = ('{name}')
            FILE_FORMAT = (FORMAT_NAME = 'PARQUET_FMT')
            MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE
            INCLUDE_METADATA = (
              source_file = METADATA$FILENAME,
              source_row = METADATA$FILE_ROW_NUMBER,
              scanned_at = METADATA$START_SCAN_TIME
            )
            ON_ERROR = ABORT_STATEMENT
        """).fetchall())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("month")
    load_month(parser.parse_args().month)
```

## Exercice · charger et rejouer février

```bash
python load_month.py 2025-02
python load_month.py 2025-02
```

```sql
SELECT source_file, COUNT(*) AS rows_loaded, COUNT(DISTINCT order_id) AS order_ids
FROM ORDERS_LAB.RAW.ORDERS
GROUP BY source_file ORDER BY source_file;
```

**Corrigé.** Après les deux commandes, février compte deux lignes et janvier en compte toujours quatre. Le second passage charge zéro ligne supplémentaire. Les deux versions de `101` restent présentes en RAW. L’historique de chargement est lié à une table et soumis à une fenêtre de disponibilité. Pour une ingestion durable, consigne aussi le fichier, son empreinte et son statut. Définis un protocole distinct pour une correction livrée avec un contenu modifié. [Statut des fichiers Snowflake](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table)

[Précédent](04_raw-stage-et-copy.md) · [Plan](00_plan.md) · [Suite · Orchestrer avec Airflow](06_airflow-et-calendrier.md)
