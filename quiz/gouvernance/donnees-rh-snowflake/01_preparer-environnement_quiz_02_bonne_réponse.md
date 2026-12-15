# Corrigé · Le calcul et les droits de lecture

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/01_preparer-environnement.md)

**Bonne réponse** · C

- **A. Fausse.** Elle découle de l’utilisation du même warehouse que le rôle Ingestion. Partager une capacité de calcul ne transmet aucun droit de lecture sur RAW.
- **B. Fausse.** Elle dépend des privilèges d’écriture du rôle Ingestion sur RAW. Le privilège d’écriture appartient au rôle Ingestion. Pour établir la lecture par Analyse, il faut examiner les droits de ce dernier.
- **C. Juste.** Elle dépend des privilèges du rôle Analyse sur les objets concernés. Le warehouse fournit le calcul. Les privilèges des rôles déterminent les actions autorisées sur les objets.
- **D. Fausse.** Elle découle du droit de lecture sur la dimension issue de RAW. L’autorisation porte sur l’objet publié. Sa provenance ne confère pas d’accès aux objets sources.

[Lire la suite du cours](../../../cours/gouvernance/donnees-rh-snowflake/02_veille-reglementaire.md)
