# Normaliser sans perdre le sens

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/02_etl-et-qualite.md)

Deux lignes CSV portent le même identifiant client. La plus ancienne contient le code postal `75001` et un téléphone renseigné. La plus récente contient le code postal `06000` et un téléphone vide. Le chargeur départage les doublons par l’horodatage source. Quelles décisions suivent les règles de normalisation du cours ?

Plusieurs propositions sont justes.

- **A.** [Convertir `06000` en entier et représenter le téléphone par une chaîne vide.](02_etl-et-qualite_quiz_02_mauvaise_réponse.md)
- **B.** [Retenir la ligne qui porte l’horodatage source le plus récent.](02_etl-et-qualite_quiz_02_bonne_réponse.md)
- **C.** [Conserver `06000` comme texte et représenter le téléphone par `NULL`.](02_etl-et-qualite_quiz_02_bonne_réponse.md)
- **D.** [Retenir la ligne la plus complète, qui contient déjà un numéro de téléphone.](02_etl-et-qualite_quiz_02_mauvaise_réponse.md)
