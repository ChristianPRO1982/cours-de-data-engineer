# Documenter les modèles et lire le lineage

**Objectif.** Documenter le grain d’un modèle et retrouver l’origine de ses données. Tu as réussi si tu peux ouvrir la fiche de `orders_by_status` et remonter jusqu’à la table brute.

## Documentation et traçabilité

Une description de modèle indique ce que représente une ligne et à quoi sert le résultat. Une description de colonne précise la signification d’un champ, son unité ou la règle de calcul qui aide à le lire.

Le **lineage** représente les dépendances entre les jeux de données. Le graphe construit à partir de `source()` et de `ref()` permet de répondre à deux questions courantes. D’où vient ce chiffre ? Quels modèles seraient affectés si une colonne amont changeait ?

Dans `models/stg_orders.yml`, ajoute une description au même niveau que `columns:` et conserve les tests existants.

```yaml
    description: Une ligne par commande, avec un statut normalisé en minuscules.
```

## Exercice

Documente le grain de `orders_by_status` et la signification de `order_count`. Affiche la documentation, puis identifie le parent direct du modèle et la source qu’il utilise indirectement.

### Corrigé

Crée `models/orders_by_status.yml`.

```yaml
version: 2

models:
  - name: orders_by_status
    description: Une ligne par statut de commande normalisé.
    columns:
      - name: order_count
        description: Nombre de commandes qui ont ce statut.
```

Reconstruis les modèles pour que leurs relations soient disponibles, puis génère et sers la documentation locale.

```bash
dbt build --select +orders_by_status
dbt docs generate
dbt docs serve --host 127.0.0.1 --port 8080
```

Dans le navigateur, ouvre `http://127.0.0.1:8080`. La fiche du modèle doit afficher la description de `order_count`. Dans le graphe, remonte de `orders_by_status` à `stg_orders`, puis à `incoming.orders`. Si le port est déjà utilisé, choisis-en un autre et ouvre l’adresse correspondante. Arrête le serveur avec `Ctrl+C` avant de poursuivre dans le terminal. [Commandes de documentation dbt](https://docs.getdbt.com/reference/commands/cmd-docs)

[Précédent](06_tests.md) · [Plan](00_plan.md) · [Suite · Réutiliser du SQL avec une macro](08_macros.md)
