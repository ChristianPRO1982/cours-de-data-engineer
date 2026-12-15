# Corrigé · Le résultat du second lot

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/architecture-et-flux.md)

**Bonne réponse** · B

- **A. Fausse.** Quatre ventes publiées, pour un total de 80 €. Ce total compterait V101 et V102 à chaque passage. Le chargement reconnaît les ventes déjà présentes.
- **B. Juste.** Deux ventes publiées, pour un total de 40 €. V101 et V102 restent les seules ventes publiées. Le rejeu reconnaît leurs identifiants.
- **C. Fausse.** Trois ventes publiées, pour un total de 50 €. Ce total inclut V103, qui reste rejetée puisque son produit est inconnu.
- **D. Fausse.** Zéro vente publiée, pour un total de 0 €. Le rejeu reconnaît les ventes déjà chargées et conserve l’état publié au premier passage.

[Lire la suite du cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/01_architecture-et-modelisation.md)
