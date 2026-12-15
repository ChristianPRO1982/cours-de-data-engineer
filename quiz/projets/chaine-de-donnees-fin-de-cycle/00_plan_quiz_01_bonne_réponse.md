# Corrigé · De l’état source à l’historique

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/00_plan.md)

**Bonne réponse** · B

- **A. Fausse.** Charger le lot 1, puis prendre le premier snapshot avant de copier la base opérationnelle. Le snapshot lit la copie de travail. Celle-ci doit recevoir A avant le premier passage.
- **B. Juste.** Charger et publier le lot 1, puis charger et publier le lot 2. Le snapshot observe A lors de la première publication et B lors de la seconde.
- **C. Fausse.** Charger les deux lots, puis publier deux fois la copie de travail. Après les deux chargements, la copie de travail reflète B. Deux passages sur cet état ne font pas réapparaître A.
- **D. Fausse.** Charger et copier le lot 1, puis charger et copier le lot 2 avant le premier snapshot. La seconde copie remplace l’état de travail avant que le snapshot puisse observer A.

[Question suivante](00_plan_quiz_02.md)
