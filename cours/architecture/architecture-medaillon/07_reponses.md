# Réponses aux questions de compréhension

## 01 · Bronze, Silver et Gold

1. Bronze compte quatre lignes reçues, avec deux réceptions de C02. Silver compte trois commandes distinctes après regroupement des deux réceptions de C02. Gold compte deux jours et publie un total par jour.
2. Bronze montre que les lignes 2 et 3 sont deux réceptions de C02. Leur addition avec C01 donnerait 60 € + 20 € + 20 € = 100 €. Silver retient une seule commande C02 et permet de justifier le résultat Gold de 80 € pour le 6 juin.

## 02 · Conventions de nommage

1. Dans l’équipe A, la table détaillée commune est en Silver. Dans l’équipe B, elle est produite dans le mart commercial. Le STAGING de l’équipe B harmonise les mêmes libellés, mais conserve un jeu par source. La frontière se voit en regardant où les ventes du site et de la caisse sont réunies.
2. L’équipe B doit décider qui maintient la règle de regroupement et quelle sortie le nouveau produit peut réutiliser. Elle peut partager une table commune si plusieurs usages ont besoin des mêmes ventes réunies. Elle peut aussi garder des produits distincts et partager la règle de rapprochement si leurs périmètres diffèrent.

## 03 · BI et décisions métier

1. Le commerce rattache 100 € de C21 et 40 € de C22 à leur prise de commande en mars, soit 140 €. Il suit les 40 € annulés dans une colonne distincte. La finance rattache les montants à leur date de facturation ou d’émission d’avoir. Il n’y a aucune de ces pièces en mars et la facture de 100 € pour C21 entre dans le résultat d’avril.
2. Les pièces sont la facture de 100 € pour C21, celle de 80 € pour C23 et l’avoir de 20 € pour C23. Elles donnent 100 € + 80 € − 20 € = 160 €. Si une facture d’avril arrive après la validation du tableau, l’équipe data la signale et la finance décide si elle publie une version corrigée.

## 04 · Nombre de couches

1. Les produits BI apportent des indicateurs par usage, des règles de calcul validées et des conditions de publication. La finance dispose en plus d’une version datée pour sa revue. « Publication BI » décrit la responsabilité de la couche, et « BI commerce » et « BI finance » précisent les publics des produits. « Super Gold » peut servir de nom interne si le projet définit clairement ce qu’on y publie et qui le valide.
2. Le référentiel porte une décision commune sur l’identité des clients. Une équipe peut maintenir ce rapprochement et répercuter les corrections vers plusieurs produits. Dans le cas des colis, les deux sorties partagent déjà un socle qui porte les règles communes. Elles répondent à deux usages de publication et peuvent être situées côte à côte dans la même couche.

## 05 · Pilotage opérationnel

1. À 10 h, l’échéance de P31 est passée et la chaîne attend encore la confirmation. Le bilan dispose de cette confirmation et compare 09 h 20, l’heure de livraison, à 09 h 30, l’heure promise. P31 était à l’heure.
2. Avec l’heure de réception, P31 et P32 seraient tous deux considérés en retard. Le résultat serait de 2 colis sur 2 (100 %) pour le Nord. La règle retenue compare l’heure effective de livraison à l’heure promise et donne 1 sur 2 (50 %).

## 06 · RAG et graphe de connaissances

1. Le socle reconnaît le même lieu L1 et le même service S1 dans D1 et D2. Le graphe publie une relation entre eux, appuyée par les deux documents. Le RAG conserve les formulations et les sources de chaque passage. D1 apporte notamment l’information sur le rendez-vous.
2. La capture P1, à l’origine du document D1, indique « sur rendez-vous ». La relation du graphe permet d’afficher que L1 propose la révision de vélos. Pour afficher la condition, l’interface doit consulter le document qui l’étaye ou le graphe doit être enrichi avec cette information.

[Parcours de lecture](00_plan.md)

[Faire le quiz](../../../quiz/architecture/architecture-medaillon/07_reponses_quiz_01.md)
