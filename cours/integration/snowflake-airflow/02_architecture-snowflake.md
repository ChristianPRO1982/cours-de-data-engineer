# 02 · Comprendre l’architecture Snowflake

**Objectif.** Distinguer stockage, calcul et organisation des objets, puis suivre une ligne de la source à la publication.

Une application transactionnelle enregistre les commandes. Dans cet atelier ELT, les fichiers sont d’abord chargés dans l’entrepôt, puis transformés en SQL. La base et les schémas regroupent les objets. Le warehouse exécute les requêtes. Suspendre le warehouse laisse les tables et leurs données disponibles pour une prochaine requête exécutée avec du calcul autorisé. [Architecture Snowflake](https://docs.snowflake.com/en/user-guide/intro-key-concepts)

| Couche | Objet de l’atelier | Responsabilité |
| --- | --- | --- |
| RAW | `ORDERS`, `CHANNELS` | Conserver les lignes chargées et leur provenance |
| STAGING | `STG_ORDERS` | Normaliser les codes et déduire le mois du nom du fichier |
| INTERMEDIATE | `ORDER_DECISIONS` | Qualifier les rejets et départager les versions valides |
| MARTS | `FCT_ORDERS`, `ORDER_QUALITY`, `ORDERS_BY_MONTH_CHANNEL` | Publier une ligne par commande et exposer les indicateurs et compteurs de contrôle |

## Exercice · suivre une commande

Indique à quel endroit les deux versions de `101` coexistent et où l’analyste ne doit en voir qu’une. Dans Snowsight, relève le contexte de ta session avant puis après le provisionnement du chapitre suivant.

```sql
SELECT CURRENT_ROLE(), CURRENT_WAREHOUSE(), CURRENT_DATABASE(), CURRENT_SCHEMA();
```

**Corrigé.** Les deux versions coexistent dans RAW et STAGING. INTERMEDIATE explique laquelle est retenue. La table de faits ne contient que la version retenue à 24 €. La sélection d’un entrepôt s’effectue avec `USE WAREHOUSE` et celles de la base et du schéma avec `USE DATABASE` et `USE SCHEMA`. Le résultat de la requête décrit la session qui l’exécute.

[Précédent](01_audit-des-sources.md) · [Plan](00_plan.md) · [Suite · Rôles et authentification](03_roles-et-authentification.md)
