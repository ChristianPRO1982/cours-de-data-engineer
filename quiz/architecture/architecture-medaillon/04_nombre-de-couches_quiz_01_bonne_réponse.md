# Corrigé · Un étage avec une responsabilité propre

[Lire le cours](../../../cours/architecture/architecture-medaillon/04_nombre-de-couches.md)

**Bonne réponse** · A

- **A. Juste.** Publier un référentiel client commun après la préparation par source et avant les produits métier. Le référentiel définit une identité réutilisable et l’équipe dédiée peut y corriger une correspondance pour les deux produits.
- **B. Fausse.** Publier le référentiel client après les deux produits en utilisant leurs totaux comme base de rapprochement. Des totaux de restitution ont perdu le détail requis pour rapprocher W18 et M60. Le référentiel doit pouvoir fournir ce lien aux produits.
- **C. Fausse.** Établir la correspondance dans les données reçues et y remplacer les identifiants du site et des magasins. La couche reçue sert à retrouver les identifiants d’origine. La correspondance est une règle appliquée ensuite.
- **D. Fausse.** Publier une table de correspondance dans chaque produit et laisser chaque métier corriger ses clients. Deux décisions indépendantes peuvent attribuer deux identités différentes à la même personne. Le cas prévoit une responsabilité commune.

[Question suivante](04_nombre-de-couches_quiz_02.md)
