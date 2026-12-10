# Effet de la suspension du calcul

[Lire le cours](../../../cours/integration/snowflake-airflow/02_architecture-snowflake.md)

Le warehouse utilisé pour analyser `FCT_ORDERS` est suspendu. Un analyste dispose déjà des droits de lecture sur la table. Que peut-on affirmer ?

Une seule proposition est juste.

- **A.** [Les données deviennent lisibles par tout rôle pouvant utiliser un autre warehouse actif.](02_architecture-snowflake_quiz_01_mauvaise_réponse.md)
- **B.** [Les données doivent être rechargées avant de pouvoir être interrogées depuis un autre warehouse.](02_architecture-snowflake_quiz_01_mauvaise_réponse.md)
- **C.** [Les données persistent, et l’analyste peut les interroger avec un warehouse actif qu’il est autorisé à utiliser.](02_architecture-snowflake_quiz_01_bonne_réponse.md)
- **D.** [Les données persistent, mais seul le warehouse utilisé pour les publier peut les interroger.](02_architecture-snowflake_quiz_01_mauvaise_réponse.md)
