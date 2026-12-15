# Lire les dépendances entre modèles

**Objectif.** Expliquer comment dbt détermine l’ordre des transformations et à quel grain un agrégat est publié.

`source()` référence une entrée déclarée. `ref()` référence une ressource construite dans dbt et enregistre le lien dans le graphe. Ce lien aide dbt à résoudre le nom de la relation dans la cible active et à traiter les dépendances dans le bon ordre. [Référence dbt](https://docs.getdbt.com/reference/dbt-jinja-functions/ref)

```mermaid
flowchart LR
    a["incoming.orders"] --> b["stg_orders"]
    b --> c["orders_by_status"]
```

Le fragment d’agrégation ci-dessous se lit de la relation de préparation vers un résultat d’une ligne par statut.

```sql
select status, count(*) as order_count
from {{ ref('stg_orders') }}
group by status
```

| Statut | Nombre de commandes |
| --- | ---: |
| `paid` | 2 |
| `pending` | 1 |

**Question de lecture.** Pourquoi sélectionner l’agrégat avec ses dépendances amont lors d’une validation ? **Réponse.** La validation inclut alors le modèle de préparation. Une erreur dans la normalisation peut changer les groupes, même si le SQL de l’agrégat est identique.

[Choisir une matérialisation](04_materialisations.md) **⇐** [PLAN](00_plan.md) **⇒** [Distinguer tests de données et tests unitaires](06_tests.md)

[Faire le quiz](../../../quiz/integration/dbt/05_dependances_quiz_01.md)
