---
title: "Semantic validation"
description: "Distinguish parser checks from runtime checks and interpret error codes."
document-type: reference
repository: vc.Lingua
tags: [lingua, maintenance]
updated: "2027-01-02"
---

# Semantic validation

The specification defines validation from message syntax through artifact, workflow, and authorization checks.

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

The [message validator](../README.md#check-lingua-messages) covers steps 1 through 4 and checks that a declared Task or Attempt state belongs to its lifecycle. The grammar reference uses the same parser. It loads the baseline Software lexicon and the industry mappings from the [language manifest](../language/versions/v1.yaml) for the selected profile. Industry tokens resolve to ontology-qualified concept IDs. The structural validator checks the package, parses documented examples, and checks all registered industry mappings in both profiles. [Specification tests](../tests/README.md)

A consuming runtime supplies live artifact and workflow context and performs authorization checks. Without live context, the message validator reports those artifact checks as unobserved. The consuming runtime resolves the referenced artifact instances and evaluates the applicable containment, relation, workflow and governance rules. Reject an ambiguous artifact reference with `E401`. Resolve the ambiguity using a qualified address supplied by the sender.

## Error codes

`ERROR-CODE` has the shape `E` followed by three digits. A well-formed code absent from [Err.v1](../errors/versions/v1.yaml) is a semantic error. The receiver must reject it with `E100`.

## Lexical analysis contract

Lexical analysis is deterministic. Two conformant implementations must agree on acceptance for any input.

1. Tokenize with maximum munch: at each position, select the longest token that matches.
2. The `VERSION` production consists of the literal `Lingua.v` followed immediately by a number. The tokenizer emits separate tokens for the literal and the number.
3. Identifiers follow `ID-START` and `ID-CHAR`. Tokens contain no implicit whitespace.
4. The grammar's literal characters are tokens: `@`, `#`, `/`, `:`, `,`, `[`, `]`, `{`, `}`, `=`, `!`, and the two-character forms `<<`, `->`, `:=`, `=>`.

---

[Documentation index](index.md) · [Table of contents](toc.md)
