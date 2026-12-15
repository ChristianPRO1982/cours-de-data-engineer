# Corrigé · Le périmètre d’un relevé de purge

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/00_plan.md)

**Bonne réponse** · D

- **A. Fausse.** Un catalogue des colonnes et des tags de la dimension courante. Le catalogue décrit la structure et la classification des données. Il ne rend pas compte de l’état des copies.
- **B. Fausse.** Une matrice des rôles autorisés à lire la dimension courante. La matrice décrit les accès à la dimension. Il reste à examiner les copies et leur cycle de conservation.
- **C. Fausse.** Un relevé des contrôles de qualité exécutés avant la dernière publication. Ce relevé renseigne sur les données candidates et leur publication. Le devenir des copies se vérifie dans l’inventaire.
- **D. Juste.** Un inventaire des copies historiques, des exports et de leur état de conservation. L’inventaire suit les données au-delà de la dimension courante et permet d’examiner la récupération dans chaque emplacement.

[Lire la suite du cours](../../../cours/gouvernance/donnees-rh-snowflake/01_preparer-environnement.md)
