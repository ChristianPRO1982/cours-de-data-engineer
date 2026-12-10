# 05 · Accès et gouvernance

**Objectif.** Vérifier les droits effectifs d’un analyste et cartographier les copies des données d’un client.

## Les notions

Un compte de connexion identifie un utilisateur ou un service. Un rôle regroupe des droits. Dans cet exemple, l’équipe d’ingénierie gère les objets des deux bases. Le compte du chargeur lit et écrit dans les zones nécessaires au traitement. Le compte de sauvegarde lit les objets à archiver. Le rôle analyste lit les tables publiées dans `mart`, dont la dimension client qui contient encore l’adresse.

```mermaid
flowchart LR
    csv["Fichiers clients et ventes"] --> o["Base opérationnelle"]
    o --> s["Copie de travail"]
    s --> h["Snapshots client"]
    h --> d["Dimension client"]
    o --> r["Rejets et traces d’erreur"]
    s --> b["Archives OLAP"]
    h --> b
    d --> b
    d --> f["Ventes reliées par client_sk"]
    f --> b
```

Pour chaque copie, l’équipe indique la raison de sa conservation, les rôles qui y ont accès, la durée retenue et la façon de la purger. Dans le scénario pédagogique, les fichiers de lots traités, les rejets et les archives sont conservés 30 jours, et les journaux 90 jours. Les tables de démonstration suivent une règle distincte de fin de conservation.

## Étude de cas · vérifier les droits et préparer un effacement

Voici le relevé simulé des contrôles avec un compte analyste, après le lot 2.

| Action | Résultat observé |
| --- | --- |
| Lire `mart.fct_ventes` | Autorisé, deux ventes visibles |
| Lire directement `snapshots.snap_clients` | Refusé |
| Modifier `mart.dim_categorie` | Refusé |
| Ouvrir une session dans la base opérationnelle | Refusé |

Vérifie que ces quatre résultats sont cohérents avec le rôle analyste. Pour `C01`, retrouve ensuite les copies à examiner avant une relance ou une restauration. Précise l’identifiant permettant de suivre le client de ses versions jusqu’à la vente `V101`.

<details>
<summary>Corrigé</summary>

La lecture de la table de faits est autorisée car elle est publiée dans `mart`. L’écriture, l’accès à l’historique brut et la connexion à la base opérationnelle sont hors des droits du rôle. Pour `C01`, inventorier les fichiers entrants et rejouables, les rejets ou journaux qui le mentionnent, l’OLTP, la copie de travail, les snapshots, la dimension, les ventes liées et les archives qui contiennent ces objets. L’identifiant `C01` retrouve les versions `CL101` et `CL201`. La vente `V101` référence `CL201` par `client_sk`.

</details>

## Questions d’oral

1. Pourquoi une vente sans nom de client reste-t-elle rattachable à une personne ?
2. Pourquoi traiter les fichiers rejouables et les anciennes sauvegardes dans le scénario d’effacement ?

<details>
<summary>Réponses</summary>

1. La clé `client_sk` permet de retrouver une fiche dans la dimension client et d’accéder aux informations qui y sont conservées.
2. Un import ou une restauration pourrait réintroduire les données. Le scénario prévoit de retirer les lignes des sources rejouables et de réappliquer les décisions d’effacement avant de rouvrir une base restaurée.

</details>

[Précédent](04_airflow-et-diagnostic.md) · [Plan](00_plan.md) · [Suite](06_sauvegarde-et-restauration.md)

[Faire le quiz](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/05_acces-et-gouvernance_quiz_01.md)
