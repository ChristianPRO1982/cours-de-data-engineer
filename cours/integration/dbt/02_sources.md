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

## La déclaration relie le projet au chargement

Dans ce parcours, l’ingestion dépose des commandes dans la plateforme. La chaîne de transformation commence à la frontière entre cette table reçue et le premier modèle dbt. En déclarant cette table comme source, l’équipe indique que plusieurs modèles peuvent lire la même entrée et documente leur dépendance à ce chargement. Si l’ingestion change la table en entrée, la déclaration fournit un point commun à tous les modèles qui l’utilisent.

Le fragment YAML distingue deux niveaux de nommage. `incoming` regroupe des entrées reçues et `orders` identifie une table dans ce groupe. Ces deux noms constituent l’adresse dans le projet. Dans cet exemple, `orders` est aussi le nom physique de la table et `raw` est son schéma. Les noms `raw.orders` et `landing.orders` désignent des relations différentes sur la plateforme. L’appel `source('incoming', 'orders')` conserve sa signification dans le projet tant que l’équipe conserve le nom logique et le contenu attendu.

| Information | Valeur | Ce qu’elle permet de comprendre |
| --- | --- | --- |
| Groupe déclaré | `incoming` | À quel ensemble d’entrées appartient la table |
| Table déclarée | `orders` | Quelle entrée le modèle demande dans cet ensemble |
| Schéma déclaré au départ | `raw` | Dans quel espace dbt cherche la table |
| Nom logique complet | `incoming.orders` | Quel nœud les modèles partagent dans le graphe |
| Relation physique dans l’exemple | `raw.orders` | Quelle table fournit les valeurs à la requête |

Lors de la compilation, dbt remplace la référence logique par une référence à la relation physique. Les noms ci-dessous omettent la base et la mise entre guillemets des identifiants pour rendre le changement visible. La colonne « Appel dans le modèle » représente le texte conservé dans le projet.

| État de la chaîne | Appel dans le modèle | Partie de la requête compilée | Jeu lu |
| --- | --- | --- | --- |
| Avant le déplacement | `source('incoming', 'orders')` | `from raw.orders` | 101, 102 et 103 |
| Après le déplacement et la mise à jour de la déclaration | `source('incoming', 'orders')` | `from landing.orders` | 101, 102 et 103 |

Dans cette situation, l’ingestion a déplacé l’extrait entier. Les trois numéros et leurs valeurs sont identiques dans les deux états. Le changement de schéma modifie le lieu de lecture. La normalisation, qui appartient à un modèle, s’applique toujours aux mêmes valeurs. Si l’ancienne table a été supprimée mais que la déclaration pointe encore vers `raw`, la requête continue de demander `raw.orders`. La plateforme échoue à lire cette relation. La présence d’un nœud dans le graphe décrit la dépendance attendue, tandis que le résultat d’une construction montre si la lecture a abouti.

## Décrire le grain et les colonnes à la frontière d’entrée

Le **grain** désigne ce que représente une ligne. Pour cet extrait de commandes, l’équipe annonce une ligne par commande dans l’état courant. La colonne `order_id` porte l’identité de la commande. `status` exprime un état brut, `amount` est un montant en euros et `updated_at` représente l’heure de dernière mise à jour fournie par la source. Pour cet exemple, les heures sont exprimées dans un même fuseau.

Deux commandes peuvent porter le même statut sans représenter la même entité. Les commandes 101 et 103 sont toutes deux payées selon la convention de l’équipe, mais leurs identifiants et leurs montants diffèrent. De même, l’heure la plus récente de l’extrait, 11 h pour la commande 103, décrit cette ligne. Une date de mise à jour métier et une heure d’arrivée dans l’entrepôt peuvent diverger. La colonne observée doit donc être interprétée selon sa définition.

| Observation sur la table brute | Lecture de l’équipe | Décision pour la transformation |
| --- | --- | --- |
| 101 contient `' PAID '` et 103 contient `'PAID'` | Deux écritures d’un même état déclaré par le système amont | Ramener les deux valeurs au code `paid` dans le modèle de préparation |
| 102 contient `'pending'` et vaut 25,00 € | Commande distincte, en attente | Conserver son identifiant et son montant |
| Les identifiants 101, 102 et 103 apparaissent une fois chacun | L’extrait respecte le grain annoncé | Utiliser l’identifiant comme colonne à contrôler pour la présence et l’unicité |

Si une quatrième ligne reproduit exactement la commande 102, la relation contient quatre lignes et trois identifiants distincts. La déclaration de source rend cette entrée visible telle quelle. Un contrôle d’unicité permet de signaler la violation du grain. Une simple normalisation du statut laisse les deux lignes 102 dans la préparation et ferait compter deux commandes en attente dans un agrégat par statut. Le grain annoncé guide donc un choix de contrôle qui protège directement l’usage du résultat.

[Configuration d’un projet dbt et cibles d’exécution](01_configuration.md) **⇐** [PLAN](00_plan.md) **⇒** [Modèles de préparation et grain](03_premier-modele.md)

[Faire le quiz](../../../quiz/integration/dbt/02_sources_quiz_01.md)
