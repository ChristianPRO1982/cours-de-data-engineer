# Corrigé · Les responsabilités des couches

[Lire le cours](../../../cours/gouvernance/donnees-rh-snowflake/01_preparer-environnement.md)

**Bonnes réponses** · A, D

- **A. Juste.** RAW conserve les codes reçus et la provenance du fichier. RAW sert à conserver les lignes telles qu’elles ont été reçues et à retrouver leur origine.
- **B. Fausse.** MARTS conserve le journal des contrôles de qualité du flux. Le journal qualité relève d’OPS. MARTS expose les données publiées aux lecteurs métier.
- **C. Fausse.** OPS expose la dimension salarié aux lecteurs métier. La dimension publiée relève de MARTS. OPS héberge les métadonnées et les éléments de contrôle.
- **D. Juste.** STAGING uniformise le format des codes pour les transformations. STAGING prépare les données pour les jointures et autres transformations.

[Question suivante](01_preparer-environnement_quiz_02.md)
