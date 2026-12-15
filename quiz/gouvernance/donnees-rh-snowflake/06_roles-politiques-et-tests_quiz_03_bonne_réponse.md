# Corrigé · Les contrôles après remplacement de la dimension

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/06_roles-politiques-et-tests.md)

**Bonnes réponses** · B, D

- **A. Fausse.** Comparer les noms des colonnes avant et après le remplacement. La structure peut rester identique alors que les politiques attachées ou les privilèges diffèrent.
- **B. Juste.** Rejouer la matrice des rôles pour vérifier les lignes et les valeurs visibles. Les lectures de test montrent les effets du filtrage et du masquage après la reconstruction.
- **C. Fausse.** Comparer le nombre total de salariés avant et après le remplacement. Le compteur renseigne sur les données présentes. Les résultats par rôle peuvent changer même si le total reste stable.
- **D. Juste.** Vérifier les privilèges du nouvel objet pour les rôles du scénario. Le remplacement impose de contrôler les droits sur le nouvel objet.

[Lire la suite du cours](../../../cours/gouvernance/donnees-rh-snowflake/07_conservation-et-purge.md)
