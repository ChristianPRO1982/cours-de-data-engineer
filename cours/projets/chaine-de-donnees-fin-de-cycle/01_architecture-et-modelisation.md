# 01 · Architecture et modélisation

**Objectif.** Expliquer le rôle des deux bases et préciser ce que représente chaque ligne.

## Les notions

```mermaid
flowchart LR
    csv["Fichiers CSV"] --> oltp["OLTP · état courant"]
    oltp --> staging["OLAP · copie de travail"]
    staging --> snapshots["Snapshots · versions"]
    snapshots --> mart["Mart · faits et dimensions"]
    staging --> mart
```

- **OLTP.** Les tables `clients`, `categories`, `produits` et `ventes` décrivent les objets opérationnels. Les clés primaires identifient les lignes et les clés étrangères contrôlent les références.
- **OLAP.** Les faits représentent des événements mesurables. Les dimensions donnent des axes d’analyse, comme le produit, le client ou la date.
- **Grain.** Une ligne de `fct_ventes` représente une vente, identifiée par `vente_id`. Une ligne de `dim_client` représente une **version** d’un client. Sa clé `client_sk` désigne une version précise.
- **Schéma en flocon.** La catégorie est dans une dimension distincte rattachée à la dimension produit. Dans un modèle en étoile, le libellé pourrait être directement dans cette dernière.

```mermaid
erDiagram
    DIM_CLIENT ||--o{ FCT_VENTES : client_sk
    DIM_PRODUIT ||--o{ FCT_VENTES : produit_sk
    DIM_DATE ||--o{ FCT_VENTES : date_id
    DIM_CATEGORIE ||--o{ DIM_PRODUIT : categorie_id
```

## Exemple commenté · suivre une vente

Après le lot 2, l’entrepôt contient ces extraits. Dans la table de faits, les clés de version ont été attribuées lors du chargement.

| Vente | Clé client | Clé produit | Montant |
| --- | --- | --- | ---: |
| `V101` | `CL201` | `PR201` | 24 € |
| `V102` | `CL102` | `PR102` | 16 € |

| Clé produit | Identifiant métier | Catégorie |
| --- | --- | --- |
| `PR101` | `P10` | `K01` |
| `PR201` | `P10` | `K01` |
| `PR102` | `P20` | `K01` |

La catégorie `K01` porte le libellé « Accessoires ».

`V101` désigne la version `PR201`, rattachée à `K01`. Une jointure sur `P10` rencontrerait deux versions produit et produirait deux lignes de 24 €. La jointure sur `produit_sk` garde une seule ligne au grain de la vente.

[Architecture, flux et gouvernance d’une chaîne de ventes](architecture-et-flux.md) **⇐** [PLAN](00_plan.md) **⇒** [ETL et qualité des données](02_etl-et-qualite.md)

[Faire le quiz](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/01_architecture-et-modelisation_quiz_01.md)
