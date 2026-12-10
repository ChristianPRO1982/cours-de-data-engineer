# De la copie de travail à l’analyse

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/architecture-et-flux.md)

L’entrepôt contient trois zones. `staging` reçoit la copie de l’état courant, `snapshots` conserve les versions observées et `mart` expose les données d’analyse. Dans quelle zone un analyste doit-il chercher la table des faits publiée pour totaliser les ventes ?

Une seule proposition est juste.

- **A.** [Dans `staging`, qui publie la table des faits dès la copie.](architecture-et-flux_quiz_01_mauvaise_réponse.md)
- **B.** [Dans `mart`, qui contient la table des ventes publiée.](architecture-et-flux_quiz_01_bonne_réponse.md)
- **C.** [Dans `snapshots`, qui publie les ventes avec les versions.](architecture-et-flux_quiz_01_mauvaise_réponse.md)
- **D.** [Dans l’OLTP, qui héberge la table de faits de l’entrepôt.](architecture-et-flux_quiz_01_mauvaise_réponse.md)
