---
title: "Specification tests"
document-type: reference
repository: vc.Lingua
updated: "2026-12-15"
---

# Specification tests

Run the structural validator from the repository root.

```powershell
uv run --with pyyaml python tests/validate_lingua.py
```

The validator checks the following parts of the package.

| Area | Checks |
|---|---|
| Language and files | Baseline component references, profile status coherence, and the file inventory in `MANIFEST.txt`. |
| Ontologies | Concept identity and name uniqueness within each ontology, registered dependencies, and qualified industry rule references. |
| Lexicons | One Human and one Wire mapping per supported concept. Tokens are unique across the baseline and registered industry mappings in each profile. |
| Grammar and examples | Terminal definitions, declared examples in the root README and docs, and positive and negative grammar fixtures. |
| Industry message support | Every registered industry term parses in a complete message and resolves to the expected qualified concept in both profiles. |

## Reference parser

Run `gram_reference.py` on a file that contains one message per line. Use `--profile human` for Human syntax. Wire is the default.

```powershell
uv run --with pyyaml python tests/gram_reference.py --profile wire messages.txt
```

The parser emits one JavaScript Object Notation (JSON) result per nonblank line, with a success flag and any errors. Its scope includes syntax, token lookup, concept resolution, and defined error codes. The reference parser is a test tool. A runtime implementation needs its own tests for artifact lookup, containment, relation applicability, task transitions, version negotiation, and authorization. [Semantic validation](../docs/semantic-validation.md)
