---
title: "Lingua language guide"
description: "Compare the same request in Wire and Human."
document-type: guide
repository: vc.Lingua
tags: [lingua, basics]
updated: "2027-01-02"
---

# Lingua language guide

Lingua is a structured symbolic language for exchanging engineering and industry facts and requests between agents.

## Separation of concerns

- Gram defines structure.
- Ont defines meaning.
- Lex defines representation.
- Err defines stable error semantics.

## Canonical Wire example

Example (Wire message):

    Lingua.v1 @validator<<scribe#m42:Req va sp#auth [fr=".NET",cla="C#"] -> sco

The Human form uses the same grammar and semantic identifiers.

Example (Human message):

    Lingua.v1 @validator<<scribe#m42:Req Validate Specification#auth [Framework=".NET",Language="C#"] -> Complete

Use the [language manifest](../language/versions/v1.yaml) to find the baseline lexicons and the registered industry mappings. A message can combine Software action and state terms with an industry reference. [Representation profiles](representation-profiles.md#industry-vocabularies)

---

[Documentation index](index.md) · [Table of contents](toc.md)
