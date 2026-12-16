# Cours de data engineering

Ce dépôt rassemble des supports de lecture en data engineering, en complément des cours, TP et briefs d’un cursus. Chaque parcours explique les concepts à partir de cas fictifs, de schémas et de résultats commentés. Les courts extraits de code servent à illustrer une notion. Toute la lecture se fait dans les fichiers Markdown.

## Choisir un cours

Les parcours sont rangés par thème sous `cours/<thème>/<cours>/`. Commence par `00_plan.md`, puis suis les chapitres numérotés lorsqu’il y en a.

### Parcours conseillé pour suivre un pipeline de données

1. [Architecture médaillon](cours/architecture/architecture-medaillon/00_plan.md) donne les repères pour organiser une chaîne en couches et adapter le découpage à ses usages.
2. [Snowflake et Airflow · pipeline de commandes](cours/integration/snowflake-airflow/00_plan.md) rend ces repères concrets en suivant les données de leur réception à la publication des indicateurs. Snowflake stocke et transforme les données. Airflow organise le déroulement des traitements.
3. [Transformer et fiabiliser des données avec dbt](cours/integration/dbt/00_plan.md) suit trois commandes de la source à l’indicateur publié pour expliquer les choix de modélisation, d’actualisation et de contrôle.
4. [Chaîne de données · parcours de fin de cycle](cours/projets/chaine-de-donnees-fin-de-cycle/00_plan.md) réunit la modélisation, l’ETL, l’historisation, l’orchestration et l’exploitation dans un même cas de lecture.

### Approfondissements

- [Gouvernance des données RH dans Snowflake](cours/gouvernance/donnees-rh-snowflake/00_plan.md) prolonge le parcours Snowflake et Airflow en examinant les droits d’accès, la conservation des données et les preuves d’audit dans un entrepôt.
- [Modélisation sémantique](cours/organisation-des-connaissances/modelisation-semantique/00_plan.md) prolonge l’exemple de graphe de connaissances du cours sur l’architecture médaillon. Un catalogue fictif permet de comparer le glossaire, la taxonomie, le thésaurus, l’ontologie et le graphe de connaissances.

## Démarrer un cours avec un assistant IA

1. Copie le [prompt de cours magistral](prompt_cours.md) dans une conversation avec un assistant qui a accès au dépôt. Précise le sujet, le public et ce que les apprenants doivent savoir expliquer. L’assistant cherche d’abord un thème existant, propose un dossier et un plan de lecture, puis rédige le cours et actualise le catalogue après validation.
2. Une fois le cours terminé, copie le [prompt de quiz](prompt_quiz.md) dans la même conversation. L’assistant reprend le cours qui vient d’être rédigé, génère les QCM dans son dossier miroir sous `quiz/` et ajoute les liens « Faire le quiz » aux supports.

## Vérifier les fichiers Markdown

Depuis la racine du dépôt, lance `python3 scripts/verifier_markdown.py` avec Python 3.9 ou une version ultérieure. Le script contrôle les titres, les destinations des liens et des images relatifs, la présence de chaque cours dans le catalogue et la structure des séries de quiz. Il indique l’emplacement des erreurs et retourne un code non nul si un contrôle échoue.
