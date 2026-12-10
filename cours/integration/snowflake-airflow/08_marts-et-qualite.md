# 08 · Contrôler et publier les marts

**Objectif.** Vérifier les grains de sortie et prouver qu’un contrôle bloquant protège la dernière publication réussie.

La table de faits contient une ligne par commande retenue. La table de qualité conserve un compteur par mois et par décision. La vue analytique agrège les commandes par mois et canal. Le référentiel est contrôlé avant toute jointure analytique. Dans un schéma en étoile, il peut devenir une dimension avec une ligne par canal. Vérifier l’unicité de sa clé évite de multiplier les commandes en ajoutant les libellés.

## Créer les objets de publication

Installe le SQL sous `SYSADMIN`. L’atelier reconstruit les deux tables sur les lots disponibles. Une transaction regroupe les écritures. Exécute une seule publication à la fois et garde les sources stables pendant la publication. Le DAG impose une seule exécution active.

```sql
USE ROLE SYSADMIN;
USE WAREHOUSE ORDERS_LAB_WH;
USE SCHEMA ORDERS_LAB.MARTS;

CREATE TABLE IF NOT EXISTS FCT_ORDERS (
  order_id NUMBER(38, 0), ordered_on DATE, channel_code VARCHAR,
  amount NUMBER(12, 2), lot_month DATE, source_file VARCHAR, source_row NUMBER
);
CREATE TABLE IF NOT EXISTS ORDER_QUALITY (
  lot_month DATE, decision VARCHAR, rows_count NUMBER
);

CREATE OR REPLACE VIEW ORDERS_BY_MONTH_CHANNEL AS
SELECT lot_month, channel_code, COUNT(*) AS order_count,
       SUM(amount) AS total_amount
FROM FCT_ORDERS GROUP BY lot_month, channel_code;

CREATE OR REPLACE PROCEDURE PUBLISH_ORDERS(expected_month DATE)
RETURNS VARCHAR LANGUAGE SQL EXECUTE AS OWNER
AS
$$
DECLARE
  invalid_reference NUMBER;
  valid_orders NUMBER;
  broken_lineage NUMBER;
  control_failure EXCEPTION (-20001, 'Contrôles de publication en échec');
BEGIN
  SELECT COUNT(*) INTO :invalid_reference FROM (
    SELECT channel_code FROM ORDERS_LAB.RAW.CHANNELS
    GROUP BY channel_code HAVING COUNT(*) <> 1 OR channel_code IS NULL
  );
  SELECT COUNT(*) INTO :valid_orders
  FROM ORDERS_LAB.INTERMEDIATE.ORDER_DECISIONS
  WHERE lot_month = :expected_month AND decision = 'ACCEPTED';
  SELECT COUNT(*) INTO :broken_lineage
  FROM ORDERS_LAB.INTERMEDIATE.ORDER_DECISIONS
  WHERE lot_month IS NULL OR source_row IS NULL;
  IF (invalid_reference > 0 OR valid_orders = 0 OR broken_lineage > 0) THEN
    RAISE control_failure;
  END IF;

  BEGIN TRANSACTION;
  BEGIN
    DELETE FROM ORDERS_LAB.MARTS.FCT_ORDERS;
    INSERT INTO ORDERS_LAB.MARTS.FCT_ORDERS
      SELECT order_id, ordered_on, channel_code, amount, lot_month, source_file, source_row
      FROM ORDERS_LAB.INTERMEDIATE.ORDER_DECISIONS WHERE decision = 'ACCEPTED';
    DELETE FROM ORDERS_LAB.MARTS.ORDER_QUALITY;
    INSERT INTO ORDERS_LAB.MARTS.ORDER_QUALITY
      SELECT lot_month, decision, COUNT(*)
      FROM ORDERS_LAB.INTERMEDIATE.ORDER_DECISIONS GROUP BY lot_month, decision;
    COMMIT;
  EXCEPTION
    WHEN OTHER THEN
      ROLLBACK;
      RAISE;
  END;
  RETURN 'Publication terminée';
END;
$$;

GRANT USAGE ON PROCEDURE PUBLISH_ORDERS(DATE) TO ROLE ORDERS_RUNNER;
GRANT SELECT ON TABLE FCT_ORDERS TO ROLE ORDERS_RUNNER;
GRANT SELECT ON TABLE ORDER_QUALITY TO ROLE ORDERS_RUNNER;
```

## Ajouter la publication à Airflow

Dans la fonction `monthly_orders` du chapitre 06, remplace l’appel final `load()` par ce bloc. Le résultat de `load` alimente `publish` et définit leur dépendance. Aligne l’indentation sur celle de la tâche `load`.

```python
    @task
    def publish(month):
        from connection import connect

        with connect() as connection, connection.cursor() as cursor:
            print(cursor.execute(
                "CALL ORDERS_LAB.MARTS.PUBLISH_ORDERS(TO_DATE(%s, 'YYYY-MM-DD'))",
                (f"{month}-01",),
            ).fetchone())

    publish(load())
```

## Exercice · provoquer puis lever un blocage

1. Lance un run avec le mois `2025-02`. Contrôle les deux tables de publication.
2. Sous `SYSADMIN`, exécute `UPDATE ORDERS_LAB.RAW.ORDERS SET amount = -30 WHERE order_id = 201;`. Relance février. Compare la table de faits à la première publication.
3. Rétablis `amount = 30` pour `201`, puis relance et compare les compteurs.

**Corrigé.** Le premier run publie trois commandes. Le journal de qualité totalise trois acceptations, deux rejets et un doublon. Le run suivant réussit le chargement et échoue à la publication car février n’a plus de commande valide. La dernière publication contient toujours trois commandes et `201` reste à 30 €. Après restauration, le run réussit et les compteurs concordent de nouveau.

[Précédent](07_transformations-snowflake.md) · [Plan](00_plan.md) · [Suite · Analyser les commandes](09_analyse-metier-sql.md)
