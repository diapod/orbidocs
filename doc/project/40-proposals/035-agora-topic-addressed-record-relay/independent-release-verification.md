# P035-023 – Independent release verification in H

Status: **Review plan revision 1 candidate, 2027-01-01. Post-Alpha.**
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

## Proposed review plan

### F-03. Who orders publication? {#order}

Apply the [P013 E rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order).
The issuer of the bulletin attests publication. The named case
authority orders acceptance. The executor prepares and signs
under the [P015 operation rules](../015-nym-certificates-and-renewal-baseline/independent-release-authority.md#uses).
Agora checks admission. Artifact Delivery (AD) owns transport.
Exercise common control without merging permissions. The same
organization must keep its counting function out of E.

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
   coverage of supersession through proposal. Pin revision 1
   in the base intent. Include the approved evidence disclosure
   and exact audience. No access to a protected report is needed.
3. **At acceptance (453).** Revalidate the very same basis
   against a complete prefix through the acceptance position,
   including intervening corrections, signer status and any
   stricter cutoff. Recheck the effective case terms, authority,
   custody, required confirmation and unused slot in the same
   acceptance decision. A fresher coverage proof can confirm the
   same revision. It cannot substitute a different one. Bind the
   acceptance-time coverage to the signed decision without
   rewriting the prepared intent.
4. **After acceptance.** Preserve the approved release and
   evidence as of that position. A later correction cannot
   authorize another commitment or rewrite historical bytes.
   Treat current distribution rights separately.

The bulletin issuer's authenticated revision history supplies
publication order. Finality applies to publication as of the
covered position. A later correction remains possible. The case
journal supplies command order. Use admitted time and order
evidence to relate the two histories. Equal timestamps alone
cannot settle which event came first. Require proof that the
verified prefix reaches each check without gaps or a conflicting
head. A recent timestamp, a URL, a single signed issue or a
reader's local latest copy cannot establish completeness.

The finite reference supplies coverage as an explicit input.
For a build identify its independently trusted source and the
rule excluding a change between the last check and acceptance.
If the witness only covers time before the commit, defer. A later
read cannot repair an already exposed decision. An oracle leaves
that property unmeasured.

| Evidence or ordering fault | Expected result |
| --- | --- |
| Wrong issuer, unscheduled supplement, wrong period, altered predicate, proof for another audience or provably superseded revision | Refuse that submission. |
| Complete evidence proves no qualifying publication | No release. Absence of the issue cannot satisfy the predicate. |
| Missing, stale, incomplete or conflicting coverage, or no proved relative order | Defer without publication. A stale coverage proof differs from a proved substitution. |
| Supersession ordered before commitment, including in its tick | Invalidate the preparation and refuse the old intent. Require a new proposal and any required fresh confirmation within the original limits. |
| Supersession ordered after commitment | Keep the sole accepted act. Verify its historical revision on retry. |

### F-06. What can each reader verify? {#readers}

Review a closed logical package for the new condition type.
Reuse the [bounded ADC package](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-005-bounded-public-release-package)
and its ordering of dependencies. No existing manifest, threshold
statement, record kind or carrier gains a new meaning.

| Component | Check independently at each reader |
| --- | --- |
| Audience approval | Verify the author's signature and authorized use at opening, original terms and mode, audience projection, case authority and control binding, named executor, release limits, permitted proof fields and opening of the approved payload commitment. |
| Public event | Verify the authorized schedule projection and prior time, issuer mandate, exact scheduled publication, accepted evidence revision and its order and finality evidence. Reject a proof missing a required field. |
| Immutable intent | Match the payload, audience, evidence, approval, executor, handoff bound, protected route commitment and approved public metadata. The prepared package excludes the future receipt and final envelope. |
| Ordered statement | Verify the case authority's signature binding the registered projection, exact intent, effective limits and mode, commitment time and coverage through that commitment. Require its attestation of timely exact confirmation whenever the effective mode requires it. |
| Final Agora record | Verify the executor's signature, package and statement together, the exact versioned pairing and local audience eligibility. Check duplicate and conflicting identities. A delivery acknowledgement is separate. |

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

Readers rely on the admitted order and coverage attestations for
completeness and on the case authority for the private command
prefix, current authorization, confirmation and slot decision.
Offline verification cannot discover a revocation omitted by
a dishonest trusted authority.
Document this assumption and reject an untrusted signer. Never
fetch hidden history to fill an absent proof.

Expose the approved bulletin revision and its order evidence.
The signed decision attests that the checks covered the commit.
It reveals no private journal position or reason for a restriction.
Verify the single audience projection `M_A` and payload opening
against `C_P`. Keep `C_M` closed. Review correlation through that
commitment and timing under the [E rules](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order).

Exclude private commands, case and source revisions, original
record IDs, participant links, counts, qualifications, routes,
grant handles and unrelated audiences from the package. Check
the combined disclosure of text, evidence, time and silence even
when all signatures verify. If the proof cannot fit the
permitted fields or public inference is decisive, stop that
layout. Do not repair it by adding identifying fields. Use
synthetic values until separate format, privacy and admission
review.

#### Replay and settlement {#replay}

Use the [ADC-005 continuation](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-execution-continuation)
and its [reserved handoff](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-005-reserved-ad-handoff-component).
Reserve the binding, component, idempotency key and deadline
before commit. Fix envelope metadata in the intent, excluding
the future receipt and signature. The case authority commits
the public statement and private decision together. Freeze the
final signed bytes before first handoff. AD assigns its ID only
at admission. Keep request, release, Agora record and AD
identities distinct.

| Last known state | Required recovery |
| --- | --- |
| Commit reply lost | Fence delivery. Recover the exact outcome by authorized readback or permitted exact replay. Never renew a reply lease. Reject changed bytes under the same request ID. If never accepted, a fresh decision still requires all current checks. No proof of acceptance means no handoff. |
| Commitment proved, first AD admission uncertain | Reconcile the reserved operation. Only proved absence before the handoff deadline permits submission of the same frozen bytes. Unknown or unavailable status leaves it pending. |
| No admission at the deadline | Require a durable AD tombstone serialized against admission before the executor can report abandonment. Keep the slot consumed even if settlement is lost. No new submission at or after the cutoff. |
| AD admitted, delivery receipt lost | Recover the original AD ID. Only AD retries transport. At 500 replay the bytes delivered at 480 under that same binding. No new admission, signature or decision. Each reader deduplicates an identical copy and flags conflicting envelopes for the same logical release. |

At 600 forbid fresh commitment. Count delivery as timely only if
both readers received before 600. Check Agora admission rights
separately on delayed submission. Preserve settlement and delivery
obligations under their own deadlines. A late or failed delivery
cannot undo the decision. Retain committed material only within
the authorized recovery bounds. Restore cannot revive a private
preparation or bypass erasure.

### F-07. Independent evidence and reuse {#returns}

Follow [both stages of the owner procedure](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews).
Derive the expected case order, publication identifiers, relay
disposition and each reader's separate evidence and decision.
Record the first differing prefix, including absence. Compare both
readers together and with executor, publisher and audience under
the [finite view rules](../112-nymosium/hidden-use-finite-experiment.md#views).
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
| EP02 | Match revision 1 at 450 and 453. At 453 order a correction before acceptance, after acceptance and with unproved relative order. Expect refusal of the old intent, preservation of the accepted release and deferral respectively. A gap after proposal also defers. Test both modes. |
| EP03 | At 453 withdrawal first prevents commitment. Commit first preserves one act. Unproved order defers. Race replicas for the same slot and reject a second intent, including under another route. |
| EP04 | Have each offline reader verify the complete package against local trust. Replace the audience, approved text, proof or signer for one reader and require that reader to reject. Both reject a bare relay receipt, a private case revision or journal position and a signed automatic decision under confirmation-only terms. |
| EP05 | Exercise each [recovery state](#replay) through restart. Lose the commit reply and withdraw at 454. Recover the earlier acceptance unchanged. Separately lose the delivery receipt and retry the same bytes at 500. Refuse a changed retry. Report handoff and each reader's delivery separately. |
| EP06 | Refuse a first commit at or after 600 including after restore. Race AD admission against settlement. Require either retained admission or proven non-admission with a tombstone, never both. Missing coverage remains pending. Forbid a second release after abandonment. Check [HA08](../112-nymosium/hidden-use-counting-experiment.md#release-utility) commit totals independently of timely delivery to both readers. |
| EP07 | Reject selection by a private signal even for a genuine bulletin. Require ratio 1 for H dependence at fixed authority and evidence in E alone. Reject a decisive proof disclosure even at ratio 1. Check absence and joint views without a count, contribution permission or draw on E. |
| EP08 | Deliver the independent reference record. Bind a distinct build finding to each reviewed scope. Refuse a different manifest or borrowed clearance. Identify required reader and replay evidence for HP04, HP07 and HR06 without claiming measured results. |

## Trade-offs

The public record exposes enough evidence to check one authorized
release. Minimization limits a reader's ability to reconstruct
the whole decision. A laboratory can withhold an issue. Missing
coverage can prevent an otherwise legitimate publication.

## Failure modes and mitigations

A copied bulletin cannot replace the accepted evidence revision.
A restored stale relay cannot settle an unknown outcome. Reconcile
against the pinned owners, fail closed on missing trust and retain
evidence of disagreement within the original bounds.

## Open questions

Which admitted witness can establish finality through commitment?
Can the evidence fit the smallest proposed carrier without new
disclosure or a live lookup? Resolve these for each candidate.

## Proposed design decision {#decision}

**2027-01-01. Candidate for review.** Reuse the ordered case
and reserved AD handoff. Require independent bulletin evidence
instead of reinterpreting a threshold receipt. Propose freezing
the ordering, evidence, reader and replay rules, owner returns
and EP01–EP08 together with the [P015-017 plan](../015-nym-certificates-and-renewal-baseline/independent-release-authority.md#decision).
Apply the [shared input pins and compatibility check](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews).
After freeze a changed obligation or expected result needs a
successor revision. Date compatible clarifications. Preserve
earlier findings with their original pins. No design approval,
owner return, relay admission or run is recorded here.

## Next actions

1. Assign an independent publication reviewer and pin the
   reviewed case index with P013 before derivation.
2. Supply EP01–EP08 reference findings to P013 and P112-027.
3. Review each nominated relay and reader path for P104-033.
   Leave the actual delivery observations to P112-029.
