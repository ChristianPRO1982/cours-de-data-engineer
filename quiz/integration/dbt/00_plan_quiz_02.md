# Trois contrôles avant publication

[Lire le cours](../../../cours/integration/dbt/00_plan.md)

Une modification change la règle qui convertit les statuts bruts. L’équipe veut vérifier la logique sur un cas fictif, contrôler les données construites et connaître les modèles qui dépendent de la transformation. Quels éléments répondent directement à l’un de ces besoins ?

Plusieurs propositions sont justes.

- **A.** [Un graphe des dépendances qui montre les modèles situés en aval de la transformation.](00_plan_quiz_02_bonne_réponse.md)
- **B.** [Une fiche de cible qui décrit le schéma où les modèles de validation seront construits.](00_plan_quiz_02_mauvaise_réponse.md)
- **C.** [Un test de données qui vérifie les valeurs de statut de la relation construite.](00_plan_quiz_02_bonne_réponse.md)
- **D.** [Un test unitaire qui compare le statut produit sur une ligne fictive au statut attendu.](00_plan_quiz_02_bonne_réponse.md)
