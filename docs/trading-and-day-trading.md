---
title: Trading and Day Trading
description: "Use Trading and its Day Trading extension together."
document-type: reference
repository: vc.Lingua
tags: [lingua, ontologies]
updated: "2027-01-02"
---

# Trading and Day Trading

[Trading](../ontology/financial-services/trading/versions/v1.yaml) defines concepts shared across trading activities, including instruments, market sessions, accounts, orders, fills, positions, and profit and loss. [Day Trading](../ontology/financial-services/day-trading/versions/v1.yaml) depends on Trading and adds rules and concepts for intraday windows, matched opening and closing quantities, and exposure at a cutoff.

## Package files

| Ontology | Rules | Human | Wire |
|---|---|---|---|
| Trading | [Trading rules](../ontology/financial-services/trading/rules/v1.yaml) | [Trading Human](../ontology/financial-services/trading/lexicons/human/v1.yaml) | [Trading Wire](../ontology/financial-services/trading/lexicons/wire/v1.yaml) |
| Day Trading | [Day Trading rules](../ontology/financial-services/day-trading/rules/v1.yaml) | [Day Trading Human](../ontology/financial-services/day-trading/lexicons/human/v1.yaml) | [Day Trading Wire](../ontology/financial-services/day-trading/lexicons/wire/v1.yaml) |

## Worked scenario

An account starts with no position in the instrument. An opening order for 100 units receives two fills of 40 and 60. Each fill references the opening order. A separate closing order receives a fill of 100 units in the opposite direction. The Day Trading record allocates closing quantity to opening quantity within the same trading-day interval. The matched quantity is 100. If the close had filled only 70 units, the other 30 would still be open, and the same-day match would cover only 70.

A cutoff policy can require a flat position within its defined scope. Evaluate that requirement from the position and the policy cutoff. A position can still have exposure after an individual quantity completes a same-day round trip.

A technical design can trace a service and its test case to the Trading rule <code>Ont.FinancialServices.Trading.v1:trading.fill-order</code>. The rule keeps its identity when the implementing service changes.

## Scope

These packages define terms and invariants for describing trading. Trading venue procedures, asset-class conventions, jurisdiction-specific classifications, and particular risk limits need separately defined rules. The [Human and Wire profiles](representation-profiles.md#industry-vocabularies) include mappings for both packages.

---

[Documentation index](index.md) · [Table of contents](toc.md)
