# Corrigé · Bloquer un lot sans commande valide

[Lire le cours](../../../cours/integration/snowflake-airflow/08_marts-et-qualite.md)

**Bonne réponse** · B

- **A. Fausse.** Deux commandes pour 40 €, puisque le contrôle retire le lot de février du résultat publié. Ce résultat supposerait une publication partielle. L’échec du contrôle bloque la publication du passage.
- **B. Juste.** Trois commandes pour 70 €, puisque le contrôle bloque la publication des données candidates. Le contrôle s’applique à la préparation. L’état publié précédent reste disponible.
- **C. Fausse.** Zéro commande pour 0 €, puisque le résultat publié doit refléter un lot de février vide. L’absence de commande valide concerne le lot candidat. Le résultat déjà publié peut continuer à servir.
- **D. Fausse.** Trois commandes pour 40 €, puisque février reste publié avec un montant ramené à zéro. Le contrôle n’effectue aucune réécriture du montant publié. Il empêche la mise en ligne du résultat candidat.

[Question suivante](08_marts-et-qualite_quiz_02.md)
