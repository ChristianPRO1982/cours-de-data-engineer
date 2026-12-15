# Corrigé · Le jour de la date limite

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/07_conservation-et-purge.md)

**Bonne réponse** · D

- **A. Fausse.** Aucun salarié, car les deux anniversaires tombent en janvier 2025. La règle compare des dates au jour près. Elle conduit à des décisions différentes dans le même mois.
- **B. Fausse.** E02 uniquement, dont l’anniversaire tombe à la date de référence. L’égalité laisse E02 dans le périmètre. La date de E03 satisfait la condition stricte.
- **C. Fausse.** E02 et E03, dont les anniversaires tombent au plus tard à la date de référence. Cette décision appliquerait une comparaison inclusive. Le cas retient une comparaison stricte.
- **D. Juste.** E03 uniquement, dont l’anniversaire précède la date de référence. Le 14 janvier 2025 précède le 15. E02 atteint exactement la limite et E01 est actif.

[Question suivante](07_conservation-et-purge_quiz_02.md)
