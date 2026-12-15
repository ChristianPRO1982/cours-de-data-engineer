# Corrigé · Du fichier déposé à la table

[Lire le cours](../../../cours/integration/snowflake-airflow/04_raw-stage-et-copy.md)

**Bonne réponse** · A

- **A. Juste.** Exécuter `COPY INTO` vers la table RAW avec le format CSV convenu. La copie lit le fichier selon le format et écrit ses lignes dans la table cible.
- **B. Fausse.** Définir le format CSV associé au stage et consigner la présence de l’en-tête. Le format décrit la lecture attendue. La copie utilise cette description pour insérer les lignes.
- **C. Fausse.** Relever les numéros de ligne source et consigner l’instant du scan dans le stage. Ces métadonnées permettent de tracer les enregistrements. La copie reste l’opération qui alimente la table.
- **D. Fausse.** Exécuter `PUT` vers le même stage en conservant l’en-tête du CSV. Le dépôt rend le fichier accessible au chargement. L’écriture en table s’effectue lors de la copie.

[Question suivante](04_raw-stage-et-copy_quiz_02.md)
