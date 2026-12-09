## **1. Qu'est-ce qu'une stratégie de matérialisation ?**

La **matérialisation** (*materialization*) définit la manière dont dbt va concrétiser le résultat d'une requête SQL dans la base de données.

Tu connais déjà ces mécanismes grâce à Oracle et PostgreSQL. dbt leur ajoute une couche d'abstraction.

### **Les cinq stratégies principales**

| Stratégie           | Objet en base    | Comportement                                                                                                  |
| ------------------- | ---------------- | ------------------------------------------------------------------------------------------------------------- |
| `view`              | Vue SQL          | Les données sont calculées lors de la consultation.                                                           |
| `table`             | Table physique   | La table est reconstruite à chaque exécution du modèle.                                                       |
| `incremental`       | Table physique   | La table est alimentée ou mise à jour progressivement.                                                        |
| `ephemeral`         | Aucun objet      | La requête est intégrée aux modèles qui l'utilisent sous forme de CTE.                                        |
| `materialized_view` | Vue matérialisée | Le résultat est stocké physiquement et peut être rafraîchi selon les mécanismes du moteur de base de données. |

La disponibilité de certaines stratégies et leurs modalités d'exécution dépendent de l'adapter utilisé.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.getdbt.com\&sz=32)

dbt Developer Hub+1



Prenons un modèle simple, `corpus_bible.sql` :

```
SELECT
    id,
    title,
    content
FROM {{ source('bronze', 'scrap_bible') }}
```

En fonction de la matérialisation choisie, dbt va générer des instructions SQL différentes à partir de cette même requête.

**corpus_bible.sql**

Une seule requête SELECT

dbt — Materialization

view

CREATE VIEW

table

CREATE TABLE

incremental

INSERT / UPDATE\*

ephemeral

WITH ... AS

\* Représentation simplifiée : les instructions exactes dépendent de la stratégie incrémentale et de l'adapter.

### **Comment le déclarer dans le YAML ?**

Il existe principalement trois niveaux de configuration.

**A. Au niveau du projet :&#x20;**`dbt_project.yml`

```
name: clavis
version: '1.0.0'
profile: clavis

model-paths: ["models"]

models:
  clavis:
    +materialized: view

    silver:
      +materialized: table

    gold:
      +materialized: incremental
```

Dans cet exemple :

- Par défaut, tous les modèles deviennent des vues.
- Les modèles du dossier `models/silver/` deviennent des tables.
- Les modèles du dossier `models/gold/` deviennent des tables incrémentales.

Le nom `clavis` sous la clé `models` doit correspondre au nom du projet déclaré en haut du fichier.

**B. Au niveau du modèle : un fichier YAML dans&#x20;**`models/`

```
version: 2

models:
  - name: corpus_bible
    config:
      materialized: table

  - name: corpus_cec
    config:
      materialized: view
```

**C. Directement dans le fichier SQL du modèle**

```
{{ config(materialized='table') }}
SELECT
    id,
    title,
    content
FROM {{ source('bronze', 'scrap_bible') }}
```

### **Quelle configuration est prioritaire ?**

## **1**

**dbt_project.yml**

Configuration générale

Priorité faible

## **2**

**properties.yml**

Configuration spécifique au modèle

## **3**

**model.sql — config()**

Configuration directement dans le modèle

Priorité forte

Chaque niveau peut surcharger le précédent.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.getdbt.com\&sz=32)

dbt Developer Hub+1



Pour Clavis, je privilégierais une configuration générale dans `dbt_project.yml`, puis des exceptions au niveau des modèles lorsque c'est nécessaire.

Attention toutefois, déclarer `incremental` ne suffit pas à rendre une transformation intelligemment incrémentale : il faut également définir comment identifier les nouvelles données, les modifications et éventuellement les suppressions. L'exemple ci-dessus est donc pédagogique, pas une configuration de production à appliquer telle quelle.

## **2. Le dossier&#x20;**`models/`**&#x20;et les conventions de nommage**

### **2.1. Est-ce normal d'y retrouver&#x20;**`sources.yml`**&#x20;?**

Oui, parfaitement. Le nom du dossier `models/` peut être un peu trompeur, car il ne contient pas exclusivement des transformations.

