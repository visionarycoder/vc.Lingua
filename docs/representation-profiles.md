# Representation profiles

Lingua v1 has two lexical profiles. The profiles share one semantic model.

## Human

`Lex.Human.v1` uses full ontology terms. It is structured Lingua for people. Human is a rendering. It is not transmitted between agents and is not the stored wire representation.

Example (Human message):

    Lingua.v1 @validator<<scribe#m42:Req Validate Specification#auth -> Complete

## Wire

`Lex.Wire.v1` is the default agent-to-agent profile. It uses lowercase codes of two to four characters. Wire uses the same grammar as Human.

Example (Wire message):

    Lingua.v1 @validator<<scribe#m42:Req va sp#auth -> sco

## Wire token allocation

Wire codes are allocated deterministically from canonical concept identifiers. For each concept, the allocator tries candidates in this order:

1. The first two characters of the concept name.
2. The domain initial plus the first two characters of the concept name.
3. The first three characters of the concept name.
4. The first four characters of the concept name.
5. The first and last characters of the concept name.
6. The domain initial plus the first three characters of the concept name.
7. A systematic scan of unused two-character codes, then three-character codes.

Codes are lowercase, two to four characters, and globally unique across all domains. The codes `true`, `false`, `yes`, `no`, `on`, and `off` are reserved because a YAML representation would parse them as booleans. A code must not have the shape `v` followed by a digit, because that shape collides with the grammar's VERSION-REF production. The allocation passed a global collision analysis before freeze; `tests/validate_lingua.py` enforces uniqueness and shape.

A profile changes representation. A profile does not change meaning.