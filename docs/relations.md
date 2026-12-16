---
title: "Relations"
document-type: reference
repository: vc.Lingua
updated: "2026-12-15"
---

# Relations

A relation connects a source to a target. `Contains` is the relation that establishes containment and contributes to the canonical artifact address.

Example (Human RELATION-DECLARATION):

    Service#orders Exposes Api#orders
    Service#checkout Calls Api#payments
    Service#orders PublishesTo Topic#order-events
    Service#billing SubscribesTo Topic#order-events
    Specification#order-validation Satisfies FunctionalRequirement#validate-order
    TestCase#invalid-order Tests Service#orders
    Application#ordering DeployedTo Environment#production

A relation can reference subjects from different ontologies in the same profile.

Example (Human RELATION-DECLARATION):

    CivilComplaint#complaint-one References Order#order-one

The [relation catalog](../ontology/software/concepts/relations.yaml) defines available relation terms and their direction. The reference parser checks that the relation and both subject tokens exist. A consuming runtime resolves the two artifact instances and checks whether the relation applies to their types. [Semantic validation](semantic-validation.md)
