# 05 — Construire le catalogue

**Objectif.** Décrire les tables et leurs colonnes, exposer les métadonnées et comprendre où commence l’application des règles.

## Commentaires, tags et catalogue

Un commentaire de table doit donner le sens métier, la source et le rythme de mise à jour. Pour une colonne, explicitez aussi l’unité ou la convention utile, par exemple `end_date` vide pour un chauffeur en poste dans ce projet. Les commentaires renseignent le lecteur sans lui donner accès aux lignes.

| Tag | Portée | Exemple |
|---|---|---|
| `SENSIBILITE` | Table | `confidentiel` pour `DIM_DRIVER`, `interne` pour `DIM_DEPOT` |
| `DUREE_CONSERVATION` | Table | Règle documentaire de cinq ans après la fin du contrat pour les tables RH |
| `DONNEE_PERSONNELLE` | Colonne | `nom` pour `driver_name`, `identifiant_interne` pour `driver_id` |

Le contrat propose six catégories personnelles : `nom`, `email`, `telephone`, `date_naissance`, `identifiant_officiel` et `identifiant_interne`. Le projet ajoute `donnee_professionnelle` pour couvrir les dates, statuts et métriques rattachés au chauffeur. C’est une extension documentée du dépôt. Un tag décrit une donnée. Dans cette solution, les masques sont attachés directement aux colonnes et la durée est appliquée par une procédure et un paramètre Snowflake.

## Atelier de catalogage

1. Étudiez la séparation des propriétaires avec les exemples [00](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/exemples/00_bac_a_sable.sql) et [01](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/exemples/01_role_gouvernance.sql) dans leur base d’exercice.
2. Exécutez [01_gouvernance.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/01_gouvernance.sql). `ACCOUNTADMIN` crée le cadre, puis `GOUVERNANCE` possède les tags et la table de résultats qualité. `TRANSFORMER` dispose des droits nécessaires pour appliquer les tags et créer la vue du catalogue. `GOUVERNANCE` doit avoir un refus sur les tables RH.
3. Appliquez d’abord le [modèle DIM_DEPOT](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/modele_catalogue_dim_depot.sql), puis les fiches du [dossier catalogue](https://github.com/ChristianPRO1982/DE15-gouv-data/tree/main/snowflake/rh/catalogue) dans l’ordre `catalogue_raw_drivers.sql`, `catalogue_dim_driver.sql`, `catalogue_raw_driver_shifts.sql`, `catalogue_mart_driver_monthly.sql`.
4. Lancez [verification_catalogue.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/catalogue/verification_catalogue.sql), rejouez la création du cadre et les fiches et comparez les résultats. Attendez 5 tables décrites, 28 colonnes décrites sur les trois fiches complètes et 38 affectations personnelles vérifiées sur les quatre tables RH. Capturez les métadonnées de `DIM_DRIVER`. [Preuve du dépôt](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/tags_dim_driver.png)

## Préparer la vue métier

Une jointure entre `INFORMATION_SCHEMA.COLUMNS`, `TABLES` et les références de tags relie type, commentaire de colonne, commentaire de table et étiquettes. La [vue V_CATALOGUE](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/catalogue/vue_catalogue.sql) pivote les trois tags avec des agrégats conditionnels. Elle présente une ligne par colonne des trois tables MARTS. La lecture par un métier se vérifiera au chapitre 08, après attribution des droits.

## Exercice corrigé

**Pourquoi l’export de tags de DIM_DRIVER contient-il 36 références alors que la table compte 12 colonnes ?** Le contrôle interroge les références du point de vue des colonnes. Chacune a un tag personnel et hérite des deux tags de table, soit 12 × 3. Les 38 affectations personnelles attendues au contrôle global couvrent aussi les autres tables RH. [Export de référence](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/tags_dim_driver.csv)

[Plan](cours.md) · [Étape suivante — Accès](06_roles-politiques-et-tests.md)
