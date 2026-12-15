# Corrigé · Détecter un risque de multiplication des lignes

[Lire le cours](../../../cours/integration/snowflake-airflow/08_marts-et-qualite.md)

**Bonne réponse** · D

- **A. Fausse.** Exiger au moins une commande valide dans le lot avant la publication. Ce contrôle détecte un lot vide selon le contrat. Il peut réussir malgré une clé dupliquée dans la dimension.
- **B. Fausse.** Exiger que la commande soit rattachée à un fichier source identifiable. La provenance permet de retrouver l’enregistrement. Elle ne limite pas le nombre de correspondances du code canal.
- **C. Fausse.** Exiger l’unicité de l’identifiant de commande dans le fait avant la jointure. Le fait contient déjà une seule ligne. La duplication vient des deux correspondances dans la dimension.
- **D. Juste.** Exiger l’unicité du code canal dans la dimension avant la jointure. L’égalité sur deux lignes du référentiel duplique le fait dans le résultat de jointure. L’unicité évite cette multiplication.

[Lire la suite du cours](../../../cours/integration/snowflake-airflow/09_analyse-metier-sql.md)
