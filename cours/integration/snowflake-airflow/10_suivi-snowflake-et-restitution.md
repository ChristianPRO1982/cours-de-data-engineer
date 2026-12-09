# 10 — Exploiter Snowflake et présenter le projet

**Objectif.** Relier un run Airflow aux chargements Snowflake, mesurer le calcul, vérifier les droits et préparer la démonstration du brief.

## TP — auditer la session et les chargements

```sql
SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE();
SHOW GRANTS TO ROLE TRANSFORMER;
SHOW GRANTS TO USER AIRFLOW_SVC;
SHOW WAREHOUSES LIKE 'NYC_TAXI_WH';

SELECT file_name, status, row_count, row_parsed,
       error_count, last_load_time
FROM TABLE(NYC_TAXI.INFORMATION_SCHEMA.COPY_HISTORY(
    TABLE_NAME => 'NYC_TAXI.RAW.YELLOW_TRIPDATA',
    START_TIME => DATEADD('day', -7, CURRENT_TIMESTAMP())
))
ORDER BY last_load_time DESC;
```

Exécute les commandes d'audit avec un rôle humain habilité à voir les droits. Pour `COPY_HISTORY` sur les chargements par lot, tu peux aussi utiliser le rôle `TRANSFORMER` qui possède la table et dispose de `USAGE` sur la base et le schéma. La fonction montre une fenêtre de 14 jours au maximum. Pour une exécution plus ancienne, utilise une vue d'historique du compte avec un rôle habilité ou une preuve conservée au moment du run. Compare le nom et les lignes du fichier avec les logs Airflow et le comptage RAW. [Fonction COPY_HISTORY](https://docs.snowflake.com/en/sql-reference/functions/copy_history)

Pour la démonstration de moindre privilège, fais le test avec l'identité de service et vérifie son rôle actif. Une lecture de `NYC_TAXI.MARTS.FCT_TRIPS` doit réussir. Pour un test de refus sans création d'objet, demande au formateur de fournir une table de TP hors du périmètre et dont tu connais l'existence sous un rôle habilité. Sous `AIRFLOW_SVC`, la requête `SELECT * FROM <BASE_TEMOIN>.<SCHEMA_TEMOIN>.<TABLE_TEMOIN> LIMIT 1` doit être refusée. Le rendu a démontré le refus d'une création de base au niveau du compte. [Bilan des droits](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/rendu/jour5.md)

## TP — mesurer les crédits

La taille XS limite la capacité du warehouse. L'autosuspension réduit le temps de calcul facturé lorsqu'il n'y a pas d'activité. Chaque démarrage ou reprise entraîne un minimum de facturation de 60 secondes pour le calcul du warehouse, puis une facturation à la seconde. La consommation de stockage et les services cloud se suivent séparément du calcul. [Coût du calcul Snowflake](https://docs.snowflake.com/en/user-guide/cost-understanding-compute)

Avec un rôle humain autorisé à voir la consommation (`MONITOR USAGE` ou `ACCOUNTADMIN` selon les droits disponibles dans le TP), mesure un intervalle qui contient ton exécution. Le rôle du service reste dédié aux objets du pipeline.

```sql
SELECT warehouse_name,
       MIN(start_time) AS first_metered_hour,
       MAX(end_time) AS last_metered_hour_end,
       ROUND(SUM(credits_used_compute), 4) AS compute_credits,
       ROUND(SUM(credits_used_cloud_services), 4) AS cloud_services_credits,
       ROUND(SUM(credits_used), 4) AS credits_used
FROM TABLE(NYC_TAXI.INFORMATION_SCHEMA.WAREHOUSE_METERING_HISTORY(
    DATE_RANGE_START => DATEADD('day', -7, CURRENT_TIMESTAMP()),
    DATE_RANGE_END => CURRENT_TIMESTAMP(),
    WAREHOUSE_NAME => 'NYC_TAXI_WH'
))
GROUP BY warehouse_name;
```

La mesure est agrégée par heure. Précise le warehouse, le fuseau et la fenêtre utilisée pour ta capture. Si la requête ne renvoie pas le run récent, vérifie la fenêtre et les droits, puis tiens compte du délai de remontée des vues de consommation. Le rendu a relevé **0,8312 crédit** de consommation mesurée, dont 0,8130 pour le calcul et 0,0182 pour les services cloud. Tes chiffres dépendront de l'activité du warehouse. Les colonnes indiquent la consommation, avec des ajustements possibles pour les services cloud dans la facturation. [Fonction de mesure](https://docs.snowflake.com/en/sql-reference/functions/warehouse_metering_history) · [Mesure du rendu](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/docs/screenshots/06_snowflake_credits.png)

## TP — lire un profil de requête

Lance une agrégation filtrée sur février dans `FCT_TRIPS`. Ouvre son historique et son profil dans Snowsight. Identifie la lecture de table, l'agrégation et la durée. Snowflake stocke les tables en micro-partitions et utilise leurs métadonnées pour écarter des partitions lorsqu'un filtre le permet. Compare les partitions lues et totales, les octets lus et le temps d'attente. Une requête répétée peut bénéficier d'un résultat persisté. Pendant une comparaison ponctuelle, `ALTER SESSION SET USE_CACHED_RESULT = FALSE` désactive cette réutilisation pour la session. Remets-le à `TRUE` après la comparaison. [Historique et profils Snowflake](https://docs.snowflake.com/en/user-guide/ui-snowsight-activity) · [Résultats persistés Snowflake](https://docs.snowflake.com/en/user-guide/querying-persisted-results)

## Livrables et démonstration

| Preuve | Ce qu'elle permet d'expliquer |
|---|---|
| Fiche source et README reproductible | Période, structure des données, installation et choix par couche |
| SQL d'infrastructure et RAW | Taille et suspension du warehouse, droits, propriété, types et métadonnées |
| Scripts d'ingestion et projet Astro | Connexion de service, usage de paramètres et orchestration par mois |
| Trois runs et graphe Airflow | Dépendances et périodes réellement traitées |
| Rejeu comparé avant/après | Stabilité des compteurs et des clés par mois |
| Capture d'un contrôle en échec | Seuil de TP volontairement dépassé et tâches aval bloquées |
| Historique des copies, droits et crédits | Provenance, périmètre d'accès et coût observé |
| `docs/REPONSE.md` | Requête, top 10 et trois phrases métier |

Le brief prévoit une démonstration de 15 minutes et 10 minutes de questions, pour 70 % de la note. La revue de code et d'architecture compte pour 30 %. Commence par les droits et le refus hors périmètre. Montre ensuite les trois runs, le rejeu et l'échec contrôlé. Termine par une requête métier et la consommation. Chaque membre du binôme doit pouvoir expliquer le rôle du stage, la raison du partitionnement logique mensuel et l'ordre des dépendances.

Avant la remise, vérifie la liste des fichiers suivis avec `git ls-files` et la protection des fichiers locaux avec `git check-ignore airflow/.env`. Une règle d'ignorance s'applique aux fichiers non suivis. Elle ne retire pas du dépôt un secret déjà ajouté. Prépare des captures qui montrent les résultats sans le contenu des clés ou des connexions.

**Exercice de synthèse.** Que faut-il adapter pour intégrer avril ?

**Corrigé.** Vérifier que le fichier est publié et compatible avec RAW, étendre la période du DAG à un début logique en avril et la borne de la dimension calendrier à une fin exclusive en mai, puis rejouer avril et contrôler le nouveau lot. Les deux marts d'analyse reconstruisent leurs agrégats à partir des faits disponibles. Les comparaisons du premier trimestre doivent garder leur filtre de période.

[Preuves du projet](https://github.com/ChristianPRO1982/DE14-snowFlow/tree/main/docs/screenshots) · [Bilan du jour 5](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/rendu/jour5.md) · [Retour au plan](cours.md)
