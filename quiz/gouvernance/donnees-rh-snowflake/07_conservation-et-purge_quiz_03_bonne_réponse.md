# Corrigé · La purge et le nouvel import

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/07_conservation-et-purge.md)

**Bonne réponse** · D

- **A. Fausse.** Masquer le courriel de tous les salariés dans la dimension reconstruite. Le masquage agit sur une valeur visible. La ligne de E03 et le service associé peuvent toujours réapparaître.
- **B. Fausse.** Attendre la fin de Time Travel avant de relancer l’import intégral. La fin de la fenêtre historique ne modifie pas les fichiers d’origine. E03 peut revenir par ce nouvel import.
- **C. Fausse.** Comparer les compteurs du nouvel import avec ceux du premier chargement. Une comparaison de volumes ne vérifie pas quels salariés doivent rester exclus. Le premier chargement contenait E03.
- **D. Juste.** Appliquer la règle de conservation aux données susceptibles d’être republiées. Le contrôle de conservation écarte du résultat publié les données qui sont toujours échues.

[Lire la suite du cours](../../../cours/gouvernance/donnees-rh-snowflake/08_qualite-et-taches.md)
