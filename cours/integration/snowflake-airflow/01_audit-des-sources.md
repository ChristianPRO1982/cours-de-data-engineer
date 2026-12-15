# 01 · Contrat et audit des sources

**Objectif.** Distinguer une version de commande, une commande et la période annoncée par le fichier.

Un **contrat source** précise le grain, les types, les unités et les règles qui rendent les valeurs interprétables. Le lot mensuel est ici un fichier Parquet. Ce format porte un schéma typé. Le référentiel est un CSV, dont le contrat précise notamment l’en-tête et la signification des codes. Le montant est décimal et exprimé en euros. Les horodatages de mise à jour sont exprimés en UTC.

| Lot | Commande | Date de commande | Canal | Montant | Mise à jour UTC |
| --- | ---: | --- | --- | ---: | --- |
| Janvier 2025 | 101 | 5 janvier | WEB | 20 € | 5 janvier, 10 h 00 |
| Janvier 2025 | 101 | 5 janvier | WEB | 24 € | 5 janvier, 11 h 00 |
| Janvier 2025 | 102 | 10 janvier | STORE | 16 € | 10 janvier, 10 h 00 |
| Janvier 2025 | 103 | 11 janvier | WEB | −5 € | 11 janvier, 10 h 00 |
| Février 2025 | 201 | 2 février | WEB | 30 € | 2 février, 10 h 00 |
| Février 2025 | 202 | 3 février | OTHER | 12 € | 3 février, 10 h 00 |

Le référentiel définit `WEB` pour « En ligne » et `STORE` pour « En magasin ». Les fichiers d’exemple se nomment `orders_2025-01.parquet` et `orders_2025-02.parquet`.

## Lecture du profil des données

Janvier compte quatre lignes pour trois identifiants. Février compte deux lignes pour deux identifiants. La répétition de `101` correspond à deux états observés. `103` porte un montant négatif et le code de `202` est absent du référentiel. La date de commande et le mois déclaré concordent dans les six lignes. Ils expriment deux informations distinctes. Une commande de février dans un fichier nommé pour janvier violerait le contrat de ce flux.

[PLAN](00_plan.md) **⇒** [Comprendre l’architecture Snowflake](02_architecture-snowflake.md)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/01_audit-des-sources_quiz_01.md)
