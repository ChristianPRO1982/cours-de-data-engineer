# Corrigé · Sélectionner le fichier en cas de retard

[Lire le cours](../../../cours/integration/snowflake-airflow/06_airflow-et-calendrier.md)

**Bonne réponse** · A

- **A. Juste.** `orders_2025-01.parquet`, car l’intervalle commence en janvier. Dans ce DAG mensuel, le début de l’intervalle désigne le mois du lot.
- **B. Fausse.** `orders_2025-02.parquet`, car l’intervalle se termine en février. La fin de l’intervalle marque ici le début d’éligibilité. La sélection du lot repose sur son début.
- **C. Fausse.** Aucun fichier, car l’exécution démarre après février. Un traitement retardé conserve son intervalle. Ce retard ne change pas le fichier attendu.
- **D. Fausse.** `orders_2025-03.parquet`, car l’exécution démarre en mars. Le démarrage réel reflète le moment où le traitement s’exécute. Le calendrier fixe séparément la période des données.

[Question suivante](06_airflow-et-calendrier_quiz_02.md)
