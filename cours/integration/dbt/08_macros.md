# Réutiliser une expression SQL avec une macro

**Objectif.** Distinguer le rendu d’une expression Jinja du calcul exécuté par la base.

[Arborescence et fichiers complets du chapitre](#arborescence-et-fichiers-complets-du-chapitre)

Une **macro** donne un nom à une expression ou à une construction SQL réutilisable. Lors de la compilation, dbt résout ses arguments et la remplace par le SQL produit. La base évalue ensuite ce SQL sur les données. Le tableau montre un appel à une macro fictive et le SQL obtenu.

| Étape | Extrait |
| --- | --- |
| Appel dans le modèle | `{{ normalize_status('status') }}` |
| SQL après compilation | `lower(trim(status))` |
| Valeur pour `' PAID '` | `paid` |

La macro permet de partager la même règle dans plusieurs modèles. Son intérêt dépend de la stabilité de la règle et du nombre d’usages. Si deux systèmes donnent des significations différentes à un statut, leur appliquer une macro commune demande d’abord d’établir une convention métier. [Jinja et macros dbt](https://docs.getdbt.com/docs/build/jinja-macros)

## Ce que l’argument désigne

Jinja est le langage de gabarit utilisé ici pour rendre une partie du SQL. Dans les doubles accolades, l’expression Jinja produit du texte inséré dans le modèle compilé. Dans l’appel `normalize_status('status')`, les guillemets simples entourent une chaîne **Jinja** qui contient le nom de la colonne. Cette chaîne est envoyée à la macro au moment de la compilation. Le nom est ensuite inséré dans l’expression SQL, où il désigne une colonne dont la base lit la valeur pour chaque ligne.

### L’expression générée par la macro

Le fichier SQL de la macro se trouve dans `macros/`. Dans `dbt_project.yml`, la ligne `macro-paths: [macros]` indique ce dossier à dbt. Le bloc `macro` déclare le nom et l’argument. La substitution au milieu de `trim` place le texte de l’argument dans le SQL produit.

Dans `macros/normalize_status.sql`, cette ligne produit l’expression SQL avec le nom de colonne fourni à la macro.

```jinja
    lower(trim({{ column_name }}))
```

### L’appel dans le modèle de préparation

Le projet conserve la même matérialisation, les mêmes colonnes et la même source. Cette version remplace celle qui écrit directement le calcul dans `models/staging/stg_orders.sql`. Les deux versions complètes figurent dans les fichiers du chapitre.

Dans la version de `models/staging/stg_orders.sql` qui utilise la macro, cette ligne remplace l’expression écrite directement.

```sql
    {{ normalize_status('status') }} as status,
```

Dans la projection de `stg_orders`, la ligne `{{ normalize_status('status') }} as status` devient `lower(trim(status)) as status`. L’alias à droite donne à la colonne produite le nom `status`. La base lit l’expression à gauche et applique les deux fonctions. Les espaces et retours à la ligne générés par ce gabarit simple n’affectent pas l’expression dans ce contexte.

| Moment | Information disponible | Produit de l’étape |
| --- | --- | --- |
| Appel dans le modèle | Le texte Jinja `'status'` | Argument `column_name` de valeur textuelle `status` |
| Rendu de la macro | La définition de la macro et le nom de la colonne | SQL `lower(trim(status))` |
| Évaluation par la base pour 101 | Valeur de la colonne `' PAID '` | `paid` |
| Évaluation par la base pour 102 | Valeur de la colonne `'pending'` | `pending` |
| Évaluation par la base pour 103 | Valeur de la colonne `'PAID'` | `paid` |

Un unique texte SQL compilé sert pour les trois lignes. Les résultats varient selon les valeurs de la colonne. Remplacer l’appel par l’expression SQL écrite directement donnerait ici les mêmes résultats. Le bénéfice de la macro est de centraliser le texte de la règle quand plusieurs modèles ont la même convention. [Jinja et macros dbt](https://docs.getdbt.com/docs/build/jinja-macros)

## Exemple résolu · relire le SQL produit

Imaginons qu’une variante de la macro produise `lower(trim('status'))`, avec des guillemets simples dans le **SQL compilé**. Dans cette expression, la base lit la chaîne littérale `status`. Les fonctions retirent les éventuels espaces et mettent les lettres en minuscules. La chaîne est déjà en minuscules et sans espaces. La sortie devient donc `status` pour 101, 102 et 103. La requête peut aboutir techniquement et fournir trois lignes alors que le contenu de la colonne est erroné.

| SQL compilé | Entrée de la commande 101 | Valeur calculée pour 101 | Valeur calculée pour 102 |
| --- | --- | --- | --- |
| `lower(trim(status))` | `' PAID '` | `paid` | `pending` |
| `lower(trim('status'))` | `' PAID '` | `status` | `status` |

Un test unitaire fondé sur ces deux commandes attend `paid` et `pending`. Les deux comparaisons échouent pour la variante. Le relevé du SQL compilé explique cette sortie constante. Le résultat du test et le texte compilé permettent ainsi de distinguer le défaut observé et l’expression qui l’a produit.

## Décider du périmètre de la règle commune

Supposons que deux modèles du système de commandes utilisent des champs nommés `status` et `order_status`. Le premier lit `' PAID '` et le second `'PAID'` pour des commandes dont le paiement est confirmé. Les appels avec `'status'` et `'order_status'` produisent deux expressions SQL qui lisent chacune la colonne voulue. Les deux valeurs sont ramenées à `paid` et gardent le même sens. La macro mutualise alors une convention partagée.

Dans une autre application, le code brut `'PAID'` pourrait apparaître dès l’autorisation d’un paiement. La même expression donnerait encore `paid`, alors que l’équipe réserve ce code aux paiements confirmés. La décision de rapprocher les deux sources demande d’abord d’établir quelles valeurs représentent une autorisation et lesquelles représentent une confirmation. La macro peut ensuite partager une normalisation de forme, tandis que la correspondance métier s’exprime dans la logique du modèle concerné. Le nombre d’usages et la stabilité de la convention déterminent le coût de relire une modification de la macro et de valider ses consommateurs.

## Arborescence et fichiers complets du chapitre

dbt compile le modèle de préparation et sa macro avant d’envoyer le SQL à Snowflake. Le modèle direct ci-dessous précède la version qui appelle la macro.

```text
commerce_commandes/
├── dbt_project.yml
├── macros/
│   └── normalize_status.sql
└── models/
    └── staging/
        └── stg_orders.sql
```

### `dbt_project.yml` · fichier complet

```yaml
name: commerce_commandes
version: '1.0.0'
config-version: 2
require-dbt-version: '>=1.10.5,<2.0.0'
profile: commandes

model-paths: [models]
macro-paths: [macros]
seed-paths: [seeds]
snapshot-paths: [snapshots]
test-paths: [tests]

models:
  commerce_commandes:
    +materialized: view
```

### `macros/normalize_status.sql` · fichier complet

```jinja
{% macro normalize_status(column_name) %}
    lower(trim({{ column_name }}))
{% endmacro %}
```

### `models/staging/stg_orders.sql` · fichier complet, version avec expression SQL directe

```sql
{{ config(materialized='table') }}

select
    order_id,
    lower(trim(status)) as status,
    amount,
    updated_at
from {{ source('incoming', 'orders') }}
```

### `models/staging/stg_orders.sql` · fichier complet, version avec macro

```sql
{{ config(materialized='table') }}

select
    order_id,
    {{ normalize_status('status') }} as status,
    amount,
    updated_at
from {{ source('incoming', 'orders') }}
```

[Documentation et traçabilité des modèles](07_documentation.md) **⇐** [PLAN](00_plan.md) **⇒** [Référentiels versionnés et seeds](09_seeds.md)

[Faire le quiz](../../../quiz/integration/dbt/08_macros_quiz_01.md)
