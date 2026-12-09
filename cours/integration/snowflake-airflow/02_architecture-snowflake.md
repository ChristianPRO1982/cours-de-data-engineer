# 02 — Comprendre l'architecture Snowflake

**Objectif.** Situer le stockage, la puissance de calcul et les responsabilités de chaque couche.

## OLTP, OLAP et ELT

Un système OLTP traite des opérations courtes comme la création d'une réservation. Un système OLAP agrège beaucoup d'événements pour répondre à une question comme « combien de prises en charge à Midtown Center vers 18 h ? ». Le projet suit un modèle ELT. Le fichier est extrait, chargé dans Snowflake, puis transformé en SQL dans l'entrepôt.

Snowflake sépare le stockage des données, les warehouses qui exécutent les requêtes et les services cloud qui gèrent notamment les métadonnées, les accès et l'optimisation SQL. La base et les schémas organisent les objets. Le warehouse `NYC_TAXI_WH` fournit du calcul. Suspendre ce warehouse conserve les données et les objets. Un autre warehouse autorisé pourrait lire les mêmes données. Le brief limite l'exercice à un seul warehouse XS. [Architecture Snowflake](https://docs.snowflake.com/en/user-guide/intro-key-concepts) · [Cours data warehouse](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/cours_SnowFlake/Cours/page3_architecture_dw.md)

## Suivre une ligne dans le médaillon

```text
TLC → téléchargement local → PUT → stage interne → COPY INTO → RAW
                                                                 ↓
                                                              STAGING
                                                                 ↓
                                                   INTERMEDIATE et contrôles
                                                                 ↓
                                              MARTS → requêtes métier
```

| Couche | Objets du projet | Responsabilité |
|---|---|---|
| Dépôt de fichiers | `RAW.NYC_TAXI_STAGE` | Héberger les fichiers avant chargement |
| RAW | `YELLOW_TRIPDATA`, `TAXI_ZONE_LOOKUP` | Conserver les données chargées, le fichier et l'heure de scan |
| STAGING | Vue des trajets, vue des zones, tables de codes | Normaliser noms, types et codes pour le SQL métier |
| INTERMEDIATE | `INT_TRIPS__FLAGGED`, `INT_TRIPS__ENRICHED` | Identifier les rejets, dédoublonner et calculer les attributs des trajets retenus |
| MARTS | `FCT_TRIPS`, dimensions et agrégats | Donner des grains d'analyse explicites et publier les indicateurs |

Python télécharge et transfère les fichiers. Airflow décide quand exécuter chaque étape et suit ses états. Le warehouse exécute le SQL. Une vue standard enregistre une définition calculée à la lecture. Une table stocke les lignes. Le projet utilise des vues en STAGING pour exposer les données RAW et matérialise les faits et agrégats pour pouvoir les consulter de façon répétée.

## TP — lire le contexte de session

Dans un worksheet Snowsight ouvert avec ton compte humain, affiche le contexte courant.

```sql
SELECT CURRENT_USER() AS login,
       CURRENT_ROLE() AS active_role,
       CURRENT_WAREHOUSE() AS compute_name,
       CURRENT_DATABASE() AS database_name,
       CURRENT_SCHEMA() AS schema_name;
```

Si le worksheet demande un warehouse pour lancer la requête, poursuis avec l'étape 03, puis reviens ici avec `NYC_TAXI_WH`. Un nom comme `NYC_TAXI.RAW.YELLOW_TRIPDATA` qualifie la base, le schéma et l'objet. Il réduit la dépendance au contexte de session. Le rôle actif décide de la visibilité des objets.

**Exercice.** Où chercher pour savoir d'où vient le montant affiché dans un mart ? Quel effet a `AUTO_SUSPEND = 60` sur les tables ?

**Corrigé.** Retrouver la mesure dans `FCT_TRIPS`, remonter via la projection SQL jusqu'à RAW et lire `_source_file` et `_loaded_at`. La suspension arrête le calcul du warehouse après inactivité. Les tables restent stockées.

[Suite — Rôles et authentification](03_roles-et-authentification.md)
