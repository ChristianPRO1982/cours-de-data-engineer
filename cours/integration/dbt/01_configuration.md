# Configuration d’un projet dbt et cibles d’exécution

**Objectif.** Distinguer les règles communes du projet, les paramètres de connexion et la cible active.

## Rôle des deux fichiers

`dbt_project.yml` nomme le projet, indique où trouver les modèles et sélectionne un profil. Dans dbt Core, `profiles.yml` décrit les connexions de ce profil. Une **cible** désigne une configuration particulière. Elle détermine par exemple le schéma par défaut et les droits associés à l’identité de connexion.

Les deux fragments suivants montrent le lien par le nom `commandes`. Le premier appartient à la configuration du projet. Le second montre seulement la cible par défaut du profil correspondant.

```yaml
name: commandes
profile: commandes
```

```yaml
commandes:
  target: dev
```

| Cible illustrative | Espace d’écriture | Usage |
| --- | --- | --- |
| `dev` | Schéma personnel | Développement |
| `ci` | Schéma isolé pour la validation | Contrôles avant fusion |
| `prod` | Schéma publié | Données consommées par les équipes |

**Question de lecture.** Si une validation vise `ci`, le SQL d’un modèle doit-il changer ? **Réponse.** La même logique peut s’appliquer dans un autre espace. La cible choisit la connexion et les valeurs par défaut. Une référence physique codée dans le SQL peut réduire cette portabilité.

## Fichiers et artefacts

`models/` regroupe les transformations. `macros/` contient du SQL réutilisable et `tests/` des tests SQL. `seeds/` accueille des petits référentiels CSV et `snapshots/` des définitions d’historisation. Les analyses ponctuelles peuvent figurer dans `analyses/` et les dépendances dans `packages.yml`.

Le SQL compilé et le manifeste figurent parmi les artefacts de `target/`. Le manifeste décrit les ressources et leurs liens. Un rapport d’exécution indique l’issue des ressources exécutées. Le catalogue associe des métadonnées physiques à la documentation. Ces éléments aident à diagnostiquer une exécution ou à comparer des états. [Configuration de dbt Core](https://docs.getdbt.com/docs/local/profiles.yml)

[PLAN](00_plan.md) **⇒** [Déclarer une source dans dbt](02_sources.md)

[Faire le quiz](../../../quiz/integration/dbt/01_configuration_quiz_01.md)
