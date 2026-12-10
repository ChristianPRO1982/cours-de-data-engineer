# 09 · Auditer les accès et compléter le registre

**Objectif.** Établir quelles requêtes ont consulté la dimension et sous quel rôle, puis rattacher cette preuve au registre du traitement.

## Atelier d’audit

Rejouez quelques lectures autorisées du chapitre 06. Relevez l’identifiant de requête, l’heure et le rôle de chaque essai. Exécutez ensuite la requête suivante avec un rôle habilité à lire les deux vues `ACCOUNT_USAGE`. Tenez compte de leur délai de mise à jour. [Access History](https://docs.snowflake.com/en/sql-reference/account-usage/access_history) · [Query History](https://docs.snowflake.com/en/sql-reference/account-usage/query_history)

```sql
WITH reads AS (
  SELECT DISTINCT a.query_id, a.query_start_time
  FROM SNOWFLAKE.ACCOUNT_USAGE.ACCESS_HISTORY a,
       LATERAL FLATTEN(INPUT => a.base_objects_accessed) o
  WHERE a.query_start_time >= DATEADD('day', -7, CURRENT_TIMESTAMP())
    AND o.value:objectName::VARCHAR = 'HR_LAB.MARTS.DIM_EMPLOYEE'
)
SELECT q.role_name, COUNT(DISTINCT r.query_id) AS read_queries
FROM reads r
JOIN SNOWFLAKE.ACCOUNT_USAGE.QUERY_HISTORY q ON q.query_id = r.query_id
WHERE q.query_type = 'SELECT'
GROUP BY q.role_name ORDER BY q.role_name;
```

Pour rapprocher une lecture précise, sélectionnez les identifiants et les horodatages avant agrégation. Conservez le détail dans le périmètre d’audit. Pour la restitution, présentez des compteurs par rôle et la fenêtre analysée. Si la vue n’est pas accessible, comparez les identifiants d’exécution, les journaux de requêtes accessibles et le cahier de tests. Indiquez la preuve qui reste à obtenir pour confirmer l’accès à l’objet de base.

## Exercice corrigé · compléter le registre

Décrivez le responsable, les finalités, les catégories de personnes et de données, les destinataires, les éventuels transferts, les délais de suppression et les mesures de sécurité. Associez la matrice des droits et les preuves de purge. Documentez séparément la conservation des traces d’audit selon leur finalité. [RGPD, article 30](https://eur-lex.europa.eu/eli/reg/2016/679/oj)

**Question.** L’audit montre une lecture de la dimension sous `HR_ANALYST`. Que peut-on affirmer ?

**Corrigé.** La requête a consulté l’objet à la date et sous le rôle relevés. Pour démontrer que l’adresse électronique était masquée dans le résultat, associez la politique en vigueur et la sortie du test fonctionnel. Pour vérifier le périmètre de lignes, comparez le résultat avec la matrice.

[Précédent](08_qualite-et-taches.md) · [Plan](00_plan.md) · [Suite · Restituer les preuves](10_restitution-et-revision.md)
