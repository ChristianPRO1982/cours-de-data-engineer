# 04 · Airflow et diagnostic

**Objectif.** Expliquer l’ordre des tâches et identifier les preuves d’un échec et d’une reprise.

## Les notions

```mermaid
flowchart LR
    a["Sélection du lot prêt"] --> b["Chargement OLTP"]
    b --> c["Copie OLAP"]
    c --> d["Snapshots"]
    d --> e["Dimensions"]
    e --> f["Faits et tests"]
    f --> g["Marqueur .done"]
    b -->|Échec| h["Journal et alerte"]
    c -->|Échec| h
    d -->|Échec| h
    e -->|Échec| h
    f -->|Échec| h
```

Le DAG exécute les tâches selon leurs dépendances. Dans cet exemple, il prend un lot par exécution. Le producteur des fichiers pose le marqueur `.ready` pour signaler la fin du dépôt. La chaîne le remplace par `.done` après la réussite des contrôles. Un état `upstream_failed` indique qu’une tâche attendait une étape qui a échoué.

## Étude de cas · diagnostiquer un lot incomplet

Après le lot 2, l’équipe dépose une copie destinée à vérifier la reprise. Elle signale le lot de test comme prêt alors que `clients.csv` manque. L’exécution `test_reprise_1` du DAG `pipeline_ventes` laisse les traces suivantes.

| Source | Observation |
| --- | --- |
| État du DAG | `charger_oltp` en `failed`, `copier_olap` en `upstream_failed`. |
| Journal de la tâche | `clients.csv` absent, chargement interrompu. |
| Canal d’alerte de test | Message contenant `pipeline_ventes`, `charger_oltp` et `test_reprise_1`. |
| Dépôt | `.ready` présent, `.done` absent. |

Quelle trace permet d’identifier la première étape en échec ? Quels indices indiqueraient que le second passage a réussi ?

<details>
<summary>Corrigé</summary>

`charger_oltp` échoue parce qu’un fichier obligatoire manque. L’étape de copie est bloquée par dépendance. Dans le scénario, le fichier manquant est rétabli avant le rejeu. Le second relevé montre l’état `success` et le marqueur `.done`. Les ventes `V101` et `V102` restent les deux seules ventes chargées. Ces traces distinguent la réussite de la seconde tentative de l’échec initial.

</details>

## Questions d’oral

1. Pourquoi vérifier l’état de l’exécution et le marqueur ?
2. Que faut-il savoir sur l’état des deux bases si l’OLTP a réussi et qu’une tâche OLAP a échoué ensuite ?

<details>
<summary>Réponses</summary>

1. L’état retrace le déroulement des tâches. Le marqueur indique ce que la chaîne a publié comme état du lot dans le dépôt.
2. Il faut savoir quelles écritures ont été validées avant l’échec. Ici, l’identifiant unique des ventes et l’absence de nouvelle version sans changement métier expliquent pourquoi la reprise ne crée pas de doublons.

</details>

[Précédent](03_dbt-et-historisation.md) · [Plan](00_plan.md) · [Suite](05_acces-et-gouvernance.md)

[Faire le quiz](../../../quiz/projets/chaine-de-donnees-fin-de-cycle/04_airflow-et-diagnostic_quiz_01.md)
