# 08 · Marts et contrôles de publication

**Objectif.** Relier le grain des résultats aux contrôles de qualité et expliquer ce qu’un blocage protège.

La table de faits contient une ligne par commande retenue. Le mart d’indicateurs regroupe les commandes par mois et canal. Le référentiel des canaux peut devenir une dimension. Une clé de canal répétée dans cette dimension multiplierait les faits lors d’une jointure. Un journal de qualité conserve de son côté les compteurs par lot et par décision.

| Contrôle illustré | Risque couvert |
| --- | --- |
| Code unique dans le référentiel | Agrégats gonflés par une jointure |
| Provenance renseignée | Résultat impossible à rattacher au fichier |
| Au moins une commande valide dans le lot attendu | Publication d’un lot vide dans un flux où un lot vide est anormal |

La dernière règle relève du contrat de ce pipeline. D’autres flux acceptent un lot vide explicitement déclaré.

## Exemple · un contrôle empêche la publication

| Passage simulé | En préparation | État publié après le passage |
| --- | --- | --- |
| Passage conforme | 3 acceptées, 2 rejets, 1 doublon | 3 commandes, 70 € |
| Montant de 201 remplacé par −30 € dans la préparation | Aucune commande valide pour février | Publication bloquée, 3 commandes et 70 € toujours visibles |
| Montant rétabli à 30 € | 3 acceptées, 2 rejets, 1 doublon | Publication réussie, 3 commandes et 70 € |

Le contrôle porte ici sur les données candidates. Le résultat déjà publié reste disponible lorsque le contrôle échoue. Si une publication doit écrire plusieurs tables ensemble, une transaction permet de les valider ensemble ou de revenir à l’état précédent lors d’un échec d’écriture.

[Normalisation, rejets et versions de commandes](07_transformations-snowflake.md) **⇐** [PLAN](00_plan.md) **⇒** [Grain et lecture des indicateurs de commandes](09_analyse-metier-sql.md)

[Faire le quiz](../../../quiz/integration/snowflake-airflow/08_marts-et-qualite_quiz_01.md)
