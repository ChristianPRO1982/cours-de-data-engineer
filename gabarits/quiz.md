# Gabarit des trois pages d’un QCM

L’exemple prend la première question du support `cours/integration/dbt/06_tests.md`. Les trois fichiers se trouvent dans `quiz/integration/dbt/`. Adapte les noms et calcule les liens relatifs depuis chaque fichier. Remplace les indications entre chevrons par le contenu définitif. Les positions des réponses dans l’exemple montrent la structure des liens. Attribue les lettres réelles après le mélange des propositions.

## Question · `06_tests_quiz_01.md`

```markdown
# <Titre de la question>

[Lire le cours](../../../cours/integration/dbt/06_tests.md)

<Énoncé avec les faits, les règles et la question.>

Une seule proposition est juste.

- **A.** [<Texte de la proposition A>](06_tests_quiz_01_mauvaise_réponse.md)
- **B.** [<Texte de la proposition B>](06_tests_quiz_01_bonne_réponse.md)
- **C.** [<Texte de la proposition C>](06_tests_quiz_01_mauvaise_réponse.md)
- **D.** [<Texte de la proposition D>](06_tests_quiz_01_mauvaise_réponse.md)
```

Si plusieurs propositions sont justes, écris « Plusieurs propositions sont justes. Clique sur l’une d’elles pour accéder au corrigé complet. » Chaque proposition juste ouvre immédiatement le même corrigé, qui explique toutes les propositions. Chaque proposition fausse ouvre la page d’erreur, puis « Réessayer » ramène à la même question. Ce format repose sur un seul clic. Les lettres restent en dehors des liens.

## Corrigé · `06_tests_quiz_01_bonne_réponse.md`

```markdown
# Corrigé · <Titre de la question>

[Lire le cours](../../../cours/integration/dbt/06_tests.md)

**Bonne réponse** · B

- **A. Fausse.** <Texte exact de A. Explication de l’erreur.>
- **B. Juste.** <Texte exact de B. Justification à partir de l’énoncé et du support.>
- **C. Fausse.** <Texte exact de C. Explication de l’erreur.>
- **D. Fausse.** <Texte exact de D. Explication de l’erreur.>

[Question suivante](06_tests_quiz_02.md)
```

Pour plusieurs réponses justes, utilise « Bonnes réponses » et indique toutes leurs lettres. Termine par un seul lien selon la position du QCM.

| Position | Libellé | Destination |
| --- | --- | --- |
| La série continue | Question suivante | QCM suivant de la même série sous `quiz/`. |
| La série se termine et un autre support suit | Lire la suite du cours | Fichier Markdown du support suivant sous `cours/`. |
| Le parcours se termine | Retour au plan du cours | `00_plan.md` du cours sous `cours/`. |

## Page d’erreur · `06_tests_quiz_01_mauvaise_réponse.md`

```markdown
# Choix incorrect

Ce choix est incorrect.

[Réessayer](06_tests_quiz_01.md)
```

## Lien de fin du support

```markdown
[Faire le quiz](../../../quiz/integration/dbt/06_tests_quiz_01.md)
```
