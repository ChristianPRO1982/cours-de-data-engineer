# Corrigé · Rejouer un fichier déjà chargé

[Lire le cours](../../../cours/integration/snowflake-airflow/05_ingestion-python-et-rejeu.md)

**Bonne réponse** · C

- **A. Fausse.** Quatre lignes de janvier et zéro de février, avec les deux versions de 101. Le scénario ignore une nouvelle copie. Les lignes issues du premier chargement de février restent présentes.
- **B. Fausse.** Quatre lignes de janvier et quatre de février, avec les deux versions de 101. Ce résultat correspondrait à un second ajout des lignes de février. La copie est ignorée dans ce scénario.
- **C. Juste.** Quatre lignes de janvier et deux de février, avec les deux versions de 101. La copie ignorée laisse l’état RAW intact. Le choix entre les versions de 101 intervient dans la transformation.
- **D. Fausse.** Trois lignes de janvier et deux de février, avec une seule version de 101. Ce résultat suppose une déduplication de janvier. Le rejeu du fichier de février ne réalise pas cette transformation.

[Question suivante](05_ingestion-python-et-rejeu_quiz_02.md)
