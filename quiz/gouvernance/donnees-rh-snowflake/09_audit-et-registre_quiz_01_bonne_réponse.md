# Corrigé · Les preuves d’une consultation

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/09_audit-et-registre.md)

**Bonnes réponses** · A, D

- **A. Juste.** La dimension salarié est un objet consulté par Q17. L’historique des accès relie la requête à l’objet consulté.
- **B. Fausse.** Q17 est la seule lecture de la dimension sur toute la journée. Les deux lignes renseignent sur Q17. Pour conclure sur la journée entière, il faut disposer des traces pertinentes sur cette fenêtre et tenir compte du délai de remontée.
- **C. Fausse.** Le courriel de E02 a été renvoyé masqué par Q17. Les journaux donnés décrivent l’opération et l’objet. Les valeurs visibles demandent un résultat de lecture interprété avec la politique en vigueur.
- **D. Juste.** Q17 a été exécutée à 09 h 15 sous le rôle Analyse. Le journal de requêtes fournit l’heure et le rôle de session.

[Question suivante](09_audit-et-registre_quiz_02.md)
