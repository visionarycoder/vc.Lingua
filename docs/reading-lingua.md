---
title: "Reading Lingua"
description: "Read the sender, recipient, request and expected result in a message."
document-type: guide
repository: vc.Lingua
tags: [lingua, basics]
updated: "2027-01-02"
---

# Reading Lingua

Read a Lingua message from left to right.

Example (Wire message):

    Lingua.v1 @validator<<scribe#m42:Req va sp#auth -> sco

Meaning:

1. `Lingua.v1` selects Lingua version 1.
2. `@validator` identifies the recipient.
3. `<<scribe` identifies the sender.
4. `#m42` identifies the Message.
5. `Req` identifies the request body.
6. `va` means Validate in `Lex.Wire.v1`.
7. `sp#auth` identifies Specification `auth`.
8. `-> sco` states the expected result, Complete.

Human explanation:

> Scribe sends a request to Validator. Validator must validate the `auth` Specification. The expected state is Complete.

The envelope may omit the message identifier. A message body that references another message, such as an acknowledgement, carries the identifier in that body.

Square brackets contain constraints. Curly braces contain attributes. A slash specifies containment in an [ArtifactAddress](artifact-addressing.md).

The same form can refer to an industry concept. The Wire token `or` resolves to Trading's `order.order`.

Example (Wire message):

    Lingua.v1 @validator<<scribe#m43:Req va or#order-one -> sco

See the [Human and Wire profiles](representation-profiles.md) for corresponding Human examples.

---

[Documentation index](index.md) · [Table of contents](toc.md)
