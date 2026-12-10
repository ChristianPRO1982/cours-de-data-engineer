# Une vente reçue en retard

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/03_dbt-et-historisation.md)

Le snapshot observe l’adresse A de C01 le 2 mars et l’adresse B le 9 mars. La version CL101 est alors clôturée et CL201 devient courante. Une vente datée du 5 mars est chargée pour la première fois au passage du 9 mars. La chaîne rattache les ventes à la version courante lors de leur premier chargement. Quelles affirmations suivent de cette règle et du relevé ?

Plusieurs propositions sont justes.

- **A.** [La vente reçoit la clé CL201.](03_dbt-et-historisation_quiz_02_bonne_réponse.md)
- **B.** [La vente reçoit la clé CL101 car elle est datée du 5 mars.](03_dbt-et-historisation_quiz_02_mauvaise_réponse.md)
- **C.** [Le 9 mars donne la date effective du déménagement.](03_dbt-et-historisation_quiz_02_mauvaise_réponse.md)
- **D.** [Le 9 mars indique quand la nouvelle adresse a été observée.](03_dbt-et-historisation_quiz_02_bonne_réponse.md)
