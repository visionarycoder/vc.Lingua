---
title: Code reuse communication protocol
description: Shared message rules for discovering existing behavior and controlling proposed source changes.
document-type: reference
repository: vc.Lingua
tags: [lingua, code-reuse]
updated: "2027-01-02"
---

# Code reuse communication protocol

A developer can search for behavior before a method exists. The host checks the proposed source again before it permits a write. Every participant uses the same eleven [action contracts](code-reuse-actions.md) and [conformance criteria](code-reuse-conformance.md).

**Scope.** `CodeReuse.v1` identifies these communication contracts. The [contract table](../ontology/software/contracts/code-reuse-v1.yaml) defines the ordered fields, subject types and response variants. This document defines their meaning. A conflict between the two prevents qualification. Use [Lingua.v1](../language/versions/v1.yaml), [Gram.v1](../grammar/versions/v1.ebnf), Ont.Software.v1 and [Err.v1](../errors/versions/v1.yaml). The contract adds no grammar production or permission. A host must supply the records, authenticated identities and policy decisions. A parser can verify syntax without verifying those facts.

## Session and message rules

1. Before the first request and after reconnect, bind the suite, exact specification commit, contract identifier, Wire mappings, authenticated actor, host, assigned roles and permitted actions. The operator supplies this binding through the trusted session. A language version alone cannot establish compatibility. Check all eleven action mappings and their subject and result mappings. If the binding is absent or incompatible, stop governed work and retain read-only discovery of documentation.
2. Transmit one canonical Wire message at a time. Use UTF-8 without a byte order mark or embedded line breaks. Use one space where the grammar requires a space. Render Human only for inspection. Preserve the original Wire bytes, including identifiers, for audit and retry.
3. Require a unique message identifier in every envelope. Use `Req` with the action and a resolvable subject of the declared type. A staged intent, proposed change or draft finding must already have an immutable address. Qualify ambiguous addresses under [artifact addressing](artifact-addressing.md). Omit constraints and the requested result. The host determines the outcome.
4. Include the request or report prefix from the contract table, followed by exactly the listed fields in order. Require each key once. Detect duplicates before parsing into a dictionary. Each attribute value is a quoted, case-sensitive ASCII identifier matching the grammar's ID production. Empty values, bare tokens, extra keys and reordered fields fail this contract. Only `outcome` and `reason` are literal choices. Other values identify records or messages. Never embed source, vectors, credentials, local paths or free text in attributes.
5. The authenticated host reverses the envelope addresses and assigns a fresh response identifier. A `Rep` repeats the exact action, subject and context. Its `reply` names the request message. Its `receipt` identifies the durable decision. A `Complete` result describes the completed operation. A `Blocked` result records a hold. Neither alters the Task lifecycle. Only the `granted` outcome of AuthorizeWrite can carry a grant.
6. For a rejected request, return `Nak` with the original request identifier and one catalog code. A rejection records no domain change. A valid negative decision with a hold uses the corresponding blocked report. An acknowledgement only confirms delivery. If the sender or request identifier is untrustworthy, log the error locally and send no correlated response. Quarantine invalid replies without sending a reply to a reply.

## Required record content

Every reference resolves within the authenticated suite. The host must verify immutable revisions, scope, provenance and digests before relying on the contents. IDs in examples are short record keys. They convey no privileges.

