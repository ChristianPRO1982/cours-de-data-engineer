# Corrigé · Retrouver les prémisses d’un type

[Lire le cours](../../../cours/organisation-des-connaissances/modelisation-semantique/04_ontologie.md)

**Bonne réponse** · D

- **A. Fausse.** Le type se déduit uniquement après avoir validé le dossier d’un candidat. Le raisonnement porte sur l’épreuve de référence, indépendamment des pièces d’un dossier individuel.
- **B. Fausse.** Le lien de prérequis suffit à déduire le type, sans utiliser de classe. Dans cet extrait, la propriété de prérequis ne déclare pas de type.
- **C. Fausse.** Le type EpreuveTheorique suffit, même sans lien entre les deux classes. Le modèle a besoin de l’axiome qui relie EpreuveTheorique à EpreuveReference.
- **D. Juste.** Le type déclaré de Code et l’axiome de sous-classe suffisent. Code hérite du type plus général par l’axiome. Le prérequis ne participe pas à cette inférence.

[Question suivante](04_ontologie_quiz_02.md)
