# Corrigé · Vérifier la période du lot

[Lire le cours](../../../cours/integration/snowflake-airflow/01_audit-des-sources.md)

**Bonne réponse** · B

- **A. Fausse.** Classer la ligne en janvier puisque le nom du fichier fixe aussi la date métier. Le mois déclaré et la date de commande sont deux informations distinctes. Le nom du fichier sert à vérifier la concordance.
- **B. Juste.** Signaler un écart entre le mois déclaré par le fichier et la date de commande. Dans ce flux, le contrat impose que la date de commande concorde avec le mois annoncé par le nom du fichier.
- **C. Fausse.** Classer la ligne en février et considérer le fichier conforme puisque la date est renseignée. Une date renseignée permet de faire le contrôle. Ici, sa valeur contredit le mois déclaré.
- **D. Fausse.** Reporter le contrôle du mois à la vérification du type Parquet de la colonne. Une date peut respecter le type attendu tout en violant une règle métier sur le mois.

[Lire la suite du cours](../../../cours/integration/snowflake-airflow/02_architecture-snowflake.md)
