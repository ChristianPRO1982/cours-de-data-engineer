# 06 — Écrire les tests et protéger les accès

**Objectif.** Vérifier les privilèges sur les objets, les lignes visibles et les valeurs renvoyées. Prouver que la reconstruction conserve les protections.

## Écrire les attendus avant les politiques

| Rôle | Lignes des deux tables RH de MARTS | Valeurs d’identité à vérifier |
|---|---|---|
| `RH_PAIE` | Tous les dépôts | Identité, licence, coordonnées et date de naissance en clair |
| `RESP_DEPOT_QUEENS` | Queens | Noms et téléphone clairs, e-mail et licence masqués, date de naissance NULL |
| `RESP_DEPOT_BRONX` | Bronx | Mêmes règles de colonnes que pour Queens |
| `ANALYSTE` | Tous les dépôts | Nom, coordonnées et licence masqués. Date de naissance ramenée au 1er janvier de l’année source |
| `TRANSFORMER` | Tous les dépôts | Valeurs nécessaires aux transformations en clair |
| `GOUVERNANCE` | Lecture refusée | Aucun accès aux tables RH |
| `ACCOUNTADMIN`, `SYSADMIN` | Requête autorisée par héritage, zéro ligne | Les lectures de RAW permises par l’héritage présentent des valeurs personnelles masquées |

Les quatre métiers voient `driver_id` dans MARTS et les trois lignes du référentiel non personnel `DIM_DEPOT`. Dans la solution, ils voient aussi les données professionnelles des lignes autorisées. Les métiers doivent recevoir un refus sur RAW et STAGING. Prévoyez des tests pour les NULL sources, le nom calculé, la lecture de RAW et les héritages. [Matrice et cahier d’accès](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/ACCES.md)

Dans votre cahier, écrivez par test le rôle, la requête, le volume, les valeurs attendues et la preuve relevée. Fixez `USE SECONDARY ROLES NONE;` et contrôlez `CURRENT_ROLE()` avant chaque comparaison manuelle. Après chargement initial, le dépôt attend 161 chauffeurs Queens, 122 Bronx et 400 tous dépôts. Avec un autre jeu ou après purge, recalculez les volumes.

## Mettre en place les protections

- **Droits d’objet.** Créez les quatre rôles et leurs droits avec [02_roles_metier.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/02_roles_metier.sql). Repérez les droits sur les vues de catalogue présentes et futures, ainsi que l’accès étendu de l’analyste à MARTS. Installez les politiques avant d’activer les rôles métier.
- **Masquage.** Lisez les exemples [par tag](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/exemples/02_masquage_par_tag.sql) et [par ligne](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/exemples/03_acces_par_ligne.sql) dans le bac à sable. Le script [03_masquage.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/03_masquage.sql) choisit un attachement direct et huit politiques typées. Le texte interdit devient `*****` lorsqu’il était renseigné. Une date ou une mesure interdite devient un NULL du type attendu. La date conventionnelle de l’analyste garde la précision de l’année.
- **Filtrage.** Lancez [04_acces_depot.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/04_acces_depot.sql). Pour chaque ligne, la politique `RAP_DEPOT` cherche si le rôle courant est associé au dépôt ou à `*` dans `ACCES_DEPOT`. Les associations initiales sont Queens, Bronx et trois passe-tous pour RH, analyste et outils. Un rôle sans correspondance ne voit aucune ligne des deux tables MARTS protégées. `DIM_DEPOT` reste hors de ce filtre. [Politiques d’accès par ligne](https://docs.snowflake.com/en/user-guide/security-row-intro)

## Prouver l’accès et la rejouabilité

1. Exécutez [verification_politiques.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/verification_politiques.sql). Attendez 27 masques et deux filtres attachés. Utilisez ensuite [activation_roles_metier.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/activation_roles_metier.sql) pour le testeur.
2. Lancez en entier [05_tests_acces_synthese.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/05_tests_acces_synthese.sql) avec `apres_purge = FALSE` pour les volumes initiaux. Attendez 8 lignes de synthèse et 31 groupes conformes. Diagnostiquez un écart avec [05_tests_acces.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/05_tests_acces.sql) et les attributions effectives de rôles.
3. Lancez [test_extension_depot.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/test_extension_depot.sql). Comparez l’accès du responsable Queens avant, pendant l’ajout de Brooklyn, puis après restauration. Les corps de politiques restent identiques. Une relance du script 04 rétablit les cinq correspondances d’origine, ce qui compte si une extension doit devenir permanente.
4. Exécutez [verification_pipeline_acces.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/verification_pipeline_acces.sql) et [verification_post_pipeline.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/verification_post_pipeline.sql). `INSERT OVERWRITE` remplace le contenu des tables existantes. Vérifiez aussi que le pipeline reconstruit les valeurs sources, dont les e-mails et les noms. Une reconstruction sous le mauvais rôle pourrait produire des valeurs déjà masquées ou des volumes filtrés.
5. Lancez [rejouabilite_gouvernance.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/rejouabilite_gouvernance.sql) et refaites la synthèse. Le fichier reprend les scripts 01 à 04 et les fiches. Pour le rendu, utilisez [capture_acces.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/capture_acces.sql), qui compare les deux rôles sans publier les coordonnées en clair. [Capture du dépôt](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/acces_comparaison_roles.png)

## Exercice corrigé

**Quelle requête peut-on montrer sous quatre rôles sans afficher de valeurs personnelles ?** Exécutez la même agrégation ci-dessous sous `RH_PAIE`, `RESP_DEPOT_QUEENS`, `ANALYSTE` et `ACCOUNTADMIN`. Changez uniquement le rôle principal et gardez les rôles secondaires désactivés.

```sql
SELECT CURRENT_ROLE() AS role_actif,
       COUNT(*) AS nb_chauffeurs,
       COUNT(DISTINCT depot) AS nb_depots,
       COALESCE(COUNT_IF(email = '*****'), 0) AS emails_masques,
       COALESCE(COUNT_IF(birth_date IS NULL), 0) AS naissances_nulles
FROM NYC_TAXI.MARTS.DIM_DRIVER;
```

Cette agrégation montre le volume, le nombre de dépôts et les effets visibles de certains masques. Pour vérifier exactement le dépôt et la conservation de l’année de naissance, utilisez les assertions fonctionnelles de la synthèse. Une date qui tombe le 1er janvier peut être la date de naissance source.

**Pourquoi un compteur à zéro sous ACCOUNTADMIN ne suffit-il pas ?** Il prouve le résultat sur une table et dans un contexte précis. Vérifiez aussi RAW avec ses masques, la table de référence lisible par héritage et le refus attendu pour GOUVERNANCE. Un administrateur peut gérer des privilèges. Le test du rôle isolé établit un comportement de lecture avec les politiques en vigueur.

[Plan](cours.md) · [Étape suivante — Conservation et purge](07_conservation-et-purge.md)
