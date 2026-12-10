# 09 · Calculer et interpréter les indicateurs

**Objectif.** Produire un total par mois, un classement de canaux et un montant moyen pondéré au bon grain.

## Exercice

Retrouve les commandes et les montants publiés par mois et par canal. Calcule ensuite le montant moyen par commande, tous canaux confondus. Explique pourquoi la moyenne simple des moyennes de chaque mois ne répond pas à la question.

```sql
SELECT lot_month, channel_code, order_count, total_amount
FROM ORDERS_LAB.MARTS.ORDERS_BY_MONTH_CHANNEL
ORDER BY lot_month, channel_code;

SELECT lot_month, SUM(order_count) AS orders, SUM(total_amount) AS amount,
       ROUND(SUM(total_amount) / NULLIF(SUM(order_count), 0), 2) AS mean_amount
FROM ORDERS_LAB.MARTS.ORDERS_BY_MONTH_CHANNEL
GROUP BY lot_month ORDER BY lot_month;

SELECT channel_code, SUM(total_amount) AS amount, SUM(order_count) AS orders
FROM ORDERS_LAB.MARTS.ORDERS_BY_MONTH_CHANNEL
GROUP BY channel_code ORDER BY amount DESC, channel_code;

SELECT ROUND(SUM(total_amount) / NULLIF(SUM(order_count), 0), 2) AS weighted_mean
FROM ORDERS_LAB.MARTS.ORDERS_BY_MONTH_CHANNEL;
```

## Corrigé

| Mois | Canal | Commandes | Montant |
| --- | --- | ---: | ---: |
| Janvier | STORE | 1 | 16 € |
| Janvier | WEB | 1 | 24 € |
| Février | WEB | 1 | 30 € |

Janvier publie 40 € pour deux commandes, soit 20 € en moyenne. Février publie 30 € pour une commande. Le canal WEB arrive en tête avec 54 €. Le montant moyen global vaut 70 / 3, soit 23,33 €. La moyenne simple des deux résultats mensuels donnerait 25 €, car elle donne le même poids à chaque mois. Compare le total avec `SUM(amount)` sur la table de faits pour vérifier qu’aucune ligne n’a été multipliée.

[Précédent](08_marts-et-qualite.md) · [Plan](00_plan.md) · [Suite · Auditer l’exploitation](10_suivi-snowflake-et-restitution.md)
