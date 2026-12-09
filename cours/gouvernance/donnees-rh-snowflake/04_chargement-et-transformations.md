# 04 — Charger et transformer les CSV

**Objectif.** Charger les deux fichiers avec le rôle technique, contrôler la relance et expliquer le grain de chaque table.

## Atelier de chargement

Exécutez les scripts depuis Snowsight avec `TRANSFORMER` et les rôles secondaires désactivés.

1. Lancez [la préparation](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/chargement_rh_1_preparer.sql). Elle crée le format `CSV_RH`, le stage interne `NYC_TAXI.RAW.RH_STAGE` et les tables d’arrivée. Le format précise notamment comment lire l’en-tête et les valeurs encadrées de guillemets. RAW préserve les espaces de la source.
2. En utilisant `TRANSFORMER`, téléversez les deux CSV à la racine du stage via Snowsight. Exécutez `LIST @NYC_TAXI.RAW.RH_STAGE;` et vérifiez les noms avant de continuer.
3. Lancez [les deux COPY INTO](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/chargement_rh_2_copier.sql). Chaque motif sélectionne un fichier et la projection ajoute le nom source et l’horodatage de chargement. Vérifiez le statut de chaque copie et le `LIST` final. `PURGE = TRUE` demande le retrait du fichier après réussite. [Documentation COPY INTO](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table)
4. Rejouez le script de copie avec le stage vide. Il doit traiter zéro fichier et les deux compteurs doivent rester stables. Dans la réponse du dépôt, `PATTERN` permet ce passage à vide. L’ancienne clause `FILES` exigeait un fichier déjà retiré du stage.
5. Pour construire les sorties, exécutez [00_tables_rh.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/00_tables_rh.sql), les [deux vues STAGING](https://github.com/ChristianPRO1982/DE15-gouv-data/tree/main/snowflake/rh/staging), puis les [scripts MARTS](https://github.com/ChristianPRO1982/DE15-gouv-data/tree/main/snowflake/rh/marts) dans cet ordre : `dim_depot.sql`, `dim_driver.sql`, `mart_driver_monthly.sql`.
6. Exécutez le [contrôle de chargement](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/verification_chargement_rh.sql) avant la purge. Relevez les six compteurs et l’état du stage.

## Lire le pipeline

```mermaid
flowchart LR
    A["drivers.csv"] --> B["RAW.DRIVERS"]
    C["driver_shifts.csv"] --> D["RAW.DRIVER_SHIFTS"]
    B --> E["STG_RH__DRIVERS"]
    D --> F["STG_RH__DRIVER_SHIFTS"]
    E --> G["DIM_DRIVER"]
    G --> H["MART_DRIVER_MONTHLY"]
    F --> H
```

| Objet | Grain et transformation | Attendu initial |
|---|---|---:|
| `RAW.DRIVERS` | Une ligne de source par chauffeur | 400 |
| `RAW.DRIVER_SHIFTS` | Une ligne de source par service déclaré | 25 951 |
| `STAGING.STG_RH__DRIVER_SHIFTS` | Une ligne par `shift_id` après normalisation et `ROW_NUMBER` | 25 933 |
| `MARTS.DIM_DEPOT` | Une ligne par garage, référentiel indépendant alimenté par trois valeurs SQL | 3 |
| `MARTS.DIM_DRIVER` | Une ligne par chauffeur avec statut et ancienneté | 400 |
| `MARTS.MART_DRIVER_MONTHLY` | Une ligne par mois, identifiant chauffeur et dépôt dans le jeu fourni | 914 |

La vue chauffeurs met l’e-mail en minuscules, normalise le nom du dépôt et convertit un téléphone vide après nettoyage en NULL. Le mart regroupe aussi par nom calculé dans le SQL. Le `LEFT JOIN` garde l’activité des services orphelins et laisse le nom à NULL lorsqu’il manque le chauffeur. La déduplication garde une ligne au premier horodatage de chargement. Si deux versions divergent avec le même horodatage, le SQL actuel ne définit pas de critère de départage.

## Exercice corrigé

**Pourquoi 25 951 − 25 933 = 18 ne prouve-t-il pas qu’il existe exactement 18 identifiants en double ?** La différence compte les occurrences retirées. Un identifiant présent trois fois en explique deux. Pour compter les identifiants concernés, groupez par `shift_id` et comptez les groupes dont `COUNT(*) > 1`.

**Quelle preuve collecter ?** Capturez le lignage de `MART_DRIVER_MONTHLY` et notez les deux chemins qui convergent. La relance à vide prouve un cas de rejouabilité. Le cas d’un nouvel export complet est traité au chapitre 07. [Capture de lignage du dépôt](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/lignage_mart_driver_monthly.png)

[Plan](cours.md) · [Étape suivante — Catalogue](05_catalogue-et-tags.md)
