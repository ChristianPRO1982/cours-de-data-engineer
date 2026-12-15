# 01 · Architecture et responsabilités d’un entrepôt RH

**Objectif.** Distinguer stockage, calcul, couches de données et responsabilités d’accès.

Dans Snowflake, les schémas regroupent les objets. Le warehouse fournit la capacité de calcul. La séparation des couches aide à définir la fonction de chaque objet et les rôles qui peuvent l’utiliser. [Architecture Snowflake](https://docs.snowflake.com/en/user-guide/intro-key-concepts)

| Couche | Fonction | Périmètre illustratif |
| --- | --- | --- |
| RAW | Conserver les lignes reçues et leur provenance | Accès réservé aux traitements et à l’administration |
| STAGING | Normaliser les champs et préparer les jointures | Accès réservé aux transformations |
| MARTS | Exposer les données publiées selon des grains et des règles d’accès | Accès selon la mission métier |
| OPS | Conserver les règles de contrôle, le catalogue technique et le journal qualité | Accès selon les responsabilités d’exploitation ou de gouvernance |

Une **identité** désigne un utilisateur ou un service. Un **rôle** regroupe les privilèges nécessaires à une responsabilité. Le rôle d’ingestion peut écrire dans RAW, tandis qu’un rôle métier peut lire un objet publié. Le fait de partager un warehouse ne donne aucun droit de lecture sur ces objets. Cette séparation rend les droits effectifs plus faciles à expliquer et à contrôler. [Contrôle d’accès Snowflake](https://docs.snowflake.com/en/user-guide/security-access-control-overview)

[PLAN](00_plan.md) **⇒** [Traduire la veille en décisions de gouvernance](02_veille-reglementaire.md)

[Faire le quiz](../../../quiz/gouvernance/donnees-rh-snowflake/01_preparer-environnement_quiz_01.md)
