# Sélectionner le fichier en cas de retard

[Lire le cours](../../../cours/integration/snowflake-airflow/06_airflow-et-calendrier.md)

Une exécution couvre l’intervalle UTC du 1er janvier au 1er février 2025. Elle démarre le 4 mars. Le pipeline associe chaque lot au début de son intervalle. Quel fichier doit-il sélectionner ?

Une seule proposition est juste.

- **A.** [`orders_2025-01.parquet`, car l’intervalle commence en janvier.](06_airflow-et-calendrier_quiz_01_bonne_réponse.md)
- **B.** [`orders_2025-02.parquet`, car l’intervalle se termine en février.](06_airflow-et-calendrier_quiz_01_mauvaise_réponse.md)
- **C.** [Aucun fichier, car l’exécution démarre après février.](06_airflow-et-calendrier_quiz_01_mauvaise_réponse.md)
- **D.** [`orders_2025-03.parquet`, car l’exécution démarre en mars.](06_airflow-et-calendrier_quiz_01_mauvaise_réponse.md)
