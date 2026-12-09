# Déclarer et exécuter des tests de données

**Objectif.** Traduire des règles de qualité en requêtes vérifiables. Tu as réussi si tu peux faire échouer un test sur un montant négatif et le faire repasser après correction.

## Une règle, des lignes en défaut

Un test de données dbt recherche les lignes qui violent une règle. Si la requête renvoie zéro ligne, le test réussit. Les **tests génériques** s’appliquent en YAML à une ressource ou à une colonne. Les **tests singuliers** sont des requêtes SQL propres à une règle du projet.

Utilise `not_null` et `unique` pour vérifier le grain « une ligne par commande ». Crée `models/stg_orders.yml`.

```yaml
version: 2

models:
  - name: stg_orders
    columns:
      - name: order_id
        data_tests:
          - not_null
          - unique
```

`dbt test --select stg_orders` vérifie les données disponibles dans la cible. `dbt build --select +stg_orders` reconstruit les ressources sélectionnées et exécute leurs tests dans l’ordre du graphe. Pour tester une modification du SQL, utilise `build` ou reconstruis le modèle avant de lancer `test`. [Commande `dbt build`](https://docs.getdbt.com/reference/commands/build)

## Exercice

Pour cet exemple, seuls des montants non nuls et supérieurs ou égaux à zéro sont valides. Écris le test SQL qui remonte les écarts. Vérifie-le en faisant produire temporairement au modèle un montant négatif pour la commande `101`. Restaure ensuite le modèle.

### Corrigé

Crée `tests/stg_orders_amount_valid.sql`.

```sql
select order_id, amount
from {{ ref('stg_orders') }}
where amount < 0 or amount is null
```

Fais un premier `dbt build --select +stg_orders`. Les trois tests doivent passer. Dans `stg_orders.sql`, remplace temporairement `amount,` par `case when order_id = 101 then -amount else amount end as amount,`. La même commande doit signaler une ligne en défaut pour le test de montant. Rétablis `amount,` et relance la construction. Les trois tests doivent de nouveau passer.

[Suite · Documenter et lire le lineage](07_documentation.md)
