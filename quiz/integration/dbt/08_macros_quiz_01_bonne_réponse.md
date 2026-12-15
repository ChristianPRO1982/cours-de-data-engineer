# Corrigé · Du Jinja au résultat

[Lire le cours](../../../cours/integration/dbt/08_macros.md)

**Bonne réponse** · A

- **A. Juste.** dbt produit l’expression SQL à la compilation, puis la base calcule paid en exécutant le SQL sur la ligne. La macro génère le SQL. trim et lower s’appliquent aux données lors de l’exécution par la base.
- **B. Fausse.** La base développe l’appel Jinja en expression SQL, puis dbt calcule paid à partir de la ligne. dbt résout le Jinja. La base reçoit le SQL et évalue l’expression.
- **C. Fausse.** dbt remplace la référence à la colonne par le texte littéral status, puis la base normalise ce texte pour chaque ligne. L’argument sert à produire la référence SQL status. Le fragment fourni transmet à la base une expression qui lit la colonne.
- **D. Fausse.** dbt calcule paid pendant la compilation, puis la base lit cette valeur déjà calculée dans le SQL. À la compilation, le SQL contient l’expression et la référence à la colonne. La valeur de cette ligne est calculée lors de son exécution.

[Lire la suite du cours](../../../cours/integration/dbt/09_seeds.md)
