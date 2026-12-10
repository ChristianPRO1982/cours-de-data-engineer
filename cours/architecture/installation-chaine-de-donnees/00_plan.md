# Installer et valider une chaîne de données

**Public.** Ce cours s’adresse aux personnes qui connaissent les bases de SQL, dont les clés, les jointures et les agrégations.

**Objectifs.** À la fin du cours, tu peux expliquer le rôle des composants, proposer un ordre de mise en service et définir les contrôles qui prouvent que la chaîne fonctionne.

## Du fichier au résultat analytique

Une équipe reçoit régulièrement des fichiers CSV de produits et de ventes. Les analystes veulent connaître le chiffre d’affaires par produit. Pour publier ce résultat, l’équipe doit pouvoir identifier les ventes acceptées, expliquer les rejets et rejouer un lot sans compter deux fois la même vente.

```mermaid
flowchart LR
    files["Dépôt des CSV"] --> ingest["Lecture et validation du lot"]
    ingest --> reject["Rejets avec motif"]
    ingest --> oltp["Base opérationnelle · OLTP"]
    oltp --> transform["Copie et transformation"]
    transform --> olap["Entrepôt analytique · OLAP"]
    olap --> report["Chiffre d’affaires par produit"]
    ingest --> log["Journal de traitement"]
    transform --> log
```

- **Le dépôt** reçoit les fichiers. Un lot regroupe les fichiers qu’une même exécution doit traiter.
- **Le chargement** contrôle le format, les valeurs et les références. Une vente peut entrer si son identifiant est renseigné, si la quantité est positive et si son produit existe. Une ligne invalide est isolée avec son motif.
- **La base opérationnelle (OLTP)** conserve le catalogue à jour et les ventes acceptées.
- **L’entrepôt analytique (OLAP)** prépare les données pour l’analyse. Ici, une ligne de la table des ventes représente une vente identifiée par une clé stable. Une vue regroupe ensuite les montants par produit.
- **Le journal** indique quel lot et quel fichier ont été traités, quand, avec quel statut et combien de lignes ont été acceptées ou rejetées.

Une implémentation plausible utilise deux bases PostgreSQL locales, un chargeur pour les CSV et des transformations SQL pour publier la table analytique et sa vue. Les deux bases peuvent tourner sur la même machine pour un environnement de pratique. On peut transposer ce découpage à un service d’entrepôt dédié en gardant les mêmes contrôles.

## Mettre les composants en service dans le bon ordre

| Étape | Action prévue | Contrôle avant de poursuivre |
| --- | --- | --- |
| 1. Préparer l’environnement | Choisir le répertoire de dépôt, les deux bases, les espaces persistants et les comptes de service. Prévoir un compte analyste en lecture seule sur les données publiées. | Le chargeur peut lire les fichiers et joindre les deux bases. Le compte analyste peut se connecter à l’entrepôt avec les droits prévus. |
| 2. Créer les structures | Créer le catalogue et les ventes dans l’OLTP, puis les tables de travail et de publication dans l’OLAP. Définir les clés avant le chargement. | Les tables existent dans les bonnes bases. L’identifiant de vente est unique et la référence au produit est vérifiée. |
| 3. Charger un premier lot | Lire le catalogue avant les ventes, contrôler les lignes et enregistrer les résultats dans le journal. | Pour un fichier entièrement lu, le nombre de lignes lues correspond aux lignes acceptées et rejetées. Chaque rejet a un motif. Un fichier obligatoire absent interrompt le lot et déclenche un diagnostic. |
| 4. Publier l’analyse | Copier les ventes acceptées et calculer le total par produit à partir du montant de chaque vente. | Les identifiants des ventes acceptées sont présents dans l’entrepôt et les totaux se retrouvent à la main. Le compte analyste peut lire le résultat publié. |
| 5. Rejouer le même lot | Soumettre à nouveau les mêmes entrées. Le chargeur reconnaît les ventes déjà présentes grâce à leur identifiant. | Le journal mentionne la relance. Les identifiants, les volumes et les totaux des ventes restent stables. |

L’historisation, la planification, les alertes et la sauvegarde complètent ce premier flux. Leur mise en service ajoute des contrôles propres à chaque besoin, comme la présence d’une ancienne version, la réception d’une alerte ou la lecture d’une archive restaurée.

## Exercice · vérifier le premier lot

Le catalogue contient `P10` et `P20`. Les trois ventes du tableau sont les seules lignes à traiter. Les montants indiqués sont ceux de la vente entière.

| Vente | Produit | Quantité | Montant |
| --- | --- | ---: | ---: |
| `V101` | `P10` | 2 | 24 € |
| `V102` | `P20` | 1 | 16 € |
| `V103` | `P99` | 1 | 10 € |

1. Quelles ventes doivent être publiées, et quel motif faut-il consigner pour le rejet ?
2. Quels totaux l’analyste doit-il retrouver par produit et sur l’ensemble des ventes ?
3. Qu’observerais-tu après avoir rejoué exactement le même lot ?

<details>
<summary>Corrigé</summary>

1. `V101` et `V102` sont acceptées. `V103` est rejetée car `P99` est absent du catalogue. Le journal rapproche trois ventes lues, deux acceptées et une rejetée.
2. `P10` totalise 24 €, `P20` totalise 16 €, et le total publié est de 40 €.
3. Les deux ventes déjà présentes sont reconnues par leur identifiant. La vente dont le produit est inconnu reste rejetée. Les deux mêmes identifiants et le total de 40 € restent visibles.

</details>

[Catalogue des cours](../../../README.md#choisir-un-cours)
