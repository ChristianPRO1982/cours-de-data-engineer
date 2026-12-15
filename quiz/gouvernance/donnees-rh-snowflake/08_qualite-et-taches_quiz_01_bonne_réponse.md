# Corrigé · Un contrôle bloquant avant la publication

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/08_qualite-et-taches.md)

**Bonne réponse** · A

- **A. Juste.** La version précédente, avec 8 heures pour E01. La publication attend un contrôle réussi. L’échec laisse visible la version précédemment publiée.
- **B. Fausse.** La version candidate, avec −8 heures pour E01. La version candidate contient l’écart, mais elle ne franchit pas la dépendance sur succès.
- **C. Fausse.** Une version corrigée, avec zéro heure pour E01. Le contrôle signale l’écart et bloque la publication. Le scénario ne prévoit pas de correction automatique à zéro.
- **D. Fausse.** Une version partielle, sans le service S01 de E01. Le contrôle bloque la publication du lot candidat. Le scénario ne décrit aucune publication partielle.

[Question suivante](08_qualite-et-taches_quiz_02.md)
