# Corrigé · Donner accès à la lecture des résultats

[Lire le cours](../../../cours/integration/snowflake-airflow/03_roles-et-authentification.md)

**Bonne réponse** · A

- **A. Juste.** Accorder la lecture des objets publiés et l’usage des conteneurs nécessaires. Le calcul, les conteneurs et les objets de données ont leurs propres privilèges. Le rôle Analyse a besoin des droits correspondants au périmètre publié.
- **B. Fausse.** Accorder au rôle Analyse l’usage d’un second warehouse pour MARTS. L’accès à du calcul supplémentaire ne confère pas d’accès aux objets et à leurs conteneurs.
- **C. Fausse.** Transférer au rôle Analyse la propriété des objets publiés. La propriété apporte des responsabilités d’administration. La lecture relève d’un privilège d’usage courant.
- **D. Fausse.** Faire hériter au rôle Analyse les droits du service d’ingestion. Le service d’ingestion travaille dans RAW. Le rôle Analyse doit accéder aux résultats publiés dans MARTS.

[Lire la suite du cours](../../../cours/integration/snowflake-airflow/04_raw-stage-et-copy.md)
