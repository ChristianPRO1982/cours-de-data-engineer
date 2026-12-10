# 02 · ETL et qualité des données

**Objectif.** Distinguer une validation de ligne, un rejet métier et un échec du lot.

## Les notions

L’ETL extrait les lignes CSV, normalise les valeurs et charge la base opérationnelle. Il conserve les codes postaux sous forme de texte, transforme un téléphone vide en `NULL` et, en cas de doublon client, retient la ligne portant l’horodatage source le plus récent. La date de modification fournie par la source et la date de traitement appartiennent à deux étapes différentes du flux.

Dans cette implémentation, le chargeur valide les fichiers obligatoires puis écrit les lignes acceptées du lot dans une transaction. Une ligne invalide est isolée avec son motif et les lignes valides peuvent être chargées. Une erreur de lecture ou d’écriture interrompt le lot et annule une éventuelle transaction en cours. Les preuves de l’échec restent consultables dans le journal.

Identifier une vente par `vente_id` permet de reconnaître une vente déjà chargée à la relance. Le chargeur évite aussi de réécrire les clients et les produits dont les valeurs sont inchangées.

## Étude de cas · expliquer le rejet et le rejeu

Le catalogue du lot 2 contient `P10` et `P20`. Voici un extrait du journal des ventes.

| Exécution | Lignes lues | Ventes ajoutées | Ventes déjà présentes | Rejets | Statut |
| --- | ---: | ---: | ---: | ---: | --- |
| Premier passage du lot 2 | 3 | 2 | 0 | 1 | `ok` |
| Rejeu du lot 2 | 3 | 0 | 2 | 1 | `ok` |

Le relevé des rejets indique `V103`, produit `P99`, motif « produit inconnu ». Le lot 1, destiné à établir l’état initial du catalogue et des clients, porte un statut `skip` pour les ventes, car ce fichier est facultatif à cette étape.

Explique le statut `ok` du lot 2 malgré le rejet. Prévois le volume en base après le rejeu. Compare ces résultats à ceux d’une tentative où le fichier obligatoire `clients.csv` manque.

<details>
<summary>Corrigé</summary>

La validation a bien terminé et les deux ventes conformes sont en base. Le rejet est traçable et ne compte pas comme un échec de traitement. Au rejeu, les deux ventes sont déjà présentes et le volume reste à deux. Si un fichier obligatoire manque, le journal indique `error` et aucune vente du lot en échec n’est ajoutée.

</details>

## Questions d’oral

1. Que perdrais-tu en convertissant `06000` en entier ?
2. Pourquoi un rejet d’e-mail et un fichier `clients.csv` absent produisent-ils des résultats différents ?

<details>
<summary>Réponses</summary>

1. Le zéro initial, qui fait partie du code postal.
2. Un e-mail invalide est un rejet de ligne si cette règle de validation est appliquée. L’absence d’un fichier obligatoire empêche le chargement du lot.

</details>

[Précédent](01_architecture-et-modelisation.md) · [Plan](00_plan.md) · [Suite](03_dbt-et-historisation.md)

[Faire le quiz](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/02_etl-et-qualite_quiz_01.md)
