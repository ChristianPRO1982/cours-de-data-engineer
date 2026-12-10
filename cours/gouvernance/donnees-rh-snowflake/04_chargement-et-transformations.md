# 04 · Charger et transformer les CSV

**Objectif.** Charger les deux fichiers avec le rôle technique, contrôler le rejeu et publier des tables dont le grain est explicite.

## Installer le format et les tables

```sql
USE ROLE SYSADMIN;
USE WAREHOUSE HR_LAB_WH;
USE SCHEMA HR_LAB.RAW;
CREATE FILE FORMAT IF NOT EXISTS HR_CSV
  TYPE = CSV SKIP_HEADER = 1 EMPTY_FIELD_AS_NULL = TRUE;
CREATE STAGE IF NOT EXISTS LANDING;
CREATE TABLE IF NOT EXISTS EMPLOYEES (
  employee_id VARCHAR, site_code VARCHAR, display_name VARCHAR, email VARCHAR,
  end_date DATE, source_file VARCHAR, scanned_at TIMESTAMP_LTZ
) DATA_RETENTION_TIME_IN_DAYS = 1;
CREATE TABLE IF NOT EXISTS SHIFTS (
  shift_id VARCHAR, employee_id VARCHAR, shift_date DATE,
  hours_worked NUMBER(6, 2), source_file VARCHAR, scanned_at TIMESTAMP_LTZ
) DATA_RETENTION_TIME_IN_DAYS = 1;

GRANT READ ON STAGE LANDING TO ROLE HR_PIPELINE;
GRANT WRITE ON STAGE LANDING TO ROLE HR_PIPELINE;
GRANT USAGE ON FILE FORMAT HR_CSV TO ROLE HR_PIPELINE;
GRANT INSERT, SELECT ON TABLE EMPLOYEES TO ROLE HR_PIPELINE;
GRANT INSERT, SELECT ON TABLE SHIFTS TO ROLE HR_PIPELINE;
```

## Charger et vérifier

Dans le dossier des CSV, utilisez Snowflake CLI avec votre connexion nommée `atelier_rh`. Adaptez son nom si nécessaire. Sous `HR_PIPELINE`, la commande transfère les fichiers dans le stage interne.

```bash
snow sql -c atelier_rh --role HR_PIPELINE \
  -q "PUT 'file://$PWD/employees.csv' @HR_LAB.RAW.LANDING AUTO_COMPRESS=FALSE OVERWRITE=FALSE"
snow sql -c atelier_rh --role HR_PIPELINE \
  -q "PUT 'file://$PWD/shifts.csv' @HR_LAB.RAW.LANDING AUTO_COMPRESS=FALSE OVERWRITE=FALSE"
```

Dans Snowsight, chargez les deux fichiers et relevez leurs compteurs avant de refaire les deux `COPY`. Retirez ensuite les fichiers du stage après contrôle. Les fichiers locaux restent disponibles dans le dossier de pratique.

```sql
USE ROLE HR_PIPELINE;
USE SECONDARY ROLES NONE;
USE WAREHOUSE HR_LAB_WH;
USE SCHEMA HR_LAB.RAW;

COPY INTO EMPLOYEES
FROM (SELECT $1, $2, $3, $4, $5, METADATA$FILENAME, METADATA$START_SCAN_TIME FROM @LANDING)
FILES = ('employees.csv') FILE_FORMAT = (FORMAT_NAME = 'HR_CSV') ON_ERROR = ABORT_STATEMENT;

COPY INTO SHIFTS
FROM (SELECT $1, $2, $3, $4, METADATA$FILENAME, METADATA$START_SCAN_TIME FROM @LANDING)
FILES = ('shifts.csv') FILE_FORMAT = (FORMAT_NAME = 'HR_CSV') ON_ERROR = ABORT_STATEMENT;

SELECT COUNT(*) AS employees FROM EMPLOYEES;
SELECT COUNT(*) AS shifts FROM SHIFTS;
-- Après le rejeu et la vérification des compteurs.
REMOVE @LANDING PATTERN = '.*(employees|shifts)[.]csv';
LIST @LANDING;
```

## Préparer puis publier

Sous `SYSADMIN`, créez deux vues de préparation et deux tables de sortie. La procédure actualise le contenu des tables en gardant leurs identités, privilèges et politiques. La transaction publie les deux résultats ensemble. Exécutez la procédure hors chargement et hors purge.

```sql
USE ROLE SYSADMIN;
USE WAREHOUSE HR_LAB_WH;

CREATE OR REPLACE VIEW HR_LAB.STAGING.STG_EMPLOYEES AS
SELECT employee_id, UPPER(TRIM(site_code)) AS site_code, TRIM(display_name) AS display_name,
       LOWER(TRIM(email)) AS email, end_date
FROM HR_LAB.RAW.EMPLOYEES;
CREATE OR REPLACE VIEW HR_LAB.STAGING.STG_SHIFTS AS
SELECT shift_id, employee_id, shift_date, hours_worked
FROM HR_LAB.RAW.SHIFTS;

CREATE TABLE IF NOT EXISTS HR_LAB.MARTS.DIM_EMPLOYEE (
  employee_id VARCHAR, site_code VARCHAR, display_name VARCHAR, email VARCHAR, end_date DATE
) DATA_RETENTION_TIME_IN_DAYS = 1;
CREATE TABLE IF NOT EXISTS HR_LAB.MARTS.EMPLOYEE_MONTHLY (
  employee_id VARCHAR, shift_month DATE, shift_count NUMBER, hours_worked NUMBER(12, 2)
) DATA_RETENTION_TIME_IN_DAYS = 1;

CREATE OR REPLACE PROCEDURE HR_LAB.OPS.REFRESH_HR()
RETURNS VARCHAR LANGUAGE SQL EXECUTE AS OWNER
AS
$$
BEGIN
  BEGIN TRANSACTION;
  DELETE FROM HR_LAB.MARTS.DIM_EMPLOYEE;
  INSERT INTO HR_LAB.MARTS.DIM_EMPLOYEE
    SELECT employee_id, site_code, display_name, email, end_date
    FROM HR_LAB.STAGING.STG_EMPLOYEES;

  DELETE FROM HR_LAB.MARTS.EMPLOYEE_MONTHLY;
  INSERT INTO HR_LAB.MARTS.EMPLOYEE_MONTHLY
    SELECT e.employee_id, DATE_TRUNC('MONTH', s.shift_date), COUNT(*), SUM(s.hours_worked)
    FROM HR_LAB.STAGING.STG_SHIFTS s
    JOIN HR_LAB.STAGING.STG_EMPLOYEES e ON e.employee_id = s.employee_id
    GROUP BY e.employee_id, DATE_TRUNC('MONTH', s.shift_date);
  COMMIT;
  RETURN 'RH publié';
EXCEPTION
  WHEN OTHER THEN
    ROLLBACK;
    RAISE;
END;
$$;
GRANT USAGE ON PROCEDURE HR_LAB.OPS.REFRESH_HR() TO ROLE HR_PIPELINE;
CALL HR_LAB.OPS.REFRESH_HR();
```

## Exercice corrigé · rapprocher les grains

Vérifiez les volumes bruts et publiés. Le premier chargement produit trois salariés et trois services. Le rejeu des mêmes fichiers conserve ces volumes. La dimension contient trois lignes et l’agrégat trois couples salarié/mois, totalisant 21 heures. Un salarié sans service reste dans la dimension et n’apparaît pas dans l’agrégat des services.

[Précédent](03_inventaire-donnees-personnelles.md) · [Plan](00_plan.md) · [Suite · Catalogue](05_catalogue-et-tags.md)
