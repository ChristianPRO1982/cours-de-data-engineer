# 02 — Mener la veille réglementaire

**Objectif.** Justifier le droit applicable au cas Hudson Cab et traduire les textes en décisions de gouvernance vérifiables.

## Raisonner sur le cas

1. **Champ territorial.** Dans le scénario, le traitement s’inscrit dans les activités de la filiale parisienne qui décide de la gestion des données. Le fondement est l’article 3 §1 du RGPD. Le lieu de travail des chauffeurs et la région du serveur peuvent varier sans faire disparaître ce rattachement. [RGPD, articles 3 et 4](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre1)
2. **Acteurs.** Hudson Cab Europe est responsable du traitement puisqu’elle détermine les finalités et les moyens. Pour le service qu’il rend sur instruction, Snowflake joue le rôle de sous-traitant, à confirmer au regard du contrat. Décrivez le rôle effectif de la société américaine et de ses équipes avant de conclure sur leur accès. [RGPD, articles 4 et 28](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre1) · [Obligations du sous-traitant](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4)
3. **Finalité, base légale et sécurité.** Distinguez paie, exploitation des dépôts et analyse d’activité. Pour chaque finalité, documentez les champs nécessaires, la base légale à valider et les destinataires. Les articles 5 et 6 guident cette analyse. Les articles 25, 30 et 32 conduisent à documenter la minimisation, le registre et les mesures de sécurité. [RGPD, principes et licéité](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre2) · [RGPD, obligations du responsable](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre4)
4. **Conservation.** Le contrat pédagogique fixe cinq ans après le départ. L’article 5 §1 e demande une durée justifiée par la finalité. Le référentiel RH de la CNIL du 2 avril 2026 vise les personnels soumis au droit du travail français. La loi de New York prévoit au moins six ans pour certains relevés de paie. Faites qualifier les pièces et comparez les points de départ avant de proposer un archivage restreint. [Référentiel RH de la CNIL](https://www.cnil.fr/fr/referentiel-durees-conservation-donnees-rh) · [New York Labor Law §195(4)](https://www.nysenate.gov/legislation/laws/LAB/195)
5. **Accès hors EEE.** L’hébergement à Paris renseigne sur la localisation de l’entrepôt. Identifiez séparément les destinataires tiers, les accès de support et les garanties éventuellement applicables aux transferts. [RGPD, chapitre V](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre5)

## Atelier sans code

Construisez au moins quatre fiches sur le champ territorial, la conservation, la sécurité et les transferts ou la récupération historique. Pour chaque fiche, renseignez le texte et l’article, la date du texte, la date de consultation, un résumé en trois phrases, l’impact sur un objet Snowflake et la décision à prendre. Lisez ensuite les sept exemples du dépôt. [Note de veille du projet](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/VEILLE.md)

Passez en revue **toutes** les règles du contrat, y compris les huit règles de qualité, même si seules trois sont implémentées. Utilisez les colonnes « règle », « source », « appréciation », « limite », « action » et « responsable ». Exemples pour commencer :

| Règle ou décision | Question à documenter | Effet attendu dans le projet |
|---|---|---|
| R1, cinq ans | Quels justificatifs exigent une durée différente et à partir de quelle date ? | Durée par finalité à faire arbitrer, purge pédagogique appliquée |
| R2, Time Travel à un jour | Quelles fenêtres existent après suppression ? | Vérification des quatre tables, mention du Fail-safe |
| R3, retrait du stage | Où restent les autres copies ? | `LIST` vide et suivi séparé des CSV locaux et exports |
| Accès paie et analyste | Quels champs sont nécessaires ? Que permet de relier `driver_id` ? | Justification des colonnes exposées et des protections |
| Seuil de 50 services orphelins | Qu’est-ce que l’indicateur mesure et que se passe-t-il au-delà ? | Journal de qualité et arrêt de la reconstruction |

## Faire vivre la veille

Fixez une revue tous les lundis à 9 h, heure de Paris, avec un binôme chargé de la relecture. Surveillez au moins la CNIL, le CEPD et les textes européens. Ajoutez le Sénat de New York pour la paie et les notes de version Snowflake pour les changements techniques. Tenez un journal avec date de publication, date d’effet, type de publication, impact, décision et responsable. Une consultation publique, une recommandation et un règlement ont des statuts différents. [Actualités CNIL](https://www.cnil.fr/fr/actualites) · [Documents du CEPD](https://www.edpb.europa.eu/our-work-tools/our-documents_fr) · [EUR-Lex](https://eur-lex.europa.eu/) · [Notes de version Snowflake](https://docs.snowflake.com/en/release-notes)

Le dossier du projet contient une recherche manuelle et un export n8n pour une revue du mois civil précédent, planifiée le 1er à 7 h si le workflow est activé. L’export est documenté comme désactivé. L’ancien e-mail prouve un essai sur une autre période. Pour répondre au brief, conservez la preuve d’un abonnement ou d’une notification réellement en place selon la modalité validée par l’école. [État et procédure n8n](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/docs/N8N_VEILLE.md) · [Exigences du brief](https://github.com/ChristianPRO1982/DE15-gouv-data/blob/main/brief2/Snowflake%2BGouvernance/BRIEF.md)

## Exercice corrigé

**Une recommandation propose de raccourcir la durée d’accès courant à certains justificatifs. Quelles étapes suivent l’alerte ?** Vérifier sa date, sa portée et son statut sur le site officiel. Identifier les champs et usages concernés. Examiner si un archivage justifié reste nécessaire. Consigner l’arbitrage avec le DPO ou juriste, puis modifier la règle, les tests et le registre si la décision est validée.

[Plan](cours.md) · [Étape suivante — Inventaire](03_inventaire-donnees-personnelles.md)
