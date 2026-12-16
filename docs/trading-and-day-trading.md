---
title: Trading and Day Trading
document-type: reference
repository: vc.Lingua
updated: "2026-12-15"
---

# Trading and Day Trading

[Trading](../ontology/financial-services/trading/versions/v1.yaml) defines concepts shared across trading activities, including instruments, market sessions, accounts, orders, fills, positions, and profit and loss. [Day Trading](../ontology/financial-services/day-trading/versions/v1.yaml) depends on Trading and adds rules and concepts for intraday windows, matched opening and closing quantities, and exposure at a cutoff.

## Worked scenario

An opening order for 100 units receives two fills of 40 and 60. Each fill references the opening order. A separate closing order receives a fill of 100 units in the opposite direction. The Day Trading record allocates closing quantity to opening quantity within the same trading-day interval. The matched quantity is 100. If the close had filled only 70 units, the other 30 would still be open, and the same-day match would cover only 70.

A cutoff policy can require a flat position within its defined scope. Evaluate that requirement from the position and the policy cutoff. A position can still have exposure after an individual quantity completes a same-day round trip.

A technical design can trace a service and its test case to the Trading rule <code>Ont.FinancialServices.Trading.v1:trading.fill-order</code>. The rule keeps its identity when the implementing service changes.

## Scope

These packages define terms and invariants for describing trading. Trading venue procedures, asset-class conventions, jurisdiction-specific classifications, and particular risk limits need separately defined rules. The registered packages are available as ontology assets. The existing Human and Wire profiles resolve Software terms. Encoding trading terms in Lingua messages requires a versioned profile and a deterministic way to select the active ontology set.
