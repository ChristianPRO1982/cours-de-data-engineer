# Distinguer tests de données et tests unitaires

**Objectif.** Relier un contrôle à sa preuve et interpréter un échec.

Un **test de données** vérifie une règle sur une relation disponible. Sa requête renvoie les lignes qui violent la règle. Zéro ligne signifie que le test passe sur les données observées. `not_null` vérifie la présence, `unique` l’unicité, `accepted_values` une liste de valeurs et `relationships` une référence à une autre relation.

Un test **générique** s’applique à plusieurs ressources. Un test générique personnalisé peut par exemple repérer les chaînes vides après `trim`, tandis que `not_null` traite les valeurs absentes. Un test **singulier** décrit une règle particulière. Le fragment ci-dessous repère les montants absents ou négatifs.

```sql
select order_id, amount
from {{ ref('stg_orders') }}
where amount < 0 or amount is null
```

| Situation | Lignes en défaut | Conclusion |
| --- | --- | --- |
| Trois commandes initiales | Aucune | La règle est respectée |
| Montant de 101 remplacé par −12,50 € | `101`, −12,50 € | Une anomalie de données viole la règle |

Un **test unitaire** compare une transformation à un résultat attendu sur une entrée fictive. Pour l’entrée `' PAID '`, la sortie attendue est `paid`. Si la transformation se limite à `trim`, la sortie devient `PAID` et le test échoue même avec des données d’entrée valides. Un test de données sur le résultat construit et un test unitaire couvrent ainsi deux types de défauts. [Tests de données dbt](https://docs.getdbt.com/docs/build/data-tests) · [Tests unitaires dbt](https://docs.getdbt.com/docs/build/unit-tests)

[Lire les dépendances entre modèles](05_dependances.md) **⇐** [PLAN](00_plan.md) **⇒** [Documentation et traçabilité des modèles](07_documentation.md)

[Faire le quiz](../../../quiz/integration/dbt/06_tests_quiz_01.md)
