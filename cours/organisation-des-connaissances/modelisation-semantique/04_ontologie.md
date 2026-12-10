# 04 · Ontologie

Une ontologie décrit formellement les catégories d’entités d’un domaine et les relations qui les relient. Dans le catalogue fictif, elle permet d’exprimer « l’épreuve pratique exige l’épreuve du code comme prérequis ». La relation a un sens propre et une direction. Elle répond à une autre question que le classement hiérarchique ou l’association du thésaurus.

## Identifier ce que décrit le modèle

| Élément | Rôle | Exemple |
| --- | --- | --- |
| Classe | Catégorie dont des individus peuvent être membres | `EpreuveTheorique`, `EpreuveReference`, `Passage` |
| Individu | Entité identifiée du domaine | `Code`, modèle de l’épreuve du code, ou `CODE-A`, passage du candidat A |
| Propriété d’objet | Relation entre deux entités | `exigeReussitePrealable`, qui lie deux épreuves de référence |
| Propriété de données | Relation entre une entité et une valeur | `date`, qui relie un passage à une date |
| Axiome | Énoncé formel qui contribue au sens du modèle | Toute épreuve théorique est une épreuve de référence |
| Inférence | Conclusion qui découle des axiomes et des faits | `Code` est une épreuve de référence |

Le concept documentaire `C-CODE` sert à indexer des fiches sur le sujet. L’individu `Code` représente l’épreuve de référence que les candidats peuvent passer. Un passage, comme `CODE-A`, décrit un événement individuel, avec un candidat, une date et un justificatif. Cette distinction permet de relier plusieurs passages à la même épreuve et plusieurs documents au même sujet.

## Lire un axiome et sa conséquence

L’extrait déclare des classes et une propriété en OWL 2. `rdfs:subClassOf` s’applique aux classes et `a` sert à déclarer le type d’une ressource. L’obligation représentée par `exigeReussitePrealable` est propre au scénario fictif et ne décrit pas le droit français.

```turtle
@prefix ex: <https://example.org/catalogue-fictif/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .

ex:EpreuveReference a owl:Class .
ex:EpreuveTheorique a owl:Class ;
    rdfs:subClassOf ex:EpreuveReference .
ex:EpreuvePratique a owl:Class ;
    rdfs:subClassOf ex:EpreuveReference .

ex:exigeReussitePrealable a owl:ObjectProperty .

ex:Code a ex:EpreuveTheorique .
ex:Pratique a ex:EpreuvePratique ;
    ex:exigeReussitePrealable ex:Code .
```

| Lecture | Énoncé |
| --- | --- |
| Fait déclaré | `Code` est une `EpreuveTheorique` |
| Axiome déclaré | Toute `EpreuveTheorique` est une `EpreuveReference` |
| Type déduit | `Code` est une `EpreuveReference` |
| Prérequis déclaré | `Pratique` exige une réussite préalable à `Code` |

