# Bronze, Silver et Gold

La responsable d’une boutique fictive suit chaque matin le montant des commandes reçues la veille. Le lundi, son tableau indique 100 € pour le samedi alors qu’elle s’attend à 80 €. L’équipe data doit expliquer l’écart et montrer d’où vient le total.

Une **couche** regroupe ici des données qui répondent à une responsabilité commune. Dans une architecture médaillon, Bronze conserve les données telles qu’elles ont été reçues. Silver les met en cohérence pour qu’elles soient réutilisables. Gold les organise pour un usage de consommation défini. Dans ce cas, chaque couche répond à une question différente.

## Bronze — qu’avons-nous reçu ?

Le système source envoie une ligne par commande et peut réémettre une ligne identique. Un identifiant de commande correspond à un seul achat dans ce cas. Le numéro de réception est attribué au chargement pour retrouver chaque ligne.

| Nº de réception | Commande | Date indiquée par la source | Montant reçu |
| --- | --- | --- | ---: |
| 1 | C01 | 06/06 | 60 € |
| 2 | C02 | 06/06 | 20 € |
| 3 | C02 | 06/06 | 20 € |
| 4 | C03 | 07/06 | 30 € |

Une ligne Bronze représente une **ligne reçue**. Les lignes 2 et 3 sont deux réceptions distinctes du même contenu. Grâce à elles, l’équipe data peut expliquer que 100 € correspond à la somme brute du 6 juin, doublon compris.

## Silver — de quelles commandes disposons-nous ?

Le responsable de la source confirme que C02 a été réémise à l’identique. L’équipe data conserve une seule commande dans Silver et garde la correspondance avec ses deux réceptions.

| Commande | Date de commande | Montant | Nº de réception associés |
| --- | --- | ---: | --- |
| C01 | 6 juin | 60 € | 1 |
| C02 | 6 juin | 20 € | 2 et 3 |
| C03 | 7 juin | 30 € | 4 |

Une ligne Silver représente une **commande**. Ce détail permet à l’équipe data de vérifier un montant précis et de réutiliser les commandes pour plusieurs usages. Une seconde ligne C02 portant un montant différent demanderait une règle sur les corrections avant de décider quel montant retenir.

## Gold — quel montant présenter chaque matin ?

La responsable veut suivre les commandes par jour. Pour ce tableau, toutes les commandes du cas sont retenues à leur date de prise. L’équipe publie leur somme et leur nombre.

| Jour de commande | Nombre de commandes | Montant des commandes | Détail du calcul |
| --- | ---: | ---: | --- |
| 6 juin | 2 | 80 € | 60 € + 20 € |
| 7 juin | 1 | 30 € | 30 € |

Une ligne Gold représente un **jour**. Le résultat sert au suivi de l’activité de la boutique. La définition « montant des commandes » annonce précisément ce qui est compté. Une mesure de facturation demanderait de connaître les factures et leur date.

## Questions de compréhension

1. Que représentent les quatre lignes de Bronze, les trois lignes de Silver et les deux lignes de Gold ?
2. La responsable voit 100 € le 6 juin. Quels relevés permettent d’expliquer l’écart et quel montant faut-il publier selon la règle du cas ?

[Parcours de lecture](00_plan.md) · [Réponses](07_reponses.md#01--bronze-silver-et-gold)

[Faire le quiz](../../../quiz/architecture/architecture-medaillon/01_bronze-silver-gold_quiz_01.md)
