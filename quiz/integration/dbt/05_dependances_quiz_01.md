# L’ordre des transformations

[Lire le cours](../../../cours/integration/dbt/05_dependances.md)

stg_orders lit source('incoming', 'orders') et orders_by_status lit ref('stg_orders'). Une validation inclut les deux modèles. Quel ordre respecte la chaîne de dépendances ?

Une seule proposition est juste.

- **A.** [Lire la source déjà chargée, construire orders_by_status, puis construire stg_orders.](05_dependances_quiz_01_mauvaise_réponse.md)
- **B.** [Lire la source déjà chargée, construire stg_orders, puis construire orders_by_status.](05_dependances_quiz_01_bonne_réponse.md)
- **C.** [Lire la source déjà chargée, puis construire les deux modèles en parallèle sans contrainte entre eux.](05_dependances_quiz_01_mauvaise_réponse.md)
- **D.** [Construire stg_orders, utiliser source() pour charger les commandes, puis construire orders_by_status.](05_dependances_quiz_01_mauvaise_réponse.md)
