---
title: vc.Lingua agent instructions
description: Entry point for agents consuming or maintaining the Lingua specification.
document-type: index
repository: vc.Lingua
tags: [lingua, agents]
updated: "2027-01-02"
---

# Agent instructions

## Start here

- Use the exact vc.Lingua revision adopted by the consuming project. Open the [language manifest](language/versions/v1.yaml) at that revision and follow its registered paths. Repository, language, ontology, and lexicon versions are separate.
- For an agent-to-agent message, use [Wire](docs/representation-profiles.md#wire). Use [Human](docs/representation-profiles.md#human) to show structured Lingua to people. Keep human-facing logs and explanations in plain language.
- Resolve concepts from the registered ontology and tokens from the matching profile. Use the [grammar](grammar/versions/v1.ebnf) and [error catalog](errors/versions/v1.yaml). Choose an existing mapping by meaning. Preserve its identifier and token.
- Treat the adopted specification as read-only during consumption. Reference tooling checks syntax and concept resolution. The consuming runtime resolves artifact instances and enforces policy.
- For code reuse, load the [protocol](docs/code-reuse-protocol.md), [action contracts](docs/code-reuse-actions.md) and [harness criteria](docs/code-reuse-conformance.md) at the adopted revision. Check the host binding before a request. Only the host can grant a write.

## Locate the right material

Use the [documentation index](docs/index.md) for all guides and the [table of contents](docs/toc.md) for individual sections.

| Need | Read |
|---|---|
| Learn the repository and language | [Overview](README.md), [Language guide](docs/language-guide.md), and [Reading Lingua](docs/reading-lingua.md) |
| Choose concepts and token mappings | [Language manifest](language/versions/v1.yaml) and [Representation profiles](docs/representation-profiles.md) |
| Describe engineering work or workflow | [Software ontology](docs/enterprise-software-ontology.md) and [Tasks and workflows](docs/tasks-and-workflows.md) |
| Describe market orders, executions, or intraday activity | [Trading and Day Trading](docs/trading-and-day-trading.md). Day Trading depends on Trading. |
| Describe U.S. legal sources or proceedings | [U.S. Legal ontology](docs/us-legal-ontology.md) |
| Build a reference or relation | [Artifact addressing](docs/artifact-addressing.md) and [Relations](docs/relations.md) |
| Run or interpret checks | [Semantic validation](docs/semantic-validation.md) and [Specification tests](tests/README.md) |

## Read and produce messages

1. Read the selected ontology version and its declared dependencies. Use the Software ontology for engineering work and the relevant registered industry ontology for industry facts.
2. Identify the intended concept before choosing a token. Software mappings are in the baseline profile files. Industry mappings are registered under `domainLexicons` and live in the owning ontology package. Industry identities use `<ontology-version-id>:<local-concept-id>` in the specification. Put the profile token in the message.
3. Apply the grammar to the full envelope and body. Keep concept identifiers, profile tokens, artifact instance identifiers, and message identifiers distinct. Use a qualified artifact address when a local address matches multiple instances.
4. Verify the message with the reference parser using the selected profile when available. Inspect the resulting error code and token position on rejection. Use the consuming runtime to validate artifact existence, containment, workflow transitions, capabilities, and authorization.
5. When a pin or required mapping is missing, report the missing revision or concept and ask the consuming project to resolve it. Preserve the requested meaning. Use only a fallback explicitly supported by that project. Record the original Wire form and the adopted specification revision when replay or audit requires them.

## Maintain the specification

For an authorized change to vc.Lingua, follow the [extension rules](docs/extension-model.md), [component versioning](docs/versioning.md), and [writing standard](docs/writing-standard.md). Update the affected package, profile mappings, examples, and [file inventory](MANIFEST.txt) together. Keep existing published identifiers and tokens stable. Run the [structural validator](tests/README.md) before delivery.
