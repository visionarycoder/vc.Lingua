---
title: "Locked-term dictionary"
description: "Check the agreed meaning of an ambiguous term."
document-type: reference
repository: vc.Lingua
tags: [lingua, maintenance]
updated: "2027-01-02"
---

# Locked-term dictionary

This dictionary locks the meaning of terms that the ecosystem uses in more
than one sense or that carry governance weight. Every repository and every
suite must use each locked term only in its locked meaning.

Rules:

1. A document must not use a locked term in a meaning that is not listed
   here.
2. If a document needs a meaning that is not listed here, the term is
   ambiguous. Add a dictionary entry before first use, or choose a
   different word.
3. The source of truth column names the document that defines the term.
   If this dictionary and the source of truth disagree, the source of
   truth wins and the dictionary entry must be corrected.
4. Terms that governance has not resolved are listed under "Open terms".
   A document must not use an open term as a state name or a decision.

## Locked terms

| Term | Locked meaning | Source of truth |
|------|----------------|-----------------|
| authoritative (source, artifact) | When two sources disagree, the authoritative source wins. vc.Lingua is the authoritative source for agent vocabulary and message content (CEO decision D1). | CEO decision D1 (framework-messaging-gap-review DECISIONS.md) |
| baseline | A recorded set of component revisions that verification uses as its reference. A baseline does not change while verification runs. | vc.Framework/docs/adoption.md |
| canonical (form, example) | The single reference form that other renderings must preserve. The canonical Lingua example is the reference for message syntax. | vc.Lingua/docs/language-guide.md |
| deterministic | Same input produces the same output. A deterministic tool uses no randomness, no network, no language-model inference, and no wall-clock timestamps in its output. | vc.Lingua/docs/semantic-validation.md |
| draft | Component status. A draft component is under revision; changes are permitted within the documented window. See the component status section. | vc.Lingua/docs/versioning.md#component-status |
| ecosystem | The five framework repositories (vc.Framework, vc.Governance, vc.Ifx, vc.Agentic, vc.Lingua) and the suites built on them. | This document |
| fragment | An example line that is not a complete Lingua message envelope. A fragment is not a message; a validator must reject it as a message. | vc.Lingua/grammar/versions/v1.ebnf (MESSAGE production) |
| frozen | Component status. A frozen component passed the freeze gate (four criteria in vc.Lingua/docs/versioning.md#freeze-gate). A frozen component does not change except through a documented exception. "Frozen" never means "the idea is confirmed": nothing freezes until it is validated in practice (CEO decision D6). | vc.Lingua/docs/versioning.md#freeze-gate |
| gate | Two meanings, both locked; context decides which one applies, and a sentence must not mix them. (1) Repository gate: a check command that must pass before commit or merge, listed in the repository AGENTS.md. (2) Readiness gate: a lifecycle gate (for example `ready`, `design`, `planned`) that controls dispatch in vc.Framework. | (1) repository AGENTS.md files; (2) vc.Framework/docs/operations.md |
| lock, pin | To record the exact commit SHA of a component in a lock file (framework-lock.json, PIN.json). Pinned: the SHA or hash is verified at runtime; a mismatch is an error, not a warning. | vc.Framework/framework-lock.json; vc.Agentic/tools/lingua_validate/README.md |
| message (Lingua message) | A communication unit in the Lingua.v1 format, exchanged between agents. A message has a version, recipient, sender, optional envelope message identifier, and one body. | [Gram.v1](../grammar/versions/v1.ebnf) |
| profile | A representation with registered mappings for the same semantic identifiers. Human uses readable terms. Wire uses compact codes. | [Representation profiles](representation-profiles.md) |
| review states | The workflow review states are locked: InReview (rev) = the work is complete and waits for review; Approved (sap) = a reviewer accepted the work; Rejected (rej) = a reviewer requested changes. Ready (sre) is the pre-work state; do not use Ready to mean review-ready. | vc.Lingua/ontology/software/workflow/v1.yaml; vc.Lingua/lexicons/wire/v1.yaml |
| specification | Two meanings, both locked. (1) Specification (human profile) / sp (wire): a work-domain item that describes required behavior. (2) specification package: the vendored Lingua v1 definition files (lexicons, grammar, ontologies, error codes) that a validator checks against. | (1) [Software work concepts](../ontology/software/concepts/work.yaml), (2) [Lingua package manifest](../MANIFEST.txt) |
| Standard Technical English (STE) | The writing standard defined in vc.Lingua/docs/writing-standard.md. The ecosystem does not claim compliance with ASD-STE100. | vc.Lingua/docs/writing-standard.md |
| status | Two meanings, both locked; a document must not mix them. (1) Component or document status: `draft` or `frozen`. (2) Task or attempt lifecycle state: a state in the loaded workflow lifecycle table (for example Pending, Ready, Active, Complete). | (1) vc.Lingua/docs/versioning.md#component-status; (2) vc.Lingua/ontology/software/workflow/v1.yaml |
| suite | A governed application project built on the framework (for example vc.App.Latimessis). A suite consumes the framework repositories; a suite does not edit them. | vc.Governance AGENTS.md |
| Validate / validation | Two meanings, both locked. (1) Validate (human) / va (wire): the Lingua operation token for a validate action. (2) validation: the execution of a repository gate or a verification check. | (1) vc.Lingua/lexicons/*/v1.yaml; (2) repository AGENTS.md files |

## Open terms

Governance has not resolved these terms. A document must not use them as a
state name or as a decision until the open item is resolved.

| Term | Why it is open |
|------|----------------|
| surface | The term appears in framework and suite documents without an ecosystem-wide definition. Do not use it until governance defines it. |

---

[Documentation index](index.md) · [Table of contents](toc.md)
