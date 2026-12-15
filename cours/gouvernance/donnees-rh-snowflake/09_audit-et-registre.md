# 09 · Audit des accès et registre du traitement

**Objectif.** Distinguer la trace d’une lecture, le résultat visible par un rôle et la documentation du traitement.

Un journal de requêtes peut indiquer l’identifiant, l’heure et le rôle de la session. Un historique des accès aux objets relie une requête aux objets consultés. Dans Snowflake, les vues `QUERY_HISTORY` et `ACCESS_HISTORY` illustrent ces deux sources. Les résultats d’un audit dépendent de la fenêtre observée, du périmètre et du délai de remontée des traces. [Historique des accès Snowflake](https://docs.snowflake.com/en/user-guide/access-history) · [Historique des requêtes Snowflake](https://docs.snowflake.com/en/sql-reference/account-usage/query_history)

| Preuve simulée | Ce qu’elle établit |
| --- | --- |
| La requête Q17 a été exécutée à 09 h 15 sous le rôle Analyse | Le rôle actif et l’heure de l’opération |
| Q17 a consulté la dimension salarié | Le lien avec l’objet de base |
| Le relevé du contrôle d’accès montre un courriel masqué | Le résultat visible dans la situation étudiée |

Pour apprécier la protection, le résultat fonctionnel s’interprète avec la politique en vigueur. La seule présence d’une lecture dans le journal ne suffit pas à déduire les valeurs retournées.

Le **registre du traitement** documente les finalités, les catégories de données et de personnes, les destinataires, les éventuels transferts, les délais de suppression et les mesures de sécurité. Les traces d’audit ont leur propre finalité et leur propre durée de conservation. [RGPD, article 30](https://eur-lex.europa.eu/eli/reg/2016/679/oj)

[Contrôles de qualité et dépendances de publication](08_qualite-et-taches.md) **⇐** [PLAN](00_plan.md) **⇒** [Synthèse des décisions et des preuves de gouvernance](10_restitution-et-revision.md)

[Faire le quiz](../../../quiz/gouvernance/donnees-rh-snowflake/09_audit-et-registre_quiz_01.md)
