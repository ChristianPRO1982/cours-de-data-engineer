# 07 · Appliquer la conservation et vérifier la purge

**Objectif.** Supprimer les copies arrivées à échéance selon une règle explicite et comparer les états courant, historique et hors entrepôt.

Pour l’exercice, la date de référence est le **15 janvier 2025**. Un départ est échu si `DATEADD(year, 5, end_date) < jour_reference`. Un salarié actif a une date de départ NULL. La date anniversaire exacte est conservée ce jour-là.

## Exercice · vérifier avant de supprimer

Sous `SYSADMIN`, identifiez les salariés concernés, puis les services et sorties dérivées qui leur sont liés. Assurez-vous que les quatre tables attendues ont une rétention effective d’un jour et que le stage est vide. Exécutez la purge dans le même environnement d’essai, hors chargement et hors publication.

```sql
USE ROLE SYSADMIN;
USE WAREHOUSE HR_LAB_WH;
SELECT employee_id, end_date, DATEADD('year', 5, end_date) AS anniversary,
       COALESCE(anniversary < '2025-01-15'::DATE, FALSE) AS expired
FROM HR_LAB.RAW.EMPLOYEES ORDER BY employee_id;
SHOW TABLES IN DATABASE HR_LAB;
LIST @HR_LAB.RAW.LANDING;
```

## Corrigé · appliquer la règle et inspecter les copies

Le seul identifiant échu est `E03`. Il apparaît dans chacune des quatre tables. Les vues STAGING reflètent les tables RAW. Le bloc suivant crée une liste d’identifiants locale à la session et valide les quatre suppressions ensemble. Lancez le bloc complet dans la même session pour réutiliser les contrôles historiques.

```sql
CREATE OR REPLACE TEMP TABLE HR_LAB.OPS.EXPIRED_EMPLOYEES AS
SELECT employee_id FROM HR_LAB.RAW.EMPLOYEES
WHERE DATEADD('year', 5, end_date) < '2025-01-15'::DATE;

SET before_purge = CURRENT_TIMESTAMP();

EXECUTE IMMEDIATE $$
BEGIN
  BEGIN TRANSACTION;
  DELETE FROM HR_LAB.RAW.SHIFTS
    WHERE employee_id IN (SELECT employee_id FROM HR_LAB.OPS.EXPIRED_EMPLOYEES);
  DELETE FROM HR_LAB.MARTS.EMPLOYEE_MONTHLY
    WHERE employee_id IN (SELECT employee_id FROM HR_LAB.OPS.EXPIRED_EMPLOYEES);
  DELETE FROM HR_LAB.MARTS.DIM_EMPLOYEE
    WHERE employee_id IN (SELECT employee_id FROM HR_LAB.OPS.EXPIRED_EMPLOYEES);
  DELETE FROM HR_LAB.RAW.EMPLOYEES
    WHERE employee_id IN (SELECT employee_id FROM HR_LAB.OPS.EXPIRED_EMPLOYEES);
  COMMIT;
EXCEPTION
  WHEN OTHER THEN
    ROLLBACK;
    RAISE;
END;
$$;

SELECT employee_id FROM HR_LAB.RAW.EMPLOYEES ORDER BY employee_id;
SELECT employee_id FROM HR_LAB.MARTS.EMPLOYEE_MONTHLY ORDER BY employee_id;
SELECT COUNT(*) FROM HR_LAB.RAW.SHIFTS;
SELECT COUNT(*) FROM HR_LAB.MARTS.DIM_EMPLOYEE;

SELECT employee_id FROM HR_LAB.RAW.EMPLOYEES
  AT (TIMESTAMP => $before_purge) ORDER BY employee_id;

DROP TABLE HR_LAB.OPS.EXPIRED_EMPLOYEES;
```

L’état courant contient deux salariés, deux services et deux lignes mensuelles. L’état historique de RAW contient trois salariés, dans la fenêtre Time Travel. Relancez `REFRESH_HR` et vérifiez que `E03` reste absent des deux tables publiées. Un nouvel import intégral des CSV d’origine peut réintroduire des salariés expirés ou dupliquer des clés, même si le rejeu du même fichier avait réussi. Pour traiter un nouvel export, chargez-le en zone de réception, vérifiez l’unicité des clés, calculez le périmètre expiré et excluez les salariés et services correspondants avant publication.

La suppression courante, l’expiration de Time Travel et la récupération Fail-safe des tables permanentes suivent des échéances distinctes. Les CSV locaux, sauvegardes, clones et exports doivent figurer dans l’inventaire et suivre leur propre règle. [Time Travel](https://docs.snowflake.com/en/user-guide/data-time-travel) · [Fail-safe](https://docs.snowflake.com/en/user-guide/data-failsafe)

[Précédent](06_roles-politiques-et-tests.md) · [Plan](00_plan.md) · [Suite · Automatiser les contrôles](08_qualite-et-taches.md)
