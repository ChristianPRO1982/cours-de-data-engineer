# La première tâche en échec

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/04_airflow-et-diagnostic.md)

Le DAG exécute `charger_oltp` avant `copier_olap`. Pour un lot, Airflow indique `failed` sur `charger_oltp` et `upstream_failed` sur `copier_olap`. Le journal de `charger_oltp` signale un fichier `clients.csv` absent. Quel diagnostic concorde avec ces traces ?

Une seule proposition est juste.

- **A.** [La copie échoue d’abord et empêche le chargement de se terminer.](04_airflow-et-diagnostic_quiz_01_mauvaise_réponse.md)
- **B.** [Le chargement réussit, puis la copie échoue en ouvrant le fichier absent.](04_airflow-et-diagnostic_quiz_01_mauvaise_réponse.md)
- **C.** [Les deux tâches échouent chacune en tentant de lire le fichier absent.](04_airflow-et-diagnostic_quiz_01_mauvaise_réponse.md)
- **D.** [Le chargement est en échec à cause du fichier absent et bloque la copie.](04_airflow-et-diagnostic_quiz_01_bonne_réponse.md)
