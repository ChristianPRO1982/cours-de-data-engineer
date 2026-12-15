# 10 · Lire les preuves d’exploitation

**Objectif.** Distinguer une trace d’exécution, une preuve de chargement, un contrôle d’accès et une mesure de calcul.

| Source de preuve | Relevé fictif | Ce que le relevé permet d’affirmer |
| --- | --- | --- |
| Journal Airflow | Exécution `fevrier_rejeu`, mois associé février 2025, tâches réussies | Le traitement a sélectionné le mois attendu |
| Historique de copie et compteurs RAW | Deux lignes lors du premier chargement, zéro ajout au rejeu | Deux lignes de février restent présentes après le rejeu |
| Résultat publié | Trois commandes, total de 70 € | Le mart expose les commandes retenues pour les deux mois |
| Contrôle d’accès | Lecture du mart autorisée pour le rôle d’analyse, lecture d’un schéma privé refusée | Le rôle respecte le périmètre testé |
| Consommation du warehouse | Une mesure horaire agrégée | La valeur décrit l’activité d’un warehouse pendant une fenêtre |

Le nom du fichier, la période et les compteurs relient les traces de l’orchestrateur à l’historique de chargement. Un résultat ignoré au rejeu se lit avec le statut de copie et le volume conservé. Une mesure horaire peut inclure plusieurs requêtes. Un profil de requête éclaire une exécution particulière, par exemple la part de lecture et d’agrégation, ou indique la réutilisation d’un résultat. [Historique de copie](https://docs.snowflake.com/en/sql-reference/functions/copy_history) · [Mesure du calcul](https://docs.snowflake.com/en/sql-reference/functions/warehouse_metering_history)

[Grain et lecture des indicateurs de commandes](09_analyse-metier-sql.md) **⇐** [PLAN](00_plan.md)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/10_suivi-snowflake-et-restitution_quiz_01.md)
