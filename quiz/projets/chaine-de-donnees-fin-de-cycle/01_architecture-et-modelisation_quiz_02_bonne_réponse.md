# Corrigé · Du fait au libellé de catégorie

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/01_architecture-et-modelisation.md)

**Bonne réponse** · C

- **A. Fausse.** Joindre la version du produit, puis lire le libellé dans cette même dimension. Le schéma en flocon place le libellé dans la dimension catégorie distincte.
- **B. Fausse.** Joindre toutes les versions du produit, puis la catégorie par `categorie_id`. La jointure doit préserver le grain d’une ligne par vente. Joindre toutes les versions peut multiplier les lignes.
- **C. Juste.** Joindre la version du produit, puis la catégorie par `categorie_id`. La vente désigne une version précise, qui porte la clé de sa catégorie. Le libellé est dans la dimension catégorie.
- **D. Fausse.** Joindre la catégorie directement par `produit_sk`, puis lire son libellé. Cette clé identifie une version produit. La relation vers la catégorie utilise `categorie_id`.

[Lire la suite du cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/02_etl-et-qualite.md)
