# 03 · Inventorier les données personnelles

**Objectif.** Identifier les données qui se rapportent à une personne et retrouver leurs copies jusqu’aux sorties du pipeline.

## Préparer les données fictives

Copiez ces deux blocs dans des fichiers UTF-8 dans le dossier de pratique. Le premier grain est une ligne par salarié et le second une ligne par service effectué. Le domaine `example.invalid` est réservé aux exemples.

`employees.csv`

```csv
employee_id,site_code,display_name,email,end_date
E01,NORTH,Salarié 01,e01@example.invalid,
E02,SOUTH,Salarié 02,e02@example.invalid,2020-01-15
E03,NORTH,Salarié 03,e03@example.invalid,2020-01-14
```

`shifts.csv`

```csv
shift_id,employee_id,shift_date,hours_worked
S01,E01,2025-01-03,8
S02,E02,2020-01-10,7
S03,E03,2020-01-10,6
```

## Exercice · suivre l’identité et les copies

Pour chaque champ, relevez le sens, le type, la finalité, le caractère personnel, le rôle autorisé et la destination. Ajoutez le chemin temporaire du fichier sur le poste, le stage, les tables RAW, les vues STAGING et les tables MARTS. Repérez aussi les colonnes utilisées pour joindre, filtrer ou purger.

**Corrigé.** Le nom et le courriel sont des attributs directement identifiants. `employee_id` permet de rapprocher les services et la dimension avec la fiche salarié. Son affichage mérite un contrôle même lorsque le courriel est masqué. `hours_worked` décrit une personne dans le fichier de services et dans un total mensuel par salarié. `site_code` sert au filtrage par site. `end_date` déclenche le calcul de conservation. Les noms de fichiers du jeu sont techniques. Si un nom de fichier ou un export contient une identité, ajoutez-le à l’inventaire. [Définitions du RGPD, article 4](https://eur-lex.europa.eu/eli/reg/2016/679/oj)

[Précédent](02_veille-reglementaire.md) · [Plan](00_plan.md) · [Suite · Chargement](04_chargement-et-transformations.md)
