# 08 · Contrôles de qualité et dépendances de publication

**Objectif.** Expliquer comment un contrôle protège l’état publié et comment le journal permet de localiser un défaut.

Un contrôle de qualité vérifie par exemple l’unicité des clés, la présence du salarié associé à chaque service, et la validité des heures. Un compteur indique le volume d’écarts. Un graphe de tâches relie le contrôle et la publication. Avec une dépendance sur succès, la publication attend la réussite du contrôle. Snowflake propose des tâches pour représenter ce type de dépendance. [Tâches Snowflake](https://docs.snowflake.com/en/sql-reference/sql/create-task)

| Situation simulée après la purge | Services invalides | Contrôle | Effet sur la publication |
| --- | ---: | --- | --- |
| Données conformes | 0 | Réussi | Deux salariés, 15 heures publiées |
| S01 porte −8 heures dans les données candidates | 1 | Échec | La publication précédente reste visible, dont 8 heures pour E01 |
| S01 porte de nouveau 8 heures | 0 | Réussi | Deux salariés, 15 heures publiées |

Le journal de qualité et l’historique des tâches apportent des preuves complémentaires. Le compteur explique la règle violée, tandis que l’état des tâches indique où le traitement s’est arrêté. Dans ce scénario, le contrôle et la publication portent sur le même état des données candidates.

[Conservation, purge et copies récupérables](07_conservation-et-purge.md) **⇐** [PLAN](00_plan.md) **⇒** [Audit des accès et registre du traitement](09_audit-et-registre.md)

[Faire le quiz](../../../quiz/gouvernance/donnees-rh-snowflake/08_qualite-et-taches_quiz_01.md)
