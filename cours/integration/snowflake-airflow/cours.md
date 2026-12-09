# Cours Snowflake et Airflow — Pipeline NYC Yellow Taxi

En cinq jours, construis un entrepôt Snowflake qui reçoit les fichiers publics de la NYC Taxi & Limousine Commission (TLC), conserve leur provenance et publie des indicateurs par zone, heure et mode de paiement. Tu utiliseras d'abord Snowflake en SQL, puis Airflow pour rejouer les mêmes traitements mois par mois.

Le cas d'école concerne Hudson Cab Partners. Son analyste veut remplacer ses notebooks mensuels par un pipeline explicable et rejouable. Le périmètre couvre les fichiers Yellow Taxi de janvier à mars 2025 et leur référentiel de zones.

Pour réaliser les TP, récupère les scripts, les données et le brief dans le [dépôt de projet DE14-snowFlow](https://github.com/ChristianPRO1982/DE14-snowFlow).

## Parcours en cinq jours

| Jour | Étapes | Validation attendue |
|---|---|---|
| 1 — Comprendre et provisionner | [01 — Le brief et la source](01_brief-et-sources.md) · [02 — L'architecture Snowflake](02_architecture-snowflake.md) · [03 — Rôles et authentification](03_roles-et-authentification.md) | Fiche source et connexion avec `AIRFLOW_SVC` et le rôle `TRANSFORMER` |
| 2 — Charger RAW | [04 — Contrat RAW et chargement](04_raw-stage-et-copy.md) · [05 — Ingestion Python et rejeu](05_ingestion-python-et-rejeu.md) | 3 475 226 lignes source en janvier, 265 zones, volumes stables au rejeu |
| 3 — Orchestrer | [06 — Airflow et calendrier mensuel](06_airflow-et-calendrier.md) | Trois périodes mensuelles réussies, avec le bon fichier pour chacune |
| 4 — Transformer et contrôler | [07 — Transformations Snowflake](07_transformations-snowflake.md) · [08 — Marts et qualité](08_marts-et-qualite.md) | Contrôles bloquants démontrés, 10 382 378 trajets dans la table de faits du rendu |
| 5 — Analyser et exploiter | [09 — Analyse métier en SQL](09_analyse-metier-sql.md) · [10 — Suivi Snowflake et restitution](10_suivi-snowflake-et-restitution.md) | Top 10 commenté, analyse du paiement, preuves de qualité, de droits et de consommation |

## Prérequis et méthode

- Connaître les bases de SQL (filtres, agrégats, jointures) et savoir lancer un script Python dans un terminal.
- Disposer d'un compte Snowflake d'exercice, de Snowsight, de Python 3.10+, de Git et d'OpenSSL. Docker et Astro CLI servent à l'orchestration. Docker sert aussi à l'audit local avec DuckDB.
- Travailler dans un compte ou un environnement de TP où tu as le droit de créer les objets `NYC_TAXI` et `NYC_TAXI_WH`. Le brief prévoit un seul warehouse XS, avec autosuspension à 60 secondes au plus. Les outils utilisent un compte de service et une paire de clés.
- Lancer les commandes terminal depuis la racine de `DE14-snowFlow`, sauf lorsqu'un changement de dossier est indiqué. Les requêtes d'observation s'exécutent dans Snowsight. Le transfert `PUT` se lance depuis un client qui accède au fichier local.
- Lire les scripts du dépôt comme un corrigé. Dans le parcours du brief, garde les SQL de transformation fournis tels quels. Pour expérimenter, utilise des requêtes d'observation ou un environnement de TP.
- Pour chaque étape, fais le TP, note le résultat et réponds à l'exercice avant de lire son corrigé. Les chiffres indiqués sont ceux du brief ou consignés dans le rendu.

## Compétences et sources

| Compétence | Où la démontrer |
|---|---|
| C2 — Cartographier les sources | Mesures du fichier, colonnes, codes et limites à l'étape 01 |
| C3 — Concevoir le cadre technique | Rôle des couches et séparation stockage/calcul aux étapes 02 et 04 |
| C8 — Automatiser l'extraction | Script paramétré et calendrier de rejeu aux étapes 05 et 06 |
| C9 — Écrire des requêtes SQL | Contrôles, rapprochement qualité et réponse métier aux étapes 08 et 09 |
| C14 — Créer l'entrepôt | DDL, contrat et métadonnées aux étapes 03 et 04 |
| C15 — Intégrer les traitements | Dépendances, exécution mensuelle et validation aux étapes 06 à 08 |
| C16 — Gérer l'entrepôt | Rôles, clés, crédits et preuves aux étapes 03 et 10 |

Supports locaux à garder sous la main.

- [Brief des cinq jours](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/Snowflake/Snowflake%2BAirflow/BRIEF.md) et [guide du kit](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/Snowflake/Snowflake%2BAirflow/starter-kit/ETAPES.md)
- [Support Snowflake](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/cours_SnowFlake/README.md) et [support Airflow](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/cours_Airflow/README.md)
- [Projet réalisé](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/README.md), [fiche source](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/docs/fiche_trajets.md), [réponse métier](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/docs/REPONSE.md) et [bilan technique](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/rendu/jour5.md)

Commence par [01 — Le brief et la source](01_brief-et-sources.md).
