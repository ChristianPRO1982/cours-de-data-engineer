# 08 · Contrôler et automatiser les traitements

**Objectif.** Journaliser les mesures de qualité et prouver qu’un défaut de données bloque la publication automatisée.

## Installer le contrôle

Sous `SYSADMIN`, créez un journal et une procédure de contrôle. Le journal conserve les compteurs avant que la procédure signale l’échec éventuel. Exécutez ce graphe hors chargement et hors purge, pour travailler sur les mêmes données entre le contrôle et la publication.

```sql
USE ROLE SYSADMIN;
USE WAREHOUSE HR_LAB_WH;
CREATE TABLE IF NOT EXISTS HR_LAB.OPS.QUALITY_LOG (
  checked_at TIMESTAMP_LTZ, employees NUMBER, shifts NUMBER,
  bad_employee_keys NUMBER, bad_shift_keys NUMBER, bad_shifts NUMBER
);

CREATE OR REPLACE PROCEDURE HR_LAB.OPS.CHECK_RH()
RETURNS VARCHAR LANGUAGE SQL EXECUTE AS OWNER
AS
$$
DECLARE
  employees NUMBER;
  shifts NUMBER;
  bad_employee_keys NUMBER;
  bad_shift_keys NUMBER;
  bad_shifts NUMBER;
  quality_failure EXCEPTION (-20002, 'Contrôles RH en échec');
BEGIN
  SELECT COUNT(*) INTO :employees FROM HR_LAB.RAW.EMPLOYEES;
  SELECT COUNT(*) INTO :shifts FROM HR_LAB.RAW.SHIFTS;
  SELECT COUNT(*) INTO :bad_employee_keys FROM (
    SELECT employee_id FROM HR_LAB.RAW.EMPLOYEES
    GROUP BY employee_id HAVING COUNT(*) > 1 OR employee_id IS NULL
  );
  SELECT COUNT(*) INTO :bad_shift_keys FROM (
    SELECT shift_id FROM HR_LAB.RAW.SHIFTS
    GROUP BY shift_id HAVING COUNT(*) > 1 OR shift_id IS NULL
  );
  SELECT COUNT(*) INTO :bad_shifts FROM HR_LAB.RAW.SHIFTS s
  WHERE s.hours_worked IS NULL OR s.hours_worked < 0 OR s.shift_date IS NULL
     OR NOT EXISTS (
       SELECT 1 FROM HR_LAB.RAW.EMPLOYEES e WHERE e.employee_id = s.employee_id
     );

  BEGIN TRANSACTION;
  INSERT INTO HR_LAB.OPS.QUALITY_LOG
    SELECT CURRENT_TIMESTAMP(), :employees, :shifts,
           :bad_employee_keys, :bad_shift_keys, :bad_shifts;
  COMMIT;

  IF (bad_employee_keys > 0 OR bad_shift_keys > 0 OR bad_shifts > 0) THEN
    RAISE quality_failure;
  END IF;
  RETURN 'Contrôles RH réussis';
END;
$$;

GRANT USAGE ON PROCEDURE HR_LAB.OPS.CHECK_RH() TO ROLE HR_PIPELINE;
GRANT SELECT ON TABLE HR_LAB.OPS.QUALITY_LOG TO ROLE HR_PIPELINE;
```

## Monter le graphe

Un administrateur disposant du privilège d’attribution autorise `HR_PIPELINE` à exécuter les tâches qu’il possède. Sous ce rôle, installez une tâche racine et sa dépendante. La racine sans horaire est lancée à la demande. Réactivez l’enfant avant le premier déclenchement. [Tâches Snowflake](https://docs.snowflake.com/en/sql-reference/sql/create-task) · [Déclenchement manuel](https://docs.snowflake.com/en/sql-reference/sql/execute-task)

```sql
USE ROLE ACCOUNTADMIN;
GRANT EXECUTE TASK ON ACCOUNT TO ROLE HR_PIPELINE;

USE ROLE HR_PIPELINE;
USE WAREHOUSE HR_LAB_WH;
USE SCHEMA HR_LAB.OPS;
CREATE TASK IF NOT EXISTS QUALITY_GATE
  WAREHOUSE = HR_LAB_WH AS CALL HR_LAB.OPS.CHECK_RH();
CREATE TASK IF NOT EXISTS REFRESH_MARTS
  WAREHOUSE = HR_LAB_WH AFTER HR_LAB.OPS.QUALITY_GATE
  AS CALL HR_LAB.OPS.REFRESH_HR();
ALTER TASK REFRESH_MARTS RESUME;
EXECUTE TASK QUALITY_GATE;
```

Inspectez le journal et l’historique. Attendez la fin de chaque exécution avant le prochain test.

```sql
SELECT * FROM HR_LAB.OPS.QUALITY_LOG ORDER BY checked_at DESC;
SELECT name, state, query_id, error_message, scheduled_time
FROM TABLE(HR_LAB.INFORMATION_SCHEMA.TASK_HISTORY(
  SCHEDULED_TIME_RANGE_START => DATEADD('hour', -1, CURRENT_TIMESTAMP())
))
WHERE database_name = 'HR_LAB' AND schema_name = 'OPS'
ORDER BY scheduled_time DESC;
```

## Exercice corrigé · provoquer et lever le blocage

Sous `SYSADMIN`, exécutez `UPDATE HR_LAB.RAW.SHIFTS SET hours_worked = -8 WHERE shift_id = 'S01';`. Sous `HR_PIPELINE`, relancez `EXECUTE TASK HR_LAB.OPS.QUALITY_GATE;`. Vérifiez que le journal compte un service invalide, que la racine échoue et que la tâche de publication ne s’exécute pas pour ce run. La publication précédente contient toujours 8 heures pour `E01`. Rétablissez 8 dans RAW et relancez le graphe. Les compteurs d’erreur reviennent à zéro. Après la purge, le total publié est de 15 heures.

[Précédent](07_conservation-et-purge.md) · [Plan](00_plan.md) · [Suite · Auditer et compléter le registre](09_audit-et-registre.md)
