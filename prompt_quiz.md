# Générer le quiz du cours qui vient d’être rédigé

Poursuis dans la même conversation. Reprends le dernier cours finalisé et son dossier à partir du contexte. Demande uniquement quel dossier traiter si la cible est absente ou si plusieurs cours peuvent convenir. Relis le `00_plan.md`, les chapitres et les fiches du cours pour produire les QCM à partir de ce qu’ils expliquent.

## Préparer les questions

- Prévois **1 à 5 questions par support Markdown**, plan et fiches compris. Une question suffit pour un support court. Répartis les questions supplémentaires sur des notions distinctes. Pour le quiz du plan, privilégie la synthèse des concepts du parcours.
- Consacre chaque question à une notion du support associé ou à un lien entre notions du parcours dans le quiz du plan. Utilise des situations fictives et des données simples. Inclus dans l’énoncé les entrées, les règles ou les résultats dont le lecteur a besoin. La question doit se résoudre par la lecture.
- Prévois au moins quatre propositions distinctes, dont au moins une juste et au moins un distracteur. Fais correspondre chaque distracteur à une confusion identifiable. Garde des propositions comparables en longueur, en précision et en formulation. Indique si une seule proposition est juste ou si plusieurs le sont, en reprenant la consigne du gabarit.
- Rédige une justification pour chaque proposition. Mélange ensuite l’ordre des propositions avec un générateur aléatoire, indépendamment pour chaque question. Attribue les lettres et les liens après le mélange.

## Créer les pages et relier le cours

Utilise le [gabarit du quiz](gabarits/quiz.md). Reproduis le chemin du cours sous `quiz/<thème>/<cours>/`. Pour chaque support, reprends son nom de fichier sans l’extension, préfixe compris, puis ajoute `_quiz_XX`. Les questions d’une série commencent à `01` et se suivent jusqu’à `05` au maximum. Chaque question a sa page, son corrigé et sa page d’erreur.

Utilise le choix direct sur GitHub. Un clic sur n’importe quelle proposition juste ouvre immédiatement le corrigé complet, qui identifie toutes les bonnes réponses et explique chaque proposition. Un clic sur une proposition fausse ouvre la page d’erreur, dont le lien « Réessayer » ramène à la même question. Chaque proposition est cliquable individuellement, y compris lorsque plusieurs sont justes.

La seule modification à apporter aux supports est leur lien final « Faire le quiz ». Ajoute-le ou mets-le à jour pour qu’il ouvre la question `01` de la série associée au support. Conserve le texte du cours, les tableaux et les autres liens dans leur ordre. Limite tes autres modifications au dossier miroir du quiz.

Commence par la série du plan. Suis ensuite l’ordre de lecture de `00_plan.md`, en prenant en compte la fiche de départ indiquée par « Commence par… ». Compte chaque support une fois. Place après les supports indiqués les éventuels fichiers de lecture sans position explicite, par chemin alphabétique.

- Si la série continue, termine le corrigé par « Question suivante » vers le QCM suivant.
- Si la série se termine, même après une seule question, utilise « Lire la suite du cours » vers le support Markdown suivant sous `cours/`. Le lecteur lance sa série depuis le lien « Faire le quiz ».
- Si la dernière série se termine, utilise « Retour au plan du cours » vers son `00_plan.md`.

## Vérifier avant de livrer

- Vérifie la numérotation continue et la présence des trois pages pour chaque question.
- Contrôle les liens relatifs depuis chaque page. Le lien « Lire le cours » est placé sous le titre de la question et du corrigé et pointe vers le même support. Les liens « Faire le quiz » et « Réessayer » et les transitions entre supports doivent mener aux pages prévues.
- Vérifie après le mélange l’association entre lettres, propositions, statuts et explications. Chaque choix juste ouvre le corrigé et chaque distracteur ouvre la page d’erreur.
- Indique le cours traité, le nombre de questions produites et le lien vers la première question du parcours.
