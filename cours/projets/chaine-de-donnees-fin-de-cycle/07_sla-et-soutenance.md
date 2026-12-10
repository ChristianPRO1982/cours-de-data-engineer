# 07 · Indicateurs de service et synthèse des preuves

**Objectif.** Distinguer qualité de service et complétude, puis relier chaque conclusion à sa preuve.

## Les notions

- **SLI** désigne la mesure observée, par exemple la part de traitements réussis.
- **SLO** fixe une cible pour la mesure. L’équipe fictive vise au moins 99 % de réussite pour les traitements par fichier.
- **SLA** formalise un engagement de service. Il précise le périmètre, la période de mesure et les suites prévues en cas d’écart.

Le taux de réussite rapporte le nombre de statuts `ok` au total des statuts `ok` et `error` sur la période. Les fichiers marqués `skip` sont exclus par convention. Un traitement avec un rejet métier peut tout de même être `ok`. La couverture rapporte le nombre de ventes OLTP présentes dans l’OLAP au nombre total de ventes OLTP. On contrôle aussi séparément les identifiants présents uniquement dans l’OLAP. Le tableau de bord peut suivre le taux de rejet et le P95 de durée des lots. Avec la méthode du rang supérieur, le P95 correspond à la durée de rang égal à 0,95 fois le nombre de durées, arrondi à l’entier supérieur, après classement croissant.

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

## Synthèse · relier une affirmation à sa preuve

| Affirmation | Preuve dans le cas étudié |
| --- | --- |
| La chaîne publie une ligne par vente | Diagrammes et chemin de V101 dans [Architecture et modélisation](01_architecture-et-modelisation.md) |
| Deux versions de C01 sont conservées | Les adresses A et B figurent dans [dbt et historisation](03_dbt-et-historisation.md) |
| Un fichier obligatoire absent bloque la copie | L’état du DAG et le journal identifient la première erreur dans [Airflow et diagnostic](04_airflow-et-diagnostic.md) |
| La lecture de la table des ventes est permise au rôle analyste | Le relevé de la fiche [Accès et gouvernance](05_acces-et-gouvernance.md) montre le résultat par objet |
| Le périmètre de l’archive détermine les données retrouvées | Les résultats de la fiche [Sauvegarde et restauration](06_sauvegarde-et-restauration.md) distinguent archive complète et partielle |

<details>
<summary>Question de compréhension</summary>

**« Le taux de réussite est sous la cible. Pourquoi affirmes-tu que les ventes acceptées sont toutes présentes ? »** Le taux de réussite inclut les tentatives en erreur. La couverture compare les identifiants présents dans les deux bases après la reprise. Cette comparaison montre que chaque vente acceptée dans l’OLTP a été publiée.

</details>

[Précédent](06_sauvegarde-et-restauration.md) · [Plan](00_plan.md)

[Faire le quiz](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/07_sla-et-soutenance_quiz_01.md)
