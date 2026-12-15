# Corrigé · Choisir la preuve pour une requête

[Lire le cours](../../../cours/integration/snowflake-airflow/10_suivi-snowflake-et-restitution.md)

**Bonne réponse** · C

- **A. Fausse.** L’historique de copie, qui donne le volume chargé dans les tables RAW. Le volume chargé renseigne sur l’ingestion. Le profil présente les opérations de calcul de la requête étudiée.
- **B. Fausse.** Le journal Airflow, qui indique le statut de la tâche qui a lancé la requête. Le statut renseigne sur l’exécution de la tâche. Il ne répartit pas le travail effectué entre les opérations Snowflake.
- **C. Juste.** Le profil de la requête concernée, qui décrit les étapes de cette exécution. Le profil éclaire une requête particulière et ses opérations, dont la lecture et l’agrégation.
- **D. Fausse.** La mesure horaire du warehouse, qui couvre la fenêtre où la requête a tourné. Cette mesure agrège l’activité de la fenêtre. Elle ne détaille pas les étapes de la requête.

[Retour au plan du cours](../../../cours/integration/snowflake-airflow/00_plan.md)
