# 01 — Préparer l’environnement

**Objectif.** Installer le calcul, le stockage logique et le rôle technique qui servira au chargement comme aux tâches planifiées.

## Comprendre l’architecture

| Élément | Rôle dans le projet |
|---|---|
| Warehouse `NYC_TAXI_WH` | Fournit le calcul aux requêtes et aux tâches. Taille X-Small, suspension automatique après 60 secondes d’inactivité, reprise automatique |
| Base `NYC_TAXI` | Conteneur logique des objets du projet |
| Schéma `RAW` | Tables typées proches des CSV, format de fichier et stage d’arrivée |
| Schéma `STAGING` | Vues de normalisation et de dédoublonnage |
| Schéma `MARTS` | Tables d’analyse et tâches planifiées |
| Schéma `GOUVERNANCE` | Ajouté au chapitre 05. Tags, politiques, correspondances, catalogue et journal qualité |
| Rôle `TRANSFORMER` | Possède les objets de traitement et lance le pipeline |

Un rôle regroupe des privilèges. `USAGE` permet d’utiliser un warehouse ou de traverser un conteneur. Lire une table requiert aussi `SELECT` ou un droit hérité qui l’autorise. L’`OWNERSHIP` donne le contrôle de l’objet et compte dans l’analyse des héritages. Le warehouse peut être suspendu alors que les tables sont toujours présentes.

## Atelier dans Snowsight

1. Vérifiez que le compte de formation est en édition Enterprise, comme le demande le brief. Relevez sa région avec `SELECT CURRENT_REGION();`.
2. Lancez le [script d’installation](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/00_installation.sql) avec `ACCOUNTADMIN`. Lisez les créations et les `GRANT` par bloc. Repérez la création de procédure et de tâche autorisée à `TRANSFORMER`, puis le droit de compte `EXECUTE TASK`.
3. Exécutez le [script de contrôle](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/01_verification_installation.sql). Vérifiez le warehouse, les trois schémas métier et les droits. Le rôle technique est accordé à `SYSADMIN` dans cette installation. Relevez la hiérarchie active avant de conclure sur l’accès des administrateurs.
4. Fixez explicitement le contexte des exercices SQL. Utilisez des noms pleinement qualifiés si vous changez de feuille.

```sql
USE SECONDARY ROLES NONE;
USE ROLE TRANSFORMER;
USE WAREHOUSE NYC_TAXI_WH;
USE DATABASE NYC_TAXI;
USE SCHEMA RAW;
SELECT CURRENT_ROLE(), CURRENT_WAREHOUSE(), CURRENT_DATABASE(), CURRENT_SCHEMA();
```

5. Depuis la racine, vérifiez l’exclusion des deux CSV. La première commande doit indiquer une règle d’exclusion pour chaque chemin. La seconde doit rester vide. Contrôlez séparément la présence éventuelle de fichiers dans l’historique avant publication.

```bash
git check-ignore -v data/drivers.csv data/driver_shifts.csv
git ls-files -- data/drivers.csv data/driver_shifts.csv
git log --all --name-only -- ':(glob)**/drivers.csv' ':(glob)**/driver_shifts.csv'
```

## Exercice corrigé

**Un rôle a `USAGE` sur la base, le schéma et le warehouse. Pourquoi un `SELECT` peut-il être refusé ?**

Vérifiez `SELECT` sur l’objet et les droits issus de l’héritage. Vérifiez ensuite le rôle actif et le nom qualifié. Un refus de privilège et une requête qui aboutit avec zéro ligne apportent deux preuves différentes.

**Validation.** Vous pouvez expliquer le rôle de chaque schéma et retrouver sous quel rôle le chargement et le graphe s’exécuteront.

[Plan](cours.md) · [Étape suivante — Veille réglementaire](02_veille-reglementaire.md)
