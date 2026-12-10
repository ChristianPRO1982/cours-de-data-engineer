# Choisir la dernière version valide

[Lire le cours](../../../cours/integration/snowflake-airflow/07_transformations-snowflake.md)

Dans un lot fictif, deux lignes concernent la commande 301. Celle de 10 h porte un montant de 20 € et respecte le contrat. Celle de 11 h porte −5 €, ce que le contrat interdit. Le pipeline écarte les lignes non conformes avant de classer les versions. Quelles décisions doit-il prendre ?

Une seule proposition est juste.

- **A.** [Écarter la version de 10 h comme doublon et rejeter celle de 11 h pour son montant.](07_transformations-snowflake_quiz_01_mauvaise_réponse.md)
- **B.** [Écarter la version de 10 h comme doublon et accepter celle de 11 h pour sa récence.](07_transformations-snowflake_quiz_01_mauvaise_réponse.md)
- **C.** [Accepter la version de 10 h et rejeter celle de 11 h pour son montant.](07_transformations-snowflake_quiz_01_bonne_réponse.md)
- **D.** [Accepter la version de 10 h et écarter celle de 11 h comme doublon.](07_transformations-snowflake_quiz_01_mauvaise_réponse.md)
