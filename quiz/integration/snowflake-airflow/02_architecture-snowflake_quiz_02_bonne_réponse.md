# Corrigé · Retrouver la décision sur une version

[Lire le cours](../../../cours/integration/snowflake-airflow/02_architecture-snowflake.md)

**Bonne réponse** · D

- **A. Fausse.** `RAW.ORDERS`, qui conserve les enregistrements et leur provenance. RAW permet de retrouver les deux versions sources. Les décisions sont produites dans la couche intermédiaire.
- **B. Fausse.** `MARTS.FCT_ORDERS`, qui expose la ligne retenue par commande. La table de faits montre l’issue du traitement pour 101. L’ancienne ligne et sa décision se lisent dans la couche intermédiaire.
- **C. Fausse.** `STAGING.STG_ORDERS`, qui normalise les codes et déduit le mois. Le staging prépare les lignes. Le choix de la version et les motifs figurent dans les décisions.
- **D. Juste.** `INTERMEDIATE.ORDER_DECISIONS`, qui conserve une décision par ligne brute. Cette couche qualifie les lignes et départage les versions. Son grain permet de suivre le sort de chacune.

[Lire la suite du cours](../../../cours/integration/snowflake-airflow/03_roles-et-authentification.md)
