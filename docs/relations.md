# Relations

A relation connects a source to a target. A relation does not imply containment unless the relation is `Contains`.

Example (Human RELATION-DECLARATION):

    Service#orders Exposes Api#orders
    Service#checkout Calls Api#payments
    Service#orders PublishesTo Topic#order-events
    Service#billing SubscribesTo Topic#order-events
    Specification#order-validation Satisfies FunctionalRequirement#validate-order
    TestCase#invalid-order Tests Service#orders
    Application#ordering DeployedTo Environment#production

The semantic validator checks whether a relation is valid for the source type and target type.
