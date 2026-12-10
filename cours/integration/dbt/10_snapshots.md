# Historiser les changements avec un snapshot

**Objectif.** Conserver les versions successives d’un enregistrement dont la source expose l’état courant. Tu as réussi si une mise à jour produit deux versions pour la même commande, l’une clôturée et l’autre active.

## Conserver une période de validité

Si la source remplace le statut d’une commande à chaque modification, une requête sur la source ne retrouve que le dernier statut. Un **snapshot** dbt conserve les versions observées lors des exécutions. C’est le principe d’une dimension à variation lente de type 2, ou **SCD 2**.

Le snapshot s’appuie sur une clé stable et unique dans l’entrée. La stratégie `timestamp` détecte un changement quand `updated_at` avance pour cette clé. Elle suppose une date renseignée et mise à jour à chaque changement à historiser. La stratégie `check` compare des colonnes explicites si une date fiable manque. Le snapshot observe l’état de la source à chaque passage. Si une ligne change plusieurs fois entre deux passages, les états intermédiaires peuvent manquer. Avec le réglage par défaut, une suppression physique dans la source ne clôture pas automatiquement la version active. [Snapshots dbt](https://docs.getdbt.com/docs/build/snapshots)

Dans l’atelier, crée `snapshots/orders_history.yml`.

```yaml
snapshots:
  - name: orders_history
    relation: source('incoming', 'orders')
    config:
      unique_key: order_id
      strategy: timestamp
      updated_at: updated_at
```

Commence avec la commande `102` au statut `pending`, comme à l’étape 2, puis exécute `dbt snapshot --select orders_history` pour enregistrer son état initial.

## Exercice

Dans la base locale de développement, simule le passage de la commande `102` à `paid` avec une date de modification plus récente. Relance le snapshot et indique quel statut est actif.

### Corrigé

```bash
python - <<'PY'
import duckdb

with duckdb.connect("formation.duckdb") as connection:
    connection.execute("""
        update raw.orders
        set status = 'paid', updated_at = timestamp '2026-01-02 12:00:00'
        where order_id = 102
    """)
PY
dbt snapshot --select orders_history
dbt show --inline "select order_id, status, dbt_valid_from, dbt_valid_to from {{ ref('orders_history') }} where order_id = 102 order by dbt_valid_from"
```

| order_id | status | dbt_valid_from | dbt_valid_to |
| --- | --- | --- | --- |
| 102 | pending | 2026-01-01 10:00:00 | 2026-01-02 12:00:00 |
| 102 | paid | 2026-01-02 12:00:00 | NULL |

La version active a un `dbt_valid_to` nul avec cette configuration. Le snapshot a maintenant un grain d’une ligne par version de commande. Pour savoir quel statut était valable à un instant donné, cherche la version dont le début est inférieur ou égal à cet instant et dont la fin est postérieure ou nulle.

[Précédent](09_seeds.md) · [Plan](00_plan.md) · [Suite · Intégrer dbt à la CI/CD](11_ci-cd.md)
