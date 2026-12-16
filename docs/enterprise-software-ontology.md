---
title: "Enterprise software ontology"
document-type: reference
repository: vc.Lingua
updated: "2026-12-15"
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
