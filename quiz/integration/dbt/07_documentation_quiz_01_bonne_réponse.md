# Corrigé · Retrouver l’origine d’un indicateur

[Lire le cours](../../../cours/integration/dbt/07_documentation.md)

**Bonne réponse** · A

- **A. Juste.** Retrouver les lignes paid dans stg_orders, remonter vers la source et vérifier l’unicité des identifiants parmi ces lignes. La fiche donne le sens du compteur. Le lineage indique où retrouver les lignes et l’examen de leur grain permet de distinguer deux lignes de deux commandes.
- **B. Fausse.** Suivre le lien vers incoming.orders et en déduire le caractère distinct des commandes à partir du graphe. Le graphe établit la provenance. L’unicité doit être vérifiée sur les identifiants des lignes comptées.
- **C. Fausse.** Vérifier que paid apparaît une seule fois dans orders_by_status et en déduire que les deux commandes sont distinctes. L’unicité du statut décrit le grain de l’agrégat. Deux lignes issues d’une même commande pourraient alimenter ce groupe.
- **D. Fausse.** Vérifier que la fiche mentionne order_count et prendre cette description comme preuve de l’unicité des commandes. La description précise que le compteur porte sur des lignes. Le contrôle du grain fournit la preuve d’unicité sur ces données.

[Lire la suite du cours](../../../cours/integration/dbt/08_macros.md)
