# 09 — Auditer et compléter le registre

**Objectif.** Établir quelles requêtes ont consulté la dimension chauffeur, sous quel rôle et quand, puis relier cette preuve au registre du traitement.

## Démarche d’audit

1. Exécutez des lectures de démonstration sous les rôles prévus. Relevez l’heure et le rôle de chaque essai.
2. Dans [06_audit.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/06_audit.sql), `ACCESS_HISTORY` fournit l’utilisateur, l’instant et les objets de base consultés. `LATERAL FLATTEN` déplie le tableau semi-structuré `BASE_OBJECTS_ACCESSED`. Le filtre retient `NYC_TAXI.MARTS.DIM_DRIVER` dans une fenêtre glissante de sept jours.
3. La jointure sur `query_id` avec `QUERY_HISTORY` récupère `role_name`. Le filtre `query_type = 'SELECT'` cible les lectures. Comparez les résultats à la liste des essais en tenant compte d’une latence pouvant atteindre trois heures. [Documentation ACCESS_HISTORY](https://docs.snowflake.com/en/sql-reference/account-usage/access_history)
4. Utilisez [capture_audit.sql](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/snowflake/gouvernance/capture_audit.sql) pour un rendu public agrégé par rôle. Il compte les requêtes distinctes pour éviter les doubles comptes liés au dépliage. Gardez les résultats détaillés dans le contexte d’audit interne. [Capture agrégée du dépôt](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/audit_dim_driver.png)

Le journal décrit la lecture d’un objet par une requête. Une lecture journalisée peut avoir retourné des valeurs masquées ou zéro ligne. Pour dire ce qui a effectivement été montré, rapprochez le journal du cahier de tests et des politiques actives au moment de la requête.

## Atelier registre

Complétez la fiche de registre avec le responsable et les finalités, les catégories de personnes et de données, les destinataires, les éventuels transferts, les délais de suppression et les mesures de sécurité. Dans le dossier de projet, associez aussi les scripts d’accès, preuves d’audit, limites de réimport et règles de qualité. Distinguez la durée de conservation des données RH de celle des traces d’audit, à définir selon leur finalité. [RGPD, article 30](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4) · [Registre du dépôt](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/REGISTRE.md)

## Exercice corrigé

**L’audit montre une requête sous ANALYSTE sur DIM_DRIVER. Qu’affirmer à l’oral ?** Une requête de lecture sous ce rôle a consulté la dimension dans la fenêtre examinée. Pour affirmer que le nom a été masqué, présentez l’essai fonctionnel de l’analyste avec son résultat et la politique associée. Pour identifier la personne à l’origine de la requête, consultez le détail interne, puis gardez le rendu public agrégé.

[Plan](cours.md) · [Étape suivante — Restitution](10_restitution-et-revision.md)
