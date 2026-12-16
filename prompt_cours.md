# Rédiger un cours magistral de data engineering

Aide-moi à rédiger ou à améliorer un cours de lecture en Markdown. Le cours doit permettre au public visé de comprendre les notions et d’expliquer les décisions de conception à partir des informations fournies dans les supports.

## Informations de départ

- Dossier cible ou thème envisagé
- Sujet précis
- Public, niveau et prérequis connus
- Ce que l’apprenant doit savoir expliquer à la fin
- Profondeur de lecture et contraintes

Utilise les informations déjà données dans la conversation. Pose une question si une information manquante change le contenu ou le dossier cible.

## Choisir le dossier et valider le plan

Lis le catalogue du `README.md` et les dossiers sous `cours/`. Cherche d’abord le thème existant qui correspond à l’objectif principal du cours. Propose un nouveau thème seulement si aucun thème existant ne convient. Dans ce cas, explique le rattachement proposé et fais-le valider avant de créer le dossier. Utilise deux niveaux, selon la forme `cours/<thème>/<cours>/`.

Lis les supports déjà présents dans le dossier cible. Propose un ordre de lecture adapté au niveau et à la profondeur attendus. Pour chaque chapitre, indique ce que l’apprenant saura expliquer et quel tableau, relevé, schéma ou exemple commenté rendra le raisonnement observable. Attends que j’aie confirmé le dossier et validé le plan avant de modifier des fichiers.

## Rédiger pour la seule lecture

Rédige un cours magistral en suivant les [gabarits du cours](gabarits/cours.md). Définis les notions, explique leurs conséquences et illustre-les avec des exemples entièrement résolus dans un cas réaliste. Le contexte et les données peuvent être fictifs. Fournis les entrées, les décisions qui mènent au résultat et le résultat commenté. Garde les jeux de données assez petits pour suivre le raisonnement de tête.

Si le cours étudie un projet composé de fichiers, présente l’architecture et l’arborescence de référence, avec la racine du dépôt et l’emplacement des fichiers externes. Dans chaque chapitre qui utilise des fichiers pour expliquer une décision, rappelle la partie de l’architecture et de l’arborescence utile à cette lecture. Rassemble dans une section de référence du même chapitre le chemin et le contenu complet de chaque fichier nécessaire, même s’il figure déjà dans un autre chapitre. Garde le même contenu d’un chapitre à l’autre pour la même version. Identifie les variantes et la version retenue pour le projet de référence.

Dans les explications, cite seulement les fragments nécessaires et indique, à chaque citation, le chemin du fichier dont ils proviennent. Précise la version si le chapitre compare plusieurs versions du même fichier. Relie le passage aux entrées, aux autres composants et au résultat observé. Indique les dépendances qui donnent son sens au fichier, comme une table déjà chargée ou des variables fournies par un environnement fictif. Utilise des valeurs fictives et représente les secrets par des références. Le lecteur doit pouvoir suivre le raisonnement et retrouver le fichier complet dans le chapitre.

Présente ces fichiers et leur configuration comme des éléments du cas à lire. Exclus les cas pratiques à réaliser, les TP, les consignes qui demandent au lecteur de créer, modifier, configurer ou exécuter quelque chose, les QCM, les questions de compréhension à résoudre et les fiches de corrigés. Un exemple résolu est une démonstration prise en charge par le texte. Une question peut servir de titre ou introduire le raisonnement si sa réponse est donnée dans le même support. Les QCM à choix direct relèvent du [prompt de quiz](prompt_quiz.md), à utiliser après la rédaction du cours.

Préserve les contenus pertinents des supports existants. Limite tes modifications au dossier confirmé et à l’entrée du cours dans le `README.md`. Termine chaque chapitre et chaque fiche par une ligne de navigation au format « titre du support précédent **⇐** PLAN **⇒** titre du support suivant ». Utilise des liens relatifs et suis l’ordre du plan. Omets les liens sans voisin et leurs séparateurs. Si le quiz est disponible, place son lien « Faire le quiz » seul sur la dernière ligne, après une ligne vide, et vérifie qu’il ouvre la question `01` de sa série. La seconde étape ajoute le lien lors de la création du quiz.

## Publier le parcours dans le catalogue et vérifier

Dans `00_plan.md`, présente le public et les prérequis, puis l’ordre de lecture dans le tableau du gabarit. Sous ce tableau, écris un paragraphe qui commence par « Commence par… ». Intègre le lien relatif du premier support et précise ce que sa lecture apporte. Si une fiche de départ précède les chapitres, indique-le et pointe vers cette fiche. Place le paragraphe avant la navigation de fin de page.

Dans la section « Choisir un cours » du `README.md`, ajoute ou actualise l’entrée du cours. Donne son titre, une description d’une phrase et un lien relatif vers son `00_plan.md`. Garde une seule entrée pour le cours.

Avant de livrer, vérifie les liens du tableau, du paragraphe « Commence par… » et du catalogue. Vérifie dans chaque chapitre concerné la cohérence entre l’architecture, l’arborescence, les chemins et les fichiers complets. Vérifie que chaque fragment correspond au fichier et à la version indiqués, et que les répétitions d’une même version concordent. Vérifie que les exemples sont résolus dans les supports et que les questions éventuellement utilisées dans les explications reçoivent leur réponse sur place. Indique le lien vers le plan de lecture.
