# Corrigé · Une donnée effacée peut réapparaître

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/05_acces-et-gouvernance.md)

**Bonnes réponses** · A, D

- **A. Juste.** Réappliquer la décision d’effacement avant de rouvrir une base restaurée. La restauration d’une archive antérieure peut réintroduire les versions de C01.
- **B. Fausse.** Rouvrir la base restaurée après un contrôle de volumes et traiter C01 ultérieurement. Les volumes vérifient la restauration. Le scénario applique l’effacement avant de rendre la base accessible.
- **C. Fausse.** Marquer l’ancien lot comme traité et le conserver tel quel parmi les fichiers rejouables. Le marqueur décrit l’état du lot. Tant que la ligne figure dans une source rejouable, une relance peut la réintroduire.
- **D. Juste.** Retirer la ligne de C01 des fichiers qui peuvent être rejoués. Un rejeu peut relire le fichier et réintroduire le client dans la chaîne.

[Lire la suite du cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/06_sauvegarde-et-restauration.md)
