# Corrigé · L’ordre des transformations

[Lire le cours](../../../cours/integration/dbt/05_dependances.md)

**Bonne réponse** · B

- **A. Fausse.** Lire la source déjà chargée, construire orders_by_status, puis construire stg_orders. La dépendance va de stg_orders vers son consommateur orders_by_status, qui utilise son résultat.
- **B. Juste.** Lire la source déjà chargée, construire stg_orders, puis construire orders_by_status. source() désigne la relation amont. Le ref() de l’agrégat enregistre sa dépendance envers le modèle de préparation.
- **C. Fausse.** Lire la source déjà chargée, puis construire les deux modèles en parallèle sans contrainte entre eux. Le ref() impose un ordre entre les deux constructions incluses dans cette validation.
- **D. Fausse.** Construire stg_orders, utiliser source() pour charger les commandes, puis construire orders_by_status. stg_orders lit une table déjà alimentée. source() référence cette entrée et ne déclenche pas son chargement.

[Question suivante](05_dependances_quiz_02.md)
