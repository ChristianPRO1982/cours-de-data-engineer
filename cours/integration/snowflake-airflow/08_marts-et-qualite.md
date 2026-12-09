# 08 — Construire les marts et mettre la qualité sous contrôle

**Objectif.** Expliquer le grain des marts, contrôler trois propriétés du pipeline et démontrer le comportement d'un run en échec.

## Le schéma en étoile

`FCT_TRIPS` contient une ligne par trajet retenu après déduplication. Les dimensions décrivent la date, la zone, le fournisseur, le tarif et le paiement. La dimension zone joue deux rôles dans les analyses. Joins-la sur `pickup_zone_key` pour la prise en charge ou sur `dropoff_zone_key` pour la dépose. Le grain d'une dimension dicte le nombre de lignes jointes. Si la clé de dimension est dupliquée, une seule ligne de fait peut être comptée plusieurs fois.

| Objet | Grain | Usage |
|---|---|---|
| `FCT_TRIPS` | Un trajet retenu | Requête détaillée avec compte, distances, durées et montants |
| `MART_DAILY_REVENUE` | Jour × mode de paiement | Suivre les volumes et les montants quotidiens |
| `MART_ZONE_HOURLY_DEMAND` | Zone de départ × heure × semaine ou week-end | Comparer les créneaux |
| `MART_DATA_QUALITY` | Fichier × statut de qualité | Expliquer les lignes signalées avant déduplication |

Une table agrégée ne contient que les axes de son grain. Pour croiser heure, zone et paiement, reviens au fait. Dans Snowflake, les contraintes d'unicité sur les tables standard sont en général déclaratives. Ici, l'unicité qui intéresse le pipeline est vérifiée par SQL. [Modélisation dimensionnelle du support](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/cours_SnowFlake/Cours/page4_modelisation.md) · [Contraintes Snowflake](https://docs.snowflake.com/en/sql-reference/constraints-overview)

## Les trois contrôles bloquants

| Contrôle | Condition de réussite | Quand il s'exécute |
|---|---|---|
| `raw_mois_charge.sql` | Au moins une ligne de RAW correspond au fichier attendu | Avant les transformations |
| `rejection_rate.sql` | Taux du lot inférieur ou égal à 10 % par défaut | Après `FLAGGED`, avant l'enrichissement et le mart qualité |
| `trips_no_duplicates.sql` | `COUNT(*) = COUNT(DISTINCT trip_sk)` pour le mois | Après l'écriture du fait, avant les marts d'analyse qui en dépendent |

`SQLCheckOperator` traite le booléen SQL retourné en première ligne comme un contrôle d'exécution. Le contrôle de doublons passe aussi pour un lot vide. Comme exercice d'amélioration, écris une vérification de cardinalité positive pour le fait. Le contrôle de présence RAW, lui, prouve seulement que le fichier a fourni des lignes. Le comptage précis de l'étape 04 vérifie une autre propriété. [Contrôles SQL du projet](https://github.com/ChristianPRO1982/DE14-snowFlow/tree/main/airflow/include/sql/controles) · [Opérateurs SQL Airflow](https://airflow.apache.org/docs/apache-airflow-providers-common-sql/stable/operators.html)

## TP — rapprocher rejets et mart qualité

La comparaison doit conserver les motifs présents dans une seule des sources. Le grain choisi ici est fichier × motif.

```sql
WITH flagged AS (
    SELECT source_file, rejection_reason AS status, COUNT(*) AS direct_rows
    FROM NYC_TAXI.INTERMEDIATE.INT_TRIPS__FLAGGED
    WHERE rejection_reason IS NOT NULL
    GROUP BY source_file, rejection_reason
),
mart AS (
    SELECT source_file, status, nb_rows AS mart_rows
    FROM NYC_TAXI.MARTS.MART_DATA_QUALITY
    WHERE status <> 'valid'
)
SELECT COALESCE(f.source_file, m.source_file) AS source_file,
       COALESCE(f.status, m.status) AS status,
       f.direct_rows,
       m.mart_rows,
       COALESCE(f.direct_rows, 0) - COALESCE(m.mart_rows, 0) AS difference
FROM flagged f
FULL OUTER JOIN mart m
    ON f.source_file = m.source_file AND f.status = m.status
ORDER BY 1, 2;
```

Dans le rendu, toutes les différences valent zéro. Les taux rapportés sont d'environ 6,443 % en janvier, 7,611 % en février et 7,708 % en mars. Le total de `FCT_TRIPS` est 10 382 378. L'écart entre RAW et FCT comprend aussi les doublons éliminés après le filtrage.

## TP — provoquer un refus, rétablir et refaire la preuve

1. Dans l'Astro local de TP, relève le nombre de lignes et de clés de chaque mois dans `FCT_TRIPS`.
2. Dans le DAG de TP, baisse temporairement `max_rejection_pct` à 0. Attends que la définition rechargée soit visible. Dans le run planifié de février, sélectionne le contrôle de rejet et ses tâches aval, puis réinitialise ces tâches.
3. Vérifie que le SQL de la nouvelle tentative a bien rendu le seuil 0, que le contrôle rend faux et que l'enrichissement et les marts dépendants ne s'exécutent pas pour cette tentative. Les tables déjà publiées lors d'un run antérieur restent consultables.
4. Restaure le seuil de 10 et réinitialise le même ensemble de tâches. Contrôle les volumes et l'unicité après succès.
5. Pour tester tout le chemin, rejoue l'ensemble du run de février et compare aussi les comptages RAW et les autres mois.

```sql
SELECT source_file_month,
       COUNT(*) AS nb_rows,
       COUNT(DISTINCT trip_sk) AS nb_distinct_trips
FROM NYC_TAXI.MARTS.FCT_TRIPS
GROUP BY source_file_month
ORDER BY source_file_month;
```

| Mois | Lignes RAW rapportées | Trajets FCT rapportés |
|---|---:|---:|
| Janvier | 3 475 226 | 3 251 337 |
| Février | 3 577 543 | 3 305 246 |
| Mars | 4 145 257 | 3 825 795 |
| Total | 11 198 026 | 10 382 378 |

**Exercice.** Écris un booléen qui refuse un mois vide ou contenant une répétition de clé.

**Corrigé.** Pour le mois filtré, utilise `COUNT(*) > 0 AND COUNT(*) = COUNT(DISTINCT trip_sk)`. L'égalité détecte aussi les clés `NULL` car `COUNT(DISTINCT trip_sk)` les ignore.

[Compte rendu des contrôles](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/rendu/jour4.md) · [Preuve du contrôle en échec](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/docs/screenshots/03_airflow_failed_quality_control.png) · [Suite — Analyse métier en SQL](09_analyse-metier-sql.md)
