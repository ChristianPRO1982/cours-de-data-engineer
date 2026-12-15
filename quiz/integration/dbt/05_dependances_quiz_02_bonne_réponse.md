# Corrigé · Compter par statut

[Lire le cours](../../../cours/integration/dbt/05_dependances.md)

**Bonne réponse** · C

- **A. Fausse.** Trois lignes, avec un compte de 1 pour chacune des commandes. Ce résultat correspondrait à un regroupement par identifiant de commande. Le SQL groupe seulement par statut.
- **B. Fausse.** Deux lignes, avec un compte de 1 pour chaque statut distinct. Le groupe contient un seul statut distinct, mais count(*) compte les lignes. Le groupe paid en contient deux.
- **C. Juste.** Deux lignes, avec un compte de 2 pour paid et de 1 pour pending. Le regroupement forme un groupe par statut et count(*) compte les lignes de chaque groupe.
- **D. Fausse.** Une ligne, avec un compte total de 3 tous statuts confondus. Ce serait un décompte global. group by status sépare paid de pending.

[Lire la suite du cours](../../../cours/integration/dbt/06_tests.md)
