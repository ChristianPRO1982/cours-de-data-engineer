# Distinguer tests de données et tests unitaires

**Objectif.** Relier un contrôle à sa preuve et interpréter un échec.

[Arborescence et fichiers complets du chapitre](#arborescence-et-fichiers-complets-du-chapitre)

Un **test de données** vérifie une règle sur une relation disponible. Sa requête renvoie les lignes qui violent la règle. Zéro ligne signifie que le test passe sur les données observées. `not_null` vérifie la présence, `unique` l’unicité, `accepted_values` une liste de valeurs et `relationships` une référence à une autre relation.

Un test **générique** s’applique à plusieurs ressources. Un test générique personnalisé peut par exemple repérer les chaînes vides après `trim`, tandis que `not_null` traite les valeurs absentes. Un test **singulier** décrit une règle particulière. Pour les montants, l’équipe veut retrouver les lignes entières qui enfreignent la règle.

### Le prédicat du contrôle de montant

Le fichier se trouve dans `tests/` à la racine du projet. Une requête de test singulier dans ce dossier représente un contrôle autonome que dbt peut relier à `stg_orders` grâce à `ref()`. Les deux prédicats repèrent les montants négatifs ou absents.

La dernière ligne de `tests/order_amount_is_valid.sql` définit les deux cas que la requête retient.

```sql
where amount < 0 or amount is null
```

| Situation | Lignes en défaut | Conclusion |
| --- | --- | --- |
| Trois commandes initiales | Aucune | La règle est respectée |
| Montant de 101 remplacé par −12,50 € | `101`, −12,50 € | Une anomalie de données viole la règle |

Un **test unitaire** compare une transformation à un résultat attendu sur une entrée fictive. Pour l’entrée `' PAID '`, la sortie attendue est `paid`. Si la transformation se limite à `trim`, la sortie devient `PAID` et le test échoue même avec des données d’entrée valides. Un test de données sur le résultat construit et un test unitaire couvrent ainsi deux types de défauts. [Tests de données dbt](https://docs.getdbt.com/docs/build/data-tests) · [Tests unitaires dbt](https://docs.getdbt.com/docs/build/unit-tests)

## Ce que retourne un test de données

Le test SQL sur les montants retourne les commandes dont le montant est inférieur à zéro ou absent. Dans ce cours, la règle métier autorise une commande d’un montant égal à 0 €. La valeur SQL `NULL` signifie que le montant est inconnu. La condition `amount < 0` cible les montants négatifs et la condition `amount is null` repère les absences. SQL traite la comparaison de `NULL` à zéro comme inconnue. La seconde condition permet donc de faire apparaître explicitement ce cas dans les lignes en défaut.

| Commande | Montant dans un lot de validation | Évaluation de la règle | Ligne retournée |
| --- | ---: | --- | --- |
| 101 | −12,50 € | Négatif | 101, −12,50 € |
| 102 | 0,00 € | Montant présent et égal à zéro | Aucune |
| 103 | `NULL` | Montant absent | 103, `NULL` |

La requête produit deux lignes pour ce lot. Sur le lot initial, où les trois montants sont positifs et présents, elle produit zéro ligne. Ces résultats identifient les anomalies selon la règle choisie. Pour déterminer leur origine, l’équipe compare ensuite la source et la préparation. Si 101 valait 12,50 € à l’entrée et −12,50 € après transformation, le changement de signe a eu lieu dans la chaîne examinée. Si les deux relations contiennent −12,50 €, la valeur était déjà présente en amont.

## Associer les contrôles au grain et aux valeurs

Un test générique représente une règle réutilisable appliquée à une colonne ou une relation. Le même contrôle d’unicité peut servir pour `order_id` dans plusieurs modèles. Un test singulier utilise une requête SQL dédiée, comme celle qui regroupe les deux défauts possibles de `amount`. La distinction indique comment la règle est exprimée et réutilisée. Dans les deux cas, l’équipe conçoit le contrôle à partir d’une propriété qu’elle veut pouvoir observer.

| Propriété attendue | Contrôle associé | Exemple de résultat interprétable |
| --- | --- | --- |
| Chaque commande possède un identifiant | `not_null` sur `order_id` | Une ligne sans identifiant constitue un défaut même si les autres clés sont uniques |
| Un identifiant apparaît au plus une fois | `unique` sur `order_id` | Le groupe de clé 102 est signalé s’il apparaît deux fois |
| Chaque statut est présent | `not_null` sur `status` | Un statut `NULL` est signalé |
| Un statut renseigné appartient aux codes du parcours | `accepted_values` avec `paid` et `pending` | `' paid '` est signalé dans une comparaison qui distingue les espaces |
| Un statut renseigné existe dans un référentiel | `relationships` vers la colonne de code | `unknown` est signalé si le référentiel ne contient que `paid` et `pending` |
| Le code de référence identifie au plus une ligne | `unique` sur le code du référentiel | Deux lignes de code `paid` sont signalées avant que leur jointure multiplie des commandes |

La présence et l’unicité d’un identifiant établissent ensemble que chaque ligne a sa propre clé. Le test de relation vers le référentiel traite la présence des correspondances. Si le référentiel contient deux lignes `paid`, les commandes 101 et 103 trouvent bien une correspondance. Le test de relation peut réussir alors que la jointure produira deux lignes par commande payée. Le contrôle d’unicité sur le référentiel cible ce second défaut. [Tests génériques et singuliers de dbt](https://docs.getdbt.com/docs/build/data-tests)

## Les lignes attendues par le test unitaire

Les règles propres à `stg_orders` sont déclarées dans un fichier YAML à côté du modèle SQL. Le bloc `models` associe des tests de données aux colonnes du modèle. Le bloc `unit_tests` associe des entrées fictives et une sortie attendue à la logique SQL du même modèle.

Dans `models/staging/stg_orders.yml`, ces lignes correspondent au résultat attendu, après les entrées définies dans `given`.

```yaml
    expect:
      rows:
        - {order_id: 101, status: paid}
        - {order_id: 102, status: pending}
```

`given` fournit deux lignes à la place de l’entrée de `stg_orders` pour ce scénario. `expect` retient les colonnes utiles à la comparaison, ici l’identifiant et le statut produit. Le montant et l’heure sont présents dans les entrées puisque le SQL du modèle les sélectionne. Le test singulier sur le montant est déjà défini par son propre fichier SQL. La vérification de correspondance avec un référentiel présentée dans le tableau illustre une règle supplémentaire. Les tests de données déclarés pour ce modèle restent ceux du YAML et du fichier SQL affichés dans ce chapitre.

## Exemple résolu · tester la transformation sur un cas choisi

Le test unitaire fournit des lignes d’entrée connues et une sortie attendue. Il permet de choisir un cas qui expose une différence entre deux versions du SQL. Ici, l’équipe veut s’assurer que la règle traite les espaces et la casse. Elle compare la sortie du modèle à la sortie attendue pour les lignes fictives.

| Entrée de statut | Sortie attendue | Sortie de `lower(trim(status))` | Sortie de `trim(status)` |
| --- | --- | --- | --- |
| `' PAID '` | `paid` | `paid` | `PAID` |
| `'pending'` | `pending` | `pending` | `pending` |

La première version satisfait les deux attentes. La version limitée à `trim` satisfait la seconde et échoue sur la première, car la casse diffère. Un test composé seulement de la commande déjà normalisée `pending` réussirait pour les deux versions. Le choix de l’entrée est donc ce qui rend le test capable de départager les deux logiques.

Supposons que ce test unitaire passe et qu’un lot contienne un doublon de 102. Le modèle a bien normalisé les valeurs dans le cas unitaire, et le test de données sur `order_id` détecte séparément le doublon dans le lot. À l’inverse, un lot dont tous les statuts arrivent déjà en minuscules peut satisfaire le test de valeurs admises malgré une transformation qui a perdu `lower`. Le cas unitaire avec `' PAID '` expose cette régression même dans ce contexte. L’équipe s’appuie sur les deux preuves lorsqu’elle veut défendre à la fois la logique et l’état du résultat construit. [Tests unitaires dbt](https://docs.getdbt.com/docs/build/unit-tests)

## Arborescence et fichiers complets du chapitre

Les tests unitaires fournissent des entrées au modèle de préparation. Les tests de données examinent sa relation construite dans Snowflake.

```text
commerce_commandes/
├── models/
│   └── staging/
│       ├── sources.yml
│       ├── stg_orders.sql
│       └── stg_orders.yml
└── tests/
    └── order_amount_is_valid.sql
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

### `tests/order_amount_is_valid.sql` · fichier complet

```sql
select order_id, amount
from {{ ref('stg_orders') }}
where amount < 0 or amount is null
```

[Lire les dépendances entre modèles](05_dependances.md) **⇐** [PLAN](00_plan.md) **⇒** [Documentation et traçabilité des modèles](07_documentation.md)

[Faire le quiz](../../../quiz/integration/dbt/06_tests_quiz_01.md)
