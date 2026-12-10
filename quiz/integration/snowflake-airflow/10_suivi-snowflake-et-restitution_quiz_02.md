# Choisir la preuve pour une requête

[Lire le cours](../../../cours/integration/snowflake-airflow/10_suivi-snowflake-et-restitution.md)

Plusieurs requêtes ont utilisé le même warehouse au cours de l’heure. L’équipe cherche à comprendre la part de lecture et d’agrégation dans l’exécution d’une requête précise. Quel relevé lui faut-il ?

Une seule proposition est juste.

- **A.** [L’historique de copie, qui donne le volume chargé dans les tables RAW.](10_suivi-snowflake-et-restitution_quiz_02_mauvaise_réponse.md)
- **B.** [Le journal Airflow, qui indique le statut de la tâche qui a lancé la requête.](10_suivi-snowflake-et-restitution_quiz_02_mauvaise_réponse.md)
- **C.** [Le profil de la requête concernée, qui décrit les étapes de cette exécution.](10_suivi-snowflake-et-restitution_quiz_02_bonne_réponse.md)
- **D.** [La mesure horaire du warehouse, qui couvre la fenêtre où la requête a tourné.](10_suivi-snowflake-et-restitution_quiz_02_mauvaise_réponse.md)
