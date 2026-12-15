# 07 · Conservation, purge et copies récupérables

**Objectif.** Lire une règle de conservation et distinguer les états courant, historique et hors entrepôt.

La règle fictive fixe la date de référence au **15 janvier 2025**. Un départ est échu si son cinquième anniversaire précède cette date. Une comparaison stricte laisse le salarié dans le périmètre le jour exact de l’anniversaire.

| Salarié | Date de départ | Cinquième anniversaire | Décision selon la règle illustrée |
| --- | --- | --- | --- |
| E01 | — | — | Conservé, salarié actif |
| E02 | 15 janvier 2020 | 15 janvier 2025 | Conservé à la date limite |
| E03 | 14 janvier 2020 | 14 janvier 2025 | Échu |

## Interpréter le relevé de purge

La suppression couvre la fiche E03, le service S03 et leurs copies publiées. Une transaction peut regrouper les suppressions liées. Les vues de préparation reflètent ensuite la disparition des lignes RAW. L’état courant contient deux salariés, deux services et deux lignes mensuelles, pour 15 heures.

| Copie | Relevé simulé après purge |
| --- | --- |
| Tables courantes | E03 est absent |
| Historique Time Travel, dans la fenêtre configurée | L’état antérieur peut encore être retrouvé par un rôle habilité |
| Fichiers, exports, sauvegardes et clones éventuels | Leur devenir dépend de leur propre cycle de conservation |

Pour les objets concernés, Snowflake distingue Time Travel et Fail-safe. La disparition d’une ligne dans l’état courant ne clôt pas à elle seule le suivi des autres copies. Un nouvel import intégral des fichiers d’origine peut aussi réintroduire des salariés expirés. L’inventaire et l’application de la règle aux données susceptibles d’être republiées répondent à ce risque. [Time Travel](https://docs.snowflake.com/en/user-guide/data-time-travel) · [Fail-safe](https://docs.snowflake.com/en/user-guide/data-failsafe)

[Accès aux objets, filtrage et masquage](06_roles-politiques-et-tests.md) **⇐** [PLAN](00_plan.md) **⇒** [Contrôles de qualité et dépendances de publication](08_qualite-et-taches.md)

[Faire le quiz](../../../quiz/gouvernance/donnees-rh-snowflake/07_conservation-et-purge_quiz_01.md)
