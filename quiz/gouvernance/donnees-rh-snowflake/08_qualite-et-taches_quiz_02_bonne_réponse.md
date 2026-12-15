# Corrigé · Le relevé d’un échec

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/08_qualite-et-taches.md)

**Bonne réponse** · A

- **A. Juste.** Le journal caractérise l’écart et l’historique situe l’arrêt avant la publication. Le compteur décrit l’écart à la règle. L’état des tâches montre jusqu’où le traitement est allé.
- **B. Fausse.** Les deux traces confirment qu’une version partielle du lot a été publiée. La publication n’a pas démarré. Le compteur d’écarts renseigne sur le lot candidat, pas sur une version partielle.
- **C. Fausse.** Les deux traces confirment que la dernière version publiée a été corrigée. Les traces documentent l’échec du lot candidat. Une correction et une nouvelle publication demanderaient des événements supplémentaires.
- **D. Fausse.** Le journal situe l’arrêt et l’historique identifie la règle sur les heures. Les deux traces ont des rôles complémentaires. Le compteur est associé à la règle et l’historique documente la progression des tâches.

[Lire la suite du cours](../../../cours/gouvernance/donnees-rh-snowflake/09_audit-et-registre.md)
