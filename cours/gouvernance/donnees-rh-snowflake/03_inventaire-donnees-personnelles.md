# 03 — Inventorier les données personnelles

**Objectif.** Repérer ce qui identifie une personne, directement ou par rapprochement, et suivre toutes les copies jusqu’aux tables métier.

## Méthode

Ouvrez les en-têtes des deux fichiers locaux. `drivers.csv` contient 400 chauffeurs et 10 colonnes. `driver_shifts.csv` contient 25 951 services et 8 colonnes. Un service désigne une prise de poste. Pour chaque champ, relevez le sens métier, le type, le besoin d’accès, le caractère personnel, le tag envisagé et sa destination après transformation.

| Exemples | Raisonnement |
|---|---|
| `first_name`, `last_name`, `email`, `phone`, `birth_date`, `tlc_license_number` | Champs d’identité ou de contact. Relevez la catégorie de tag propre à chaque colonne |
| `driver_id` | Identifiant stable de jointure. Il permet de rattacher les activités au chauffeur, même lorsque le nom est masqué |
| `shift_id`, dates, dépôt, heures, courses, recettes | Les valeurs décrivent une activité individuelle grâce au lien avec le chauffeur |
| `_source_file`, `_loaded_at` | Métadonnées techniques de traçabilité dans ce jeu. Un fichier dont le nom contient une identité demanderait une analyse différente |
| `driver_name`, `is_active`, `tenure_years` | Données calculées qui décrivent toujours une personne |
| `DIM_DEPOT` | Référentiel de garages. La colonne dépôt devient une information sur une personne lorsqu’elle est portée par sa fiche chauffeur ou son service |

La pseudonymisation réduit l’exposition directe lorsque la clé et les moyens de rapprochement sont maîtrisés. Dans ce brief, gardez `driver_id` dans l’inventaire des données personnelles et étudiez les rapprochements possibles. [RGPD, article 4](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre1)

## Atelier

1. Dans la partie inventaire du registre, décrivez les 18 colonnes des CSV et les métadonnées ajoutées au chargement. Relevez les copies dans RAW, les vues STAGING et les tables MARTS.
2. Tracez le chemin de `driver_id` dans les deux flux et identifiez les champs utilisés par les politiques, les contrôles qualité et la purge.
3. Ajoutez la colonne calculée `MART_DRIVER_MONTHLY.driver_name`, puis le statut et l’ancienneté dans `DIM_DRIVER`. Notez quelles valeurs professionnelles restent visibles dans les lignes autorisées.
4. Comparez au [registre du dépôt](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/REGISTRE.md). Vérifiez où les catégories d’origine du contrat sont utilisées et où le dépôt ajoute la catégorie `donnee_professionnelle`.

## Exercice corrigé

**Suivez le téléphone et le nom complet. Où faut-il les chercher lors d’une revue ?**

Le téléphone passe de `drivers.csv` à `RAW.DRIVERS`, à la vue `STG_RH__DRIVERS`, puis à `DIM_DRIVER`. Le nom complet est construit dans `MART_DRIVER_MONTHLY` à partir de `first_name` et `last_name` de la dimension. Le contrôle doit inclure le nom calculé et les copies éventuelles dans des exports ou captures.

**Validation.** Pour une donnée choisie au hasard, vous pouvez citer sa source, où elle est consultable et quelles copies changent lors d’une purge.

[Plan](cours.md) · [Étape suivante — Chargement](04_chargement-et-transformations.md)
