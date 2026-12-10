# 01 · Glossaire et vocabulaire contrôlé

Un **terme** est une expression comme « permis ». Un **concept** est le sens que le catalogue choisit d’identifier. Une **définition** explique ce sens au lecteur. Le glossaire réunit des termes et leurs définitions. Le vocabulaire contrôlé fixe les libellés à utiliser, par exemple pour indexer une fiche ou proposer une suggestion de recherche.

## Distinguer les deux sens de « permis »

| Identifiant | Libellé préféré | Forme rencontrée | Définition dans le catalogue fictif |
| --- | --- | --- | --- |
| `C-CODE` | Épreuve du code | code | Épreuve théorique du parcours de conduite représenté dans le catalogue |
| `C-PRATIQUE` | Épreuve pratique du permis | permis, dans « passer le permis » | Épreuve de conduite représentée dans le catalogue |
| `C-TITRE` | Titre de conduite | permis, dans « présenter son permis » | Document qui matérialise l’autorisation de conduire dans le scénario |

Le mot « permis » apparaît dans deux emplois. Pour indexer « fiche de préparation pour passer le permis », le contexte indique `C-PRATIQUE`. Pour « copie du titre à présenter », le contexte indique `C-TITRE`. Si une source fournit le mot seul, le catalogue peut exposer les deux choix ou laisser l’entrée à désambiguïser. Une variante validée comme « code » peut, elle, servir de libellé alternatif à `C-CODE` dans le périmètre de ce catalogue.

Une **note de portée** précise quand employer un concept. Pour `C-CODE`, la note peut indiquer « Utiliser pour les documents directement consacrés à l’épreuve théorique du scénario. » La définition explique ce que désigne le concept. La note guide une décision d’indexation.

## Conserver plusieurs définitions

Un même concept peut avoir une définition courte pour la recherche et une définition plus précise pour l’indexation. Dans le catalogue fictif, les deux textes suivants couvrent la même épreuve et partagent l’identifiant `C-CODE`.

| Source de la définition | Public | Définition |
| --- | --- | --- |
| Fiche de préparation `DOC-CODE` | Lecteurs du catalogue | Épreuve théorique du parcours de conduite |
| Guide d’indexation du catalogue | Équipe qui classe les documents | Épreuve de référence du volet théorique, à laquelle le catalogue rattache les passages datés et leurs résultats |

Une table de définitions peut conserver une ligne par texte avec l’identifiant du concept, la langue, la source et le public. Le catalogue choisit ensuite le texte à afficher. Si deux définitions semblent couvrir des réalités différentes, l’équipe vérifie leur périmètre avant de confirmer l’identifiant partagé.

## Suivre un renommage

L’équipe renomme « Épreuve pratique du permis » en « Épreuve de conduite » pour un test éditorial. Le sens et le périmètre de l’entrée restent les mêmes pendant ce test.

| Relevé du catalogue | Identifiant du concept | Libellé affiché | Concept lié à la fiche `DOC-PRATIQUE` |
| --- | --- | --- | --- |
| Avant la modification | `C-PRATIQUE` | Épreuve pratique du permis | `C-PRATIQUE` |
| Après la modification | `C-PRATIQUE` | Épreuve de conduite | `C-PRATIQUE` |

La liaison entre la fiche et le concept utilise l’identifiant. Le changement de texte se répercute sur l’affichage et la liaison reste valide. Avec un libellé utilisé comme clé, un renommage exigerait aussi de modifier les références et les libellés identiques pourraient créer des ambiguïtés. Les chapitres suivants reprennent « Épreuve pratique du permis », le libellé initial.

Dans une intégration de données, on peut stocker une ligne par concept et, dans une autre table, une ligne par libellé et par langue. On conserve ainsi la provenance d’une variante locale tout en publiant un libellé préféré commun. Par exemple, la forme « code » peut être relevée dans `DOC-CODE` et rattachée à `C-CODE` après validation éditoriale.

## Infographie

![Fiche 1 sur le glossaire et le vocabulaire contrôlé](KOS%20-%20fiche%201.png)

## Questions de compréhension

1. Quel concept faut-il attribuer à « présenter son permis » dans le catalogue ? Que faire si la source fournit seulement « permis » ?
2. Pendant le test de renommage, quelle valeur reste dans la liaison entre `DOC-PRATIQUE` et le concept ? À quoi servirait une note de portée pour `C-CODE` ?

[Plan de lecture](00_plan.md) · [Chapitre suivant](02_taxonomie.md) · [Corrigé](06_corriges.md#01--glossaire-et-vocabulaire-contrôlé)
