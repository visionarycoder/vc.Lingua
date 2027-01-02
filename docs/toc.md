---
title: Lingua table of contents
description: Open the sections of the Lingua documentation in reading order.
document-type: index
repository: vc.Lingua
tags: [lingua, navigation]
updated: "2027-01-02"
---

# Lingua table of contents

Use the [documentation index](index.md) to choose a page by task. This table lists the sections in each document in reading order.

## Getting started

- [Repository overview](../README.md)
  - [Agent entry point](../README.md#agent-entry-point)
  - [Code reuse](../README.md#code-reuse)
  - [Repository structure](../README.md#repository-structure)
  - [Human and Wire](../README.md#human-and-wire)
  - [Export selected specification assets](../README.md#export-selected-specification-assets)
  - [Check Lingua messages](../README.md#check-lingua-messages)
  - [Validate the specification](../README.md#validate-the-specification)
  - [Extend the specification](../README.md#extend-the-specification)
- [Introduction](introduction.md)
- [Lingua language guide](language-guide.md)
  - [Separation of concerns](language-guide.md#separation-of-concerns)
  - [Canonical Wire example](language-guide.md#canonical-wire-example)
- [Reading Lingua](reading-lingua.md)
- [Representation profiles](representation-profiles.md)
  - [Human](representation-profiles.md#human)
  - [Wire](representation-profiles.md#wire)
  - [Industry vocabularies](representation-profiles.md#industry-vocabularies)
  - [Wire token allocation](representation-profiles.md#wire-token-allocation)

## Artifacts and work

- [Artifact addressing](artifact-addressing.md)
- [Relations](relations.md)
- [Tasks and workflows](tasks-and-workflows.md)
  - [Workflow states](tasks-and-workflows.md#workflow-states)

## Ontologies

- [Enterprise software ontology](enterprise-software-ontology.md)
  - [Example traceability](enterprise-software-ontology.md#example-traceability)
  - [Code reuse and duplicate review](enterprise-software-ontology.md#code-reuse-and-duplicate-review)
- [Trading and Day Trading](trading-and-day-trading.md)
  - [Package files](trading-and-day-trading.md#package-files)
  - [Worked scenario](trading-and-day-trading.md#worked-scenario)
  - [Scope](trading-and-day-trading.md#scope)
- [U.S. Legal ontology](us-legal-ontology.md)
  - [Jurisdiction and authority](us-legal-ontology.md#jurisdiction-and-authority)
  - [Worked example](us-legal-ontology.md#worked-example)
  - [Scope and sources](us-legal-ontology.md#scope-and-sources)

## Code reuse

- [Code reuse communication protocol](code-reuse-protocol.md)
  - [Session and message rules](code-reuse-protocol.md#session-and-message-rules)
  - [Required record content](code-reuse-protocol.md#required-record-content)
  - [Decision order and transitions](code-reuse-protocol.md#decision-order-and-transitions)
  - [Replay, rejection and recovery](code-reuse-protocol.md#replay-rejection-and-recovery)
- [Code reuse action contracts](code-reuse-actions.md)
  - [CR-01 RegisterIntent](code-reuse-actions.md#cr-01-registerintent)
  - [CR-02 SearchIntent](code-reuse-actions.md#cr-02-searchintent)
  - [CR-03 ReserveCapability](code-reuse-actions.md#cr-03-reservecapability)
  - [CR-04 ReleaseReservation](code-reuse-actions.md#cr-04-releasereservation)
  - [CR-05 CompareImplementation](code-reuse-actions.md#cr-05-compareimplementation)
  - [CR-06 ReportDuplicate](code-reuse-actions.md#cr-06-reportduplicate)
  - [CR-07 ResolveDuplicate](code-reuse-actions.md#cr-07-resolveduplicate)
  - [CR-08 AuthorizeWrite](code-reuse-actions.md#cr-08-authorizewrite)
  - [CR-09 IndexImplementation](code-reuse-actions.md#cr-09-indeximplementation)
  - [CR-10 ReconcileIndex](code-reuse-actions.md#cr-10-reconcileindex)
  - [CR-11 InvalidateIndexEntry](code-reuse-actions.md#cr-11-invalidateindexentry)
- [Code reuse conformance across coding harnesses](code-reuse-conformance.md)
  - [Harness entry and recovery](code-reuse-conformance.md#harness-entry-and-recovery)
  - [Fixed fixture](code-reuse-conformance.md#fixed-fixture)
  - [Action-level criteria](code-reuse-conformance.md#action-level-criteria)
  - [Cross-harness criteria](code-reuse-conformance.md#cross-harness-criteria)
  - [Additional boundary cases](code-reuse-conformance.md#additional-boundary-cases)
  - [Evidence and pass rule](code-reuse-conformance.md#evidence-and-pass-rule)

## Validation and maintenance

- [Semantic validation](semantic-validation.md)
  - [Error codes](semantic-validation.md#error-codes)
  - [Lexical analysis contract](semantic-validation.md#lexical-analysis-contract)
- [Specification tests](../tests/README.md)
  - [Specification exports](../tests/README.md#specification-exports)
  - [Code reuse exchanges](../tests/README.md#code-reuse-exchanges)
  - [Reference parser](../tests/README.md#reference-parser)
- [Extension model](extension-model.md)
  - [Industry ontologies](extension-model.md#industry-ontologies)
- [Component versioning](versioning.md)
  - [Component status](versioning.md#component-status)
  - [Freeze gate](versioning.md#freeze-gate)
  - [Permitted-change window (draft)](versioning.md#permitted-change-window-draft)
- [Repository version history](../VERSION.md)
  - [Versioning rules](../VERSION.md#versioning-rules)
  - [Change history](../VERSION.md#change-history)
- [Lingua Simplified Technical English writing standard](writing-standard.md)
  - [Scope](writing-standard.md#scope)
  - [Rules](writing-standard.md#rules)
  - [Example](writing-standard.md#example)
- [Locked-term dictionary](locked-terms.md)
  - [Locked terms](locked-terms.md#locked-terms)
  - [Open terms](locked-terms.md#open-terms)

## Agent entry points

- [Agent consumption](agent-consumption.md)
  - [Code reuse sessions](agent-consumption.md#code-reuse-sessions)
  - [Harness references](agent-consumption.md#harness-references)
- [Agent instructions](../AGENTS.md)
  - [Start here](../AGENTS.md#start-here)
  - [Locate the right material](../AGENTS.md#locate-the-right-material)
  - [Read and produce messages](../AGENTS.md#read-and-produce-messages)
  - [Maintain the specification](../AGENTS.md#maintain-the-specification)
- [GitHub Copilot instructions](../.github/copilot-instructions.md)
- [Claude Code entry point](../CLAUDE.md)
- [Gemini CLI entry point](../GEMINI.md)
