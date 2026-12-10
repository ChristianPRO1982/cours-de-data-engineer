# De la relance à la preuve de reprise

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/04_airflow-et-diagnostic.md)

Le chargement d’un lot échoue et laisse `.ready` dans le dépôt. Après correction, le lot est rejoué. Le DAG remplace `.ready` par `.done` après la réussite des contrôles. Quel relevé montre à la fois que le rejeu a réussi et que le lot porte l’état publié attendu ?

Une seule proposition est juste.

- **A.** [Le rejeu est en `running` et `.ready` est présent.](04_airflow-et-diagnostic_quiz_02_mauvaise_réponse.md)
- **B.** [Le rejeu est en `success` et seul `.ready` est présent.](04_airflow-et-diagnostic_quiz_02_mauvaise_réponse.md)
- **C.** [La première tentative est en `failed` et `.done` est présent.](04_airflow-et-diagnostic_quiz_02_mauvaise_réponse.md)
- **D.** [Le rejeu est en `success` et `.done` est présent.](04_airflow-et-diagnostic_quiz_02_bonne_réponse.md)
