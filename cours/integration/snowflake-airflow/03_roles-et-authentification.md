# 03 · Provisionner Snowflake et connecter un service

**Objectif.** Distinguer identité, rôle et propriété des objets, puis vérifier la connexion Python du service avec un rôle limité.

## Préparer la clé et les objets

Dans le dossier de pratique, génère une paire dédiée. La clé privée sans phrase secrète sert à cet atelier local. Garde-la hors du dépôt et réserve son accès au compte qui lance les exercices.

```bash
umask 077
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out atelier_orders.p8
openssl pkey -in atelier_orders.p8 -pubout -out atelier_orders.pub
```

Dans Snowsight, un administrateur crée le rôle et l’utilisateur. Remplace la valeur entre chevrons par le corps Base64 de la clé publique, sur une ligne sans les délimiteurs PEM. Affecte `ORDERS_RUNNER` aux seuls comptes de service qui en ont besoin. [Authentification par paire de clés](https://docs.snowflake.com/en/user-guide/key-pair-auth)

```sql
USE ROLE USERADMIN;
CREATE ROLE IF NOT EXISTS ORDERS_RUNNER;
CREATE USER IF NOT EXISTS ORDERS_SVC
  TYPE = SERVICE
  DEFAULT_ROLE = 'ORDERS_RUNNER'
  DEFAULT_WAREHOUSE = 'ORDERS_LAB_WH';
ALTER USER ORDERS_SVC SET RSA_PUBLIC_KEY = '<CLE_PUBLIQUE_BASE64>';

USE ROLE SECURITYADMIN;
GRANT ROLE ORDERS_RUNNER TO USER ORDERS_SVC;
GRANT ROLE ORDERS_RUNNER TO ROLE SYSADMIN;

USE ROLE SYSADMIN;
CREATE WAREHOUSE IF NOT EXISTS ORDERS_LAB_WH
  WAREHOUSE_SIZE = XSMALL AUTO_SUSPEND = 60 AUTO_RESUME = TRUE
  INITIALLY_SUSPENDED = TRUE;
CREATE DATABASE IF NOT EXISTS ORDERS_LAB;
CREATE SCHEMA IF NOT EXISTS ORDERS_LAB.RAW;
CREATE SCHEMA IF NOT EXISTS ORDERS_LAB.STAGING;
CREATE SCHEMA IF NOT EXISTS ORDERS_LAB.INTERMEDIATE;
CREATE SCHEMA IF NOT EXISTS ORDERS_LAB.MARTS;
CREATE SCHEMA IF NOT EXISTS ORDERS_LAB.PRIVATE;
CREATE TABLE IF NOT EXISTS ORDERS_LAB.PRIVATE.ACCESS_PROBE (probe_id NUMBER);

GRANT USAGE ON WAREHOUSE ORDERS_LAB_WH TO ROLE ORDERS_RUNNER;
GRANT USAGE ON DATABASE ORDERS_LAB TO ROLE ORDERS_RUNNER;
GRANT USAGE ON SCHEMA ORDERS_LAB.RAW TO ROLE ORDERS_RUNNER;
GRANT USAGE ON SCHEMA ORDERS_LAB.MARTS TO ROLE ORDERS_RUNNER;
```

`SYSADMIN` possède les objets de cet atelier et applique les scripts SQL d’installation. Le rôle du service reçoit les privilèges d’exécution au fur et à mesure. Vérifie que le warehouse porte les réglages attendus si les objets existaient déjà.

## Ouvrir la connexion Python

Active l’environnement virtuel du chapitre 01 et installe le connecteur. Dans un fichier local `snowflake.env`, crée les deux entrées suivantes et remplace l’identifiant du compte. Le fichier contient le chemin vers la clé privée.

```bash
python -m pip install snowflake-connector-python
```

```dotenv
SF_ACCOUNT=organisation-compte
SF_KEY_FILE=atelier_orders.p8
```

Depuis la racine du dossier de pratique, charge les variables dans le terminal. Répète cette commande pour chaque nouveau terminal.

```bash
set -a
. ./snowflake.env
set +a
```

Crée `connection.py`.

```python
import os
from pathlib import Path

import snowflake.connector


def connect():
    return snowflake.connector.connect(
        account=os.environ["SF_ACCOUNT"],
        user="ORDERS_SVC",
        role="ORDERS_RUNNER",
        warehouse="ORDERS_LAB_WH",
        database="ORDERS_LAB",
        schema="RAW",
        authenticator="SNOWFLAKE_JWT",
        private_key_file=str(Path(os.environ["SF_KEY_FILE"]).resolve()),
    )


if __name__ == "__main__":
    with connect() as connection, connection.cursor() as cursor:
        cursor.execute("USE SECONDARY ROLES NONE")
        print(cursor.execute(
            "SELECT CURRENT_USER(), CURRENT_ROLE(), CURRENT_WAREHOUSE(), "
            "CURRENT_DATABASE(), CURRENT_SCHEMA()"
        ).fetchone())
```

## Exercice · vérifier le périmètre

Lance `python connection.py`. Avec la même identité, essaie ensuite `SELECT * FROM ORDERS_LAB.PRIVATE.ACCESS_PROBE`. Vérifie d’abord que l’objet existe sous le rôle qui l’a créé.

**Corrigé.** La connexion affiche `ORDERS_SVC`, `ORDERS_RUNNER`, `ORDERS_LAB_WH`, `ORDERS_LAB`, `RAW`. La lecture de la table témoin doit être refusée. `SYSADMIN` hérite de `ORDERS_RUNNER` et garde ses droits propres. `ORDERS_RUNNER` reçoit seulement ses droits et ceux de ses éventuels rôles enfants. Une erreur JWT invite à vérifier l’identifiant du compte, la paire de clés et l’heure du client. [Connecteur Python Snowflake](https://docs.snowflake.com/en/developer-guide/python-connector/python-connector-connect)

[Précédent](02_architecture-snowflake.md) · [Plan](00_plan.md) · [Suite · Charger RAW](04_raw-stage-et-copy.md)
