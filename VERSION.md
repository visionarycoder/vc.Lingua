---
title: "VERSION"
description: "Version and change history of the vc.Lingua specification package."
document-type: "reference"
repository: "vc.Lingua"
language: "Standard Technical English"
version: "0.12.1"
tags: [lingua, maintenance]
updated: "2027-01-02"
---

# VERSION

0.12.1

This is the version of the **vc.Lingua** repository: the Lingua v1 deterministic communication language specification package, including the software, financial-services, and U.S. legal ontologies, the grammar, and the Human and Wire lexicons. It is the value shown in the [README](README.md).

## Versioning rules

- The repository version follows `MAJOR.MINOR.PATCH`.
- **MAJOR** – a change to the language contract that breaks existing consumers, such as changing the meaning of a published semantic identifier or token.
- **MINOR** – new concepts, a new lexicon, new grammar productions, new agent integrations, or new validation tooling capability.
- **PATCH** – corrections, clarifications, and link or formatting fixes.
- The language, grammar, ontology, lexicon, and error components evolve independently of the repository version. The [language manifest](language/versions/v1.yaml) identifies the active components and registered industry packages. See [docs/versioning.md](docs/versioning.md).
- When the version changes, update this file and the `updated` date of every changed document.

## Change history

| Version | Date | Summary |
|---------|------|---------|
| 0.12.1 | 2027-01-02 | Added the documentation index and section links. Clarified validation responsibilities and updated page metadata. The language components are unchanged. |
| 0.12.0 | 2026-12-29 | Defined eleven code reuse communication contracts, paired Human and Wire examples, and cross-harness conformance criteria for Codex, Hermes Agent, GitHub Copilot, Claude Code and OpenCode. |
| 0.11.0 | 2026-12-29 | Added 35 core Software concepts and 11 actions for code reuse, duplicate review and index maintenance with Human and Wire mappings. |
| 0.10.0 | 2026-12-15 | Added GitHub Copilot repository instructions and a read-only startup hook. |
| 0.9.0 | 2026-12-15 | Added canonical agent consumption instructions and read-only startup hooks. |
| 0.8.2 | 2026-12-15 | Updated the repository guide, domain documentation, examples, and validation scope to match the current specification. |
| 0.8.1 | 2026-12-15 | Moved industry lexicons into their ontology packages and updated the manifest paths. |
| 0.8.0 | 2026-12-15 | Added Human and Wire lexicon support for Trading, Day Trading, and U.S. Legal. |
| 0.7.0 | 2026-12-15 | Added the U.S. Legal ontology for authority, jurisdiction, proceedings, proof, and outcomes. |
| 0.6.0 | 2026-12-15 | Added the Trading and Day Trading ontologies, their dependency and rules, and structural validation of registered domain packages. |
| 0.5.0 | 2026-12-15 | MSG-02: added the InReview review state (concept state.inreview, wire token rev, human token InReview); extended the task lifecycle with InReview, Approved, and Rejected (additive); documented the workflow states; moved the review terms from open terms to locked terms. New concept: MINOR. |
| 0.4.0 | 2026-12-15 | Extended the Simplified Technical English writing standard to the whole ecosystem; added the locked-term dictionary (docs/locked-terms.md) with open-term records for MSG-02. New concept: MINOR. |
| 0.3.0 | 2026-12-15 | MSG-10: disambiguated TASK-PATH (task references require work-domain symbols); a well-formed error code outside the loaded Err package is rejected with E100; added the lexical analysis contract; added grammar rule fixtures (validator check 9). New validation tooling capability: MINOR. |
| 0.2.0 | 2026-12-15 | MSG-04: corrected every documented Lingua example so it parses under Gram.v1; added the reference parser (tests/gram_reference.py) and validator check 8, which parses every declared example in README.md and docs. New validation tooling capability: MINOR. |
| 0.1.0 | 2026-12-14 | Initial versioned release of the Lingua v1 specification package: the Human and Wire profiles, the software ontology, the grammar, both lexicons, and the structural validator. |
