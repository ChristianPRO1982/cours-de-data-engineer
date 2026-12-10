# Retrouver la décision sur une version

[Lire le cours](../../../cours/integration/snowflake-airflow/02_architecture-snowflake.md)

La commande 101 apparaît deux fois dans les données brutes, avec des montants de 20 € et 24 €. La table de faits expose la version de 24 €. Quel objet permet de lire la décision prise sur chacune des deux lignes ?

Une seule proposition est juste.

- **A.** [`RAW.ORDERS`, qui conserve les enregistrements et leur provenance.](02_architecture-snowflake_quiz_02_mauvaise_réponse.md)
- **B.** [`MARTS.FCT_ORDERS`, qui expose la ligne retenue par commande.](02_architecture-snowflake_quiz_02_mauvaise_réponse.md)
- **C.** [`STAGING.STG_ORDERS`, qui normalise les codes et déduit le mois.](02_architecture-snowflake_quiz_02_mauvaise_réponse.md)
- **D.** [`INTERMEDIATE.ORDER_DECISIONS`, qui conserve une décision par ligne brute.](02_architecture-snowflake_quiz_02_bonne_réponse.md)
