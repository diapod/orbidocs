# P112-001 – Alpha privacy baseline

Status: **Design frozen, revision 3, 2026-12-16**. Synthetic inputs only.
The [revision 4 candidate](#revision-4) is a separate comparison for
Whisper. Revision 3 remains in force.

Based on:

- [Challenge 002](../../10-challenges/002-sybil.md)
- [P112](../112-nymosium.md#tracker), [P015](../015-nym-certificates-and-renewal-baseline.md)
  and [P051](../051-swarm-membership-and-reputation-bootstrap.md#private-execution)
- [P113 fixed policy](../113-federation-accountability-policies-and-delegated-sanction-authority.md#profile)

## What changes together

The [21 roles and 13 fields](../112-nymosium.md#knowledge-matrix),
[exceptions and combined observations](../112-nymosium.md#view-exceptions)
and [deadlines](#clocks) form one contract. The tables in P112 are the
source of truth. No other document or acceptance example adds access.

| Change in a successor revision | Required comparison |
| --- | --- |
| Direct access | Role, field, old and new cell, purpose, recipient, clock and observable refusal. Include any new derived identifier. |
| Exception or inference | X or V identifier, inputs available to one controller, public observations, remaining inference and test. Include recovery, backups and joint control. |
| Use in a federation | Pin one revision and digest in accountability and review. Reject inconsistent issuance policy. Compare Genesis, the notice before enrollment and runtime views. Revisit affected grants and notices before expanding access. |

Review changes with the affected owners. Update the cells, exception
rows and paired tests in the same revision. A paragraph alone cannot
widen a view. Keep the prior revision available for act-time review.
For J compare [P113-001 revision 4](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#revision-4)
with the [F-06 retention review](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#retention-review).
The I2 marker expires at the reserving finding's existing
R cutoff even after a drop to zero. This uses more of that interval
than early erasure. P112 revision 3 cells, exceptions and deadlines
stay unchanged.
P112-003 owns the byte format and independent review. Qualification
and adoption remain open.

### Revision 3 design change (2026-12-16) {#revision-3}

Revision 3 supersedes revision 2 for new use. Retain the previous
matrix and V3 in Orbidocs commit `01779301` for act-time review.
Only **Independent confirmation × Use/context** changes from **–**
to **D**. The panel may assess the current serious act in context.
Removing the context field alone leaves a recognizable act. V3 now
covers identification from the digest or searchable text on Agora.
Keep the existing Act deadline and all other cells. No new opening
or history query is authorized.

Under N16 and [AP06](../113-federation-accountability-policies-and-delegated-sanction-authority.md#acceptance)
match a synthetic public act first by digest, then by a distinctive
excerpt without the digest. Verify that both can reveal the same
context and public nym. Supply no nym directly. Vary the prerequisite
acts while holding the current act, measure and predicate outcome
fixed. Neither their contexts nor evidence identifying them may reach
the panel. Reject a wider view. At the Act cutoff remove both the act
and context from the panel's view, including after backup restore.

**2026-12-16 – [P076-048 r1](../076-federation-identity-and-network-selector/nymosium-policy-references.md#revision-1)**
clarifies per-purpose revisions and digests and adds
[integration D](#jurisdiction) without changing any cell, exception
or deadline.

### Revision 2 design changes (2026-12-16) {#revision-2}

Revision 2 superseded revision 1 and was itself superseded by
[revision 3](#revision-3). For review of revision 1 see the tables in
Orbidocs commit `a6a17e7a`. Retain the other twelve columns, X1–X2,
V1–V3 and the existing deadlines. No new opening authority follows.

Revision 1 omitted **Use/context**. Relying on the empty Act cell hid
a link that eligibility can infer without an opening. Declare V4 and
the access already needed for issuance (both offices, L), checking the
ticket and act (custody, T), public verification (T) and authorized
act review (the Act cell's D cutoff for the merits panel, originating
owner and single-finding appeal). Revision 2 assumed redaction kept
the exact context from independent confirmation. Revision 3 corrects
that assumption.
Bind the exact use inside the randomized commitment so that X1 can
check the signature without seeing the public context. Compare both
office views at enrollment, in Genesis and after a material change.

### Revision 1 design choices (2026-12-16)

| Decision | Consequence and check |
| --- | --- |
| Use a participant-generated seed per enrollment revision. A separate derivation office would observe dispatch requests. | The participant computes the locator for refresh. Only the isolated X1 check has transient seed access for dispatch. Storage cannot derive it. V1 covers both a copied seed and collusion with eligibility. P112-003 must review the construction before Schema Gate. |
| Verify participant-authenticated destinations inside X1. Eligibility and storage can each substitute a batch. | Use separate epoch key purposes. Verify a nonce-bound X1 proof before encryption and a recipient proof before starting the appeal clock. Test both substitutions under N02/N07. The symmetric design trusts X1. Evaluate time-bounded key material under P112-003 before changing V1. |
| Recover from an active refusal after device loss. | Reuse `local/update-ref` within the active effect's D limit. Only effect execution maps it to a [pending action](../051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery). At [rebind](../112-nymosium.md#return-pool) X1 compares the continuity authority's original and fresh scoped `subject/ref` before accepting the replacement. N02/N07 reject another subject's valid proof paired with the original entitlement. N07 and AP07 start without a case reference. |
| Separate occurrence from confirmation. A common day-30 cutoff would shorten review for late acts. | Retain only the prerequisite union for the extra confirmation budget. Compare AP06 and N13 at both cutoffs. The act window and individual finding lifetimes stay fixed. |

## Test jurisdiction and N01 inputs {#jurisdiction}

Use one synthetic federation F and a single case jurisdiction J. Load
the four [mandates](../112-nymosium.md#mandates) in fixed mode with
authority and validity checked per purpose. Match each target to its
own revision and digest. Supply test authority for U1 execution alone.
Refuse all identifying releases.

| Boundary | Positive input and expected limit |
| --- | --- |
| Continuity | One admitted provider, two participant keys for one confirmed subject and a different subject on the same node. Require scoped proof of control. Exercise disputed continuity separately under [§2](../112-nymosium.md#continuity). |
| Issuance | One eligibility office and one separately controlled P015 issuer with two counters. Exercise all [surfaces](../112-nymosium.md#surfaces), including two contexts of the test Whisper topic on Agora and a separate control topic. Keep one effective source per admitted context and epoch. Preserve both [protected routes](../112-nymosium.md#protected-reporting). |
| Accountability | Separate execution and independent key custody under [§3](../112-nymosium.md#independence). For the fixture use three custodians in three control and recovery jurisdictions, two required. Check administrator, backup and emergency access by recovery drill. No civil or participant identity release path. |
| Review | One P051 case service, a separate execution owner and independent selector, confirmation, appeal and standing checks. Supply sufficient reserves after all exclusions. Apply the fixed P113 rule only to the test topic. Exercise the [AP06 comparisons](../113-federation-accountability-policies-and-delegated-sanction-authority.md#draw-views). |

For each negative input keep every unrelated condition valid. Require
refusal at pack review and runtime before a protected effect. Preserve
filing and correction.

| N01 variant | Single conflict with the accountability mandate |
| --- | --- |
| A | The review mandate delegates selector recovery to the projection operator despite distinct signing keys. Reject common control under N16. |
| B | Issuance authorizes revealing `participant-id` to the pool on replenishment. Reject the wider cell even with a valid signature and an otherwise matching matrix reference. |
| C | Review pins revision 2 while accountability pins revision 3. Repeat with a stale confirmation cell, a missing Use/context column or an omitted V3 or V4 disclosure at enrollment. Refuse each mismatch before the affected operation. |

**P076-048 integration D.** Extend the test set without changing r3.
In [NR04](../076-federation-identity-and-network-selector/nymosium-policy-references.md#acceptance)
both mandates pin the same altered matrix. Require N01 and N16 to
reject against the independently admitted r3 digest even when both
references agree and every enclosing signature is valid.

These are inputs for future offline vectors. No signature, operational
independence or measured result is asserted here.

## N17 reservation views {#reservation-views}

Hold the topic and epoch fixed. Use two known descriptors. In the first
context one participant reserves a source and publishes. In the second,
two participants reserve and only one publishes. Give eligibility its
own records and public certificates alone. Derive the public contexts
from the descriptors. Record candidate counts and any timing inference.
The singleton must expose the V4 risk without a case, status change or
issuer collusion. A reservation alone cannot establish publication.

Repeat with an unused reservation and after the L cutoffs, including a
restore. Check the issuer separately. It sees nym and use without a
participant identifier. For optional NB07 also prepare both contexts
in one batch. Show which intentions eligibility sees together before
any redemption. Compare the observed risks to the enrollment notice.

## Field deadlines for the fixture {#clocks}

Use a controlled clock. Test just before, at and after each cutoff.
At expiry refuse new use. Test clock uncertainty and missed rounds.
The figures below exercise the design. Live limits require separate
approval and the applicable procedural minima.

| Cell or record | Start and outer limit |
| --- | --- |
| T | One invocation. Clear on return, refusal or crash. No retry inherits plaintext. |
| E | Verified enrollment through the final authorized use of that binding plus 30 days for complaints. A new binding cannot prolong the old one. Separately scoped continuity for a live effect or review follows its own D limit. |
| L, issuance | Ticket and certificate leases at most 5 minutes from issue. Erase spent requests and redemption material by lease end. Retain only required withdrawal joins until final covered use, including a source slot until its epoch ends (24 hours in this fixture). |
| L, Use/context | Start at reservation or redemption respectively. Erase exact request times and unused request details at the applicable lease cutoff. Keep only the scoped reservation and withdrawal joins needed through final influence or the one-issue fence, at most to epoch end. Never prolong them by refill or restore. |
| L, return pool | One hour per locator epoch. Replace the batch every 5 minutes for connected participants. Expire each batch at the next round or earlier replacement. Erase the locator and remaining pool at the epoch boundary. A missed round cannot extend a batch. Bound retries and pickup to the dispatch expiry, at most 5 minutes. |
| L, X1 replay | At proof commit bind the keyed destination digest to the audience, dispatch nonce and sealed proof. Erase the proof at the first dispatch or destination expiry or invalidation. Retain only the spent marker until the later of the original dispatch and destination expiry times, at most 5 minutes after reservation. Check both cutoffs under [N02/N07](../112-nymosium.md#acceptance). |
| T, X1 rebind | Compare the two references within one authorized invocation. The original reference component stays sealed under the original opening cutoff. No participant identifier, reference copy or extended opening right for recovery. |
| T, seed and sealed grant | Only the participant retains a local seed for the active enrollment revision. At X1 erase plaintext per invocation. Sealed issuance evidence follows its opening cutoff. A one-use grant for an unreserved dispatch lasts at most one hour from authorization, bounded by the original evidence, mandate and notice deadlines. Erase earlier on reservation, invalidation or revision change. Rebinding proof expires after one round. |
| Status and effects | Common 5-minute rounds including empty rounds. From restriction commit allow at most 15 minutes for withdrawal including propagation and clock error. Suspend on loss of clearance or insufficient remaining budget. |
| Opening | Last possible use plus 30 days. Exercise an isolated hold authorized before cutoff for one act only, at most 7 additional days. Never extend the general opening right. |
| R | Count under the P113 30-day rule. Erase finding and adjudicator digests 44 days after the finding. Retain the separate prerequisite union no later than day 37 from the restriction decision (30 days plus C of 7 days), with earlier erasure on invalidation. The [per-act clock](../113-federation-accountability-policies-and-delegated-sanction-authority.md#confirmation-clock) runs from the serious act. Run the [day 29 / 33 and cutoff cases](../113-federation-accountability-policies-and-delegated-sanction-authority.md#late-act-vectors) under N13 and AP06. |
| D, enforcement | Eligibility and effect execution discard the instruction on correction or at expiry, whichever comes first. Use 24 hours for restriction and 48 hours for confirmed quarantine, from the respective decision. |
| D, case and review views | Allow 14 days to file from confirmed notice. For the fixture end access to the individual decision, receipt, draw proof and review evidence by 90 days from that decision, earlier when the purpose ends. Bound review of a timely filing by the same cutoff. Keep any independently required case archive separate. |

A failed delivery or late review cannot forfeit filing or extend
access. Preserve an independent remedy, end unsupported measures and
record evidence gaps. A hold cannot restore an expired matrix cell.
Use [P112 retention](../112-nymosium.md#retention) after restart and
backup recovery. Run N02, N07, N08, N13, N16, N17, AP06 and AP13 with
the same control boundaries.

## Revision 4 candidate · Whisper accounting and closure {#revision-4}

**Proposed for review, 2027-01-01.** DOK-05 and DOK-06 need a
bounded way to finish an epoch and to remember spent capacity after
forgetting individual attempts. Apply the following delta only in
the candidate profile. Compare with revision 3 at Orbidocs
`0dfc2ec589741b45480e77f52baa89aa268d179c`. Keep that profile
available for historical verification and for the original J tests.

### What changes in the view {#r4-view}

**F-01.** Start with the [r3 matrix](../112-nymosium.md#knowledge-matrix),
operation limits, controller exclusions, [X1–V4](../112-nymosium.md#view-exceptions)
and [clocks](#clocks). Keep all 21 roles, 13 fields and 273 cell
codes, including forbidden cells. Keep X1, X2 and V1–V3 unchanged.
Extend V4 and add V5. Bind the following derived state, uses,
deadlines and refusals to the complete view. Equal cell codes alone
do not establish compatibility.

The proposed rules bound the extra state for accounting and
closure in on-demand Whisper. Keep all other surfaces under
their existing operation limits.
For eligibility the participant and `subject/ref` stay under E.
Use only the active subject binding for totals. The complaint
tail cannot support further spending or storage of a balance.
In both offices Handle, Commitment and Use/context stay under L,
as does Nym at the issuer. Use the separate limits below for derived
state. Neither office may keep inputs past individual deadlines
to substantiate an aggregate. Add no lookup,
recipient, recognition key or exception. Test this boundary against
actual fields, indexes, timing, diagnostics, support, joint
administration and recovery. Reject a
representation requiring more access. Review any necessary new
field explicitly under the [change rule](#what-changes-together).
Neither E for enrollment nor D for enforcement authorizes a history
of issuance. No change to reporting, opening, the return pool,
the current-act boundary or the P113 finding and appeal clocks.

The [DOK-01 privacy decision](../015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#privacy)
already requires a successor privacy decision for wider observations.
Keep its common grouping, one-source assurance and N + 1 test.
Neither closure nor accounting enters the inventory as another
contribution. If the combined comparison changes an EC result,
observation at the counter or permitted use, reopen DOK-01 with
P013 and P015 before relying on it.

### What survives epoch close (DOK-05) {#r4-closure}

**F-02 · Retention.** Use the [issuer order and coverage rules](../015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#coverage).
Stop live use at the exclusive epoch end. Erase every individual
join by its own cutoff, including outbox, working and recovery
copies. Neither a missing instruction nor the 900-second withdrawal
bound buys more time. Keep three classes separate.

| Class and owner | Permitted evidence and lifetime |
| --- | --- |
| Live private work, each original office | Apply and prove the updates while the relevant L, T and D rights still hold. Keep no private tail for closure. A continuing restriction retains its own D limit and applies independently to the new epoch. |
| Unpublished aggregate, logical issuer only | At the epoch fence seal at most one candidate for the entire scheduled domain. Keep the two fixed cumulative maps, scope assurance, public scope, order and predecessor, covered boundary and aggregate attestations needed to verify completion. Admit later proof only for changes already applied or an interval needing no further bit. |
| Signed terminal result and historical floor | On proved completion commit one final in the shared order before publication. Keep the exact signed result for repeat delivery and ordinary authorized historical verification under existing evidence limits. Keep the rollback floor separately. Neither authorizes further live use or access to the private preparation. |

For the second row fix the opportunities and exclusive erasure
deadline before demand. In the one-second fixture close at 86400,
try at 86700 and 87000, and erase working evidence on terminal
commit or abandonment. Finish or abandon in the final scheduled
tick. Erase before 87001 for two opportunities, before 86701
for the single opportunity at 86700. No extra publication or
retry. With uncertainty finish and erase within the conservative
bound or forgo the result. Live profiles must bind a finite end
for the last attempt and all earlier purpose cutoffs.

**F-03 · V5, public closure.** A reader with complete deliveries
can see whether and when the first valid final appears, including
on an idle cohort. Compare with subsequent silence in a rare
topic. A late mandatory decision or failure can explain a missing
final. Loss of a pending voluntary request alone cannot do so given
complete mandatory coverage and proved noncommit. A lost proof
can look exactly like a missing mandatory update. The gap proves
neither a sanction nor anyone's identity.

At every opportunity, even after success, use the same contacts,
parts, size and schedule. Give no cause or progress signal. A local
transport gap cannot establish an absent issuer result. Compare
the public view, each office's own evidence plus public records,
and combined control separately. Include eligibility's knowledge
of a request, known certificate positions, actual outages and
selective loss on the [two public paths](../../60-solutions/010-anon/whisper-accountable-routes.md#status).
The enrollment notice must explain this inference even when no
position changes. V5 gives nobody a new status or identity query.

**F-04 · Late evidence.** Of the issuer's working inputs only
the completion proof can advance after the fence. Preserve no
occupancy, private log root, delta sequence, exact request time,
handle, assignment history, individual decision, cause or
optional request count in that evidence. No per-person or
per-context proof. A later aggregate confirmation must rely on
evidence independently permitted at its origin. The issuer
buffer does not extend an upstream clock. If the remaining
evidence cannot establish the complete prefix, leave the epoch
unresolved. Never replace a missing first mapping with an empty
map. A stale copy cannot reopen work.
Replay [SC06](../015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#boundary)
including a delayed confirmation and indistinguishable histories
with exchanged private assignments.

**F-05 · Stops and corrections.** An imposed decision binds
at its authoritative commit. An authenticated holder stop binds
at the first durable issuer application to both axes. A concurrent
request cannot downgrade or delay an imposed obligation.
A correction ordered before application prevents that application.
After application keep the bits, even before publication.
Erase the corrected instruction under D. A set bit carries no grounds.
Require P018 and P112 confirmation of SC05 and P015/P112/P113
agreement on who can attest holder origin. Without proof never
classify an imposed instruction as optional.

For [SW02](../015-nym-certificates-and-renewal-baseline/source-withdrawal-and-replacement.md#last-stop)
start at verified intake. Eligibility may retain only a pending
flag, the authority and exclusive end on the existing withdrawal
binding for this generation.
Use the existing opaque targeting path. Stop pending work at the
first proved outcome, expiry, loss of authority, last feasible
opportunity or earlier L cutoff. Keep any necessary block on new
tickets only on the existing generation fence through its own end.
On loss of retry authority erase the pending flag even with an
uncertain result. Preserve the generation block. A missing receipt
does not release it. Keep no archived stop requests, new identifier
or list of attempts. The issuer may recognize retries against its
current order within L. Include that in V4. Use one mandatory
statement even after optional loss.
No revived receipt, new proof of noncommit from silence or clock
reset. If the admitted evidence cannot support this, withhold
the dependent operation and report the gap.

### What survives settlement (DOK-06) {#r4-accounting}

**F-06 · Accounting boundaries.** Apply [one budget](../015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#units)
across fronts, keys, grants and re-enrollment. Keep three separate
quantities. None counts distinct authors or authorizes another
initial issue. The signed context ceiling remains 2048. No
`q_ctx`. The table and the issuer lane limit in F-08 together set
the maximum state after ordinary request detail has expired.
Apply any earlier purpose end.

| Owner and basis | Minimum current value and start | Exclusive limit and denial |
| --- | --- | --- |
| Eligibility, existing E subject binding and epoch | From budget opening, one current total of q units unavailable to this subject across the federation, initially zero, including unresolved charges once incurred. No C, key list, item or source history in the total. | End of that budget epoch or earlier loss of the last continuous lawful binding. If continuity cannot be proved, withhold further spending. Never create fresh credit from erasure. |
| Eligibility, authenticated work on the same binding | From the first admitted attempt in a fixed public interval, one bounded work counter for that interval. Include retries and abandoned work. Refunds do not restore work capacity. | Earliest of interval end, epoch end or loss of the last continuous lawful binding. Refuse excess work before a hold. Never block the separate stop path on this counter. |
| Issuer, L scoped allocation | From the first promise, current aggregate against C_ctx per C and pool use against W. Keep a private allocation mask for claimed positions and the count of outstanding promises. Converting a promise changes no total. | End of the epoch or earlier end of allocation authority. No reassignment after signature, uncertainty without settlement proof or exclusion on either axis. Missing state blocks further allocation. |

#### First credit and re-enrollment {#r4-credit}

**Candidate choice, 2027-01-02.** Eligibility opens q once per
federation, [accountability subject](../112-nymosium.md#continuity)
and budget epoch. In its durable order require a verified binding
committed before the epoch opened and still active at opening.
Resolve equal timestamps by proved order. Uncertain order defers.
An authenticated zero means no units charged against q. It can
be implicit in the proved current projection. Never initialize
from an absent row, a new credential or a claim of first enrollment.
Do not add a per-subject entry history or a separate eligibility bit.

Serialize opening, binding changes, reservations, refunds and
recovery at one logical writer. While at least one authorized
binding remains, attach a verified successor to the **same**
projection before dropping the old binding, in one commit.
Preserve zero before first use, partial and exhausted totals,
pending charges and work already consumed in this interval.
No copy or extension. Each binding keeps its own E deadline.
At loss of the last binding erase both subject counters. Fence
outstanding attempts against further use and late refunds against
a later balance. Issuer occupancy keeps its independent rules.

For enrollment within an epoch without a continuous total,
defer before any quota hold or ticket. Give the same response
on first enrollment, return after a gap and re-enrollment after
state loss. The earliest possible credit is at the next
independently authorized opening, subject to continuity, current
authority and capacity. Even a verified new subject waits.
Never consult the complaint tail to distinguish these histories.
Loss of the continuity index or an unlinked change
of provider blocks affected new bindings until reconciled, even
across openings. Preserve protected reporting, correction, appeals
and authorized standalone withdrawal throughout.

#### Recovery, work and settlement

**F-07 · Recovery.** Keep only the current projection and the
minimal existing ordering floor. Bind the projections to the same
durable local order as the operations they summarize. Eliminate
per-operation deltas, old counter snapshots and logs that could
reconstruct a history by differencing. Include replicas
and backups. Recovery must establish the same current totals and
honor every expired cutoff before use. A replacement writer or
authority must demonstrate continuity within those limits or defer
until an independently authorized epoch. No transfer of balances,
work counters or occupancy into a new epoch. An erased or missing
value and an authenticated zero must lead to different decisions
within the same budget interval. Require the current writer's
proof of unused capacity even on first spend. Do not retain an
identifying tombstone beyond the cutoff to implement this rule.
Re-establish both uninterrupted binding and current charges.
An opening proof replayed after a debit fails the second check.
An outage can resume the same proved total. If the total cannot
be recovered, even with a known subject, wait for the next
opening. An expired balance can never be restored for use.

**F-08 · Work.** At each office count authenticated work before
accepting it. Even an exact retry that costs no new q consumes
work where it is processed. In the test profile align non-overlapping
300-second work intervals to the epoch. Saturate at the declared
limit. Keep no last-request time. Charge the worst adjacent bursts
on both sides of a boundary in [IQ06](../015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#load).
Uncertain interval or an unproved reset withholds new work.
The issuer limits opaque attempts within their existing leases.
Count aggregate lane work from first admission to the earlier of
interval end, mandate loss and epoch end. A lane change cannot
replenish that budget. No subject key at the issuer. Pin finite
burst, interval, queue and service bounds before use.
No production rate follows from this example.

**F-09 · Refunds.** Apply the [compensation order](../015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#order)
only before the evidence expires. Release issuer capacity before
returning q. A refund at the issuer alone leaves q charged.
Uncertainty consumes capacity conservatively. Never retain a list
of unsettled attempts past its own cutoff, add a callback or use
a public clear bit as proof of availability. Fold irreversible
charges into the current total without preserving their causes.
Never count a reservation again on conversion or erasure.
The subject total cannot prove non-opening or identify the
generation to stop. Neither an empty restored record nor an
expired ticket returns credit.

**F-10 · Continuation.** Confirm the two proposed L purposes
separately before relying on them. After independent withdrawal,
proved drain and fresh approval reserve q with the ticket and
C_ctx and W at redemption. Each office keeps its own scope,
local attempt binding, amount, state, deadline and consumption fence.
Erase detail on settlement or the earlier applicable cutoff. Fit
the common exclusive end within both L deadlines, epoch end and
300 seconds from the first hold including clock error. Never
restart this interval or supply a shared readable attempt key.
Missing proof for either hold refuses continuation before the
ticket. Alpha offers no combined replacement. A standalone stop
remains independent even with q exhausted.

### V4 extension and paired checks {#r4-tests}

**F-11 · V4.** Retain the [original comparisons](#reservation-views).
An opening zero covers even an enrolled non-user. A wait can
suggest recent enrollment or a gap. Explain the common deferral
and the possible wait of a full epoch before enrollment. Service
readiness can take longer. Compare refusals and timing without
exposing a prior binding or an indication of first enrollment.
A single remaining charge, refusal, work interval, sparse occupancy
or repeated stop may reveal an attempt. A route operator can match
renewal timing to a public act. Compare with unused credentials,
selective delay and shared access. The protected local author's
[opening fact](../015-nym-certificates-and-renewal-baseline/participant-publication.md#ownership)
can reveal interest even without publication. At verified initial
issue seal only the checked registration-before-request fact
inside the current private index. Permit only the existing host
check of local ownership. No exposure at ports or offices.
Erase by the earliest index, grant, material or applicable
privacy cutoff and no later than epoch end. This concerns the
new opening fact alone. Keep existing positive ownership evidence
under its own limits. A missing fact cannot prove foreign ownership.
No participant or quota key at the issuer, no certificate digest
or public slot at eligibility and no settlement or exhaustion
signal to other applicants. Explain costs, retention, refusals
and residual linkage before enrollment and affected consent.

Run the following extensions only under r4, with independent
synthetic histories. Recheck one tick before, at and after each
cutoff and after restoring an older copy. Change one guard at a
time. Compare authorized views separately from the test oracle.

| Replay | Distinguishing histories and required observation |
| --- | --- |
| N01, N16 | Repeat A–D under the [r2 pack comparison](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-tests). Remove V5 or change just a clock in the view and rebuild both pins and their approvals. Refuse despite agreement. Withhold affected use if the notice omits V4 or V5. |
| N02, N06, N10, N17 · IQ02 | In [all three enrollment histories](../015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#credit-tests) expect identical deferral at 40000 and 86399, no hold, no ticket and no issuer request for that attempt. With current evidence open one q at 86400. Complete the fresh participant's N02 path in that epoch. Compare operator views and timing with an unused enrollment. |
| N04, N06, N10 · IQ02/07 | Check both binding orders, simultaneous devices, a saturated work interval and a replayed opening zero after two charges. Continuous change leaves one unit of three. A gap leaves none usable this epoch. Lose the continuity index or change provider without verified linkage. Withhold a fresh binding even at 86400. Restore a stale eligibility writer separately. No spend until current. |
| N02, N04, N06 · IQ01–03/07–08 | With q = 3 and two charged issues, safely cancel a third before signing or exclusion. Deliver the settlement proof or lose it on its way to eligibility. After the attempt lease and restore, still in that budget epoch, with spare capacity and fresh authority in Y, allow one more issue only in the first history. Keep issuer views equal before the new request. |
| N04, N06 · IQ04–07 | Refund two fully canceled attempts in the same interval with work limit two. A third at 299 is refused despite full q. At 300 with a proved new interval admit it. Neither erasure nor a second front can grant the third attempt at 299. Separately test the 499/500/501 continuation starts against 800. Reject only 499 with exact clocks and valid proofs. Reject 500 with one additional second of uncertainty. |
| N07, N09 · SC05–06, SW02 | Compare correction on both sides of the atomic write. Distinguish a lost pending request, lost receipt and unknown order. At 86069 with 30 seconds to cut 86100 admit a verified request. At 86070 block further tickets without a map write. Do not shift the original deadline of an imposed decision. |
| N09, N11, N16, N17 · SC06–07 | Apply at 86100 and confirm at 86700 after L. Expect the same final at 87000. Delay proof to 87000 for unavailable then final. For a decision at 86399 deliver the first instruction at 86700 after erasure. Compare with loss of mandatory proof alone. Expect two indistinguishable unavailable responses. Restore at 87001. No working copy or fresh signing. |
| N04, N06 · IQ03/07 | Replace one writer after signing, then restore both from before the reservation. Recover current projections against independent floors. Expect one charge each to q, C_ctx and W and no reuse of that position. With the floor alone but no current projections, or without the floor, withhold further spending and allocation. At the exclusive epoch end retain neither the mask nor the old totals. No new credit without fresh epoch authority. |
| N02, N16, N17 · IQ07, SW08, PP08, WR08 | Compare two sparse epochs and a busy control. Include no act, unused reservation, ambiguous signing, exhausted work, lost stop receipt and a renewal with each permitted act in turn. Detect a context tally per subject, recovered timestamps, a changed retry shape, purpose or target visible only for one intended act, a local index exposed to an office and an occupancy bit in public status. Record narrowing from timing and combined control separately. |

### Consequences, open inputs and proposed decision {#r4-decision}

**F-12 · Candidate only.** Prefer bounded totals and conditional
closure over retaining attempt histories or requiring a final
after an unprovable update. This can cost a unit or leave a
historical gap. The proposed freeze covers r3 as inherited above,
[the view delta](#r4-view), the clocks, denials, disclosures and
paired checks through [V4 and V5 tests](#r4-tests). Exclude live
values, bytes, campaigns, deployment, pending authority decisions
and research profiles. The r3 judgment for earlier acts stands.

Use the [joint pin and change rule](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-decision).

**Candidate update, 2027-01-02.** Include [first credit](#r4-credit)
and the opening zero in the V4 review and the joint pin. Waiting
costs access to this epoch's unspent allowance. An assertion of
novelty would need independent evidence against replay and index
loss. Retaining balances after the binding ends would extend E.
Neither alternative is admitted here.

Before design approval obtain the affected owners' comparisons
of direct and combined views, the SW02 authorization and targeting
boundary, SC05, the sealed local opening fact and both L holds.
Record unresolved cases explicitly. Before B1 replay EC07–08, SC01–08,
IQ01–08, SW02–03 and the affected timing and route controls
on model inputs. Measure actual service separately under WB10.
Repeat the changed view checks on the real paths under WB06/08,
WB10/11 and WC04/05/08/11. Require isolation, erasure and
recovery evidence before qualification. No approval or execution
is implied.
