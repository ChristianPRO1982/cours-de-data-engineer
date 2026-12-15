# Corrigé · De la présence des lignes à leur identité

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/06_sauvegarde-et-restauration.md)

**Bonnes réponses** · A, C

- **A. Juste.** Comparer les clés, adresses et bornes de validité des versions client avec la référence. Ces champs permettent de vérifier les anciennes et les nouvelles versions, au-delà de leur nombre.
- **B. Fausse.** Contrôler que le rôle analyste accède bien aux tables publiées. Ce contrôle porte sur les droits avant remise en service. Il ne vérifie pas les ventes, leurs liens ou les versions.
- **C. Juste.** Comparer V101 et V102 et leurs clés de dimension avec la référence. Les identifiants vérifient quelles ventes ont été retrouvées. Les clés vérifient leurs rattachements.
- **D. Fausse.** Recompter les ventes et les versions après une seconde restauration. Le décompte peut confirmer la reproductibilité des volumes. Il ne vérifie ni l’identité des lignes ni leurs valeurs.

[Lire la suite du cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/07_sla-et-soutenance.md)
