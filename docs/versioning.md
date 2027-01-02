---
title: "Versioning"
description: "Check draft and frozen status for language components."
document-type: reference
repository: vc.Lingua
tags: [lingua, maintenance]
updated: "2027-01-02"
---

# Versioning

Lingua components can evolve independently.

Illustration:

    Lingua.v1
    Gram.v1
    Ont.Software.v1
    Ont.FinancialServices.Trading.v1
    Ont.FinancialServices.DayTrading.v1
    Ont.Legal.US.v1
    Lex.Human.v1
    Lex.Wire.v1
    Err.v1

A manifest revision can register new ontology or lexicon versions while retaining the language and grammar versions. [Repository version history](../VERSION.md) records package changes separately.

Published semantic identifiers must not change meaning. Published tokens must not change meaning within a lexicon profile lineage. Deprecated definitions remain resolvable for historical messages.

A persisted history should retain the original Wire representation and the profile identity that parsed it. Retain the exact specification revision when a replay must load the same set of registered mappings.

## Component status

The language, ontology, lexicon, and error metadata declare their status. The grammar file is selected by the language manifest.

- `draft` means the component is under revision and follows the permitted-change window below.
- `frozen` means the component passed the freeze gate. Published identifiers and tokens retain their meanings within the component's lineage. Deprecated definitions remain resolvable for historical messages.

### Freeze gate

A component freezes only when all of the following hold:

1. The ecosystem review cycle has completed its current round and every finding that blocks the component has been addressed or explicitly waived by the CEO.
2. The reference validator accepts the complete published example corpus for the component.
3. At least one governed delivery cycle has exercised the component in live agent traffic, with recorded parse results and dispositions.
4. The CEO has issued an explicit freeze decision.

Until a freeze decision exists, every component remains `draft`, including lexicons whose token allocation already passed collision analysis. Collision analysis is a precondition for freezing, not a trigger.

### Permitted-change window (draft)

While `draft`, changes are additive: new concepts, new tokens, new grammar alternatives, and corrections to examples or documentation. Within the draft window, additive changes do not bump the component version. Once a token or identifier has appeared in a governed message, changing its meaning requires a new version, even while the component is draft.

The current [Lingua.v1 manifest](../language/versions/v1.yaml) records the permitted changes. The draft reference tooling accepts the documented examples under the registered baseline and industry lexicons.

---

[Documentation index](index.md) · [Table of contents](toc.md)
