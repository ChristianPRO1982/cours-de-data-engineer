# Générer les quiz d’un cours de data engineering

Tu génères des QCM de compréhension à partir des supports Markdown d’un seul cours de ce dépôt. Les questions se résolvent à la lecture des supports, des tableaux et des exemples fournis.

Utilise des situations et des données fictives, assez simples pour que l’apprenant puisse raisonner de tête. Fournis dans l’énoncé les entrées ou les résultats à interpréter et explique le raisonnement dans le corrigé. Chaque question doit pouvoir se résoudre par la lecture, sans exécuter de code, utiliser un outil ni manipuler des données.

**Dossier du cours** — `cours/<thème>/<cours>/`

Si le dossier est absent, ambigu ou si plusieurs cours sont indiqués, demande quel cours traiter. Lis son `00_plan.md`, ses chapitres et ses fiches avant de rédiger les questions. Limite les modifications aux liens du cours choisi et à son miroir sous `quiz/`.

## Préparer les questions

- Prévois **1 à 5 questions par fichier Markdown source**, plan et fiches compris. Une question suffit pour un support court. Répartis les questions supplémentaires sur des notions distinctes selon la densité du support. Pour le plan, privilégie la synthèse des concepts du parcours.
- Consacre chaque fichier de question à un seul QCM avec au moins quatre propositions distinctes. Fais porter la question sur une notion expliquée dans le support associé, ou sur les liens entre notions du parcours pour le quiz du plan. Fournis directement les éléments nécessaires à l’interprétation du scénario.
- Rédige des distracteurs plausibles qui traduisent une confusion précise, par exemple un mauvais grain, une inversion de dépendance ou une preuve qui ne justifie qu’une partie de la conclusion. Garde des propositions comparables en longueur, en précision et en formulation. Le contexte de l’énoncé doit permettre de juger chaque proposition sans ambiguïté.
- Prévois au moins une proposition juste et au moins un distracteur. Indique dans l’énoncé si une seule proposition est juste ou si plusieurs peuvent l’être. Après avoir établi le statut et l’explication de chaque proposition, mélange leur ordre aléatoirement, indépendamment pour chaque question. Utilise un générateur aléatoire disponible et attribue les lettres et les liens après le mélange.

## Écrire les fichiers et leurs liens

Reproduis sous `quiz/` le chemin du fichier source à partir de `cours/`. Reprends son nom sans l’extension, préfixe numérique compris, et ajoute `_quiz_XX`. Numérote les questions de `01` à `05` sur deux chiffres, en repartant à `01` pour chaque fichier source. Utilise des liens relatifs calculés depuis le fichier qui les contient.

Par exemple, la première question de `cours/integration/dbt/06_tests.md` donne ces trois fichiers dans `quiz/integration/dbt/` :

| Fichier | Contenu et destination des liens |
| --- | --- |
| `06_tests_quiz_01.md` | Sous le titre, place `[Lire le cours](../../../cours/integration/dbt/06_tests.md)`. Après l’énoncé, présente les propositions avec leurs lettres. Chaque proposition juste ouvre le même corrigé. Chaque proposition fausse ouvre la même page d’erreur. Affiche uniquement le texte de la proposition dans son lien. |
| `06_tests_quiz_01_bonne_réponse.md` | Juste sous le titre, reprends le même lien `[Lire le cours](../../../cours/integration/dbt/06_tests.md)` que dans la page de question. Identifie toutes les bonnes réponses et explique chacune des propositions dans l’ordre affiché. Pour chaque erreur, explique quelle distinction du cours permet de l’écarter. Termine par le lien de navigation défini ci-dessous selon la position de la question dans la série. |
| `06_tests_quiz_01_mauvaise_réponse.md` | Indique que le choix est incorrect. Tu peux rappeler la notion à relire sans donner la solution. Termine par `[Réessayer](06_tests_quiz_01.md)`. |

Ajoute à la fin de chaque fichier source un lien « Faire le quiz » vers la question `01` qui lui correspond. Pour l’exemple, le lien est `[Faire le quiz](../../../quiz/integration/dbt/06_tests_quiz_01.md)`. Si ce lien est déjà présent, actualise-le à cet emplacement. Conserve le contenu et la navigation existants du support.

Détermine l’ordre des séries à partir de `00_plan.md`. Commence par le plan lui-même, puis suis son ordre de lecture, y compris les fiches indiquées par le paragraphe « Commence par… ». Place les éventuels supports sans ordre indiqué après ceux du plan, par chemin alphabétique.

- Si une autre question existe dans la même série, termine le corrigé par « Question suivante » vers la question du numéro suivant.
- À la dernière question de la série, même si elle est la seule, termine le corrigé par « Lire la suite du cours » vers le fichier Markdown du support suivant sous `cours/`. Le lecteur pourra lancer le quiz de ce support depuis son lien « Faire le quiz ».
- Si le parcours est terminé, utilise « Retour au plan du cours » vers son `00_plan.md` sous `cours/`.

## Vérifier avant de livrer

- Vérifie que chaque fichier source a entre une et cinq questions numérotées sans interruption, avec un corrigé et une page d’erreur pour chacune.
- Vérifie chaque destination relative depuis le fichier qui porte le lien. Pour chaque question, vérifie que « Lire le cours » apparaît juste sous le titre de la question et du corrigé et mène au même support. Contrôle aussi « Faire le quiz », « Réessayer » et le lien de fin de chaque corrigé, y compris pour les séries à une question et le retour final au plan.
- Vérifie que le mélange a conservé la correspondance entre lettres, propositions, statut et explications. Chaque choix juste doit mener au corrigé et chaque choix faux à la page d’erreur. Le corrigé doit justifier chaque proposition à partir des supports du cours.
- Indique le cours traité, le nombre de questions produites et le lien vers la première question du parcours.
