# Corrigé · Choisir le contenu d’un seed

[Lire le cours](../../../cours/integration/dbt/09_seeds.md)

**Bonne réponse** · B

- **A. Fausse.** Un CSV auquel on ajoute chaque jour toutes les nouvelles commandes de la boutique. Le volume et l’alimentation continue en font des données opérationnelles, même si le format est CSV.
- **B. Juste.** Un CSV qui associe les quelques codes de statut stables à leurs libellés métier. Le seed convient à une petite nomenclature stable que l’équipe souhaite relire et versionner avec le code.
- **C. Fausse.** Un CSV qui stocke une ligne par changement de statut observé pour chaque commande. Ce fichier représente un historique opérationnel. Dans ce cours, le snapshot conserve les versions observées.
- **D. Fausse.** Un CSV qui remplace son état chaque heure pour suivre les statuts courants de toutes les commandes. Il s’agit d’un flux opérationnel régulièrement actualisé. Le cours lui associe un mécanisme d’ingestion.

[Question suivante](09_seeds_quiz_02.md)
