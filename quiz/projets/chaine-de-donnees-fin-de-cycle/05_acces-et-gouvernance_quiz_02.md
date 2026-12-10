# Une donnée effacée peut réapparaître

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/05_acces-et-gouvernance.md)

Une équipe retire les données de C01 de ses bases actives. Un ancien fichier contient encore la ligne de C01 et une archive OLAP antérieure contient ses versions. Le support prévoit que cette décision d’effacement s’applique aussi lors d’une reprise. Quelles actions sont cohérentes avec ce scénario ?

Plusieurs propositions sont justes.

- **A.** [Réappliquer la décision d’effacement avant de rouvrir une base restaurée.](05_acces-et-gouvernance_quiz_02_bonne_réponse.md)
- **B.** [Rouvrir la base restaurée après un contrôle de volumes et traiter C01 ultérieurement.](05_acces-et-gouvernance_quiz_02_mauvaise_réponse.md)
- **C.** [Marquer l’ancien lot comme traité et le conserver tel quel parmi les fichiers rejouables.](05_acces-et-gouvernance_quiz_02_mauvaise_réponse.md)
- **D.** [Retirer la ligne de C01 des fichiers qui peuvent être rejoués.](05_acces-et-gouvernance_quiz_02_bonne_réponse.md)
