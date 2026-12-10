# Vérifier la normalisation sur une entrée fictive

[Lire le cours](../../../cours/integration/dbt/06_tests.md)

Une entrée fictive contient une commande dont le statut PAID est entouré d’espaces. Le résultat attendu est paid. Quel contrôle isole directement cette règle de transformation ?

Une seule proposition est juste.

- **A.** [Construire un test unitaire qui compare le statut obtenu pour cette entrée au statut attendu paid.](06_tests_quiz_02_bonne_réponse.md)
- **B.** [Ajouter un test de présence sur status à la relation construite.](06_tests_quiz_02_mauvaise_réponse.md)
- **C.** [Ajouter un test d’unicité sur order_id à la relation construite.](06_tests_quiz_02_mauvaise_réponse.md)
- **D.** [Ajouter un test de valeurs acceptées sur la relation construite lors d’un chargement courant.](06_tests_quiz_02_mauvaise_réponse.md)
