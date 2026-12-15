# Corrigé · Suivre une dépendance après un échec

[Lire le cours](../../../cours/integration/snowflake-airflow/06_airflow-et-calendrier.md)

**Bonne réponse** · B

- **A. Fausse.** La période a été déterminée, le chargement a réussi à vide et la publication a démarré. Le cas étudié traite le fichier attendu absent comme une erreur, distincte d’une copie réussie.
- **B. Juste.** La période a été déterminée, le chargement a échoué et la publication ne s’est pas déclenchée. Le fichier manquant fait échouer le chargement. La dépendance sur succès bloque ensuite la transformation et la publication.
- **C. Fausse.** La période a été déterminée, le chargement a échoué et la transformation a démarré sur les données du passage précédent. La transformation dépend ici du succès du chargement de ce passage.
- **D. Fausse.** La période a été déterminée, le chargement a échoué et la publication a démarré sans passer par les contrôles. La publication dépend de la réussite des contrôles. Le DAG ne prévoit pas de chemin qui saute cette étape.

[Lire la suite du cours](../../../cours/integration/snowflake-airflow/07_transformations-snowflake.md)
