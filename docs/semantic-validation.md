# Semantic validation

Successful parsing does not prove semantic validity.

The processing order is:

1. Validate lexical form.
2. Parse with Gram.v1.
3. Resolve tokens through the active Lex profile.
4. Resolve ontology concepts.
5. Resolve Artifact references.
6. Validate containment.
7. Validate relations.
8. Validate Task and Workflow rules.
9. Evaluate Agent capabilities.
10. Apply external governance and authorization policy.

An ambiguous Artifact reference is an error. The runtime must not use fuzzy matching or language-model inference to choose an Artifact.
