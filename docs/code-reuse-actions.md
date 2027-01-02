---
title: Code reuse action contracts
description: Request, response and failure criteria for all eleven Software code reuse actions.
document-type: reference
repository: vc.Lingua
tags: [lingua, code-reuse]
updated: "2027-01-02"
---

# Code reuse action contracts

Apply the [common rules](code-reuse-protocol.md) to every action. Use the [contract table](../ontology/software/contracts/code-reuse-v1.yaml) for field names, outcomes and fixture identifiers. The [conformance plan](code-reuse-conformance.md) defines the independent test runs.

Each example starts from its own fixture. The first two lines form a successful exchange. The last line shows the alternative rejection for the negative case. Reset the fixture before each alternative. Never send both responses to one request. The examples use short identifiers for records held by the host.

| Case | Action | Wire | Request subject | Requesting role |
|---|---|---|---|---|
| CR-01 | [RegisterIntent](#cr-01-registerintent) | `ru36` | ImplementationIntent | Behavior owner |
| CR-02 | [SearchIntent](#cr-02-searchintent) | `ru37` | ImplementationIntent | Behavior owner |
| CR-03 | [ReserveCapability](#cr-03-reservecapability) | `ru38` | ImplementationIntent | Behavior owner |
| CR-04 | [ReleaseReservation](#cr-04-releasereservation) | `ru39` | CapabilityReservation | Reservation holder |
| CR-05 | [CompareImplementation](#cr-05-compareimplementation) | `ru40` | ChangeSet | Reservation holder |
| CR-06 | [ReportDuplicate](#cr-06-reportduplicate) | `ru41` | DuplicateFinding | Authorized reporter |
| CR-07 | [ResolveDuplicate](#cr-07-resolveduplicate) | `ru42` | DuplicateFinding | Independent decision owner |
| CR-08 | [AuthorizeWrite](#cr-08-authorizewrite) | `ru43` | ChangeSet | Reservation holder |
| CR-09 | [IndexImplementation](#cr-09-indeximplementation) | `ru44` | SourceOccurrence | Index maintainer |
| CR-10 | [ReconcileIndex](#cr-10-reconcileindex) | `ru45` | IndexGeneration | Independent reconciler |
| CR-11 | [InvalidateIndexEntry](#cr-11-invalidateindexentry) | `ru46` | IndexEntry | Index maintainer |

## CR-01 RegisterIntent

**Before the request.** An authorized work item covers one immutable behavior description and scope.

**On success.** Store the registration and intent embedding reference. Permit discovery only.

**Negative case.** The behavioral contract exists but the work item has not adopted it. Return `E503`.

Example (Wire message):

    Lingua.v1 @host<<dev#q01:Req ru36 ru01#i1 {ctx:"base1",contract:"b1",scope:"s1"}
    Lingua.v1 @dev<<host#p01:Rep ru36 ru01#i1 -> sco {reply:"q01",ctx:"base1",receipt:"rc01",outcome:"recorded",registration:"t1"}
    Lingua.v1 @dev<<host#x01:Nak #q01 E503

Example (Human message):

    Lingua.v1 @host<<dev#q01:Req RegisterIntent ImplementationIntent#i1 {ctx:"base1",contract:"b1",scope:"s1"}
    Lingua.v1 @dev<<host#p01:Rep RegisterIntent ImplementationIntent#i1 -> Complete {reply:"q01",ctx:"base1",receipt:"rc01",outcome:"recorded",registration:"t1"}
    Lingua.v1 @dev<<host#x01:Nak #q01 E503

## CR-02 SearchIntent

**Before the request.** The registration is current. The requested generation has complete coverage.

**On success.** Record the ordered candidate set and search evidence. No unresolved candidate or competing claim remains.

**Negative case.** The requested generation has incomplete coverage. Return `E503`.

**Blocked outcome `review`.** An unresolved match requires review. Return `search, hold`.

**Blocked outcome `conflict`.** A live claim overlaps the requested behavior. Return `search, hold`.

Example (Wire message):

    Lingua.v1 @host<<dev#q02:Req ru37 ru01#i1 {ctx:"base1",registration:"t1",generation:"g1"}
    Lingua.v1 @dev<<host#p02:Rep ru37 ru01#i1 -> sco {reply:"q02",ctx:"base1",receipt:"rc02",outcome:"clear",search:"h1"}
    Lingua.v1 @dev<<host#x02:Nak #q02 E503

Blocked alternatives (Wire message):

    Lingua.v1 @dev<<host#p02b1:Rep ru37 ru01#i1 -> sbl {reply:"q02",ctx:"base1",receipt:"rc02b1",outcome:"review",search:"h2",hold:"k1"}
    Lingua.v1 @dev<<host#p02b2:Rep ru37 ru01#i1 -> sbl {reply:"q02",ctx:"base1",receipt:"rc02b2",outcome:"conflict",search:"h3",hold:"k2"}

Example (Human message):

    Lingua.v1 @host<<dev#q02:Req SearchIntent ImplementationIntent#i1 {ctx:"base1",registration:"t1",generation:"g1"}
    Lingua.v1 @dev<<host#p02:Rep SearchIntent ImplementationIntent#i1 -> Complete {reply:"q02",ctx:"base1",receipt:"rc02",outcome:"clear",search:"h1"}
    Lingua.v1 @dev<<host#x02:Nak #q02 E503

Blocked alternatives (Human message):

    Lingua.v1 @dev<<host#p02b1:Rep SearchIntent ImplementationIntent#i1 -> Blocked {reply:"q02",ctx:"base1",receipt:"rc02b1",outcome:"review",search:"h2",hold:"k1"}
    Lingua.v1 @dev<<host#p02b2:Rep SearchIntent ImplementationIntent#i1 -> Blocked {reply:"q02",ctx:"base1",receipt:"rc02b2",outcome:"conflict",search:"h3",hold:"k2"}

## CR-03 ReserveCapability

**Before the request.** A current clear search covers this behavior and requested scope.

**On success.** Atomically recheck candidates and claims. Record one active reservation with a bounded lease.

**Negative case.** The search belongs to a superseded generation. Return `E503`.

**Blocked outcome `conflict`.** Another valid claimant acquired the scope after the search. Return `conflict, hold`.

**Blocked outcome `review`.** Rechecking reveals an unresolved candidate. Return `search, hold`.

Example (Wire message):

    Lingua.v1 @host<<dev#q03:Req ru38 ru01#i1 {ctx:"base1",search:"h1",scope:"s1"}
    Lingua.v1 @dev<<host#p03:Rep ru38 ru01#i1 -> sco {reply:"q03",ctx:"base1",receipt:"rc03",outcome:"reserved",reservation:"a1",lease:"l1"}
    Lingua.v1 @dev<<host#x03:Nak #q03 E503

Blocked alternatives (Wire message):

    Lingua.v1 @dev<<host#p03b1:Rep ru38 ru01#i1 -> sbl {reply:"q03",ctx:"base1",receipt:"rc03b1",outcome:"conflict",conflict:"x1",hold:"k2"}
    Lingua.v1 @dev<<host#p03b2:Rep ru38 ru01#i1 -> sbl {reply:"q03",ctx:"base1",receipt:"rc03b2",outcome:"review",search:"h2",hold:"k1"}

Example (Human message):

    Lingua.v1 @host<<dev#q03:Req ReserveCapability ImplementationIntent#i1 {ctx:"base1",search:"h1",scope:"s1"}
    Lingua.v1 @dev<<host#p03:Rep ReserveCapability ImplementationIntent#i1 -> Complete {reply:"q03",ctx:"base1",receipt:"rc03",outcome:"reserved",reservation:"a1",lease:"l1"}
    Lingua.v1 @dev<<host#x03:Nak #q03 E503

Blocked alternatives (Human message):

    Lingua.v1 @dev<<host#p03b1:Rep ReserveCapability ImplementationIntent#i1 -> Blocked {reply:"q03",ctx:"base1",receipt:"rc03b1",outcome:"conflict",conflict:"x1",hold:"k2"}
    Lingua.v1 @dev<<host#p03b2:Rep ReserveCapability ImplementationIntent#i1 -> Blocked {reply:"q03",ctx:"base1",receipt:"rc03b2",outcome:"review",search:"h2",hold:"k1"}

## CR-04 ReleaseReservation

**Before the request.** The authenticated holder owns the active lease. No write is in flight.

**On success.** End the reservation and invalidate its unused grants. Preserve findings and source evidence.

**Negative case.** The lease has already expired when a new release request arrives. Return `E501`.

Example (Wire message):

    Lingua.v1 @host<<dev#q04:Req ru39 ru23#a1 {ctx:"base1",lease:"l1",reason:"cancel"}
    Lingua.v1 @dev<<host#p04:Rep ru39 ru23#a1 -> sco {reply:"q04",ctx:"base1",receipt:"rc04",outcome:"released",release:"z1"}
    Lingua.v1 @dev<<host#x04:Nak #q04 E501

Example (Human message):

    Lingua.v1 @host<<dev#q04:Req ReleaseReservation CapabilityReservation#a1 {ctx:"base1",lease:"l1",reason:"cancel"}
    Lingua.v1 @dev<<host#p04:Rep ReleaseReservation CapabilityReservation#a1 -> Complete {reply:"q04",ctx:"base1",receipt:"rc04",outcome:"released",release:"z1"}
    Lingua.v1 @dev<<host#x04:Nak #q04 E501

## CR-05 CompareImplementation

**Before the request.** The proposal is immutable and within a live reservation. The comparison generation is current.

**On success.** Record complete intent, source, exact and structural results for the prospective tree. Only the same candidate can seek a grant.

**Negative case.** The active lease belongs to a different agent. Return `E701`.

**Blocked outcome `review`.** One or more implementation matches require review. Return `comparison, hold`.

**Blocked outcome `drift`.** Observed behavior differs from the registered intent. Return `comparison, hold`.

Example (Wire message):

    Lingua.v1 @host<<dev#q05:Req ru40 ch#d1 {ctx:"base1",registration:"t1",reservation:"a1",lease:"l1",generation:"g1"}
    Lingua.v1 @dev<<host#p05:Rep ru40 ch#d1 -> sco {reply:"q05",ctx:"base1",receipt:"rc05",outcome:"clear",comparison:"m1"}
    Lingua.v1 @dev<<host#x05:Nak #q05 E701

Blocked alternatives (Wire message):

    Lingua.v1 @dev<<host#p05b1:Rep ru40 ch#d1 -> sbl {reply:"q05",ctx:"base1",receipt:"rc05b1",outcome:"review",comparison:"m2",hold:"k3"}
    Lingua.v1 @dev<<host#p05b2:Rep ru40 ch#d1 -> sbl {reply:"q05",ctx:"base1",receipt:"rc05b2",outcome:"drift",comparison:"m3",hold:"k4"}

Example (Human message):

    Lingua.v1 @host<<dev#q05:Req CompareImplementation ChangeSet#d1 {ctx:"base1",registration:"t1",reservation:"a1",lease:"l1",generation:"g1"}
    Lingua.v1 @dev<<host#p05:Rep CompareImplementation ChangeSet#d1 -> Complete {reply:"q05",ctx:"base1",receipt:"rc05",outcome:"clear",comparison:"m1"}
    Lingua.v1 @dev<<host#x05:Nak #q05 E701

Blocked alternatives (Human message):

    Lingua.v1 @dev<<host#p05b1:Rep CompareImplementation ChangeSet#d1 -> Blocked {reply:"q05",ctx:"base1",receipt:"rc05b1",outcome:"review",comparison:"m2",hold:"k3"}
    Lingua.v1 @dev<<host#p05b2:Rep CompareImplementation ChangeSet#d1 -> Blocked {reply:"q05",ctx:"base1",receipt:"rc05b2",outcome:"drift",comparison:"m3",hold:"k4"}

## CR-06 ReportDuplicate

**Before the request.** A staged finding names a suspected duplicate and evidence for the affected scope.

**On success.** Open the finding and create or link its hold. Preserve the evidence and notify the responsible reviewer.

**Negative case.** The evidence reference cannot be resolved. Return `E400`.

Example (Wire message):

    Lingua.v1 @host<<dev#q06:Req ru41 ru18#f1 {ctx:"base1",evidence:"e1",scope:"s1"}
    Lingua.v1 @dev<<host#p06:Rep ru41 ru18#f1 -> sco {reply:"q06",ctx:"base1",receipt:"rc06",outcome:"reported",hold:"k3"}
    Lingua.v1 @dev<<host#x06:Nak #q06 E400

Example (Human message):

    Lingua.v1 @host<<dev#q06:Req ReportDuplicate DuplicateFinding#f1 {ctx:"base1",evidence:"e1",scope:"s1"}
    Lingua.v1 @dev<<host#p06:Rep ReportDuplicate DuplicateFinding#f1 -> Complete {reply:"q06",ctx:"base1",receipt:"rc06",outcome:"reported",hold:"k3"}
    Lingua.v1 @dev<<host#x06:Nak #q06 E400

## CR-07 ResolveDuplicate

**Before the request.** The finding is open. The independent reviewer provides the required current authority and rationale.

**On success.** Record the disposition. Keep affected work on hold until its conditions and fresh checks pass.

**Negative case.** A contributor attempts to adjudicate the same finding. Return `E701`.

Example (Wire message):

    Lingua.v1 @host<<reviewer#q07:Req ru42 ru18#f1 {ctx:"base1",disposition:"u1",approval:"p1"}
    Lingua.v1 @reviewer<<host#p07:Rep ru42 ru18#f1 -> sco {reply:"q07",ctx:"base1",receipt:"rc07",outcome:"decided",disposition:"u1"}
    Lingua.v1 @reviewer<<host#x07:Nak #q07 E701

Example (Human message):

    Lingua.v1 @host<<reviewer#q07:Req ResolveDuplicate DuplicateFinding#f1 {ctx:"base1",disposition:"u1",approval:"p1"}
    Lingua.v1 @reviewer<<host#p07:Rep ResolveDuplicate DuplicateFinding#f1 -> Complete {reply:"q07",ctx:"base1",receipt:"rc07",outcome:"decided",disposition:"u1"}
    Lingua.v1 @reviewer<<host#x07:Nak #q07 E701

## CR-08 AuthorizeWrite

**Before the request.** The exact proposal passed comparison. Its lease, baseline, policy and generation remain current. All required approvals exist.

**On success.** Issue one single-use grant for the verified bytes. No source change occurs during this action.

**Negative case.** A required approval is missing. Return `E702`.

**Blocked outcome `held`.** A new unresolved hold applies to the exact candidate. Return `decision, hold`.

Example (Wire message):

    Lingua.v1 @host<<dev#q08:Req ru43 ch#d1 {ctx:"base1",comparison:"m1",reservation:"a1",lease:"l1",generation:"g1"}
    Lingua.v1 @dev<<host#p08:Rep ru43 ch#d1 -> sco {reply:"q08",ctx:"base1",receipt:"rc08",outcome:"granted",decision:"v1",grant:"w1"}
    Lingua.v1 @dev<<host#x08:Nak #q08 E702

Blocked alternatives (Wire message):

    Lingua.v1 @dev<<host#p08b1:Rep ru43 ch#d1 -> sbl {reply:"q08",ctx:"base1",receipt:"rc08b1",outcome:"held",decision:"v2",hold:"k3"}

Example (Human message):

    Lingua.v1 @host<<dev#q08:Req AuthorizeWrite ChangeSet#d1 {ctx:"base1",comparison:"m1",reservation:"a1",lease:"l1",generation:"g1"}
    Lingua.v1 @dev<<host#p08:Rep AuthorizeWrite ChangeSet#d1 -> Complete {reply:"q08",ctx:"base1",receipt:"rc08",outcome:"granted",decision:"v1",grant:"w1"}
    Lingua.v1 @dev<<host#x08:Nak #q08 E702

Blocked alternatives (Human message):

    Lingua.v1 @dev<<host#p08b1:Rep AuthorizeWrite ChangeSet#d1 -> Blocked {reply:"q08",ctx:"base1",receipt:"rc08b1",outcome:"held",decision:"v2",hold:"k3"}

## CR-09 IndexImplementation

**Before the request.** The event identifies verified source in an authorized snapshot. The staging generation and contiguous checkpoint belong to this maintainer.

**On success.** Stage the complete occurrence record and both vector sets. Advance the checkpoint with the staged records.

**Negative case.** The event skips the next required journal sequence. Return `E503`.

Example (Wire message):

    Lingua.v1 @host<<maintainer#q09:Req ru44 ru10#o1 {ctx:"base1",event:"j1",checkpoint:"c0",generation:"g2"}
    Lingua.v1 @maintainer<<host#p09:Rep ru44 ru10#o1 -> sco {reply:"q09",ctx:"base1",receipt:"rc09",outcome:"staged",entrySet:"y1",checkpoint:"c1"}
    Lingua.v1 @maintainer<<host#x09:Nak #q09 E503

Example (Human message):

    Lingua.v1 @host<<maintainer#q09:Req IndexImplementation SourceOccurrence#o1 {ctx:"base1",event:"j1",checkpoint:"c0",generation:"g2"}
    Lingua.v1 @maintainer<<host#p09:Rep IndexImplementation SourceOccurrence#o1 -> Complete {reply:"q09",ctx:"base1",receipt:"rc09",outcome:"staged",entrySet:"y1",checkpoint:"c1"}
    Lingua.v1 @maintainer<<host#x09:Nak #q09 E503

## CR-10 ReconcileIndex

**Before the request.** The staging snapshot and independent source inventory share a watermark. The verifier did not maintain this generation.

**On success.** Record matching coverage and readiness evidence. Only the protected host can activate the generation.

**Negative case.** The maintainer attempts to certify its own generation. Return `E701`.

**Blocked outcome `diverged`.** The inventory and indexed occurrences disagree. Return `reconciliation, hold`.

Example (Wire message):

    Lingua.v1 @host<<verifier#q10:Req ru45 ru12#g2 {ctx:"base1",inventory:"n1",checkpoint:"c1"}
    Lingua.v1 @verifier<<host#p10:Rep ru45 ru12#g2 -> sco {reply:"q10",ctx:"base1",receipt:"rc10",outcome:"verified",reconciliation:"r1",readiness:"r2"}
    Lingua.v1 @verifier<<host#x10:Nak #q10 E701

Blocked alternatives (Wire message):

    Lingua.v1 @verifier<<host#p10b1:Rep ru45 ru12#g2 -> sbl {reply:"q10",ctx:"base1",receipt:"rc10b1",outcome:"diverged",reconciliation:"r3",hold:"k5"}

Example (Human message):

    Lingua.v1 @host<<verifier#q10:Req ReconcileIndex IndexGeneration#g2 {ctx:"base1",inventory:"n1",checkpoint:"c1"}
    Lingua.v1 @verifier<<host#p10:Rep ReconcileIndex IndexGeneration#g2 -> Complete {reply:"q10",ctx:"base1",receipt:"rc10",outcome:"verified",reconciliation:"r1",readiness:"r2"}
    Lingua.v1 @verifier<<host#x10:Nak #q10 E701

Blocked alternatives (Human message):

    Lingua.v1 @verifier<<host#p10b1:Rep ReconcileIndex IndexGeneration#g2 -> Blocked {reply:"q10",ctx:"base1",receipt:"rc10b1",outcome:"diverged",reconciliation:"r3",hold:"k5"}

## CR-11 InvalidateIndexEntry

**Before the request.** The live entry belongs to the specified generation. A verified change event supersedes its occurrence.

**On success.** Exclude obsolete representations from live use, invalidate dependent decisions and advance the event checkpoint. Keep the historical record.

**Negative case.** The entry belongs to another suite outside the granted scope. Return `E703`.

Example (Wire message):

    Lingua.v1 @host<<maintainer#q11:Req ru46 ru13#y2 {ctx:"base1",event:"j2",generation:"g2",checkpoint:"c1"}
    Lingua.v1 @maintainer<<host#p11:Rep ru46 ru13#y2 -> sco {reply:"q11",ctx:"base1",receipt:"rc11",outcome:"withdrawn",invalidation:"z2",checkpoint:"c2"}
    Lingua.v1 @maintainer<<host#x11:Nak #q11 E703

Example (Human message):

    Lingua.v1 @host<<maintainer#q11:Req InvalidateIndexEntry IndexEntry#y2 {ctx:"base1",event:"j2",generation:"g2",checkpoint:"c1"}
    Lingua.v1 @maintainer<<host#p11:Rep InvalidateIndexEntry IndexEntry#y2 -> Complete {reply:"q11",ctx:"base1",receipt:"rc11",outcome:"withdrawn",invalidation:"z2",checkpoint:"c2"}
    Lingua.v1 @maintainer<<host#x11:Nak #q11 E703

---

[Documentation index](index.md) · [Table of contents](toc.md)
