# Un étage avec une responsabilité propre

[Lire le cours](../../../cours/architecture/architecture-medaillon/04_nombre-de-couches.md)

Les données du site et des magasins sont déjà préparées par source. Le commerce et le support ont tous deux besoin de savoir si le profil web W18 et la carte magasin M60 désignent la même personne. Une équipe dédiée valide et corrige ces correspondances. Quel découpage traduit cette responsabilité ?

Une seule proposition est juste.

- **A.** [Publier un référentiel client commun après la préparation par source et avant les produits métier.](04_nombre-de-couches_quiz_01_bonne_réponse.md)
- **B.** [Publier le référentiel client après les deux produits en utilisant leurs totaux comme base de rapprochement.](04_nombre-de-couches_quiz_01_mauvaise_réponse.md)
- **C.** [Établir la correspondance dans les données reçues et y remplacer les identifiants du site et des magasins.](04_nombre-de-couches_quiz_01_mauvaise_réponse.md)
- **D.** [Publier une table de correspondance dans chaque produit et laisser chaque métier corriger ses clients.](04_nombre-de-couches_quiz_01_mauvaise_réponse.md)
