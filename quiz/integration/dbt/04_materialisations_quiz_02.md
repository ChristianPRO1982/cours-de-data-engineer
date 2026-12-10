# Une vue par défaut, une table pour un modèle

[Lire le cours](../../../cours/integration/dbt/04_materialisations.md)

Le projet fixe view par défaut. Le modèle SQL stg_orders contient config(materialized='table') et sa requête sélectionne les trois commandes de l’exemple. Quel résultat le cours permet-il de prévoir après construction ?

Une seule proposition est juste.

- **A.** [Une table contenant une ligne par statut distinct.](04_materialisations_quiz_02_mauvaise_réponse.md)
- **B.** [Une vue contenant les trois commandes.](04_materialisations_quiz_02_mauvaise_réponse.md)
- **C.** [Une table contenant les trois commandes.](04_materialisations_quiz_02_bonne_réponse.md)
- **D.** [Une table contenant seulement les commandes modifiées depuis la dernière construction.](04_materialisations_quiz_02_mauvaise_réponse.md)
