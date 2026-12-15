# 03 · Inventaire des données personnelles et de leurs copies

**Objectif.** Repérer les informations relatives à une personne et suivre leurs copies jusqu’aux sorties du flux.

## Données fictives de départ

Le premier tableau a pour grain un salarié. Le second a pour grain un service effectué.

| Salarié | Site | Nom affiché | Courriel | Date de départ |
| --- | --- | --- | --- | --- |
| E01 | NORTH | Salarié 01 | e01@example.invalid | — |
| E02 | SOUTH | Salarié 02 | e02@example.invalid | 15 janvier 2020 |
| E03 | NORTH | Salarié 03 | e03@example.invalid | 14 janvier 2020 |

| Service | Salarié | Date | Heures |
| --- | --- | --- | ---: |
| S01 | E01 | 3 janvier 2025 | 8 |
| S02 | E02 | 10 janvier 2020 | 7 |
| S03 | E03 | 10 janvier 2020 | 6 |

## Lire la carte des données

Le nom et le courriel sont des attributs directement identifiants. `employee_id`, l’identifiant du salarié, rattache les services et l’agrégat mensuel à la fiche salarié. Cet identifiant reste donc pertinent pour l’inventaire même lorsque le courriel est masqué. Le site sert au filtrage des accès et la date de départ au calcul de conservation. [Définitions du RGPD, article 4](https://eur-lex.europa.eu/eli/reg/2016/679/oj)

L’inventaire relie chaque champ à sa finalité, à ses lecteurs et à ses copies. Dans cet exemple, les fichiers de départ transitent par un stage, alimentent RAW, puis sont représentés dans les vues STAGING et les tables MARTS. Les exports et sauvegardes peuvent prolonger le trajet. L’agrégation des heures par salarié et par mois conserve un lien avec une personne.

[Traduire la veille en décisions de gouvernance](02_veille-reglementaire.md) **⇐** [PLAN](00_plan.md) **⇒** [Flux RH, grains et rejeu](04_chargement-et-transformations.md)

[Faire le quiz](../../../quiz/gouvernance/donnees-rh-snowflake/03_inventaire-donnees-personnelles_quiz_01.md)
