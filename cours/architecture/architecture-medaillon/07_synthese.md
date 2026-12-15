# Synthèse des choix d’architecture

Bronze, Silver et Gold donnent un premier découpage. Dans un projet, le data engineer peut expliquer chaque frontière en précisant quelle règle y est appliquée, qui utilise le résultat et quelle décision la donnée permet de prendre.

## Définir la responsabilité d’une couche

Dans le cas de la boutique, Bronze garde quatre réceptions, dont deux pour la commande C02. Silver représente trois commandes et permet de compter les 20 € de C02 une seule fois. Gold fournit une ligne par jour. Pour le 6 juin, le total publié est de 80 €, soit 60 € pour C01 et 20 € pour C02. La somme brute des lignes datées du 6 juin atteint 100 € car Bronze conserve la retransmission de C02.

Dans le cas des ventes par canal, une équipe réunit le détail du site et de la caisse en Silver. L’autre prépare les sources séparément dans STAGING, puis les réunit dans le mart commercial. Si plusieurs produits réutilisent le détail réuni, l’équipe peut le publier dans un socle partagé. Si les produits portent sur des périmètres différents, elle peut garder des tables distinctes et convenir ensemble de la règle de regroupement des canaux.

Une couche supplémentaire peut porter une décision commune. Le référentiel client, par exemple, identifie le profil web W8 et la carte magasin M42 comme appartenant à la même personne. Une équipe maintient cette correspondance, puis le commerce et le support bénéficient de ses corrections. Le référentiel se situe entre la préparation par source et les produits métier.

## Choisir une sortie selon l’usage

Un socle de ventes consolidées permet à un analyste de retrouver les événements d’une commande. Les équipes commerce et finance attendent aussi des indicateurs dont elles ont validé les définitions et les conditions de publication. Les deux produits peuvent être publiés au même niveau sous le nom de « Publication BI ». Le nom interne « Super Gold » indique une position dans la chaîne. Les conditions de publication précisent ce qui est livré et qui valide le résultat.

| Consommateur | Sortie utile | Ce qui la rend exploitable |
| --- | --- | --- |
| Direction commerciale | Montant brut des commandes prises | La date de prise fixe le mois. Les annulations apparaissent dans une mesure distincte. |
| Finance | Facturation nette des avoirs émis | Le résultat est relié aux pièces et sa version est datée lors de la validation. |
| Répartiteur | Liste des colis dont l’échéance est passée et dont la confirmation est attendue | Une ligne par colis et une heure de consultation permettent de décider quelle livraison vérifier. |
| Assistant RAG | Passages issus de la collecte web, accompagnés de leur source | Le passage qui mentionne le rendez-vous permet de citer cette condition dans la réponse. |
| Interface du graphe | Relations entre lieux et services | La relation indique que L1 propose la révision de vélos. Les documents D1 et D2 étayent cette relation unique. |

D1 et D2 restent deux passages distincts pour le RAG. D1, issu de la capture P1, est le seul des deux qui précise que la révision se fait sur rendez-vous. Pour afficher cette condition dans l’interface du graphe, il faut consulter le document qui la précise ou enrichir le graphe avec cette information.

## Distinguer les dates des événements et leur disponibilité

Chez Mérande, une commande prise en mars et facturée en avril contribue au suivi commercial de mars et à la facturation d’avril. Chez Orvane, une livraison peut être à l’heure et rester à vérifier tant que sa confirmation est en cours d’acheminement. Dans les deux cas, le socle conserve les dates ou les heures pertinentes pour que chaque produit applique sa règle.

| Situation | Résultat et interprétation |
| --- | --- |
| Mars chez Mérande | Le commerce compte 140 € de prises, dont 40 € suivis aussi comme annulation. La finance affiche 0 € car le mois ne compte aucune facture ni aucun avoir. |
| Avril chez Mérande | Les factures de 100 € et 80 €, diminuées de l’avoir de 20 €, donnent 160 € nets. Si une facture d’avril arrive après validation, l’équipe data la signale et la finance décide de publier ou non une version corrigée. |
| Colis P31 chez Orvane | Le colis est livré à 9 h 20 pour une échéance de 9 h 30. Sa confirmation arrive à 10 h 10. Il figure donc sur la liste de 10 h et compte comme livré à temps dans le bilan. |
| Bilan du dépôt Nord | Le bilan compte un retard sur deux colis selon l’heure de remise. Un calcul fondé sur la réception des confirmations afficherait à tort deux retards sur deux. |

[RAG et graphe de connaissances](06_rag-et-graphe-de-connaissances.md) **⇐** [PLAN](00_plan.md)

[Faire le quiz](../../../quiz/architecture/architecture-medaillon/07_synthese_quiz_01.md)
