# Choisir une matérialisation

**Objectif.** Relier la forme d’un modèle à ses usages, au coût de lecture et au coût d’actualisation.

[Arborescence et fichiers complets du chapitre](#arborescence-et-fichiers-complets-du-chapitre)

La **matérialisation** indique comment dbt met à disposition le résultat décrit par le SQL.

| Forme | Où se fait le travail | Usage |
| --- | --- | --- |
| `view` | La base exécute la requête lors de la lecture | Transformation simple et besoin de lire les données à jour |
| `table` | Le calcul complet produit une table | Résultat lu souvent et coût de reconstruction acceptable |
| `incremental` | Après la première construction, le modèle traite un sous-ensemble selon sa logique et sa stratégie | Gros volumes et changements identifiables |
| `ephemeral` | Le SQL est intégré à celui des modèles qui le référencent | Étape intermédiaire légère utilisée dans dbt |

Une vue matérialisée dépend de la plateforme. Pour un modèle incrémental, les arrivées tardives, les corrections et les suppressions demandent des règles explicites. Une évolution du SQL peut aussi nécessiter de reconstruire les données déjà publiées.

## Exemple · deux réglages pour un même modèle

Dans `dbt_project.yml`, `+materialized: view` fixe une vue par défaut pour les modèles du projet. Dans `models/staging/stg_orders.sql`, `{{ config(materialized='table') }}` définit le réglage de ce modèle. En rapprochant ces lignes, on peut prévoir quelle relation dbt construit.

Dans cet exemple, le catalogue indique une table. L’échantillon contient toujours les trois mêmes commandes. Pour un modèle SQL, `config()` l’emporte sur le réglage YAML du modèle et sur celui du projet. [Priorité des configurations dbt](https://docs.getdbt.com/reference/define-configs)

## La forme du résultat et le moment du calcul

Le SQL de `stg_orders` dit comment lire les commandes et uniformiser leur statut. Sa matérialisation détermine comment ce résultat sera disponible. Dans l’exemple avec `config(materialized='table')`, la règle du modèle est plus spécifique que la valeur par défaut du projet. Après construction, le lecteur dispose d’une table issue de la requête. Si l’équipe utilisait la vue du projet, le même SQL et les mêmes entrées produiraient le même résultat à cet instant. La différence devient observable quand l’entrée évolue ou que les lecteurs réutilisent souvent le même calcul.

Une vue ordinaire stocke une définition. Quand un lecteur l’interroge, la base évalue cette définition sur les relations qu’elle référence. Une table stocke les lignes calculées lors de la construction. Le lecteur bénéficie du résultat préparé, avec la fraîcheur de la dernière construction réussie. Matérialiser en table peut éviter de répéter une transformation coûteuse pour chaque lecteur, au prix de calcul et de stockage lors des reconstructions. Une vue matérialisée repose pour sa part sur les mécanismes de stockage et de rafraîchissement pris en charge par la plateforme. Son comportement dépend de ces mécanismes. [Matérialisations dbt](https://docs.getdbt.com/docs/build/materializations)

Un modèle éphémère, `ephemeral`, découpe le SQL du projet en étapes logiques. La transformation est insérée dans la requête de son consommateur dbt. Quand deux consommateurs l’utilisent, chacun peut effectuer ce calcul dans sa propre requête. Dans le cas des commandes, si `stg_orders` était éphémère et que l’agrégat était une table, le lecteur consulterait la table d’agrégat au rythme de ses constructions. Le caractère éphémère concerne l’étape de préparation, tandis que la disponibilité du résultat final dépend de l’agrégat.

## Exemple résolu · une correction arrivée après le premier calcul

Le premier calcul donne 101 et 103 en `paid`, 102 en `pending`. La dernière valeur de `updated_at` déjà publiée est le 1er janvier à 11 h pour la commande 103. Ensuite, le chargement remplace la ligne 102 dans la source par une version corrigée. Le système amont date cette correction du 1er janvier à 10 h 30. Elle est arrivée après le premier calcul, mais l’heure métier est antérieure à 11 h.

| Commande | État stocké lors du premier calcul | État reçu dans la source après la correction |
| --- | --- | --- |
| 101 | `paid`, 09 h 00 | `paid`, 09 h 00 |
| 102 | `pending`, 10 h 00 | `paid`, 10 h 30 |
| 103 | `paid`, 11 h 00 | `paid`, 11 h 00 |

Dans le tableau suivant, un lecteur compte les états à partir de la préparation telle qu’elle lui est disponible. Pour l’éphémère, le consommateur est une vue qui agrège directement la préparation intégrée. Pour l’incrémental, l’exemple suppose une stratégie capable de remplacer une ligne par `order_id` et une seule ligne par clé dans la cible ainsi que dans les entrées retenues.

| Choix | Traitement après réception de la correction | Résultat pour 102 | Lignes par statut |
| --- | --- | --- | --- |
| Vue | Lue après que la correction est disponible dans la source | `paid` | `paid` 3 |
| Table | Lue avant reconstruction | `pending` | `paid` 2, `pending` 1 |
| Table | Lue après reconstruction à partir de la source corrigée | `paid` | `paid` 3 |
| Incrémental avec seuil strict | Garde les lignes dont `updated_at` est strictement supérieur à 11 h. Aucune ligne ne passe. | `pending` | `paid` 2, `pending` 1 |
| Incrémental avec fenêtre de reprise | Garde les lignes dont `updated_at` est supérieur ou égal à 10 h, une heure avant le maximum déjà publié. 102 et 103 sont reprises. | `paid` | `paid` 3 |
| Éphémère, consommé par la vue | La lecture applique le SQL intégré à la source corrigée | `paid` | `paid` 3 |

### Le filtre de la variante incrémentale

Cette variante représente un autre choix pour le même fichier. Le projet de référence conserve la version matérialisée en table, reproduite dans les fichiers du chapitre. Dans la variante, `merge` rapproche les lignes nouvelles et celles déjà stockées à partir de `order_id`. La clause conditionnelle Jinja apparaît dans le SQL compilé quand dbt effectue une actualisation incrémentale et que la table existe déjà.

Dans cette version de `models/staging/stg_orders.sql`, le passage suivant délimite la fenêtre relue.

```sql
{% if is_incremental() %}
where updated_at >= coalesce(
    (select dateadd(hour, -1, max(updated_at)) from {{ this }}),
    updated_at
)
{% endif %}
```

`this` désigne la table de destination existante. Avec un maximum à 11 h, `dateadd` recule le seuil à 10 h. La requête retient 102 et 103. Si la destination est vide, le maximum vaut `NULL` et `coalesce` choisit l’heure de la ligne d’entrée. La comparaison conserve alors chaque ligne dont l’horodatage est renseigné, ce que suppose ce cas. Lors de la première construction, le bloc conditionnel est absent et la requête lit toutes les lignes. [Filtre et clé d’un modèle incrémental](https://docs.getdbt.com/docs/build/incremental-models)

Le groupe `pending` disparaît quand les trois lignes portent `paid`. L’agrégation illustrée crée uniquement les groupes présents. La fenêtre de reprise permet de resélectionner la correction de 10 h 30. La stratégie remplace 102 par son nouvel état et réécrit 103 avec les mêmes valeurs. La commande 101 reste disponible dans la cible grâce à la première construction. Avec un simple ajout de toutes les lignes sélectionnées, les anciennes lignes seraient conservées et 102 et 103 seraient comptées une seconde fois.

## Choisir une règle d’actualisation

L’incrémental suppose deux décisions. Le filtre choisit les entrées à recalculer. La stratégie détermine comment appliquer ces entrées au résultat déjà stocké. Dans l’exemple, la fenêtre d’une heure couvre le retard de cette correction. Une correction datée de 09 h 30 passerait hors de la fenêtre lors d’une lecture du même état cible. Le choix de la fenêtre dépend donc des retards que l’équipe souhaite accepter et du coût des lignes relues. Quand la source fournit une heure de chargement fiable, cette heure peut aider à repérer des arrivées tardives dont la date métier est ancienne.

Une suppression physique demande un signal identifiable ou une comparaison permettant de constater que la clé a disparu. Le simple filtre sur les lignes présentes ne retrouve pas la ligne supprimée. De même, si la règle de calcul change pour toutes les commandes, un passage incrémental qui traite seulement le dernier lot peut laisser les anciennes lignes sous l’ancienne règle. Une reconstruction complète remettrait alors toutes les lignes au même calcul. Pour trois commandes, une vue ou une reconstruction complète se justifie facilement. À plus grande échelle, l’équipe compare le coût évité au coût de maintenir ces règles de correction. [Modèles incrémentaux dbt](https://docs.getdbt.com/docs/build/incremental-models)

## Arborescence et fichiers complets du chapitre

Le projet fixe une matérialisation par défaut. La préparation est lue par l’agrégat. Les deux versions SQL ci-dessous représentent deux choix pour cette même étape.

```text
commerce_commandes/
├── dbt_project.yml
└── models/
    └── staging/
        ├── sources.yml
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

### `models/staging/stg_orders.sql` · fichier complet, version matérialisée en table

```sql
{{ config(materialized='table') }}

select
    order_id,
    lower(trim(status)) as status,
    amount,
    updated_at
from {{ source('incoming', 'orders') }}
```

### `models/staging/stg_orders.sql` · fichier complet, variante incrémentale

```sql
{{ config(
    materialized='incremental',
    incremental_strategy='merge',
    unique_key='order_id'
) }}

select
    order_id,
    lower(trim(status)) as status,
    amount,
    updated_at
from {{ source('incoming', 'orders') }}
{% if is_incremental() %}
where updated_at >= coalesce(
    (select dateadd(hour, -1, max(updated_at)) from {{ this }}),
    updated_at
)
{% endif %}
```

[Modèles de préparation et grain](03_premier-modele.md) **⇐** [PLAN](00_plan.md) **⇒** [Lire les dépendances entre modèles](05_dependances.md)

[Faire le quiz](../../../quiz/integration/dbt/04_materialisations_quiz_01.md)
