# Interpréter un essai d’accès

[Lire le cours](../../../cours/integration/snowflake-airflow/03_roles-et-authentification.md)

Le service d’ingestion s’authentifie avec sa paire de clés. Le chargement dans RAW réussit et la lecture d’un schéma privé est refusée. Quelles conclusions sont étayées par cet essai ?

Plusieurs propositions sont justes.

- **A.** [Le service est propriétaire des tables RAW qu’il charge.](03_roles-et-authentification_quiz_01_mauvaise_réponse.md)
- **B.** [Le refus de lecture invalide l’authentification par clé du service.](03_roles-et-authentification_quiz_01_mauvaise_réponse.md)
- **C.** [Le service dispose des droits nécessaires au chargement testé.](03_roles-et-authentification_quiz_01_bonne_réponse.md)
- **D.** [L’identité du service a été reconnue par Snowflake.](03_roles-et-authentification_quiz_01_bonne_réponse.md)
