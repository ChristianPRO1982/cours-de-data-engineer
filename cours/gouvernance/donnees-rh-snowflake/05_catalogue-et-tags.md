# 05 · Décrire les données dans un catalogue

**Objectif.** Décrire le grain et la finalité d’un objet, associer des tags aux colonnes et exposer un catalogue lisible par les métiers.

## Atelier · décrire la dimension

Exécutez sous `SYSADMIN`. Le catalogue matérialise les métadonnées de la dimension visibles par son propriétaire. Les lecteurs accèdent à cette liste de champs. Régénérez le catalogue après un changement de description ou de tag. La reconstruction conserve les droits de lecture explicites.

```sql
USE ROLE SYSADMIN;
USE WAREHOUSE HR_LAB_WH;

COMMENT ON TABLE HR_LAB.MARTS.DIM_EMPLOYEE IS 'Une ligne par salarié dans le périmètre RH';
COMMENT ON COLUMN HR_LAB.MARTS.DIM_EMPLOYEE.EMAIL IS 'Courriel de contact du salarié';
COMMENT ON COLUMN HR_LAB.MARTS.DIM_EMPLOYEE.EMPLOYEE_ID IS 'Clé de rapprochement RH';
COMMENT ON COLUMN HR_LAB.MARTS.DIM_EMPLOYEE.SITE_CODE IS 'Site utilisé pour restreindre les accès';

CREATE TAG IF NOT EXISTS HR_LAB.OPS.DATA_CATEGORY
  ALLOWED_VALUES 'IDENTIFIANT', 'CONTACT', 'AFFECTATION';

ALTER TABLE HR_LAB.MARTS.DIM_EMPLOYEE MODIFY COLUMN EMPLOYEE_ID
  SET TAG HR_LAB.OPS.DATA_CATEGORY = 'IDENTIFIANT';
ALTER TABLE HR_LAB.MARTS.DIM_EMPLOYEE MODIFY COLUMN DISPLAY_NAME
  SET TAG HR_LAB.OPS.DATA_CATEGORY = 'IDENTIFIANT';
ALTER TABLE HR_LAB.MARTS.DIM_EMPLOYEE MODIFY COLUMN EMAIL
  SET TAG HR_LAB.OPS.DATA_CATEGORY = 'CONTACT';
ALTER TABLE HR_LAB.MARTS.DIM_EMPLOYEE MODIFY COLUMN SITE_CODE
  SET TAG HR_LAB.OPS.DATA_CATEGORY = 'AFFECTATION';

CREATE OR REPLACE TABLE HR_LAB.MARTS.DATA_CATALOG COPY GRANTS AS
SELECT c.table_name, c.column_name, c.data_type, c.comment,
       t.tag_value AS data_category
FROM HR_LAB.INFORMATION_SCHEMA.COLUMNS c
LEFT JOIN TABLE(HR_LAB.INFORMATION_SCHEMA.TAG_REFERENCES_ALL_COLUMNS(
  'HR_LAB.MARTS.DIM_EMPLOYEE', 'TABLE'
)) t ON t.column_name = c.column_name
     AND t.tag_database = 'HR_LAB' AND t.tag_schema = 'OPS'
     AND t.tag_name = 'DATA_CATEGORY'
WHERE c.table_schema = 'MARTS' AND c.table_name = 'DIM_EMPLOYEE';
```

## Exercice corrigé · distinguer description et règle

Interrogez `HR_LAB.MARTS.DATA_CATALOG` et vérifiez que `EMAIL` porte une description et la catégorie `CONTACT`. Pour masquer sa valeur, appliquez une politique et testez-la sous les rôles du chapitre suivant. Le tag renseigne le catalogue. Le contrôle de lecture dépend des privilèges et politiques installés. [Tags Snowflake](https://docs.snowflake.com/en/user-guide/object-tagging) · [Références de tags par colonne](https://docs.snowflake.com/en/sql-reference/functions/tag_references_all_columns)

[Précédent](04_chargement-et-transformations.md) · [Plan](00_plan.md) · [Suite · Accès](06_roles-politiques-et-tests.md)
