# 09 — Répondre à la direction avec du SQL Snowflake

**Objectif.** Produire un top 10 lisible, calculer un montant moyen pondéré et croiser zone, heure et paiement au bon grain.

## TP 1 — retrouver les créneaux les plus actifs

```sql
SELECT pickup_zone_key,
       pickup_zone_name,
       pickup_borough,
       pickup_hour,
       IFF(is_weekend, 'Week-end', 'Semaine') AS day_type,
       nb_trips,
       nb_days,
       avg_trips_per_day,
       avg_revenue_per_trip AS avg_recorded_usd,
       revenue_per_hour_driven AS recorded_usd_per_hour_driven
FROM NYC_TAXI.MARTS.MART_ZONE_HOURLY_DEMAND
WHERE pickup_zone_name IS NOT NULL
ORDER BY avg_trips_per_day DESC, pickup_zone_key, pickup_hour, is_weekend
LIMIT 10;
```

Le dénominateur de `avg_trips_per_day` compte les dates où au moins un trajet a été observé pour le groupe. Cela peut gonfler la moyenne d'un créneau rare par rapport à une moyenne sur tous les jours éligibles. Pour comparer à calendrier complet, compte les dates de `DIM_DATE` par type de jour sur la période, puis divise par ce total. Par exemple, 20 trajets observés sur deux samedis donnent 10 par jour actif et 5 par samedi sur une période de quatre samedis.

| Créneau du rendu | Trajets / jour actif | Montant moyen enregistré |
|---|---:|---:|
| East Village, 00 h le week-end | 738,0 | 22,84 USD |
| East Village, 01 h le week-end | 725,7 | 22,11 USD |
| Midtown Center, 18 h en semaine | 596,4 | 24,98 USD |

Ces heures viennent de `pickup_at`. La tranche 00 h du samedi commence juste après le vendredi soir. Le type de jour est calculé d'après la date du départ. Le montant journalier des trajets et le montant par heure conduite répondent à des questions différentes. Le taux horaire du mart utilise la durée des courses enregistrées. Les périodes d'attente et les coûts d'exploitation ne font pas partie du calcul. [Top 10 du rendu](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/docs/REPONSE.md)

## TP 2 — résumer le montant par paiement

```sql
SELECT COALESCE(payment_type_label, 'Non renseigné') AS payment_label,
       SUM(nb_trips) AS nb_trips,
       ROUND(SUM(total_revenue), 2) AS total_recorded_usd,
       ROUND(SUM(total_revenue) / NULLIF(SUM(nb_trips), 0), 2)
           AS avg_recorded_usd
FROM NYC_TAXI.MARTS.MART_DAILY_REVENUE
GROUP BY COALESCE(payment_type_label, 'Non renseigné')
ORDER BY nb_trips DESC;
```

La division par le total des trajets pondère chaque jour selon son volume. La somme repose ici sur des agrégats journaliers déjà arrondis. Pour un calcul au niveau trajet, utilise `FCT_TRIPS`. Dans le rendu, la carte représente 7 397 954 trajets à 28,32 USD en moyenne, l'espèce 1 063 448 trajets à 23,70 USD en moyenne. La TLC documente `total_amount` comme le montant facturé enregistré et précise que les pourboires en espèces ne sont pas inclus. Présente les catégories `Dispute` et `No charge` comme codes TLC. L'interprétation en revenu encaissé ou bénéfice exige d'autres données. [Dictionnaire TLC](https://www.nyc.gov/assets/tlc/downloads/pdf/data_dictionary_trip_records_yellow.pdf) · [Analyse du rendu](https://github.com/ChristianPRO1982/DE14-snowFlow/blob/main/docs/REPONSE.md)

## TP 3 — croiser zone × heure × paiement

La réponse du dépôt présente le top des créneaux et le paiement dans deux analyses. Pour détailler les modes de paiement du **même** top 10, sélectionne les créneaux, puis joins-les aux faits sur la clé zone + heure + type de jour. Utilise `DIM_PAYMENT_TYPE` pour les libellés. Ce TP reprend le trimestre et le classement du rendu, puis ajoute un niveau d'analyse.

```sql
WITH top_slots AS (
    SELECT pickup_zone_key,
           pickup_zone_name,
           pickup_hour,
           is_weekend,
           avg_trips_per_day,
           ROW_NUMBER() OVER (
               ORDER BY avg_trips_per_day DESC, pickup_zone_key, pickup_hour, is_weekend
           ) AS slot_rank
    FROM NYC_TAXI.MARTS.MART_ZONE_HOURLY_DEMAND
    WHERE pickup_zone_name IS NOT NULL
    QUALIFY slot_rank <= 10
)
SELECT s.slot_rank,
       s.pickup_zone_name,
       s.pickup_hour,
       IFF(s.is_weekend, 'Week-end', 'Semaine') AS day_type,
       f.payment_type_key,
       COALESCE(p.payment_type_label, 'Non renseigné') AS payment_label,
       COUNT(*) AS nb_trips,
       COUNT(f.total_amount) AS nb_amounts,
       ROUND(AVG(f.total_amount), 2) AS avg_recorded_usd
FROM top_slots s
JOIN NYC_TAXI.MARTS.FCT_TRIPS f
    ON f.pickup_zone_key = s.pickup_zone_key
   AND f.pickup_hour = s.pickup_hour
   AND f.is_weekend = s.is_weekend
LEFT JOIN NYC_TAXI.MARTS.DIM_PAYMENT_TYPE p
    ON f.payment_type_key = p.payment_type_key
WHERE f.source_file_month >= '2025-01-01'::DATE
  AND f.source_file_month < '2025-04-01'::DATE
GROUP BY 1, 2, 3, 4, 5, 6
ORDER BY s.slot_rank, nb_trips DESC, f.payment_type_key;
```

Exécute sur l'état du projet qui contient le premier trimestre. Le mart horaire couvre tous les mois présents dans le fait au moment de sa reconstruction. Si tu ajoutes un quatrième mois, recalcule le classement du trimestre à partir du fait filtré avant de comparer au rendu. Vérifie que le total des groupes de paiement par créneau retrouve le nombre de trajets du créneau dans le mart. `AVG` ignore les montants SQL `NULL`, donc `nb_amounts` montre le dénominateur réel du montant moyen.

**Exercice.** Deux jours donnent 2 trajets à 50 USD et 98 trajets à 20 USD en moyenne. Quel est le montant moyen sur les 100 trajets ?

**Corrigé.** `(2 × 50 + 98 × 20) / 100 = 20,60 USD`. Une moyenne des deux moyennes donnerait 35 USD car elle donnerait autant de poids aux deux jours.

[Suite — Suivi Snowflake et restitution](10_suivi-snowflake-et-restitution.md)
