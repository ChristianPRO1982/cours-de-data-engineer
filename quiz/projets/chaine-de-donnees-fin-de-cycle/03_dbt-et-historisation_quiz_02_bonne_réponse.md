# Corrigé · Une vente reçue en retard

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/03_dbt-et-historisation.md)

**Bonnes réponses** · A, D

- **A. Juste.** La vente reçoit la clé CL201. CL201 est courante au premier chargement. La règle utilise cet état pour attribuer la clé.
- **B. Fausse.** La vente reçoit la clé CL101 car elle est datée du 5 mars. Cette affectation utiliserait une jointure par date de vente. La chaîne choisit la version courante au chargement.
- **C. Fausse.** Le 9 mars donne la date effective du déménagement. Le relevé date l’observation par dbt. Une date effective demanderait une information supplémentaire de la source.
- **D. Juste.** Le 9 mars indique quand la nouvelle adresse a été observée. Le début de validité retrace le passage du snapshot. La date effective dépend de la source.

[Lire la suite du cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/04_airflow-et-diagnostic.md)
