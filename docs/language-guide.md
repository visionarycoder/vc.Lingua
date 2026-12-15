# Lingua language guide

Lingua is a structured symbolic language for software-development agents.

## Separation of concerns

- Gram defines structure.
- Ont defines meaning.
- Lex defines representation.
- Err defines stable error semantics.

## Canonical Wire example

Example (Wire message):

    Lingua.v1 @validator<<scribe#m42:Req va sp#auth [fr=".NET",cla="C#"] -> sco

The same semantic message can use another Lex profile. Translation always resolves through the ontology semantic identifier.
