# CI/CD et exécutions régulières avec dbt

**Objectif.** Distinguer la validation d’un changement, la mise à disposition du code et son exécution sur de nouvelles données.

[Arborescence et fichiers complets du chapitre](#arborescence-et-fichiers-complets-du-chapitre)

| Phase | Déclencheur typique | Résultat attendu |
| --- | --- | --- |
| Intégration continue | Proposition de changement | Construction et tests sur une cible de validation isolée |
| Livraison ou déploiement | Version validée et fusionnée | Version mise à disposition dans l’environnement prévu |
| Exécution régulière | Heure prévue ou chargement amont terminé | Données actualisées avec la version déployée |

La cible de validation évite qu’une proposition modifie des données publiées ou que deux validations se gênent. Les exécutions régulières suivent la disponibilité des sources. Un historique de snapshots a besoin d’un espace persistant entre ces passages. [Principes de la CI dbt](https://docs.getdbt.com/docs/deploy/ci-jobs)

## Le périmètre de la validation

Ce fichier se trouve à la racine du projet, à côté de `dbt_project.yml`. Il définit le périmètre que le service de validation utilise dans le scénario de l’indicateur.

Dans `selectors.yml`, ce bloc détermine quelles ressources et quels tests entrent dans la validation.

```yaml
    definition:
      method: fqn
      value: orders_by_status
      parents: true
      indirect_selection: cautious
```

`fqn` est une méthode de sélection par nom dans le projet. Dans ce cas, `orders_by_status` désigne un seul modèle. `parents: true` inclut les dépendances amont, donc `stg_orders` et la source déclarée. La source est déjà chargée par le système amont. Le choix `cautious` inclut les tests par sélection indirecte lorsque leurs dépendances sont toutes dans le périmètre. Le contrôle de montant et les contrôles de préparation observent ainsi la version proposée. Le snapshot et le modèle enrichi en libellés se trouvent sur d’autres branches du graphe. [Sélecteurs YAML de dbt](https://docs.getdbt.com/reference/node-selection/yaml-selectors)

### Les travaux suivis par l’orchestrateur

L’équipe gère les déclencheurs, les identités d’exécution et la règle de fusion dans son orchestrateur et son dépôt Git. Le tableau rend visibles leurs réglages pour le cas. Dans `selectors.yml`, l’entrée `validation_indicateur_statut` versionne ce périmètre. Dans `~/.dbt/profiles.yml`, la ligne `schema: "{{ env_var('COMMANDES_CI_SCHEMA') }}"` de la cible `ci` relie chaque validation à son propre espace.

| Travail | Entrée et contexte | Périmètre | Trace que l’équipe lit |
| --- | --- | --- | --- |
| Valider une proposition | Version proposée et échantillon `commerce.raw_sample.orders`, cible `ci`, schéma propre à la validation | Sélecteur `validation_indicateur_statut` | Résultat des contrôles, version candidate et schéma de validation |
| Déployer le projet fusionné | Version du dépôt dont la validation a réussi | Version du projet mise à disposition du service de production | Identifiant de la version déployée |
| Construire le lot de production | Lot amont disponible et version déployée, cible `prod` | Modèles, seed, snapshot persistant et contrôles du projet | Lot, version, relations construites et résultats de tests |

## Exemple · lire deux validations

| Version examinée | Résultat du contrôle de montant | Effet avec une validation obligatoire |
| --- | --- | --- |
| Modèle de référence | Zéro anomalie | Le contrôle n’empêche pas la fusion |
| Modification qui inverse le montant de 101 | Une anomalie, −12,50 € | La validation échoue et bloque la fusion |

Le journal relie le résultat à une version du code et à un jeu de validation. Un passage réussi sur cet échantillon prouve le respect des contrôles couverts. Les données de production peuvent présenter d’autres cas, d’où l’intérêt de contrôles lors des exécutions régulières.

## Distinguer une version de code et une publication de données

L’**intégration continue**, ou CI, évalue une version candidate sur des entrées connues avant son intégration au code partagé. La livraison ou le déploiement rend une version validée disponible dans l’environnement prévu. Une **exécution régulière** utilise cette version pour construire des relations actualisées lorsque les entrées attendues sont disponibles. Ces étapes peuvent être déclenchées par le même système d’automatisation et se suivre de près. Chacune apporte néanmoins une information différente à l’équipe.

| Question à laquelle l’équipe peut répondre à partir des traces | Information à rapprocher | Exemple du parcours |
| --- | --- | --- |
| La proposition respecte-t-elle les règles testées sur l’échantillon ? | Version candidate, sélection de ressources, cible de validation et résultats des tests | La commande 101 reste positive et le contrôle de montant passe |
| Quelle version est disponible en production ? | Version fusionnée, version déployée et destination | La version corrigée est disponible pour les traitements de l’environnement publié |
| Quel lot les lecteurs peuvent-ils consulter ? | Lot amont, version utilisée et résultat de la construction | Le rapport du matin affiche les commandes construites à partir du lot attendu |

Une modification peut passer la CI et rester sans effet visible sur un résultat stocké tant que la nouvelle version n’a pas reconstruit ce résultat. À l’inverse, une exécution régulière peut modifier un indicateur quand le lot d’entrée change, avec exactement la même version du code. Pour comprendre un écart, l’équipe relève donc la version et le lot en plus de la cible. [Intégration continue avec dbt](https://docs.getdbt.com/docs/deploy/ci-jobs)

## Exemple résolu · de la proposition rejetée au lot publié

Le projet publie une table `orders_by_status` à partir de `stg_orders`. En validation, l’équipe lit un extrait de trois commandes. Dans `tests/order_amount_is_valid.sql`, le prédicat `amount < 0 or amount is null` repère les montants qui enfreignent la règle. L’équipe a rendu ce test obligatoire pour autoriser la fusion. Une première proposition inverse le signe du montant de 101. La version suivante rétablit sa valeur de 12,50 €. La modification ne touche pas les statuts.

| Moment | Espace et action observés | Résultat | Effet pour les lecteurs |
| --- | --- | --- | --- |
| Lundi, 09 h | CI sur la première proposition, dans `ci_42` | Le modèle préparé contient 101 à −12,50 €. Le test retourne cette ligne. | La fusion est bloquée. Les lecteurs consultent la version publiée auparavant. |
| Lundi, 10 h | CI sur la version corrigée, avec le même échantillon et un espace dédié | 101 vaut 12,50 €, 102 vaut 25,00 €, 103 vaut 7,50 €. Le test retourne zéro ligne. | Le contrôle requis permet à l’équipe de fusionner la version corrigée. |
| Lundi, 11 h | Déploiement de la version fusionnée | Le traitement de production dispose du code corrigé. | La table consultée représente encore son dernier lot construit. |
| Mardi, 08 h | Chargement réussi du nouveau lot de production | 102 passe de `pending` à `paid`. Les autres commandes restent payées. | La source contient le nouveau statut. |
| Mardi, 08 h 10 | Exécution de production avec le nouveau lot | La préparation contient trois lignes `paid`. L’agrégat reconstruit publie `paid → 3`. | Le groupe `pending` disparaît du résultat et le total des commandes reste trois. |

Un lecteur voit passer `paid` de 2 à 3 entre les deux publications. Le relevé montre que la commande 102 a changé de statut tandis que la correction de code portait sur le signe d’un montant. La donnée explique ici la variation du comptage. Le contrôle de montant, pour sa part, avait bloqué une version qui aurait produit une valeur négative dans la préparation même si le comptage par statut était correct.

## Expliquer l’isolation et la portée des contrôles

Deux validations peuvent exécuter des versions différentes avec le même nom logique de modèle. Si la proposition 42 écrit dans `ci_42` et la 43 dans `ci_43`, le test de la proposition 42 retrouve sa propre table de préparation. Dans un espace partagé, une proposition peut remplacer le modèle entre la construction et le test de l’autre. Le rapport d’exécution risquerait alors d’associer à une version un résultat calculé sur l’autre. L’isolation relie chaque preuve au code effectivement construit.

La réussite sur les trois commandes de validation établit que le test passe sur cet échantillon. Supposons qu’un lot ultérieur contienne une commande 104 à `NULL` pour le montant. Si le test de données est aussi prévu lors de l’exécution régulière, il retourne la commande 104 et l’équipe peut enregistrer l’échec du contrôle sur ce lot. La politique de publication du projet détermine alors si les résultats sont visibles ou si une étape de publication est bloquée. Dans une chaîne qui rend la table disponible dès sa construction, la visibilité peut précéder le test. Le journal de construction et celui des contrôles sont donc à lire ensemble.

Un historique par snapshot doit retrouver les versions précédentes pour rattacher une nouvelle observation à une commande connue. Dans `snapshots/orders_history.yml`, le réglage `schema: snapshots` ajoute le suffixe `_snapshots` au schéma de la cible. En production, la relation `commerce.published_snapshots.orders_history` conserve la version `pending` de 102 jusqu’à l’observation suivante, qui la clôt et ajoute `paid`. Un espace éphémère créé pour chaque validation sert à vérifier des comportements isolés. L’exécution récurrente de production s’appuie ici sur l’espace persistant qui contient l’historique déjà capturé.

## Arborescence et fichiers complets du chapitre

Le service de validation construit la chaîne de l’indicateur dans un schéma isolé. Le service de production publie le lot et met à jour l’historique persistant dans Snowflake.

```text
~/
├── .dbt/
│   └── profiles.yml
└── projets/
    └── commerce_commandes/
        ├── selectors.yml
        ├── tests/
        │   └── order_amount_is_valid.sql
        └── snapshots/
            └── orders_history.yml
```

### `selectors.yml` · fichier complet

```yaml
selectors:
  - name: validation_indicateur_statut
    description: Indicateur par statut, dépendances amont et contrôles associés.
    definition:
      method: fqn
      value: orders_by_status
      parents: true
      indirect_selection: cautious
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

### `tests/order_amount_is_valid.sql` · fichier complet

```sql
select order_id, amount
from {{ ref('stg_orders') }}
where amount < 0 or amount is null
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

[Historiser les changements avec un snapshot](10_snapshots.md) **⇐** [PLAN](00_plan.md)

[Faire le quiz](../../../quiz/integration/dbt/11_ci-cd_quiz_01.md)
