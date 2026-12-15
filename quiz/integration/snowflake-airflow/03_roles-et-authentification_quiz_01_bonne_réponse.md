# Corrigé · Interpréter un essai d’accès

[Lire le cours](../../../cours/integration/snowflake-airflow/03_roles-et-authentification.md)

**Bonnes réponses** · C, D

- **A. Fausse.** Le service est propriétaire des tables RAW qu’il charge. Le chargement demande des privilèges d’usage et d’écriture. La propriété relève de l’administration de l’objet.
- **B. Fausse.** Le refus de lecture invalide l’authentification par clé du service. Ce refus porte sur l’autorisation d’une opération, après la connexion réussie.
- **C. Juste.** Le service dispose des droits nécessaires au chargement testé. L’autorisation s’observe par opération. Ici, le chargement prévu dans RAW a réussi.
- **D. Juste.** L’identité du service a été reconnue par Snowflake. L’ouverture de session réussie établit que l’authentification a abouti.

[Question suivante](03_roles-et-authentification_quiz_02.md)
