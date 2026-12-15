# Corrigé · Lire une borne de validité

[Lire le cours](../../../cours/integration/dbt/10_snapshots.md)

**Bonne réponse** · C

- **A. Fausse.** La version pending seule. Cette interprétation inverse la convention des bornes. La fin de pending est exclue.
- **B. Fausse.** Les versions pending et paid. Une inclusion aux deux bornes créerait un chevauchement. La convention fournie exclut la fin de pending.
- **C. Juste.** La version paid seule. L’instant correspond au début inclus de paid et à la fin exclue de pending.
- **D. Fausse.** Aucune des deux versions. Cette lecture supposerait que le début de paid est exclu. Il est inclus, et la fin NULL indique ici la version active.

[Question suivante](10_snapshots_quiz_02.md)
