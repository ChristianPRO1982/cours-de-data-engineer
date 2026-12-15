# Corrigé · Normaliser sans perdre le sens

[Lire le cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/02_etl-et-qualite.md)

**Bonnes réponses** · B, C

- **A. Fausse.** Convertir `06000` en entier et représenter le téléphone par une chaîne vide. La conversion en entier perd le zéro initial. Le chargeur représente l’absence de téléphone avec `NULL`.
- **B. Juste.** Retenir la ligne qui porte l’horodatage source le plus récent. Le dédoublonnage par identifiant retient la version la plus récente indiquée par la source.
- **C. Juste.** Conserver `06000` comme texte et représenter le téléphone par `NULL`. Le texte préserve le zéro initial et le téléphone vide est converti en `NULL`.
- **D. Fausse.** Retenir la ligne la plus complète, qui contient déjà un numéro de téléphone. La présence du téléphone ne détermine pas quelle ligne l’ETL conserve. Le critère est l’horodatage source.

[Lire la suite du cours](../../../cours/projets/chaine-de-donnees-fin-de-cycle/03_dbt-et-historisation.md)
