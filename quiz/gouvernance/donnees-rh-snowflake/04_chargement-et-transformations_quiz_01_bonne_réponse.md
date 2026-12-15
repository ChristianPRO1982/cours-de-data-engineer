# Corrigé · Du service à l’activité mensuelle

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/04_chargement-et-transformations.md)

**Bonne réponse** · C

- **A. Fausse.** Trois lignes pour E01, avec un total d’heures par service. Ce résultat reprend le grain des services. L’agrégat réunit les deux services de janvier.
- **B. Fausse.** Quatre lignes, avec une ligne par salarié et par mois, y compris les mois à zéro. Le cas ne complète pas les mois sans service par des lignes à zéro. E02 est représenté dans la dimension.
- **C. Juste.** Deux lignes pour E01, avec 8 heures en janvier et 4 en février. Le grain est le couple salarié et mois. Les deux services de janvier sont additionnés, et E02 reste uniquement dans la dimension.
- **D. Fausse.** Une ligne pour E01, avec 12 heures sur les deux mois. Ce résultat regroupe par salarié seul. Le grain mensuel exige une ligne distincte par mois.

[Question suivante](04_chargement-et-transformations_quiz_02.md)
