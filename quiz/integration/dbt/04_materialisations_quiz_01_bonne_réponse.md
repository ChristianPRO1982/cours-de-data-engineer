# Corrigé · Où s’effectue le calcul ?

[Lire le cours](../../../cours/integration/dbt/04_materialisations.md)

**Bonne réponse** · A

- **A. Juste.** Une table calcule le résultat lors de sa reconstruction et le stocke pour les lectures. La matérialisation table exécute le calcul complet à la construction et met la table obtenue à disposition.
- **B. Fausse.** Un modèle incrémental retraite l’ensemble des lignes lors de chaque actualisation ordinaire. Après la première construction, le comportement incrémental décrit dans le cours traite un sous-ensemble selon sa logique et sa stratégie.
- **C. Fausse.** Une vue calcule le résultat lors de sa création et le stocke pour les lectures. Dans le tableau du cours, une vue ordinaire exécute la requête lors de la lecture.
- **D. Fausse.** Un modèle ephemeral calcule le résultat une fois et le stocke pour tous les lecteurs. Le SQL d’un modèle ephemeral est intégré à celui des modèles qui le référencent.

[Question suivante](04_materialisations_quiz_02.md)
