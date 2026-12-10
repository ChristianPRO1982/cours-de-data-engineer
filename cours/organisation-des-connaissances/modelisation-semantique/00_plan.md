# Glossaire, taxonomie, thésaurus, ontologie et graphe de connaissances

Ce cours complète un cursus de data engineering. Il suppose de savoir lire des tables, des clés et des jointures. Prévois 60 à 90 minutes pour lire les cinq chapitres et répondre aux questions. Les données, les schémas et les résultats commentés figurent dans les chapitres.

## Le catalogue fictif

Une équipe maintient un catalogue de documents français. Elle veut harmoniser les termes employés par ses sources, proposer une navigation par sujet, améliorer la recherche et relier les résultats d’examens à leurs justificatifs.

Dans le catalogue fictif, la collection **Documents français** contient une rubrique **Examens**, puis **Examens liés à la conduite**, où figurent l’**épreuve du code** et l’**épreuve pratique du permis**. Le scénario adopte une convention pédagogique fictive qui ne décrit pas le droit français. Pour qu’un dossier soit conforme au contrôle du scénario, il doit présenter un justificatif de réussite au code daté strictement avant l’épreuve pratique. Les dossiers, pièces et dates du cours sont inventés.

En suivant le même exemple, tu sauras choisir une représentation selon la question posée. Une définition aide à comprendre un terme, une classification à trouver une catégorie, une association à explorer des documents proches, une ontologie à donner un sens formel aux relations et un graphe à interroger des faits reliés à leurs sources.

## Parcours de lecture

| Chapitre | Ce que tu sauras expliquer | Ce que tu pourras vérifier dans le support |
| --- | --- | --- |
| [01 · Glossaire et vocabulaire contrôlé](01_glossaire.md) | La différence entre terme, concept et définition, et le rôle d’un identifiant stable | Deux sens de « permis » dans la table des concepts et un renommage qui conserve l’identifiant |
| [02 · Taxonomie](02_taxonomie.md) | Comment naviguer du général au spécifique et ce qu’implique une polyhiérarchie | Le chemin vers le code à partir d’une table parent-enfant et deux chemins vers un même concept |
| [03 · Thésaurus](03_thesaurus.md) | Comment distinguer une variante de libellé, un lien hiérarchique et une association | Les relations d’un extrait SKOS et les résultats d’une recherche avant et après expansion |
| [04 · Ontologie](04_ontologie.md) | Comment distinguer classe, individu, propriété et axiome, puis lire une inférence et un contrôle de dates | Le type déduit pour l’épreuve du code et les trois verdicts du contrôle fictif |
| [05 · Graphe de connaissances](05_graphe-de-connaissances.md) | Comment lire des triplets et retrouver les résultats d’examen et leurs sources | Les deux lignes renvoyées par la requête et les pièces qui justifient chaque ligne |

Deux questions terminent chaque chapitre. Après ta lecture, tu peux confronter tes réponses aux [corrigés commentés](06_corriges.md).

## Repères pour la synthèse

L’infographie présente les cinq notions dans un ordre de découverte. Dans un système réel, ces représentations peuvent coexister. Un catalogue peut déjà employer une taxonomie et un graphe de documents, tandis qu’un autre service partage le même thésaurus. Le choix dépend des usages et des données disponibles.

![Synthèse des cinq formes d’organisation des connaissances](KOS%20-%20summary.png)

Le cours s’appuie sur quatre recommandations du W3C. SKOS fournit un vocabulaire pour représenter des systèmes d’organisation des connaissances comme les taxonomies et les thésaurus. RDF définit le modèle de triplets utilisé dans les exemples. OWL 2 donne un sens formel aux axiomes du domaine, et SPARQL sert à interroger les données RDF. [Référence SKOS](https://www.w3.org/TR/skos-reference/) · [Concepts RDF 1.1](https://www.w3.org/TR/rdf11-concepts/) · [Présentation d’OWL 2](https://www.w3.org/TR/owl-overview/) · [Langage de requête SPARQL 1.1](https://www.w3.org/TR/sparql11-query/)
