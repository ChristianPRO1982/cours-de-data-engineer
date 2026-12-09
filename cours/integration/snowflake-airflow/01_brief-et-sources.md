# 01 — Comprendre le brief et auditer les données TLC

**Objectif.** Décrire ce qu'une ligne représente, mesurer le volume réel et identifier les limites des données avant leur ingestion.

## Du besoin aux indicateurs

Hudson Cab Partners veut savoir où positionner ses taxis et quels créneaux rapportent le plus par trajet. Le pipeline compte les prises en charge observées. Sa mesure de demande repose sur les trajets enregistrés par la TLC, et les chiffres couvrent les taxis jaunes du jeu public. Pour isoler les 180 véhicules de l'entreprise ou mesurer les demandes insatisfaites, il faudrait des données complémentaires.

| Source | Grain | Format | Fréquence dans le projet |
|---|---|---|---|
| Yellow Taxi Trip Records | Une ligne source pour un trajet déclaré | Parquet | Un fichier mensuel |
| Taxi Zone Lookup | Une ligne par identifiant de zone | CSV | Un référentiel chargé une fois pour le TP |
| Dictionnaire TLC | Une définition par champ ou code | PDF | À associer à la version des fichiers |

Parquet stocke les données par colonne et embarque des types. Lire les dates et les distances suffit pour un premier audit de cohérence. Le CSV est textuel et son en-tête sert de contrat pour les noms du référentiel. [Publication des données TLC](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)

## TP — auditer janvier avec DuckDB

```bash
if [ ! -f parquet/yellow_tripdata_2025-01.parquet ]; then
  curl -fL 'https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet' \
    -o parquet/yellow_tripdata_2025-01.parquet
fi
wc -c < parquet/yellow_tripdata_2025-01.parquet
sha256sum parquet/yellow_tripdata_2025-01.parquet
cd parquet
docker compose run --rm duckdb
```

Sous macOS, `shasum -a 256` est une alternative à `sha256sum`. Dans DuckDB, exécute les requêtes suivantes.

```sql
CREATE VIEW trips AS
SELECT * FROM read_parquet('yellow_tripdata_2025-01.parquet');

DESCRIBE trips;
SELECT COUNT(*) AS nb_rows FROM trips;

SELECT
    MIN(tpep_pickup_datetime) AS first_pickup,
    MAX(tpep_pickup_datetime) AS last_pickup,
    COUNT(*) FILTER (
        WHERE tpep_pickup_datetime < TIMESTAMP '2025-01-01'
           OR tpep_pickup_datetime >= TIMESTAMP '2025-02-01'
    ) AS pickups_outside_month,
    COUNT(*) FILTER (WHERE trip_distance IS NULL) AS null_distance,
    COUNT(*) FILTER (WHERE trip_distance <= 0) AS non_positive_distance,
    COUNT(*) FILTER (WHERE total_amount < 0) AS negative_totals
FROM trips;

SELECT payment_type, COUNT(*) AS nb_rows
FROM trips
GROUP BY payment_type
ORDER BY payment_type;
```

L'audit du projet rapporte 3 475 226 lignes, 20 colonnes et 59 158 238 octets (environ 56,4 Mio). Il relève 22 prises en charge hors janvier pour le fichier audité. Le nom du fichier indique la période déclarée. L'horodatage indique la période de l'événement. Les deux valeurs sont nécessaires aux contrôles. Pour sortir de DuckDB, saisis `.quit`. [Audit du projet](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/parquet/audit_results.md)

## Construire la fiche source

Consigne l'URL, la date de récupération, le poids, le nombre de lignes, le SHA-256 si mesuré, le format, la fréquence et le grain. Relève les types et la signification des codes dans le dictionnaire. Indique les unités (USD, miles, heure locale pour l'analyse) et les colonnes indispensables comme `PULocationID`, `DOLocationID`, `payment_type` et `total_amount`. Décris les anomalies observées et précise que la TLC ne livre pas d'identifiant unique de trajet dans ce contrat. [Dictionnaire TLC](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) · [Fiche source du projet](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/docs/fiche_trajets.md)

**Exercice.** Deux fichiers portent le même nom et le même nombre de lignes. Quelle mesure permet de vérifier rapidement qu'ils contiennent les mêmes octets ? Quand utiliser le mois du fichier et quand utiliser le timestamp de départ ?

**Corrigé.** Comparer leur SHA-256. Le mois du fichier sélectionne le lot à charger, contrôler et rejouer. Le timestamp de départ permet de mesurer l'activité par jour et par heure et de repérer les événements hors période.

[Suite — Architecture Snowflake](02_architecture-snowflake.md)
