# Configurer un projet dbt

**Objectif.** Associer un projet à un profil de connexion et choisir la cible d’exécution. Tu as réussi si `dbt debug` confirme la connexion dans les deux cibles de l’atelier.

## Le projet et sa connexion

`dbt_project.yml` décrit le projet. Il indique notamment où trouver le SQL et le nom du profil à utiliser. Il est versionné avec les transformations.

`profiles.yml` décrit les connexions de dbt Core. Un profil peut proposer plusieurs **cibles**. Chacune précise l’adaptateur et les paramètres de connexion, par exemple la base et le schéma par défaut. Le même projet peut ainsi être exécuté par une personne en développement et par un pipeline d’intégration continue. Sur une plateforme distante, injecte les identifiants via des variables d’environnement et réserve à chaque cible les droits dont elle a besoin.

## Lire l’arborescence

Les fichiers de configuration et les transformations constituent les entrées de dbt. En plus de `models/`, un projet peut contenir `macros/` pour le SQL réutilisable, `tests/` pour les tests SQL, `seeds/` pour les petits CSV et `snapshots/` pour les définitions de snapshots. `analyses/` accueille des requêtes à compiler et à exécuter à part. `packages.yml` déclare les dépendances éventuelles.

Après exécution, `target/compiled/` contient le SQL compilé et `target/manifest.json` décrit les ressources et leurs dépendances. Les commandes qui exécutent des ressources peuvent produire `target/run_results.json`. La génération de la documentation produit aussi un catalogue. `logs/` contient les journaux et `dbt_packages/` contient les dépendances installées. Ces répertoires sont générés. On peut conserver les artefacts utiles pour diagnostiquer une exécution ou comparer deux états en CI.


## Mettre en place l’atelier local

Dans un dossier de travail neuf, hors du dépôt de cours, lance les commandes suivantes depuis un terminal Bash ou Zsh. Il faut Python 3.12 avec `venv` et `pip`, ainsi qu’un accès à un index de paquets Python. Les versions utilisées ici servent de référence commune pour les exercices.

```bash
mkdir -p ~/atelier-dbt
cd ~/atelier-dbt
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install 'dbt-core>=1.11,<1.12' 'dbt-duckdb>=1.10,<1.11'
mkdir -p models
```

Crée `dbt_project.yml` à la racine de l’atelier.

```yaml
name: formation_dbt
version: '1.0.0'
config-version: 2
profile: formation_dbt
model-paths: [models]
```

Crée `profiles.yml` au même endroit. DuckDB utilise ici des fichiers locaux et ne demande aucun serveur.

```yaml
formation_dbt:
  target: dev
  outputs:
    dev:
      type: duckdb
      path: formation.duckdb
      schema: main
    ci:
      type: duckdb
      path: validation.duckdb
      schema: main
```

Depuis la racine de l’atelier, indique à dbt où trouver le profil et teste la cible par défaut. À chaque nouveau terminal, réactive l’environnement virtuel et redéfinis `DBT_PROFILES_DIR` depuis cette racine.

```bash
export DBT_PROFILES_DIR="$PWD"
dbt debug
```

Le nom dans `profile:` correspond à la clé racine de `profiles.yml`. Ici, les cibles écrivent dans des fichiers distincts. En équipe, l’isolement peut aussi se faire avec des schémas ou des bases séparés.

## Exercice

Identifie le réglage qui sélectionne la cible par défaut et teste la connexion à `ci` pour une seule commande. Quel fichier recevrait une construction lancée avec cette cible ?

### Corrigé

`target: dev` définit la valeur par défaut. Avec `dbt debug --target ci`, la connexion utilise `validation.duckdb`. La commande suivante sans `--target` revient sur `formation.duckdb`. Les chapitres suivants utilisent `dev` jusqu’à l’exercice de CI/CD.

[Configuration officielle de DuckDB pour dbt](https://docs.getdbt.com/docs/local/connect-data-platform/duckdb-setup)

[Plan](00_plan.md) · [Suite · Déclarer une source Bronze](02_sources.md)
