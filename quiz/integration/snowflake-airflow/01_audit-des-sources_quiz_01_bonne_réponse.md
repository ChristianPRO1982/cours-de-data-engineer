# Corrigé · Compter les lignes et les commandes

[Lire le cours](../../../cours/integration/snowflake-airflow/01_audit-des-sources.md)

**Bonne réponse** · C

- **A. Fausse.** Trois lignes et trois identifiants de commande distincts. Ce décompte ramène déjà les deux versions de 101 à une seule ligne.
- **B. Fausse.** Quatre lignes et quatre identifiants de commande distincts. Le même identifiant 101 est présent dans deux lignes. Il compte une seule fois dans le nombre d’identifiants distincts.
- **C. Juste.** Quatre lignes et trois identifiants de commande distincts. Le grain du fichier est une version de commande. Les deux états de 101 comptent comme deux lignes pour un identifiant.
- **D. Fausse.** Trois lignes et deux identifiants de commande distincts. Ce résultat suppose d’exclure une commande du profil brut. La ligne de 103 figure bien dans le fichier, avec son montant négatif.

[Question suivante](01_audit-des-sources_quiz_02.md)