Il contient également les déclarations et les propriétés des ressources participant au graphe de dépendances.

| Type de fichier | Responsabilité                                               |
| --------------- | ------------------------------------------------------------ |
| `.sql`          | Définition des transformations SQL                           |
| `.yml`          | Déclaration des sources, configuration, documentation, tests |
| `.md`           | Documentation complémentaire réutilisable                    |
| `.py`           | Modèles Python, pour les adapters compatibles                |

Les modèles Python ne sont notamment pas pris en charge nativement par `dbt-postgres`.

### **2.2. La différence entre une source et un modèle**

Prenons trois fichiers fictifs pour Clavis.

`models/bronze/sources.yml`

```
version: 2

sources:
  - name: bronze
    schema: raw
    tables:
      - name: scrap_bible
      - name: scrap_cec
```

Tu déclares des tables existantes dans le schéma PostgreSQL `raw`.

dbt ne crée pas ces tables. Il prend simplement connaissance de leur existence et peut les intégrer à son DAG.

`models/silver/corpus_bible.sql`

```
SELECT
    id,
    TRIM(title) AS title,
    TRIM(content) AS content
FROM {{ source('bronze', 'scrap_bible') }}
```

Tu déclares une transformation à partir d'une source.

`models/gold/rag_bible.sql`

```
SELECT
    id,
    CONCAT(title, ' ', content) AS document
FROM {{ ref('corpus_bible') }}
```

Tu déclares une transformation à partir d'un modèle dbt.

BRONZE — Source

**raw\.scrap_bible**

Déclarée dans sources.yml

source()

SILVER — Model

**corpus_bible**

Défini dans corpus_bible.sql

ref()

GOLD — Model

**rag_bible**

Défini dans rag_bible.sql

C'est précisément grâce à `source()` et `ref()` que dbt peut construire son Data Lineage.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.getdbt.com\&sz=32)

dbt Developer Hub+1



### **2.3. Existe-t-il une convention de nommage imposée par dbt ?**

Pour les fichiers YAML, **non**. Les noms suivants sont tous valides :

- `sources.yml`
- `schema.yml`
- `properties.yml`
- `_bronze__sources.yml`
- `corpus_bible.yml`

dbt interprète le contenu du YAML et non son nom.

Pour les fichiers SQL, en revanche, le nom du fichier détermine le nom du modèle dbt et, par défaut, le nom de la table ou de la vue produite.

Ainsi, `corpus_bible.sql` définit le modèle `corpus_bible`. Il est possible de modifier le nom de l'objet créé en base grâce à la configuration `alias`.

### **2.4. Quelles sont les bonnes pratiques officielles ?**

dbt recommande une organisation en trois grandes couches : `staging`, `intermediate` et `marts`.

| Préfixe | Signification   | Exemple                     |
| ------- | --------------- | --------------------------- |
| `stg_`  | Staging         | `stg_aelf__verses.sql`      |
| `int_`  | Intermediate    | `int_bible__references.sql` |
| `fct_`  | Fact table      | `fct_orders.sql`            |
| `dim_`  | Dimension table | `dim_customers.sql`         |

Le double underscore `__` permet notamment de séparer le nom du système source de celui de l'entité.

La documentation recommande également des noms explicites, uniques et cohérents, généralement au pluriel lorsqu'ils représentent des collections d'enregistrements.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.getdbt.com\&sz=32)

dbt Developer Hub+1



### **2.5. Quelle convention adopter pour Clavis ?**

Je conserverais tes conventions actuelles `scrap_*`, `corpus_*`, `lexique_*` et `rag_*`. Elles ont déjà une signification architecturale.

Je te proposerais en revanche **un fichier YAML par modèle SQL**, portant le même nom.

```
models/
├── bronze/
│   ├── _corpus__sources.yml
│   └── _lexique__sources.yml
├── silver/
│   ├── corpus/
│   │   ├── corpus_bible.sql
│   │   ├── corpus_bible.yml
│   │   ├── corpus_cec.sql
│   │   └── corpus_cec.yml
│   └── lexique/
│       ├── lexique_clavis.sql
│       └── lexique_clavis.yml
└── gold/
    ├── rag_bible.sql
    ├── rag_bible.yml
    ├── rag_cec.sql
    └── rag_cec.yml
```

