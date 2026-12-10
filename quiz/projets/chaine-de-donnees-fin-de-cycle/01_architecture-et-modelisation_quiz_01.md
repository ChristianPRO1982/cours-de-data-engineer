# Une jointure au grain de la vente

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/01_architecture-et-modelisation.md)

La vente V101 vaut 24 € et porte la clé produit PR201. La dimension produit contient PR101 et PR201 pour le même identifiant métier P10. Si chaque ligne jointe contribue pour 24 € à la somme, quel résultat obtient-on avec une jointure sur P10, puis avec une jointure sur la clé produit PR201 ?

Une seule proposition est juste.

- **A.** [24 € avec P10, puis 48 € avec PR201.](01_architecture-et-modelisation_quiz_01_mauvaise_réponse.md)
- **B.** [48 € dans les deux cas, puisque P10 possède deux versions.](01_architecture-et-modelisation_quiz_01_mauvaise_réponse.md)
- **C.** [48 € avec P10, puis 24 € avec PR201.](01_architecture-et-modelisation_quiz_01_bonne_réponse.md)
- **D.** [24 € dans les deux cas, puisque V101 a un identifiant unique.](01_architecture-et-modelisation_quiz_01_mauvaise_réponse.md)
