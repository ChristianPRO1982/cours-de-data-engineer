# Construire un pipeline de commandes avec Snowflake et Airflow

En cinq jours, charge deux lots mensuels de commandes fictives, conserve leur provenance et publie des indicateurs par période et par canal. Le jeu tient sur six lignes de commandes et deux lignes de référence. Les scripts et le SQL à copier dans le dossier de pratique figurent dans les chapitres.

| Jour | Chapitres | Validation |
| --- | --- | --- |
| 1 | [Auditer les sources](01_audit-des-sources.md), [comprendre l’architecture](02_architecture-snowflake.md) et [connecter le rôle de service](03_roles-et-authentification.md) | Décrire le grain et vérifier les droits et le contexte de session |
| 2 | [Charger RAW](04_raw-stage-et-copy.md) et [vérifier le rejeu](05_ingestion-python-et-rejeu.md) | Rapprocher les fichiers et les lignes RAW, puis vérifier que les compteurs restent stables |
| 3 | [Orchestrer les lots avec Airflow](06_airflow-et-calendrier.md) | Retrouver la période, le fichier et le statut dans les journaux |
| 4 | [Transformer les commandes](07_transformations-snowflake.md) et [contrôler la publication](08_marts-et-qualite.md) | Expliquer les trois commandes publiées, les deux rejets et le doublon, puis démontrer un blocage |
| 5 | [Calculer les indicateurs](09_analyse-metier-sql.md) et [auditer le pipeline](10_suivi-snowflake-et-restitution.md) | Vérifier les agrégats, les droits et les preuves d’exploitation |

## Préparer l’environnement

- Savoir filtrer, agréger et joindre des tables en SQL, et exécuter une commande Python dans un terminal.
- Utiliser un dossier de pratique hors du dépôt dans un environnement de type Unix. Choisir un chemin simple, sans apostrophe ni caractère de motif, pour les exemples de transfert. Prévoir Python 3.12 avec `venv`, un index de paquets Python et OpenSSL. Le chapitre 01 installe DuckDB et le chapitre 03 installe le connecteur Snowflake. Le chapitre 06 utilise Docker et une image Airflow 3.1.1.
- Utiliser un compte Snowflake d’exercice, avec Snowsight et un administrateur habilité à créer le rôle, l’utilisateur de service, la base et le warehouse. Les objets des exemples utilisent la base `ORDERS_LAB`. Sur un compte partagé, attribuer un préfixe distinct à chaque atelier et reporter les noms partout, y compris dans les scripts Python.
- Exécuter le SQL dans Snowsight, sauf pour `PUT`, que le client Python envoie depuis un environnement ayant accès au fichier local. Appliquer le DDL avant d’exécuter les tâches qui utilisent les objets.
- Pour chaque exercice, noter l’attendu et l’obtenu. Les typologies de rejet, les règles de rejeu et les contrôles de publication se transposent à d’autres données.

[Première étape · Auditer les sources](01_audit-des-sources.md)

[Catalogue des cours](../../../README.md#choisir-un-cours)
