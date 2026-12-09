# 07 — Appliquer la conservation et la purge

**Objectif.** Supprimer les copies arrivées à échéance et mesurer séparément l’état courant, l’historique récupérable et les autres copies.

## Lire la règle

Le contrat pédagogique vise les chauffeurs partis depuis **plus de cinq ans**. Le dépôt compare `DATEADD(year, 5, end_date) < jour_reference`, avec une date de référence calculée à Paris. Une fin de contrat NULL n’est pas sélectionnée. Un chauffeur à sa date anniversaire exacte reste inclus dans la base courante ce jour-là avec cette condition stricte.

La procédure récupère les identifiants depuis `RAW.DRIVERS`, efface les services RAW et les deux copies dans MARTS, puis efface les chauffeurs RAW **en dernier**. Les deux vues STAGING reflètent leurs sources et `DIM_DEPOT` reste hors du périmètre. La transaction valide l’ensemble des suppressions. Ainsi, les identifiants nécessaires pour rattacher les copies sont disponibles jusqu’au dernier `DELETE`. [Procédure PURGER_RH](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/purge_rh.sql)

## Atelier Snowsight

1. Avec `TRANSFORMER`, lancez [conservation_rh.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/conservation_rh.sql). Vérifiez avec [verification_avant_purge.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/verification_avant_purge.sql) les quatre rétentions effectives et le stage vide.
2. Exécutez [verification_perimetre_purge.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/verification_perimetre_purge.sql) avant suppression. Pour la reprise d’une installation existante, consultez aussi l’historique des tâches afin de travailler hors exécution du graphe et hors chargement.
3. Installez la procédure, puis lancez `CALL NYC_TAXI.MARTS.PURGER_RH();` sur le jeu fictif de formation. Relevez ses compteurs, sa date de référence et le repère avant purge retourné.
4. Adaptez les variables de [verification_apres_purge.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/rh/verification_apres_purge.sql) à cette exécution puis utilisez-le dans la fenêtre Time Travel. Il permet de comparer un état historique et l’état courant. Refaire le contrôle après reconstruction sert à montrer que le pipeline ne fait pas réapparaître les chauffeurs.
5. Pour le jeu observé le **30 novembre 2026**, 46 chauffeurs ont été retirés de RAW et de `DIM_DRIVER`, sans services ni lignes mensuelles associés. Il restait 354 chauffeurs, 25 951 services RAW et 914 lignes mensuelles après reconstruction. Recalculez les attendus pour votre date. [Résultats du dépôt](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/README.md#conservation-qualité-et-audit--jour-3)

## Décrire le cycle de disparition

| Moment | Situation |
|---|---|
| Après validation du `DELETE` | La lecture courante reflète la purge |
| Pendant Time Travel | L’état antérieur demeure récupérable par les accès techniques appropriés. Vérifiez le paramètre effectif à un jour et l’éventuel minimum de rétention |
| Fenêtre de Fail-safe | Les tables permanentes passent ensuite par sept jours de récupération réservée à Snowflake. Le cycle nominal est donc d’environ huit jours après purge pour ces tables, avec des limites liées notamment aux opérations historiques longues |
| Hors des tables courantes | CSV locaux, exports, sauvegardes et clones éventuels suivent leur propre cycle et doivent être recensés |

Sources techniques. [Time Travel](https://docs.snowflake.com/en/user-guide/data-time-travel) · [Fail-safe](https://docs.snowflake.com/en/user-guide/data-failsafe)

## Exercice corrigé

**RH renvoie l’intégralité des deux CSV avec de nouveaux noms. Le chargement actuel peut-il rouvrir l’accès à une donnée arrivée à échéance ?** Les motifs actuels sélectionnent les noms attendus. Si les nouveaux fichiers sont pris en charge puis copiés, le chargement ajoute des lignes et peut réintroduire des départs expirés ou des doublons. La relance à vide ne teste pas ce cas. Le dépôt propose une future zone de réception, un contrôle des clés et l’exclusion coordonnée des chauffeurs expirés et de leurs services avant publication. Cette procédure de réimport complet reste à implémenter. [Limites du réimport](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/README.md#limites-et-nouvel-import-rh-complet)

[Plan](cours.md) · [Étape suivante — Qualité et tâches](08_qualite-et-taches.md)
