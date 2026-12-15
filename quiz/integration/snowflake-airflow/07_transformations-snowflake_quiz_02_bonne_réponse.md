# Corrigé · Réconcilier les décisions et les lignes

[Lire le cours](../../../cours/integration/snowflake-airflow/07_transformations-snowflake.md)

**Bonne réponse** · A

- **A. Juste.** Trois acceptées, deux rejets métier et un doublon écarté. Les trois catégories reconstituent le volume brut et distinguent la non-conformité de la sélection entre versions.
- **B. Fausse.** Quatre acceptées, deux rejets métier et aucun doublon écarté. Ce décompte publie aussi l’ancienne version. La table de faits attend une seule ligne par commande retenue.
- **C. Fausse.** Trois acceptées, un rejet métier et deux doublons écartés. Les deux violations du contrat relèvent des rejets métier. Une seule ligne est écartée lors du classement des versions.
- **D. Fausse.** Trois acceptées, trois rejets métier et aucun doublon écarté. L’ancienne version respecte le contrat. Son exclusion vient du classement des versions valides.

[Lire la suite du cours](../../../cours/integration/snowflake-airflow/08_marts-et-qualite.md)
