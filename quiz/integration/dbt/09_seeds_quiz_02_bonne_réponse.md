# Corrigé · Lire une jointure vers un référentiel

[Lire le cours](../../../cours/integration/dbt/09_seeds.md)

**Bonne réponse** · C

- **A. Fausse.** Cinq lignes, dont deux pour 101, deux pour 103 et une pour 102 avec le libellé « Payée ». Le décompte est correct, mais la jointure associe le libellé par égalité des codes. Le code pending est absent du référentiel.
- **B. Fausse.** Trois lignes, dont une par commande, avec un libellé NULL pour 102. Le résultat décrit suppose une seule correspondance pour paid. Les deux lignes du référentiel multiplient les correspondances.
- **C. Juste.** Cinq lignes, dont deux pour 101, deux pour 103 et une pour 102 avec un libellé NULL. Chaque commande paid correspond à deux lignes. La jointure gauche conserve aussi la commande pending sans correspondance.
- **D. Fausse.** Quatre lignes, dont deux pour 101 et deux pour 103, et aucune pour 102. Ce décompte correspond à une jointure interne. Une jointure gauche conserve la ligne 102.

[Lire la suite du cours](../../../cours/integration/dbt/10_snapshots.md)
