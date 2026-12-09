# 04 — Construire RAW et charger un Parquet et un CSV

**Objectif.** Déposer un fichier, expliquer comment Snowflake le lit et vérifier que chaque ligne garde sa provenance.

## Du contrat au DDL

Les SQL fournis connaissent les noms de `NYC_TAXI.RAW.YELLOW_TRIPDATA` et `NYC_TAXI.RAW.TAXI_ZONE_LOOKUP` ainsi que leurs colonnes. Exécute [`snowflake/02_raw.sql`](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/snowflake/02_raw.sql) sous `TRANSFORMER` pour créer le stage interne nommé, les formats et les tables. Les colonnes de contrôle `_source_file` et `_loaded_at` sont créées dans chaque table avant le chargement. Le fichier est déposé à la racine du stage pour que son nom reste directement exploitable.

| Choix du projet | Effet |
|---|---|
| Identifiants et codes en `NUMBER` | Conserve des valeurs entières pour ces champs |
| Distance et montants en `FLOAT` | Accepte les fractions et les variations numériques compatibles. Le flottant est approximatif. Pour un modèle financier, une convention de précision décimale explicite serait nécessaire. |
| Dates en `TIMESTAMP_NTZ` | Conserve une date-heure sans fuseau embarqué |
| `PARQUET_FF` avec `USE_LOGICAL_TYPE = TRUE` | Demande la lecture des types logiques du Parquet |
| `CSV_FF` avec `PARSE_HEADER = TRUE` | Lit les noms de colonnes de la première ligne |
| `ERROR_ON_COLUMN_COUNT_MISMATCH = FALSE` pour le CSV | Réglage requis pour ajouter les métadonnées au chargement CSV par nom |

Vérifie les champs présents et leur sens dans le [contrat RAW](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/Snowflake/Snowflake%2BAirflow/starter-kit/CONTRAT_RAW.md). Une colonne nullable absente du fichier peut être laissée à `NULL` lors du mapping. Une valeur d'un type incompatible peut faire échouer le chargement. Pour vérifier le DDL, utilise `DESC TABLE NYC_TAXI.RAW.YELLOW_TRIPDATA` et `SHOW FILE FORMATS IN SCHEMA NYC_TAXI.RAW`.

## TP — transfert et copie

Dans un client Snowflake compatible avec `PUT`, tel que Snowflake CLI, connecté au compte de service, remplace le chemin absolu par celui du fichier de janvier téléchargé à l'étape 01. Le même transfert est exécuté par Python à l'étape 05. Pour le CSV, utilise le fichier du support [`taxi_zone_lookup.csv`](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/taxi_zone_lookup.csv) ou laisse le chargeur dédié récupérer la version publique à l'étape 05.

```sql
PUT file:///chemin/absolu/yellow_tripdata_2025-01.parquet
  @NYC_TAXI.RAW.NYC_TAXI_STAGE AUTO_COMPRESS=FALSE OVERWRITE=FALSE;
PUT file:///chemin/absolu/taxi_zone_lookup.csv
  @NYC_TAXI.RAW.NYC_TAXI_STAGE AUTO_COMPRESS=FALSE OVERWRITE=FALSE;

LIST @NYC_TAXI.RAW.NYC_TAXI_STAGE;
```

`PUT` lit le disque de la machine où tourne le client. Les worksheets Snowsight peuvent exécuter `LIST` et `COPY INTO` une fois les fichiers déposés. Un stage interne stocke les fichiers dans Snowflake. Un stage externe référence des fichiers dans un stockage cloud configuré. Le stage intermédiaire permet de distinguer transfert du fichier et insertion en table. [Documentation PUT](https://docs.snowflake.com/en/sql-reference/sql/put)

```sql
USE WAREHOUSE NYC_TAXI_WH;

COPY INTO NYC_TAXI.RAW.YELLOW_TRIPDATA
FROM @NYC_TAXI.RAW.NYC_TAXI_STAGE
FILES = ('yellow_tripdata_2025-01.parquet')
FILE_FORMAT = (FORMAT_NAME = NYC_TAXI.RAW.PARQUET_FF)
MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE
INCLUDE_METADATA = (
    _source_file = METADATA$FILENAME,
    _loaded_at = METADATA$START_SCAN_TIME
)
ON_ERROR = ABORT_STATEMENT;

COPY INTO NYC_TAXI.RAW.TAXI_ZONE_LOOKUP
FROM @NYC_TAXI.RAW.NYC_TAXI_STAGE
FILES = ('taxi_zone_lookup.csv')
FILE_FORMAT = (FORMAT_NAME = NYC_TAXI.RAW.CSV_FF)
MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE
INCLUDE_METADATA = (
    _source_file = METADATA$FILENAME,
    _loaded_at = METADATA$START_SCAN_TIME
)
ON_ERROR = ABORT_STATEMENT;
```

`FILES` sélectionne le fichier exact. Le mapping par nom aligne les colonnes même si leur ordre change. `ON_ERROR = ABORT_STATEMENT` bloque une copie qui rencontre une erreur de chargement. Les anomalies métier, comme une distance négative qui reste lisible par Snowflake, sont traitées après RAW. [Guide du support sur le stage](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/cours_SnowFlake/11-chargement-stage-copy.md) · [Documentation COPY INTO](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table)

## TP — valider le contenu chargé

```sql
SELECT _source_file, COUNT(*) AS nb_rows,
       MIN(_loaded_at) AS first_scan,
       COUNT_IF(_loaded_at IS NULL) AS missing_scan_ts,
       MIN(tpep_pickup_datetime) AS earliest_pickup,
       MAX(tpep_pickup_datetime) AS latest_pickup
FROM NYC_TAXI.RAW.YELLOW_TRIPDATA
GROUP BY _source_file;

SELECT COUNT(*) AS nb_rows,
       COUNT(DISTINCT locationid) AS nb_distinct_zones
FROM NYC_TAXI.RAW.TAXI_ZONE_LOOKUP;

SELECT tpep_pickup_datetime, tpep_dropoff_datetime,
       DATEDIFF('second', tpep_pickup_datetime, tpep_dropoff_datetime) AS duration_seconds,
       fare_amount, total_amount
FROM NYC_TAXI.RAW.YELLOW_TRIPDATA
WHERE _source_file = 'yellow_tripdata_2025-01.parquet'
LIMIT 10;
```

Attendu pour janvier dans le rendu. **3 475 226 lignes**, une date de scan renseignée et **265 zones distinctes sur 265 lignes**. Les horodatages et durées doivent être cohérents avec l'audit local. Le binôme a corrigé une mauvaise interprétation des timestamps Parquet en activant `USE_LOGICAL_TYPE`. Si des durées semblent multipliées par un facteur proche du million, compare des lignes au Parquet avant de toucher aux seuils métier. Modifier le format agit sur les futures lectures. Les lignes déjà chargées nécessitent une correction contrôlée. [Retour du jour 5](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/rendu/jour5.md)

**Exercice.** Le fichier apparaît dans `LIST` mais la table est vide. Quelle étape manque ? Si une colonne change de position dans le Parquet, quelle option protège le chargement ?

**Corrigé.** Le fichier doit encore être copié avec `COPY INTO`. `MATCH_BY_COLUMN_NAME = CASE_INSENSITIVE` associe les champs par nom.

[Suite — Ingestion Python et rejeu](05_ingestion-python-et-rejeu.md)
