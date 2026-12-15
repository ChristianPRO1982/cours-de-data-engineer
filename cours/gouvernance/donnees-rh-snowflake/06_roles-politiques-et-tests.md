# 06 · Accès aux objets, filtrage et masquage

**Objectif.** Distinguer les trois niveaux d’accès et interpréter un résultat selon le rôle actif.

Un **privilège** autorise une action sur un objet. Une **politique de lignes** décide quelles lignes sont visibles dans l’objet autorisé. Une **politique de masquage** décide quelle valeur d’une colonne est renvoyée. Dans Snowflake, ces mécanismes s’appliquent en fonction des politiques et du contexte de la requête. [Politiques de lignes](https://docs.snowflake.com/en/user-guide/security-row-using) · [Masquage dynamique](https://docs.snowflake.com/en/user-guide/security-column-intro)

## Matrice commentée avant la purge

Les trois rôles peuvent lire le catalogue et la dimension protégée. L’accès direct à RAW et à l’agrégat nominatif est refusé pour chacun. Les identifiants et sites restent visibles dans les lignes autorisées de la dimension.

| Rôle actif | Identifiants visibles | Nom et courriel | Date de départ |
| --- | --- | --- | --- |
| Paie | E01, E02, E03 | En clair | Valeurs source |
| Responsable du site NORTH | E01, E03 | `[masqué]` | NULL |
| Analyse | E01, E02, E03 | `[masqué]` | NULL |

La ligne E02 est absente pour le responsable de site car elle appartient à SOUTH. Pour l’analyste, elle est présente avec des valeurs masquées. Le refus de lecture de RAW correspond à un contrôle sur l’objet. Ces preuves répondent à des questions différentes.

Une actualisation des lignes dans une table existante garde ses politiques attachées. Une reconstruction qui remplace l’objet demande de vérifier les politiques et les privilèges du nouvel objet. La même matrice peut servir à comparer les résultats avant et après.

[Catalogue et classification des données](05_catalogue-et-tags.md) **⇐** [PLAN](00_plan.md) **⇒** [Conservation, purge et copies récupérables](07_conservation-et-purge.md)

[Faire le quiz](../../../quiz/gouvernance/donnees-rh-snowflake/06_roles-politiques-et-tests_quiz_01.md)
