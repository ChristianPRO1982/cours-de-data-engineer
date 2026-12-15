# Réutiliser une expression SQL avec une macro

**Objectif.** Distinguer le rendu d’une expression Jinja du calcul exécuté par la base.

Une **macro** regroupe un fragment réutilisable. Lors de la compilation, dbt résout ses arguments et la remplace par le SQL produit. La base évalue ensuite ce SQL sur les données. Le tableau montre un appel à une macro fictive et le SQL obtenu.

| Étape | Extrait |
| --- | --- |
| Appel dans le modèle | `{{ normalize_status('status') }}` |
| SQL après compilation | `lower(trim(status))` |
| Valeur pour `' PAID '` | `paid` |

La macro permet de partager la même règle dans plusieurs modèles. Son intérêt dépend de la stabilité de la règle et du nombre d’usages. Si deux systèmes donnent des significations différentes à un statut, leur appliquer une macro commune demande d’abord d’établir une convention métier. [Jinja et macros dbt](https://docs.getdbt.com/docs/build/jinja-macros)

[Documentation et traçabilité des modèles](07_documentation.md) **⇐** [PLAN](00_plan.md) **⇒** [Référentiels versionnés et seeds](09_seeds.md)

[Faire le quiz](../../../quiz/integration/dbt/08_macros_quiz_01.md)
