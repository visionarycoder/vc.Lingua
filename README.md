# Lingua v1 specification package

Lingua is a deterministic symbolic language for communication between software-development agents. The primary domain is enterprise application development.

Repository version: 0.8.0. See [VERSION.md](VERSION.md) for the versioning rules and change history.

This package defines:

- `Lingua.v1`
- `Gram.v1`
- `Ont.Software.v1`
- `Lex.Human.v1`
- `Lex.Wire.v1`
- `Err.v1`
- artifact addressing, containment, relations, tasks, workflows, validation, versioning, and extension rules

The package also registers [Trading and Day Trading](docs/trading-and-day-trading.md) in Financial Services and the [U.S. Legal ontology](docs/us-legal-ontology.md). All three are available in the [Human and Wire profiles](docs/representation-profiles.md#industry-vocabularies).

## Normative principles

1. The ontology defines meaning.
2. The grammar defines structure.
3. A lexicon defines a surface representation.
4. All lexicon profiles map to the same semantic identifiers.
5. A profile must not change semantic meaning.
6. Wire is the default agent-to-agent profile.
7. Human is a rendering for people, not a transmission format.
8. Human content uses the Lingua Simplified Technical English writing standard.
9. Published semantic identifiers do not change meaning.
10. Published tokens do not change meaning within their profile lineage.
11. Domain-specific technologies belong in extension ontologies, not in the enterprise software core.

## Repository ownership

The normative language assets belong in `vc.Lingua`. Other framework repositories consume the language contract. Governance can govern use and evolution without owning the language definitions.