# Observer un changement de statut

[Lire le cours](../../../cours/integration/dbt/10_snapshots.md)

Un snapshot utilise la stratégie timestamp. Il voit 102 à 10 h avec pending et updated_at = 10 h, puis à 12 h avec paid et updated_at = 12 h. Entre les deux passages, la source a aussi affiché processing, puis l’a remplacé par paid. Quelles versions de la commande le snapshot peut-il enregistrer à partir de ces observations ?

Une seule proposition est juste.

- **A.** [La version paid seule, car l’état courant remplace l’état précédent dans le snapshot.](10_snapshots_quiz_02_mauvaise_réponse.md)
- **B.** [Les versions pending, processing et paid.](10_snapshots_quiz_02_mauvaise_réponse.md)
- **C.** [La version pending seule, car la clé 102 reste identique entre les observations.](10_snapshots_quiz_02_mauvaise_réponse.md)
- **D.** [Les versions pending et paid.](10_snapshots_quiz_02_bonne_réponse.md)
