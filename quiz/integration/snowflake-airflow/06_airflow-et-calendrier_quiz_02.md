# Suivre une dépendance après un échec

[Lire le cours](../../../cours/integration/snowflake-airflow/06_airflow-et-calendrier.md)

Le DAG détermine la période, charge le fichier, transforme et contrôle les lignes, puis publie. Chaque étape dépend du succès de la précédente. Le fichier du lot attendu est absent. Que doit montrer le journal de ce passage ?

Une seule proposition est juste.

- **A.** [La période a été déterminée, le chargement a réussi à vide et la publication a démarré.](06_airflow-et-calendrier_quiz_02_mauvaise_réponse.md)
- **B.** [La période a été déterminée, le chargement a échoué et la publication ne s’est pas déclenchée.](06_airflow-et-calendrier_quiz_02_bonne_réponse.md)
- **C.** [La période a été déterminée, le chargement a échoué et la transformation a démarré sur les données du passage précédent.](06_airflow-et-calendrier_quiz_02_mauvaise_réponse.md)
- **D.** [La période a été déterminée, le chargement a échoué et la publication a démarré sans passer par les contrôles.](06_airflow-et-calendrier_quiz_02_mauvaise_réponse.md)
