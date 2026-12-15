# Corrigé · Deux sorties dans une même couche

[Lire le cours](../../../cours/architecture/architecture-medaillon/04_nombre-de-couches.md)

**Bonne réponse** · A

- **A. Juste.** Un socle suivi d’une couche de publication BI qui contient deux produits nommés par usage. Les deux produits ont une dépendance commune et des engagements propres. Ils peuvent être publiés au même niveau.
- **B. Fausse.** Un socle suivi d’une couche finance, puis d’une couche commerce qui reprend les clôtures validées. La clôture finance ne fournit ni le rythme quotidien ni la mesure des prises de commandes du commerce.
- **C. Fausse.** Un socle suivi d’une couche commerce, puis d’une couche finance qui calcule ses chiffres depuis le commerce. Le total des commandes ne fournit pas les factures et les avoirs nécessaires à la finance.
- **D. Fausse.** Un socle suivi d’un produit unique qui partage une mesure et une cadence de publication entre les deux métiers. Les besoins décrits diffèrent par la définition de la mesure et le calendrier. Une seule mesure et une seule cadence ne les couvrent pas.

[Lire la suite du cours](../../../cours/architecture/architecture-medaillon/05_pilotage-operationnel.md)
