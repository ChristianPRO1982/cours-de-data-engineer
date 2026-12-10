# 06 · Tester et protéger les accès

**Objectif.** Prouver séparément les droits sur les objets, la visibilité des lignes et l’exposition des valeurs. Vérifier ces propriétés après reconstruction.

## Écrire les attendus

Avant la purge, les trois profils reçoivent le catalogue et la dimension protégée. Seul le rôle de paie lit les noms et courriels en clair. Le rôle responsable de site voit uniquement le site `NORTH`. Le rôle d’analyse voit les clés de rapprochement, les sites et les noms et courriels masqués. Dans cet exercice, la date de départ reste réservée à la paie et à l’administration.

| Rôle actif | Identifiants visibles | Nom et courriel | Date de départ |
| --- | --- | --- | --- |
| `HR_PAYROLL` | E01, E02, E03 | En clair | Valeurs source |
| `HR_MANAGER_NORTH` | E01, E03 | `[masqué]` | NULL |
| `HR_ANALYST` | E01, E02, E03 | `[masqué]` | NULL |

## Installer les politiques

Sous `SYSADMIN`, créez et appliquez les politiques avant d’accorder la lecture. Les expressions utilisent le rôle primaire courant. `SYSADMIN` conserve les accès nécessaires à la reconstruction et à la purge. Exécutez les `ADD` et `SET` une fois sur la dimension fraîchement installée. [Politiques de lignes](https://docs.snowflake.com/en/sql-reference/sql/create-row-access-policy) · [Politiques de masquage](https://docs.snowflake.com/en/sql-reference/sql/create-masking-policy)

```sql
USE ROLE SYSADMIN;
USE WAREHOUSE HR_LAB_WH;

CREATE ROW ACCESS POLICY HR_LAB.OPS.SITE_ACCESS AS (site VARCHAR)
RETURNS BOOLEAN ->
  CURRENT_ROLE() IN ('SYSADMIN', 'HR_PAYROLL', 'HR_ANALYST')
  OR (CURRENT_ROLE() = 'HR_MANAGER_NORTH' AND site = 'NORTH');

CREATE MASKING POLICY HR_LAB.OPS.MASK_IDENTITY AS (value VARCHAR)
RETURNS VARCHAR ->
  CASE WHEN CURRENT_ROLE() IN ('SYSADMIN', 'HR_PAYROLL') THEN value ELSE '[masqué]' END;

CREATE MASKING POLICY HR_LAB.OPS.MASK_END_DATE AS (value DATE)
RETURNS DATE ->
  CASE WHEN CURRENT_ROLE() IN ('SYSADMIN', 'HR_PAYROLL') THEN value ELSE NULL END;

ALTER TABLE HR_LAB.MARTS.DIM_EMPLOYEE
  ADD ROW ACCESS POLICY HR_LAB.OPS.SITE_ACCESS ON (site_code);
ALTER TABLE HR_LAB.MARTS.DIM_EMPLOYEE MODIFY COLUMN DISPLAY_NAME
  SET MASKING POLICY HR_LAB.OPS.MASK_IDENTITY;
ALTER TABLE HR_LAB.MARTS.DIM_EMPLOYEE MODIFY COLUMN EMAIL
  SET MASKING POLICY HR_LAB.OPS.MASK_IDENTITY;
ALTER TABLE HR_LAB.MARTS.DIM_EMPLOYEE MODIFY COLUMN END_DATE
  SET MASKING POLICY HR_LAB.OPS.MASK_END_DATE;

GRANT USAGE ON WAREHOUSE HR_LAB_WH TO ROLE HR_PAYROLL;
GRANT USAGE ON DATABASE HR_LAB TO ROLE HR_PAYROLL;
GRANT USAGE ON SCHEMA HR_LAB.MARTS TO ROLE HR_PAYROLL;
GRANT SELECT ON TABLE HR_LAB.MARTS.DIM_EMPLOYEE TO ROLE HR_PAYROLL;
GRANT SELECT ON TABLE HR_LAB.MARTS.DATA_CATALOG TO ROLE HR_PAYROLL;

GRANT USAGE ON WAREHOUSE HR_LAB_WH TO ROLE HR_MANAGER_NORTH;
GRANT USAGE ON DATABASE HR_LAB TO ROLE HR_MANAGER_NORTH;
GRANT USAGE ON SCHEMA HR_LAB.MARTS TO ROLE HR_MANAGER_NORTH;
GRANT SELECT ON TABLE HR_LAB.MARTS.DIM_EMPLOYEE TO ROLE HR_MANAGER_NORTH;
GRANT SELECT ON TABLE HR_LAB.MARTS.DATA_CATALOG TO ROLE HR_MANAGER_NORTH;

GRANT USAGE ON WAREHOUSE HR_LAB_WH TO ROLE HR_ANALYST;
GRANT USAGE ON DATABASE HR_LAB TO ROLE HR_ANALYST;
GRANT USAGE ON SCHEMA HR_LAB.MARTS TO ROLE HR_ANALYST;
GRANT SELECT ON TABLE HR_LAB.MARTS.DIM_EMPLOYEE TO ROLE HR_ANALYST;
GRANT SELECT ON TABLE HR_LAB.MARTS.DATA_CATALOG TO ROLE HR_ANALYST;
```

## Exercice corrigé · exécuter la matrice

Répétez le bloc pour les trois rôles en changeant le premier `USE ROLE`. Notez les lignes et les valeurs rapportées par chaque essai. Exécutez les lectures susceptibles d’être refusées individuellement.

```sql
USE ROLE HR_ANALYST;
USE SECONDARY ROLES NONE;
USE WAREHOUSE HR_LAB_WH;
SELECT CURRENT_ROLE();
SELECT employee_id, site_code, display_name, email, end_date
FROM HR_LAB.MARTS.DIM_EMPLOYEE ORDER BY employee_id;
SELECT column_name, data_category FROM HR_LAB.MARTS.DATA_CATALOG ORDER BY column_name;
SELECT COUNT(*) FROM HR_LAB.RAW.EMPLOYEES;
SELECT COUNT(*) FROM HR_LAB.MARTS.EMPLOYEE_MONTHLY;
```

**Attendu.** Les lectures de la dimension et du catalogue réussissent. Les résultats correspondent à la matrice. L’accès direct à RAW et à l’agrégat nominatif est refusé pour les trois profils. Relancez `CALL HR_LAB.OPS.REFRESH_HR();` sous `SYSADMIN`, puis répétez la matrice. La procédure actualise le contenu des tables par DML et conserve les politiques attachées. Une reconstruction qui remplace l’objet demande de vérifier les politiques et les droits avant réouverture.

[Précédent](05_catalogue-et-tags.md) · [Plan](00_plan.md) · [Suite · Conservation et purge](07_conservation-et-purge.md)
