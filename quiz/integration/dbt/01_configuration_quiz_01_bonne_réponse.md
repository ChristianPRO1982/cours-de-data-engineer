# Corrigé · Un modèle dans deux environnements

[Lire le cours](../../../cours/integration/dbt/01_configuration.md)

**Bonne réponse** · A

- **A. Juste.** Choisir la cible ci du profil commandes pour l’exécution de validation. La cible active fournit la connexion et les valeurs par défaut de cet environnement.
- **B. Fausse.** Renommer le projet ci tout en conservant la cible dev du profil commandes. Le nom du projet et la cible sont deux réglages distincts. La cible dev continue de fournir sa connexion et son schéma.
- **C. Fausse.** Dupliquer le modèle dans un répertoire ci tout en conservant la cible dev. Le répertoire range le code du modèle. La cible active détermine ici son espace d’écriture.
- **D. Fausse.** Déplacer le modèle vers le schéma de la source tout en conservant la cible dev. Le schéma d’entrée indique où lire la source. Pour cet exemple, le schéma d’écriture découle de la cible.

[Question suivante](01_configuration_quiz_02.md)
