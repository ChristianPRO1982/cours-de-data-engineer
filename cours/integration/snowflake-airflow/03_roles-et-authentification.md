# 03 — Provisionner Snowflake et connecter un utilisateur de service

**Objectif.** Créer les objets d'infrastructure, comprendre leurs propriétaires et prouver qu'un programme peut se connecter avec des droits limités.

## Rôles, privilèges et propriété

Un utilisateur s'authentifie. Son rôle actif apporte des privilèges. Le propriétaire d'un objet peut l'administrer. Accorder `TRANSFORMER` à `SYSADMIN` donne à `SYSADMIN` les droits du rôle enfant. Le compte de service hérite des droits du rôle `TRANSFORMER` après le `GRANT ROLE`.

| Objet | Rôle du projet | Droits d'exécution |
|---|---|---|
| Warehouse `NYC_TAXI_WH` | `SYSADMIN` le crée | `USAGE` permet au rôle technique d'exécuter des requêtes. Le rendu accorde aussi `OPERATE`, qui autorise la gestion de l'état du warehouse. Les tâches SQL avec auto-resume ont besoin de `USAGE`. |
| Base `NYC_TAXI` et ses schémas | `SYSADMIN` les crée | `USAGE` sur la base et sur chaque schéma, puis droits sur les objets concernés |
| Objets de RAW | `TRANSFORMER` les crée | `CREATE TABLE`, `CREATE STAGE`, `CREATE FILE FORMAT` dans le schéma |
| Objets des trois autres couches | `TRANSFORMER` les crée | `CREATE TABLE`, `CREATE VIEW` dans chaque schéma |
| Rôle et utilisateur de service | `USERADMIN` les crée dans le script du dépôt | Le rôle est attribué à `AIRFLOW_SVC` et rattaché à `SYSADMIN` |

