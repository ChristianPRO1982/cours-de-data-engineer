# Corrigé · Les copies encore récupérables

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/07_conservation-et-purge.md)

**Bonnes réponses** · A, C

- **A. Juste.** Il faut examiner séparément l’export et son cycle de conservation. Un export a son propre cycle. Le relevé de purge des tables courantes ne couvre pas cet emplacement.
- **B. Fausse.** L’expiration de la fenêtre Time Travel fixe aussi la date d’expiration de l’export. La fenêtre concerne l’historique Snowflake. L’export dépend de ses propres règles de conservation.
- **C. Juste.** Un rôle habilité peut encore retrouver l’état antérieur dans Time Travel. Dans la fenêtre configurée, un état antérieur peut rester accessible malgré la suppression dans les tables courantes.
- **D. Fausse.** L’absence d’E03 dans les tables courantes suffit à écarter sa récupération. Le relevé décrit l’état courant. L’historique et les copies hors des tables demandent des vérifications propres.

[Question suivante](07_conservation-et-purge_quiz_03.md)
