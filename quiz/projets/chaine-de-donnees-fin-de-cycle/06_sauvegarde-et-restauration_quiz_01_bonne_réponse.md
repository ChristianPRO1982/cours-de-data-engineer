# Corrigé · Ce que contient une archive

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/06_sauvegarde-et-restauration.md)

**Bonne réponse** · B

- **A. Fausse.** Les snapshots et la table de faits sont dans les deux bases. L’export du schéma `snapshots` ne contient pas les tables du mart.
- **B. Juste.** Les snapshots sont dans les deux bases, et la table de faits est dans la restauration complète. Le schéma historique est présent dans les deux exports. La table de faits fait partie du périmètre complet.
- **C. Fausse.** Les snapshots sont uniquement dans la restauration partielle, et la table de faits uniquement dans la complète. La sauvegarde complète inclut également l’historique. La partielle l’isole dans son propre export.
- **D. Fausse.** La table de faits est dans les deux bases, et seuls les snapshots sont propres à la restauration partielle. L’archive partielle cible précisément les snapshots et exclut le mart. L’archive complète comprend les deux zones.

[Question suivante](06_sauvegarde-et-restauration_quiz_02.md)
