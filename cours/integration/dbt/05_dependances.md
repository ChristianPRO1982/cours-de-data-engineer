# Lire les dépendances entre modèles

**Objectif.** Expliquer comment dbt détermine l’ordre des transformations et à quel grain un agrégat est publié.

[Arborescence et fichiers complets du chapitre](#arborescence-et-fichiers-complets-du-chapitre)

Dans `models/staging/stg_orders.sql`, `source('incoming', 'orders')` référence l’entrée déclarée dans `models/staging/sources.yml`. Dans `models/marts/orders_by_status.sql`, `ref('stg_orders')` référence le modèle de préparation et enregistre le lien dans le graphe. Ce lien aide dbt à résoudre le nom de la relation dans la cible active et à traiter les dépendances dans le bon ordre. [Référence dbt](https://docs.getdbt.com/reference/dbt-jinja-functions/ref)

```mermaid
flowchart LR
    a["incoming.orders"] --> b["stg_orders"]
    b --> c["orders_by_status"]
```

## Le passage au grain statut dans le SQL

Le dossier `models/marts/` contient les modèles destinés à un usage métier. Ici, l’équipe publie une table de comptage pour le tableau de bord. Le modèle de préparation se situe dans `models/staging/`. Le modèle d’agrégat le désigne par son nom dbt dans `ref('stg_orders')`. `group by status` donne une ligne par statut présent.

Dans `models/marts/orders_by_status.sql`, ces lignes relient le comptage à la préparation et fixent le regroupement.

```sql
    count(*) as order_count
from {{ ref('stg_orders') }}
group by status
```

| Statut | Nombre de commandes |
| --- | ---: |
| `paid` | 2 |
| `pending` | 1 |

## Deux références, deux rôles dans le graphe

Le **graphe de dépendances** représente les ressources par des nœuds. Chaque flèche va ici de l’entrée vers la ressource qui l’utilise. La première flèche part de `incoming.orders`, une table reçue que l’ingestion alimente, et arrive à `stg_orders`. La seconde part de `stg_orders` et arrive à `orders_by_status`. Le résultat de l’agrégat dépend ainsi directement de la préparation et indirectement de la table brute.

| Fragment lu dans un modèle | Nœud en amont | Conséquence pour le modèle |
| --- | --- | --- |
| `source('incoming', 'orders')` dans `stg_orders` | Source `incoming.orders` | La requête de préparation lit la relation déclarée pour la source |
| `ref('stg_orders')` dans `orders_by_status` | Modèle `stg_orders` | La requête de l’agrégat lit le résultat de la préparation |
| Un nom physique écrit directement dans le SQL | La relation physique indiquée | La base peut lire cette relation, mais le nom écrit en SQL ne déclare pas à lui seul un lien dbt vers le modèle correspondant |

La dépendance impose un ordre quand une même construction sélectionne les deux modèles. Si `stg_orders` est une table, la construction met d’abord cette table à disposition. Ensuite, la requête de l’agrégat lit les lignes préparées. La source apparaît en amont dans le graphe. Son chargement doit être prêt pour que la requête de préparation lise le lot attendu. Ce chargement vient du système d’ingestion et figure ici comme condition de l’exemple.

L’ordre du graphe et le périmètre d’une construction sont deux informations distinctes. Si la sélection comprend seulement `orders_by_status` et que la table `stg_orders` existe déjà, l’agrégat peut être calculé à partir de cette table. La présence de la flèche ne suffit pas à reconstruire automatiquement toute la chaîne en amont. L’équipe qui veut valider un changement dans la préparation examine les deux modèles ensemble, avec une sélection qui comprend la préparation et l’agrégat. Les résultats décrivent alors la chaîne modifiée plutôt qu’un agrégat calculé sur une préparation antérieure.

## Exemple résolu · suivre le changement de grain

La préparation restitue `101 → paid`, `102 → pending` et `103 → paid`. Elle fournit trois lignes car le modèle conserve le grain d’une ligne par commande dans cet extrait. L’agrégat demande à SQL de former un groupe pour chaque valeur distincte de `status`, puis de calculer `count(*)` dans chaque groupe.

| Étape logique | Élément suivi | Résultat de l’étape |
| --- | --- | --- |
| Lire la préparation | Lignes 101, 102 et 103 | Trois lignes au grain commande |
| Former le groupe `paid` | Lignes 101 et 103 | Deux lignes dans ce groupe |
| Former le groupe `pending` | Ligne 102 | Une ligne dans ce groupe |
| Produire un résultat par groupe | Les deux groupes existants | Deux lignes au grain statut |

La valeur 2 est calculée en comptant les lignes 101 et 103. Elle représente deux commandes distinctes parce que chacune apparaît exactement une fois en entrée. Si 101 était dupliquée, `count(*)` passerait à 3 pour `paid`, alors que le groupe contiendrait toujours seulement les identifiants 101 et 103. Le graphe permet de retrouver la préparation où regarder, puis le contrôle d’unicité permet de juger l’interprétation du compte.

## Exemple résolu · un défaut amont, un SQL d’agrégat identique

Dans la version de référence, la préparation applique `lower(trim(status))`. La version proposée retire `trim`. La commande 101 retrouve alors des espaces en sortie. Dans la convention de comparaison de cet exemple, les espaces distinguent `' paid '` de `'paid'`. La commande 103 continue à alimenter `'paid'` et la commande 102 continue à alimenter `'pending'`.

| Version de la préparation | Groupe produit | Commandes comptées | `order_count` |
| --- | --- | --- | ---: |
| Référence | `'paid'` | 101, 103 | 2 |
| Référence | `'pending'` | 102 | 1 |
| Proposition | `' paid '` | 101 | 1 |
| Proposition | `'paid'` | 103 | 1 |
| Proposition | `'pending'` | 102 | 1 |

La préparation proposée change le nombre de groupes de deux à trois, même si les trois commandes restent présentes. Un tableau de bord qui lit uniquement la ligne de code `paid` affiche 1 au lieu de 2. La logique de comptage est celle de la version de référence. La variation de la donnée groupée explique le résultat. Cette lecture donne une raison précise de reconstruire les dépendances amont lors d’une validation et de contrôler la convention de statut avant publication.

## Arborescence et fichiers complets du chapitre

Dans Snowflake, la source reçue alimente la préparation, puis la préparation alimente la table de comptage.

```text
commerce_commandes/
└── models/
    ├── staging/
    │   ├── sources.yml
    │   └── stg_orders.sql
    └── marts/
        └── orders_by_status.sql
```

### `models/staging/sources.yml` · fichier complet

```yaml
sources:
  - name: incoming
    database: commerce
    schema: "{{ 'raw' if target.name == 'prod' else 'raw_sample' }}"
    tables:
      - name: orders
        description: État courant des commandes reçu du système de vente.
        columns:
          - name: order_id
            description: Identifiant métier de la commande.
          - name: status
            description: Statut transmis par le système de vente.
          - name: amount
            description: Montant en euros.
          - name: updated_at
            description: Date et heure UTC de la dernière modification métier.
```

### `models/staging/stg_orders.sql` · fichier complet

```sql
{{ config(materialized='table') }}

select
    order_id,
    lower(trim(status)) as status,
    amount,
    updated_at
from {{ source('incoming', 'orders') }}
```

### `models/marts/orders_by_status.sql` · fichier complet

```sql
{{ config(materialized='table') }}

select
    status,
    count(*) as order_count
from {{ ref('stg_orders') }}
group by status
```

[Choisir une matérialisation](04_materialisations.md) **⇐** [PLAN](00_plan.md) **⇒** [Distinguer tests de données et tests unitaires](06_tests.md)

[Faire le quiz](../../../quiz/integration/dbt/05_dependances_quiz_01.md)
