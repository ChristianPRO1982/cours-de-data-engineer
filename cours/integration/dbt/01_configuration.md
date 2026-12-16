# Configuration d’un projet dbt et cibles d’exécution

**Objectif.** Distinguer les règles communes du projet, les paramètres de connexion et la cible active.

[Fichiers complets du chapitre](#fichiers-complets-du-chapitre)

## Rôle des deux fichiers

`dbt_project.yml` nomme le projet, indique où trouver les modèles et sélectionne un profil. Dans dbt Core, `profiles.yml` décrit les connexions de ce profil. Une **cible** désigne une configuration particulière. Elle détermine par exemple le schéma par défaut et les droits associés à l’identité de connexion.

## Arborescence du projet de commandes

Le cas suit une boutique en ligne fictive. Son application tient l’état des commandes, l’ingestion les dépose dans Snowflake et l’équipe data publie le nombre de commandes par statut. L’arborescence représente le projet à la fin du parcours. Elle utilise dbt Core 1.10.5 ou une version ultérieure de la branche 1.x avec l’adaptateur Snowflake. `~/` désigne le dossier personnel de l’utilisateur. Le projet est suivi dans un dépôt Git. Le profil de connexion se trouve dans le dossier personnel, en dehors du dépôt. Dans les chapitres suivants, un chemin comme `models/staging/sources.yml` se lit depuis la racine `commerce_commandes/`.

```text
~/
├── .dbt/
│   └── profiles.yml
└── projets/
    └── commerce_commandes/
        ├── dbt_project.yml
        ├── selectors.yml
        ├── models/
        │   ├── staging/
        │   │   ├── sources.yml
        │   │   ├── stg_orders.sql
        │   │   └── stg_orders.yml
        │   └── marts/
        │       ├── orders_by_status.sql
        │       ├── orders_by_status.yml
        │       └── orders_with_labels.sql
        ├── macros/
        │   └── normalize_status.sql
        ├── seeds/
        │   ├── order_status_labels.csv
        │   └── order_status_labels.yml
        ├── snapshots/
        │   └── orders_history.yml
        └── tests/
            └── order_amount_is_valid.sql
```

### Le profil demandé par le projet

Dans `dbt_project.yml`, la ligne suivante désigne le profil à charger.

```yaml
profile: commandes
```

`name` est le nom du projet. Il correspond à la clé sous `models:`, qui fixe ici une vue par défaut pour les modèles du projet. `profile` est le nom du profil que dbt cherche dans le fichier de connexion. Il vaut `commandes`, un nom choisi indépendamment du nom du projet. Les chemins comme `models` et `tests` se lisent depuis le dossier contenant `dbt_project.yml`. `version` décrit la version du projet, `config-version` la forme de ce fichier et `require-dbt-version` la plage de versions du moteur compatible avec le cas.

### La cible par défaut

Dans `~/.dbt/profiles.yml`, la clé `commandes` désigne le profil. La ligne indentée choisit sa cible par défaut.

```yaml
commandes:
  target: dev
```

En YAML, l’indentation indique à quel bloc appartient chaque clé. Au premier niveau, `commandes:` est le profil demandé par le projet. `outputs` contient ses trois cibles. `target: dev` désigne la cible par défaut parmi ces trois entrées. Dans `dev`, `type` désigne l’adaptateur Snowflake, `role` les permissions utilisées, `warehouse` la ressource de calcul, `database` la base et `schema` l’espace de destination par défaut. `threads` limite le nombre de travaux dbt parallèles. La cible de la validation 42 utilise la valeur `ci_42` pour `COMMANDES_CI_SCHEMA`.

Une expression comme `env_var('COMMANDES_SNOWFLAKE_USER')` signifie que dbt lit une valeur fournie par l’environnement d’exécution. Dans le cas étudié, le poste d’Ana, le service de validation et celui de publication fournissent chacun leur propre utilisateur et un chemin vers leur clé privée chiffrée, avec sa phrase secrète. Le préfixe `DBT_ENV_SECRET_` signale à dbt une valeur à masquer dans les journaux. Le YAML montre ainsi l’intégralité de la structure du profil et l’origine de ces valeurs. [Profil dbt Core](https://docs.getdbt.com/docs/local/profiles.yml) · [Connexion Snowflake](https://docs.getdbt.com/docs/local/connect-data-platform/snowflake-setup) · [Variables d’environnement dbt](https://docs.getdbt.com/reference/dbt-jinja-functions/env_var)

| Cible illustrative | Espace d’écriture | Usage |
| --- | --- | --- |
| `dev` | Schéma personnel | Développement |
| `ci` | Schéma isolé pour la validation | Contrôles avant fusion |
| `prod` | Schéma publié | Données consommées par les équipes |

## Fichiers et artefacts

`models/` regroupe les transformations. `macros/` contient du SQL réutilisable et `tests/` des tests SQL. `seeds/` accueille des petits référentiels CSV et `snapshots/` des définitions d’historisation. Les analyses ponctuelles peuvent figurer dans `analyses/` et les dépendances dans `packages.yml`.

Le SQL compilé et le manifeste figurent parmi les artefacts de `target/`. Le manifeste décrit les ressources et leurs liens. Un rapport d’exécution indique l’issue des ressources exécutées. Le catalogue associe des métadonnées physiques à la documentation. Ces éléments aident à diagnostiquer une exécution ou à comparer des états. [Configuration de dbt Core](https://docs.getdbt.com/docs/local/profiles.yml)

## Un même projet dans trois espaces

L’équipe propose un nouveau regroupement des commandes. Elle veut comparer le résultat avant publication et laisser les lecteurs consulter la version déjà publiée pendant cette comparaison. Le projet `commerce_commandes` contient une seule définition active de `stg_orders`. Elle choisit les colonnes à conserver et la manière de normaliser le statut. Le profil `commandes` lui donne trois contextes d’exécution.

Pour suivre la résolution des noms, l’exemple suppose une base fictive `commerce`, des schémas déjà définis et des modèles sans surcharge de schéma ni d’alias. Les destinations ci-dessous suivent alors le schéma par défaut de la cible. Les droits sont une propriété des identités sur la plateforme. L’identité de développement peut écrire dans son espace et lire l’échantillon d’entrée. L’identité de CI peut écrire dans l’espace de la validation. L’identité de production dispose des droits de construction dans l’espace publié.

| Cible active | Identité fictive | Destination de `stg_orders` | Qui consulte le résultat |
| --- | --- | --- | --- |
| `dev` | Analyste du projet | `commerce.dev_ana.stg_orders` | L’analyste qui examine sa modification |
| `ci` | Service de validation | `commerce.ci_42.stg_orders` | Les contrôles de la proposition 42 |
| `prod` | Service de publication | `commerce.published.stg_orders` | Les modèles et lecteurs autorisés en production |

Le modèle `orders_by_status` appelle `ref('stg_orders')` pour retrouver sa préparation. Dans la validation, dbt résout la référence vers `commerce.ci_42.stg_orders` dans les conditions de l’exemple. Le contrôle observe donc la préparation construite pour la proposition 42. Si le modèle utilisait directement `commerce.published.stg_orders`, la validation lirait la préparation publiée, à condition d’avoir les droits de lecture. Elle pourrait alors réussir sur l’ancienne logique alors que la proposition porte précisément sur cette préparation.

Le nom `dev` a ici le rôle de cible par défaut. Quand l’exécution utilise `ci`, c’est le jeu de paramètres de `ci` qui s’applique. La résolution d’une référence tient aussi compte de la configuration de la ressource et des conventions de nommage du projet. Dans ce cas précis, une seconde validation peut utiliser `commerce.ci_43`. Deux propositions portant sur le même modèle peuvent ainsi disposer chacune de leur propre relation. Si les deux écrivaient dans `ci_42`, l’une pourrait remplacer le résultat que l’autre s’apprête à tester. [Schémas personnalisés dans dbt](https://docs.getdbt.com/docs/build/custom-schemas)

### Même logique, données et résultats distincts

L’espace d’écriture indique où la sortie est construite. La déclaration des sources indique quelles relations d’entrée sont lues. Dans cette comparaison, l’équipe lit un échantillon de trois commandes dans `commerce.raw_sample.orders`. Le lot de production dans `commerce.raw.orders` contient ici une quatrième commande payée. Le modèle assemble les résultats avec le même SQL dans chaque cas.

| Contexte | Entrées payées | Entrées en attente | Résultat pour `paid` | Résultat pour `pending` |
| --- | --- | --- | ---: | ---: |
| Validation | 101 et 103 | 102 | 2 | 1 |
| Production | 101, 103 et 104 | 102 | 3 | 1 |

La différence est expliquée par la commande 104, présente dans l’entrée de production. Elle est compatible avec une logique identique. Pour comparer le comportement de deux versions du SQL, l’équipe les évalue sur les mêmes entrées. Pour vérifier ce que voient les lecteurs, elle examine le résultat construit dans la cible de production et le lot d’entrée correspondant.

## Les traces laissées par une construction

Une **ressource** est ici un élément que dbt décrit, comme une source, un modèle ou un test. Les artefacts sont des fichiers produits par dbt pour représenter le projet ou certains résultats. Leur disponibilité dépend de l’opération qui les produit. Une commande peut par exemple générer un manifeste couvrant le projet alors que ses résultats d’exécution portent sur une sélection plus étroite de ressources.

| Observation dans la validation 42 | Trace qui permet de l’établir | Interprétation |
| --- | --- | --- |
| `orders_by_status` dépend de `stg_orders` | Manifeste, généralement `manifest.json` | La dépendance est déclarée dans le projet |
| La requête de l’agrégat lit `commerce.ci_42.stg_orders` | SQL compilé du modèle | La référence logique a été résolue vers cette relation |
| Le modèle a réussi et le contrôle de montant a échoué | Résultats d’exécution, généralement `run_results.json` | La construction du modèle a produit une relation et le contrôle a relevé un défaut selon ses critères |
| `order_count` est une colonne de type entier dans la relation documentée | Catalogue généré, généralement `catalog.json` | La documentation peut être rapprochée du type observé sur la plateforme |

Supposons que le manifeste répertorie aussi un snapshot. La validation 42 a sélectionné uniquement la chaîne de l’indicateur et ses contrôles. Le manifeste permet de repérer le snapshot dans le projet. Le relevé d’exécution de cette validation permet de constater que les preuves disponibles concernent les modèles et les tests sélectionnés. Cette distinction évite d’attribuer un résultat de validation à toutes les ressources décrites. [Artefacts dbt](https://docs.getdbt.com/reference/artifacts/dbt-artifacts)

## Fichiers complets du chapitre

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

### `~/.dbt/profiles.yml` · fichier complet

```yaml
commandes:
  target: dev
  outputs:
    dev:
      type: snowflake
      account: "{{ env_var('COMMANDES_SNOWFLAKE_ACCOUNT') }}"
      user: "{{ env_var('COMMANDES_SNOWFLAKE_USER') }}"
      private_key_path: "{{ env_var('COMMANDES_SNOWFLAKE_KEY_PATH') }}"
      private_key_passphrase: "{{ env_var('DBT_ENV_SECRET_COMMANDES_KEY_PASSPHRASE') }}"
      role: commandes_dev
      database: commerce
      warehouse: wh_dev
      schema: dev_ana
      threads: 2
    ci:
      type: snowflake
      account: "{{ env_var('COMMANDES_SNOWFLAKE_ACCOUNT') }}"
      user: "{{ env_var('COMMANDES_SNOWFLAKE_USER') }}"
      private_key_path: "{{ env_var('COMMANDES_SNOWFLAKE_KEY_PATH') }}"
      private_key_passphrase: "{{ env_var('DBT_ENV_SECRET_COMMANDES_KEY_PASSPHRASE') }}"
      role: commandes_ci
      database: commerce
      warehouse: wh_ci
      schema: "{{ env_var('COMMANDES_CI_SCHEMA') }}"
      threads: 2
    prod:
      type: snowflake
      account: "{{ env_var('COMMANDES_SNOWFLAKE_ACCOUNT') }}"
      user: "{{ env_var('COMMANDES_SNOWFLAKE_USER') }}"
      private_key_path: "{{ env_var('COMMANDES_SNOWFLAKE_KEY_PATH') }}"
      private_key_passphrase: "{{ env_var('DBT_ENV_SECRET_COMMANDES_KEY_PASSPHRASE') }}"
      role: commandes_prod
      database: commerce
      warehouse: wh_prod
      schema: published
      threads: 4
```

[PLAN](00_plan.md) **⇒** [Déclarer une source dans dbt](02_sources.md)

[Faire le quiz](../../../quiz/integration/dbt/01_configuration_quiz_01.md)
