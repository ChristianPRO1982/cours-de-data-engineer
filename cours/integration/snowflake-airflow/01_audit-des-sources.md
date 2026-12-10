# 01 · Auditer deux lots mensuels

**Objectif.** Décrire le grain, vérifier les types et distinguer le mois déclaré par le fichier de la date portée par la commande.

## Générer les entrées

Dans ton dossier de pratique, crée un environnement Python et installe DuckDB.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install duckdb
```

Crée `make_data.py` puis lance `python make_data.py` depuis ce dossier. Le script écrit deux fichiers Parquet avec les mêmes types et un CSV de référence. Chaque exécution régénère les fichiers locaux. Génère-les avant ton premier chargement et garde ces fichiers pour l’exercice de rejeu.

```python
from pathlib import Path

import duckdb

data_dir = Path("data")
data_dir.mkdir(exist_ok=True)
(data_dir / "channels.csv").write_text(
    "channel_code,channel_label\nWEB,En ligne\nSTORE,En magasin\n",
    encoding="utf-8",
)

with duckdb.connect() as db:
    db.execute("""
        CREATE TABLE orders (
            order_id BIGINT, ordered_on DATE, channel_code VARCHAR,
            amount DECIMAL(12, 2), updated_at TIMESTAMP
        )
    """)
    db.execute("""
        INSERT INTO orders VALUES
            (101, '2025-01-05', 'WEB',   20.00, '2025-01-05 10:00:00'),
            (101, '2025-01-05', 'WEB',   24.00, '2025-01-05 11:00:00'),
            (102, '2025-01-10', 'STORE', 16.00, '2025-01-10 10:00:00'),
            (103, '2025-01-11', 'WEB',   -5.00, '2025-01-11 10:00:00'),
            (201, '2025-02-02', 'WEB',   30.00, '2025-02-02 10:00:00'),
            (202, '2025-02-03', 'OTHER', 12.00, '2025-02-03 10:00:00')
    """)
    for month in ("2025-01", "2025-02"):
        db.execute(f"""
            COPY (
                SELECT * FROM orders
                WHERE strftime(ordered_on, '%Y-%m') = '{month}'
                ORDER BY order_id, updated_at
            ) TO 'data/orders_{month}.parquet' (FORMAT PARQUET)
        """)
```

## Exercice · vérifier le contrat source

Interroge les fichiers avec DuckDB. Relève les types, les volumes, les clés répétées et les dates extrêmes. Compare les canaux présents au CSV.

```python
import duckdb

with duckdb.connect() as db:
    db.sql("DESCRIBE SELECT * FROM read_parquet('data/orders_*.parquet')").show()
    db.sql("""
        SELECT filename, count(*) AS rows_read, count(DISTINCT order_id) AS order_ids,
               min(ordered_on) AS first_day, max(ordered_on) AS last_day
        FROM read_parquet('data/orders_*.parquet', filename = true)
        GROUP BY filename ORDER BY filename
    """).show()
    db.sql("""
        SELECT o.order_id, o.channel_code, o.amount
        FROM read_parquet('data/orders_*.parquet') AS o
        LEFT JOIN read_csv_auto('data/channels.csv') AS c USING (channel_code)
        WHERE o.amount < 0 OR c.channel_code IS NULL
        ORDER BY o.order_id
    """).show()
```

**Corrigé.** Janvier contient quatre lignes et trois identifiants distincts, du 5 au 11 janvier. Février contient deux lignes et deux identifiants, du 2 au 3 février. Une ligne brute représente une version constatée de commande. `101` existe deux fois avec des mises à jour distinctes. `103` a un montant négatif et `202` a un canal absent du référentiel. Le contrat pédagogique attend des montants en euros, des dates de commande dans le mois déclaré et des horodatages de mise à jour exprimés en UTC.

[Plan](00_plan.md) · [Suite · Architecture Snowflake](02_architecture-snowflake.md)
