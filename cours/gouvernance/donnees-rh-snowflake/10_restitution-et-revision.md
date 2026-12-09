# 10 — Rendre et soutenir le projet

**Objectif.** Relier chaque décision à une exigence et présenter une preuve interprétable dans le temps imparti.

## Préparer le rendu

| Critère | Vérification à faire avant la revue | Pièce à montrer |
|---|---|---|
| C4 — Veille | Article 3 §1 expliqué, au moins 3 sources officielles, 4 fiches datées et sourcées au minimum, fréquence, outil en place et confrontation de chaque règle | `docs/VEILLE.md`, preuve de l’abonnement ou modalité validée, écarts dans le README |
| C19 — Intégration | Format, stage, copies, relance, trois tâches sous `TRANSFORMER` et protections après reconstruction | Ordre SQL du README, lignage, graphe et vérification post-pipeline |
| C20 — Catalogue | Tables décrites, colonnes attendues décrites, tags complets, vue lisible par un métier, qualité documentée | Capture des tags et de la requête du catalogue, documentation des mesures |
| C21 — Gouvernance | Cahier d’accès attendu/obtenu, extension par table, purge des copies, rétention, seuil bloquant et audit | `docs/ACCES.md`, comparatif d’accès, volumes avant/après, `QUALITE_RESULTATS`, audit, `docs/REGISTRE.md` |

Le livrable demandé par l’école est un dépôt GitHub public `hudson-cab-gouvernance`. Vérifiez les scripts dans `snowflake/gouvernance/` et `snowflake/rh/`, le README et ses limites, les trois documents dans `docs/` et la présence de la source d’exclusion dans `.gitignore`. Contrôlez les fichiers suivis, l’historique et les captures avant publication. La liste de captures comprend l’abonnement de veille, le lignage, les tags, la comparaison d’accès, le graphe réussi, le journal qualité et l’audit. [Grille et livrables du brief](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/brief2/Snowflake%2BGouvernance/BRIEF.md)

## Répéter la soutenance

La présentation représente **70 %** de l’évaluation et la revue du dépôt **30 %**. Préparez 15 minutes de présentation puis 5 minutes de questions. Les compétences sont évaluées séparément. [Modalités d’évaluation](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/brief2/Snowflake%2BGouvernance/BRIEF.md)

| Temps | Membre | Démonstration |
|---|---|---|
| 0 à 5 min | 1 | Expliquer le rattachement au RGPD, qualifier Hudson Cab Europe, comparer la règle des cinq ans aux finalités et aux pièces de paie, présenter le déclenchement de la veille |
| 5 à 7 min | 2 | Exposer la matrice, puis retrouver `BIRTH_DATE` et ses tags dans `V_CATALOGUE` |
| 7 à 10 min | 2 | Comparer la même requête sur `DIM_DRIVER` sous `RH_PAIE`, `RESP_DEPOT_QUEENS`, `ANALYSTE` et `ACCOUNTADMIN`. Montrer l’ajout temporaire de Brooklyn puis le retour à Queens seul |
| 10 à 13 min | 2 | Lancer ou montrer l’exécution du graphe, présenter le journal et prouver les protections après reconstruction. Garder l’identifiant d’une exécution réussie pour le cas où le graphe lancé en direct prend du temps |
| 13 à 15 min | 2 | Montrer avant/après purge, expliquer le repère Time Travel et présenter les lectures auditées. Préparer l’audit à l’avance à cause de sa latence |
| 15 à 20 min | Les deux | Répondre aux questions en s’appuyant sur le contrat, le SQL et les preuves |

## Questions de révision avec réponses

1. **Si Snowflake hébergeait l’entrepôt ailleurs, le RGPD s’appliquerait-il toujours dans le cas du brief ?** Oui par l’établissement parisien dans le cadre duquel le traitement est réalisé. Il faudrait examiner en plus la localisation et les transferts. [RGPD, article 3](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre1)
2. **Pourquoi garder le téléphone dans la table ?** Le responsable de dépôt l’utilise pour joindre les chauffeurs de son périmètre. Les tests montrent le masquage pour l’analyste. La décision doit rester justifiée par cet usage.
3. **Pourquoi ajouter Brooklyn par une table ?** L’habilitation devient une donnée modifiable et testable, sans changer l’expression du filtre commun.
4. **Pourquoi protéger le nom dans le mart mensuel ?** La reconstruction recopie une identité via une concaténation. L’activité mensuelle reste individuelle et la politique de la dimension ne suffit pas à protéger la copie.
5. **Quand une suppression est-elle visible et jusqu’à quand reste-t-elle récupérable ?** Dès validation dans la lecture courante. Sur les tables permanentes du projet, le cycle nominal est d’un jour de Time Travel puis sept jours de Fail-safe, avec contrôle distinct des copies et paramètres. [Time Travel](https://docs.snowflake.com/en/user-guide/data-time-travel) · [Fail-safe](https://docs.snowflake.com/en/user-guide/data-failsafe)
6. **Que prouve un pipeline réussi ?** La séquence s’est exécutée jusqu’à la reconstruction. Pour prouver que les règles en vigueur tiennent, il faut joindre les résultats des contrôles de métadonnées et d’accès.
7. **Que faites-vous d’un export complet le mois prochain ?** Il faut vérifier l’unicité et appliquer la règle de conservation avant mise à disposition. Le chemin avec zone de réception décrit dans le README reste à implémenter.

## Pour aller plus loin

Le brief propose trois bonus. Comparez la classification automatique Snowflake à l’inventaire et expliquez les champs professionnels difficiles à reconnaître. Concevez une alerte sur une nouvelle mesure `ALERTE`, avec un test sur le destinataire et la répétition des notifications. Étudiez une politique d’agrégation pour l’analyste et testez l’impact sur les petits groupes, les jointures et les usages légitimes.

[Retour au plan](cours.md)
