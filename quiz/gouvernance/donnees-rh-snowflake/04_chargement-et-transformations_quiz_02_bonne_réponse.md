# Corrigé · La portée d’un rejeu

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/04_chargement-et-transformations.md)

**Bonne réponse** · C

- **A. Fausse.** Les salariés expirés resteront exclus après un import intégral des fichiers d’origine. La comparaison a lieu avant la purge. Éviter la réintroduction suppose d’appliquer la règle de conservation lors d’un nouvel import.
- **B. Fausse.** Les valeurs de tous les champs sont identiques ligne par ligne après le rejeu. Les compteurs mesurent des volumes et un total d’heures. Une comparaison champ par champ demanderait un relevé plus détaillé.
- **C. Juste.** Les compteurs observés restent stables pour le rejeu de ce fichier. Les mesures avant et après sont identiques dans le scénario. La conclusion porte sur le fichier rejoué et les compteurs relevés.
- **D. Fausse.** Les compteurs resteront stables pour tout nouvel export des mêmes sources. Un nouvel export peut contenir des changements ou des doublons. Son traitement appelle une règle distincte.

[Lire la suite du cours](../../../cours/gouvernance/donnees-rh-snowflake/05_catalogue-et-tags.md)
