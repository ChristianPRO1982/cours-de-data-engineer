# Corrigé · Retrouver une ligne rejetée

[Lire le cours](../../../cours/integration/snowflake-airflow/04_raw-stage-et-copy.md)

**Bonne réponse** · C

- **A. Fausse.** Le nom du fichier source et le nombre total de lignes copiées. Le compteur décrit le fichier chargé. Il ne repère aucune ligne en particulier.
- **B. Fausse.** Le nom du format de lecture et l’instant du scan. Ces informations décrivent la lecture. Plusieurs lignes peuvent partager le format et l’instant du scan.
- **C. Juste.** Le nom du fichier source et le numéro de ligne dans ce fichier. Le nom désigne le fichier. Le numéro identifie l’emplacement de l’enregistrement dans ce fichier.
- **D. Fausse.** Le numéro de ligne source et le nom de la table RAW cible. Les deux fichiers alimentent la même table et peuvent avoir le même numéro de ligne.

[Lire la suite du cours](../../../cours/integration/snowflake-airflow/05_ingestion-python-et-rejeu.md)
