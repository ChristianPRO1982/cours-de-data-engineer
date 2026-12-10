# Le calcul et les droits de lecture

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/01_preparer-environnement.md)

Les rôles Ingestion et Analyse utilisent le même warehouse. Ingestion peut écrire dans RAW et Analyse peut lire une dimension publiée dans MARTS. Quelle conclusion peut-on tirer au sujet de la lecture de RAW par Analyse ?

Une seule proposition est juste.

- **A.** [Elle découle de l’utilisation du même warehouse que le rôle Ingestion.](01_preparer-environnement_quiz_02_mauvaise_réponse.md)
- **B.** [Elle dépend des privilèges d’écriture du rôle Ingestion sur RAW.](01_preparer-environnement_quiz_02_mauvaise_réponse.md)
- **C.** [Elle dépend des privilèges du rôle Analyse sur les objets concernés.](01_preparer-environnement_quiz_02_bonne_réponse.md)
- **D.** [Elle découle du droit de lecture sur la dimension issue de RAW.](01_preparer-environnement_quiz_02_mauvaise_réponse.md)
