# Corrigé · Vérifier le grain annoncé

[Lire le cours](../../../cours/integration/dbt/03_premier-modele.md)

**Bonnes réponses** · A, C

- **A. Juste.** La projection produit trois lignes, dont deux pour 102. La projection conserve chaque ligne source, y compris les occurrences répétées d’une même clé.
- **B. Fausse.** Un contrôle de présence sur order_id suffit à valider le grain annoncé pour ces lignes. Les trois lignes ont un identifiant renseigné. La présence de la clé et son unicité vérifient deux propriétés distinctes.
- **C. Juste.** Un contrôle d’unicité sur order_id permet de détecter la répétition de 102. L’unicité vérifie la clé du grain visé sur les données observées.
- **D. Fausse.** La normalisation combine les deux lignes de 102 si elles obtiennent le même statut. La normalisation change la valeur du statut. La requête ne contient aucune opération qui fusionne les lignes.

[Lire la suite du cours](../../../cours/integration/dbt/04_materialisations.md)
