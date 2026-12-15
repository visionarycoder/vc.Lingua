# Lingua Simplified Technical English writing standard

This document defines the writing standard for all human-readable content
in the ecosystem: the five framework repositories, every suite document,
agent instructions, and reports.

Lingua does not claim compliance with ASD-STE100. Lingua uses its own
Simplified Technical English rules.

## Scope

1. Every Markdown document in the ecosystem must follow these rules.
2. Every document must use each locked term only in its locked meaning.
   The locked-term dictionary is `docs/locked-terms.md`.
3. If a document needs a term that the dictionary does not list and the
   meaning is ambiguous, add a dictionary entry before first use.
4. A document must not use a term listed under "Open terms" as a state
   name or as a decision.
5. Agent-to-agent message content follows the Lingua lexicons and
   grammar; this standard governs the human-readable content around the
   messages (documentation, reports, instructions).

## Rules

1. Use one preferred term for one concept.
2. Do not use synonyms only to make text different.
3. Use short declarative sentences.
4. Use active voice when the actor is important.
5. Put a condition before the required action when this improves clarity.
6. Use explicit nouns when a pronoun can be ambiguous.
7. Use ontology terms exactly and consistently.
8. Remove unnecessary modifiers.
9. Use positive instructions when possible.
10. Use `must`, `must not`, `should`, and `may` consistently in normative text.
11. Keep one primary instruction or fact in each sentence when possible.
12. Define an abbreviation before a human reader must interpret it.
13. Prefer a concrete engineering term to a general word such as `thing`, `item`, or `stuff`.

## Example

Preferred:

> The resolver locates the Artifact. The resolver validates the containment hierarchy. The resolver returns the canonical ArtifactAddress.

Avoid:

> After locating it, the resolver checks everything and then returns it when it is valid.
