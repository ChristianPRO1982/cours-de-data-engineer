# Des statuts bruts aux statuts normalisés

[Lire le cours](../../../cours/integration/dbt/03_premier-modele.md)

La source contient 101 avec le statut « PAID » entouré d’espaces, 102 avec « pending » et 103 avec « PAID » sans espaces. Le modèle sélectionne l’identifiant et calcule lower(trim(status)), sans filtre ni agrégat. Quel résultat produit-il ?

Une seule proposition est juste.

- **A.** [La sortie contient deux lignes, une pour paid et une pour pending.](03_premier-modele_quiz_01_mauvaise_réponse.md)
- **B.** [101 conserve les espaces autour de paid, 103 a le statut paid et 102 a le statut pending.](03_premier-modele_quiz_01_mauvaise_réponse.md)
- **C.** [101 et 103 ont le statut PAID, et 102 a le statut pending.](03_premier-modele_quiz_01_mauvaise_réponse.md)
- **D.** [101 et 103 ont le statut paid, et 102 a le statut pending.](03_premier-modele_quiz_01_bonne_réponse.md)
