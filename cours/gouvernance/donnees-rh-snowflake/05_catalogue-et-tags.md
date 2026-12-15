# 05 · Catalogue et classification des données

**Objectif.** Expliquer ce que décrivent les métadonnées et ce qu’apporte une classification.

Un **catalogue** rend les données repérables. Il peut préciser le grain, les types, la finalité, le responsable et les conditions d’usage. Un **tag** associe à un objet ou à une colonne une catégorie réutilisable. Dans Snowflake, ces informations peuvent être exposées dans une vue ou une table de métadonnées. [Tags Snowflake](https://docs.snowflake.com/en/user-guide/object-tagging)

| Colonne de la dimension salarié | Description | Tag illustratif |
| --- | --- | --- |
| `employee_id` | Clé de rapprochement RH | IDENTIFIANT |
| `display_name` | Nom affiché | IDENTIFIANT |
| `email` | Courriel de contact | CONTACT |
| `site_code` | Site utilisé pour restreindre les accès | AFFECTATION |

**Question de lecture.** Le tag CONTACT suffit-il à prouver que le courriel est masqué ? **Réponse.** Le tag décrit la catégorie. Une politique peut s’appuyer sur cette catégorie, et un contrôle d’accès permet d’observer le résultat pour un rôle donné. Le catalogue informe sur la structure sans exposer les valeurs des salariés.

[Flux RH, grains et rejeu](04_chargement-et-transformations.md) **⇐** [PLAN](00_plan.md) **⇒** [Accès aux objets, filtrage et masquage](06_roles-politiques-et-tests.md)

[Faire le quiz](../../../quiz/gouvernance/donnees-rh-snowflake/05_catalogue-et-tags_quiz_01.md)
