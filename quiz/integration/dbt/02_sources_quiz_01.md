# Une table brute change de schéma

[Lire le cours](../../../cours/integration/dbt/02_sources.md)

La table orders, alimentée par l’ingestion, se trouve désormais dans landing au lieu de raw. Le modèle doit continuer à appeler source('incoming', 'orders'). Quelle modification suffit dans la déclaration dbt ?

Une seule proposition est juste.

- **A.** [Remplacer le schéma raw par landing et conserver les noms déclarés incoming et orders.](02_sources_quiz_01_bonne_réponse.md)
- **B.** [Remplacer le nom déclaré incoming par landing et conserver le schéma raw.](02_sources_quiz_01_mauvaise_réponse.md)
- **C.** [Remplacer le nom déclaré orders par landing et conserver le schéma raw.](02_sources_quiz_01_mauvaise_réponse.md)
- **D.** [Conserver la déclaration actuelle et choisir landing comme schéma d’écriture de la cible.](02_sources_quiz_01_mauvaise_réponse.md)
