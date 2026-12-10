# Associer une règle au bon contrôle

[Lire le cours](../../../cours/integration/dbt/06_tests.md)

L’équipe veut vérifier deux règles sur stg_orders. Chaque order_id doit apparaître au plus une fois et chaque status doit appartenir à la liste paid, pending. Quels contrôles ciblent directement chacune de ces règles ?

Plusieurs propositions sont justes.

- **A.** [Appliquer not_null à order_id pour repérer les identifiants répétés.](06_tests_quiz_03_mauvaise_réponse.md)
- **B.** [Appliquer unique à order_id pour repérer les identifiants répétés.](06_tests_quiz_03_bonne_réponse.md)
- **C.** [Appliquer unique à status pour repérer les statuts hors liste.](06_tests_quiz_03_mauvaise_réponse.md)
- **D.** [Appliquer accepted_values à status avec la liste paid, pending.](06_tests_quiz_03_bonne_réponse.md)
