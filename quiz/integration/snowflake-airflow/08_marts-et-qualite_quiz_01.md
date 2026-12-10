# Bloquer un lot sans commande valide

[Lire le cours](../../../cours/integration/snowflake-airflow/08_marts-et-qualite.md)

Le résultat publié contient trois commandes pour 70 €. Pendant la préparation d’un nouveau passage, le contrôle conclut que le lot attendu de février ne contient aucune commande valide. Le contrat impose au moins une commande valide dans ce lot. Quel état doit rester visible ?

Une seule proposition est juste.

- **A.** [Deux commandes pour 40 €, puisque le contrôle retire le lot de février du résultat publié.](08_marts-et-qualite_quiz_01_mauvaise_réponse.md)
- **B.** [Trois commandes pour 70 €, puisque le contrôle bloque la publication des données candidates.](08_marts-et-qualite_quiz_01_bonne_réponse.md)
- **C.** [Zéro commande pour 0 €, puisque le résultat publié doit refléter un lot de février vide.](08_marts-et-qualite_quiz_01_mauvaise_réponse.md)
- **D.** [Trois commandes pour 40 €, puisque février reste publié avec un montant ramené à zéro.](08_marts-et-qualite_quiz_01_mauvaise_réponse.md)
