# Corrigé · De l’ingestion à la publication

[Lire le cours](../../../cours/integration/dbt/00_plan.md)

**Bonne réponse** · A

- **A. Juste.** Déclarer la table chargée comme source, normaliser ses statuts dans un modèle, agréger le modèle et tester les données préparées. Après le chargement, la déclaration relie l’entrée au projet, les modèles décrivent les transformations et les tests vérifient les règles de qualité.
- **B. Fausse.** Déclarer la table chargée comme source, agréger ses statuts bruts, puis normaliser les libellés de sortie et tester les données préparées. Le décompte doit grouper les statuts déjà normalisés. En groupant d’abord « PAID » et « paid » séparément, on obtient deux groupes que le renommage seul laisse distincts.
- **C. Fausse.** Déclarer la table chargée comme source, normaliser ses statuts par un test de données, agréger la source et documenter le résultat. Un test de données signale les violations d’une règle. Le modèle de préparation porte la normalisation à utiliser dans l’agrégat.
- **D. Fausse.** Déclarer la table comme source pour lancer son chargement, normaliser ses statuts dans un modèle, agréger le modèle et tester les données préparées. Dans ce parcours ELT, le chargement précède les transformations. Une déclaration de source référence la relation produite par l’ingestion.

[Question suivante](00_plan_quiz_02.md)
