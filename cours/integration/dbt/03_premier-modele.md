# Modèles de préparation et grain

**Objectif.** Expliquer l’effet d’une normalisation sur les valeurs et sur le nombre de lignes.

[Arborescence et fichiers complets du chapitre](#arborescence-et-fichiers-complets-du-chapitre)

Un modèle SQL décrit un résultat. dbt le construit sous la forme prévue par sa matérialisation. Un modèle de **préparation** ou *staging* renomme, convertit ou normalise les champs d’une source. Dans une architecture médaillon, il peut appartenir à la couche Silver.

## La projection du modèle de préparation

`models/staging/stg_orders.sql` se trouve à côté de `models/staging/sources.yml`, qui déclare la table reçue. Le nom `stg_orders` vient du nom du fichier SQL. La première ligne choisit une table pour ce modèle. Le chapitre suivant revient sur ce choix. Le reste du fichier décrit la projection, c’est-à-dire les colonnes que renvoie la requête. `trim` retire les espaces aux extrémités, puis `lower` uniformise la casse.

Ces lignes de `models/staging/stg_orders.sql` montrent la colonne de statut recalculée et deux colonnes reprises telles quelles.

```sql
    lower(trim(status)) as status,
    amount,
    updated_at
```

| Commande | Statut de la source | Statut du modèle | Montant |
| --- | --- | --- | ---: |
| 101 | `' PAID '` | `paid` | 12,50 € |
| 102 | `'pending'` | `pending` | 25,00 € |
| 103 | `'PAID'` | `paid` | 7,50 € |

Le **grain** désigne ce que représente une ligne. Ici, le grain visé est une ligne par commande. Cette projection produit une ligne par ligne d’entrée. Si la source répète un identifiant, le résultat le répète aussi. Une règle d’unicité apporte une preuve distincte de la normalisation.

## Du SQL à la relation préparée

Le modèle `stg_orders` donne un vocabulaire commun aux transformations suivantes. Une **projection** choisit les colonnes affichées pour chaque ligne et peut calculer de nouvelles valeurs dans ces colonnes. Ici, la projection restitue `order_id`, `amount` et `updated_at` directement. Elle calcule le nouveau `status` en deux opérations. SQL calcule d’abord l’appel le plus intérieur, `trim(status)`, puis applique `lower` au résultat. Le mot `as` nomme la colonne calculée. Dans `models/staging/stg_orders.sql`, la ligne `from {{ source('incoming', 'orders') }}` fournit la relation à lire lorsque dbt compile le modèle. En validation, c’est `commerce.raw_sample.orders`. La table produite pour la proposition 42 est `commerce.ci_42.stg_orders`.

| Commande | Valeur d’entrée | Après `trim` | Après `lower` | Montant repris |
| --- | --- | --- | --- | ---: |
| 101 | `' PAID '` | `'PAID'` | `'paid'` | 12,50 € |
| 102 | `'pending'` | `'pending'` | `'pending'` | 25,00 € |
| 103 | `'PAID'` | `'PAID'` | `'paid'` | 7,50 € |

La commande 101 devient `paid` après retrait des espaces et passage en minuscules. La commande 103 rejoint le même code par le seul changement de casse. Leurs deux lignes sont toujours identifiables dans la sortie. L’agrégation suivante peut alors les ranger dans un seul groupe et obtenir un nombre de lignes égal à 2 pour `paid`. Si l’équipe appliquait seulement `trim`, les deux lignes seraient regroupées sous `PAID`. Le nombre serait encore égal à 2, mais un lecteur qui filtre sur le code convenu `paid` verrait zéro ligne dans une comparaison sensible à la casse. La normalisation fixe donc autant le vocabulaire d’échange que le regroupement.

## Le grain annoncé et le grain observé

Le modèle annonce une ligne par commande. Cette promesse repose sur l’unicité et la présence de `order_id` dans l’entrée, puisque la requête produit une ligne pour chaque ligne lue. Le nombre de lignes et le nombre d’identifiants distincts permettent de distinguer la partie calculée du résultat et la propriété qu’on attend des données.

Supposons qu’un lot contienne deux copies de 102. Les deux portent `'pending'`, 25,00 € et la même heure de mise à jour. La première et la seconde copie sont distinguées ci-dessous par leur position dans l’extrait, une information qui sert à expliquer l’exemple et que le modèle ne publie pas.

| Ligne de l’extrait | `order_id` en sortie | `status` en sortie | `amount` en sortie |
| --- | --- | --- | ---: |
| 1 | 101 | `paid` | 12,50 € |
| 2 | 102 | `pending` | 25,00 € |
| 3 | 102 | `pending` | 25,00 € |
| 4 | 103 | `paid` | 7,50 € |

La base applique le même calcul à chacune des quatre lignes. Le résultat contient donc quatre lignes et trois commandes distinctes. Un `count(*)` par statut donne 2 pour `pending`, alors qu’un seul identifiant appartient à ce groupe. Une somme des montants en attente donne 50,00 €, soit deux fois le montant de la commande 102. Le doublon a une conséquence mesurable même lorsque les valeurs de statut sont toutes correctement normalisées.

Retirer des lignes est une décision de transformation distincte. Un `distinct` sur les colonnes du modèle réduirait l’exemple précédent à trois lignes parce que les deux copies de 102 sont identiques sur les colonnes sélectionnées. Supposons plutôt deux lignes pour 102, l’une avec `pending` à 10 h et l’autre avec `paid` à 12 h. Les deux lignes restent distinctes et un `distinct` les conserve toutes les deux. Si le modèle décrit l’état courant et que la source garantit que l’heure mise à jour ordonne ses versions, une règle qui retient la version la plus récente donne alors 102, `paid`, 25,00 €, à 12 h. Cette règle demande aussi une convention pour les éventuelles égalités. Le cours conserve la projection initiale et traite son unicité comme une propriété à contrôler.

## Le sens des valeurs au-delà de leur format

Un format commun suffit quand deux chaînes expriment déjà le même état métier. Les fonctions de l’exemple laissent `' UNKNOWN '` sous la forme `unknown`. Elles laissent aussi une valeur SQL `NULL` à `NULL`. Le premier résultat représente une chaîne effectivement reçue. Le second signale une valeur absente. Dans le périmètre fictif où seuls `paid` et `pending` sont admis, les deux cas appellent des contrôles complémentaires sur la liste des codes et sur la présence du statut.

La séparation des décisions rend le résultat lisible. Le modèle harmonise la forme du texte. La règle métier définit les codes possibles. Les contrôles de présence et d’unicité vérifient que chaque ligne possède un identifiant et que cet identifiant apparaît une seule fois dans le résultat. Le lecteur de l’indicateur peut alors relier une anomalie de comptage à un doublon et une anomalie de libellé à la convention de statut.

## Arborescence et fichiers complets du chapitre

La table reçue dans Snowflake alimente le modèle de préparation. La table préparée sert ensuite aux modèles métier.

```text
commerce_commandes/
└── models/
    └── staging/
        ├── sources.yml
        └── stg_orders.sql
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

[Déclarer une source dans dbt](02_sources.md) **⇐** [PLAN](00_plan.md) **⇒** [Choisir une matérialisation](04_materialisations.md)

[Faire le quiz](../../../quiz/integration/dbt/03_premier-modele_quiz_01.md)
