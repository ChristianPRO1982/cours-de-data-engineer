# Corrigé · Une table brute change de schéma

[Lire le cours](../../../cours/integration/dbt/02_sources.md)

**Bonne réponse** · A

- **A. Juste.** Remplacer le schéma raw par landing et conserver les noms déclarés incoming et orders. Le champ schema situe la table, tandis que les arguments de source() utilisent les noms déclarés.
- **B. Fausse.** Remplacer le nom déclaré incoming par landing et conserver le schéma raw. Le premier argument recherche le nom déclaré incoming. Le champ schema resterait en outre fixé sur l’ancien emplacement.
- **C. Fausse.** Remplacer le nom déclaré orders par landing et conserver le schéma raw. Le deuxième argument recherche le nom de table déclaré orders. Le déplacement concerne ici le schéma.
- **D. Fausse.** Conserver la déclaration actuelle et choisir landing comme schéma d’écriture de la cible. Le schéma d’écriture des modèles et le schéma explicite de la source ont des rôles distincts. La déclaration désignerait encore raw.

[Lire la suite du cours](../../../cours/integration/dbt/03_premier-modele.md)
