# Déclarer une source dans dbt

**Objectif.** Expliquer le rôle d’une déclaration de source et distinguer lieu de stockage, nom logique et grain.

Une **source** est une relation produite en amont. L’ingestion apporte les lignes. La déclaration dbt associe la relation à un nom logique et l’intègre au graphe de dépendances. Dans une architecture médaillon, les entrées brutes peuvent constituer la couche Bronze.

```yaml
sources:
  - name: incoming
    schema: raw
    tables:
      - name: orders
```

`source('incoming', 'orders')` désigne la table déclarée. Dans l’exemple, la relation est située dans le schéma physique `raw`. Si le schéma passe à `landing`, seule la valeur de `schema` change tant que les noms déclarés restent les mêmes. [Sources dbt](https://docs.getdbt.com/docs/build/sources)

## Exemple · trois lignes brutes

Une ligne de cet extrait représente une commande. Les guillemets délimitent les valeurs de statut, dont les éventuels espaces.

| Identifiant | Statut brut | Montant | Mise à jour |
| --- | --- | ---: | --- |
| 101 | `' PAID '` | 12,50 € | 1er janvier 2026 à 09 h 00 |
| 102 | `'pending'` | 25,00 € | 1er janvier 2026 à 10 h 00 |
| 103 | `'PAID'` | 7,50 € | 1er janvier 2026 à 11 h 00 |

L’exemple contient trois identifiants distincts. La déclaration de source référence ces lignes telles qu’elles sont. Le modèle de préparation du chapitre suivant normalise les valeurs.

[Configuration d’un projet dbt et cibles d’exécution](01_configuration.md) **⇐** [PLAN](00_plan.md) **⇒** [Modèles de préparation et grain](03_premier-modele.md)

[Faire le quiz](../../../quiz/integration/dbt/02_sources_quiz_01.md)
