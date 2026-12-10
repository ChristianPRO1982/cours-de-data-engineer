# Vérifier le périmètre du rôle analyste

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/05_acces-et-gouvernance.md)

Le rôle analyste lit les tables publiées dans `mart`, dont `dim_client` contient des adresses. L’historique brut est dans `snapshots`, et la base opérationnelle est réservée aux comptes qui en ont besoin. Quels résultats correspondent aux droits de l’analyste ?

Plusieurs propositions sont justes.

- **A.** [La modification de `mart.dim_categorie` est autorisée.](05_acces-et-gouvernance_quiz_01_mauvaise_réponse.md)
- **B.** [La connexion à la base opérationnelle est autorisée.](05_acces-et-gouvernance_quiz_01_mauvaise_réponse.md)
- **C.** [La lecture de `mart.dim_client` est autorisée.](05_acces-et-gouvernance_quiz_01_bonne_réponse.md)
- **D.** [La lecture directe de `snapshots.snap_clients` est refusée.](05_acces-et-gouvernance_quiz_01_bonne_réponse.md)
