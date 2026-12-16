# Référentiels versionnés et seeds

**Objectif.** Reconnaître une donnée de référence adaptée à un seed et expliquer l’effet de sa clé sur une jointure.

Un **seed** dbt représente un petit fichier CSV versionné dont les valeurs sont chargées sous forme de relation. Il convient à une nomenclature stable que l’équipe souhaite relire avec les transformations. Les données opérationnelles régulièrement alimentées ont leur propre mécanisme d’ingestion.

| Code | Libellé de référence | Commandes associées |
| --- | --- | --- |
| `paid` | Payée | 101 et 103 |
| `pending` | En attente | 102 |

Dans une jointure gauche depuis les commandes, l’absence d’un code dans le référentiel laisse la commande visible avec un libellé nul. Si `paid` apparaît deux fois dans le référentiel, les deux commandes correspondantes produisent chacune deux lignes. Un contrôle d’unicité sur le code permet de détecter les lignes de référence qui provoquent cet écart. [Seeds dbt](https://docs.getdbt.com/docs/build/seeds)

## Le référentiel et les données de commande

Les lignes de commande changent avec l’activité. Les codes `paid` et `pending` servent en revanche de vocabulaire à plusieurs modèles et les libellés correspondants évoluent peu dans ce cas. L’équipe veut conserver les deux codes et leurs libellés au même endroit que le projet. Un **seed** permet de représenter ce petit référentiel dans un CSV suivi dans le dépôt. dbt charge le contenu du CSV en relation et cette relation peut être référencée depuis un modèle. [Seeds dbt](https://docs.getdbt.com/docs/build/seeds)

| Nature de la donnée | Extrait du cas | Rythme et responsabilité | Choix illustré |
| --- | --- | --- | --- |
| Commande opérationnelle | 102, `pending`, 25,00 € | Produite par le système de commandes, actualisée par l’ingestion | Source `incoming.orders` |
| Référence de présentation | `pending`, En attente | Convention maintenue avec les transformations | Seed `order_status_labels` |
| Résultat enrichi | 102, `pending`, En attente | Calculé à partir de la commande et du référentiel | Modèle SQL |

Le fragment suivant représente le contenu du référentiel. La première ligne nomme les colonnes. Chaque ligne suivante associe un code à un libellé français. Les deux colonnes portent des chaînes de caractères dans l’exemple.

```csv
status_code,status_label
paid,Payée
pending,En attente
```

Versionner le référentiel permet de comparer son contenu d’une version à l’autre. Si l’équipe remplace « Payée » par « Réglée » en gardant l’unique ligne `paid`, les commandes 101 et 103 restent classées sous le même code. Leurs libellés passent à « Réglée » lorsque le modèle est calculé avec ce référentiel. Une nomenclature tenue par une autre application et alimentée fréquemment se prête, dans le même raisonnement, à une ingestion suivie de sa déclaration comme source. Le choix dépend de l’équipe qui maintient les valeurs et du rythme auquel elles changent.

## Exemple résolu · enrichir au grain commande

Le modèle lit les trois commandes préparées. Pour chacune, il cherche dans le référentiel les lignes dont le code est égal à son statut. Le choix d’une **jointure gauche** correspond au besoin de conserver les commandes à gauche même lorsqu’un libellé manque à droite. Les deux appels à `ref()` déclarent la dépendance au modèle de préparation et au seed.

```sql
select o.order_id, o.status, l.status_label
from {{ ref('stg_orders') }} as o
left join {{ ref('order_status_labels') }} as l
    on o.status = l.status_code
```

Les alias `o` et `l` désignent les commandes et les libellés. Dans le référentiel initial, chaque statut de commande trouve exactement une ligne. La sortie contient donc les trois lignes suivantes.

| Commande | Statut | Libellé |
| --- | --- | --- |
| 101 | `paid` | Payée |
| 102 | `pending` | En attente |
| 103 | `paid` | Payée |

Si la ligne `pending` disparaît du référentiel, 101 et 103 gardent leur libellé. La sortie pour 102 devient `102, pending, NULL`. La jointure produit encore trois lignes. Le libellé absent est observable et la commande 102 reste comptable. Avec une jointure interne, il resterait uniquement 101 et 103. Ce second comportement conviendrait à un résultat filtré sur les commandes reconnues par la nomenclature, avec un périmètre différent du modèle enrichi du cours.

## Exemple résolu · deux lignes pour un même code

Dans un autre état du référentiel, une modification ajoute `paid,Réglée` et conserve `paid,Payée`. Elle omet aussi la ligne `pending`. La condition de jointure compare seulement le code. Les deux lignes `paid` correspondent donc chacune à 101 et chacune à 103. La commande 102, sans correspondance, continue à apparaître une fois.

| Commande | Statut | Libellé produit |
| --- | --- | --- |
| 101 | `paid` | Payée |
| 101 | `paid` | Réglée |
| 102 | `pending` | `NULL` |
| 103 | `paid` | Payée |
| 103 | `paid` | Réglée |

Le résultat passe de trois à cinq lignes, avec trois identifiants distincts. Un `count(*)` sur le résultat enrichi compterait quatre lignes payées contre deux commandes payées. La jointure a bien appliqué la condition écrite. Le défaut vient de la multiplicité du code dans le référentiel. Un test d’unicité de `status_code` signale `paid`. Un test de relation depuis le statut des commandes signale `pending`. Après avoir conservé un seul libellé pour `paid` et rétabli `pending,En attente`, le résultat revient à une ligne par commande. Le choix du libellé de `paid` appartient à la convention de présentation de l’équipe.

[Réutiliser une expression SQL avec une macro](08_macros.md) **⇐** [PLAN](00_plan.md) **⇒** [Historiser les changements avec un snapshot](10_snapshots.md)

[Faire le quiz](../../../quiz/integration/dbt/09_seeds_quiz_01.md)
