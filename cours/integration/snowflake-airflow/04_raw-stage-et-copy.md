# 04 · Dépôt, formats et provenance dans RAW

**Objectif.** Expliquer le passage d’un fichier à une table et ce qui permet de retrouver son origine.

Un **stage** désigne l’emplacement où les fichiers sont accessibles au chargement. Le transfert rend le fichier accessible dans le stage. La copie interprète son contenu et écrit les lignes dans une table. Le format de fichier précise la lecture des types ou des séparateurs. Dans Snowflake, `PUT` et `COPY INTO` correspondent à ces deux responsabilités. [Chargement avec COPY INTO](https://docs.snowflake.com/en/sql-reference/sql/copy-into-table)

Le Parquet du cas associe les valeurs à des colonnes nommées et typées. Pour le CSV de référence, l’ordre des colonnes et la présence de l’en-tête font partie du contrat. Les métadonnées de provenance conservent le nom du fichier, le numéro de ligne source et l’instant du scan. Ensemble, elles permettent de retrouver l’enregistrement à l’origine d’une décision qualité.

| Fichier | Cible logique | Lignes chargées | Lecture du relevé |
| --- | --- | ---: | --- |
| `orders_2025-01.parquet` | Commandes RAW | 4 | Deux versions de 101 sont visibles et 103 conserve son montant brut |
| `orders_2025-02.parquet` | Commandes RAW | 2 | Le code OTHER est conservé pour qualification |
| `channels.csv` | Référentiel RAW | 2 | WEB et STORE constituent les canaux connus |

Les valeurs métier anormales restent visibles dans cet exemple RAW parce que le fichier peut être lu et que les champs correspondent aux types attendus. Une erreur de lecture peut au contraire bloquer le chargement selon la politique choisie.

[Identités, rôles et privilèges](03_roles-et-authentification.md) **⇐** [PLAN](00_plan.md) **⇒** [Ingestion automatisée et rejeu](05_ingestion-python-et-rejeu.md)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/04_raw-stage-et-copy_quiz_01.md)
