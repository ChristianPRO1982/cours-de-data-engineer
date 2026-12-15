# RAG et graphe de connaissances

Le réseau d’ateliers fictif Soraine publie des fiches de lieux et des pages de services. L’équipe projet collecte ces pages pour répondre à deux besoins. Un assistant doit expliquer où faire réviser un vélo et citer une page. Une interface d’exploration doit permettre de partir d’un lieu et de voir les services qui y sont proposés.

Le **RAG**, ou génération augmentée par récupération, consiste ici à chercher des passages pertinents dans les pages collectées et à les fournir à un modèle qui rédige une réponse. Un **graphe de connaissances** représente des entités, comme des lieux et des services, et des relations entre elles. Le projet appelle ses couches **RAW**, **CORE** et **SERVING**.

## RAW — retrouver les captures

Les trois pages ont été capturées le 8 juin. Le relevé montre les chemins sur le site fictif et les phrases utiles au cas. Chaque capture conserve la page d’origine et sa date de collecte.

| Capture | Page | Passage dans la capture |
| --- | --- | --- |
| P1 | `/lieux/quai-nord` | « L’Atelier du Quai Nord propose la révision de vélos sur rendez-vous. » |
| P2 | `/services/revision-velo` | « La révision de vélos est proposée à l’Atelier Quai Nord. » |
| P3 | `/lieux/halle-est` | « La Halle Est accueille un service de location de vélos. » |

## CORE — partager les documents et les identités

L’équipe extrait le contenu des pages et garde pour chaque document son lien avec la capture. Le responsable de l’annuaire confirme que « Atelier du Quai Nord » et « Atelier Quai Nord » désignent le même lieu dans ce cas. L’équipe rattache les deux mentions à une seule entité, L1, et conserve les formulations d’origine dans les documents.

| Document | Capture d’origine | Entités reconnues |
| --- | --- | --- |
| D1 | P1 | L1 · Atelier du Quai Nord, S1 · Révision de vélos |
| D2 | P2 | L1 · Atelier du Quai Nord, S1 · Révision de vélos |
| D3 | P3 | L2 · Halle Est, S2 · Location de vélos |

Les deux sorties réutilisent cette identification. La recherche peut retrouver des passages qui emploient des noms différents pour le même lieu. Le graphe peut rattacher ces mentions à une seule entité.

## SERVING — fournir une sortie adaptée à chaque usage

Pour la question « Où puis-je faire réviser mon vélo et faut-il un rendez-vous ? », le RAG dispose de passages avec leur source. Voici deux entrées de recherche et ce qu’elles peuvent étayer.

| Passage publié | Source conservée | Information utilisable |
| --- | --- | --- |
| L’Atelier du Quai Nord propose la révision de vélos sur rendez-vous. | P1, `/lieux/quai-nord`, capture du 8 juin | Lieu et condition de rendez-vous. |
| La révision de vélos est proposée à l’Atelier Quai Nord. | P2, `/services/revision-velo`, capture du 8 juin | Lieu, sous l’autre forme de son nom. |

L’assistant peut répondre « L’Atelier du Quai Nord propose la révision de vélos sur rendez-vous » en citant P1. Le passage de P3 concerne la location. Dans l’index de ce cas, il sert à des questions sur ce service.

Le graphe publie des relations de type **propose**. L’équipe ajoute une relation lorsqu’un document indique explicitement que le lieu propose le service. Plusieurs documents peuvent appuyer la même relation.

| Lieu | Relation | Service | Documents qui l’appuient |
| --- | --- | --- | --- |
| L1 · Atelier du Quai Nord | propose | S1 · Révision de vélos | D1 et D2 |
| L2 · Halle Est | propose | S2 · Location de vélos | D3 |

L’interface peut afficher « Révision de vélos » lorsqu’on ouvre L1. La condition de rendez-vous est documentée dans P1. Le graphe présenté ici décrit uniquement les relations entre lieux et services.

## Ce qui se transpose depuis la BI

Dans les deux projets, on peut retrouver la donnée reçue, s’accorder sur un socle commun et publier des sorties adaptées. Dans le cas BI, la préparation permet de rattacher les événements de vente à une commande et la publication calcule des mesures par période. Ici, la préparation permet de relier des formulations à une même entité. La publication livre des passages à citer ou des relations à parcourir. C’est la décision ou la tâche du consommateur qui donne son sens à la dernière couche.

## Questions de compréhension

1. Pourquoi D1 et D2 produisent-ils une seule relation dans le graphe tout en restant deux passages utiles pour le RAG ?
2. Quelle capture permet d’affirmer que la révision se fait sur rendez-vous ? Que peut afficher l’interface du graphe à partir de la seule relation concernant L1 ?

[Parcours de lecture](00_plan.md) · [Réponses](07_reponses.md#06--rag-et-graphe-de-connaissances)

[Faire le quiz](../../../quiz/architecture/architecture-medaillon/06_rag-et-graphe-de-connaissances_quiz_01.md)