| Field or subject | Required meaning |
|---|---|
| `ctx` | Work item, suite, repository and workspace, source snapshot digest, approved requirement and ontology revisions, selected contract and specification revision, policy revision and analysis settings. The host binds each request separately to its authenticated principal. |
| ImplementationIntent, `contract`, `scope` | One behavior and its purpose, inputs, outputs, invariants, algorithm constraints, effects, failure cases, dependencies and component boundaries. Identify the permitted owner and the approved work item. Record unresolved facts explicitly. |
| `registration`, `generation`, `search` | Registered intent revision and embedding evidence, exact index generation, and completed query evidence. Include coverage, profile revisions, score rules, candidate and live claim IDs, and applicable prior dispositions. |
| `reservation`, `lease`, `conflict`, `release` | Behavior scope, work item, owner, generation, grant sequence and validity interval. A conflict identifies intersecting scope. A release records the prior lease and reason. Use `cancel`, `complete` or `superseded`. |
| ChangeSet, `comparison` | Base and prospective tree digests, exact proposed bytes digest, affected occurrences, registered and observed intent, source comparisons, active claims and findings. Record original source locations and analyzer settings. |
| DuplicateFinding, `evidence`, `hold` | Candidate and original references, affected scope, comparison basis, behavior evidence, scores when available, reason and release conditions. A pre-draft finding has no proposed source score. Restrict protected matches to opaque identifiers. |
| `disposition`, `approval` | Decision kind, finding revision, rationale, independent decision maker, approved owner, legal call route or corrective work, required verification, and approvals bound to the specific evidence. |
| `decision`, `grant` | Admission result and reason. Bind a grant to the actor, work item, authorized scope, reservation, lease, exact candidate, baseline, generation, policy, expiry and consumption state. Keep the grant in the protected host. |
| SourceOccurrence, `entrySet` | Repository, revision or retained workspace snapshot, project, build context, relative path, namespace, containing types, signature, span and digest. Link each intent and source chunk, input digest, range, dimension and model revision to that occurrence. |
| `event`, `checkpoint`, IndexEntry, `invalidation` | Unique ordered event, source lineage, before and after digests, prior and next journal position, affected entries and reason. Preserve old locations for historical lookup. |
| IndexGeneration, `inventory`, `reconciliation`, `readiness` | Generation and inventory digests at one watermark, expected and observed occurrences and chunks, gaps, orphan entries, lag, profile agreement, independent verifier and verification evidence. |
| `receipt` | Original request and response, authenticated identities, binding, host sequence, inputs and resulting record revisions. Retain prior receipts after later invalidation. |

## Decision order and transitions

The host serializes decisions for overlapping scopes. Use one input snapshot per decision. Record the host sequence, logical time, evidence digests and allocated record IDs. For the same snapshot and IDs, require the same ordered output fields, outcome, errors and effects. Changes to model output or reviewer judgment constitute new input. Never use the harness name as a tie breaker.

| Action | Required prior condition | Resulting condition |
|---|---|---|
| RegisterIntent | Scoped proposal | Registered intent with no reservation |
| SearchIntent | Current registration | Clear search or review or conflict hold |
| ReserveCapability | Current clear search | Exclusive lease or review or conflict hold |
| ReleaseReservation | Live lease with no write in progress | Ended lease and invalid unused grants |
| CompareImplementation | Live lease and isolated candidate | Cleared exact candidate or review or drift hold |
| ReportDuplicate | Staged finding and evidence | Open finding and active hold |
| ResolveDuplicate | Open finding and independent authority | Recorded decision with release conditions outstanding |
| AuthorizeWrite | Clear comparison and current approvals | Unused grant or active hold |
| IndexImplementation | Verified source event at the next position | Staged occurrence and advanced checkpoint |
| ReconcileIndex | Comparable generation and inventory | Verified readiness or divergence hold |
| InvalidateIndexEntry | Superseding event for a live occurrence | Withdrawn live entries and advanced checkpoint |

The host must reject a new request that attempts to repeat a terminal transition with `E501`. Apply the replay rules first. An in-flight write prevents lease release with `E503`. Ended or expired leases require a fresh search. Concurrent work must remain blocked on an affected scope until the original write and journal event have a known outcome.

**Discovery.** RegisterIntent records one behavior. SearchIntent compares its intent embedding, contracts and symbols with current implementations, approved shared capabilities and pending claims. A proposed method requires no source at this stage. Resolve all matching chunks to occurrences. Include exact and structural matches whenever available. Use the recorded scoring scale, rounding rule and inclusive threshold per representation. Take the highest eligible chunk score per occurrence per representation. Union the matches. Never combine scores from incompatible vector spaces. Within each representation sort by descending score and then ascending ordinal occurrence ID. Evaluate complete candidate sets. A partial result cannot clear a request.

**Reservation.** A clear search permits a reservation request. The host must repeat the check and acquire the scope as one serialized decision. Order simultaneous requests by the host's durable acceptance sequence. An unresolved match takes precedence over a competing claim. Record both in evidence when both exist. A conflicting agent must wait and search again. No agent may draft a new implementation under another agent's claim. A holder may prepare an isolated proposal during the half-open interval from lease start through the instant before expiry. On cancellation, expiry or release, invalidate unused grants. A new holder must obtain a fresh search and lease.

**Comparison.** Before persistence, CompareImplementation checks the whole prospective result against the registered intent, both embedding sets, token and syntax fingerprints, existing code, pending changes and its own new bodies. Preserve exact, partial and structural evidence even when an embedding misses a match. If both apply, report drift before review and retain every match. Drift requires a corrected scope and fresh registration. For a review outcome, hold the affected behavior and submit ReportDuplicate. A reviewer may also report a legacy duplicate without a reservation. Evidence for one occurrence cannot dismiss another occurrence.

