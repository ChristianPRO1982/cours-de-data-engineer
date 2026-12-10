# 06 · Corrigés commentés

## 01 · Glossaire et vocabulaire contrôlé

1. « Présenter son permis » renvoie à `C-TITRE`. Dans le tableau, il s’agit du document. Si la source ne fournit que « permis », les deux sens restent possibles dans ce catalogue. On peut proposer les deux concepts à la personne qui indexe ou laisser l’entrée à désambiguïser.
2. La liaison de `DOC-PRATIQUE` conserve `C-PRATIQUE`. Le renommage du relevé change le libellé affiché du même concept. La note de portée de `C-CODE` guide sa sélection en précisant qu’il s’applique aux documents directement consacrés à l’épreuve théorique. [Revoir le glossaire](01_glossaire.md)

## 02 · Taxonomie

1. Les enfants directs de `C-EXAMENS` sont `C-EX-CONDUITE` et `C-EX-LANGUE`. Le parcours vers `C-CODE` suit deux liens, de `C-EXAMENS` à `C-EX-CONDUITE`, puis de `C-EX-CONDUITE` à `C-CODE`.
2. La nouvelle ligne ouvre le chemin `C-DEM-CONDUITE → C-EX-CONDUITE → C-CODE`. Le concept de l’épreuve du code conserve un seul identifiant, `C-CODE`. La variante ajoute un parent à `C-EX-CONDUITE`, dont la branche reste partagée. [Revoir la taxonomie](02_taxonomie.md)

## 03 · Thésaurus

1. « code » correspond au `skos:altLabel` de `C-CODE`. Le moteur retrouve `DOC-CODE` parce que cette fiche est indexée avec ce concept. Si l’expansion est activée, le moteur suit `skos:related` de `C-CODE` à `C-PRATIQUE`, puis propose `DOC-PRATIQUE`, indexée avec `C-PRATIQUE`.
2. Le lien de `C-CODE` vers `C-EX-CONDUITE` est `skos:broader`. Le moteur atteint `C-TITRE` après deux sauts RT, via `C-PRATIQUE`. Ce parcours utilise les deux liens éditoriaux existants. Pour conclure à un lien RT direct à partir de ces deux liens, il faudrait une relation transitive. [Revoir le thésaurus](03_thesaurus.md)

## 04 · Ontologie

1. L’extrait déclare `Code` de type `EpreuveTheorique` et `EpreuveTheorique` comme sous-classe de `EpreuveReference`. Ces deux énoncés suffisent pour déduire le type `EpreuveReference` de `Code`. La propriété de prérequis n’intervient pas dans cette déduction.
2. B présente un justificatif de réussite daté après le passage pratique. Dans ce contrôle fictif, ses pièces conduisent au verdict « non conforme ». La possibilité d’une réussite antérieure reste ouverte en dehors du relevé. Pour C, le dossier ne fournit aucune date de réussite à comparer, d’où « indéterminé ». À dates égales, la condition de stricte antériorité échoue et le contrôle donne « non conforme ».
3. Vérifier que les sources parlent du même passage et que les deux dates désignent le même événement. Le 6 mars pourrait désigner le chargement du résultat. Dans le scénario, une pièce de l’émetteur habilité peut attester le résultat après vérification de son origine et de son contenu. [Revoir l’ontologie](04_ontologie.md)

## 05 · Graphe de connaissances

1. La requête sélectionne les réussites au code accompagnées d’une pièce, puis renvoie leurs dates. Le passage `CODE-B` satisfait ces critères. Le triplet `ex:CODE-B ex:justifiePar ex:PIECE-CODE-B` mène au justificatif. La date de la pratique de B, nécessaire au verdict, figure ailleurs dans le graphe sur `PR-B`.
2. `PR-C` documente un passage pratique de C le 20 mars 2026 avec la pièce `PIECE-PR-C`. L’absence de C dans le résultat indique qu’aucune réussite documentée au code ne correspond à la requête dans ce jeu de données. Le résultat du code de C reste inconnu. Avec une seconde pièce distincte reliée à `CODE-A` par `ex:justifiePar`, la requête renverrait deux lignes pour A, avec deux valeurs différentes dans la colonne `piece`.
3. Le 5 mars est la date du passage `CODE-A`. Le 6 est sa date d’enregistrement dans l’export. En suivant `prov:wasGeneratedBy` jusqu’à l’activité puis `prov:used` jusqu’aux entrées, on retrouve le type déclaré `TypeCode-v1` et l’axiome `AxiomeTypes-v1`. Il faut réévaluer la conclusion avec les versions applicables de ces prémisses. [Revoir le graphe de connaissances](05_graphe-de-connaissances.md)

[Plan de lecture](00_plan.md)
