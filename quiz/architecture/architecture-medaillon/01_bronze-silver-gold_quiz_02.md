# Deux montants pour la même commande

[Lire le cours](../../../cours/architecture/architecture-medaillon/01_bronze-silver-gold.md)

Bronze contient deux réceptions de B04 pour le même jour. La première indique 30 € et la seconde 45 €. La source peut retransmettre un envoi ou corriger un montant. L’ordre de réception est connu et la règle de priorité des corrections reste à définir. Quelle décision l’équipe peut-elle prendre à ce stade ?

Une seule proposition est juste.

- **A.** [Conserver les deux réceptions et publier en Silver deux commandes pour un montant total de 75 €.](01_bronze-silver-gold_quiz_02_mauvaise_réponse.md)
- **B.** [Conserver les deux réceptions et retenir en Silver les 30 € de la ligne arrivée en premier.](01_bronze-silver-gold_quiz_02_mauvaise_réponse.md)
- **C.** [Conserver les deux réceptions et retenir en Silver les 45 € de la ligne arrivée en dernier.](01_bronze-silver-gold_quiz_02_mauvaise_réponse.md)
- **D.** [Conserver les deux réceptions et clarifier la règle de correction avant de retenir un montant en Silver.](01_bronze-silver-gold_quiz_02_bonne_réponse.md)
