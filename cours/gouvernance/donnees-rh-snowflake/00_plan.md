# Gouverner des données RH dans Snowflake

**Trois jours de pratique · SQL et Snowsight**

Le jeu fictif contient deux sites, trois salariés et trois services effectués. Vous allez publier des données RH à plusieurs profils, appliquer une règle d’effacement et produire des preuves de contrôle. Les CSV, les extraits SQL et les corrigés sont inclus dans les chapitres.

| Moment | Étape | Vérification |
| --- | --- | --- |
| Avant J1 | [01 · Préparer l’environnement](01_preparer-environnement.md) | Vérifier les schémas, le calcul et le rôle technique |
| J1 matin | [02 · Mener la veille](02_veille-reglementaire.md) | Relier une exigence documentée à une décision et à une preuve |
| J1 matin | [03 · Inventorier les données](03_inventaire-donnees-personnelles.md) | Suivre les identifiants, les champs sensibles et leurs copies |
| J1 après-midi | [04 · Charger et transformer](04_chargement-et-transformations.md) | Vérifier les grains et la stabilité au rejeu |
| J1 après-midi | [05 · Construire le catalogue](05_catalogue-et-tags.md) | Retrouver les descriptions et tags |
| J2 | [06 · Protéger les accès](06_roles-politiques-et-tests.md) | Prouver la visibilité par rôle et la conservation des politiques après reconstruction |
| J3 | [07 · Appliquer la purge](07_conservation-et-purge.md) | Vérifier les cas à la limite et comparer les états courant et historique |
| J3 | [08 · Automatiser les contrôles](08_qualite-et-taches.md) | Prouver la réussite et le blocage du graphe de tâches |
| J3 | [09 · Auditer et compléter le registre](09_audit-et-registre.md) | Rapprocher les preuves d’accès et les décisions de gouvernance |
| J3 | [10 · Restituer les preuves](10_restitution-et-revision.md) | Démontrer les contrôles et expliquer leurs limites |

## Préparer l’environnement

- Savoir écrire un `SELECT`, une jointure et un `GROUP BY`. Les exercices se font en binôme ou individuellement.
- Utiliser un compte Snowflake d’exercice, avec Snowsight et un administrateur habilité à créer les rôles et les objets. Prévoir Enterprise Edition ou supérieure pour les politiques de masquage, le filtrage des lignes et l’historique des accès. Sur les comptes dépourvus de ces fonctions, utiliser les matrices et les résultats commentés pour étudier les étapes 06 et 09. [Politiques de lignes](https://docs.snowflake.com/en/user-guide/security-row-using) · [Masquage dynamique](https://docs.snowflake.com/en/user-guide/security-column-intro) · [Historique des accès](https://docs.snowflake.com/en/user-guide/access-history)
- Préparer les CSV dans un dossier de travail hors du dépôt, sur un environnement de type Unix. Choisir un chemin simple, sans apostrophe ni caractère de motif, pour les exemples de transfert. Le chargement utilise Snowflake CLI avec une connexion nommée au compte d’exercice, configurée pour permettre l’activation du rôle `HR_PIPELINE`. [Configurer Snowflake CLI](https://docs.snowflake.com/en/developer-guide/snowflake-cli/connecting/configure-connections)
- Exécuter les chapitres dans l’ordre sur une base d’exercice. Les exemples utilisent `HR_LAB`. Sur un compte partagé, réserver des noms propres à l’atelier et les reporter dans les commandes. Garder les tâches à la demande et les exécuter hors chargement et hors purge.
- Pour chaque essai, relever le rôle actif, l’attendu, l’obtenu et, lorsqu’il existe, l’identifiant de requête. La date de référence de la purge est fixée dans l’exercice pour rendre les résultats comparables.

[Première étape · Préparer l’environnement](01_preparer-environnement.md)

[Catalogue des cours](../../../README.md#choisir-un-cours)
