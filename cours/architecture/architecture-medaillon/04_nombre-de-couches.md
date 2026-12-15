# Nombre de couches

On peut commencer une discussion d’architecture avec trois couches. Pour savoir si ce découpage suffit, il faut regarder ce que chaque sortie permet de faire, qui en répond et quand elle est prête à être utilisée.

## Quand « Gold » ne dit plus ce qui est prêt

Chez Mérande, l’équipe data appelle déjà **Gold** le socle de ventes consolidées. Un analyste peut y retrouver les éléments de la commande C23. La direction commerciale et la finance attendent aussi chacun un tableau de bord dont les chiffres et les règles de publication ont été validés. Le projet envisage d’appeler ce dernier étage **Super Gold**.

| Sortie | Exemple pour C23 | Qui s’en sert et pour quoi |
| --- | --- | --- |
| Socle consolidé | Commande de 80 € le 2 avril, facture de 80 € le 4 avril, avoir de 20 € le 15 avril | L’équipe data et les analystes retrouvent les événements et les pièces de la commande. |
| Produit BI commerce | C23 contribue pour 80 € au montant brut des prises d’avril. | Le commerce suit les prises de commandes à partir d’une définition validée avec son équipe. |
| Produit BI finance | C23 contribue pour 60 € à la facturation nette d’avril, soit 80 € − 20 €. | La finance prépare sa revue du mois à partir d’une version validée et datée. |

Le socle est prêt pour les analystes qui examinent une commande. Les produits BI deviennent prêts à d’autres conditions. Ils publient une mesure définie, un périmètre et une fréquence de mise à jour. Pour la finance, ils livrent en plus une version validée à la clôture.

Si le projet garde le nom **Gold** pour le socle, le nom **Super Gold** signale une étape après Gold. Pour comprendre cette étape, les utilisateurs auront encore besoin de connaître les mesures et les engagements de publication. Les noms **BI commerce** et **BI finance** indiquent à qui servent les produits. Sur le schéma d’architecture, l’équipe peut aussi nommer les deux responsabilités **socle ventes** et **publication BI**, puis rattacher les deux produits à cette dernière. La discussion porte alors sur la frontière que l’équipe souhaite rendre visible.

## Deux, trois ou quatre couches dans d’autres projets

| Découpage | Exemple | Ce qui motive le choix |
| --- | --- | --- |
| Deux couches · données reçues → table d’usage | Une boutique conserve ses fichiers quotidiens et publie le total des commandes pour une seule responsable. Le même flux traite les doublons et prépare le total. | Il faut pouvoir retrouver les fichiers reçus. Le détail préparé a un seul consommateur, le calcul du total, et une seule équipe maintient le flux. |
| Trois couches · données reçues → socle suivi des colis → produits | Les événements de livraison forment un historique commun, puis alimentent une liste de relance et un bilan hebdomadaire. | Deux produits partagent les mêmes événements et leur interprétation. Ils sont côte à côte dans la couche de publication. |
| Quatre couches · données reçues → préparation par source → référentiel client → produits | Le site et les magasins préparent chacun leurs données. Une équipe décide que le profil web W8 et la carte magasin M42 désignent le même client. Le commerce et le support consomment ce référentiel. | L’identification commune a sa propre responsabilité avant la restitution. Une correction de la correspondance est faite dans le référentiel et bénéficie aux deux usages. |

Compter les produits et compter les couches répondent à deux questions différentes. Deux tableaux de bord peuvent relever de la même couche de publication. Une table peut justifier une couche dédiée si elle porte des règles, une responsabilité ou des conditions d’accès que plusieurs consommateurs partagent. Chaque étage supplémentaire introduit aussi une frontière à expliquer et à maintenir.

## Questions de compréhension

1. Dans le cas Mérande, que livrent les produits BI en plus du socle ? Quel nom donnerais-tu à la couche qui porte cette responsabilité ?
2. Pourquoi le référentiel client du tableau peut-il justifier une couche propre alors que le projet de suivi des colis présente deux sorties dans une même couche ?

[Parcours de lecture](00_plan.md) · [Réponses](07_reponses.md#04--nombre-de-couches)

[Faire le quiz](../../../quiz/architecture/architecture-medaillon/04_nombre-de-couches_quiz_01.md)
