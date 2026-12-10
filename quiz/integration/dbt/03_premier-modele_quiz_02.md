# Vérifier le grain annoncé

[Lire le cours](../../../cours/integration/dbt/03_premier-modele.md)

stg_orders vise une ligne par commande. Sa requête sélectionne order_id et normalise le statut sans filtre, jointure ni dédoublonnage. La source contient une ligne pour 101 et deux pour 102. Quelles affirmations sont justes ?

Plusieurs propositions sont justes.

- **A.** [La projection produit trois lignes, dont deux pour 102.](03_premier-modele_quiz_02_bonne_réponse.md)
- **B.** [Un contrôle de présence sur order_id suffit à valider le grain annoncé pour ces lignes.](03_premier-modele_quiz_02_mauvaise_réponse.md)
- **C.** [Un contrôle d’unicité sur order_id permet de détecter la répétition de 102.](03_premier-modele_quiz_02_bonne_réponse.md)
- **D.** [La normalisation combine les deux lignes de 102 si elles obtiennent le même statut.](03_premier-modele_quiz_02_mauvaise_réponse.md)
