# Du Jinja au résultat

[Lire le cours](../../../cours/integration/dbt/08_macros.md)

Dans un modèle, l’appel à la macro normalize_status avec l’argument 'status' produit le fragment SQL lower(trim(status)). Une ligne contient PAID entouré d’espaces. À quelle étape obtient-on l’expression SQL puis la valeur paid ?

Une seule proposition est juste.

- **A.** [dbt produit l’expression SQL à la compilation, puis la base calcule paid en exécutant le SQL sur la ligne.](08_macros_quiz_01_bonne_réponse.md)
- **B.** [La base développe l’appel Jinja en expression SQL, puis dbt calcule paid à partir de la ligne.](08_macros_quiz_01_mauvaise_réponse.md)
- **C.** [dbt remplace la référence à la colonne par le texte littéral status, puis la base normalise ce texte pour chaque ligne.](08_macros_quiz_01_mauvaise_réponse.md)
- **D.** [dbt calcule paid pendant la compilation, puis la base lit cette valeur déjà calculée dans le SQL.](08_macros_quiz_01_mauvaise_réponse.md)
