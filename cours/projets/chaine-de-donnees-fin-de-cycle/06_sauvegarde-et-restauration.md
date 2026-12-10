# 06 · Sauvegarde et restauration

**Objectif.** Comparer les périmètres d’archives et interpréter les preuves d’une restauration.

## Les notions

| Archive | Périmètre | Exemple de fréquence |
| --- | --- | --- |
| Complète | Toute la base OLAP, avec les données de travail, les snapshots, les dimensions et les faits. | Chaque semaine |
| Partielle | Le schéma `snapshots`, qui contient l’historique observé par dbt. | Chaque jour |

Une archive logique PostgreSQL représente les objets et les données inclus dans le périmètre de sauvegarde. Un état restauré dans un espace distinct peut être comparé à l’état de référence. Le compte de sauvegarde a des accès limités au périmètre à exporter. Les informations de connexion sont fournies par la configuration protégée de l’environnement.

Une archive complète et une archive partielle couvrent des besoins différents. La première permet de retrouver l’entrepôt à la date du dernier export complet. La seconde permet de récupérer un état plus récent de l’historique si son export a eu lieu après. Un export de snapshots seul ne contient pas les tables de ventes.

## Étude de cas · interpréter un contrôle de restauration

Pour comparer les périmètres, l’équipe crée les deux archives juste après le lot 2, puis restaure chacune dans une base de test distincte. Voici le relevé simulé des contrôles.

| Contrôle | Source | Restauration complète | Restauration partielle |
| --- | --- | --- | --- |
| Table `mart.fct_ventes` | Présente, deux ventes | Présente, deux ventes | Absente |
| Snapshot clients | Trois versions, dont une clôturée | Trois versions, dont une clôturée | Trois versions, dont une clôturée |
| Snapshot produits | Trois versions, dont une clôturée | Trois versions, dont une clôturée | Trois versions, dont une clôturée |

Quel relevé montre que les deux ventes ont été retrouvées ? Au-delà des volumes, quelles preuves permettraient de confirmer qu’il s’agit des bonnes ventes et des bonnes versions ?

<details>
<summary>Corrigé</summary>

Le relevé de restauration complète indique deux ventes. Les identifiants `V101` et `V102`, leurs références aux dimensions et le total de 40 € fourniraient une preuve plus précise. Pour les snapshots, les versions clôturées de référence correspondent à l’ancienne adresse de `C01` et à l’ancien prix de `P10`. L’absence de la table de ventes dans la restauration partielle correspond au périmètre annoncé.

</details>

## Questions d’oral

1. Quel test prouve que l’historique a été récupéré ?
2. Quelles preuves manquent pour conclure qu’une base restaurée peut être remise en service ?

<details>
<summary>Réponses</summary>

1. Comparer les versions courantes et clôturées avec l’état attendu à la date de la sauvegarde, en contrôlant les clés, les valeurs et les bornes de validité.
2. Il faut des preuves sur les volumes, les clés, les droits effectifs et les décisions d’effacement applicables. Une restauration peut ramener un état antérieur à une modification de droits ou à une suppression.

</details>

[Précédent](05_acces-et-gouvernance.md) · [Plan](00_plan.md) · [Suite](07_sla-et-soutenance.md)

[Faire le quiz](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/06_sauvegarde-et-restauration_quiz_01.md)
