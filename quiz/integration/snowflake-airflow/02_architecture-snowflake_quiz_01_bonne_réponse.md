# Corrigé · Effet de la suspension du calcul

[Lire le cours](../../../cours/integration/snowflake-airflow/02_architecture-snowflake.md)

**Bonne réponse** · C

- **A. Fausse.** Les données deviennent lisibles par tout rôle pouvant utiliser un autre warehouse actif. Le droit d’utiliser le calcul ne donne pas les privilèges de lecture sur la table.
- **B. Fausse.** Les données doivent être rechargées avant de pouvoir être interrogées depuis un autre warehouse. La suspension porte sur le calcul. La table et ses données persistent.
- **C. Juste.** Les données persistent, et l’analyste peut les interroger avec un warehouse actif qu’il est autorisé à utiliser. Le stockage est distinct du calcul. Les privilèges sur les données et sur le warehouse restent nécessaires.
- **D. Fausse.** Les données persistent, mais seul le warehouse utilisé pour les publier peut les interroger. Le warehouse fournit le calcul à une session. Les données stockées peuvent être interrogées depuis un autre warehouse autorisé.

[Question suivante](02_architecture-snowflake_quiz_02.md)
