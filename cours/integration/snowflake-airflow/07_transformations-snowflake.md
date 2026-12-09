# 07 — Transformer les trajets dans Snowflake

**Objectif.** Suivre le SQL de la couche RAW au trajet nettoyé, puis expliquer les dépendances au niveau des tâches.

## STAGING — normaliser une fois

Après le contrôle RAW, `00_tables.sql` crée les tables alimentées par lot. Les vues STAGING renomment notamment `pulocationid` en `pickup_zone_key` et les timestamps en `pickup_at` et `dropoff_at`. Certains codes et frais absents reçoivent une valeur conventionnelle. `REGEXP_SUBSTR` extrait `2025-01` du nom de fichier et `TO_DATE` fournit `source_file_month`. Les vues gardent le nombre de lignes de RAW.

```sql
SELECT source_file, source_file_month, COUNT(*) AS nb_rows,
       MIN(pickup_at) AS first_pickup
FROM NYC_TAXI.STAGING.STG_TLC__YELLOW_TRIPS
GROUP BY source_file, source_file_month
ORDER BY source_file_month;
```

[Tables initiales](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/airflow/include/sql/00_tables.sql) · [Vue des trajets](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/airflow/include/sql/staging/stg_tlc__yellow_trips.sql)

## INTERMEDIATE — qualifier, sélectionner et dédoublonner

`INT_TRIPS__FLAGGED` calcule la durée en secondes divisée par 60 et attribue au plus un motif. Le premier `WHEN` vrai gagne. Dans l'ordre du projet, le SQL contrôle les timestamps absents, la durée non positive, la durée supérieure à 180 min, le départ en dehors du mois source, la distance hors de l'intervalle ]0, 100] miles, certains montants non valides et les zones absentes. Le seuil de rejet du lot est contrôlé après cette étape.

L'expression `trip_distance_miles <= 0` renvoie `NULL` si la distance est nulle au sens SQL. Un `CASE WHEN` exige une condition vraie. La règle en place marque une distance à zéro, et la prise en charge d'une distance SQL `NULL` demanderait un test explicite. Les règles sont des choix métier. L'ordre des règles explique pourquoi le total de chaque motif dépend aussi des autres contrôles.

`INT_TRIPS__ENRICHED` ne garde que les lignes dont `rejection_reason IS NULL`. Il applique `ROW_NUMBER()` par combinaison de fournisseur, timestamps, zones, distance, tarif et montant total, puis `QUALIFY ... = 1`. Il garde la plus ancienne date de scan selon l'ordre spécifié. En cas d'égalité sur `loaded_at`, les règles actuelles ne départagent pas les lignes. Le hash MD5 de la combinaison donne la clé technique `trip_sk`. Une combinaison identique représente un doublon selon la convention du projet.

Après déduplication, le SQL calcule le jour, l'heure, le drapeau week-end, la vitesse moyenne et le taux de pourboire pour le paiement par carte lorsque le tarif est positif. `NULLIF` protège les divisions par zéro. `source_file_month` reste disponible pour rejouer le lot et remonter au fichier.

[SQL des rejets](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/airflow/include/sql/intermediate/int_trips__flagged.sql) · [SQL d'enrichissement](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/airflow/include/sql/intermediate/int_trips__enriched.sql)

## Lire l'ordre du DAG

```text
COPY → RAW présent → 00_tables.sql
                        ├─ vue trajets → flagged → contrôle taux → enriched → faits → contrôle doublons
                        │                                 └─ mart qualité
                        ├─ vue zones → dim_zone
                        ├─ codes TLC → dim_vendor, dim_payment_type, dim_rate_code
                        └─ dim_date
```

Le mart journalier attend les faits validés, la dimension date et la dimension paiement. Le mart horaire attend les faits validés et la dimension zone. Le mart qualité lit les lignes signalées et peut être produit en parallèle des faits après le contrôle du taux. Airflow regroupe les tâches par couche. Les opérateurs Snowflake exécutent les fichiers SQL avec les variables Jinja du run et le chemin `include/sql`.

Pour explorer depuis Snowsight, utilise les requêtes `SELECT` de ce cours. Pour étudier un fichier avec `{{ ds }}` ou `{{ params.… }}`, récupère d'abord le SQL rendu dans Airflow. Pour janvier, `'{{ ds }}'::date` devient `'2025-01-01'::date`. Tu peux lire ce SQL ou exécuter sa seule partie `SELECT` dans le worksheet pour comprendre l'effet sur le lot.

## TP — expliquer la différence entre brut, validé et dédoublonné

```sql
WITH flagged AS (
    SELECT source_file_month,
           COUNT(*) AS source_rows,
           COUNT_IF(rejection_reason IS NOT NULL) AS rejected_rows,
           COUNT_IF(rejection_reason IS NULL) AS valid_before_dedup
    FROM NYC_TAXI.INTERMEDIATE.INT_TRIPS__FLAGGED
    GROUP BY source_file_month
),
enriched AS (
    SELECT source_file_month, COUNT(*) AS valid_after_dedup
    FROM NYC_TAXI.INTERMEDIATE.INT_TRIPS__ENRICHED
    GROUP BY source_file_month
)
SELECT f.*, COALESCE(e.valid_after_dedup, 0) AS valid_after_dedup,
       COALESCE(f.valid_before_dedup, 0) - COALESCE(e.valid_after_dedup, 0)
           AS removed_by_dedup
FROM flagged f
LEFT JOIN enriched e USING (source_file_month)
ORDER BY source_file_month;
```

**Exercice.** Un trajet dure 195 minutes, part le bon mois et parcourt zéro mile. Quel motif apparaît ? Pourquoi garder la ligne dans `FLAGGED` ?

**Corrigé.** `duration_too_long` est le premier motif applicable. Garder la ligne en INTERMEDIATE permet de comprendre les rejets et de calculer leur taux sur le volume d'origine.

[Suite — Marts et qualité](08_marts-et-qualite.md)
