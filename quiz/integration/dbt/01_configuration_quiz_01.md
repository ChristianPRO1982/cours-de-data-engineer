# Un modèle dans deux environnements

[Lire le cours](../../../cours/integration/dbt/01_configuration.md)

Dans dbt Core, le projet sélectionne le profil commandes. Les cibles dev et ci de ce profil écrivent chacune dans leur propre schéma, et le modèle utilise les références dbt. Quelle action permet de construire le même modèle dans l’espace de validation ?

Une seule proposition est juste.

- **A.** [Choisir la cible ci du profil commandes pour l’exécution de validation.](01_configuration_quiz_01_bonne_réponse.md)
- **B.** [Renommer le projet ci tout en conservant la cible dev du profil commandes.](01_configuration_quiz_01_mauvaise_réponse.md)
- **C.** [Dupliquer le modèle dans un répertoire ci tout en conservant la cible dev.](01_configuration_quiz_01_mauvaise_réponse.md)
- **D.** [Déplacer le modèle vers le schéma de la source tout en conservant la cible dev.](01_configuration_quiz_01_mauvaise_réponse.md)
