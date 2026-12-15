# Corrigé · Vérifier le résultat d’un rejeu

[Lire le cours](../../../cours/integration/snowflake-airflow/10_suivi-snowflake-et-restitution.md)

**Bonnes réponses** · A, D

- **A. Juste.** Le relevé de copie du rejeu indique que zéro ligne a été ajoutée pour le fichier de février. Le relevé renseigne sur l’effet de la copie pendant le rejeu. Le volume restant se vérifie en RAW.
- **B. Fausse.** Le journal Airflow indique que les tâches du rejeu de février ont réussi. Le statut des tâches établit la réussite du passage. Il ne détaille ni le volume ajouté ni le volume conservé.
- **C. Fausse.** Le mart indique trois commandes publiées pour 70 € sur les deux mois. Ce résultat porte sur les commandes retenues. Il ne donne pas le volume brut propre au fichier de février.
- **D. Juste.** Le comptage filtré sur le fichier de février indique deux lignes en RAW après le rejeu. Le comptage confirme le volume conservé. Le statut de copie précise ce qui s’est produit pendant le rejeu.

[Question suivante](10_suivi-snowflake-et-restitution_quiz_02.md)
