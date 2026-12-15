# Reading Lingua

Read a Lingua message from left to right.

Example (Wire message):

    Lingua.v1 @validator<<scribe#m42:Req va sp#auth -> sco

Meaning:

1. `Lingua.v1` selects Lingua version 1.
2. `@validator` identifies the recipient.
3. `<<scribe` identifies the sender.
4. `#m42` identifies the Message.
5. `Req` means Request.
6. `va` means Validate in `Lex.Wire.v1`.
7. `sp#auth` identifies Specification `auth`.
8. `-> sco` states the expected result, Complete.

Human explanation:

> Scribe sends a request to Validator. Validator must validate the `auth` Specification. The expected state is Complete.

Square brackets contain Constraints. Curly braces contain metadata. A slash specifies containment in an ArtifactAddress.