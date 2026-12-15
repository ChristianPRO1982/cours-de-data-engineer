# 04 · Flux RH, grains et rejeu

**Objectif.** Expliquer la différence entre les entrées, les vues de préparation et les données publiées.

Les deux sources ont des grains distincts. Le fichier des salariés contient un identifiant par personne, et celui des services un identifiant par service. RAW conserve les valeurs reçues et leur provenance. STAGING uniformise par exemple le format du code de site. MARTS expose une dimension salarié et un agrégat d’activité mensuelle.

```mermaid
flowchart LR
    a["Fichiers salariés et services"] --> b["RAW · valeurs et provenance"]
    b --> c["STAGING · valeurs normalisées"]
    c --> d["Dimension · une ligne par salarié"]
    c --> e["Activité · une ligne par salarié et par mois"]
```

| Observation simulée avant la purge | Premier chargement | Après rejeu du même lot |
| --- | ---: | ---: |
| Salariés RAW | 3 | 3 |
| Services RAW | 3 | 3 |
| Salariés publiés | 3 | 3 |
| Couples salarié et mois publiés | 3 | 3 |
| Heures publiées | 21 | 21 |

La clé salarié relie les deux entrées. Le résultat mensuel compte les services et additionne leurs heures. Un salarié sans service reste dans la dimension, tandis que cet agrégat ne contient aucune ligne pour lui. Dans ce cas, le rejeu du même fichier laisse les compteurs inchangés. Un export renouvelé demande une règle distincte pour éviter les doublons ou la réapparition de données expirées.

[Inventaire des données personnelles et de leurs copies](03_inventaire-donnees-personnelles.md) **⇐** [PLAN](00_plan.md) **⇒** [Catalogue et classification des données](05_catalogue-et-tags.md)

[Faire le quiz](../../../quiz/gouvernance/donnees-rh-snowflake/04_chargement-et-transformations_quiz_01.md)
