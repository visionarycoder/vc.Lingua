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

## Error codes

`ERROR-CODE` has the shape `E` followed by three digits. A well-formed code that the loaded Err package does not define is a semantic error. The receiver must reject the message with `E100` and must not accept the code silently.

## Lexical analysis contract

Lexical analysis is deterministic. Two conformant implementations must agree on acceptance for any input.

1. Tokenize with maximum munch: at each position, select the longest token that matches.
2. `Lingua.v<NUMBER>` is one VERSION literal. The tokenizer splits it into the literal `Lingua.v` and the following NUMBER.
3. Identifiers follow `ID-START` and `ID-CHAR`. Tokens contain no implicit whitespace.
4. The grammar's literal characters are tokens: `@`, `#`, `/`, `:`, `,`, `[`, `]`, `{`, `}`, `=`, `!`, and the two-character forms `<<`, `->`, `:=`, `=>`.
