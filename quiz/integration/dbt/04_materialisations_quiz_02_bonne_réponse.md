# Corrigé · Une vue par défaut, une table pour un modèle

[Lire le cours](../../../cours/integration/dbt/04_materialisations.md)

**Bonne réponse** · C

- **A. Fausse.** Une table contenant une ligne par statut distinct. La matérialisation définit la forme de mise à disposition. Un agrégat ou une opération de dédoublonnage changerait le grain.
- **B. Fausse.** Une vue contenant les trois commandes. Le réglage view s’applique par défaut. Ici, config() donne un réglage plus spécifique.
- **C. Juste.** Une table contenant les trois commandes. Le réglage du modèle l’emporte sur celui du projet. La requête continue de produire les trois lignes.
- **D. Fausse.** Une table contenant seulement les commandes modifiées depuis la dernière construction. Une table est construite en calculant le résultat complet. Le traitement d’un sous-ensemble relève de la logique incrémentale.

[Lire la suite du cours](../../../cours/integration/dbt/05_dependances.md)
