# Corrigé · Interpréter le résultat d’un test de données

[Lire le cours](../../../cours/integration/dbt/06_tests.md)

**Bonne réponse** · B

- **A. Fausse.** Les commandes 101 et 102. Zéro est accepté puisque le seuil est strictement inférieur à zéro. Le montant NULL satisfait la deuxième condition.
- **B. Juste.** Les commandes 101 et 103. 101 vérifie la condition de montant négatif et 103 vérifie la condition IS NULL. Ces deux lignes violent la règle.
- **C. Fausse.** La commande 102 seule. La requête renvoie les violations, alors qu’un montant de 0 € respecte la règle.
- **D. Fausse.** La commande 101 seule. Ce résultat correspondrait à un test limité aux montants négatifs. Le test fourni couvre aussi les montants absents.

[Question suivante](06_tests_quiz_02.md)
