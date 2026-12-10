# 06 · Sauvegarde et restauration

**Objectif.** Choisir le type d’archive adapté au besoin et préciser les contrôles qui prouvent que le contenu a été restauré.

## Les notions

| Archive | Périmètre | Exemple de fréquence |
| --- | --- | --- |
| Complète | Toute la base OLAP, avec les données de travail, les snapshots, les dimensions et les faits. | Chaque semaine |
| Partielle | Le schéma `snapshots`, qui contient l’historique observé par dbt. | Chaque jour |

Dans une implémentation PostgreSQL, une tâche planifiée peut produire les archives avec `pg_dump` et l’équipe peut vérifier leur contenu avec `pg_restore` dans une base de test isolée. Le compte de sauvegarde a des accès limités au périmètre à exporter. Les informations de connexion sont fournies par la configuration protégée de l’environnement.

Une archive complète et une archive partielle couvrent des besoins différents. La première permet de retrouver l’entrepôt à la date du dernier export complet. La seconde permet de récupérer un état plus récent de l’historique si son export a eu lieu après. Un export de snapshots seul ne contient pas les tables de ventes.

## Étude de cas · interpréter un contrôle de restauration

Pour comparer les périmètres, l’équipe crée les deux archives juste après le lot 2, puis restaure chacune dans une base de test distincte. Voici le relevé simulé des contrôles.

| Contrôle | Source | Restauration complète | Restauration partielle |
| --- | --- | --- | --- |
| Table `mart.fct_ventes` | Présente, deux ventes | Présente, deux ventes | Absente |
| Snapshot clients | Trois versions, dont une clôturée | Trois versions, dont une clôturée | Trois versions, dont une clôturée |
| Snapshot produits | Trois versions, dont une clôturée | Trois versions, dont une clôturée | Trois versions, dont une clôturée |

Quelle archive utiliserais-tu pour remettre les deux ventes à disposition ? Quels contrôles supplémentaires te permettraient de vérifier que tu as restauré les bonnes ventes et les bonnes versions, au-delà des volumes ?

<details>
<summary>Corrigé</summary>

L’archive complète contient la table des ventes. Compare les identifiants `V101` et `V102`, les références aux dimensions et le total de 40 €. Pour les snapshots, vérifie que les versions clôturées correspondent à l’ancienne adresse de `C01` et à l’ancien prix de `P10`. L’absence de la table de ventes dans la restauration partielle correspond au périmètre annoncé.

</details>

## Questions d’oral

1. Quel test prouve que l’historique a été récupéré ?
2. Quelles opérations restent à faire avant de remettre une base restaurée en service ?

<details>
<summary>Réponses</summary>

1. Comparer les versions courantes et clôturées avec l’état attendu à la date de la sauvegarde, en contrôlant les clés, les valeurs et les bornes de validité.
2. Vérifier les volumes, les clés et les droits effectifs, réappliquer les droits si la restauration ne les inclut pas et traiter les décisions d’effacement applicables.

</details>

[Précédent](05_acces-et-gouvernance.md) · [Plan](00_plan.md) · [Suite](07_sla-et-soutenance.md)
