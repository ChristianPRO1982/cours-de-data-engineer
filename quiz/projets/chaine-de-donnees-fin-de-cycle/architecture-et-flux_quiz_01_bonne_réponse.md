# Corrigé · De la copie de travail à l’analyse

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/architecture-et-flux.md)

**Bonne réponse** · B

- **A. Fausse.** Dans `staging`, qui publie la table des faits dès la copie. La copie alimente les transformations. Elle représente l’état opérationnel de travail.
- **B. Juste.** Dans `mart`, qui contient la table des ventes publiée. Le flux se termine dans le mart, qui expose les faits et les dimensions à l’analyste.
- **C. Fausse.** Dans `snapshots`, qui publie les ventes avec les versions. Les snapshots conservent les versions observées des référentiels. Les faits sont publiés dans le mart.
- **D. Fausse.** Dans l’OLTP, qui héberge la table de faits de l’entrepôt. L’OLTP conserve l’état opérationnel. La table de faits publiée appartient à l’OLAP.

[Question suivante](architecture-et-flux_quiz_02.md)
