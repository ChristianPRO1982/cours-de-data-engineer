# 03 · dbt et historisation

**Objectif.** Retrouver l’ancienne et la nouvelle version d’un client, puis expliquer à laquelle une vente est rattachée.

## Les notions

Un snapshot dbt compare des champs métier à chaque passage. Si l’adresse d’un client ou le prix d’un produit change, l’ancienne version est clôturée et une nouvelle est ouverte. C’est une **dimension de type 2**. La date de traitement est exclue des champs qui déclenchent un changement de version. Une correction de libellé de catégorie remplace le libellé courant dans `dim_categorie`. C’est le **type 1**.

```mermaid
flowchart LR
    c1["Client C01 · adresse A"] -->|"Déménagement observé au lot 2"| c2["Client C01 · adresse B"]
    v1["Vente V101 · chargée au lot 2"] --> c2
```

Le `client_id` reste stable. Les versions ont des `client_sk` distincts. Dans cette implémentation, chaque vente reçoit la clé de la version courante lors de son premier chargement. Les dates de validité retracent les passages de dbt.

## Étude de cas · comparer deux versions

Le premier lot est publié le 2 mars à 09 h 00 et le second le 9 mars à 09 h 00. Après le second passage, voici l’extrait complet de `dim_client`.

| Client | Clé de version | Adresse | Début observé | Fin observée | Courante |
| --- | --- | --- | --- | --- | --- |
| `C01` | `CL101` | A | 2 mars, 09 h 00 | 9 mars, 09 h 00 | Non |
| `C01` | `CL201` | B | 9 mars, 09 h 00 | — | Oui |
| `C02` | `CL102` | C | 2 mars, 09 h 00 | — | Oui |

Au lot 2, `V101` est chargée pour `C01` et `V102` pour `C02`. Attribue à chaque vente sa clé de version et calcule le nombre de ventes par version de `C01`. Que se passe-t-il si le snapshot est relancé aussitôt sur les mêmes données ?

<details>
<summary>Corrigé</summary>

`V101` pointe vers `CL201` et `V102` vers `CL102`. Pour `C01`, l’ancienne version `CL101` a zéro vente et la version courante `CL201` en a une. À la relance, les valeurs métier sont identiques et le nombre de versions client reste à trois. Le prix de `P10` suit le même principe, passant de 10 € à 12 € entre les versions `PR101` et `PR201`.

</details>

## Questions d’oral

1. Pourquoi publier le lot 1 avant d’importer le lot 2 ?
2. Peut-on déduire la date réelle du déménagement de la date de début de version ?

<details>
<summary>Réponses</summary>

1. Le snapshot doit observer les deux états. S’il commence après le chargement du lot 2, il observe l’état courant de ce lot.
2. La date de début indique quand le changement a été observé. La date effective dépend de l’information fournie par la source.

</details>

[Précédent](02_etl-et-qualite.md) · [Plan](00_plan.md) · [Suite](04_airflow-et-diagnostic.md)

[Faire le quiz](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/03_dbt-et-historisation_quiz_01.md)
