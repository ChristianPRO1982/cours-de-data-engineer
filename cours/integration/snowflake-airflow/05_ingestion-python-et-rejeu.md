# 05 — Automatiser l'ingestion et prouver le rejeu

**Objectif.** Charger un mois depuis le terminal et distinguer le rejeu technique de la déduplication des trajets.

## Lire le chargeur

[`load_month.py`](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/ingestion/load_month.py) valide le paramètre `YYYY-MM` et construit l'URL à partir du mois. Il télécharge le Parquet par blocs, ouvre la connexion Snowflake à partir de la configuration de l'étape 03, exécute `PUT`, puis `COPY INTO` pour ce seul fichier. [`load_zones.py`](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/ingestion/load_zones.py) applique la même chaîne à un CSV de référence. Les réponses aux deux commandes figurent dans les logs.

## TP — comparer deux passages

Dans le terminal configuré à l'étape 03, depuis la racine de `DE14-snowFlow`.

```bash
python ingestion/load_month.py 2025-01
python ingestion/load_zones.py
```

Si tu as déjà chargé janvier à l'étape 04, ce premier passage Python est lui-même un rejeu. Exécute la requête ci-dessous, relance les deux commandes, puis exécute à nouveau la requête. Compare le nombre de lignes, le nombre de dates de scan distinctes et la dernière date de scan.

```sql
SELECT _source_file,
       COUNT(*) AS nb_rows,
       COUNT(DISTINCT _loaded_at) AS nb_scan_times,
       MAX(_loaded_at) AS latest_scan
FROM NYC_TAXI.RAW.YELLOW_TRIPDATA
WHERE _source_file = 'yellow_tripdata_2025-01.parquet'
GROUP BY _source_file
UNION ALL
SELECT _source_file,
       COUNT(*),
       COUNT(DISTINCT _loaded_at),
       MAX(_loaded_at)
FROM NYC_TAXI.RAW.TAXI_ZONE_LOOKUP
GROUP BY _source_file;
```

Le même fichier laissé sur le stage et déjà chargé dans la table est normalement ignoré par `COPY INTO`. Conserve `OVERWRITE=FALSE` au transfert et le comportement par défaut `FORCE=FALSE` à la copie. Si le transfert a réussi mais que la copie a échoué, relance après correction et contrôle le résultat du `COPY`. Le rendu permet de valider 3 475 226 lignes de janvier et 265 zones après rejeu.

## Le bon niveau de garantie

| Notion | Question à vérifier | Preuve |
|---|---|---|
| Idempotence | Un rejeu ordinaire change-t-il les données publiées ? | Comptages et métriques comparés avant/après, aucune clé dupliquée |
| Déduplication | Deux lignes distinctes décrivent-elles le même trajet selon les règles retenues ? | Comparaison de la clé métier et contrôle de `trip_sk` |
| Reproductibilité | Peut-on refaire le même calcul avec les mêmes entrées ? | Version de la source, empreinte, commit, configuration et dépendances |
| Traçabilité | Peut-on expliquer la provenance d'une ligne et d'un chiffre ? | Source, horodatage, paramètres, identifiant du run et historique Snowflake |

Snowflake utilise des métadonnées de chargement propres à la table. À long terme, leur disponibilité et le traitement des fichiers dont le statut est incertain dépendent des conditions documentées par Snowflake, notamment la fenêtre de 64 jours. L'historique de chargement est une protection utile pendant le TP. Une ingestion durable peut aussi enregistrer le mois, le fichier, son empreinte et son statut dans une table d'audit. [Documentation Snowflake sur le statut des fichiers](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table) · [Support de Christian sur les trois notions](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/cours_Guillaume_plus_Christian/cours_Christian/terminologie_idempotence_reproductibilite_tracabilite.md)

Pour une correction voulue du fichier, relève l'ancienne empreinte, charge la nouvelle version dans une zone de validation, compare-la, puis remplace explicitement le lot et recalcule les couches aval. Évite une copie forcée directement dans une table déjà remplie. Côté transformations, le projet recalcule une partition logique par `DELETE` puis `INSERT`. Une transaction qui contient les deux DML dans la même session est nécessaire si le remplacement doit être atomique. Un rejeu réussi et l'atomicité en cas de panne se vérifient séparément.

**Exercice.** La TLC republie janvier sous le même nom. Le premier et le deuxième téléchargement ont la même taille, mais leurs empreintes diffèrent. Comment traiter ce cas ?

**Corrigé.** Enregistrer la nouvelle version et comparer le contenu avant de remplacer le lot. Un rejeu ordinaire, avec le fichier déjà déposé et sans écrasement, peut encore utiliser le contenu initial.

[Suite — Airflow et calendrier mensuel](06_airflow-et-calendrier.md)
