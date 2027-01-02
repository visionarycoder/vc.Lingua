---
title: "Specification tests"
description: "Run the structural validator, export tests and message checks."
document-type: guide
repository: vc.Lingua
tags: [lingua, maintenance]
updated: "2027-01-02"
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

## Specification exports

Run `python tests/test_export_spec.py` from the repository root with PyYAML installed. The [exporter](../README.md#export-selected-specification-assets) reads the selected Git revision. Commit any changed specification assets before checking their exported bytes.

## Code reuse exchanges

Run the existing message conformance suite with PyYAML installed.

```powershell
python tests/test_message_conformance.py
```

The [corpus](message_corpus.json) includes 82 valid code reuse messages and 11 invalid reports. The `cr` cases use the Software vocabulary added in 0.11.0. The [action examples](../docs/code-reuse-actions.md) pair each Wire exchange with its Human rendering. A negative decision can have valid message syntax. The [conformance plan](../docs/code-reuse-conformance.md) requires separate tests of host effects and permissions.

## Reference parser

Run `gram_reference.py` on a file that contains one message per line. Use `--profile human` for Human syntax. Wire is the default.

```powershell
uv run --with pyyaml python tests/gram_reference.py --profile wire messages.txt
```

The parser emits one JavaScript Object Notation (JSON) result per nonblank line, with a success flag and any errors. Its scope includes syntax, token lookup, concept resolution, and defined error codes. The reference parser is a test tool. A runtime implementation needs its own tests for artifact lookup, containment, relation applicability, task transitions, version negotiation, and authorization. [Semantic validation](../docs/semantic-validation.md)

---

[Documentation index](../docs/index.md) · [Table of contents](../docs/toc.md)
