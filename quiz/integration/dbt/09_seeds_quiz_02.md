# Lire une jointure vers un référentiel

[Lire le cours](../../../cours/integration/dbt/09_seeds.md)

Une jointure gauche part des commandes 101 et 103 de statut paid et de la commande 102 de statut pending. Le référentiel contient deux lignes paid, l’une avec le libellé « Payée » et l’autre avec « Réglée », et aucune ligne pending. Qu’observe-t-on ?

Une seule proposition est juste.

- **A.** [Cinq lignes, dont deux pour 101, deux pour 103 et une pour 102 avec le libellé « Payée ».](09_seeds_quiz_02_mauvaise_réponse.md)
- **B.** [Trois lignes, dont une par commande, avec un libellé NULL pour 102.](09_seeds_quiz_02_mauvaise_réponse.md)
- **C.** [Cinq lignes, dont deux pour 101, deux pour 103 et une pour 102 avec un libellé NULL.](09_seeds_quiz_02_bonne_réponse.md)
- **D.** [Quatre lignes, dont deux pour 101 et deux pour 103, et aucune pour 102.](09_seeds_quiz_02_mauvaise_réponse.md)
