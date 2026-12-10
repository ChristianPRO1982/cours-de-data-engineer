# Les copies encore récupérables

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/07_conservation-et-purge.md)

Après la purge, E03 est absent des tables courantes. La fenêtre Time Travel couvre encore l’état antérieur et un export réalisé avant la purge est conservé. Quelles conclusions peut-on tirer ?

Plusieurs propositions sont justes.

- **A.** [Il faut examiner séparément l’export et son cycle de conservation.](07_conservation-et-purge_quiz_02_bonne_réponse.md)
- **B.** [L’expiration de la fenêtre Time Travel fixe aussi la date d’expiration de l’export.](07_conservation-et-purge_quiz_02_mauvaise_réponse.md)
- **C.** [Un rôle habilité peut encore retrouver l’état antérieur dans Time Travel.](07_conservation-et-purge_quiz_02_bonne_réponse.md)
- **D.** [L’absence d’E03 dans les tables courantes suffit à écarter sa récupération.](07_conservation-et-purge_quiz_02_mauvaise_réponse.md)
