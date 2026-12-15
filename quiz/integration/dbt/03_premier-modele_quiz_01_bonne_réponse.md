# Corrigé · Des statuts bruts aux statuts normalisés

[Lire le cours](../../../cours/integration/dbt/03_premier-modele.md)

**Bonne réponse** · D

- **A. Fausse.** La sortie contient deux lignes, une pour paid et une pour pending. Une projection applique l’expression à chaque ligne. Un agrégat par statut produirait une ligne par statut.
- **B. Fausse.** 101 conserve les espaces autour de paid, 103 a le statut paid et 102 a le statut pending. Ce résultat correspond à lower seul. trim enlève les espaces de la valeur de 101.
- **C. Fausse.** 101 et 103 ont le statut PAID, et 102 a le statut pending. Ce résultat correspond à trim seul. lower transforme aussi PAID en paid.
- **D. Juste.** 101 et 103 ont le statut paid, et 102 a le statut pending. trim retire les espaces aux extrémités, puis lower passe les lettres en minuscules. La projection conserve les trois lignes.

[Question suivante](03_premier-modele_quiz_02.md)
