# Intégrer dbt à la CI/CD

**Objectif.** Distinguer une validation avant fusion, un déploiement et l’exécution régulière des transformations. Tu as réussi si tu peux reproduire une validation isolée qui passe sur les données initiales et échoue lorsqu’une règle de qualité est violée.

## De la modification au déploiement

L’**intégration continue** (CI) exécute des vérifications sur chaque proposition de changement. Pour dbt, une vérification utile consiste à construire les modèles dans une cible isolée et à faire tourner les tests sur des données de validation. Un échec doit se traduire par un statut d’échec du job que la plateforme Git peut rendre bloquant avant la fusion.

La **livraison ou le déploiement continu** (CD) organise la mise à disposition de la version validée. Après fusion, un job peut déployer cette version ou lancer la construction dans la cible de production. Les exécutions régulières sur les nouvelles données répondent à un autre déclencheur, par exemple un horaire ou la fin d’un chargement. Elles utilisent le code déployé. L’historique des snapshots doit rester dans une cible persistante entre ces exécutions.

Un vrai job a besoin d’un environnement d’exécution, des versions de dbt et de l’adaptateur fixées, d’un accès aux données d’entrée et d’un espace où écrire. Chaque exécution de CI peut disposer de sa propre base ou de son propre schéma pour éviter que deux validations se gênent. Sur une plateforme distante, le runner reçoit ses identifiants depuis le gestionnaire de secrets et dispose de droits d’écriture dans la cible de CI. [Principes des jobs de CI dans dbt](https://docs.getdbt.com/docs/deploy/ci-jobs)

## Exercice

Simule le job de CI avec la cible `ci` définie à l’étape 1 et les données reproductibles de l’étape 2. Vérifie qu’une version saine passe, puis qu’une modification introduisant un montant négatif bloque la validation. Indique quel événement devrait déclencher une mise en production.

### Corrigé

Depuis la racine de l’atelier et avec l’environnement de l’étape 1 actif, exécute ces commandes dans l’ordre. Dans une CI, configure chaque commande comme une étape dont le succès conditionne la suivante.

```bash
python prepare_data.py validation.duckdb
dbt build --target ci
```

Le script prépare la source dans `validation.duckdb`, distinct de la base utilisée en développement. `dbt build` charge le seed, exécute le snapshot, construit les modèles et vérifie les tests selon leurs dépendances. Les tests doivent réussir avec les données initiales.

Reprends la modification de l’étape 6 qui inverse le montant de la commande `101`. Relance `dbt build --target ci`. Le test de montant doit échouer et la commande doit renvoyer un code de sortie non nul. Juste après l’exécution, tu peux afficher ce code avec `printf '%s\n' "$?"`. Restaure le modèle puis vérifie que la même commande réussit.

Dans un pipeline d’équipe, un déploiement automatique viserait la version fusionnée sur la branche principale, après réussite des vérifications requises. L’exercice simule le contrôle avant fusion avec deux bases locales. Il suffit d’un terminal et de l’environnement de l’atelier pour le reproduire.

[Précédent](10_snapshots.md) · [Plan](00_plan.md)
