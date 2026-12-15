# Corrigé · Explorer les liens d’un thésaurus

[Lire le cours](../../../cours/organisation-des-connaissances/modelisation-semantique/03_thesaurus.md)

**Bonne réponse** · C

- **A. Fausse.** Le parent se lit avec skos:broader et C-TITRE devient associé directement en un saut. Deux liens associatifs successifs ne produisent pas un lien direct. skos:related est non transitive.
- **B. Fausse.** Le parent se lit avec skos:narrower et C-TITRE est accessible en deux sauts associatifs. Le chemin associatif est correct. skos:narrower va du concept plus général vers son enfant direct.
- **C. Juste.** Le parent se lit avec skos:broader et C-TITRE est accessible en deux sauts associatifs. Le lien hiérarchique monte vers le concept plus général. Les deux associations forment un chemin sans relation directe vers C-TITRE.
- **D. Fausse.** Le parent se lit avec skos:related et C-TITRE devient inaccessible après le premier saut. Le parent relève de la hiérarchie. Une exploration limitée à deux sauts peut atteindre C-TITRE.

[Lire la suite du cours](../../../cours/organisation-des-connaissances/modelisation-semantique/04_ontologie.md)
