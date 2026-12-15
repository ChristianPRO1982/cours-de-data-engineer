# Corrigé · Garder le même filtre pour un indicateur

[Lire le cours](../../../cours/integration/snowflake-airflow/09_analyse-metier-sql.md)

**Bonne réponse** · B

- **A. Fausse.** Additionner 24 € et 30 €, puis diviser par les trois commandes, soit 18 €. Le numérateur est filtré sur WEB mais le dénominateur inclut STORE.
- **B. Juste.** Additionner 24 € et 30 €, puis diviser par deux commandes WEB, soit 27 €. En filtrant le mart sur WEB, les deux sommes portent sur les mêmes lignes.
- **C. Fausse.** Prendre le total WEB de février et le diviser par deux commandes WEB, soit 15 €. Le numérateur porte uniquement sur février et le dénominateur compte WEB sur les deux mois.
- **D. Fausse.** Additionner 16 €, 24 € et 30 €, puis diviser par deux commandes WEB, soit 35 €. Le numérateur inclut STORE alors que le dénominateur compte uniquement WEB.

[Lire la suite du cours](../../../cours/integration/snowflake-airflow/10_suivi-snowflake-et-restitution.md)
