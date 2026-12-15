# Corrigé · Vérifier le périmètre du rôle analyste

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/05_acces-et-gouvernance.md)

**Bonnes réponses** · C, D

- **A. Fausse.** La modification de `mart.dim_categorie` est autorisée. Le rôle a des droits de lecture sur le mart. Modifier une catégorie demande un droit d’écriture.
- **B. Fausse.** La connexion à la base opérationnelle est autorisée. Le compte analyste accède aux tables publiées de l’entrepôt. Le scénario réserve l’accès opérationnel à d’autres comptes.
- **C. Juste.** La lecture de `mart.dim_client` est autorisée. La dimension est publiée dans le schéma lisible par l’analyste. Le scénario indique qu’elle contient encore les adresses.
- **D. Juste.** La lecture directe de `snapshots.snap_clients` est refusée. Le droit de lecture porte sur les tables publiées, tandis que le snapshot brut se trouve hors du mart.

[Question suivante](05_acces-et-gouvernance_quiz_02.md)
