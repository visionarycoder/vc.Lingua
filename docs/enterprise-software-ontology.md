---
title: "Enterprise software ontology"
description: "Trace engineering work across Software concepts."
document-type: reference
repository: vc.Lingua
tags: [lingua, ontologies]
updated: "2027-01-02"
---

# Enterprise software ontology

[Ont.Software.v1](../ontology/software/versions/v1.yaml) provides terms for enterprise application engineering. It supplies the [baseline Human mappings](../lexicons/human/v1.yaml) and [baseline Wire mappings](../lexicons/wire/v1.yaml).

The ontology includes these domains:

- Work and requirements
- Architecture
- Application and code
- Integration and messaging
- Data
- Security
- Testing and quality
- Delivery and deployment
- Operations and observability
- Documentation
- Source control
- Governance
- Actions, states, constraints, relations, and meta concepts

The ontology is technology-neutral. Vendor-specific technologies and methodology-specific concepts belong in extension ontologies. Business vocabulary such as trading orders and civil complaints comes from its registered industry ontology. Software and industry terms can appear in the same message. [Extension model](extension-model.md)

## Example traceability

Example (Human RELATION-DECLARATION):

    FunctionalRequirement#validate-order Addresses BusinessRequirement#process-order
    Specification#order-validation Satisfies FunctionalRequirement#validate-order
    Service#orders Implements Specification#order-validation
    TestCase#invalid-order Tests Service#orders

This graph connects a BusinessRequirement to implementation and testing.

## Code reuse and duplicate review

Use the [code reuse protocol](code-reuse-protocol.md) and [action contracts](code-reuse-actions.md) for message exchange.

The core [reuse vocabulary](../ontology/software/concepts/reuse.yaml) describes proposed behavior, source occurrences, search evidence, reservations and decisions. The [actions](../ontology/software/concepts/actions.yaml) express requests and reports. Both use the existing Software profiles.

Before a method exists, an agent can register an ImplementationIntent and search by IntentEmbedding. A CapabilityReservation identifies who may pursue the behavior. It does not authorize a source write. After drafting, the agent can compare a SourceEmbedding and the observed intent with existing work. A SimilarityScore supplies evidence. An independent reviewer can record a FalsePositive when equal syntax serves different business rules.

Example (Human RELATION-DECLARATION):

    IntentEmbedding#requested DerivedFrom ImplementationIntent#round-total
    CapabilityReservation#claim References ImplementationIntent#round-total
    SourceOccurrence#body LocatedIn SourceFile#totals
    SourceEmbedding#actual DerivedFrom SourceOccurrence#body
    IndexGeneration#current Contains IndexEntry#entry
    IndexEntry#entry References SourceEmbedding#actual
    DuplicateFinding#match References ReuseCandidate#existing
    DuplicateDisposition#review References DuplicateFinding#match
    ReuseDecision#call References DuplicateDisposition#review

The consuming runtime verifies the actor, work item, source revision, lease and authorization. Parsing an AuthorizeWrite message cannot grant access. An IndexCheckpoint records progress. Only a verified IndexReadiness assessment describes whether the index covers the requested scope.

---

[Documentation index](index.md) · [Table of contents](toc.md)
