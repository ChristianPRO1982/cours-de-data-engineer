# Charger des données de référence avec un seed

**Objectif.** Charger un petit CSV versionné et l’utiliser dans une jointure. Tu as réussi si les trois commandes reçoivent le bon libellé et si la jointure conserve une ligne par commande.

## Quand utiliser un seed

Un **seed** est un fichier CSV que dbt charge comme table. Il convient à une petite correspondance stable dont les changements gagnent à être relus dans Git, par exemple une nomenclature de statuts. Des données volumineuses ou alimentées par une application passent par le mécanisme d’ingestion de la chaîne.

Crée `seeds/order_statuses.csv`.

```csv
status,status_label
paid,Payée
pending,En attente
```

`dbt seed --select order_statuses` charge cette table. Les modèles l’utilisent via `ref('order_statuses')` et dbt enregistre cette dépendance dans le graphe.

## Exercice

Ajoute un modèle qui enrichit chaque commande avec un libellé. Conserve les commandes même si leur statut manque dans la table de référence. Identifie la règle à vérifier sur la clé du seed pour éviter de multiplier les lignes.

### Corrigé

Crée `models/orders_enriched.sql`.

```sql
select
    orders.order_id,
    orders.status,
    statuses.status_label
from {{ ref('stg_orders') }} as orders
left join {{ ref('order_statuses') }} as statuses
    on orders.status = statuses.status
```

```bash
dbt build --select +orders_enriched
dbt show --inline 'select * from main.orders_enriched order by order_id'
```

Avec cette sélection, `build` charge le seed et construit le modèle amont avant la jointure. Les commandes `101` et `103` portent le libellé `Payée`, la commande `102` porte `En attente`. Si un statut est absent du seed, la jointure gauche conserve la commande avec un libellé nul. Si un statut apparaît deux fois dans le seed, la jointure produit deux lignes pour chaque commande de ce statut. Le test `unique` de l’étape 6 permet de contrôler cette clé sur le seed.

[Précédent](08_macros.md) · [Plan](00_plan.md) · [Suite · Historiser avec un snapshot](10_snapshots.md)
