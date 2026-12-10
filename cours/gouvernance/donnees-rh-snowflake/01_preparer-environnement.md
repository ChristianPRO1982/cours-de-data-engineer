# 01 · Préparer l’environnement

**Objectif.** Mettre en place le calcul, les couches de données et un rôle de traitement dont les droits peuvent être vérifiés.

| Schéma | Responsabilité |
| --- | --- |
| RAW | Fichiers chargés et provenance |
| STAGING | Vues de préparation |
| MARTS | Dimension salarié, agrégat mensuel et catalogue publié |
| OPS | Métadonnées de gouvernance, procédures et journal qualité |

## Atelier · provisionner la base

Un administrateur habilité exécute ce DDL dans Snowsight. Le rôle `SYSADMIN` possède les objets installés dans le cours. L’utilisateur de pratique reçoit `HR_PIPELINE` pour le chargement et les tâches. Le rôle technique reçoit ses droits sur les objets au chapitre qui les crée.

```sql
USE ROLE USERADMIN;
CREATE ROLE IF NOT EXISTS HR_PIPELINE;
CREATE ROLE IF NOT EXISTS HR_PAYROLL;
CREATE ROLE IF NOT EXISTS HR_MANAGER_NORTH;
CREATE ROLE IF NOT EXISTS HR_ANALYST;

USE ROLE SECURITYADMIN;
GRANT ROLE HR_PIPELINE TO ROLE SYSADMIN;
GRANT ROLE HR_PIPELINE TO USER <UTILISATEUR_DE_TP>;
GRANT ROLE HR_PAYROLL TO USER <UTILISATEUR_DE_TP>;
GRANT ROLE HR_MANAGER_NORTH TO USER <UTILISATEUR_DE_TP>;
GRANT ROLE HR_ANALYST TO USER <UTILISATEUR_DE_TP>;

USE ROLE SYSADMIN;
CREATE WAREHOUSE IF NOT EXISTS HR_LAB_WH
  WAREHOUSE_SIZE = XSMALL AUTO_SUSPEND = 60 AUTO_RESUME = TRUE
  INITIALLY_SUSPENDED = TRUE;
CREATE DATABASE IF NOT EXISTS HR_LAB;
CREATE SCHEMA IF NOT EXISTS HR_LAB.RAW;
CREATE SCHEMA IF NOT EXISTS HR_LAB.STAGING;
CREATE SCHEMA IF NOT EXISTS HR_LAB.MARTS;
CREATE SCHEMA IF NOT EXISTS HR_LAB.OPS;

GRANT USAGE ON WAREHOUSE HR_LAB_WH TO ROLE HR_PIPELINE;
GRANT USAGE ON DATABASE HR_LAB TO ROLE HR_PIPELINE;
GRANT USAGE ON SCHEMA HR_LAB.RAW TO ROLE HR_PIPELINE;
GRANT USAGE ON SCHEMA HR_LAB.OPS TO ROLE HR_PIPELINE;
GRANT CREATE TASK ON SCHEMA HR_LAB.OPS TO ROLE HR_PIPELINE;
```

## Exercice corrigé · lire le contexte

Sous `HR_PIPELINE`, exécutez `USE SECONDARY ROLES NONE;`, `USE WAREHOUSE HR_LAB_WH;`, `USE SCHEMA HR_LAB.RAW;`, puis `SELECT CURRENT_ROLE(), CURRENT_WAREHOUSE(), CURRENT_DATABASE(), CURRENT_SCHEMA();`.

**Attendu.** La session affiche `HR_PIPELINE`, `HR_LAB_WH`, `HR_LAB` et `RAW`. Le droit d’utiliser le warehouse permet de consommer du calcul. Les droits sur les objets chargés sont accordés séparément. [Contrôle d’accès Snowflake](https://docs.snowflake.com/en/user-guide/security-access-control-overview)

[Plan](00_plan.md) · [Suite · Veille](02_veille-reglementaire.md)
