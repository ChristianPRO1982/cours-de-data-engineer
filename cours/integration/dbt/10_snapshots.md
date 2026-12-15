# Historiser les changements avec un snapshot

**Objectif.** Lire une période de validité, distinguer la clé métier de la version et expliquer les limites d’un historique observé.

Un **snapshot** conserve les versions observées d’un enregistrement dont la source expose l’état courant. Cette approche correspond à l’historisation de type 2. La clé métier doit être stable et unique dans chaque état de la source.

| Stratégie | Critère de changement | Limite |
| --- | --- | --- |
| `timestamp` | `updated_at` a avancé pour la même clé | Dépend d’une mise à jour fiable de l’horodatage |
| `check` | Une des colonnes comparées a changé | Le choix des colonnes détermine les changements visibles |

Plusieurs événements entre deux observations peuvent être absents du snapshot. La gestion des suppressions physiques dépend du réglage choisi. [Snapshots dbt](https://docs.getdbt.com/docs/build/snapshots)

## Exemple · état de la commande 102

| Commande | Statut | Début de validité | Fin de validité |
| --- | --- | --- | --- |
| 102 | `pending` | 1er janvier 2026 à 10 h 00 | 2 janvier 2026 à 12 h 00 |
| 102 | `paid` | 2 janvier 2026 à 12 h 00 | NULL |

Le grain est une ligne par version. Dans cet exemple, la borne de début est incluse et la borne de fin est exclue. À midi le 2 janvier, la commande est donc `paid`. La fin nulle indique la version active avec la convention illustrée.

[Référentiels versionnés et seeds](09_seeds.md) **⇐** [PLAN](00_plan.md) **⇒** [CI/CD et exécutions régulières avec dbt](11_ci-cd.md)

[Faire le quiz](../../../quiz/integration/dbt/10_snapshots_quiz_01.md)
