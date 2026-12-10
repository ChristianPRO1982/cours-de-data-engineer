# Déclarer les dépendances entre modèles

**Objectif.** Relier deux modèles avec `ref()` et sélectionner un modèle avec ses dépendances. Tu as réussi si tu peux demander la construction de l’agrégat avec son modèle amont et expliquer les comptes obtenus.

## Lire le graphe

`ref('stg_orders')` renvoie le nom de la relation dans la cible active et indique à dbt que le modèle courant dépend de `stg_orders`. dbt représente ces dépendances dans un graphe orienté sans cycle, ou **DAG**. Le graphe permet de construire les parents avant leurs descendants et d’identifier ce qui peut être affecté par un changement.

```text
source incoming.orders → stg_orders → orders_by_status
```

Utilise `source()` pour une entrée déclarée venant de l’extérieur du projet et `ref()` pour les ressources construites par dbt que tu réutilises. Dans le code d’un modèle, une référence écrite directement sous la forme `main.stg_orders` fixe le schéma et prive dbt de ce lien dans son graphe.

## Exercice

Écris un modèle qui calcule le nombre de commandes par statut à partir de `stg_orders`. Construis en une commande le modèle d’agrégation et ce dont il dépend dans dbt.

### Corrigé

Crée `models/orders_by_status.sql`.

```sql
select
    status,
    count(*) as order_count
from {{ ref('stg_orders') }}
group by status
```

```bash
dbt run --select +orders_by_status
dbt show --inline 'select status, order_count from main.orders_by_status order by status'
```

Le `+` placé avant le nom sélectionne aussi les ancêtres. dbt construit `stg_orders` puis `orders_by_status`, en lisant la source déjà chargée. Le grain du nouveau modèle est une ligne par statut. Le résultat attendu est `paid → 2` et `pending → 1`.

[Précédent](04_materialisations.md) · [Plan](00_plan.md) · [Suite · Tester les données](06_tests.md)
