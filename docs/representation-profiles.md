---
title: "Representation profiles"
description: "Choose Human or Wire and resolve industry tokens."
document-type: reference
repository: vc.Lingua
tags: [lingua, basics]
updated: "2027-01-02"
---

# Representation profiles

Lingua v1 has two lexical profiles. The profiles share one semantic model.

## Human

`Lex.Human.v1` uses readable ontology terms. Use Human to show a structured message to a person. Use Wire for agent-to-agent transmission and stored Wire history.

Example (Human message):

    Lingua.v1 @validator<<scribe#m42:Req Validate Specification#auth -> Complete

## Wire

`Lex.Wire.v1` is the default agent-to-agent profile. It uses lowercase codes of two to four characters. Wire uses the same grammar as Human.

Example (Wire message):

    Lingua.v1 @validator<<scribe#m42:Req va sp#auth -> sco

## Industry vocabularies

The language manifest registers a Human and Wire mapping file for each supported industry ontology under `domainLexicons`. The industry mapping files live alongside the concepts and rules in each ontology package. The reference parser loads those files together with the baseline Software mappings for the selected profile. Tokens are unique within the resulting profile, so a message can reference Software and industry concepts under the same grammar.

Each industry mapping resolves to a qualified identifier of the form `<ontology-version-id>:<local-concept-id>`. For example, Human token Order and Wire token or resolve to `Ont.FinancialServices.Trading.v1:order.order`. The Software identifiers and tokens retain their original form.

Example (Human message):

    Lingua.v1 @validator<<scribe#m43:Req Validate Order#order-one -> Complete
    Lingua.v1 @validator<<scribe#m44:Req Validate SameDayRoundTrip#round-trip-one -> Complete
    Lingua.v1 @validator<<scribe#m45:Req Validate CivilComplaint#complaint-one -> Complete
    Lingua.v1 @validator<<scribe#m46:Decl CivilComplaint#complaint-one References Order#order-one

Example (Wire message):

    Lingua.v1 @validator<<scribe#m43:Req va or#order-one -> sco
    Lingua.v1 @validator<<scribe#m44:Req va isa#round-trip-one -> sco
    Lingua.v1 @validator<<scribe#m45:Req va pci#complaint-one -> sco
    Lingua.v1 @validator<<scribe#m46:Decl pci#complaint-one rre or#order-one

## Wire token allocation

Wire codes are allocated deterministically from canonical concept identifiers. For each concept, the allocator tries candidates in this order:

1. The first two characters of the concept name.
2. The domain initial plus the first two characters of the concept name.
3. The first three characters of the concept name.
4. The first four characters of the concept name.
5. The first and last characters of the concept name.
6. The domain initial plus the first three characters of the concept name.
7. A systematic scan of unused two-character codes, then three-character codes.

Codes are lowercase, two to four characters, and globally unique across all domains loaded in the same profile. Extensions allocate codes from the remaining pool after reserving all existing mappings. The codes `true`, `false`, `yes`, `no`, `on`, and `off` are reserved because a YAML representation would parse them as booleans. A code must not have the shape `v` followed by a digit, because that shape collides with the grammar's VERSION-REF production. The [structural validator](../tests/README.md) checks token shape and collisions across the mappings in each active profile.

A profile changes representation. A profile does not change meaning.

---

[Documentation index](index.md) · [Table of contents](toc.md)