`CREATE TABLE` permet de créer un objet dans un schéma. Les objets préexistants doivent aussi avoir les droits d'accès nécessaires. Dans ce TP, le rôle de service possède les objets qu'il crée. Une équipe BI pourrait recevoir un rôle séparé avec `USAGE` sur le chemin et `SELECT` sur les marts nécessaires. [Support sur les privilèges](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/cours_SnowFlake/08-gestion-privileges.md) · [Contrôle d'accès Snowflake](https://docs.snowflake.com/en/user-guide/security-access-control-overview)

## TP — générer la paire de clés

Le script Python du projet charge un PEM avec `password=None`. La commande ci-dessous crée une clé privée PKCS#8 sans phrase secrète, compatible avec ce script de TP. Choisis un nouveau chemin si une paire existe déjà. En exploitation, utilise une clé chiffrée ou un gestionnaire de secrets avec un client configuré en conséquence.

```bash
umask 077
mkdir -p ~/.ssh/snowflake
openssl genrsa 2048 |
  openssl pkcs8 -topk8 -inform PEM -out ~/.ssh/snowflake/nyc_taxi.p8 -nocrypt
openssl pkey -in ~/.ssh/snowflake/nyc_taxi.p8 -pubout \
  -out ~/.ssh/snowflake/nyc_taxi.pub
```

La clé publique va dans `RSA_PUBLIC_KEY` sous forme de corps Base64 sur une ligne, sans les délimiteurs PEM. La clé privée reste sur le poste, accessible au client. [Authentification et rotation des clés Snowflake](https://docs.snowflake.com/en/user-guide/key-pair-auth)

## TP — provisionner les objets

Voici le DDL qui sépare le calcul des données. Dans le script complet, le rôle et les privilèges viennent compléter ces définitions.

```sql
USE ROLE SYSADMIN;

CREATE WAREHOUSE IF NOT EXISTS NYC_TAXI_WH
    WAREHOUSE_SIZE = 'XSMALL'
    AUTO_SUSPEND = 60
    AUTO_RESUME = TRUE
    INITIALLY_SUSPENDED = TRUE;

CREATE DATABASE IF NOT EXISTS NYC_TAXI;
CREATE SCHEMA IF NOT EXISTS NYC_TAXI.RAW;
CREATE SCHEMA IF NOT EXISTS NYC_TAXI.STAGING;
CREATE SCHEMA IF NOT EXISTS NYC_TAXI.INTERMEDIATE;
CREATE SCHEMA IF NOT EXISTS NYC_TAXI.MARTS;
```

Dans un worksheet de TP, exécute les sections du script d'infrastructure avec les rôles indiqués. Remplace la valeur publique du corrigé par celle de ta paire avant de créer `AIRFLOW_SVC`. Le script utilise `CREATE ... IF NOT EXISTS`, donc un objet déjà présent garde ses réglages. Pour rattacher ta clé à un utilisateur de service du TP que tu administres déjà, applique explicitement le changement. [Script d'infrastructure](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/snowflake/01_infrastructure.sql)

```sql
USE ROLE USERADMIN;
ALTER USER AIRFLOW_SVC SET RSA_PUBLIC_KEY = '<CORPS_BASE64_DE_TA_CLE_PUBLIQUE>';
DESC USER AIRFLOW_SVC;
```

Pour une rotation avec maintien du service, associe la nouvelle clé publique au second emplacement `RSA_PUBLIC_KEY_2`, teste les clients avec leur nouvelle clé privée, puis retire l'ancienne. Le test doit toujours viser l'utilisateur et le compte de l'exercice.

```sql
USE ROLE SYSADMIN;
SHOW WAREHOUSES LIKE 'NYC_TAXI_WH';
SHOW SCHEMAS IN DATABASE NYC_TAXI;
SHOW GRANTS TO ROLE TRANSFORMER;
SHOW GRANTS OF ROLE TRANSFORMER;
```

Vérifie XS, `AUTO_SUSPEND = 60` et `AUTO_RESUME = TRUE`. Si le warehouse de TP existe avec d'autres réglages, un `ALTER WAREHOUSE` explicite permet de les aligner.

## TP — prouver la connexion Python

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r ingestion/requirements.txt

export SNOWFLAKE_ACCOUNT='ORGANISATION-COMPTE'
export SNOWFLAKE_USER='AIRFLOW_SVC'
export SNOWFLAKE_ROLE='TRANSFORMER'
export SNOWFLAKE_WAREHOUSE='NYC_TAXI_WH'
export SNOWFLAKE_DATABASE='NYC_TAXI'
export SNOWFLAKE_SCHEMA='RAW'
export SNOWFLAKE_PRIVATE_KEY_PATH="$HOME/.ssh/snowflake/nyc_taxi.p8"

python - <<'PY'
from ingestion.load_month import create_snowflake_connection

with create_snowflake_connection() as connection, connection.cursor() as cursor:
    print(cursor.execute(
        "SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE(), "
        "CURRENT_DATABASE(), CURRENT_SCHEMA()"
    ).fetchone())
PY
```

Attendu dans l'ordre. `AIRFLOW_SVC`, `TRANSFORMER`, `NYC_TAXI_WH`, `NYC_TAXI`, `RAW`. Si le client retourne une erreur JWT, vérifie le couple compte/utilisateur, la correspondance des clés et l'heure système. Une erreur de privilèges appelle une vérification du rôle actif, des `USAGE` sur les parents et de la propriété de l'objet. Pour exécuter des DDL de TP dans Snowsight avec `TRANSFORMER`, un administrateur habilité peut accorder ce rôle à ton compte humain. La connexion Python teste séparément l'identité de service.

**Exercice.** Que change la direction du `GRANT ROLE TRANSFORMER TO ROLE SYSADMIN` ? Pourquoi `USAGE` sur le warehouse ne suffit-il pas pour lire une table ?

**Corrigé.** Le rôle parent `SYSADMIN` hérite du rôle enfant `TRANSFORMER`. La lecture exige aussi l'accès à la base, au schéma et à la table ou à la vue.

[Suite — Contrat RAW et chargement](04_raw-stage-et-copy.md)
