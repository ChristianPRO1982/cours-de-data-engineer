# Conventions de nommage

Tu rejoins une équipe qui parle de Bronze, Silver et Gold. L’équipe d’à côté parle de RAW, STAGING et MARTS. Les deux produisent un suivi des ventes par canal. Pour comprendre leurs schémas, demande ce qu’on peut faire avec chaque sortie, à partir de quel moment et avec quelles règles.

## Les mêmes ventes, deux découpages

Une boutique fictive reçoit deux ventes. Elle veut retrouver chaque vente et publier le montant par canal.

| Source | Vente | Canal reçu | Montant reçu |
| --- | --- | --- | ---: |
| Site | W17 | web | 45 € |
| Caisse | M08 | boutique | 30 € |

La boutique adopte deux libellés communs, « En ligne » et « Magasin ». Les équipes gardent les mêmes montants et publient le même résultat. Elles placent la réunion des ventes des deux sources à des endroits différents.

| Responsabilité | Équipe A — Bronze / Silver / Gold | Équipe B — RAW / STAGING / MARTS |
| --- | --- | --- |
| Retrouver la donnée reçue | **Bronze** conserve les deux lignes et leurs libellés d’origine. | **RAW** conserve les mêmes entrées. |
| Préparer chaque source | **Silver** harmonise les libellés. | **STAGING** harmonise les libellés et fournit deux jeux, un pour le site et un pour la caisse. |
| Réunir les ventes du site et de la caisse | **Silver** publie aussi une table commune, avec une ligne par vente. | **MARTS** réunit les ventes dans le produit dédié à l’activité commerciale. |
| Fournir un résultat par canal | **Gold** publie la synthèse par canal. | **MARTS** fournit aussi cette synthèse. |

| Canal publié | Nombre de ventes | Montant |
| --- | ---: | ---: |
| En ligne | 1 | 45 € |
| Magasin | 1 | 30 € |

Dans l’équipe A, un nouvel usage qui a besoin du détail des ventes peut partir de la table commune Silver. Dans l’équipe B, il faut vérifier si le détail réuni du produit commercial est destiné à servir d’autres usages. Si chaque produit fait son propre rapprochement au fil des demandes, l’équipe devra se mettre d’accord sur un endroit où maintenir les règles communes.

Un **mart** désigne ici un ensemble de données préparé pour un domaine ou un usage. Le mart de l’équipe B contient le détail et la synthèse. Son nom décrit le public servi.

## Repères dans les documentations

Microsoft présente Bronze, Silver et Gold comme les trois couches du modèle recommandé pour un lakehouse dans Fabric. Ce vocabulaire donne un repère aux équipes qui conçoivent leurs flux dans cet environnement. [Microsoft Learn — architecture médaillon dans Fabric](https://learn.microsoft.com/en-us/fabric/onelake/onelake-medallion-lakehouse-architecture)

Google Cloud présente, dans sa documentation BigQuery, un exemple de lac central qui fournit les données brutes et de marts gérés par les départements. Dans Cortex Framework, un autre exemple distingue une zone *raw*, une *data foundation* et des *data products*. Ces deux exemples mettent en avant des frontières différentes selon la question traitée, comme l’autonomie des départements ou la préparation de produits réutilisables. [Google Cloud — organisation des ressources BigQuery](https://docs.cloud.google.com/bigquery/docs/resource-hierarchy#patterns), [Google Cloud — architecture de Cortex Framework](https://docs.cloud.google.com/cortex/docs/overview#data_architecture)

En arrivant dans un projet, demande un exemple de donnée publiée, le nom de son consommateur et la règle dont l’équipe garantit l’application. Tu pourras alors traduire les conventions d’un projet à l’autre à partir de ce qu’elles recouvrent.

## Questions de compréhension

1. Dans quelle couche trouver le détail commun des ventes dans chacune des deux équipes ? Pourquoi les noms Silver et STAGING ne suffisent-ils pas pour le localiser ?
2. Si un deuxième produit doit reprendre la même règle de regroupement des canaux et le même détail réuni, quel point doit clarifier l’équipe B ?

[Parcours de lecture](00_plan.md) · [Réponses](07_reponses.md#02--conventions-de-nommage)

[Faire le quiz](../../../quiz/architecture/architecture-medaillon/02_conventions-de-nommage_quiz_01.md)
