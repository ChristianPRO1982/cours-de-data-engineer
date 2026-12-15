# Corrigé · Donner la bonne portée à un résultat de CI

[Lire le cours](../../../cours/integration/dbt/11_ci-cd.md)

**Bonne réponse** · C

- **A. Fausse.** Le contrôle de montant passera sur toutes les lignes de production pour cette version. Les lignes de production peuvent contenir des cas différents ou absents de l’échantillon.
- **B. Fausse.** La version proposée a été déployée puisque le contrôle de montant a réussi. La réussite du contrôle relève de la validation. Le déploiement met à disposition la version validée dans l’environnement prévu.
- **C. Juste.** Le contrôle de montant passe pour cette version du code sur l’échantillon utilisé. Le journal relie le résultat du test à la version et au jeu de validation sur lequel le contrôle s’est exécuté.
- **D. Fausse.** Le statut des trois commandes respecte aussi les valeurs attendues puisque le contrôle de montant a réussi. Le test observé porte sur les montants négatifs. Une règle de statut demande un contrôle dédié.

[Retour au plan du cours](../../../cours/integration/dbt/00_plan.md)
