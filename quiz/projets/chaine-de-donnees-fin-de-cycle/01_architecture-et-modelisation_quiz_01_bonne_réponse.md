# Corrigé · Une jointure au grain de la vente

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/01_architecture-et-modelisation.md)

**Bonne réponse** · C

- **A. Fausse.** 24 € avec P10, puis 48 € avec PR201. L’identifiant métier est partagé par les deux versions. La clé de version est celle qui restreint la jointure.
- **B. Fausse.** 48 € dans les deux cas, puisque P10 possède deux versions. Les deux versions partagent P10. Elles ont chacune leur propre clé produit.
- **C. Juste.** 48 € avec P10, puis 24 € avec PR201. P10 rencontre deux versions. PR201 sélectionne la version exacte rattachée à V101.
- **D. Fausse.** 24 € dans les deux cas, puisque V101 a un identifiant unique. L’unicité dans la table de faits fixe le grain avant jointure. Une jointure peut produire deux lignes pour cette vente.

[Question suivante](01_architecture-et-modelisation_quiz_02.md)
