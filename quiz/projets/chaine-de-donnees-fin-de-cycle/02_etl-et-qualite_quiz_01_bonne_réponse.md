# Corrigé · Rejet de ligne et échec du lot

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/02_etl-et-qualite.md)

**Bonne réponse** · D

- **A. Fausse.** Premier passage en `ok` avec deux ventes acceptées, puis tentative en `ok` avec chargement des ventes disponibles. Le fichier client est obligatoire. Sa présence fait partie des conditions de chargement du lot.
- **B. Fausse.** Premier passage en `ok` avec trois ventes acceptées, puis tentative en `error` sans ajout. Le traitement peut réussir tout en écartant la vente dont le produit est inconnu.
- **C. Fausse.** Premier passage en `error` sans ajout, puis tentative en `skip` sans ajout. Un rejet de ligne permet de charger les lignes valides. Le statut `skip` concerne ici un fichier facultatif.
- **D. Juste.** Premier passage en `ok` avec deux ventes acceptées, puis tentative en `error` sans ajout. Le rejet métier isole une ligne. L’absence d’un fichier obligatoire empêche le chargement du lot.

[Question suivante](02_etl-et-qualite_quiz_02.md)
