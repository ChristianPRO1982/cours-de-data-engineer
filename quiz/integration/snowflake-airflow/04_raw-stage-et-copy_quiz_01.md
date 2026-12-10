# Du fichier déposé à la table

[Lire le cours](../../../cours/integration/snowflake-airflow/04_raw-stage-et-copy.md)

Le fichier `channels.csv` est déjà accessible dans le stage. La table RAW contient encore zéro ligne. Quelle action fait passer les deux canaux du fichier à la table ?

Une seule proposition est juste.

- **A.** [Exécuter `COPY INTO` vers la table RAW avec le format CSV convenu.](04_raw-stage-et-copy_quiz_01_bonne_réponse.md)
- **B.** [Définir le format CSV associé au stage et consigner la présence de l’en-tête.](04_raw-stage-et-copy_quiz_01_mauvaise_réponse.md)
- **C.** [Relever les numéros de ligne source et consigner l’instant du scan dans le stage.](04_raw-stage-et-copy_quiz_01_mauvaise_réponse.md)
- **D.** [Exécuter `PUT` vers le même stage en conservant l’en-tête du CSV.](04_raw-stage-et-copy_quiz_01_mauvaise_réponse.md)
