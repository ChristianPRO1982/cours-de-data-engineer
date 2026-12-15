# Corrigé · La première tâche en échec

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/04_airflow-et-diagnostic.md)

**Bonne réponse** · D

- **A. Fausse.** La copie échoue d’abord et empêche le chargement de se terminer. L’ordre des dépendances va du chargement vers la copie.
- **B. Fausse.** Le chargement réussit, puis la copie échoue en ouvrant le fichier absent. C’est le journal du chargement qui indique le fichier absent, et l’état de la copie signale un blocage en amont.
- **C. Fausse.** Les deux tâches échouent chacune en tentant de lire le fichier absent. `upstream_failed` indique que la copie attendait une étape en échec. Il ne décrit pas une erreur de lecture dans la copie.
- **D. Juste.** Le chargement est en échec à cause du fichier absent et bloque la copie. La première tâche porte l’état `failed` et son journal donne la cause. La copie dépend de sa réussite.

[Question suivante](04_airflow-et-diagnostic_quiz_02.md)
