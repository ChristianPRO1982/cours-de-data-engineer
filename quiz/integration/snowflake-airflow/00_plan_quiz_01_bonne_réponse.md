# Corrigé · Le rôle de chaque outil

[Lire le cours](../../../cours/integration/snowflake-airflow/00_plan.md)

**Bonne réponse** · D

- **A. Fausse.** Snowflake choisit le lot d’après l’heure de démarrage, et Airflow calcule les indicateurs après la copie. Le chapitre sur Airflow associe le lot à l’intervalle de données. Le calcul des indicateurs se fait dans Snowflake.
- **B. Fausse.** Airflow enchaîne les tâches et calcule les indicateurs, et Snowflake conserve seulement les fichiers sources. Les indicateurs résultent de transformations dans Snowflake. Le DAG organise leur exécution.
- **C. Fausse.** Snowflake enchaîne les tâches du lot, et Airflow stocke les lignes et calcule les indicateurs. Cette répartition inverse les responsabilités de l’orchestrateur et de l’entrepôt dans le cas étudié.
- **D. Juste.** Airflow enchaîne les tâches du lot, et Snowflake stocke les lignes et calcule les indicateurs. Le plan confie le calendrier et les dépendances à Airflow. Snowflake prend en charge les données et leurs transformations.

[Question suivante](00_plan_quiz_02.md)
