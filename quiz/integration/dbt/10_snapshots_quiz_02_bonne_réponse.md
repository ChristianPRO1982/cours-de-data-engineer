# Corrigé · Observer un changement de statut

[Lire le cours](../../../cours/integration/dbt/10_snapshots.md)

**Bonne réponse** · D

- **A. Fausse.** La version paid seule, car l’état courant remplace l’état précédent dans le snapshot. La source présente l’état courant. Le snapshot garde la version pending observée auparavant et enregistre la nouvelle version.
- **B. Fausse.** Les versions pending, processing et paid. L’horodatage avancé signale un changement de l’état observé. Il ne révèle pas le statut intermédiaire, qui a disparu de la source.
- **C. Fausse.** La version pending seule, car la clé 102 reste identique entre les observations. La clé stable permet de rattacher les versions à la même commande. Pour cette stratégie, l’avancement de updated_at déclenche la nouvelle version.
- **D. Juste.** Les versions pending et paid. Le snapshot voit ces deux états, et updated_at a avancé pour la même clé lors de la seconde observation.

[Lire la suite du cours](../../../cours/integration/dbt/11_ci-cd.md)
