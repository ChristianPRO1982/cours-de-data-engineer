# 05 · Graphe de connaissances

Un **graphe de connaissances**, ou *knowledge graph*, représente des entités et les relie par des relations nommées. Il permet d’explorer des chemins entre des faits, des concepts et des documents. Dans ce cours, le graphe s’appuie sur RDF. Il reprend les passages des trois candidats et les relie aux pièces qui les documentent. Le catalogue peut également relier `DOC-CODE` au concept `C-CODE` pour la recherche documentaire.

## Lire les faits et leur provenance

En RDF, un fait est représenté par un triplet **sujet, prédicat, objet**. La relation va du sujet vers l’objet. Un objet peut être l’identifiant d’une ressource, comme `PIECE-CODE-A`, ou un littéral, comme une date. Le prédicat `justifiePar` est défini pour le scénario. Il permet de retrouver la pièce qui documente un passage. [Concepts et syntaxe abstraite de RDF 1.1](https://www.w3.org/TR/rdf11-concepts/)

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
| `CODE-A` | `date` | `2026-03-05` | La réussite a été enregistrée à cette date de passage dans le scénario |
| `CODE-A` | `justifiePar` | `PIECE-CODE-A` | La source de l’enregistrement est la pièce A |

Une fiche de préparation et une pièce de résultat jouent des rôles différents dans le graphe. `DOC-CODE` est indexée par le sujet `C-CODE`. Elle aide à trouver de la documentation sur l’examen. `PIECE-CODE-A` justifie un fait observé, le passage `CODE-A`. L’extrait qui suit charge uniquement les passages et leurs liens de provenance, le sous-ensemble nécessaire à la requête.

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

La requête SPARQL cherche cinq triplets pour un même passage. Les motifs `ex:concerne ex:Code` et `ex:resultat ex:Reussi` sélectionnent les réussites au code. Les autres motifs récupèrent le candidat, la date et l’identifiant de la pièce. Comme dans une jointure, réutiliser le même sujet `?passage` relie les faits à une même clé. [SPARQL 1.1, motifs de graphe et résultats de requête](https://www.w3.org/TR/sparql11-query/)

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

## Infographie

![Fiche 5 sur le graphe de connaissances](KOS%20-%20fiche%205.png)

## Questions de compréhension

1. Pourquoi le candidat B figure-t-il dans le résultat SPARQL malgré son verdict au chapitre précédent ? Quel triplet permet de retrouver sa pièce de réussite au code ?
2. Que peut-on établir sur C à partir du graphe et du résultat de la requête ? Si une deuxième pièce justifiait `CODE-A), combien de lignes la requête renverrait-elle pour A ?

[Plan de lecture](00_plan.md) · [Corrigé](06_corriges.md#05--graphe-de-connaissances)
