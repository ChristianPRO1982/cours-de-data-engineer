# Architecture, flux et gouvernance d’une chaîne de ventes

Une équipe fictive reçoit des fichiers CSV de clients, de produits, de catégories et de ventes. Elle veut suivre les ventes et retrouver les anciennes caractéristiques de ses clients et de ses produits. Deux bases PostgreSQL, des traitements de chargement, dbt et Airflow constituent une implémentation possible.

## Architecture

```mermaid
flowchart LR
    files["Lots CSV"] --> etl["ETL · lecture et validation"]
    etl --> oltp["PostgreSQL OLTP · état courant"]
    etl --> rejects["Rejets et motifs"]
    oltp --> copy["Copie des données"]
    copy --> staging["OLAP · staging"]
    staging --> snapshots["dbt · historique"]
    snapshots --> mart["OLAP · dimensions et faits"]
    staging --> mart
    mart --> analysis["Analyse en lecture seule"]
    airflow["Airflow · orchestration"] -.-> etl
    airflow -.-> copy
    airflow -.-> snapshots
    airflow -.-> mart
    etl --> log["Journal de traitement"]
    copy --> log
    log --> dashboard["Indicateurs de service"]
    airflow --> alert["Alerte sur échec"]
```

La base opérationnelle (OLTP) conserve l’état courant. Dans l’entrepôt (OLAP), `staging` contient une copie de travail, `snapshots` conserve les versions et `mart` expose les données d’analyse. L’orchestrateur déclenche les étapes dans l’ordre et consigne leurs résultats.

## Les deux lots

Le catalogue du lot 1 contient une catégorie `K01` et deux produits. Aucun fichier de ventes n’est attendu pour ce premier chargement de référence. Le lot 2 contient les états complets des référentiels et introduit les ventes.

| Entité | Identifiant | Lot 1 | Lot 2 |
| --- | --- | --- | --- |
| Client | `C01` | Adresse A | Adresse B |
| Client | `C02` | Adresse C | Adresse C |
| Catégorie | `K01` | Accessoires | Accessoires |
| Produit | `P10` | Catégorie `K01`, 10 € | Catégorie `K01`, 12 € |
| Produit | `P20` | Catégorie `K01`, 16 € | Catégorie `K01`, 16 € |

| Vente du lot 2 | Client | Produit | Quantité | Montant | Résultat |
| --- | --- | --- | ---: | ---: | --- |
| `V101` | `C01` | `P10` | 2 | 24 € | Acceptée |
| `V102` | `C02` | `P20` | 1 | 16 € | Acceptée |
| `V103` | `C01` | `P99` | 1 | 10 € | Rejetée, produit inconnu |

Publier le lot 1 dans l’OLAP avant de charger le lot 2 permet aux snapshots d’observer les deux états. Le changement d’adresse de `C01` et le changement de prix de `P10` créent chacun une version. Dans cet exemple, une vente est rattachée aux versions courantes au moment de son premier chargement. Le total publié est de 40 €.

| Contrôle | Après le lot 1 | Après le lot 2 | Après rejeu du lot 2 |
| --- | ---: | ---: | ---: |
| Clients courants dans l’OLTP | 2 | 2 | 2 |
| Versions client dans l’OLAP | 2 | 3 | 3 |
| Versions produit dans l’OLAP | 2 | 3 | 3 |
| Catégories dans l’OLAP | 1 | 1 | 1 |
| Ventes dans l’OLAP | 0 | 2 | 2 |

## Du lot prêt au lot publié

```mermaid
flowchart TD
    ready["Lot signalé prêt"] --> validate["Contrôler les fichiers et charger l’OLTP"]
    validate --> copy["Copier l’état courant vers l’OLAP"]
    copy --> publish["Historiser, publier et contrôler"]
    publish --> done["Marquer le lot comme traité"]
    validate -->|Échec| stop["Journaliser et alerter"]
    copy -->|Échec| stop
    publish -->|Échec| stop
```

Un rejet métier isole une ligne et conserve son motif. Une erreur technique, comme l’absence d’un fichier obligatoire, arrête la progression du lot. Avant de relancer, on identifie la première étape en échec et on corrige sa cause. La relance reprend le même lot et reconnaît les ventes déjà chargées par leur identifiant.

## Accès, sauvegardes et suivi

L’équipe d’ingénierie gère les objets de la chaîne. Le compte de chargement écrit dans les zones nécessaires, l’analyste lit les tables publiées et le compte de sauvegarde dispose des seuls accès nécessaires à son opération. Les copies à inventorier comprennent les fichiers sources, les rejets, les tables intermédiaires, l’entrepôt et les archives.

Le journal alimente les mesures de réussite, de rejet et de durée. Comparer les ventes entre les deux bases mesure séparément la complétude analytique. Une sauvegarde de l’entrepôt se vérifie en comparant le contenu restauré à l’état attendu dans une base de test isolée.

[PLAN](00_plan.md) **⇒** [Architecture et modélisation](01_architecture-et-modelisation.md)

[Faire le quiz](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/architecture-et-flux_quiz_01.md)
