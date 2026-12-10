# Réutiliser du SQL avec une macro

**Objectif.** Extraire une expression SQL dans une macro Jinja. Tu as réussi si le modèle contient la même expression après compilation et renvoie les mêmes statuts.

## De Jinja au SQL

Une macro est un bloc réutilisable de Jinja. Dans cet exemple, elle produit une expression SQL. dbt injecte cette expression dans la requête lors de la compilation, puis le moteur SQL l’évalue. Une macro n’a donc pas besoin d’être installée en base comme une fonction SQL.

Une macro est utile si plusieurs modèles doivent appliquer la même règle de nettoyage. Tant qu’une expression simple n’apparaît que dans un seul modèle, le SQL direct reste facile à lire. Ici, on extrait l’expression pour observer comment fonctionne la compilation.

## Exercice

Remplace `lower(trim(status))` dans `stg_orders` par une macro qui accepte un nom de colonne. Vérifie le fragment SQL produit et le résultat sur les données.

### Corrigé

Crée `macros/normalize_text.sql`.

```sql
{% macro normalize_text(column_expression) -%}
    lower(trim({{ column_expression }}))
{%- endmacro %}
```

Dans le `select` de `models/stg_orders.sql`, remplace la ligne qui calcule le statut par celle-ci.

```sql
    {{ normalize_text('status') }} as status,
```

Dans l’appel Jinja, `'status'` est le texte transmis à la macro. Le SQL produit contient `status` sans guillemets simples, donc le moteur lit la colonne.

```bash
dbt compile --select stg_orders
cat target/compiled/formation_dbt/models/stg_orders.sql
dbt build --select +stg_orders
dbt show --inline 'select order_id, status from main.stg_orders order by order_id'
```

Le SQL compilé contient `lower(trim(status)) as status`. Les statuts restent `paid`, `pending` et `paid` dans l’ordre des identifiants.

[Précédent](07_documentation.md) · [Plan](00_plan.md) · [Suite · Charger des données de référence](09_seeds.md)
