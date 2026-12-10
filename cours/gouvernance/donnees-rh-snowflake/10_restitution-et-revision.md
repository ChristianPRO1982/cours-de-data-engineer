# 10 · Restituer les preuves de gouvernance

**Objectif.** Relier chaque décision à une exigence et présenter une preuve interprétable dans le temps imparti.

## Exercice · démonstration de cinq minutes

Présentez une exigence et le périmètre des données. Démontrez ensuite un changement de résultat entre deux rôles, une purge à date fixe et un blocage du graphe. Pour finir, indiquez ce que prouvent vos journaux et quelle preuve reste nécessaire pour une copie hors entrepôt.

| Sujet | Preuve attendue |
| --- | --- |
| Catalogue | Un champ décrit, un tag et le grain de la dimension |
| Accès | Rôle actif, lignes et valeurs obtenues, essai de refus |
| Conservation | Résultat pour E02 et E03, rapprochement avant/après, relevé du stage et inventaire des copies |
| Qualité | Compteur d’erreur, état de la tâche racine et reprise après correction |
| Audit | Fenêtre, rôle et preuve associée à un essai du cahier de tests |

## Corrigé · questions de révision

**Pourquoi E02 reste-t-il dans la dimension ?** Le 15 janvier 2025 est la date anniversaire exacte. Le test utilise une comparaison stricte, donc seul E03 est supprimé.

**Quelle preuve montre que les politiques restent actives après reconstruction ?** Le même cahier de tests exécuté avant et après `REFRESH_HR`, avec les mêmes rôles actifs et les mêmes attendus.

**Que faut-il vérifier avant un réimport complet ?** Le périmètre des salariés et des services arrivés à échéance, les clés du nouveau lot et l’absence de réapparition après publication. La gestion des fichiers chargés ne suffit pas pour garantir ces invariants.

**Quel résultat confirme que le graphe protège la publication ?** Un défaut documenté fait échouer la racine, la tâche dépendante ne publie rien pour ce run et la version précédente reste lisible. Après correction, le graphe réussit.

[Précédent](09_audit-et-registre.md) · [Plan](00_plan.md)
