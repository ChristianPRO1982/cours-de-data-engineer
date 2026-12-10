# La portée d’un rejeu

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/04_chargement-et-transformations.md)

Avant purge, le premier chargement et le rejeu du même fichier donnent chacun 3 salariés et 3 services dans RAW, 3 lignes d’activité mensuelle et 21 heures publiées. Qu’établit ce relevé ?

Une seule proposition est juste.

- **A.** [Les salariés expirés resteront exclus après un import intégral des fichiers d’origine.](04_chargement-et-transformations_quiz_02_mauvaise_réponse.md)
- **B.** [Les valeurs de tous les champs sont identiques ligne par ligne après le rejeu.](04_chargement-et-transformations_quiz_02_mauvaise_réponse.md)
- **C.** [Les compteurs observés restent stables pour le rejeu de ce fichier.](04_chargement-et-transformations_quiz_02_bonne_réponse.md)
- **D.** [Les compteurs resteront stables pour tout nouvel export des mêmes sources.](04_chargement-et-transformations_quiz_02_mauvaise_réponse.md)
