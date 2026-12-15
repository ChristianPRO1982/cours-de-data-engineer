# Corrigé · Traiter un fichier corrigé

[Lire le cours](../../../cours/integration/snowflake-airflow/05_ingestion-python-et-rejeu.md)

**Bonne réponse** · A

- **A. Juste.** L’identité du lot, l’empreinte du contenu et une règle de traitement des corrections. L’empreinte aide à détecter un contenu différent sous le même nom. La règle précise l’effet attendu sur les données.
- **B. Fausse.** Le nom du fichier, le mois déclaré et le statut du premier chargement. Ces informations retracent le premier passage. À elles seules, elles ne distinguent pas deux contenus de même nom pour le même mois.
- **C. Fausse.** Le nombre de lignes, la table de destination et l’horaire du rejeu. Un montant peut changer sans modifier le nombre de lignes. La destination et l’heure décrivent le passage.
- **D. Fausse.** L’identifiant de la commande corrigée et la seule présence de cet identifiant en RAW. Plusieurs versions peuvent partager un identifiant métier. Sa présence ne permet pas de reconnaître le contenu du lot.

[Lire la suite du cours](../../../cours/integration/snowflake-airflow/06_airflow-et-calendrier.md)
