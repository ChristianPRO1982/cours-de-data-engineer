# Deux sorties dans une même couche

[Lire le cours](../../../cours/architecture/architecture-medaillon/04_nombre-de-couches.md)

Un socle de ventes contient les commandes et les factures consolidées. Le produit commerce publie chaque matin les prises de commandes. Le produit finance publie une version validée de la facturation nette à la clôture. Les deux lisent directement le socle. Quelle représentation respecte ces dépendances et informe les utilisateurs ?

Une seule proposition est juste.

- **A.** [Un socle suivi d’une couche de publication BI qui contient deux produits nommés par usage.](04_nombre-de-couches_quiz_02_bonne_réponse.md)
- **B.** [Un socle suivi d’une couche finance, puis d’une couche commerce qui reprend les clôtures validées.](04_nombre-de-couches_quiz_02_mauvaise_réponse.md)
- **C.** [Un socle suivi d’une couche commerce, puis d’une couche finance qui calcule ses chiffres depuis le commerce.](04_nombre-de-couches_quiz_02_mauvaise_réponse.md)
- **D.** [Un socle suivi d’un produit unique qui partage une mesure et une cadence de publication entre les deux métiers.](04_nombre-de-couches_quiz_02_mauvaise_réponse.md)
