# Transformer et fiabiliser des données avec dbt

dbt intervient dans la phase de transformation d’une chaîne ELT. Les données sont d’abord chargées dans la plateforme de données. Le data engineer décrit ensuite les transformations en SQL et utilise dbt pour les construire dans le bon ordre, vérifier leurs résultats et rendre leurs dépendances visibles.

Le parcours s’adresse à des data engineers qui savent lire une requête SQL, filtrer, joindre et agréger des données. Une première pratique du terminal, de Git et de YAML aide à suivre les manipulations. Prévoir deux séances d’environ 2 h 30 avec les exercices. La première va de la configuration aux tests, la seconde de la documentation à la CI/CD.

Les exemples utilisent trois commandes fictives pour rendre les résultats prévisibles. Les étapes sont cumulatives et le rôle de chaque composant se transpose à d’autres données et plateformes. Pour pratiquer en dehors de ce dépôt, créer un dossier de travail dédié et suivre l’installation locale de l’étape 1. L’atelier utilise Python 3.12, dbt Core et DuckDB. Il suffit d’un accès à un index de paquets Python pour l’installation et d’un navigateur pour la documentation locale.

| Étape | Ce que tu sauras faire | Comment le vérifier |
| --- | --- | --- |
| [1. Configurer un projet](01_configuration.md) | Distinguer la configuration du projet et celle de sa connexion | Tester la connexion et changer de cible |
| [2. Déclarer une source Bronze](02_sources.md) | Référencer une table d’entrée avec `source()` | Lire les trois lignes de la table brute |
| [3. Construire un modèle Silver](03_premier-modele.md) | Nettoyer une colonne en conservant le grain | Comparer les lignes avant et après transformation |
| [4. Choisir une matérialisation](04_materialisations.md) | Relier la forme d’un modèle à ses usages | Vérifier le type de relation qui existe en base |
| [5. Déclarer les dépendances](05_dependances.md) | Relier les modèles avec `ref()` | Reconstruire un agrégat avec son modèle amont |
| [6. Tester les données](06_tests.md) | Traduire des règles de qualité en tests | Faire échouer un test en introduisant une anomalie, puis le faire repasser |
| [7. Documenter et lire le lineage](07_documentation.md) | Décrire un modèle et remonter à sa source | Retrouver la description et le chemin de dépendances dans la documentation |
| [8. Réutiliser du SQL avec une macro](08_macros.md) | Extraire une expression SQL réutilisable | Comparer le SQL compilé et le résultat du modèle |
| [9. Charger des données de référence](09_seeds.md) | Charger un petit CSV versionné et le joindre à un modèle | Retrouver les libellés attendus en conservant le grain |
| [10. Historiser avec un snapshot](10_snapshots.md) | Conserver les versions successives d’une ligne | Observer une version clôturée et une version active |
| [11. Intégrer dbt à la CI/CD](11_ci-cd.md) | Concevoir une validation isolée puis une mise en production | Montrer qu’une erreur de données bloque la validation |

Chaque étape contient un exercice, un corrigé et un résultat observable.

[Catalogue des cours](../../../README.md#choisir-un-cours)
