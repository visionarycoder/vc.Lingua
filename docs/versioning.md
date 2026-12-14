# Versioning

Lingua components can evolve independently.

Examples:

    Lingua.v1
    Gram.v1
    Ont.Software.v1
    Lex.Human.v1
    Lex.Wire.v1
    Err.v1

A new ontology concept does not automatically require a new Lingua grammar version.

Published semantic identifiers must not change meaning. Published tokens must not change meaning within a lexicon profile lineage. Deprecated definitions remain resolvable for historical messages.

A persisted history should retain the original wire representation and the profile identity that parsed it.
