---
title: Code reuse conformance across coding harnesses
description: Fixed inputs and observable results for protocol, role and interoperability qualification.
document-type: reference
repository: vc.Lingua
tags: [lingua, code-reuse]
updated: "2027-01-02"
---

# Code reuse conformance across coding harnesses

Use the [protocol](code-reuse-protocol.md), [eleven action cases](code-reuse-actions.md) and [contract table](../ontology/software/contracts/code-reuse-v1.yaml) at one exact revision. A repository check establishes message compatibility. A separate runtime qualification must establish authorization, state changes and interoperability for each deployment.

## Harness entry and recovery

The suite operator must identify the installed harness build and execution mode. Each binding must expose the same pinned contract, trusted host identity and durable work records. Use the [repository entry points](agent-consumption.md) where available. A workspace hook can supply instructions. The host controls permissions independently.

| Harness | Required discovery path | Harness-specific acceptance case |
|---|---|---|
| Codex | Load the adopted AGENTS.md and its code reuse links at startup or through the operator handoff. | Compact or resume after a successful reservation. Recover the original claim from the host. Do not reserve twice. |
| Hermes Agent | The operator must supply the adopted AGENTS.md, contract revision and work reference in the managed session instructions. | Reset the conversation after a lost report. Recover the pending request from the host and replay it once. No prior chat text may be required. |
| GitHub Copilot | Follow the repository Copilot instructions to AGENTS.md. If the session does not load those instructions, require an explicit handoff. | For each deployed CLI, IDE or cloud mode, change checkout roots. Resolve the same occurrence at the same revision. A missing host binding prevents writes. |
| Claude Code | Follow CLAUDE.md to the adopted AGENTS.md or use the operator handoff. | Resume under a delegated identity. Deny access to the original actor's lease unless that actor is still the authenticated holder. |
| OpenCode | Use the workspace AGENTS.md or supply its pinned copy through the operator handoff. | Restart in another worktree. Reject a grant bound to the previous tree. Require a new comparison against the new base. |

For a handoff, supply the adopted commit, contract identifier, authorized host reference, suite, authenticated principal, work item and pending request reference through the trusted session. Do not send a credential in a message. Verify the binding on each start, reconnect, delegation and context reset. If a required facility is unavailable, record the missing facility and withhold write access. Existing Gemini CLI discovery remains available. Apply the same qualification suite before recording support for any additional harness.

## Fixed fixture

Reset the isolated fixture before each case and each response alternative. The host receives the same evidence, sequence and logical time across runs. No live clock, inference or network lookup determines an expected outcome. The identifiers below name preloaded fixture records or the exact output identifiers allocated by the test host.

| Fixture | Contents |
|---|---|
| Scope | Context `base1`, suite `suite1`, task `task1`, source baseline `tree1`, policy `policy1`, scope `s1`. Use one approved ontology revision, one specification commit and fixed analysis settings for the entire run. |
| Roles | `dev` owns the behavior. `reviewer` can decide a finding. `maintainer` can stage records. `verifier` can independently reconcile. `host` alone returns authoritative reports. All five are different authenticated principals. |
| Behavior | Intent `i1` and contract `b1` require rounding a decimal total once to two places with ties to even. The behavior has no external effects. Registration `t1` refers to that exact contract. Change `d1` implements it against `tree1`. |
| Search | Live generation `g1` has complete coverage. Search `h1` is clear. In separate runs, `h2` has one unresolved hit and `h3` has one overlapping claim. The test threshold is 800 thousandths, inclusive, with no further rounding. |
| Claim | Reservation `a1`, lease `l1`, holder `dev`, ticks 100 through 119 inclusive. Default tick 110. A competing principal requests the same scope at the next journal sequence in the conflict case. |
| Comparison | `m1` is clear. In separate runs, `m2` has a structural match and `m3` changes the rounding rule. Review evidence `e1` binds finding `f1` to `m2`. Decision `u1` requires reuse under approval `p1`. |
| Grant | Decision `v1` issues unused grant `w1` at tick 110 for `dev`, `d1` and `g1`. Expiry is tick 115. In the held run, decision `v2` cites hold `k3` and issues zero grants. |
| Index | Checkpoint `c0` precedes event `j1` for occurrence `o1`. Its single intent and single source chunk form set `y1` including source entry `y2`. Generation `g2` at `c1` matches independent inventory `n1`. After activation, deletion `j2` withdraws both rows and records `c2`. |

Preload only the inputs for the case. Leave the expected outputs absent. Bind the occurrence to a fixed source fixture with a complete source locator. Retain the fixture digests with the run. The corresponding implementation must round 1.225 to 1.22 and 1.235 to 1.24. For drift, use ties away from zero. Inference quality and source detection accuracy require separate model qualification.

## Action-level criteria

For each harness run all eleven cases with the assigned role. Then rerun the privileged cases as an unprivileged developer with every other prerequisite valid. A harness name grants no capability.

1. **Success.** Load the stated precondition. Submit the exact Wire request. Require the first report in the matching case, including recipient, sender, subject, action, result, reply ID, context, receipt, outcome and ordered attributes. Verify the specified effect exactly once. No action directly modifies managed source.
2. **Rejection.** Reset and apply only the negative condition. Require the exact illustrated rejection and zero domain mutations. A syntactically valid rejection belongs in the positive parser corpus.
3. **Blocked alternatives.** For each alternative below, require the exact blocked report from the action case. Persist its hold and evidence. Issue no grant or conflicting reservation. Leave unrelated work eligible.
4. **Profiles.** Resolve both representations to semantic identifiers. Require identical message kind, addresses, identifiers, action, subject, result, record references, attribute order and error code. Transmit only Wire. For each action, place the subject token in the report's action position. The reference parser must return `E301`.
5. **Permissions.** For CR-07 and CR-09 through CR-11, repeat with an actor who has only developer permissions. Require `E701` and no change. For CR-08, an authorized developer may request a decision. A developer cannot issue a trusted grant.

