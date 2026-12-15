# Pilotage opérationnel

Chez le livreur fictif Orvane, le répartiteur veut savoir quels colis relancer dans l’heure. La responsable régionale veut savoir quels dépôts accumulent les retards. Les deux utilisent les mêmes événements de livraison. Avant de dessiner la chaîne, l’équipe clarifie à quel moment une donnée peut changer la décision de chacun.

## Un socle commun et deux horloges

Les trois colis ci-dessous sont attendus le jeudi 10 septembre. Le tableau représente leur état après rapprochement des engagements de livraison et des événements reçus. Le cas ne comporte qu’un événement de livraison par colis. L’heure de livraison indique quand le colis a été remis. L’heure de réception indique quand l’événement devient disponible pour la chaîne.

| Colis | Dépôt | Heure promise | Heure de livraison | Heure de réception de l’événement |
| --- | --- | --- | --- | --- |
| P31 | Nord | 09 h 30 | 09 h 20 | 10 h 10 |
| P32 | Nord | 09 h 45 | 10 h 20 | 10 h 22 |
| P33 | Sud | 11 h 00 | 10 h 50 | 10 h 51 |

Les données reçues gardent la trace de l’arrivée des événements. Le socle commun les rattache aux colis et conserve les deux heures. Un produit peut ainsi reconstituer ce qu’on savait à 10 h, tandis qu’un autre évalue la livraison à partir de l’heure de remise du colis.

## Produit 1 — les colis à vérifier maintenant

Le répartiteur demande une ligne par colis dont l’heure promise est dépassée et pour lequel la chaîne n’a encore reçu aucune confirmation. Une relance commence par une vérification auprès du dépôt.

| Consultation | Colis affichés | Pourquoi |
| --- | --- | --- |
| Jeudi à 10 h 00 | P31, P32 | Les deux échéances sont passées. Aucune confirmation n’est encore arrivée. |
| Jeudi à 10 h 15 | P32 | La confirmation de P31 est arrivée à 10 h 10. Celle de P32 arrivera à 10 h 22. |

P33 est absent des deux listes car il est attendu à 11 h. P31 apparaît à 10 h bien qu’il ait déjà été livré. Pour aider le répartiteur à interpréter la liste, le produit affiche l’heure de consultation et parle de **colis sans confirmation reçue**. Cette liste déclenche une vérification et peut changer pendant la matinée.

## Produit 2 — les retards de la semaine par dépôt

Le lundi suivant, la responsable régionale consulte le bilan du 7 au 13 septembre. Le jeu du cas contient les trois seuls colis promis sur cette période. Tous sont confirmés au moment du bilan. Le métier compte un retard lorsque l’heure de livraison dépasse l’heure promise.

| Dépôt | Colis promis sur la semaine | Colis livrés en retard | Part livrée en retard |
| --- | ---: | ---: | --- |
| Nord | 2 | 1 | 1 sur 2 (50 %) |
| Sud | 1 | 0 | 0 sur 1 (0 %) |

P31 est arrivé à l’heure et P32 est le seul colis livré en retard. Le bilan permet de revenir sur la livraison de P32 avec le dépôt Nord. Les effectifs restent visibles pour que les pourcentages se lisent avec le nombre de colis auquel ils se rapportent.

La liste opérationnelle et le bilan ont chacun leur rythme de publication, leur niveau de détail et leur règle. Le socle partagé garde les heures nécessaires aux deux lectures.

## Questions de compréhension

1. Pourquoi P31 figure-t-il sur la liste de 10 h alors qu’il ne contribue à aucun retard dans le bilan ?
2. Quel résultat la responsable régionale lirait-elle pour le dépôt Nord si le bilan utilisait l’heure de réception comme heure de livraison ? Quelle règle l’équipe a-t-elle retenue à la place ?

[Parcours de lecture](00_plan.md) · [Réponses](07_reponses.md#05--pilotage-opérationnel)

[Faire le quiz](../../../quiz/architecture/architecture-medaillon/05_pilotage-operationnel_quiz_01.md)
