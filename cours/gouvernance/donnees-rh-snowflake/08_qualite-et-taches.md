# 08 — Contrôler et automatiser

**Objectif.** Enregistrer les mesures de qualité et prouver le comportement du graphe dans les cas de succès et de blocage. Finaliser l’accès au catalogue.

## Mesurer sur RAW

| Règle implémentée | Calcul dans le dépôt | Seuil | Gravité |
|---|---|---:|---|
| `licence_unique` | `COUNT(*) - COUNT(DISTINCT tlc_license_number)` | 0 | Avertissement |
| `telephone_renseigne` | Téléphones absents ou vides après `TRIM`, pour les chauffeurs dont `end_date` est NULL | 5 % des chauffeurs en poste | Avertissement |
| `service_rattache` | Services dont aucun chauffeur RAW ne porte le même `driver_id`, avec `NOT EXISTS` | 50 | Bloquant |

Le contrôle de licence compte les occurrences excédentaires et inclut les licences NULL dans l’écart, car `COUNT(DISTINCT ...)` les ignore. Si vous devez distinguer licence absente et licence partagée entre personnes, mesurez les deux séparément. `service_rattache` compte des lignes RAW. Une déduplication en STAGING peut donc modifier le nombre de services orphelins analysés en aval. Les cinq autres règles du contrat sont des pistes d’exercice. [Contrat de qualité](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/CONTRAT_GOUVERNANCE.md) · [SQL des trois contrôles](https://github.com/ChristianPRO1982/DE15-gouv-data/tree/main/snowflake/rh/controles)

## Publier le catalogue aux métiers

Avec `TRANSFORMER`, exécutez [vue_catalogue.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/catalogue/vue_catalogue.sql). Avec `ANALYSTE`, lancez [verification_vue_catalogue.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/catalogue/verification_vue_catalogue.sql). Attendez 24 lignes, soit 12 colonnes de la dimension chauffeur, 8 du mart et 4 du référentiel. Dans la vue, cherchez `DIM_DRIVER.BIRTH_DATE` et retrouvez sa description, sa sensibilité, le tag personnel et la durée.

## Installer et tester le graphe

```mermaid
flowchart LR
    A["T_PURGE · 7 h Paris"] --> B["T_QUALITE · journaliser les mesures"]
    B -->|"contrôle bloquant respecté"| C["T_TABLES · INSERT OVERWRITE"]
    B -->|"service_rattache au-dessus du seuil"| D["T_QUALITE échoue · T_TABLES ne démarre pas"]
```

Le rôle propriétaire des tâches est `TRANSFORMER`. Le graphe utilise le warehouse du projet. Les dépendances `AFTER` déclenchent chaque tâche après le succès de la précédente. Le statut est `ALERTE` quand `nb_anomalies > seuil`. Le journal valide trois lignes par exécution de la tâche qualité avec un même instant de mesure UTC, puis la condition bloquante est évaluée. La purge, déjà validée dans la tâche précédente, reste appliquée lors d’un blocage. [Graphes de tâches Snowflake](https://docs.snowflake.com/en/user-guide/tasks-graphs)

1. Mesurez d’abord les trois règles seules. Installez [taches_rh.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/taches_rh.sql) sous `TRANSFORMER`. Pour rejouer sur un graphe actif, suspendez la racine et attendez la fin de l’exécution en cours avant modification.
2. Activez le graphe via [activation_taches_rh.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/activation_taches_rh.sql). Suivez [essais_taches_rh.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/essais_taches_rh.sql) commande par commande. Entre deux essais, attendez un état terminal et relevez le journal.
3. Au seuil contractuel de 50, vérifiez une exécution réussie. Dans le dépôt, 25 orphelins donnent `OK`, 4 anomalies de licence donnent `ALERTE`, et 12 téléphones manquants pour 290 chauffeurs en poste donnent `OK` au seuil 14,50.
4. Sur le même jeu, passez temporairement le seuil à 24. Vérifiez `ALERTE` pour les 25 services, un échec de `T_QUALITE` et l’absence de lancement de `T_TABLES` pour ce run. Utilisez [l’historique](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/verification_taches_rh.sql) et le [journal des mesures](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/verification_resultats_taches_rh.sql). Si le nombre d’orphelins diffère, choisissez une configuration de test qui reproduit un dépassement sur votre jeu isolé.
5. Remettez 50, vérifiez un nouveau succès et suspendez la racine en fin d’atelier. Collectez les captures du graphe et de la qualité. Refaites le [contrôle post-pipeline](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/verification_post_pipeline.sql) et les [tests d’accès](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/05_tests_acces_synthese.sql) avec les volumes recalés sur la date de purge. [Graphe du dépôt](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/graphe_taches_rh.png) · [Journal du dépôt](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/qualite_resultats.png)

## Exercice corrigé

**Que se passe-t-il avec 50 services orphelins ? Et avec 51 ?** À 50, la mesure vaut `OK` et le graphe continue. À 51, `ALERTE` reste au journal et la reconstruction ne démarre pas. Si les mesures étaient annulées dans la même transaction que l’erreur, la trace du contrôle pourrait disparaître. Le script valide leur écriture avant de lever l’exception.

[Plan](cours.md) · [Étape suivante — Audit et registre](09_audit-et-registre.md)
