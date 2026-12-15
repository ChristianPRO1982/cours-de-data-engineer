# Corrigé · Associer les déclencheurs aux phases

[Lire le cours](../../../cours/integration/dbt/11_ci-cd.md)

**Bonne réponse** · A

- **A. Juste.** Intégration continue, déploiement, exécution régulière. La proposition déclenche la validation, la version fusionnée est mise à disposition et l’arrivée des données déclenche l’actualisation.
- **B. Fausse.** Déploiement, intégration continue, exécution régulière. La construction isolée de la proposition relève de l’intégration continue. La mise à disposition de la version fusionnée vient ensuite.
- **C. Fausse.** Intégration continue, exécution régulière, déploiement. La fusion permet de déployer le code. L’exécution régulière exploite cette version pour actualiser les données.
- **D. Fausse.** Exécution régulière, déploiement, intégration continue. La proposition de changement déclenche une validation. La fin du chargement amont déclenche ici l’exécution régulière.

[Question suivante](11_ci-cd_quiz_02.md)
