# Corrigé · Trois contrôles avant publication

[Lire le cours](../../../cours/integration/dbt/00_plan.md)

**Bonnes réponses** · A, C, D

- **A. Juste.** Un graphe des dépendances qui montre les modèles situés en aval de la transformation. Les liens en aval permettent de repérer les modèles qui consomment son résultat.
- **B. Fausse.** Une fiche de cible qui décrit le schéma où les modèles de validation seront construits. La cible situe l’exécution. Le graphe montre les dépendances, et les tests établissent leurs constats respectifs.
- **C. Juste.** Un test de données qui vérifie les valeurs de statut de la relation construite. Le test applique la règle aux données présentes dans la relation.
- **D. Juste.** Un test unitaire qui compare le statut produit sur une ligne fictive au statut attendu. La comparaison entre sortie attendue et sortie obtenue vérifie la logique sur le cas fourni.

[Lire la suite du cours](../../../cours/integration/dbt/01_configuration.md)
