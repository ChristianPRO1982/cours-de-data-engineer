# Corrigé · Calculer une moyenne par commande

[Lire le cours](../../../cours/integration/snowflake-airflow/09_analyse-metier-sql.md)

**Bonne réponse** · D

- **A. Fausse.** Diviser le montant de janvier de 40 € par les trois commandes, soit 13,33 €. Le numérateur ne couvre que janvier et le dénominateur couvre les deux mois. Le périmètre doit être commun.
- **B. Fausse.** Diviser le total de 70 € par les deux mois, soit 35 €. Le dénominateur compte les mois. Le résultat est un montant total moyen par mois.
- **C. Fausse.** Faire la moyenne des montants moyens de 20 € et 30 €, soit 25 €. Ce calcul pondère les deux mois de la même façon, bien que leurs nombres de commandes diffèrent.
- **D. Juste.** Diviser le total de 70 € par les trois commandes, soit 23,33 €. Le numérateur et le dénominateur portent sur les mêmes commandes. Chaque commande a le même poids.

[Question suivante](09_analyse-metier-sql_quiz_02.md)
