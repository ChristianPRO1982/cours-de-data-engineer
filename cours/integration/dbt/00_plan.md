# Transformer et fiabiliser des données avec dbt

Dans une chaîne ELT, les données sont d’abord chargées dans la plateforme. dbt intervient ensuite pour décrire les transformations, leurs dépendances et leurs tests. Ce parcours complète les enseignements sur la transformation SQL. Il suppose de savoir lire une jointure et un agrégat.

Trois commandes fictives servent de fil conducteur. Les chapitres fournissent les extraits commentés, les résultats et les réponses aux questions de lecture.

| Chapitre | Ce que tu sauras expliquer |
| --- | --- |
| [01 · Configuration et cibles](01_configuration.md) | La différence entre la configuration du projet et celle de sa connexion |
| [02 · Sources](02_sources.md) | Le lien entre un nom logique et une relation en entrée |
| [03 · Modèles de préparation](03_premier-modele.md) | Ce que la normalisation change et ce qui définit le grain |
| [04 · Matérialisations](04_materialisations.md) | Les compromis entre vue, table et traitement incrémental |
| [05 · Dépendances](05_dependances.md) | Comment une référence crée un lien dans le graphe |
| [06 · Tests](06_tests.md) | La différence entre une règle de qualité et un test de logique |
| [07 · Documentation et traçabilité](07_documentation.md) | Comment lire une fiche de modèle et remonter à la source |
| [08 · Macros](08_macros.md) | Le passage d’une expression Jinja au SQL compilé |
| [09 · Seeds](09_seeds.md) | Quand un petit référentiel versionné convient et comment il affecte une jointure |
| [10 · Snapshots](10_snapshots.md) | Le grain d’un historique et la signification des bornes de validité |
| [11 · CI/CD](11_ci-cd.md) | Le rôle distinct de la validation, du déploiement et des exécutions régulières |

Commence par la [configuration d’un projet dbt et ses cibles d’exécution](01_configuration.md) pour distinguer les règles du projet des paramètres de connexion avant de déclarer les sources.

[Catalogue des cours](../../../README.md#choisir-un-cours)

[Faire le quiz](../../../quiz/integration/dbt/00_plan_quiz_01.md)
