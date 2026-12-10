# Du rejeu aux indicateurs

[Lire le cours](../../../cours/integration/snowflake-airflow/00_plan.md)

Un pipeline conserve six lignes sources. Après transformation, il expose trois commandes valides. Une seconde copie du même fichier de février ajoute zéro ligne. Quelles interprétations expliquent ces résultats ?

Plusieurs propositions sont justes.

- **A.** [Le passage de six lignes à trois commandes s’explique par la suspension du warehouse.](00_plan_quiz_02_mauvaise_réponse.md)
- **B.** [Le compteur de copie renseigne sur le rejeu du fichier dans les conditions observées.](00_plan_quiz_02_bonne_réponse.md)
- **C.** [Le compteur de copie renseigne sur la validité métier de toutes les lignes de février.](00_plan_quiz_02_mauvaise_réponse.md)
- **D.** [Le passage de six lignes à trois commandes s’explique par les décisions de transformation.](00_plan_quiz_02_bonne_réponse.md)
