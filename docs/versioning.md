# Versioning

Lingua components can evolve independently.

Illustration:

    Lingua.v1
    Gram.v1
    Ont.Software.v1
    Lex.Human.v1
    Lex.Wire.v1
    Err.v1

A new ontology concept does not automatically require a new Lingua grammar version.

Published semantic identifiers must not change meaning. Published tokens must not change meaning within a lexicon profile lineage. Deprecated definitions remain resolvable for historical messages.

A persisted history should retain the original wire representation and the profile identity that parsed it.

## Component status

Every published component declares a `status` in its version manifest.

- `draft` - the component may change in any way. No compatibility guarantee is made. Consumers must not build irreversible dependencies on a draft component.
- `frozen` - published semantic identifiers and tokens must not change meaning within the component's lineage. Deprecated definitions remain resolvable for historical messages.

### Freeze gate

A component freezes only when all of the following hold:

1. The ecosystem review cycle has completed its current round and every finding that blocks the component has been addressed or explicitly waived by the CEO.
2. The reference validator accepts the complete published example corpus for the component.
3. At least one governed delivery cycle has exercised the component in live agent traffic, with recorded parse results and dispositions.
4. The CEO has issued an explicit freeze decision.

Until a freeze decision exists, every component remains `draft`, including lexicons whose token allocation already passed collision analysis. Collision analysis is a precondition for freezing, not a trigger.

### Permitted-change window (draft)

While `draft`, changes are additive: new concepts, new tokens, new grammar alternatives, and corrections to examples or documentation. Within the draft window, additive changes do not bump the component version. Once a token or identifier has appeared in a governed message, changing its meaning requires a new version, even while the component is draft.

The Gram.v1 disambiguation (work-domain task references, the error-code rejection rule, and the lexical analysis contract) lands in Gram.v1 as an additive change while Lingua.v1 is draft.
