# Choisir une matérialisation

**Objectif.** Choisir comment dbt construit un modèle selon le coût de la requête et la manière dont le résultat est utilisé. Tu as réussi si tu sais passer d’une vue à une table et constater la différence dans la base.

Le SQL d’un modèle décrit le résultat attendu. La **matérialisation** indique comment dbt met ce résultat à disposition.

| Matérialisation | Effet | Quand l’envisager |
| --- | --- | --- |
| `view` | Crée une vue. La base utilise sa requête lorsqu’un consommateur la lit. | Transformation simple et peu coûteuse, à lire sur les données courantes. |
| `table` | Construit une table avec le résultat complet du calcul. | Résultat consulté souvent et dont le coût de reconstruction est acceptable. |
| `incremental` | Construit le modèle puis traite un sous-ensemble des données lors des exécutions suivantes, selon le SQL et la stratégie configurés. | Gros volumes, quand on sait identifier correctement les lignes nouvelles ou modifiées. |
| `ephemeral` | Intègre le SQL du modèle dans les requêtes des modèles qui le référencent. | Étape intermédiaire légère utilisée uniquement dans dbt. |

Une vue matérialisée est une autre possibilité qui dépend de la plateforme. Pour choisir une stratégie incrémentale, vérifie aussi le traitement des modifications tardives et des relances. Une reconstruction complète peut être nécessaire si la logique change pour des lignes déjà traitées.

## Choisir la portée de la configuration

Pour un même modèle, le bloc Jinja `config()` dans le SQL prime sur la propriété `config:` du modèle en YAML, puis sur la configuration héritée de `dbt_project.yml`. Utilise le fichier de projet pour un réglage partagé et un réglage local pour une exception. Les clés placées sous `models:` suivent le nom du projet puis les éventuels sous-dossiers. [Priorité des configurations dbt](https://docs.getdbt.com/reference/define-configs)

Par exemple, la configuration suivante fixe la matérialisation par défaut pour les modèles de l’atelier. L’ajout de `config(materialized='table')` dans le SQL de l’exercice doit produire une table.

```yaml
models:
  formation_dbt:
    +materialized: view
```

## Exercice

Le modèle `stg_orders` est une vue par défaut. Transforme-le en table sans changer son `select`. Vérifie que le type de relation change et que le contenu reste identique sur les trois données de départ.

### Corrigé

Ajoute cette ligne en tête de `models/stg_orders.sql`.

```sql
{{ config(materialized='table') }}
```

```bash
dbt run --select stg_orders
dbt show --inline "select table_type from information_schema.tables where table_schema = 'main' and table_name = 'stg_orders'"
dbt show --inline 'select order_id, status, amount from main.stg_orders order by order_id'
```

Le type attendu dans DuckDB est `BASE TABLE`. Pour retrouver la vue de départ, retire la ligne de configuration et relance `dbt run --select stg_orders`. Le catalogue indique alors `VIEW`.

[Précédent](03_premier-modele.md) · [Plan](00_plan.md) · [Suite · Déclarer les dépendances](05_dependances.md)
