# Ce que contient une archive

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/06_sauvegarde-et-restauration.md)

L’archive complète contient toute la base OLAP, avec `mart.fct_ventes` et les snapshots. L’archive partielle contient uniquement le schéma `snapshots`. Les deux archives sont créées après la publication de V101 et V102, puis restaurées dans deux bases de test distinctes. Quel résultat correspond aux périmètres annoncés ?

Une seule proposition est juste.

- **A.** [Les snapshots et la table de faits sont dans les deux bases.](06_sauvegarde-et-restauration_quiz_01_mauvaise_réponse.md)
- **B.** [Les snapshots sont dans les deux bases, et la table de faits est dans la restauration complète.](06_sauvegarde-et-restauration_quiz_01_bonne_réponse.md)
- **C.** [Les snapshots sont uniquement dans la restauration partielle, et la table de faits uniquement dans la complète.](06_sauvegarde-et-restauration_quiz_01_mauvaise_réponse.md)
- **D.** [La table de faits est dans les deux bases, et seuls les snapshots sont propres à la restauration partielle.](06_sauvegarde-et-restauration_quiz_01_mauvaise_réponse.md)
