# P112-001 – Alpha privacy baseline

Status: **Design frozen, revision 3, 2026-12-16**. Synthetic inputs only.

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
