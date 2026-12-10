# 03 · Thésaurus

Un thésaurus documentaire est un vocabulaire contrôlé qui combine les libellés, les relations hiérarchiques et les associations utiles à la recherche. Dans le catalogue, il aide à retrouver la fiche `DOC-CODE` à partir de « code » et à ouvrir une piste vers `DOC-PRATIQUE`.

## Lire les relations

| Famille | Dans le catalogue | Dans SKOS |
| --- | --- | --- |
| Terminologique | « Épreuve du code » et « code » désignent `C-CODE` | `skos:prefLabel` pour le libellé préféré et `skos:altLabel` pour le libellé alternatif |
| Hiérarchique | Pour `C-CODE`, `C-EX-CONDUITE` est le concept plus général (BT, *Broader Term*) | `skos:broader` pointe du concept plus spécifique vers le plus général |
| Hiérarchique | Pour `C-EX-CONDUITE`, `C-CODE` est un concept plus spécifique (NT, *Narrower Term*) | `skos:narrower` exprime le lien inverse |
| Associative | `C-CODE` et `C-PRATIQUE` peuvent intéresser la même personne (RT, *Related Term*) | `skos:related` exprime une association symétrique sans inférence par transitivité |

Une variante de libellé est attachée à un concept. Une association relie deux concepts distincts. L’association entre les épreuves se lit dans les deux sens et n’exprime aucun ordre de passage. Elle n’est pas déclarée transitive. Si l’épreuve pratique est aussi associée au titre de conduite, il faut une justification documentaire distincte pour ajouter une association entre le code et le titre. Pour le parcours hiérarchique sur plusieurs niveaux, SKOS fournit `skos:broaderTransitive` en complément de `skos:broader`. [Référence SKOS, sections sur les libellés et les relations sémantiques](https://www.w3.org/TR/skos-reference/)

Un parent commun explique la proximité dans le classement. Pour ajouter une relation RT, l’équipe documente un usage précis. Ici, depuis une fiche de préparation au code, proposer la fiche de préparation à l’épreuve pratique aide à découvrir l’autre partie du parcours fictif. Le moteur peut ainsi justifier sa suggestion par un lien éditorial explicite.

## Lire un extrait SKOS

Turtle est une syntaxe textuelle pour lire et écrire des données RDF. Un préfixe comme `ex:` abrège un identifiant. Dans l’extrait, `a` indique le type de la ressource, `; ` poursuit la description du même sujet et `@fr` indique un libellé en français. `skos:ConceptScheme` représente ici le référentiel dans lequel les concepts sont publiés.

```turtle
@prefix ex: <https://example.org/catalogue-fictif/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

ex:Catalogue a skos:ConceptScheme .

ex:C-EX-CONDUITE a skos:Concept ;
    skos:inScheme ex:Catalogue ;
    skos:prefLabel "Examens liés à la conduite"@fr ;
    skos:narrower ex:C-CODE .

ex:C-CODE a skos:Concept ;
    skos:inScheme ex:Catalogue ;
    skos:prefLabel "Épreuve du code"@fr ;
    skos:altLabel "code"@fr ;
    skos:broader ex:C-EX-CONDUITE ;
    skos:related ex:C-PRATIQUE .

ex:C-PRATIQUE a skos:Concept ;
    skos:inScheme ex:Catalogue ;
    skos:prefLabel "Épreuve pratique du permis"@fr ;
    skos:broader ex:C-EX-CONDUITE .
```

Le lien `skos:narrower` est écrit pour montrer l’inverse du lien `skos:broader` de `C-CODE`. Dans le modèle SKOS, ces propriétés sont inverses l’une de l’autre. Un système qui ne calcule pas les relations implicites peut obtenir les enfants en cherchant les concepts dont le `skos:broader` pointe vers le parent. La même distinction entre triplet écrit et signification s’applique à la symétrie de `skos:related`. [Référence SKOS, relations sémantiques](https://www.w3.org/TR/skos-reference/)

## Comparer les résultats d’une recherche

| Fiche | Titre | Concept utilisé pour l’indexation |
| --- | --- | --- |
| `DOC-CODE` | Se préparer à l’épreuve théorique | `C-CODE` |
| `DOC-PRATIQUE` | Se préparer à l’épreuve pratique | `C-PRATIQUE` |

Le moteur fictif compare exactement « code » aux libellés de concepts et retrouve ensuite les fiches indexées avec le concept sélectionné. Quand l’expansion est activée, il suit un seul lien associatif et affiche la fiche liée comme suggestion.

| Mode | Résultat principal pour « code » | Suggestion |
| --- | --- | --- |
| Libellés préférés seulement | Aucun | Aucune |
| Libellés préférés et alternatifs | `DOC-CODE` via `C-CODE` | Aucune |
| Avec expansion aux concepts associés | `DOC-CODE` via `C-CODE` | `DOC-PRATIQUE` via `C-PRATIQUE` |

Le thésaurus donne au moteur les liens utilisables. Le choix de les suivre, la distance parcourue et l’affichage comme suggestion relèvent de la politique de recherche.

Supposons que l’équipe publie aussi l’association `C-PRATIQUE ↔ C-TITRE` pour orienter le lecteur vers des documents sur le titre. À partir de `C-CODE`, une profondeur de **un saut RT** rend `C-PRATIQUE` accessible. À **deux sauts RT**, le chemin passe par `C-PRATIQUE` et atteint aussi `C-TITRE`. Cette exploration suit deux liens publiés. Le thésaurus contient toujours les deux associations d’origine et aucun lien RT direct entre le code et le titre. Le moteur mémorise les concepts déjà visités pour éviter les allers-retours sur les liens symétriques.

## Infographie

![Fiche 3 sur le thésaurus](KOS%20-%20fiche%203.png)

## Questions de compréhension

1. Par quel chemin la recherche « code » retrouve-t-elle `DOC-CODE`, puis propose-t-elle `DOC-PRATIQUE` ?
2. Quel lien SKOS décrit `C-EX-CONDUITE` depuis `C-CODE` ? Si `C-PRATIQUE` est associé à `C-TITRE`, à quelle profondeur RT peut-on atteindre `C-TITRE` depuis `C-CODE` ? Ce chemin implique-t-il une association directe ?

[Plan de lecture](00_plan.md) · [Chapitre suivant](04_ontologie.md) · [Corrigé](06_corriges.md#03--thésaurus)
