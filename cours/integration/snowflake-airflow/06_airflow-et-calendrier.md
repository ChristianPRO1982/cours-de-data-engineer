# 06 · Orchestrer le chargement mensuel dans Airflow

**Objectif.** Associer un intervalle Airflow à son fichier et retrouver la trace du chargement. Le DAG commence par l’ingestion. L’étape 08 y ajoute la publication après les contrôles.

## Créer le DAG

Crée `dags/monthly_orders.py` dans le dossier de pratique. Le calendrier mensuel UTC découpe le temps en intervalles. Le mois est dérivé du début de l’intervalle pour les exécutions planifiées. Pour un déclenchement manuel, le paramètre explicite évite toute ambiguïté sur le fichier.

```python
import os

import pendulum
from airflow.sdk import dag, get_current_context, task
from airflow.timetables.interval import CronDataIntervalTimetable

from load_month import load_month


monthly_schedule = CronDataIntervalTimetable("0 0 1 * *", timezone="UTC")


@dag(
    schedule=None if os.getenv("LAB_MANUAL_RUNS") == "1" else monthly_schedule,
    start_date=pendulum.datetime(2025, 1, 1, tz="UTC"),
    catchup=False,
    max_active_runs=1,
)
def monthly_orders():
    @task
    def load():
        context = get_current_context()
        month = (context["dag_run"].conf or {}).get("month")
        if month is None:
            start = context.get("data_interval_start")
            if start is None:
                raise ValueError("Indiquez le mois à charger dans la configuration du run")
            month = start.in_timezone("UTC").format("YYYY-MM")
        print(f"Mois chargé : {month}")
        load_month(month)
        return month

    load()


monthly_orders()
```

[Calendriers Airflow](https://airflow.apache.org/docs/apache-airflow/3.1.1/authoring-and-scheduling/timetable.html)

## Démarrer l’environnement de TP

Depuis le dossier de pratique, lance la commande suivante. Docker doit pouvoir lire les fichiers du dossier, y compris la clé, depuis le compte utilisé dans le conteneur. L’installation du connecteur demande un accès à un index Python. Le montage en lecture seule permet au DAG de retrouver le code et les fichiers de l’atelier.

```bash
docker run --rm --name orders-airflow \
  --user "$(id -u):0" \
  -p 127.0.0.1:8080:8080 \
  --env-file snowflake.env \
  -e SF_KEY_FILE=/opt/airflow/atelier/atelier_orders.p8 \
  -e PYTHONPATH=/opt/airflow/atelier \
  -e LAB_MANUAL_RUNS=1 \
  -e AIRFLOW__CORE__DAGS_FOLDER=/opt/airflow/atelier/dags \
  -e AIRFLOW__CORE__LOAD_EXAMPLES=False \
  -e _PIP_ADDITIONAL_REQUIREMENTS=snowflake-connector-python \
  -v "$PWD:/opt/airflow/atelier:ro" \
  apache/airflow:3.1.1 standalone
```

Ouvre `http://localhost:8080` et utilise les identifiants de démarrage annoncés par Airflow. La variable `LAB_MANUAL_RUNS=1` désactive le calendrier automatique pour ce jeu fini. Active le DAG dans l’interface, puis déclenche les runs depuis un deuxième terminal. Attends la fin de chaque exécution avant de lancer la suivante.

```bash
docker exec orders-airflow airflow dags trigger monthly_orders --conf '{"month":"2025-01"}'
# Attendre la fin du run de janvier.
docker exec orders-airflow airflow dags trigger monthly_orders --conf '{"month":"2025-02"}'
```

Le mode `standalone` convient au TP local. La commande avec `--rm` recrée l’environnement Airflow au prochain lancement. Les objets Snowflake et les fichiers du poste restent disponibles. [Installation et dépendances Airflow dans Docker](https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/)

## Exercice · expliquer la période et le fichier

Lis les journaux de `load` et vérifie le mois et les sorties de `PUT` et `COPY`. Indique quel lot serait associé à l’intervalle UTC du 1er janvier au 1er février.

**Corrigé.** Les deux runs manuels sélectionnent `orders_2025-01.parquet` et `orders_2025-02.parquet`. Le premier mois planifié commence le 1er janvier et son traitement devient éligible à la fin de l’intervalle, le 1er février. Les runs rejouent les chargements déjà effectués, donc RAW contient toujours six lignes. Un mois valide sans fichier déclenche un échec avant le chargement.

[Précédent](05_ingestion-python-et-rejeu.md) · [Plan](00_plan.md) · [Suite · Transformer les commandes](07_transformations-snowflake.md)
