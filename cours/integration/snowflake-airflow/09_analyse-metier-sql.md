# 09 · Grain et lecture des indicateurs de commandes

**Objectif.** Expliquer les agrégats par mois et par canal, puis interpréter un montant moyen pondéré.

| Mois | Canal | Commandes publiées | Montant total |
| --- | --- | ---: | ---: |
| Janvier | STORE | 1 | 16 € |
| Janvier | WEB | 1 | 24 € |
| Février | WEB | 1 | 30 € |

Janvier publie 40 € pour deux commandes, soit 20 € en moyenne. Février publie 30 € pour une commande. Sur les deux mois, WEB totalise 54 €. Le montant moyen global vaut 70 € divisés par 3, soit 23,33 €. La moyenne simple des deux résultats mensuels donnerait 25 €, car elle donne le même poids à chaque mois. Une moyenne par commande pondère chaque mois par son nombre de commandes.

Sur le mart agrégé, `SUM(total_amount) / NULLIF(SUM(order_count), 0)` exprime ce calcul. Le numérateur et le dénominateur portent sur le même périmètre. La concordance avec le total de la table de faits aide à déceler un écart de grain ou de périmètre.

[Marts et contrôles de publication](08_marts-et-qualite.md) **⇐** [PLAN](00_plan.md) **⇒** [Lire les preuves d’exploitation](10_suivi-snowflake-et-restitution.md)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/09_analyse-metier-sql_quiz_01.md)
