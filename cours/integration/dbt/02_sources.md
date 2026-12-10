# Déclarer une source Bronze

**Objectif.** Associer une table d’entrée à un nom logique dans dbt. Tu as réussi si une requête utilisant `source()` renvoie les trois commandes brutes attendues.

## Distinguer le chargement de la déclaration

Une **source** est une relation déjà disponible dans la plateforme de données. Le YAML indique à dbt où la trouver. L’ingestion qui la remplit reste une étape séparée. Dans une architecture médaillon, les entrées brutes peuvent constituer la couche Bronze. Le concept de source dbt s’applique quelle que soit l’organisation des couches.

Pour simuler le résultat d’une ingestion, crée `prepare_data.py` dans le dossier d’atelier. Il initialise uniquement la table si elle est absente. La commande accepte le chemin de la base pour servir aussi à l’étape de CI/CD.

```python
import sys

import duckdb

with duckdb.connect(sys.argv[1]) as connection:
    connection.execute("create schema if not exists raw")
    connection.execute("""
        create table if not exists raw.orders as
        select order_id, status, cast(amount as decimal(10, 2)) as amount,
               cast(updated_at as timestamp) as updated_at
        from (values
            (101, ' PAID ', 12.50, '2026-01-01 09:00:00'),
            (102, 'pending', 25.00, '2026-01-01 10:00:00'),
            (103, 'PAID', 7.50, '2026-01-01 11:00:00')
        ) as sample(order_id, status, amount, updated_at)
    """)
```

```bash
python prepare_data.py formation.duckdb
```

Déclare l’entrée dans `models/sources.yml`.

```yaml
version: 2

sources:
  - name: incoming
    schema: raw
    tables:
      - name: orders
        description: Commandes brutes reçues du système source.
```

`incoming` est le nom logique du groupe et `raw` le schéma physique. La table porte ici le même nom en YAML et dans la base. À la compilation, dbt résout `source('incoming', 'orders')` vers la relation du profil actif et enregistre la dépendance au jeu de données d’entrée.

## Exercice

Écris une requête avec `source()` pour lister les identifiants et les statuts bruts. Explique quel réglage modifier si la même table est déplacée de `raw` à `landing`.

### Corrigé

```bash
dbt show --inline "select order_id, status from {{ source('incoming', 'orders') }} order by order_id"
```

Attends-toi à voir `101`, `102` et `103`. Les statuts contiennent encore leurs différences de casse et, pour `101`, des espaces. Après le déplacement physique vers `landing`, change `schema: raw` en `schema: landing`. Les appels à `source()` gardent les mêmes noms logiques.

[Sources dbt](https://docs.getdbt.com/docs/build/sources)

[Précédent](01_configuration.md) · [Plan](00_plan.md) · [Suite · Construire un modèle Silver](03_premier-modele.md)
