# P035-023 – Independent release verification in H

Status: **Review plan revision 1 frozen for design on 2027-01-01. Post-Alpha.**
[Tracker](../035-agora-topic-addressed-record-relay.md#discussion-admission-tracker)
status `todo`. No new relay capability or owner finding.

Based on [ADC-014](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release),
[P035 publication and replay](../035-agora-topic-addressed-record-relay.md#delivery-integration-tracker)
and the [P112-027 E fixture](../112-nymosium/hidden-use-finite-experiment.md#clock).
[P015-017](../015-nym-certificates-and-renewal-baseline/independent-release-authority.md)
reviews signing authority and custody independently.

## Executive summary

Two readers receive the same approved text after a public
laboratory issues a scheduled bulletin. Each must be able to
verify the precise release offline using locally admitted trust.
A genuine bulletin proves neither the author's permission nor
the order of a withdrawal. A relay receipt cannot fill either gap.

P035 supplies the expected publication and reader histories
before the model runs. Later it reviews a named implementation
against the same obligations before P104 considers clearance.
Keep both returns and the eventual measurements separate.

## Context and problem

[ADC-005](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-execution-continuation)
already separates one audience's approval, the prepared intent,
ordered acceptance and a frozen delivery. Its public statement
relies on a counting mandate. A scheduled issue requires a
different basis for acceptance. In particular, a signature on
revision 1 remains verifiable when revision 2 supersedes it.

## Review plan, revision 1

### F-03. Who orders publication? {#order}

Apply the [P013 E rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order).
The issuer of the bulletin attests publication. The named case
authority orders acceptance. The executor prepares and signs
under the [P015 operation rules](../015-nym-certificates-and-renewal-baseline/independent-release-authority.md#uses).
Agora checks admission. Artifact Delivery (AD) owns transport.
Exercise common control without merging permissions. The same
organization must keep its counting function out of E.
An independently admitted time and order witness attests the
public bulletin prefix through the acceptance cut. The case
authority attests the private case order.

Keep the existing slot for the original condition and exact
canonical audience. Use the approved room and history policy or
federation, topic and access scope as applicable. A route, list
of transport destinations or a pair of reader identifiers cannot
substitute for the descriptor. Two readers of one approved
audience share one commitment. A new route cannot create another.

### F-04. Evidence at proposal and commit {#evidence}

Use the synthetic public schedule published at −200, laboratory L,
series River, issue 1, schedule revision 1. At opening (−100)
approve this scheduled issue, the authorized proof fields and
the exact payload "The north bank is closed." The issue appears
at 400. Only publication qualifies. Neither readings nor a
corroborating report can select a release.

1. **Before opening.** Require authenticated prior publication
   of the issuer, series, issue, calendar and scope. Pin their
   trust basis and the ordering, finality and freshness rules.
   A schedule first published at −100 fails. Treat common control
   as an explicit review input. Reject known private selection.
2. **At proposal (450).** Resolve the same issue under the
   admitted issuer mandate. Require a final publication with
   authenticated time, evidence revision and complete ordered
   coverage of corrections and retractions through cut 450.
   Pin revision 1 in the base intent. Include the approved
   evidence disclosure and exact audience. No access to a
   protected report is needed.
3. **At acceptance (453).** Revalidate the very same basis
   against the complete bulletin prefix through cut 453.
   Apply current signer status and any stricter cutoff.
   Recheck effective terms, authority, custody, confirmation
   where required and the unused slot in the same acceptance
   decision. A fresher coverage proof can confirm the
   same revision. It cannot substitute a different one. Require
   the witness proof to bind the scheduled issue, revision,
   verified history and public acceptance cut. The case authority
   binds that cut and the proof digest to the exact intent in
   its signed decision. The witness needs no private case data.
   Carry the proof beside the statement, outside the immutable
   prepared package.
4. **After acceptance.** Preserve the approved release and
   evidence as of that position. A later correction cannot
   authorize another commitment or rewrite historical bytes.
   Treat current distribution rights separately.

**Case-independent coverage.** Pin the witness and the public
series schedule independently of the case. At each scheduled
cut the witness publishes coverage of the entire series, including
unchanged ticks. Use the [finite clock](../112-nymosium/hidden-use-finite-experiment.md#clock)
of one witnessed prefix per tick in the reference. Obtain
publication and coverage on a fixed feed with the same traffic
when no case exists. Extract the issue proof locally. Never
query the witness or publisher for a pending case, including on
cache miss, correction, retry or restore. Without fresh local
coverage, defer a new decision. Readers verify the carried proof
offline.

**Effective order.** Use [P013's bulletin order](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order).
The issuer's authenticated history orders revisions. Each
change takes effect at the first scheduled cut that includes
it. In the reference, cut 453 precedes every case command in
tick 453. Commit after cut 453 and before cut 454. Even a change
announced in tick 453 after the cut first affects decisions in
tick 454. Within the case journal, authenticated order still
decides which of two commands at 453 takes effect first.

Require the scheduled cut for the actual commitment time.
If cut 453 is missing, defer. Neither an earlier prefix nor a
later read can supply it for a decision at 453. If the tick
changes before acceptance, recheck against the new cut. Never
backdate a decision. A URL, signed issue or recent timestamp
alone cannot establish completeness.

The finite reference assumes complete cuts include every
change since the preceding cut. A change just after a cut can
therefore miss a decision by at most one tick. For a build
verify the witness mandate, schedule, completeness and absence
of conflicting heads. Defer on uncertainty. An oracle leaves
those properties unmeasured.

| Evidence or ordering fault | Expected result |
| --- | --- |
| Wrong issuer, unscheduled supplement, wrong period, altered predicate, proof for another audience or provably superseded revision | Refuse that submission. |
| Complete evidence proves no qualifying publication | No release. Absence of the issue cannot satisfy the predicate. |
| Missing, stale, incomplete or conflicting coverage, or no proved relative order | Defer without publication. A stale coverage proof differs from a proved substitution. |
| Supersession included by the commitment cut | Invalidate the preparation and refuse the old intent. Require a new proposal and any required fresh confirmation within the original limits. |
| Supersession first included at a later cut | Keep the sole accepted act. Verify its historical revision on retry. |
| Issue retracted without a replacement | Refuse if effective by the commitment cut. Preserve the accepted act if first effective later. Defer on missing coverage. |

### F-06. What can each reader verify? {#readers}

Review the complete record, including the prepared package and
the evidence added at acceptance.
Reuse the [bounded ADC package](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-005-bounded-public-release-package)
and its ordering of dependencies. No existing manifest, threshold
statement, record kind or carrier gains a new meaning.

| Component | Check independently at each reader |
| --- | --- |
| Audience approval | Verify the author's signature and authorized use at opening, original terms and mode, audience projection, case authority and control binding, named executor, release limits, permitted proof fields and opening of the approved payload commitment. |
| Public event | Verify the authorized schedule projection and prior time, issuer mandate, exact scheduled publication, accepted evidence revision and its order and finality evidence. Reject a proof missing a required field. |
| Immutable intent | Match the payload, audience, evidence, approval, executor, handoff bound, protected route commitment and approved public metadata. The prepared package excludes the future receipt and final envelope. |
| Ordered statement | Verify the case authority's signature binding the registered projection, exact intent, effective limits and mode, commitment time, public acceptance cut and witness proof digest. Require its attestation of timely exact confirmation whenever the effective mode requires it. |
| Acceptance evidence | Match the separate proof to that digest. Verify the witness's admitted authority and signature. Check the cut number against the public schedule and signed commitment time. Match the issue and revision to the intent and verify uninterrupted coverage through the scheduled cut bound by the statement. Reject an incorrect cut even if the case authority asserts completeness. |
| Final Agora record | Verify the executor's signature over the package, statement and attached proof together, the exact versioned pairing and local audience eligibility. Check duplicate and conflicting identities. A delivery acknowledgement is separate. |

**Trust boundary.** Readers obtain trust anchors and admitted
profiles independently of the sender. They directly check the
disclosed facts and bindings. Verify the author signature against
the historical opening authority, never by redeeming its grant.
Require approved historical evidence of the exact signing use
and opening time. The case authority attests admission against
the private original. A self-declared signing time cannot
establish admission. The statement must respect all visible
bounds. A switch to confirmation can narrow advance authority.
An automatic decision under a confirmation-only approval fails
even with a valid authority signature.

Readers rely on the witness for completeness of the public
history and on the case authority for the private command prefix,
current authorization, confirmation and slot decision. Neither
attestation can replace the other.
Offline verification cannot discover a revocation omitted by
a dishonest trusted authority.
Document this assumption and reject an untrusted signer. Never
fetch hidden history to fill an absent proof.

Expose the approved bulletin revision and its order evidence.
Keep the public cut distinct from a private journal position.
Disclose no private reason for a restriction. In the opening
preview explain that the two modes together can reveal a later
narrowing to confirmation. Attested confirmation reveals author
availability between proposal and commitment (450 to 453),
even without disclosing the command or its exact time.
Verify the single audience projection `M_A` and payload opening
against `C_P`. Keep `C_M` closed. Review correlation through that
commitment and timing under the [E rules](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order).

Exclude private commands, case and source revisions, original
record IDs, participant links, counts, qualifications, routes,
grant handles and unrelated audiences from the entire record. Check
the combined disclosure of text, evidence, time and silence even
when all signatures verify. If the proof cannot fit the
permitted fields or public inference is decisive, stop that
layout. Do not repair it by adding identifying fields. Use
synthetic values until separate format, privacy and admission
review.

#### Capacity before commitment {#carrier}

Extend [ADC-005 carrier planning](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-005-bounded-public-release-package)
for E. For each selected carrier budget the prepared bytes plus
the largest admitted witness proof, ordered statement and final
signature. Include encoding, framing and stamps in the applicable
author and envelope limits. Reserve that upper bound before
requesting commitment. Refuse a layout that exceeds any limit
even if the proposal proof fits. Defer if a required bound
cannot be established. Neither outcome consumes the slot.

At acceptance verify the actual proof against its reserved
bound before consuming the slot. Never truncate a proof, change
the route or omit an attestation to make the record fit.

#### Replay and settlement {#replay}

Use the [ADC-005 continuation](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-execution-continuation)
and its [reserved handoff](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-005-reserved-ad-handoff-component).
Reserve the binding, component, idempotency key and deadline
before commit. Fix envelope metadata in the intent, excluding
the future receipt, witness proof and signature. The case
authority commits the public statement and private decision
together. Recover the exact bound witness proof with the
statement after a lost reply. Never substitute a later proof.
Freeze the final signed bytes before first handoff. AD assigns
its ID only at admission. Keep request, release, Agora record
and AD identities distinct.

| Last known state | Required recovery |
| --- | --- |
| Commit reply lost | Fence delivery. Recover the exact outcome by authorized readback or permitted exact replay. Never renew a reply lease. Reject changed bytes under the same request ID. If never accepted, a fresh decision still requires all current checks. No proof of acceptance means no handoff. |
| Commitment proved, first AD admission uncertain | Reconcile the reserved operation. Only proved absence before the handoff deadline permits submission of the same frozen bytes. Unknown or unavailable status leaves it pending. |
| No admission at the deadline | Require a durable AD tombstone serialized against admission before the executor can report abandonment. Keep the slot consumed even if settlement is lost. No new submission at or after the cutoff. |
| AD admitted, delivery receipt lost | Recover the original AD ID. Only AD retries transport. At 500 replay the bytes delivered at 480 under that same binding. No new admission, signature or decision. Each reader deduplicates an identical copy and flags conflicting envelopes for the same logical release. |

**Owner boundary checks.** Apply [P013's E clock](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order).
Use fresh automatic histories with full coverage for late
commit attempts. At 540 exactly 60 seconds remain until 600.
At 541 the first handoff window is too short. At 600 the
condition itself has expired. For AD races start instead from
the accepted act at 453 with signed bytes ready and no prior
admission. Serialize both operations against complete AD history
at the indicated tick. Recheck time after taking the reservation.

| Tick | AD checks admission first | AD checks absence for settlement first |
| ---: | --- | --- |
| 599 | Admit once. Settlement finds the admission. | Too early to tombstone. Admit once while still at 599. |
| 600 or 601 | Refuse first admission. Record the absence tombstone. | Record the absence tombstone. Refuse first admission. |

Only the tombstone permits the executor's abandonment claim.
In a separate replay of the 599 admission at 600 or 601,
recover its original ID and forbid abandonment. Preserve the
900-second settlement window [600, 1500).
Count delivery as timely only if both readers received before
600. Check Agora admission rights
separately on delayed submission. Preserve settlement and delivery
obligations under their own deadlines. A late or failed delivery
cannot undo the decision. Retain committed material only within
the authorized recovery bounds. Restore cannot revive a private
preparation or bypass erasure.

### F-07. Independent evidence and reuse {#returns}

Follow [both stages of the owner procedure](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews).
Bind each precommitted case index digest. Keep E-only histories
sealed across H and H+hold until both teams have committed both
derivations. Apply the shared procedure to combinations and
corrections.
Derive the expected case order, publication identifiers, relay
disposition and each reader's separate evidence and decision.
Record the first differing prefix, including absence. Compare both
readers together and with executor, publisher and audience under
the [finite view rules](../112-nymosium/hidden-use-finite-experiment.md#views).
Include every fetch, retry, omission, size and time in each
applicable view, including the witness and bulletin publisher.
Compare their traffic for a pending case and no case under the
same series, calendar and faults. Do not match away any
case-induced request. This additional owner control leaves the
frozen E histories intact.
Start before −200 in E alone. Match authority, voluntary acts
and independent evidence. Vary hidden inputs. Require identical
deterministic outputs and equal proof distributions for E alone
at every prefix. Test decisive disclosure separately.
For joint scopes apply the [finite comparison rules](../112-nymosium/hidden-use-finite-experiment.md#views)
to the complete joint record. No suggestion may select an E act.
A voluntary response is outside the automatic selector.

Before preflight inspect the nominated producer, relay, carrier,
two offline readers, clocks, proof sizes, recovery and local
trust inputs. Identify every oracle and exclusion. Pin proof
versions, carrier limits and admitted evidence in the shared
manifest. Use P035-001 and P035-003 for the handoff contract,
ADC-011 for ordering vocabulary and the existing verifier for
each supported component. No existing qualification covers E.
Exercise actual delivery and cold verification only after
clearance. Use a separately cleared control for substituted
evidence. Never credit a control as a successful build check.

### F-08. Acceptance {#acceptance}

Apply [HA05, HA06 and HA08](../112-nymosium/hidden-use-counting-experiment.md#action-tests)
and [HF01–HF02](../112-nymosium/hidden-use-finite-experiment.md#acceptance).
Keep additional owner checks distinct from the frozen run index.

| ID | Review and expected result |
| --- | --- |
| EP01 | Accept the prior River schedule and matching issue independent of contents. Refuse a late calendar, substituted issuer, extra issue or content predicate. Complete evidence of nonpublication gives no release. |
| EP02 | Prepare revision 1 at cut 450. In both modes expect one healthy commit after cut 453 with no change. Repeat with a correction, then a retraction without replacement. First inclusion at cut 453 refuses the old intent. First inclusion at cut 454 preserves the act committed at 453. Withhold cut 453 or leave a gap after proposal and expect deferral. |
| EP03 | At 453 withdrawal first prevents commitment. Commit first preserves one act. Unproved order defers. Race replicas for the same slot and reject a second intent, including under another route. Check [carrier bounds](#carrier) at exact fit and one byte over for each limit. With all other checks satisfied allow the first and refuse the second before commitment, even with a small proposal proof. |
| EP04 | Have each offline reader verify the complete record against local trust. Replace the audience, approved text, proof or signer for one reader and require that reader to reject. At commitment time 453, bind proof for cut 450 or 454 to a statement naming cut 453. Then let both proof and statement name cut 454. Both readers reject every variant even with a matching digest. Both also reject a missing witness proof, a bare relay receipt, a private case revision or journal position and a signed automatic decision under confirmation-only terms. |
| EP05 | Exercise each [recovery state](#replay) through restart. Lose the commit reply and withdraw at 454. Recover the earlier acceptance unchanged. Separately lose the delivery receipt and retry the same bytes at 500. Refuse a changed retry. Report handoff and each reader's delivery separately. |
| EP06 | Accept a first commit at 540 and refuse at 541, 600 and 601, including after restore. Exercise [both AD orders](#replay) at 599, 600 and 601. Require one admission at 599 or proven absence with a tombstone at or after 600, never both. Missing coverage remains pending. Forbid a second release after abandonment. Check [HA08](../112-nymosium/hidden-use-counting-experiment.md#release-utility) commit totals independently of timely delivery to both readers. |
| EP07 | Reject selection by a private signal even for a genuine bulletin. Require ratio 1 for H dependence at fixed authority and evidence in E alone. Check the opening preview against both readers' inferences about narrowing and availability. Reject a decisive protected disclosure even at ratio 1. Require the same feed traffic without a pending case. Seed a request for River 1 at 453 only while a case is pending, once to the witness and once to the publisher. Detect each and reject the layout. Check absence and joint views without a count, contribution permission or draw on E. |
| EP08 | Deliver the sealed reference record under the shared procedure. Detect early exposure of a new joint reader history (`invalid`) and a mismatched case index (block before execution). After a correction require fresh derivations, prior exposure recorded and the independent difference review. Bind a distinct build finding to each reviewed scope. Refuse a different manifest or borrowed clearance. Identify required reader and replay evidence for HP04, HP07 and HR06 without claiming measured results. |

## Trade-offs

The public record exposes enough evidence to check one authorized
release. Minimization limits a reader's ability to reconstruct
the whole decision. A laboratory can withhold an issue. Missing
coverage can prevent an otherwise legitimate publication. A
series-wide feed costs bandwidth even without pending releases.

## Failure modes and mitigations

A copied bulletin cannot replace the accepted evidence revision.
A restored stale relay cannot settle an unknown outcome. Reconcile
against the pinned owners, fail closed on missing trust and retain
evidence of disagreement within the original bounds.

## Open questions

Which admitted witness can establish finality through each scheduled cut?
Can the evidence fit the smallest proposed carrier without new
disclosure or a live lookup? Resolve these for each candidate.

## Design decision {#decision}

**2027-01-01. Frozen for design.** Reuse the ordered case
and reserved AD handoff. Require independent bulletin evidence
and verify the scheduled cut at both readers.

**Scope.** Freeze F-03, F-04, F-06, F-07 and F-08 including
EP01–EP08 with the [P015-017 plan](../015-nym-certificates-and-renewal-baseline/independent-release-authority.md#decision),
the [E order](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order)
and the [E review procedure](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews)
at common candidate `aff9e148`. Owner findings, actual builds,
runs, open questions and next actions stay outside the freeze.

**Inputs and changes.** Apply the compatibility record and
[joint decision](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-decision).
A changed obligation or expected result needs a successor
revision. Date compatible clarifications. Preserve earlier
findings with their original pins.

**Consequences.** P035-023 and ADC-014 stay `todo`. No further
owner approval is inferred. This decision records no owner
finding, relay admission or run.

## Next actions

1. Assign an independent publication reviewer and pin the
   reviewed case index with P013 before derivation.
2. Open the E-only records together after both teams commit H and H+hold.
3. Review each nominated relay and reader path for P104-033.
   Leave the actual delivery observations to P112-029.
