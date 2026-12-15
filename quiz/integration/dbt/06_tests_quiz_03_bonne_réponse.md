# Corrigé · Associer une règle au bon contrôle

[Lire le cours](../../../cours/integration/dbt/06_tests.md)

**Bonnes réponses** · B, D

- **A. Fausse.** Appliquer not_null à order_id pour repérer les identifiants répétés. Un identifiant peut être renseigné sur plusieurs lignes. not_null vérifie sa présence.
- **B. Juste.** Appliquer unique à order_id pour repérer les identifiants répétés. Le test d’unicité couvre les répétitions de la colonne contrôlée.
- **C. Fausse.** Appliquer unique à status pour repérer les statuts hors liste. Un statut hors liste peut apparaître une seule fois, et un statut autorisé peut se répéter. L’unicité contrôle la fréquence, tandis que la liste définit les valeurs admises.
- **D. Juste.** Appliquer accepted_values à status avec la liste paid, pending. Le test contrôle les valeurs de statut au regard de la liste déclarée.

[Lire la suite du cours](../../../cours/integration/dbt/07_documentation.md)
