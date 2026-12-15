# BI et décisions métier

Chez l’enseigne fictive Mérande, la direction commerciale et la finance demandent toutes deux « les ventes du mois » dans leur outil de BI, c’est-à-dire de reporting et d’analyse métier. Pendant le cadrage, l’équipe data leur demande quelle décision le nombre doit éclairer. Le commerce veut mesurer les commandes générées par sa campagne. La finance veut commenter les montants facturés, après déduction des avoirs émis pendant le mois.

## Les faits disponibles

Les montants ci-dessous sont en euros hors taxes. Le relevé va jusqu’à la fin avril. Un avoir réduit le montant facturé. Dans le cas, aucun autre événement ne concerne ces trois commandes.

| Commande | Prise de commande | Annulation | Facture | Retour et avoir |
| --- | --- | --- | --- | --- |
| C21 | 28 mars · 100 € | — | 3 avril · 100 € | — |
| C22 | 30 mars · 40 € | 31 mars · en totalité | — | — |
| C23 | 2 avril · 80 € | — | 4 avril · 80 € | Retour partiel le 12 avril, avoir de 20 € émis le 15 avril |

L’équipe data conserve les événements reçus et publie un socle où commandes, annulations, factures et avoirs restent identifiables et reliés à leur commande. Elle peut ainsi expliquer un montant alors que la date et la nature de l’événement compté changent d’un tableau à l’autre.

## Les règles que les équipes valident

| | Direction commerciale | Finance |
| --- | --- | --- |
| Question | Quel montant la campagne a-t-elle généré en prises de commandes ? | Quel montant a été facturé pendant le mois, déduction faite des avoirs du mois ? |
| Indicateur publié | Montant brut des commandes prises | Facturation nette des avoirs émis |
| Date de rattachement | Prise de commande | Émission de la facture ou de l’avoir |
| Traitement des annulations et retours | La prise initiale reste dans l’indicateur brut. Les annulations apparaissent à part, avec leur montant, pour qualifier le résultat de la campagne. | Une commande annulée avant facturation ne contribue pas au calcul. L’avoir réduit la facturation du mois de son émission. |
| Usage du résultat | Comparer les campagnes et examiner les annulations avant de décider de prolonger une offre. | Expliquer les montants du mois et retrouver les pièces lors de la revue de clôture. |

La direction commerciale et la finance valident chacune la définition de son indicateur. L’équipe data vérifie que les dates et les pièces nécessaires sont disponibles et que les utilisateurs peuvent remonter du chiffre affiché aux événements du socle.

## Les chiffres effectivement affichés

| Mois | Montant brut des commandes prises | Annulations enregistrées, en complément | Facturation nette des avoirs émis |
| --- | ---: | ---: | ---: |
| Mars | 140 € (C21 + C22) | 40 € (C22) | 0 € |
| Avril | 80 € (C23) | 0 € | 160 € (100 € de C21 + 80 € de C23 − 20 € d’avoir sur C23) |

En mars, le commerce voit 140 € de prises, dont 40 € annulés. Il peut demander pourquoi la commande C22 a été annulée avant de tirer une conclusion sur la campagne. La finance voit 0 € car aucune facture ni aucun avoir n’a été émis en mars. En avril, elle peut retrouver les trois pièces derrière les 160 €, dont la facture de C21 pour une commande prise le mois précédent.

## La publication fait partie de l’accord métier

Dans ce projet, le commerce consulte une vue actualisée chaque matin. La finance conserve une version datée du tableau validé en clôture. Si une facture d’avril arrive dans la chaîne après validation, l’équipe data la signale à la finance, qui décide si une version corrigée doit être publiée. Le libellé, la période et la version affichés aident les lecteurs à interpréter le résultat. Cette responsabilité de publication peut justifier un produit BI dédié, même lorsque les deux équipes partent du même socle.

## Questions de compréhension

1. Pourquoi le commerce et la finance affichent-ils respectivement 140 € et 0 € en mars ? Où retrouve-t-on les 100 € de C21 côté finance ?
2. L’équipe finance doit expliquer les 160 € d’avril. Quelles pièces peut-elle retrouver dans le socle ? Que prévoit le projet si une facture d’avril arrive après la validation du tableau ?

[Parcours de lecture](00_plan.md) · [Réponses](07_reponses.md#03--bi-et-décisions-métier)

[Faire le quiz](../../../quiz/architecture/architecture-medaillon/03_bi-et-decisions-metier_quiz_01.md)
