# De l’état source à l’historique

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/00_plan.md)

Le lot 1 contient l’adresse A de C01. Le lot 2 remplace A par B dans une base opérationnelle qui conserve uniquement l’état courant. La copie de travail reflète cet état, et le snapshot dbt conserve les versions qu’il observe. Quelle séquence permet de retrouver les deux adresses dans l’entrepôt ?

Une seule proposition est juste.

- **A.** [Charger le lot 1, puis prendre le premier snapshot avant de copier la base opérationnelle.](00_plan_quiz_01_mauvaise_réponse.md)
- **B.** [Charger et publier le lot 1, puis charger et publier le lot 2.](00_plan_quiz_01_bonne_réponse.md)
- **C.** [Charger les deux lots, puis publier deux fois la copie de travail.](00_plan_quiz_01_mauvaise_réponse.md)
- **D.** [Charger et copier le lot 1, puis charger et copier le lot 2 avant le premier snapshot.](00_plan_quiz_01_mauvaise_réponse.md)
