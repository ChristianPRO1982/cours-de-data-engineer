# Retrouver l’origine d’un indicateur

[Lire le cours](../../../cours/integration/dbt/07_documentation.md)

La fiche de orders_by_status indique une ligne par statut, un order_count calculé en comptant les lignes de stg_orders et une source incoming.orders. L’agrégat affiche paid avec order_count = 2. Quelle démarche permet d’expliquer ce résultat et de vérifier s’il représente deux commandes distinctes ?

Une seule proposition est juste.

- **A.** [Retrouver les lignes paid dans stg_orders, remonter vers la source et vérifier l’unicité des identifiants parmi ces lignes.](07_documentation_quiz_01_bonne_réponse.md)
- **B.** [Suivre le lien vers incoming.orders et en déduire le caractère distinct des commandes à partir du graphe.](07_documentation_quiz_01_mauvaise_réponse.md)
- **C.** [Vérifier que paid apparaît une seule fois dans orders_by_status et en déduire que les deux commandes sont distinctes.](07_documentation_quiz_01_mauvaise_réponse.md)
- **D.** [Vérifier que la fiche mentionne order_count et prendre cette description comme preuve de l’unicité des commandes.](07_documentation_quiz_01_mauvaise_réponse.md)
