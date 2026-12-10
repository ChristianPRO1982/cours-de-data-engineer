# 05 · Graphe de connaissances

Un **graphe de connaissances**, ou *knowledge graph*, représente des entités et les relie par des relations nommées. Il permet d’explorer des chemins entre des faits, des concepts et des documents. Dans ce cours, le graphe s’appuie sur RDF. Il reprend les passages des trois candidats et les relie aux pièces qui les documentent. Le catalogue peut également relier `DOC-CODE` au concept `C-CODE` pour la recherche documentaire.

## Lire les faits et leur provenance

En RDF, une assertion peut être représentée par un triplet **sujet, prédicat, objet**. La relation va du sujet vers l’objet. Un objet peut être l’identifiant d’une ressource, comme `PIECE-CODE-A`, ou un littéral, comme une date. Deux sources peuvent publier des triplets sur le même sujet. L’équipe conserve la provenance des assertions pour savoir sur quoi elle fonde sa décision. [Concepts et syntaxe abstraite de RDF 1.1](https://www.w3.org/TR/rdf11-concepts/)

```text
                          ┌── concerne ────▶ Code
                          ├── candidat ────▶ Candidat-A
CODE-A (passage du code) ──┼── résultat ────▶ Reussi
                          ├── date ────────▶ 2026-03-05
                          └── justifié par ─▶ PIECE-CODE-A
```

| Sujet | Prédicat | Objet | Lecture |
| --- | --- | --- | --- |
| `CODE-A` | `concerne` | `Code` | Le passage porte sur l’épreuve théorique de référence |
| `CODE-A` | `candidat` | `Candidat-A` | Le passage est relié au candidat A |
| `CODE-A` | `resultat` | `Reussi` | Le résultat du passage est enregistré comme une réussite |
| `CODE-A` | `date` | `2026-03-05` | Le passage où A a réussi le code a eu lieu à cette date |
| `CODE-A` | `justifiePar` | `PIECE-CODE-A` | La source de l’enregistrement est la pièce A |

Une fiche de préparation et une pièce de résultat jouent des rôles différents dans le graphe. `DOC-CODE` est indexée par le sujet `C-CODE`. Elle aide à trouver de la documentation sur l’examen. Le lien `justifiePar` permet de retrouver `PIECE-CODE-A`, référencée comme justificatif du passage `CODE-A`. Pour retenir la réussite comme attestée, l’équipe doit encore disposer du relevé de vérification de la pièce. L’extrait qui suit contient uniquement les passages et les références aux pièces, le sous-ensemble nécessaire à la requête.

## Interroger les réussites documentées

Voici toutes les données du graphe utilisé par la requête. Chaque bloc Turtle regroupe les prédicats d’un passage. Les deux passages du code portent un résultat de réussite. Les trois passages pratiques enregistrent la date et la pièce qui atteste le passage.

```turtle
@prefix ex: <https://example.org/catalogue-fictif/> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

# Réussites au code documentées
ex:CODE-A ex:candidat ex:Candidat-A ;
    ex:concerne ex:Code ;
    ex:resultat ex:Reussi ;
    ex:date "2026-03-05"^^xsd:date ;
    ex:justifiePar ex:PIECE-CODE-A .

ex:CODE-B ex:candidat ex:Candidat-B ;
    ex:concerne ex:Code ;
    ex:resultat ex:Reussi ;
    ex:date "2026-03-15"^^xsd:date ;
    ex:justifiePar ex:PIECE-CODE-B .

# Passages pratiques documentés
ex:PR-A ex:candidat ex:Candidat-A ;
    ex:concerne ex:Pratique ;
    ex:date "2026-03-12"^^xsd:date ;
    ex:justifiePar ex:PIECE-PR-A .

ex:PR-B ex:candidat ex:Candidat-B ;
    ex:concerne ex:Pratique ;
    ex:date "2026-03-10"^^xsd:date ;
    ex:justifiePar ex:PIECE-PR-B .

ex:PR-C ex:candidat ex:Candidat-C ;
    ex:concerne ex:Pratique ;
    ex:date "2026-03-20"^^xsd:date ;
    ex:justifiePar ex:PIECE-PR-C .
```

La requête SPARQL cherche cinq triplets pour un même passage. Les motifs `ex:concerne ex:Code` et `ex:resultat ex:Reussi` sélectionnent les réussites au code enregistrées. Les autres motifs récupèrent le candidat, la date et l’identifiant de la pièce référencée. Comme dans une jointure, réutiliser le même sujet `?passage` relie les faits à une même clé. Le graphe interrogé ne contient aucun résultat d’authentification des pièces. [SPARQL 1.1, motifs de graphe et résultats de requête](https://www.w3.org/TR/sparql11-query/)

```sparql
PREFIX ex: <https://example.org/catalogue-fictif/>

SELECT ?candidat ?date ?piece
WHERE {
  ?passage ex:concerne ex:Code ;
           ex:resultat ex:Reussi ;
           ex:candidat ?candidat ;
           ex:date ?date ;
           ex:justifiePar ?piece .
}
ORDER BY ?candidat
```

| candidat | date | piece |
| --- | --- | --- |
| `ex:Candidat-A` | `2026-03-05` | `ex:PIECE-CODE-A` |
| `ex:Candidat-B` | `2026-03-15` | `ex:PIECE-CODE-B` |

B apparaît parce que sa réussite au code est documentée. La requête ne compare pas sa date à celle du passage pratique. Pour appliquer la convention fictive du chapitre précédent, il faut aussi retrouver le passage pratique du même candidat et comparer les dates. Pour C, le graphe documente le passage pratique avec `PIECE-PR-C`. Aucun passage du code ne correspond au motif de la requête. Le résultat laisse la réussite au code de C indéterminée.

La requête produit une ligne par correspondance du motif et affiche seulement le candidat, la date et la pièce. Sur ce jeu, chaque réussite a une seule pièce. Avec des passages répétés ou plusieurs pièces par résultat, un candidat peut apparaître plusieurs fois. Deux passages distincts peuvent même produire deux lignes identiques si les trois colonnes affichées ont les mêmes valeurs.

## Suivre les dates et la provenance

| Repère temporel | Valeur dans le relevé complémentaire | Ce que la valeur permet de savoir |
| --- | --- | --- |
| Date du fait | 5 mars 2026 | Date du passage `CODE-A` qui figure sur la pièce |
| Date d’enregistrement | 6 mars 2026 | Date à laquelle l’export a intégré le résultat de A |
| Période de validité | Du 1er au 31 mars 2026, bornes incluses | Période d’application de la version de mars de la convention fictive de contrôle |
| Date de vérification | 9 mars 2026 | Date du contrôle de l’émetteur, de l’identité du passage et du contenu de `PIECE-CODE-A` |

Le relevé complémentaire résout le cas des 5 et 6 mars. L’export enregistre le 6 mars un passage qui a eu lieu le 5. Pour rejouer le contrôle sur le passage pratique du 12 mars, le catalogue identifie la version de la règle applicable à cette date et les pièces examinées. Si une correction arrive après coup, les dates de l’événement et de l’enregistrement permettent de distinguer ce qui s’est produit de ce que le système savait au moment du contrôle.

La **traçabilité des transformations**, ou *data lineage*, relie un résultat aux entrées et à l’activité qui l’a produit. Voici comment PROV-O peut documenter l’inférence du chapitre 4 si le catalogue décide de la stocker. Les identifiants ci-dessous désignent des enregistrements versionnés du type déclaré, de l’axiome et du type déduit. [W3C, recommandation PROV-O](https://www.w3.org/TR/prov-o/)

```turtle
@prefix ex: <https://example.org/catalogue-fictif/> .
@prefix prov: <http://www.w3.org/ns/prov#> .

ex:TypeCode-v1 a prov:Entity .       # Code est une EpreuveTheorique
ex:AxiomeTypes-v1 a prov:Entity .   # EpreuveTheorique est une sous-classe d'EpreuveReference

ex:CalculTypes-v1 a prov:Activity ;
    prov:used ex:TypeCode-v1, ex:AxiomeTypes-v1 .

ex:TypeDeduitCode-v1 a prov:Entity ;  # Code est une EpreuveReference
    prov:wasGeneratedBy ex:CalculTypes-v1 .
```

Le chemin du résultat vers l’activité et ses entrées permet de désigner les conclusions à réévaluer si le type déclaré ou l’axiome change. Par exemple, si une version de l’ontologie retire l’axiome de sous-classe, cette justification disparaît. Il faut recalculer la conclusion à partir des prémisses encore valides. Une autre prémisse pourrait éventuellement justifier le même type.

## Piloter l’exploration du graphe

Ce relevé de recherche complète les deux fiches du chapitre 3. Le catalogue contient aussi `DOC-TITRE`, indexé par `C-TITRE`. Le texte de `DOC-PRATIQUE` mentionne le titre de conduite et permet de relever le concept `C-TITRE` pendant la recherche.

| Stratégie | Chemin possible depuis `C-CODE` | Limite choisie pour cet exemple |
| --- | --- | --- |
| Parcours taxonomique | Remonter à `C-EX-CONDUITE` pour situer le sujet | Un lien `skos:broader` |
| Parcours associatif | Suivre la relation publiée vers `C-PRATIQUE` et trouver `DOC-PRATIQUE` | Un saut `skos:related` |
| Expansion documentaire | Repérer `C-TITRE` dans le texte de `DOC-PRATIQUE`, puis retrouver `DOC-TITRE` | Une passe d’extraction et au plus une fiche ajoutée |

Le moteur retient trois fiches au maximum. Il classe d’abord la correspondance directe, puis la suggestion fondée sur une relation éditoriale, puis la suggestion issue du contenu. Dans ce relevé, cela donne `DOC-CODE`, `DOC-PRATIQUE` et `DOC-TITRE`, chacun accompagné de son chemin d’accès. Une recherche de type GraphRAG peut utiliser ces chemins pour sélectionner des documents à donner à un assistant, avec leurs références pour permettre au lecteur de vérifier la réponse.

## Ouverture data engineering

Dans une base relationnelle, les tables `concepts`, `libelles`, `definitions` et `relations` peuvent partager les identifiants du catalogue. On peut contrôler l’existence des références, l’unicité des liens et les cycles dans la hiérarchie. En RDF, on publie ces relations sous forme de triplets. Dans un graphe de propriétés, une relation peut porter directement des attributs, par exemple la date de révision d’un lien éditorial.

Lorsqu’une inférence est souvent demandée, on peut la **matérialiser**, c’est-à-dire la calculer à l’avance et la stocker. Un calcul à la demande utilise le modèle chargé au moment de la requête. Une matérialisation accélère certaines lectures et demande de versionner les entrées, d’identifier les résultats affectés par une correction et de les recalculer.

## Infographie

![Fiche 5 sur le graphe de connaissances](KOS%20-%20fiche%205.png)

## Questions de compréhension

1. Pourquoi le candidat B figure-t-il dans le résultat SPARQL malgré son verdict au chapitre précédent ? Quel triplet permet de retrouver sa pièce de réussite au code ?
2. Que peut-on établir sur C à partir du graphe et du résultat de la requête ? Si une deuxième pièce justifiait `CODE-A`, combien de lignes la requête renverrait-elle pour A ?
3. Le relevé donne deux dates pour le résultat de A, le 5 et le 6 mars. À quoi correspondent-elles ? Quelles entrées faut-il retrouver pour réévaluer le type inféré de `Code` si l’axiome change ?

[Plan de lecture](00_plan.md) · [Corrigé](06_corriges.md#05--graphe-de-connaissances)
