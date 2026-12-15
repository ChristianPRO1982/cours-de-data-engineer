# Corrigé · Du rejeu aux indicateurs

[Lire le cours](../../../cours/integration/snowflake-airflow/00_plan.md)

**Bonnes réponses** · B, D

- **A. Fausse.** Le passage de six lignes à trois commandes s’explique par la suspension du warehouse. La suspension arrête le calcul. Les données persistent et les règles de transformation expliquent l’écart de volume.
- **B. Juste.** Le compteur de copie renseigne sur le rejeu du fichier dans les conditions observées. Le chapitre sur le rejeu distingue l’ajout de lignes lors de la copie et le traitement des versions métier.
- **C. Fausse.** Le compteur de copie renseigne sur la validité métier de toutes les lignes de février. Zéro ajout décrit l’effet de la seconde copie. La validité du montant ou du canal se vérifie dans les décisions métier.
- **D. Juste.** Le passage de six lignes à trois commandes s’explique par les décisions de transformation. La transformation accepte trois lignes, rejette deux lignes non conformes et écarte une ancienne version.

[Lire la suite du cours](../../../cours/integration/snowflake-airflow/01_audit-des-sources.md)
