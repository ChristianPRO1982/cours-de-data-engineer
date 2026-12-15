# Corrigé · Le résultat pour deux rôles

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/06_roles-politiques-et-tests.md)

**Bonne réponse** · B

- **A. Fausse.** Les deux rôles reçoivent E02 avec le courriel masqué. Le masquage détermine la valeur du courriel si la ligne est visible. Le filtre de site retire E02 du résultat de Responsable NORTH.
- **B. Juste.** Responsable NORTH ne reçoit aucune ligne et Analyse reçoit E02 avec le courriel masqué. La politique de lignes écarte SOUTH pour Responsable NORTH. Pour Analyse, la ligne reste visible et la politique de masquage s’applique au courriel.
- **C. Fausse.** Responsable NORTH reçoit E02 avec le courriel masqué et Analyse ne reçoit aucune ligne. La ligne SOUTH est écartée pour Responsable NORTH et reste accessible sous Analyse.
- **D. Fausse.** Les deux rôles ne reçoivent aucune ligne pour E02. La restriction à NORTH concerne le responsable de site. Analyse garde les lignes de SOUTH.

[Question suivante](06_roles-politiques-et-tests_quiz_02.md)
