# Le rôle de chaque outil

[Lire le cours](../../../cours/integration/snowflake-airflow/00_plan.md)

Le traitement doit sélectionner un fichier mensuel, attendre la réussite de son chargement, puis calculer des indicateurs par mois et canal. Comment le parcours répartit-il ces responsabilités ?

Une seule proposition est juste.

- **A.** [Snowflake choisit le lot d’après l’heure de démarrage, et Airflow calcule les indicateurs après la copie.](00_plan_quiz_01_mauvaise_réponse.md)
- **B.** [Airflow enchaîne les tâches et calcule les indicateurs, et Snowflake conserve seulement les fichiers sources.](00_plan_quiz_01_mauvaise_réponse.md)
- **C.** [Snowflake enchaîne les tâches du lot, et Airflow stocke les lignes et calcule les indicateurs.](00_plan_quiz_01_mauvaise_réponse.md)
- **D.** [Airflow enchaîne les tâches du lot, et Snowflake stocke les lignes et calcule les indicateurs.](00_plan_quiz_01_bonne_réponse.md)