Cela permet d'avoir une séparation très claire des responsabilités :

| Fichier            | Responsabilité                          |
| ------------------ | --------------------------------------- |
| `corpus_bible.sql` | Logique de transformation               |
| `corpus_bible.yml` | Configuration, documentation et qualité |

Ce n'est pas une obligation de dbt, mais une convention qui me paraît particulièrement maintenable, notamment lorsque plusieurs développeurs travaillent simultanément.

## **3. Les tests : où et comment les écrire ?**

Tu as bien compris. Mais il existe plusieurs catégories de tests.

&#x20;**dbt/**

&#x20;models/

&#x20;corpus_bible.sql

&#x20;corpus_bible.yml

Déclaration des tests génériques et unitaires

&#x20;tests/

&#x20;assert_bible_content.sql

Test SQL spécifique

&#x20;generic/

&#x20;not_empty.sql

Définition d'un test réutilisable

### **3.1. Les tests génériques natifs**

dbt fournit quatre tests génériques nativement.

| Test              | Équivalent conceptuel en SQL   |
| ----------------- | ------------------------------ |
| `not_null`        | NOT NULL                       |
| `unique`          | UNIQUE                         |
| `accepted_values` | CHECK sur une liste de valeurs |
| `relationships`   | FOREIGN KEY                    |

**Attention : ces tests ne sont pas des contraintes SQL.**

Ils vérifient les données existantes, mais n'interdisent pas directement l'insertion de données incorrectes.

Voici un exemple complet de `corpus_bible.yml` :

```
version: 2

models:
  - name: corpus_bible
    description: "Corpus biblique normalisé"

    config:
      materialized: table

    columns:
      - name: id
        description: "Identifiant unique du verset"
        data_tests:
          - unique
          - not_null

      - name: content
        description: "Contenu du verset"
        data_tests:
          - not_null

      - name: testament
        data_tests:
          - accepted_values:
              arguments:
                values: ['OT', 'NT']
```

Ce seul fichier rassemble donc :

- La documentation du modèle et de ses colonnes.
- La stratégie de matérialisation.
- Les règles de qualité des données.

dbt génère lui-même les requêtes SQL des tests génériques. La syntaxe `arguments` utilisée ici correspond aux versions récentes de dbt ; les anciennes versions utilisent une déclaration légèrement différente.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.getdbt.com\&sz=32)

dbt Developer Hub+1



### **3.2. Les tests génériques personnalisés**

Imaginons que tu souhaites vérifier qu'un texte n'est pas seulement non NULL, mais également non vide.

Ce test n'existe pas parmi les quatre tests natifs.

Tu peux créer ton propre test réutilisable.

`tests/generic/not_empty.sql`

```
{% test not_empty(model, column_name) %}
SELECT *
FROM {{ model }}
WHERE TRIM({{ column_name }}) = ''
{% endtest %}
```

Tu peux désormais l'utiliser dans n'importe quel fichier YAML :

```
columns:
  - name: content
    data_tests:
      - not_null
      - not_empty
```

Tu viens en quelque sorte d'étendre les fonctionnalités de dbt.

Tu pourrais utiliser ce même test pour tous les corpus de Clavis, sans jamais réécrire sa logique SQL.

### **3.3. Les tests spécifiques (Singular Tests)**

Ils correspondent à des règles métier spécifiques, qui n'ont pas nécessairement vocation à être réutilisées.

`tests/assert_bible_chapter.sql`

```
SELECT *
FROM {{ ref('corpus_bible') }}
WHERE chapter_number <= 0
```

Le principe est très simple : **une requête de Data Test doit retourner les enregistrements qui ne respectent pas la règle.**

# **0 ligne**

Test réussi

# **3 lignes**

Test échoué

C'est le comportement par défaut, qui peut être personnalisé avec des seuils d'erreur ou d'avertissement.

Contrairement aux tests génériques, les tests spécifiques n'ont pas besoin d'être déclarés dans un YAML. dbt les découvre automatiquement dans les chemins de tests configurés.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.getdbt.com\&sz=32)

dbt Developer Hub+1



