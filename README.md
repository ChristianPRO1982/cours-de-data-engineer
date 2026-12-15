# Cours de data engineering

Ce dépôt rassemble des supports de lecture en data engineering, en complément des cours, TP et briefs d’un cursus. Chaque parcours explique les concepts à partir de cas fictifs, de schémas et de résultats commentés. Les courts extraits de code servent à illustrer une notion. Toute la lecture se fait dans les fichiers Markdown.

## Choisir un cours

Les parcours sont rangés par thème sous `cours/<thème>/<cours>/`. Commence par `00_plan.md`, puis suis les chapitres numérotés lorsqu’il y en a.

- [Architecture médaillon](cours/architecture/architecture-medaillon/00_plan.md) montre comment adapter les noms et le nombre de couches aux usages de la BI, du pilotage opérationnel et du RAG avec graphe de connaissances.
- [Transformer et fiabiliser des données avec dbt](cours/integration/dbt/00_plan.md) couvre les modèles SQL, les tests, la documentation, l’historisation et la CI/CD en 11 étapes.
- [Snowflake et Airflow · pipeline de commandes](cours/integration/snowflake-airflow/00_plan.md) explique le chargement, l’orchestration, la qualité et l’exploitation des indicateurs.
- [Gouvernance des données RH dans Snowflake](cours/gouvernance/donnees-rh-snowflake/00_plan.md) explique le catalogue, les politiques d’accès, la conservation et les preuves d’audit.
- [Chaîne de données · parcours de fin de cycle](cours/projets/chaine-de-donnees-fin-de-cycle/00_plan.md) relie la modélisation, l’ETL, l’historisation, l’orchestration et l’exploitation dans un même cas de lecture.

## Démarrer un cours avec un assistant IA

Choisis un dossier pour le cours. Pour un nouveau cours, tu peux créer un dossier vide. Copie le [prompt de départ](prompt.txt) dans une nouvelle conversation avec un assistant qui a accès au dépôt, comme Codex. Renseigne à la main le chemin relatif du dossier cible, puis précise le sujet, le public et ce que les apprenants doivent savoir expliquer à la fin.
