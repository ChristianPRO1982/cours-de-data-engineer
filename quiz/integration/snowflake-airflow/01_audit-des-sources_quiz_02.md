# Vérifier la période du lot

[Lire le cours](../../../cours/integration/snowflake-airflow/01_audit-des-sources.md)

Une commande date du 2 février 2025 et figure dans `orders_2025-01.parquet`. Le montant et le code du canal respectent le contrat. Quel résultat doit donner l’audit ?

Une seule proposition est juste.

- **A.** [Classer la ligne en janvier puisque le nom du fichier fixe aussi la date métier.](01_audit-des-sources_quiz_02_mauvaise_réponse.md)
- **B.** [Signaler un écart entre le mois déclaré par le fichier et la date de commande.](01_audit-des-sources_quiz_02_bonne_réponse.md)
- **C.** [Classer la ligne en février et considérer le fichier conforme puisque la date est renseignée.](01_audit-des-sources_quiz_02_mauvaise_réponse.md)
- **D.** [Reporter le contrôle du mois à la vérification du type Parquet de la colonne.](01_audit-des-sources_quiz_02_mauvaise_réponse.md)
