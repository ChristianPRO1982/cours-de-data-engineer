# Historiser les changements avec un snapshot

**Objectif.** Lire une période de validité, distinguer la clé métier de la version et expliquer les limites d’un historique observé.

[Arborescence et fichiers complets du chapitre](#arborescence-et-fichiers-complets-du-chapitre)

Un **snapshot** conserve les versions observées d’un enregistrement dont la source expose l’état courant. Cette approche correspond à l’historisation de type 2. La clé métier doit être stable et unique dans chaque état de la source.

| Stratégie | Critère de changement | Limite |
| --- | --- | --- |
| `timestamp` | `updated_at` a avancé pour la même clé | Dépend d’une mise à jour fiable de l’horodatage |
| `check` | Une des colonnes comparées a changé | Le choix des colonnes détermine les changements visibles |

Plusieurs événements entre deux observations peuvent être absents du snapshot. La gestion des suppressions physiques dépend du réglage choisi. [Snapshots dbt](https://docs.getdbt.com/docs/build/snapshots)

## La source observée et le critère de changement

La définition se trouve dans `snapshots/`, à la racine du projet. L’équipe veut conserver les états transmis par le système de vente, indépendamment des évolutions de la macro de préparation. Le snapshot observe donc la source directement. Les valeurs de statut de la commande 102 sont ici présentées telles qu’elles arrivent, déjà en minuscules pour cet exemple.

Dans `snapshots/orders_history.yml`, ces trois paramètres relient les observations et déterminent quand ouvrir une version.

```yaml
      unique_key: order_id
      strategy: timestamp
      updated_at: updated_at
```

`relation` désigne la table observée. Le premier `updated_at` est le nom du réglage dbt et le second celui de la colonne source à comparer. `unique_key` sert à retrouver la même commande d’une observation à l’autre. Avec la convention de nommage dbt par défaut, le schéma personnalisé `snapshots` s’ajoute à celui de la cible. En production, la relation est donc `commerce.published_snapshots.orders_history`. Le réglage `hard_deletes: ignore` correspond au choix du cas de conserver la dernière version active lorsqu’une ligne disparaît physiquement de la source. [Définition YAML des snapshots](https://docs.getdbt.com/docs/build/snapshots) · [Nommage des schémas personnalisés](https://docs.getdbt.com/docs/build/custom-schemas)

## Exemple · état de la commande 102

| Commande | Statut | Début de validité | Fin de validité |
| --- | --- | --- | --- |
| 102 | `pending` | 1er janvier 2026 à 10 h 00 | 2 janvier 2026 à 12 h 00 |
| 102 | `paid` | 2 janvier 2026 à 12 h 00 | NULL |

Le grain est une ligne par version. Dans cet exemple, la borne de début est incluse et la borne de fin est exclue. À midi le 2 janvier, la commande est donc `paid`. La fin nulle indique la version active avec la convention illustrée. Dans la relation créée par dbt, les colonnes de début et de fin sont `dbt_valid_from` et `dbt_valid_to`.

## L’état courant et l’historique lu dans le temps

Dans la source de commandes, la ligne 102 affiche l’état courant. Quand le statut passe à `paid`, la source remplace l’état précédent. Pour lire l’état d’une commande à une date passée, l’équipe a besoin des versions conservées et de leurs périodes de validité. Le snapshot observe la source lors de passages successifs. Lorsqu’il détecte un changement pour une commande déjà connue, il clôt la version précédente et conserve une version supplémentaire.

L’identifiant métier `order_id` relie les observations de la même commande. Pour identifier une ligne d’historique dans le cas illustré, on utilise la commande et son début de validité. Deux lignes portant 102 sont donc attendues dans le snapshot si ce sont deux versions. Ce même doublon d’identifiant constituerait un défaut dans une préparation décrivant l’état courant. La relation et le besoin déterminent le grain pertinent.

| Instant d’observation fictif | État lu dans la source | Horodatage `updated_at` | Décision selon la stratégie `timestamp` |
| --- | --- | --- | --- |
| 1er janvier, 10 h 00 | 102, `pending`, 25,00 € | 1er janvier, 10 h 00 | Première observation de la commande, ouverture de la version `pending` |
| 2 janvier, 12 h 00 | 102, `paid`, 25,00 € | 2 janvier, 12 h 00 | Horodatage plus récent, clôture de la version `pending` et ouverture de la version `paid` |
| 2 janvier, 13 h 00 | 102, `paid`, 25,00 € | 2 janvier, 12 h 00 | Horodatage identique, la version `paid` reste active |

Dans cet exemple, les passages sont alignés sur les instants de modification pour les deux premiers relevés. Avec la stratégie `timestamp`, les dates de validité illustrées sont dérivées des horodatages fournis par la source. À 13 h, la répétition de la même observation laisse les deux lignes d’historique déjà obtenues. Dans une source qui réutiliserait le même identifiant pour une autre commande, le rattachement à la clé 102 confondrait les observations des deux entités. La stabilité de cette clé est donc une hypothèse métier.

## Exemple résolu · interroger les intervalles

Le modèle de lecture retient les versions dont le début est inférieur ou égal à l’instant demandé et dont la fin est strictement supérieure à cet instant ou absente. La fin nulle indique ici que la version est active. Une fin à 12 h et un début à 12 h permettent aux deux versions d’être contiguës.

| Instant demandé | Version `pending` du 1er janvier à 10 h au 2 janvier à 12 h | Version `paid` du 2 janvier à 12 h sans fin | Résultat pour 102 |
| --- | --- | --- | --- |
| 1er janvier, 09 h 59 | Début après l’instant demandé | Début après l’instant demandé | Aucune version disponible |
| 2 janvier, 11 h 59 | Instant compris dans l’intervalle | Début après l’instant demandé | `pending` |
| 2 janvier, 12 h 00 | Fin atteinte, donc version exclue | Début atteint, donc version incluse | `paid` |
| 2 janvier, 13 h 00 | Version terminée | Version active | `paid` |

Si on incluait les deux bornes dans ce même exemple, les deux lignes correspondraient à 12 h. Une jointure à cet instant pourrait compter 102 deux fois. Avec une borne de fin exclue, le raccord permet de sélectionner une version à la fois. Si l’équipe compte les commandes en attente au 2 janvier à 11 h 59, 102 contribue à l’indicateur. À midi précis, elle contribue au groupe des commandes payées.

## Déterminer ce que le snapshot peut observer

Un système amont pourrait afficher `processing` pour 102 à 11 h le 2 janvier, puis écraser cet état par `paid` à 12 h. Les passages du tableau voient seulement `pending`, puis `paid`. L’historique enregistré conserve ces deux versions. L’intervalle `pending` jusqu’à midi signifie alors que l’historique représente les changements capturés par les observations et les horodatages utilisés. Pour analyser chaque transition, l’équipe aurait besoin d’une entrée qui conserve les événements intermédiaires.

La stratégie `timestamp` dépend d’un horodatage qui avance lors des changements. Si l’état 102 passe à `paid` avec un horodatage resté au 1er janvier à 10 h, la stratégie ne détecte pas ce changement dans les conditions du cas. Une stratégie `check` qui compare `status` détecte l’écart entre `pending` et `paid` lors de la seconde observation. Si seul le montant change et que `status` est la seule colonne comparée, ce changement reste hors de l’historique. En cas de disparition physique de 102, une configuration qui ignore les suppressions laisse sa dernière version active. Une configuration qui invalide la version sur suppression permet de clore cette version au passage où l’absence est constatée. Le choix dépend de la signification métier d’une absence de la source. [Snapshots dbt](https://docs.getdbt.com/docs/build/snapshots)

## Arborescence et fichiers complets du chapitre

Le snapshot interroge la table brute de Snowflake à chaque passage. La table d’historique persiste entre les passages.

```text
commerce_commandes/
├── models/
│   └── staging/
│       └── sources.yml
└── snapshots/
    └── orders_history.yml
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

### `snapshots/orders_history.yml` · fichier complet

```yaml
snapshots:
  - name: orders_history
    relation: source('incoming', 'orders')
    description: Versions observées de l’état courant des commandes.
    config:
      schema: snapshots
      unique_key: order_id
      strategy: timestamp
      updated_at: updated_at
      hard_deletes: ignore
```

[Référentiels versionnés et seeds](09_seeds.md) **⇐** [PLAN](00_plan.md) **⇒** [CI/CD et exécutions régulières avec dbt](11_ci-cd.md)

[Faire le quiz](../../../quiz/integration/dbt/10_snapshots_quiz_01.md)
