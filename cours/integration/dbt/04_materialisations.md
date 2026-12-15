# Choisir une matérialisation

**Objectif.** Relier la forme d’un modèle à ses usages, au coût de lecture et au coût d’actualisation.

La **matérialisation** indique comment dbt met à disposition le résultat décrit par le SQL.

| Forme | Où se fait le travail | Usage |
| --- | --- | --- |
| `view` | La base exécute la requête lors de la lecture | Transformation simple et besoin de lire les données à jour |
| `table` | Le calcul complet produit une table | Résultat lu souvent et coût de reconstruction acceptable |
| `incremental` | Après la première construction, le modèle traite un sous-ensemble selon sa logique et sa stratégie | Gros volumes et changements identifiables |
| `ephemeral` | Le SQL est intégré à celui des modèles qui le référencent | Étape intermédiaire légère utilisée dans dbt |

Une vue matérialisée dépend de la plateforme. Pour un modèle incrémental, les arrivées tardives, les corrections et les suppressions demandent des règles explicites. Une évolution du SQL peut aussi nécessiter de reconstruire les données déjà publiées.

## Exemple · deux réglages pour un même modèle

Le projet fixe une vue par défaut. Le modèle `stg_orders` porte un réglage plus spécifique.

```sql
{{ config(materialized='table') }}
```

Dans cet exemple, le catalogue indique une table. L’échantillon contient toujours les trois mêmes commandes. Pour un modèle SQL, `config()` l’emporte sur le réglage YAML du modèle et sur celui du projet. [Priorité des configurations dbt](https://docs.getdbt.com/reference/define-configs)

[Modèles de préparation et grain](03_premier-modele.md) **⇐** [PLAN](00_plan.md) **⇒** [Lire les dépendances entre modèles](05_dependances.md)

[Faire le quiz](../../../quiz/integration/dbt/04_materialisations_quiz_01.md)
