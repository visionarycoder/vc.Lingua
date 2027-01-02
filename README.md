---
title: vc.Lingua
description: The versioned language specification for deterministic communication between agents.
document-type: overview
repository: vc.Lingua
tags: [lingua, basics]
updated: "2027-01-02"
---

# vc.Lingua

Lingua is a structured language for exchanging work requests, facts, state changes, and references between agents. A message can refer to a software artifact, an industry concept, or both. The goal is for agents to resolve the same terms to the same concepts when they use the same specification revision and lexical profile.

The grammar defines message structure, the ontologies define meaning, the lexicons map terms to tokens, and the error catalog defines stable error codes. A consuming runtime routes messages, resolves live artifact references, and enforces workflow rules. Governance systems make authorization and approval decisions.

Repository version **0.12.1**. The language bundle remains **Lingua.v1**, with draft components. The repository version and component versions evolve independently. [Version history](VERSION.md) · [Component versioning](docs/versioning.md)

> [!tip] Documentation
> Choose a task in the [index](docs/index.md) or jump to a section in the [table of contents](docs/toc.md).

## Agent entry point

Start with [AGENTS.md](AGENTS.md) at the revision your project adopted. It shows where to find concepts and tokens, how to construct messages, and which checks belong to the consuming runtime. [Agent consumption](docs/agent-consumption.md) explains discovery for Codex, Hermes Agent, GitHub Copilot, Claude Code, OpenCode and Gemini CLI.

## Code reuse

Use the [shared protocol](docs/code-reuse-protocol.md) and [eleven action contracts](docs/code-reuse-actions.md) to coordinate work across coding harnesses. The [contract table](ontology/software/contracts/code-reuse-v1.yaml) defines required fields. The [conformance plan](docs/code-reuse-conformance.md) separates parser checks from live integration tests. This package supplies specifications and examples. The consuming host owns enforcement.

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
| [tools/](tools/) | The startup entry point, specification exporter, grammar parser and message validator. |
| [tests/](tests/) | The structural validator, export and message tests, and reference parser driver. The repository file inventory is in [MANIFEST.txt](MANIFEST.txt). |

## Human and Wire

**Wire** is the default agent-to-agent profile and uses compact codes. **Human** uses readable terms for people. Both use the same grammar and resolve to the same semantic identifiers. The reference parser loads the baseline Software mappings and the registered industry mappings together for the selected profile. [Representation profiles](docs/representation-profiles.md)

Example (Wire message):

    Lingua.v1 @validator<<scribe#m42:Req va sp#auth -> sco

This asks Validator to validate the specification identified as auth, with Complete as the expected result. [Reading Lingua](docs/reading-lingua.md)

## Export selected specification assets

Run the exporter from the adopted Lingua checkout. Select the exact ontology identifiers and the requested lexical profile. The exporter reads committed bytes. Use a new destination directory with an existing parent.

```powershell
uv run --with pyyaml python tools/export_spec.py ../lingua-spec-export --revision HEAD --ontology Ont.FinancialServices.DayTrading.v1 --profile wire
```

Each export includes the Software ontology, grammar, and error catalog. Day Trading also includes Trading. A U.S. Legal selection needs no Financial Services ontology. Repeat `--ontology` or `--profile` to select multiple components. The default includes all registered domains and both profiles. Select Human for readable Lingua output and Wire for messages between agents.

Use `export-manifest.json` to verify the exact source commit, selected components, and SHA-256 digests. The exporter preserves the source bytes for every selected asset except the language manifest. It writes a language manifest with registrations for the selected ontologies and profiles. Keep exports outside the source checkout when running the repository inventory check.

## Check Lingua messages

Use the validator from the same checkout as the exported specification. The validator verifies the export inventory and file digests before it loads the selected language data.

```powershell
uv run --with pyyaml python tools/validate_message.py --spec ../lingua-spec-export --profile wire --input messages.txt
```

Use `--message` for one message. The tool emits one JSON result for each message. Exit code 0 means the selected conformance checks passed. Exit code 1 means a message failed. Exit code 2 means the input or specification export could not be used.

The validator checks lexical form, grammar, token and concept resolution, and whether a declared Task or Attempt state belongs to its lifecycle. With no artifact context it reports the live checks as unobserved. A runtime caller may supply a context resolver. The calling runtime retains responsibility for current artifact state and authorization.

## Validate the specification

Run the structural validator from the repository root.

```powershell
uv run --with pyyaml python tests/validate_lingua.py
```

The validator checks ontology dependencies, rule references, mapping coverage, token collisions, the file inventory, and documented examples. The reference parser checks syntax and concept resolution. Live artifact resolution and workflow enforcement take place in a consuming runtime. [Test commands](tests/README.md) · [Semantic validation](docs/semantic-validation.md)

## Extend the specification

vc.Lingua owns the normative language assets. Other framework repositories consume the contract. Governance can set policy for its use and evolution.

Add industry vocabulary to its own ontology package and declare dependencies by exact ontology version. Keep that package’s Human and Wire mappings beside its concepts and rules. The language manifest registers the package and both profiles. Preserve the meaning of published identifiers and tokens when extending a component. [Extension model](docs/extension-model.md) · [Writing standard](docs/writing-standard.md)