Le type déduit découle de l’appartenance à une sous-classe. Le lien de prérequis, lui, est déclaré dans l’extrait. Il ne rend pas à lui seul un dossier conforme et ne compare aucune date. En OWL, l’absence d’un fait dans les données laisse en principe la possibilité que ce fait soit vrai. C’est l’hypothèse du monde ouvert. [Introduction à OWL 2, types, sous-classes et monde ouvert](https://www.w3.org/TR/owl2-primer/)

## Assertions, preuves et inférences

Une assertion est un énoncé enregistré avec sa source. Un justificatif est un élément que l’équipe peut examiner pour retenir cet énoncé. Pour les résultats du scénario, l’équipe juge une pièce suffisante lorsqu’elle a vérifié son émetteur habilité, identifié sans ambiguïté le passage et confirmé que la pièce indique bien la date et le résultat enregistrés.

| Qualification | Ce qu’elle indique | Exemple du catalogue |
| --- | --- | --- |
| Déclaré | Une source affirme quelque chose | Le candidat A déclare avoir réussi le code le 5 mars |
| Attesté | Une pièce contrôlée satisfait les critères documentaires | L’équipe vérifie que `PIECE-CODE-A` atteste cette réussite pour `CODE-A` |
| Inféré | Une conclusion suit de prémisses et d’un axiome | `Code` appartient à `EpreuveReference` par héritage de type |
| Inconnu | Les éléments disponibles laissent la question ouverte | Le dossier de C ne renseigne pas sa réussite au code |
| Contesté | Des assertions incompatibles restent à examiner | Deux sources donnent des dates différentes pour le même passage |

Ces qualifications répondent à des questions différentes. La réussite de A peut être à la fois déclarée par le candidat et attestée par l’émetteur. Une conclusion peut être correctement inférée à partir de prémisses dont la source reste à vérifier. Le lien vers une pièce permet de retrouver son contenu et de retracer la vérification.

## Choisir le mécanisme de contrôle

| Mécanisme | Question posée dans le scénario | Outil possible |
| --- | --- | --- |
| Ontologie | À quel type appartient `Code` selon les axiomes et les types déclarés ? | OWL pour la représentation formelle et le raisonnement |
| Validation des données | Le champ date d’un passage est-il présent et du type attendu dans les données soumises au contrôle ? | SHACL pour un graphe RDF, ou une contrainte SQL pour des tables |
| Règle métier | Quel verdict appliquer au dossier selon les pièces et les dates disponibles ? | Pseudocode, SQL ou moteur de règles |

Un passage peut être bien formé et documenté tout en menant à un verdict « non conforme ». Une date de réussite postérieure au passage pratique peut avoir le bon type et faire échouer la comparaison métier. [W3C, introduction à OWL 2](https://www.w3.org/TR/owl2-primer/) · [W3C, recommandation SHACL](https://www.w3.org/TR/shacl/)

## Contrôler les justificatifs d’un dossier

La convention fictive demande une réussite au code documentée **strictement avant** la date du passage pratique. Le contrôle porte sur les pièces présentées dans ce relevé. Chaque dossier contient une date de passage pratique et au plus un justificatif daté de réussite au code. Quand un justificatif de réussite est fourni, on compare les deux dates calendaires. En l’absence de justificatif, le contrôle ne dispose pas de la date à comparer.

| Candidat fictif | Pratique, date et pièce | Réussite au code, date et pièce |
| --- | --- | --- |
| `Candidat-A` | 12 mars 2026 · `PIECE-PR-A` | 5 mars 2026 · `PIECE-CODE-A` |
| `Candidat-B` | 10 mars 2026 · `PIECE-PR-B` | 15 mars 2026 · `PIECE-CODE-B` |
| `Candidat-C` | 20 mars 2026 · `PIECE-PR-C` | Aucune pièce dans le dossier |

```text
si le justificatif de réussite au code manque :
    verdict = "indéterminé"
sinon si date_réussite_code < date_passage_pratique :
    verdict = "conforme"
sinon :
    verdict = "non conforme"
```

| Candidat | Verdict sur les pièces | Lecture du contrôle |
| --- | --- | --- |
| `Candidat-A` | Conforme | Le 5 mars précède le 12 mars |
| `Candidat-B` | Non conforme | La réussite présentée est datée du 15 mars, après le passage du 10 mars |
| `Candidat-C` | Indéterminé | La date de réussite est inconnue dans le relevé |

La pièce versée par B ne permet pas de satisfaire la règle documentaire. Une éventuelle réussite antérieure reste hors du périmètre de ce relevé. Pour C, la pièce manque et la comparaison est impossible. Une égalité de dates donnerait « non conforme » selon la convention stricte du scénario. Ce relevé est le résultat du contrôle en pseudocode. L’inférence OWL, elle, établit l’appartenance de `Code` à `EpreuveReference`.

## Examiner un conflit documentaire

| Situation | Lecture | Suite dans le catalogue |
| --- | --- | --- |
| Le candidat et un export de suivi donnent respectivement le 5 et le 6 mars pour le même passage `CODE-A` | Les assertions sont incompatibles si elles désignent la même date de passage, qui est unique dans ce modèle | Conserver les deux assertions et examiner leurs sources |
| L’émetteur confirme la réussite de A, mais un export de suivi n’en contient aucune trace | L’export peut être incomplet ou relever d’un autre périmètre | Vérifier le périmètre de l’export avant de conclure |
| Un dossier est marqué « incomplet » le 7 mars puis « vérifié » le 9 mars | Les deux états peuvent se succéder | Conserver les dates auxquelles les états s’appliquent |
| Le dossier de C ne fournit aucune pièce pour le code | La réussite reste inconnue | Laisser la décision en attente d’éléments |

Un conflit entre sources peut être enregistré en attribuant chaque assertion à son auteur. Si on transforme les deux dates incompatibles en faits sur le même passage et que le modèle impose une date unique, on introduit une incohérence logique. L’enquête peut révéler que le 6 mars est une date d’enregistrement, tandis que le 5 mars est la date du passage. Lorsque les sources parlent bien du même fait, l’autorité dépend de la question. Dans le scénario, l’émetteur habilité atteste le résultat de l’épreuve, tandis que le service d’intégration peut attester la date de chargement dans le catalogue.

## Infographie

La fiche illustre le prérequis dans un autre domaine. Dans les deux exemples, lire séparément le lien déclaré, les conséquences logiques qui en découlent et le contrôle éventuel sur les faits observés.

![Fiche 4 sur l’ontologie](KOS%20-%20fiche%204.png)

## Questions de compréhension

1. Quels deux énoncés permettent de déduire que `Code` est une `EpreuveReference` ? Cette déduction utilise-t-elle la propriété `exigeReussitePrealable` ?
2. Pourquoi le contrôle fictif donne-t-il deux verdicts différents pour B et C ? Que donnerait-il pour une réussite documentée le même jour que le passage pratique ?
3. Le candidat A déclare une réussite le 5 mars et l’export affiche le 6 mars. Que faut-il vérifier avant de conclure à un conflit sur la date du passage ? Quelle source peut attester le résultat dans le scénario ?

[Plan de lecture](00_plan.md) · [Chapitre suivant](05_graphe-de-connaissances.md) · [Corrigé](06_corriges.md#04--ontologie)
