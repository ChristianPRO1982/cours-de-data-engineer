# Cours de data engineering

Ce dépôt rassemble des supports de formation en data engineering. Il sert à lire, rédiger et faire évoluer des cours spécialisés au format Markdown. Les requêtes, commandes et extraits de code servent d’exemples pédagogiques. Les manipulations qui nécessitent un environnement technique se font dans un environnement de pratique séparé.

## Choisir un cours

Les parcours sont rangés par thème sous `cours/<thème>/<cours>/`. Commence par `00_plan.md`, puis suis les chapitres numérotés lorsqu’il y en a.

- [Installer et valider une chaîne de données](cours/architecture/installation-chaine-de-donnees/00_plan.md) s’adresse aux personnes qui connaissent les bases de SQL et découvrent la mise en service d’une chaîne de données.
- [Transformer et fiabiliser des données avec dbt](cours/integration/dbt/00_plan.md) couvre les modèles SQL, les tests, la documentation, l’historisation et la CI/CD en 11 étapes.
- [Snowflake et Airflow · pipeline de commandes](cours/integration/snowflake-airflow/00_plan.md) propose cinq jours de pratique, du chargement des fichiers à l’exploitation des indicateurs.
- [Gouvernance des données RH dans Snowflake](cours/gouvernance/donnees-rh-snowflake/00_plan.md) propose trois jours de pratique sur le catalogue, les politiques d’accès, la conservation et l’audit.
- [Chaîne de données · parcours de fin de cycle](cours/projets/chaine-de-donnees-fin-de-cycle/00_plan.md) propose sept séances pour approfondir la modélisation, l’ETL, l’historisation, l’orchestration et l’exploitation, jusqu’à une soutenance blanche.

Les parcours se lisent séparément. Les supports Snowflake et Gouvernance RH contiennent les données fictives et les extraits nécessaires pour préparer leurs TP.

## Démarrer un cours avec un assistant IA

Choisis un dossier pour le cours. Pour un nouveau cours, tu peux créer un dossier vide. Copie le [prompt de départ](prompt.txt) dans une nouvelle conversation avec un assistant qui a accès au dépôt, comme Codex. Renseigne à la main le chemin relatif du dossier cible, puis précise le sujet, le public et ce que les apprenants doivent savoir faire à la fin.
