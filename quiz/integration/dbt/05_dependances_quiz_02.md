# Compter par statut

[Lire le cours](../../../cours/integration/dbt/05_dependances.md)

stg_orders contient trois lignes, 101 et 103 avec paid, et 102 avec pending. orders_by_status exécute count(*) avec group by status. Comment lire le résultat ?

Une seule proposition est juste.

- **A.** [Trois lignes, avec un compte de 1 pour chacune des commandes.](05_dependances_quiz_02_mauvaise_réponse.md)
- **B.** [Deux lignes, avec un compte de 1 pour chaque statut distinct.](05_dependances_quiz_02_mauvaise_réponse.md)
- **C.** [Deux lignes, avec un compte de 2 pour paid et de 1 pour pending.](05_dependances_quiz_02_bonne_réponse.md)
- **D.** [Une ligne, avec un compte total de 3 tous statuts confondus.](05_dependances_quiz_02_mauvaise_réponse.md)
