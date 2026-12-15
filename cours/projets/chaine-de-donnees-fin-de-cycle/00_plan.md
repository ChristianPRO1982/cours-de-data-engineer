# Chaîne de données · parcours de fin de cycle

Ce parcours de lecture suit deux lots fictifs de données de vente, de leur chargement à leur exploitation. Les schémas, tableaux et relevés simulés permettent d’expliquer les décisions de conception et d’interpréter les preuves de fonctionnement.

| Chapitre | Ce que tu sauras expliquer |
| --- | --- |
| [01 · Architecture et modélisation](01_architecture-et-modelisation.md) | Le flux et le grain des tables. |
| [02 · ETL et qualité des données](02_etl-et-qualite.md) | Le parcours d’une ligne, la raison d’un rejet et l’effet d’une relance. |
| [03 · dbt et historisation](03_dbt-et-historisation.md) | Les versions d’un client et leur lien avec une vente. |
| [04 · Airflow et diagnostic](04_airflow-et-diagnostic.md) | Le déclenchement d’un lot, la cause d’un échec et les preuves de reprise. |
| [05 · Accès et gouvernance](05_acces-et-gouvernance.md) | Les droits d’un rôle et le trajet des copies de données d’un client. |
| [06 · Sauvegarde et restauration](06_sauvegarde-et-restauration.md) | Le périmètre des archives et les preuves d’une restauration. |
| [07 · Indicateurs de service et synthèse](07_sla-et-soutenance.md) | Les indicateurs de service et la portée des preuves. |

Commence par la [synthèse du cas et les données de départ](architecture-et-flux.md). Chaque chapitre fournit les éléments nécessaires à l’interprétation du cas. Pour comprendre l’historisation, suis l’ordre des lots. Le premier état est publié dans l’entrepôt avant que le second lot mette à jour l’état opérationnel.

[Catalogue des cours](../../../README.md#choisir-un-cours)

[Préparer la soutenance](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/preparation-soutenance.md)

[Faire le quiz](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/00_plan_quiz_01.md)
