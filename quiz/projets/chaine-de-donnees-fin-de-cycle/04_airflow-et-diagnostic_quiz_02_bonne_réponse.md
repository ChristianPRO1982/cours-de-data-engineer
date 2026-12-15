# Corrigé · De la relance à la preuve de reprise

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/04_airflow-et-diagnostic.md)

**Bonne réponse** · D

- **A. Fausse.** Le rejeu est en `running` et `.ready` est présent. Le DAG est encore en cours et le dépôt indique que le lot est prêt. Ce relevé ne confirme aucune des deux conditions de fin.
- **B. Fausse.** Le rejeu est en `success` et seul `.ready` est présent. Ce relevé montre la réussite du DAG. Dans le dépôt, le marqueur indique encore que le lot est prêt à être traité.
- **C. Fausse.** La première tentative est en `failed` et `.done` est présent. Le marqueur est celui attendu à la fin. L’état de la première tentative ne renseigne pas sur le résultat du rejeu.
- **D. Juste.** Le rejeu est en `success` et `.done` est présent. L’état Airflow rend compte de l’exécution. Le marqueur confirme la publication de l’état du lot dans le dépôt.

[Lire la suite du cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/05_acces-et-gouvernance.md)
