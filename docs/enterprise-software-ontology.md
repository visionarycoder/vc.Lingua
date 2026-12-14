# Enterprise software ontology

Ont.Software.v1 provides terms for enterprise application engineering.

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

The core ontology is technology-neutral. Vendor-specific technologies and methodology-specific concepts belong in extension ontologies.

## Example traceability

    FReq#validate-order Addr BReq#process-order
    Spec#order-validation Sat FReq#validate-order
    Svc#orders Impl Spec#order-validation
    TCase#invalid-order Tests Svc#orders

This graph connects a BusinessRequirement to implementation and testing.
