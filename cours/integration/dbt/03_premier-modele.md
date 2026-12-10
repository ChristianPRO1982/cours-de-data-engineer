# Construire un premier modèle Silver

**Objectif.** Transformer une source en un jeu de données cohérent en conservant son grain. Tu as réussi si le modèle contient trois lignes, avec les mêmes identifiants que la source et des statuts normalisés.

## Définir la responsabilité du modèle

Un modèle SQL dbt décrit les lignes et les colonnes d’un résultat avec un `select`. dbt utilise ce SQL pour construire une relation dans la cible active. Le nom du fichier donne ici son nom au modèle.

Le **grain** désigne ce que représente une ligne. Pour cet exemple, une ligne représente une commande. Le modèle nettoie le statut avec `trim()` et `lower()`, et conserve le montant et la date de modification. Il remplit le rôle d’un modèle de préparation (*staging*), une première transformation qui peut appartenir à la couche Silver d’une architecture médaillon.

Crée `models/stg_orders.sql`.

```sql
select
    order_id,
    lower(trim(status)) as status,
    amount,
    updated_at
from {{ source('incoming', 'orders') }}
```

Construis le modèle, puis interroge la relation réellement créée dans la cible locale.

```bash
dbt run --select stg_orders
dbt show --inline 'select order_id, status, amount from main.stg_orders order by order_id'
```

| order_id | status | amount |
| --- | --- | --- |
| 101 | paid | 12.50 |
| 102 | pending | 25.00 |
| 103 | paid | 7.50 |

## Exercice

Explique l’effet du modèle sur `' PAID '`, puis indique si ce SQL suffit à garantir une ligne par identifiant sur de futures données.

### Corrigé

`trim()` retire les espaces aux extrémités, puis `lower()` transforme `PAID` en `paid`. Chaque ligne d’entrée produit une ligne de sortie. Si la source contient déjà deux lignes pour un même identifiant, le modèle conserve les deux. L’étape 6 rendra la règle d’unicité vérifiable.

[Précédent](02_sources.md) · [Plan](00_plan.md) · [Suite · Choisir une matérialisation](04_materialisations.md)
