# Documentation et traçabilité des modèles

**Objectif.** Lire une fiche de modèle et expliquer l’origine d’un indicateur.

[Arborescence et fichiers complets du chapitre](#arborescence-et-fichiers-complets-du-chapitre)

Une fiche précise ce que représente une ligne, le sens des colonnes et, si nécessaire, les unités et les conventions. Le **lineage** représente les dépendances entre sources et transformations. Il aide à comprendre l’origine d’une donnée et à repérer les usages touchés par une modification.

| Champ de la fiche | Extrait commenté |
| --- | --- |
| Modèle | `orders_by_status` |
| Grain | Une ligne par statut normalisé |
| Métrique | `order_count` compte les lignes du modèle de préparation |
| Amont direct | `stg_orders` normalise les statuts |
| Origine | `incoming.orders` représente la table reçue |

Si le résultat contient deux commandes `paid`, la fiche explique ce qui est compté. Le graphe permet ensuite de remonter à la transformation de casse et à la source. Une inspection des jointures et du grain reste utile pour savoir si le nombre de lignes correspond bien au nombre d’entités souhaité. [Documentation dbt](https://docs.getdbt.com/docs/build/documentation)

## La définition du compte dans la documentation

`models/marts/orders_by_status.yml` se trouve à côté de `models/marts/orders_by_status.sql`. La clé `name` permet à dbt de rattacher les descriptions au bon modèle. Le graphe provient des références du SQL, tandis que le YAML décrit le sens à donner au résultat.

Ces lignes de `models/marts/orders_by_status.yml` explicitent la condition à laquelle le compte représente des commandes.

```yaml
      - name: order_count
        description: >
          Nombre de lignes de stg_orders dans le groupe. Il correspond au
          nombre de commandes lorsque chaque order_id y apparaît une fois.
```

Le signe `>` ouvre une description sur plusieurs lignes, lue ici comme un paragraphe. Une personne qui trouve ce modèle dans la documentation voit ainsi la condition qui permet d’interpréter son compte. Dans `models/staging/stg_orders.yml`, les lignes `not_null` et `unique` sous `order_id` vérifient la présence et l’unicité qui permettent cette lecture du compte. [Propriété de description dans dbt](https://docs.getdbt.com/reference/resource-properties/description)

## Décrire la relation du point de vue du lecteur

Un lecteur qui découvre `orders_by_status` doit pouvoir dire quelles opérations ont donné le nombre affiché et dans quelles conditions il a le sens attendu. Le nom `order_count` évoque des commandes. Le SQL utilise `count(*)` sur `stg_orders`. Pour passer de « nombre de lignes » à « nombre de commandes », la fiche doit donc rendre visible l’hypothèse d’une ligne par commande dans la préparation.

| Élément documenté | Description pour `orders_by_status` | Conséquence pour la lecture |
| --- | --- | --- |
| Périmètre | Commandes présentes dans l’extrait courant de la source | Une commande absente de cet extrait ne contribue à aucun groupe |
| Clé du résultat | `status`, un code normalisé | Une ligne représente un groupe tel que `paid` |
| Valeur publiée | `order_count`, entier égal au nombre de lignes du groupe | Le nombre convient à un comptage de commandes si les lignes amont sont uniques par commande |
| Convention de format | Espaces aux extrémités retirés, texte en minuscules | `' PAID '` et `'PAID'` contribuent au même groupe |
| Présence des groupes | Seuls les statuts observés apparaissent | Si toutes les commandes deviennent `paid`, le groupe `pending` disparaît de cette requête |
| Conditions de fraîcheur | Dans cette illustration, l’agrégat est une table reconstruite après le chargement | Le nombre représente le lot de la dernière construction réussie |

La description indique notamment pourquoi le lecteur voit une ligne pour `paid` et une ligne pour `pending`. Elle décrit aussi le cas où aucun résultat n’existe pour un code. Pour afficher une ligne `pending` avec la valeur 0 lorsque le statut est absent, il faudrait partir d’une liste de statuts et la rapprocher du comptage. Le SQL du parcours regroupe les lignes présentes et donne donc un résultat de deux lignes sur le premier lot et d’une seule ligne si les trois statuts sont `paid`.

## Exemple résolu · justifier le nombre affiché

Dans le lot fictif construit à 11 h 15, l’agrégat affiche `paid` avec `order_count = 2`. Le graphe remonte de `orders_by_status` à `stg_orders`, puis de la préparation à `incoming.orders`. En inspectant les lignes de ce même lot, on obtient le relevé suivant.

| Niveau de la chaîne | Valeurs pertinentes | Ce que ces valeurs établissent |
| --- | --- | --- |
| Résultat publié | `paid → 2` et `pending → 1` | Deux lignes de sortie, chacune au grain statut |
| Préparation | `101 → paid`, `102 → pending`, `103 → paid` | Deux lignes contribuent précisément au groupe `paid` |
| Source brute | `101 → ' PAID '`, `102 → 'pending'`, `103 → 'PAID'` | Les deux écritures brutes de l’état payé ont été ramenées au même code |
| Contrôle d’unicité de la préparation | Aucune répétition de `order_id` dans le lot | Les deux lignes payées correspondent à deux commandes distinctes |

Le graphe indique les relations qu’il faut rapprocher. Le SQL explique la normalisation et le regroupement. Le relevé du lot fournit les valeurs et le résultat du contrôle. Ces trois éléments permettent de répondre précisément à une demande de justification de l’indicateur. Dans un second lot hypothétique, deux copies de 101 et une ligne 103 produiraient `paid → 3`. La comparaison des identifiants donnerait seulement deux commandes distinctes. La fiche du modèle et la lecture du SQL permettraient alors de rattacher l’écart à la violation du grain amont.

## Utiliser le lineage pour évaluer une modification

Supposons que l’équipe propose d’exposer le code `settled` à la place de `paid` pour identifier les commandes payées. Dans `stg_orders`, 101 et 103 prendraient le code `settled`. L’agrégat produirait `settled → 2` et `pending → 1`. Le total resterait égal à trois, mais un lecteur dont le filtre cherche `paid` ne retrouverait aucune ligne payée. À la lecture du graphe, l’agrégat est le premier consommateur dbt à examiner. La définition documentée du code permet de comprendre pourquoi sa stabilité est importante pour les usages.

Le lineage décrit les dépendances connues du projet et de la documentation disponible. Un rapport qui interroge directement la table peut être extérieur à ce graphe. L’équipe complète donc le relevé des modèles dépendants par les usages connus du résultat publié. La fiche, le graphe et le SQL apportent chacun une information différente à cette décision de changement. [Documentation dbt](https://docs.getdbt.com/docs/build/documentation)

## Arborescence et fichiers complets du chapitre

Le tableau de bord lit l’agrégat. Son SQL et sa documentation permettent de remonter à la préparation, à ses contrôles et à la source dans Snowflake.

```text
commerce_commandes/
└── models/
    ├── staging/
    │   ├── sources.yml
    │   ├── stg_orders.sql
    │   └── stg_orders.yml
    └── marts/
        ├── orders_by_status.sql
        └── orders_by_status.yml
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

### `models/staging/stg_orders.yml` · fichier complet

```yaml
models:
  - name: stg_orders
    description: État courant préparé des commandes, une ligne par commande.
    columns:
      - name: order_id
        data_tests:
          - not_null
          - unique
      - name: status
        data_tests:
          - not_null
          - accepted_values:
              arguments:
                values: [paid, pending]

unit_tests:
  - name: normalise_statuts_commandes
    model: stg_orders
    given:
      - input: source('incoming', 'orders')
        format: dict
        rows:
          - {order_id: 101, status: ' PAID ', amount: 12.50, updated_at: '2026-01-01 09:00:00'}
          - {order_id: 102, status: 'pending', amount: 25.00, updated_at: '2026-01-01 10:00:00'}
    expect:
      rows:
        - {order_id: 101, status: paid}
        - {order_id: 102, status: pending}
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

### `models/marts/orders_by_status.yml` · fichier complet

```yaml
models:
  - name: orders_by_status
    description: >
      Décompte des commandes du lot courant. Une ligne par statut présent
      dans stg_orders. Le résultat est reconstruit après le chargement amont.
    columns:
      - name: status
        description: Code de statut préparé, en minuscules et sans espaces aux extrémités.
      - name: order_count
        description: >
          Nombre de lignes de stg_orders dans le groupe. Il correspond au
          nombre de commandes lorsque chaque order_id y apparaît une fois.
```

[Distinguer tests de données et tests unitaires](06_tests.md) **⇐** [PLAN](00_plan.md) **⇒** [Réutiliser une expression SQL avec une macro](08_macros.md)

[Faire le quiz](../../../quiz/integration/dbt/07_documentation_quiz_01.md)
