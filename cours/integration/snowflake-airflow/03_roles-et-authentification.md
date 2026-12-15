# 03 · Identités, rôles et privilèges

**Objectif.** Expliquer comment un service prouve son identité et d’où viennent ses droits.

L’**authentification** identifie la personne ou le service qui se connecte. Avec une paire de clés, la clé publique est associée à l’identité de service et la clé privée reste sous le contrôle du service. L’**autorisation** détermine les actions permises. Dans Snowflake, les rôles reçoivent des privilèges sur les objets. Un rôle parent peut hériter des droits d’un rôle enfant. Le propriétaire d’un objet dispose de responsabilités d’administration distinctes des droits nécessaires à son usage courant. [Contrôle d’accès Snowflake](https://docs.snowflake.com/en/user-guide/security-access-control-overview) · [Paires de clés](https://docs.snowflake.com/en/user-guide/key-pair-auth)

## Lire un exemple de moindre privilège

| Rôle | Droits utiles dans le cas étudié |
| --- | --- |
| Administration du pipeline | Posséder les objets et administrer les autorisations |
| Service d’ingestion | Utiliser le calcul et le stage, écrire dans les tables RAW prévues |
| Service de publication | Utiliser le calcul et publier les résultats autorisés |
| Analyse | Lire les données publiées dans MARTS |

Le relevé simulé du service d’ingestion montre une connexion réussie, un chargement autorisé et une lecture refusée dans un schéma privé. Ces résultats illustrent trois propriétés distinctes. L’identité est reconnue, le rôle permet l’action prévue et l’accès hors périmètre est bloqué. Disposer du droit d’utiliser un warehouse ne suffit pas à lire une table. Les droits sur les objets et leurs conteneurs entrent aussi en jeu.

[Comprendre l’architecture Snowflake](02_architecture-snowflake.md) **⇐** [PLAN](00_plan.md) **⇒** [Dépôt, formats et provenance dans RAW](04_raw-stage-et-copy.md)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/03_roles-et-authentification_quiz_01.md)
