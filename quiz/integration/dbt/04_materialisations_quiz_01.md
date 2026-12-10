# Où s’effectue le calcul ?

[Lire le cours](../../../cours/integration/dbt/04_materialisations.md)

Un résultat SQL est lu souvent, et l’équipe accepte de le reconstruire entièrement lors de chaque actualisation. Elle veut mettre à disposition une relation stockée que les lecteurs pourront interroger sans recalculer la transformation à chaque lecture. Quelle description correspond au besoin dans le tableau du cours ?

Une seule proposition est juste.

- **A.** [Une table calcule le résultat lors de sa reconstruction et le stocke pour les lectures.](04_materialisations_quiz_01_bonne_réponse.md)
- **B.** [Un modèle incrémental retraite l’ensemble des lignes lors de chaque actualisation ordinaire.](04_materialisations_quiz_01_mauvaise_réponse.md)
- **C.** [Une vue calcule le résultat lors de sa création et le stocke pour les lectures.](04_materialisations_quiz_01_mauvaise_réponse.md)
- **D.** [Un modèle ephemeral calcule le résultat une fois et le stocke pour tous les lecteurs.](04_materialisations_quiz_01_mauvaise_réponse.md)
