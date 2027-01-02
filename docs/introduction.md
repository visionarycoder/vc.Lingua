---
title: "Introduction"
description: "Learn how the grammar, lexical profiles and ontologies work together."
document-type: guide
repository: vc.Lingua
tags: [lingua, basics]
updated: "2027-01-02"
---

# Introduction

Lingua gives agents a shared way to exchange requests, facts, state changes, and references. The versioned grammar defines how to read the message. The selected lexical profile maps the words or codes in the message to ontology concepts.

The Software ontology covers application engineering and provides the shared work and workflow vocabulary. Trading, Day Trading, and U.S. Legal add independent domain concepts. Day Trading imports Trading. A message can reference more than one ontology using a single profile. [Language guide](language-guide.md) · [Representation profiles](representation-profiles.md)

The reference parser reads the grammar and resolves tokens and concepts. A consuming runtime routes and schedules work, resolves artifact instances, and applies workflow rules. External governance systems supply authorization and approval policy. [Semantic validation](semantic-validation.md)

---

[Documentation index](index.md) · [Table of contents](toc.md)
