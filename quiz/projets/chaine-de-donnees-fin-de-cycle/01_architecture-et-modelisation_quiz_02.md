# Du fait au libellé de catégorie

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/01_architecture-et-modelisation.md)

Le modèle en flocon relie `fct_ventes.produit_sk` à `dim_produit.produit_sk`, puis `dim_produit.categorie_id` à `dim_categorie.categorie_id`. La dimension produit peut contenir plusieurs versions d’un même produit. Quel chemin permet de lire le libellé de catégorie pour une vente ?

Une seule proposition est juste.

- **A.** [Joindre la version du produit, puis lire le libellé dans cette même dimension.](01_architecture-et-modelisation_quiz_02_mauvaise_réponse.md)
- **B.** [Joindre toutes les versions du produit, puis la catégorie par `categorie_id`.](01_architecture-et-modelisation_quiz_02_mauvaise_réponse.md)
- **C.** [Joindre la version du produit, puis la catégorie par `categorie_id`.](01_architecture-et-modelisation_quiz_02_bonne_réponse.md)
- **D.** [Joindre la catégorie directement par `produit_sk`, puis lire son libellé.](01_architecture-et-modelisation_quiz_02_mauvaise_réponse.md)
