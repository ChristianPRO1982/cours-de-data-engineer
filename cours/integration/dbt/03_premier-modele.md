# Modèles de préparation et grain

**Objectif.** Expliquer l’effet d’une normalisation sur les valeurs et sur le nombre de lignes.

Un modèle SQL décrit un résultat. dbt le construit sous la forme prévue par sa matérialisation. Un modèle de **préparation** ou *staging* renomme, convertit ou normalise les champs d’une source. Dans une architecture médaillon, il peut appartenir à la couche Silver.

Le fragment ci-dessous décrit la projection de `stg_orders`. `trim` retire les espaces aux extrémités, puis `lower` uniformise la casse.

```sql
select order_id, lower(trim(status)) as status, amount, updated_at
from {{ source('incoming', 'orders') }}
```

| Commande | Statut de la source | Statut du modèle | Montant |
| --- | --- | --- | ---: |
| 101 | `' PAID '` | `paid` | 12,50 € |
| 102 | `'pending'` | `pending` | 25,00 € |
| 103 | `'PAID'` | `paid` | 7,50 € |

Le **grain** désigne ce que représente une ligne. Ici, le grain visé est une ligne par commande. Cette projection produit une ligne par ligne d’entrée. Si la source répète un identifiant, le résultat le répète aussi. Une règle d’unicité apporte une preuve distincte de la normalisation.

[Déclarer une source dans dbt](02_sources.md) **⇐** [PLAN](00_plan.md) **⇒** [Choisir une matérialisation](04_materialisations.md)

[Faire le quiz](../../../quiz/integration/dbt/03_premier-modele_quiz_01.md)
