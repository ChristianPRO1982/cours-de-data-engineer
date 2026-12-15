# Corrigé · Un socle pour deux décisions

[Lire le cours](../../../cours/architecture/architecture-medaillon/00_plan.md)

**Bonne réponse** · C

- **A. Fausse.** Garder les envois reçus, calculer le taux mensuel et en déduire les places libres pour chaque atelier. Un taux mensuel a perdu le détail nécessaire pour déterminer les places libres aujourd’hui.
- **B. Fausse.** Préparer deux chaînes de réservation, chacune avec sa propre règle de confirmation et sa propre restitution. La confirmation a le même sens pour les deux usages. Deux règles indépendantes pourraient produire des écarts.
- **C. Juste.** Garder les envois reçus, préparer un socle de réservations confirmées et publier une sortie par usage. Le socle porte la règle commune. Chaque sortie garde le niveau de détail et la période de son usage.
- **D. Fausse.** Garder les envois reçus, publier les places libres du jour et en déduire le taux de remplissage du mois. Le résultat du jour ne fournit pas les réservations des autres jours nécessaires au taux mensuel.

[Question suivante](00_plan_quiz_02.md)
