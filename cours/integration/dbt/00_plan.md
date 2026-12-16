# Transformer et fiabiliser des données avec dbt

Ce parcours s’adresse aux personnes qui découvrent dbt et connaissent les bases de la transformation SQL. Dans une chaîne ELT, les données sont d’abord chargées dans la plateforme. dbt intervient ensuite pour décrire les transformations, leurs dépendances et leurs tests. Le cas d’une boutique en ligne fictive suit trois commandes de leur arrivée dans Snowflake à la publication d’un indicateur. Le premier chapitre situe le projet entier. Les chapitres suivants rappellent l’arborescence utile et donnent les fichiers complets nécessaires à leur lecture. Les explications citent des fragments avec leur chemin et déroulent leurs effets sur les données jusqu’au résultat observé.

**Prérequis.** Savoir lire un `SELECT`, une jointure et un agrégat SQL. Les chapitres introduisent les conventions propres à dbt et les éléments de YAML nécessaires à la lecture.

| Ordre de lecture | Ce que tu sauras expliquer | Ce qui te permettra de le vérifier |
| --- | --- | --- |
| [01 · Configuration et cibles](01_configuration.md) | Distinguer les règles du projet, la connexion et la destination des modèles | L’arborescence, les deux fichiers complets et le relevé des destinations du modèle |
| [02 · Sources](02_sources.md) | Relier un nom logique à une table reçue et décrire son grain | La référence compilée avant et après le déplacement de la table brute |
| [03 · Modèles de préparation](03_premier-modele.md) | Distinguer l’effet d’une normalisation sur une valeur de son effet sur les lignes | Les statuts calculés pour les trois commandes et le résultat d’un lot avec un doublon |
| [04 · Matérialisations](04_materialisations.md) | Choisir le moment du calcul et la forme de mise à disposition du résultat | La comparaison du résultat après une correction tardive, selon la matérialisation |
| [05 · Dépendances](05_dependances.md) | Expliquer l’ordre des transformations et le passage du grain commande au grain statut | Le graphe de la chaîne et le décompte commenté avant et après une modification amont |
| [06 · Tests](06_tests.md) | Associer une règle au contrôle qui l’observe et interpréter un échec | Les lignes retournées par le contrôle de montant et les sorties attendues d’un test unitaire |
| [07 · Documentation et traçabilité](07_documentation.md) | Justifier un compte publié en retraçant son calcul et ses entrées | Le relevé qui remonte de `paid → 2` aux commandes 101 et 103 |
| [08 · Macros](08_macros.md) | Distinguer le rendu Jinja du calcul SQL sur les lignes | L’appel à la macro, le SQL compilé et les valeurs obtenues |
| [09 · Seeds](09_seeds.md) | Choisir un référentiel versionné et expliquer l’effet de sa clé sur une jointure | Les sorties comparées quand le code est présent, absent ou en double |
| [10 · Snapshots](10_snapshots.md) | Interpréter le grain, les bornes et les limites d’un historique observé | Les relevés de la commande 102 et son état à l’instant exact du changement |
| [11 · CI/CD](11_ci-cd.md) | Distinguer le résultat d’une validation, le déploiement du code et l’actualisation des données | La chronologie d’une proposition rejetée, corrigée, puis utilisée en production |

Commence par la [configuration d’un projet dbt et ses cibles d’exécution](01_configuration.md) pour comprendre comment la même transformation peut être construite dans des espaces distincts avant de suivre les données depuis leur source.

[Catalogue des cours](../../../README.md#choisir-un-cours)

[Faire le quiz](../../../quiz/integration/dbt/00_plan_quiz_01.md)
