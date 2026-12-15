# Préparer la soutenance de fin de cycle

Ces questions servent à t’entraîner à présenter le projet à l’oral. Pour chaque réponse, formule ton affirmation, cite un relevé du cours qui l’appuie et précise ce que ce relevé permet de conclure. Les repères donnent les éléments attendus après un premier essai.

## 01 · Architecture et modélisation

1. Pourquoi une jointure entre les faits et la dimension client sur `client_id` risque-t-elle de multiplier les lignes ?
2. Où lire le libellé de catégorie d’une vente ?

<details>
<summary>Repères de réponse</summary>

1. Un `client_id` peut correspondre à plusieurs versions. La clé `client_sk` de la vente sélectionne une version précise.
2. Partir de la vente, joindre la version du produit, puis la catégorie par `categorie_id`.

</details>

[Revoir le chapitre](../../../cours/projets/chaine-de-donnees-fin-de-cycle/01_architecture-et-modelisation.md)

## 02 · ETL et qualité des données

1. Que perdrais-tu en convertissant `06000` en entier ?
2. Pourquoi un rejet d’e-mail et un fichier `clients.csv` absent produisent-ils des résultats différents ?

<details>
<summary>Repères de réponse</summary>

1. Le zéro initial, qui fait partie du code postal.
2. Un e-mail invalide est un rejet de ligne si cette règle de validation est appliquée. L’absence d’un fichier obligatoire empêche le chargement du lot.

</details>

[Revoir le chapitre](../../../cours/projets/chaine-de-donnees-fin-de-cycle/02_etl-et-qualite.md)

## 03 · dbt et historisation

1. Pourquoi publier le lot 1 avant d’importer le lot 2 ?
2. Peut-on déduire la date réelle du déménagement de la date de début de version ?

<details>
<summary>Repères de réponse</summary>

1. Le snapshot doit observer les deux états. S’il commence après le chargement du lot 2, il observe l’état courant de ce lot.
2. La date de début indique quand le changement a été observé. La date effective dépend de l’information fournie par la source.

</details>

[Revoir le chapitre](../../../cours/projets/chaine-de-donnees-fin-de-cycle/03_dbt-et-historisation.md)

## 04 · Airflow et diagnostic

1. Pourquoi vérifier l’état de l’exécution et le marqueur ?
2. Que faut-il savoir sur l’état des deux bases si l’OLTP a réussi et qu’une tâche OLAP a échoué ensuite ?

<details>
<summary>Repères de réponse</summary>

1. L’état retrace le déroulement des tâches. Le marqueur indique ce que la chaîne a publié comme état du lot dans le dépôt.
2. Il faut savoir quelles écritures ont été validées avant l’échec. Ici, l’identifiant unique des ventes et l’absence de nouvelle version sans changement métier expliquent pourquoi la reprise ne crée pas de doublons.

</details>

[Revoir le chapitre](../../../cours/projets/chaine-de-donnees-fin-de-cycle/04_airflow-et-diagnostic.md)

## 05 · Accès et gouvernance

1. Pourquoi une vente sans nom de client reste-t-elle rattachable à une personne ?
2. Pourquoi traiter les fichiers rejouables et les anciennes sauvegardes dans le scénario d’effacement ?

<details>
<summary>Repères de réponse</summary>

1. La clé `client_sk` permet de retrouver une fiche dans la dimension client et d’accéder aux informations qui y sont conservées.
2. Un import ou une restauration pourrait réintroduire les données. Le scénario prévoit de retirer les lignes des sources rejouables et de réappliquer les décisions d’effacement avant de rouvrir une base restaurée.

</details>

[Revoir le chapitre](../../../cours/projets/chaine-de-donnees-fin-de-cycle/05_acces-et-gouvernance.md)

## 06 · Sauvegarde et restauration

1. Quel test prouve que l’historique a été récupéré ?
2. Quelles preuves manquent pour conclure qu’une base restaurée peut être remise en service ?

<details>
<summary>Repères de réponse</summary>

1. Comparer les versions courantes et clôturées avec l’état attendu à la date de la sauvegarde, en contrôlant les clés, les valeurs et les bornes de validité.
2. Il faut des preuves sur les volumes, les clés, les droits effectifs et les décisions d’effacement applicables. Une restauration peut ramener un état antérieur à une modification de droits ou à une suppression.

</details>

[Revoir le chapitre](../../../cours/projets/chaine-de-donnees-fin-de-cycle/06_sauvegarde-et-restauration.md)

## 07 · Indicateurs de service et synthèse des preuves

**« Le taux de réussite est sous la cible. Pourquoi affirmes-tu que les ventes acceptées sont toutes présentes ? »**

<details>
<summary>Repères de réponse</summary>

Le taux de réussite inclut les tentatives en erreur. La couverture compare les identifiants présents dans les deux bases après la reprise. Cette comparaison montre que chaque vente acceptée dans l’OLTP a été publiée.

</details>

[Revoir le chapitre](../../../cours/projets/chaine-de-donnees-fin-de-cycle/07_sla-et-soutenance.md)

[Retour au plan du cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/00_plan.md)