### **3.4. Les tests unitaires (Unit Tests)**

Ils se rapprochent davantage des tests que tu connais en Python avec Pytest.

Au lieu de vérifier les données réellement présentes en base, tu fournis des données fictives en entrée et tu déclares les résultats attendus.

**Données fictives en entrée**

| id | title        |
| -- | ------------ |
| 1  | `" Genèse "` |
| 2  | `" Exode "`  |

**Transformation SQL**

`TRIM(title)`

**Résultat attendu**

| id | title      |
| -- | ---------- |
| 1  | `"Genèse"` |
| 2  | `"Exode"`  |

Comparaison automatique

Les tests unitaires sont déclarés dans des fichiers YAML situés dans les chemins de modèles.

La distinction est importante :

|            | Data Test                   | Unit Test                                         |
| ---------- | --------------------------- | ------------------------------------------------- |
| Données    | Réelles                     | Fictives                                          |
| Vérifie    | La qualité des données      | La logique de transformation                      |
| Équivalent | Contrôle d'intégrité        | Pytest                                            |
| Exécution  | Sur les données disponibles | Sans dépendre du contenu réel des tables d'entrée |

### **3.5. Comment exécuter les tests ?**

```
# Exécuter tous les tests
dbt test
# Tester un modèle particulier
dbt test --select corpus_bible
# Exécuter uniquement les data tests
dbt test --select test_type:data
# Exécuter uniquement les tests unitaires
dbt test --select test_type:unit
# Construire les modèles et exécuter les tests
dbt build
```

`dbt build` est particulièrement intéressant dans une logique CI/CD, car il peut notamment empêcher la construction de modèles en aval lorsqu'un test bloquant sur une dépendance échoue.

## **4. Pourquoi&#x20;**`dbt_project.yml`**&#x20;et&#x20;**`profiles.yml`**&#x20;vont-ils dans&#x20;**`macros/`**&#x20;?**

**Ils n'y vont absolument pas.** Mon précédent schéma était mal conçu : les flèches donnaient l'impression d'une relation hiérarchique entre les fichiers.

Ton organisation actuelle est correcte.

```
dbt/
├── dbt_project.yml
├── profiles.yml
├── models/
├── macros/
├── tests/
├── seeds/
├── snapshots/
└── analyses/
```

`dbt_project.yml` se trouve à la racine du projet. `profiles.yml` peut également s'y trouver, notamment dans une installation Docker configurée pour cela, ou être externalisé dans `~/.dbt/`.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.getdbt.com\&sz=32)

dbt Developer Hub+1



Voici une représentation plus correcte de leurs responsabilités.

**dbt_project.yml**

Comment travailler ?

**profiles.yml**

Où travailler ?

# **dbt**

Lecture, compilation et exécution

**models/**

Transformer

**macros/**

Réutiliser

**tests/**

Vérifier

**seeds/**

Référencer

## **5. Une synthèse des responsabilités**

Finalement, tu peux retenir cette séparation des préoccupations (*Separation of Concerns*) :

| Composant         | Question à laquelle il répond                            |
| ----------------- | -------------------------------------------------------- |
| `dbt_project.yml` | Quelles sont les règles générales de mon projet ?        |
| `profiles.yml`    | À quelle base de données dois-je me connecter ?          |
| `sources.yml`     | Quelles sont mes données d'entrée ?                      |
| `model.sql`       | Comment transformer mes données ?                        |
| `model.yml`       | Comment configurer, documenter et contrôler mon modèle ? |
| `macros/`         | Comment mutualiser mon code ?                            |
| `tests/`          | Comment vérifier mes règles de qualité personnalisées ?  |
| `seeds/`          | Quelles données de référence dois-je intégrer ?          |
| `snapshots/`      | Quelles évolutions dois-je historiser ?                  |

Ce que je trouve particulièrement intéressant dans cette architecture, c'est que **la documentation, la configuration, les tests et la logique métier deviennent tous des composants versionnés du projet de données.**

La base PostgreSQL contient alors le résultat du développement, tandis que Git contient les instructions permettant de le reproduire, sous réserve de disposer des données sources nécessaires. C'est l'un des fondements de l'approche **Analytics Engineering**.