**Resolution.** An authorized independent decision owner uses ResolveDuplicate. An open finding becomes decided. The following conditions determine when the host can clear that finding's hold. Fresh admission checks remain mandatory.

| Disposition kind | Permitted route |
|---|---|
| `reuse` | Verify the permitted call to the authoritative owner. Reserve only the integration change. Reject a copied body. |
| `extend` | Obtain owner approval and verify caller compatibility. Register only the approved change at the owner or the uncovered scope. |
| `consolidate` | Link corrective work, migrate callers, verify removal and regression evidence, and reconcile the index before dependent work proceeds. |
| `distinct` | Record independent behavior or a false positive with its precise scope. Reapply only while source, requirements, ownership, comparison basis and policy remain identical. |

A disposition cannot legalize a forbidden dependency. The host reopens the affected review on evidence drift. A creator, contributor or maintainer cannot become independent by changing harnesses. Preserve other holds on the same work.

**Admission.** A clear comparison permits a request for authorization. A newly discovered hold produces `held`. Verify mandatory approvals, the lease and the exact comparison again at consumption. A changed input invalidates the grant. Only the protected host may consume it once, apply the checked bytes and record the resulting change event. AuthorizeWrite never changes the source itself. Suspend further conflicting writes until the changed scope has current provisional coverage. After a package change or integration, require an independent review of the actual result. A grant cannot establish merge readiness.

**Index maintenance.** For initial capture, use the registered inventory and a starting checkpoint. For development changes, use ordered events from verified writes, imports or observed workspace changes. A new event must immediately exclude affected stale evidence from admission. InvalidateIndexEntry withdraws obsolete occurrences. IndexImplementation stages replacement occurrences. A replacement that requires both actions uses two ordered journal records for the same change. No clearance is possible between those records. A deletion requires withdrawal only. A move must retire the old location. A new occurrence must contain both complete vector sets. Track provisional work separately from accepted reuse targets.

ReconcileIndex checks the staged generation against the independently captured inventory at the same checkpoint. An observed mismatch returns `diverged`. Missing prerequisites reject the request. A verified report permits the host to publish both sets and metadata atomically only while the watermark and approvals remain current. Retain the prior generation for audit. Never allow a stale generation to authorize newer work.

## Replay, rejection and recovery

Use the authenticated suite, sender and request identifier as the idempotency key across sessions and harnesses. The host must verify identity and access before returning historical evidence. Serialize duplicates at the first request. Persist the terminal reply and domain changes together. Exact retransmission returns the original response bytes with no new effect. Reuse of the key with different request bytes fails with `E102`. Repeating a grant receipt cannot renew or consume a grant. The host must also deduplicate an already processed event by stream and event identity under a fresh message ID. Return a newly correlated receipt for the same effect. Divergent event data requires reconciliation.

If the sender cannot establish the outcome, retain the pending ID, recover the session binding and retry only the original Wire bytes. A timeout grants no authority. After a terminal rejection or a change of input, use a fresh ID. Ignore an identical duplicate response. Quarantine an unknown, misrouted, contradictory or stale response and verify the durable record. Never release a hold based on an old receipt.

Check the trusted session binding before decoding messages. Apply [semantic validation](semantic-validation.md) in its published order. Stop at the first failing stage. Check the field contract after concept resolution and before live reference lookup. Within a stage, check fields in contract order and use the first applicable rule below. Perform all checks before mutation. Do not disclose restricted details to a caller who lacks access. A blocked report requires an otherwise valid request. If an action fails a prerequisite, reject the request before considering its blocked outcomes.

| Condition | Required result |
|---|---|
| Invalid grammar, version, category or unknown symbol | Preserve the reference parser's top-level Err.v1 result. |
| Unsupported contract binding or incompatible Wire mapping | `E201` for a contract mismatch, `E203` for a lexicon mismatch. |
| Missing, duplicated, reordered, unexpected or incorrectly quoted field, invalid outcome or changed retry | `E102` |
| Unresolved, ambiguous or invalid containment path | `E400`, `E401` or `E402`, respectively |
| Invalid transition, ended lease or previously consumed grant on a new attempt | `E501` |
| Stale comparison, journal gap, incomplete evidence or missing prerequisite | `E503` |
| Unsupported action or wrong subject type | `E601` or `E602`, respectively |
| Unauthorized role, self-review or unauthorized lease holder | `E701` |
| Missing required independent approval | `E702` |
| Scope outside the grant | `E703` |

An authenticated session with incomplete capabilities must remain read-only for the affected work. A receiver must never silently translate a missing action to a generic request.

---

[Documentation index](index.md) · [Table of contents](toc.md)
