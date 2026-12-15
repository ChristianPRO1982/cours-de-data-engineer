# 06 · Sauvegarde et restauration

**Objectif.** Comparer les périmètres d’archives et interpréter les preuves d’une restauration.

## Les notions

| Archive | Périmètre | Exemple de fréquence |
| --- | --- | --- |
| Complète | Toute la base OLAP, avec les données de travail, les snapshots, les dimensions et les faits. | Chaque semaine |
| Partielle | Le schéma `snapshots`, qui contient l’historique observé par dbt. | Chaque jour |

Une archive logique PostgreSQL représente les objets et les données inclus dans le périmètre de sauvegarde. Un état restauré dans un espace distinct peut être comparé à l’état de référence. Le compte de sauvegarde a des accès limités au périmètre à exporter. Les informations de connexion sont fournies par la configuration protégée de l’environnement.

Une archive complète et une archive partielle couvrent des besoins différents. La première permet de retrouver l’entrepôt à la date du dernier export complet. La seconde permet de récupérer un état plus récent de l’historique si son export a eu lieu après. Un export de snapshots seul ne contient pas les tables de ventes.

## Exemple commenté · interpréter un contrôle de restauration

Pour comparer les périmètres, l’équipe crée les deux archives juste après le lot 2, puis restaure chacune dans une base de test distincte. Voici le relevé simulé des contrôles.

| Contrôle | Source | Restauration complète | Restauration partielle |
| --- | --- | --- | --- |
| Table `mart.fct_ventes` | Présente, deux ventes | Présente, deux ventes | Absente |
| Snapshot clients | Trois versions, dont une clôturée | Trois versions, dont une clôturée | Trois versions, dont une clôturée |
| Snapshot produits | Trois versions, dont une clôturée | Trois versions, dont une clôturée | Trois versions, dont une clôturée |

Le relevé de restauration complète indique deux ventes. Les identifiants `V101` et `V102`, leurs références aux dimensions et le total de 40 € permettent de vérifier plus précisément le résultat. Pour les snapshots, les versions clôturées de référence correspondent à l’ancienne adresse de `C01` et à l’ancien prix de `P10`. L’absence de la table de ventes dans la restauration partielle correspond au périmètre annoncé.

[Accès et gouvernance](05_acces-et-gouvernance.md) **⇐** [PLAN](00_plan.md) **⇒** [Indicateurs de service et synthèse des preuves](07_sla-et-soutenance.md)

[Faire le quiz](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/06_sauvegarde-et-restauration_quiz_01.md)
