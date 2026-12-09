# 06 — Orchestrer le chargement mensuel dans Airflow

**Objectif.** Démarrer le projet Astro, tester la connexion de service et associer chaque exécution à son fichier.

## TP — préparer la connexion et démarrer

Vérifie que Docker fonctionne avec `docker info` et qu'Astro répond avec `astro version`. Le projet local existe déjà dans `airflow/`. Ses dépendances et son image sont définies par [`requirements.txt`](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/airflow/requirements.txt) et le [Dockerfile](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/airflow/Dockerfile).

```bash
cd airflow
umask 077
cp -n .env.example .env
```

Renseigne ton compte et ta clé de TP dans `.env`, en suivant le modèle du projet. La variable `AIRFLOW_CONN_SNOWFLAKE_NYC_TAXI` contient une connexion JSON. Le champ `private_key_content` reçoit le PEM de la clé privée, avec des retours de ligne échappés dans le JSON. `private_key_file` serait une autre option si le fichier était accessible dans le conteneur. Le processus qui exécute le DAG a besoin de la connexion. La clé reste hors Git, de l'image et des captures. [Modèle de connexion](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/airflow/.env.example) · [Guide Astro du support](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/cours_Airflow/06-Airflow3-Astro/01-airflow3-astro-snowflake.md)

```bash
git check-ignore .env
astro dev start
```

Déclenche `test_snowflake_connection` dans l'interface et lis les logs de `check_connection`. Attends `AIRFLOW_SVC`, `TRANSFORMER` et `NYC_TAXI_WH`. Le schéma peut venir du `DEFAULT_NAMESPACE` de l'utilisateur si la connexion ne le spécifie pas. Si la connexion par variable d'environnement est absente de la liste de l'interface, le DAG de test permet de vérifier qu'elle est bien résolue à l'exécution. Après modification de la configuration locale, redémarre avec `astro dev restart`. [DAG de test du projet](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/airflow/dags/test_snowflake_connection.py) · [Connexions par variable d'environnement](https://airflow.apache.org/docs/apache-airflow/stable/howto/connection.html)

## Lire le calendrier avant de lancer

Un DAG décrit les tâches et leurs dépendances. Un run est une exécution pour une période. Le projet utilise `schedule="@monthly"`, `catchup=True`, une date de début au 1er janvier 2025, une date de fin au 1er mars 2025 et `max_active_runs=1`. Une période logique mensuelle est indépendante de la date à laquelle tu ouvres l'interface.

Pour suivre la sémantique du TP avec des intervalles mensuels complets, ajoute ce paramètre à la configuration locale `.env` avant le démarrage ou redémarre ensuite. Airflow 3 peut résoudre une planification cron en déclenchement ponctuel par défaut selon sa configuration. [Calendriers Airflow](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/timetable.html)

```dotenv
AIRFLOW__SCHEDULER__CREATE_CRON_DATA_INTERVALS=True
```

| Début logique, UTC | Fin d'intervalle, UTC | Fichier TLC |
|---|---|---|
| 2025-01-01 | 2025-02-01 | `yellow_tripdata_2025-01.parquet` |
| 2025-02-01 | 2025-03-01 | `yellow_tripdata_2025-02.parquet` |
| 2025-03-01 | 2025-04-01 | `yellow_tripdata_2025-03.parquet` |

Le nom est dérivé de `data_interval_start`. Dans ces runs planifiés, la date logique et les expressions SQL `{{ ds }}` correspondent au même début de mois. La disponibilité réelle du fichier dépend de sa publication. Le `HEAD` du DAG vérifie sa présence avant le téléchargement. Pour un pipeline courant, la publication tardive appelle une stratégie d'attente et de retry. Le DAG du dépôt ne fixe pas de politique de retries pour les tâches réseau. Le brief demande de prévoir des relances automatiques. Dans ton adaptation du DAG, tu peux donner aux tâches réseau `retries=2` et un `retry_delay` explicite via leur décorateur. Les contrôles de qualité gardent `retries=0`.

## TP — lancer les runs du projet

Le DAG de référence contient déjà les transformations. Charge d'abord les zones (étape 04 ou 05). Active ensuite `nyc_taxi_monthly`. Suis chaque run planifié dans l'interface. Pour chaque mois, identifie le fichier dans `build_file_name`, la présence HTTP dans `check_file_exists` et les résultats Snowflake dans les tâches suivantes. Si une transformation échoue, poursuis avec les étapes 07 et 08 avant de rejouer.

```text
build_file_name → check_file_exists → download_and_put → copy_into_raw
                                                               ↓
                                                    check_raw_month_loaded
```

Le nom du fichier et l'URL transitent entre petites tâches par XCom. Le fichier Parquet passe par le disque temporaire de la tâche qui fait `PUT`, puis par le stage. La tâche de copie récupère le fichier depuis le stage. `max_active_runs=1` sérialise les runs de ce DAG pour limiter les écritures concurrentes sur les mêmes objets.

**Exercice.** Le 9 décembre, tu veux rejouer février. Faut-il déclencher un run à la date du jour ou réinitialiser les tâches du run de février ?

**Corrigé.** Utiliser le run planifié dont l'intervalle commence le 1er février. Dans sa vue, sélectionner les tâches à remettre en attente et inclure leurs dépendants à recalculer. Vérifier la période et le rendu du SQL avant de valider. Un déclenchement manuel à la date courante peut viser un autre mois.

[Code du DAG](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/airflow/dags/nyc_taxi_monthly.py) · [Compte rendu du jour 3](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/rendu/jour3.md) · [Suite — Transformations Snowflake](07_transformations-snowflake.md)
