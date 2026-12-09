# Cours de gouvernance des données RH dans Snowflake

**Cas Hudson Cab Partners · 3 jours en binôme · SQL et Snowsight**

Hudson Cab Partners exploite trois dépôts de taxis à New York. Sa filiale parisienne, Hudson Cab Europe, décide désormais de l’usage des données du personnel. Avant d’ouvrir l’entrepôt à la paie, aux responsables de dépôt et à l’analyste, vous devez pouvoir répondre à trois questions. Qui peut voir quelles lignes et quelles valeurs ? Quand les données sont-elles supprimées ? Sur quelles preuves repose votre réponse ?

Ce cours part du [brief de l’école](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/brief2/Snowflake%2BGouvernance/BRIEF.md), du [contrat](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/CONTRAT_GOUVERNANCE.md) et de la [solution à la racine du dépôt](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/README.md). Essayez de résoudre les exercices avant d’ouvrir les scripts correspondants. Les tableaux « attendus » servent à préparer le test. Les observations datées reprises du README illustrent une exécution antérieure dans Snowsight.

Pour réaliser les TP, récupérez les scripts, les CSV fictifs et le brief dans le [dépôt de projet DE15-gouv-data](https://github.com/ChristianPRO1982/DE15-gouv-data). Les chemins des commandes se lisent depuis la racine de ce projet, sauf indication contraire.

## Parcours

| Moment | Étape | Travail à produire | Compétence |
|---|---|---|---|
| Avant J1 | [01 — Préparer l’environnement](01_preparer-environnement.md) | Vérification du compte, des schémas et des droits | C19 |
| J1 matin | [02 — Mener la veille réglementaire](02_veille-reglementaire.md) | Note sourcée, comparaison au contrat, preuve de veille | C4 |
| J1 matin | [03 — Inventorier les données personnelles](03_inventaire-donnees-personnelles.md) | Inventaire et première partie du registre | C20, C21 |
| J1 après-midi | [04 — Charger et transformer les CSV](04_chargement-et-transformations.md) | Chargement vérifié, relance et lignage | C19 |
| J1 après-midi | [05 — Construire le catalogue](05_catalogue-et-tags.md) | Descriptions et tags dans Snowflake | C20 |
| J2 | [06 — Écrire les tests et protéger les accès](06_roles-politiques-et-tests.md) | Matrice, cahier de tests et preuve de rejouabilité | C21 |
| J3 | [07 — Appliquer la conservation et la purge](07_conservation-et-purge.md) | Contrôles avant/après et test Time Travel | C21 |
| J3 | [08 — Contrôler et automatiser](08_qualite-et-taches.md) | Journal qualité, graphe et tests de blocage. Finalisation de la vue du catalogue | C19, C20, C21 |
| J3 | [09 — Auditer et compléter le registre](09_audit-et-registre.md) | Historique des lectures et registre final | C21 |
| J3 | [10 — Rendre et soutenir le projet](10_restitution-et-revision.md) | Démonstration, grille de validation et révision | C4, C19, C20, C21 |

## Mode de travail

- Prérequis pédagogiques : savoir faire un `SELECT`, une jointure et un `GROUP BY`. Les chapitres introduisent les objets Snowflake quand vous en avez besoin.
- Lisez le contrat avant chaque atelier. En binôme, une personne écrit les attendus et l’autre propose l’implémentation. Échangez les rôles à l’étape suivante. Rédigez le test d’une politique avant de l’installer.
- Rejouez sur un environnement de formation avec les CSV fictifs. L’ordre proposé part d’un compte vide. Pour examiner une installation existante, commencez par relever son état et la date de référence, en particulier si la procédure de purge a déjà tourné.
- Dans chaque preuve, relevez la date, le rôle actif, le script, l’attendu et l’obtenu. Un refus prévu peut faire réussir un test. Préférez les compteurs, métadonnées et captures agrégées pour le rendu public.

Première étape → [Préparer l’environnement](01_preparer-environnement.md).
