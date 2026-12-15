# Corrigé · Vérifier la normalisation sur une entrée fictive

[Lire le cours](../../../cours/integration/dbt/06_tests.md)

**Bonne réponse** · A

- **A. Juste.** Construire un test unitaire qui compare le statut obtenu pour cette entrée au statut attendu paid. Un test unitaire vérifie la logique avec une entrée et une sortie attendue définies.
- **B. Fausse.** Ajouter un test de présence sur status à la relation construite. Un statut renseigné peut conserver ses espaces ou ses majuscules. Le contrôle de présence porte sur une autre propriété.
- **C. Fausse.** Ajouter un test d’unicité sur order_id à la relation construite. La clé peut être unique quelle que soit la casse du statut. L’unicité vérifie le grain.
- **D. Fausse.** Ajouter un test de valeurs acceptées sur la relation construite lors d’un chargement courant. Ce test contrôle les valeurs présentes à ce moment-là. L’entrée fictive garantit que le cas avec espaces et majuscules est exercé.

[Question suivante](06_tests_quiz_03.md)
