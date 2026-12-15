# 02 · Comprendre l’architecture Snowflake

**Objectif.** Distinguer stockage, calcul et organisation des objets, puis suivre une ligne de la source à la publication.

Une application transactionnelle enregistre les commandes. Dans une chaîne ELT, les fichiers de commandes sont chargés dans l’entrepôt avant la transformation. Dans Snowflake, la base et les schémas regroupent les objets. Un **warehouse** fournit le calcul pour les requêtes. Les données persistent lorsqu’il est suspendu. [Architecture Snowflake](https://docs.snowflake.com/en/user-guide/intro-key-concepts)

| Couche | Objet illustratif | Responsabilité | Grain dans le cas étudié |
| --- | --- | --- | --- |
| RAW | `ORDERS`, `CHANNELS` | Conserver les lignes chargées et leur provenance | Une ligne par enregistrement brut |
| STAGING | `STG_ORDERS` | Normaliser les codes et déduire le mois du nom du fichier | Une ligne par enregistrement de commande |
| INTERMEDIATE | `ORDER_DECISIONS` | Qualifier les rejets et départager les versions | Une décision par ligne brute |
| MARTS | `FCT_ORDERS` | Publier les commandes retenues | Une ligne par commande |
| MARTS | `ORDERS_BY_MONTH_CHANNEL` | Présenter les indicateurs | Une ligne par couple mois et canal |

Les deux versions de `101` coexistent dans RAW et STAGING. INTERMEDIATE explique laquelle est retenue. La table de faits expose la version de 24 €. La sélection d’un autre warehouse change le calcul disponible pour la session. Le droit de lire la table dépend toujours des privilèges sur les données.

[Contrat et audit des sources](01_audit-des-sources.md) **⇐** [PLAN](00_plan.md) **⇒** [Identités, rôles et privilèges](03_roles-et-authentification.md)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/02_architecture-snowflake_quiz_01.md)
