# Déclarer et exécuter des tests de données

**Objectif.** Traduire des règles de qualité en requêtes vérifiables. Tu as réussi si tu peux faire échouer un test sur un montant négatif et le faire repasser après correction.

## Une règle, des lignes en défaut

Un test de données dbt recherche les lignes qui violent une règle. Si la requête renvoie zéro ligne, le test réussit. Les **tests génériques** s’appliquent en YAML à une ressource ou à une colonne. Les **tests singuliers** sont des requêtes SQL propres à une règle du projet.

`accepted_values` vérifie qu’une valeur appartient à une liste prévue et `relationships` vérifie la présence d’une clé dans une relation de référence.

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

## Approfondissement · Réutiliser un contrôle et tester une transformation

Un test générique personnalisé reçoit le modèle et la colonne à contrôler. Crée `tests/generic/not_blank.sql` avec le code suivant.

```sql
{% test not_blank(model, column_name) %}
select *
from {{ model }}
where trim({{ column_name }}) = ''
{% endtest %}
```

Ajoute cette entrée à la liste `columns:` de `stg_orders.yml`. `not_null` contrôle les valeurs absentes et `not_blank` contrôle les chaînes vides ou composées d’espaces.

```yaml
      - name: status
        data_tests:
          - not_null
          - not_blank
```

Un test unitaire vérifie le SQL d’un modèle avec des lignes fictives. Ajoute la clé suivante à la racine du même fichier YAML, au même niveau que `models:`.

```yaml
unit_tests:
  - name: normalize_order_status
    model: stg_orders
    given:
      - input: source('incoming', 'orders')
        rows:
          - {order_id: 999, status: ' PAID ', amount: 10.00, updated_at: '2025-01-01 09:00:00'}
    expect:
      rows:
        - {order_id: 999, status: paid}
```

```bash
dbt build --select +stg_orders
dbt test --select 'stg_orders,test_type:unit'
```

La commande unitaire doit réussir. Remplace temporairement `lower(trim(status))` par `trim(status)` dans le modèle. Le test doit maintenant signaler `PAID` au lieu de `paid`. Restaure le modèle et relance `dbt build --select +stg_orders`. Les tests de données portent sur la relation construite et le test unitaire porte sur le résultat produit pour son entrée fictive. [Tests unitaires dbt](https://docs.getdbt.com/reference/resource-properties/unit-tests)

[Précédent](05_dependances.md) · [Plan](00_plan.md) · [Suite · Documenter et lire le lineage](07_documentation.md)
