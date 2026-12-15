# CI/CD et exécutions régulières avec dbt

**Objectif.** Distinguer la validation d’un changement, la mise à disposition du code et son exécution sur de nouvelles données.

| Phase | Déclencheur typique | Résultat attendu |
| --- | --- | --- |
| Intégration continue | Proposition de changement | Construction et tests sur une cible de validation isolée |
| Livraison ou déploiement | Version validée et fusionnée | Version mise à disposition dans l’environnement prévu |
| Exécution régulière | Heure prévue ou chargement amont terminé | Données actualisées avec la version déployée |

La cible de validation évite qu’une proposition modifie des données publiées ou que deux validations se gênent. Les exécutions régulières suivent la disponibilité des sources. Un historique de snapshots a besoin d’un espace persistant entre ces passages. [Principes de la CI dbt](https://docs.getdbt.com/docs/deploy/ci-jobs)

## Exemple · lire deux validations

| Version examinée | Résultat du contrôle de montant | Effet avec une validation obligatoire |
| --- | --- | --- |
| Modèle de référence | Zéro anomalie | Le contrôle n’empêche pas la fusion |
| Modification qui inverse le montant de 101 | Une anomalie, −12,50 € | La validation échoue et bloque la fusion |

Le journal relie le résultat à une version du code et à un jeu de validation. Un passage réussi sur cet échantillon prouve le respect des contrôles couverts. Les données de production peuvent présenter d’autres cas, d’où l’intérêt de contrôles lors des exécutions régulières.

[Historiser les changements avec un snapshot](10_snapshots.md) **⇐** [PLAN](00_plan.md)

[Faire le quiz](../../../quiz/integration/dbt/11_ci-cd_quiz_01.md)
