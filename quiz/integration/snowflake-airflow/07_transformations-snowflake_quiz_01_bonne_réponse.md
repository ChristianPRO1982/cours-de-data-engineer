# Corrigé · Choisir la dernière version valide

[Lire le cours](../../../cours/integration/snowflake-airflow/07_transformations-snowflake.md)

**Bonne réponse** · C

- **A. Fausse.** Écarter la version de 10 h comme doublon et rejeter celle de 11 h pour son montant. Ce résultat ferait primer le classement avant la validation. La version de 11 h est exclue avant de comparer les versions.
- **B. Fausse.** Écarter la version de 10 h comme doublon et accepter celle de 11 h pour sa récence. La récence départage les versions valides. Elle n’annule pas une violation du contrat.
- **C. Juste.** Accepter la version de 10 h et rejeter celle de 11 h pour son montant. Le contrôle métier intervient avant le classement. La version de 10 h est la dernière parmi les versions valides.
- **D. Fausse.** Accepter la version de 10 h et écarter celle de 11 h comme doublon. La version de 11 h reçoit un rejet métier pour montant invalide. Le statut de doublon concerne le classement des lignes valides.

[Question suivante](07_transformations-snowflake_quiz_02.md)
