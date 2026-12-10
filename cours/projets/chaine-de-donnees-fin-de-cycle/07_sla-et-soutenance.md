# 07 · SLA et soutenance blanche

**Objectif.** Interpréter le tableau de bord et présenter les résultats avec une preuve pour chaque affirmation importante.

## Les notions

- **SLI** désigne la mesure observée, par exemple la part de traitements réussis.
- **SLO** fixe une cible pour la mesure. L’équipe fictive vise au moins 99 % de réussite pour les traitements par fichier.
- **SLA** formalise un engagement de service. Il précise le périmètre, la période de mesure et les suites prévues en cas d’écart.

Le taux de réussite rapporte le nombre de statuts `ok` au total des statuts `ok` et `error` sur la période. Les fichiers marqués `skip` sont exclus par convention. Un traitement avec un rejet métier peut tout de même être `ok`. La couverture rapporte le nombre de ventes OLTP présentes dans l’OLAP au nombre total de ventes OLTP. On contrôle aussi séparément les identifiants présents uniquement dans l’OLAP. Le tableau de bord peut suivre le taux de rejet et le P95 de durée des lots. Pour ce dernier, trie les durées, multiplie leur nombre par 0,95 et arrondis au rang entier supérieur.

## Étude de cas · interpréter deux indicateurs

Sur la période de démonstration, le journal compte 18 traitements par fichier en `ok` et deux en `error`. La première ligne en erreur concerne le fichier obligatoire `clients.csv` du test de reprise. La seconde correspond à une tentative précédente où `produits.csv` manquait. Une nouvelle exécution a ensuite chargé le lot de test. L’état final des ventes est le suivant.

| Contrôle | Relevé fictif |
| --- | --- |
| Identifiants dans l’OLTP | `V101`, `V102` |
| Identifiants dans l’OLAP | `V101`, `V102` |
| Montant total publié | 40 € |

Calcule le taux de réussite, compare-le à la cible et calcule la couverture des ventes. Indique également s’il existe des ventes inattendues dans l’entrepôt.

<details>
<summary>Corrigé</summary>

Le taux de réussite est de 18 sur 20, soit 90 %. Il est inférieur à la cible de 99 %. La couverture est de deux ventes sur deux, soit 100 %, et aucun identifiant supplémentaire n’apparaît dans l’entrepôt. Les erreurs restent dans le journal après la reprise. La couverture décrit l’état final et le taux de réussite décrit les tentatives sur la période.

</details>

## Soutenance blanche · 5 minutes

| Temps | Présentation | Preuve à citer |
| --- | --- | --- |
| 1 min | Dessine la chaîne CSV → OLTP → OLAP et précise le grain des ventes. | Diagrammes et chemin de `V101` dans la [séance 1](01_architecture-et-modelisation.md). |
| 1 min | Explique le passage du lot 1 au lot 2 et montre une version conservée. | Adresses A et B de `C01` dans la [séance 3](03_dbt-et-historisation.md). |
| 1 min | Montre comment un lot incomplet échoue et comment tu le relances. | État du DAG, journal et alerte de test dans la [séance 4](04_airflow-et-diagnostic.md). |
| 1 min | Justifie les droits de l’analyste et les contrôles de restauration. | Relevés des séances sur les [accès](05_acces-et-gouvernance.md) et les [sauvegardes](06_sauvegarde-et-restauration.md). |
| 1 min | Commente l’écart à la cible et la couverture des ventes. | Calculs de réussite et de couverture ci-dessus. |

Chronomètre ta présentation. Précise pour chaque chiffre la période ou l’état qu’il décrit, et présente les relevés comme des exemples fictifs.

<details>
<summary>Question de l’examinateur</summary>

**« Le taux de réussite est sous la cible. Pourquoi affirmes-tu que les ventes acceptées sont toutes présentes ? »** Le taux de réussite inclut les tentatives en erreur. La couverture compare les identifiants présents dans les deux bases après la reprise. Cette comparaison montre que chaque vente acceptée dans l’OLTP a été publiée.

</details>

[Précédent](06_sauvegarde-et-restauration.md) · [Plan](00_plan.md)
