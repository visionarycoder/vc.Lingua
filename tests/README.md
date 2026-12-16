# Specification tests

`tests/validate_lingua.py` validates the structural integrity of the specification package. Run it from the repository root:

    uv run --with pyyaml python tests/validate_lingua.py

The structural validator checks:

- Language manifest: the lexicon list, the default lexicon, and the grammar, ontology, and error component references resolve.
- Industry ontologies: dependencies resolve in registration order, concept IDs and names are unique within each ontology, and each rule reference resolves in its ontology or a declared direct dependency.
- Industry lexicons: each extension pair covers its ontology, its tokens are unique across the active profile, and the reference parser resolves every new mapping in both directions.
- Lexicon set: exactly `Lex.Human.v1` and `Lex.Wire.v1` exist.
- Ontology: concept identifiers and names are unique; no lexicon residue remains in concept definitions.
- Lexicons: every concept has exactly one mapping per profile; tokens are strings; Human tokens are unique TitleCase terms; Wire tokens are unique lowercase codes of two to four characters and are not YAML boolean words.
- Grammar: every referenced terminal is defined or documented as ontology- or lexicon-provided.
- Documentation: no references to removed profiles remain.
- Manifest: `MANIFEST.txt` matches the repository file list.

The implementation must include tests for:

- Ontology identifier uniqueness
- Lexicon token uniqueness within grammatical categories
- Grammar parsing
- Profile round trips
- Artifact address parsing and resolution
- Containment cycle detection
- Relation source and target validation
- Task dependency cycle detection
- Task and Attempt state transitions
- Error registry uniqueness
- Version negotiation
- Human formatter output
- Simplified Technical English terminology consistency

A high-value golden test contains the input Lingua text, expected semantic message, expected canonical serialization for each profile, and expected Human explanation.