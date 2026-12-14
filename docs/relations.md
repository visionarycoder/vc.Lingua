# Relations

A relation connects a source to a target. A relation does not imply containment unless the relation is `Contains`.

Examples:

    Svc#orders Exps Api#orders
    Svc#checkout Calls Api#payments
    Svc#orders PubTo Topc#order-events
    Svc#billing SubTo Topc#order-events
    Spec#order-validation Sat FReq#validate-order
    TCase#invalid-order Tests Svc#orders
    App#ordering DplyTo Env#production

The semantic validator checks whether a relation is valid for the source type and target type.
