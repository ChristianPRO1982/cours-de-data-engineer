# Corrigé · Le lien avec une personne après agrégation

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/03_inventaire-donnees-personnelles.md)

**Bonne réponse** · C

- **A. Fausse.** Le courriel masqué reste la clé de rapprochement avec la personne. Dans ce flux, c’est E01 qui relie les tables. Le masquage du courriel ne change pas cette clé.
- **B. Fausse.** Le mois permet à lui seul de retrouver la fiche de la personne. Le mois situe l’activité dans le temps. Le rapprochement avec la fiche repose sur l’identifiant salarié.
- **C. Juste.** E01 permet de rattacher le total mensuel à la fiche de la personne. La clé salarié conserve le lien avec une personne, même si le courriel est masqué.
- **D. Fausse.** Le total mensuel permet de reconstituer chaque service de la personne. Le total additionne les heures. Il ne fournit pas le détail de chaque service, et le lien avec la personne vient de la clé.

[Question suivante](03_inventaire-donnees-personnelles_quiz_02.md)