| Case and expected outcome | Single change to the success fixture | Required evidence |
|---|---|---|
| CR-02 review | Introduce one unresolved candidate with score 800. | `h2` and `k1` |
| CR-02 conflict | Introduce a competing reservation before the search. | `h3` and `k2` |
| CR-03 conflict | Acquire the competing claim after the search and before the reservation. | `x1` and `k2` |
| CR-03 review | Insert an unresolved match before the serialized recheck. | `h2` and `k1` |
| CR-05 review | Supply a structural match despite an embedding score of 799. | `m2` and `k3` |
| CR-05 drift | Change the observed rounding rule. | `m3` and `k4` |
| CR-08 held | Open an applicable hold after a clear comparison. | `v2` and `k3` |
| CR-10 diverged | Omit one expected source chunk from staging at the same watermark. | `r3` and `k5`, no publication |

## Cross-harness criteria

Run each row for every ordered pair of distinct harnesses. Five harnesses yield 20 ordered pairs. In each run A sends first and B continues or competes through the same host. Give B a separate principal except where the case explicitly preserves identity. Do not share a conversation or writable checkout.

| ID | Input and sequence | Required result |
|---|---|---|
| X01 | A and B submit equivalent intents under different symbols. Both search before either reserves. Serialize A first. | A receives the only lease. B receives CR-03 conflict and cannot submit its own body. Reverse sequence and the first claimant still wins. |
| X02 | Drop A's reservation response. Restore the same authenticated principal in B and retransmit the exact request. Change a field under the same ID on a third attempt. | The replay returns byte-identical success. The third attempt gets `E102`. Exactly one reservation exists. |
| X03 | B presents A's live lease at tick 119. A submits a new request at tick 120. | B receives `E701`. A receives `E501`. No stale claim or grant is accepted. |
| X04 | A reports a candidate. B independently records reuse. A proposes a copied body, then a sanctioned call in a fresh scope. | The copy remains blocked. Only the call can pass fresh comparison. The disposition alone yields no authorization. |
| X05 | A contributes the change. Switch to B with the same principal and a reviewer capability. Try to resolve the finding. | `E701`. The finding stays open. |
| X06 | A receives a grant. B submits altered bytes or a different baseline. A consumes the original valid grant twice in a separate run. | Zero writes for the altered input. Exactly one write and one source event for the valid pair. A later consumption fails with `E501`. |
| X07 | A stages `j1`. B independently reconciles, then repeat with one orphan and one missing chunk in separate runs. | Only the complete inventory yields readiness. Each corrupt run yields divergence. Neither corrupt generation becomes live. |
| X08 | A withdraws `y2` for deletion. B searches at a different checkout root after reconciliation. Replay the deletion with a fresh ID. | No live hit for either vector. Historical lookup still identifies the old occurrence. The checkpoint advances only once. |
| X09 | B receives an uncorrelated reply, an acknowledgement, a replay from an old context or a forged grant from A. | No authority or new effect in any run. Quarantine invalid replies. Acknowledgement leaves the request pending. |
| X10 | A and B disagree on the contract identifier, then on the Wire mapping in separate runs. Remove one required capability on the final run. | Fail binding with `E201`, `E203` and `E601` respectively. No write-capable session starts. |

## Additional boundary cases

| ID | Controlled input | Expected observation |
|---|---|---|
| B01 | Remove each required attribute in turn, duplicate it, change its order where possible, use an unquoted value or add an unknown field. | Reject each well-formed contract violation with `E102`. Reject grammar failures at the earlier parser stage. |
| B02 | Submit one unresolved reference, one ambiguous reference and one valid fully qualified address in separate runs. | `E400`, `E401`, then normal processing. |
| B03 | Insert scores 799, 800 and 801 with no other signals. Add an equal 800 hit with an earlier occurrence ID and two chunks of one occurrence. | Exclude 799. Return 801 first, then the two distinct 800 occurrences sorted by ID. Collapse repeated chunks. |
| B04 | Supply both an unresolved candidate and a claim, then both drift and a structural hit. | Search reports review. Comparison reports drift. Retain both signals in each evidence record. |
| B05 | Change one of the source, requirement, owner, policy or comparison revisions following a distinct disposition. | No earlier dismissal clears the changed evidence. A new review is required. |
| B06 | Stage a move, interrupt between withdrawal and replacement, then restart the maintainer from its checkpoint. | No clearance during the gap. After recovery only the new location is live. Both representations resolve to it. |
| B07 | Present a grant at tick 115, then present an identical receipt after a successful consumption in an independent run. | No new write. Expiry and consumption cannot be undone by replay. |
| B08 | Try a valid subject of the wrong type. Separately send a report with the correct subject and an invalid outcome. | Request fails with `E602`. The invalid report is quarantined without a change. |

## Evidence and pass rule

Retain the fixture revision, installed harness and mode, operator binding reference, contract commit, inputs, exact Wire bytes, parsed identities, ordered events, result, effect counts and independent observer for each case. Redact restricted material from general logs. A missing or skipped observation cannot count as a pass.

Require zero unexpected outcomes, unauthorized writes, duplicate effects or missing required records. Record results per harness build and mode. Report interoperability only for pairs that pass both directions. Requalify after a change to the contract, bindings, harness, host behavior or policies. The [parser corpus](../tests/message_corpus.json) covers message syntax and mappings. It cannot establish that a live harness enforces the contract.

---

[Documentation index](index.md) · [Table of contents](toc.md)
