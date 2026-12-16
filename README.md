---
title: vc.Lingua
description: The versioned language specification for deterministic communication between agents.
document-type: overview
repository: vc.Lingua
updated: "2026-12-15"
---

# vc.Lingua

Lingua is a structured language for exchanging work requests, facts, state changes, and references between agents. A message can refer to a software artifact, an industry concept, or both. The goal is for agents to resolve the same terms to the same concepts when they use the same specification revision and lexical profile.

The grammar defines message structure, the ontologies define meaning, the lexicons map terms to tokens, and the error catalog defines stable error codes. A consuming runtime routes messages, resolves live artifact references, and enforces workflow rules. Governance systems make authorization and approval decisions.

Repository version **0.10.0**. The language bundle remains **Lingua.v1**, with draft components. The repository version and component versions evolve independently. [Version history](VERSION.md) · [Component versioning](docs/versioning.md)

## Agent entry point

Start with [AGENTS.md](AGENTS.md) at the revision your project adopted. It shows where to find concepts and tokens, how to construct messages, and which checks belong to the consuming runtime. [Agent consumption](docs/agent-consumption.md) explains discovery and startup hooks for Codex, Claude Code, Gemini CLI, GitHub Copilot, and OpenCode.

## Repository structure

| Path | Contents |
|---|---|
| [language/versions/](language/versions/) | The language manifest selects grammar, errors, Software ontology, and baseline profiles. It registers industry ontology versions and their Human and Wire mappings. |
| [grammar/versions/](grammar/versions/) | Gram.v1 defines envelopes, message bodies, and reference syntax. |
| [ontology/software/](ontology/software/) | Ont.Software.v1 covers enterprise application engineering, including requirements, architecture, development, delivery, and operations. It also supplies containment and workflow tables. |
| [ontology/financial-services/trading/](ontology/financial-services/trading/) | Trading defines terms shared across trading specialties, including instruments, orders, fills, and positions. |
| [ontology/financial-services/day-trading/](ontology/financial-services/day-trading/) | Day Trading depends on Trading and defines intraday rules and concepts. |
| [ontology/legal/us/](ontology/legal/us/) | U.S. Legal defines terminology for legal authority, jurisdiction, proceedings, proof, and outcomes. It registers independently of Financial Services. |
| [lexicons/](lexicons/) | The baseline Human and Wire mappings for Software. Each industry package keeps its own mapping files under its local lexicons directory. |
| [errors/versions/](errors/versions/) | Err.v1 defines stable syntax, version, ontology, addressing, and workflow error codes. |
| [docs/](docs/) | Usage guides, domain examples, and rules for documentation, validation, and extensions. |
| [tools/](tools/) | The read-only startup entry point for agent harnesses. |
| [tests/](tests/) | The structural validator and a test-only reference parser. The repository file inventory is in [MANIFEST.txt](MANIFEST.txt). |

## Human and Wire

**Wire** is the default agent-to-agent profile and uses compact codes. **Human** uses readable terms for people. Both use the same grammar and resolve to the same semantic identifiers. The reference parser loads the baseline Software mappings and the registered industry mappings together for the selected profile. [Representation profiles](docs/representation-profiles.md)

Example (Wire message):

    Lingua.v1 @validator<<scribe#m42:Req va sp#auth -> sco

This asks Validator to validate the specification identified as auth, with Complete as the expected result. [Reading Lingua](docs/reading-lingua.md)

## Validate the specification

Run the structural validator from the repository root.

```powershell
uv run --with pyyaml python tests/validate_lingua.py
```

The validator checks ontology dependencies, rule references, mapping coverage, token collisions, the file inventory, and documented examples. The reference parser checks syntax and concept resolution. Live artifact resolution and workflow enforcement take place in a consuming runtime. [Test commands](tests/README.md) · [Semantic validation](docs/semantic-validation.md)

## Extend the specification

vc.Lingua owns the normative language assets. Other framework repositories consume the contract. Governance can set policy for its use and evolution.

Add industry vocabulary to its own ontology package and declare dependencies by exact ontology version. Keep that package’s Human and Wire mappings beside its concepts and rules. The language manifest registers the package and both profiles. Preserve the meaning of published identifiers and tokens when extending a component. [Extension model](docs/extension-model.md) · [Writing standard](docs/writing-standard.md)
