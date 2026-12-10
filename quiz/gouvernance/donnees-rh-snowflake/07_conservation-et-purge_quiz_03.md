# La purge et le nouvel import

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/07_conservation-et-purge.md)

Les fichiers d’origine contiennent toujours le salarié échu E03 et son service S03. Après la purge, l’équipe envisage de recharger intégralement ces fichiers. Quelle mesure traite le risque de réapparition dans les données publiées ?

Une seule proposition est juste.

- **A.** [Masquer le courriel de tous les salariés dans la dimension reconstruite.](07_conservation-et-purge_quiz_03_mauvaise_réponse.md)
- **B.** [Attendre la fin de Time Travel avant de relancer l’import intégral.](07_conservation-et-purge_quiz_03_mauvaise_réponse.md)
- **C.** [Comparer les compteurs du nouvel import avec ceux du premier chargement.](07_conservation-et-purge_quiz_03_mauvaise_réponse.md)
- **D.** [Appliquer la règle de conservation aux données susceptibles d’être republiées.](07_conservation-et-purge_quiz_03_bonne_réponse.md)
