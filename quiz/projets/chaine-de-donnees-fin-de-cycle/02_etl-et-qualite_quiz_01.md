# Rejet de ligne et échec du lot

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/02_etl-et-qualite.md)

Au premier passage, les fichiers obligatoires sont présents. Deux ventes sont conformes et une troisième référence un produit inconnu. Lors d’une tentative séparée, le fichier obligatoire `clients.csv` manque. Comment le chargeur décrit-il ces deux tentatives ?

Une seule proposition est juste.

- **A.** [Premier passage en `ok` avec deux ventes acceptées, puis tentative en `ok` avec chargement des ventes disponibles.](02_etl-et-qualite_quiz_01_mauvaise_réponse.md)
- **B.** [Premier passage en `ok` avec trois ventes acceptées, puis tentative en `error` sans ajout.](02_etl-et-qualite_quiz_01_mauvaise_réponse.md)
- **C.** [Premier passage en `error` sans ajout, puis tentative en `skip` sans ajout.](02_etl-et-qualite_quiz_01_mauvaise_réponse.md)
- **D.** [Premier passage en `ok` avec deux ventes acceptées, puis tentative en `error` sans ajout.](02_etl-et-qualite_quiz_01_bonne_réponse.md)
