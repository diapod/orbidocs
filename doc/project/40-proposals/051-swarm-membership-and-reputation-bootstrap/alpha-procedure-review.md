# P051-022 – Alpha procedure review

Status: **Design review, revision 3, 2026-12-16**. Synthetic federation
F and jurisdiction J only. This record grants no live authority.

Based on:

- [Challenge 002](../../10-challenges/002-sybil.md)
- [P051 private execution](../051-swarm-membership-and-reputation-bootstrap.md#private-execution)
- [P112-001 revision 3](../112-nymosium/alpha-baseline.md#revision-3)
- [P113-001 revision 4](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#revision-4)

## Executive summary

A person can continue an appeal after the original
binding expires. A decision can still be corrected after the private
count expires. Neither operation permits a search for the author's
other acts. Separate the right to file, proof of standing, delivery
and the right to see evidence.

## Context and scope

Revision 1 at Orbidocs `45c51b1d` reviewed P113-001 r2 against
the drafts based on `1f295c66`. Revision 2 at `15ece729` reviewed
P113-001 r3. Revision 3 revisits F-06 for the fixed
interval in P113-001 r4 under the same P112-001 r3 limits.
Keep the earlier policy for earlier acts. Do not mix revisions on
replay. A change to a P112 role, plaintext field, exception, derived
identifier visible across views or retention ceiling requires a new
matrix review before use.

P051 owns procedure and redress, P112 owns protected access, and
P113 owns the rule and its consequences. This is a joint comparison
of those contracts. The seven dispositions agree for modeling J
under P113-001 r4. Keep the older fixtures separate.
This record attests no personal signatures, adoption, Schema Gate
result or measured acceptance.

## Decisions and owners {#decisions}

| ID | Owner and basis | Disposition in J | Vectors |
| --- | --- | --- | --- |
| F-01 | P051 and P112, [ADP §9](../../../normative/50-constitutional-ops/en/ABUSE-DISCLOSURE-PROTOCOL.en.md#protected-appeal) | Use [appellant-initiated replies](#continuation) after standing. An expired X1 route cannot block filing. | AP07, AP08, N07 |
| F-02 | P113 and P112, [procedural reputation §2.2](../../../normative/50-constitutional-ops/en/PROCEDURAL-REPUTATION-SPEC.en.md#decision-witness) | Authorize a [decision-specific witness](#correction) under D. Keep the exclusion union separate. | AP08, N08, N13 |
| F-03 | P051 and P112, [IUB §7.1](../../../normative/50-constitutional-ops/en/IDENTITY-UNSEALING-BOARD.en.md#request-views) and [case model §4](../../../normative/50-constitutional-ops/en/UNSEAL-CASE-MODEL.en.md#case-views) | Verify [one complete request in separate views](#authority). No common case key or aggregate plaintext file. | N02, N07, AP06, AP13 |
| F-04 | P051, [§16](../051-swarm-membership-and-reputation-bootstrap.md#appeal-size) and [Panel Selection §11](../../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md#review-size) | Size the appeal by the challenged decision. Screen across all contributing decisions. | AP06, AP07 |
| F-05 | P051 and P113, [Panel Selection §9.3](../../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md#protected-publication) | Publish only safe procedural information and delayed aggregates for protected cases. | AP06, AP11, AP13, AP14 |
| F-06 | P113, [reservation rule](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting) | From three findings test each fresh I2 candidate at its own T unless a [reservation marker](#retention-review) or a competing decision blocks it. Require warning before that act. Allow R for less than 24 hours from reservation, subject to earlier cutoffs. Neither timeout nor correction authorizes another attempt. | AP04, AP05, AP09 |
| F-07 | P051, [Panel Selection §6](../../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md#veto-budget) | Require direct or [due service](#service-checks). Replace a silent advocate with a full window. Preserve spent vetoes on replacement. Only full reconstitution grants fresh vetoes. | AP06, AP07 |

### Continuing a protected appeal {#continuation}

1. For initial service use [P112 X1](../112-nymosium.md#notice-and-standing).
   At a verified exchange while the destination is live, let the
   participant bind a fresh case-only verification key to the
   independent standing check. Keep its private half in S026. Give
   the participant a verifier-attested proof of that binding, usable
   only for this decision, audience and filing purpose within D.
   Require possession on a fresh challenge. No X1 proof, seed, old
   address, participant identifier or cross-case key survives in it.
   Receipt alone never suffices.
   Offer the exchange with initial delivery, without requiring the
   person to decide whether to appeal. A receipt cannot silently
   stand in for the exchange. Flag failure and offer the independent
   desk even if the person has acknowledged the notice.
2. On filing, the independent verifier checks its attestation of the
   case key and verifies control against a fresh challenge. No check
   at filing reads the original sealed binding.
   Bind the response to the action, audience, local revision, expiry
   and a fresh one-use reply destination controlled by the appellant.
   Consume the challenge atomically. Give the panel only the standing
   result. Give the responsible sender only a destination and proof
   for that dispatch. The verifier clears its local case reference
   on return (matrix T). Keep only bounded opaque replay markers.
3. For each appeal roster, objection, hearing or ruling use fresh material
   bound to this proceeding. Rotate the proof of control on a verified
   exchange. Reject substitution, replay, stale revisions and reuse
   across proceedings. Use S023 for the encrypted exchange and S039
   for a generic prompt. Routing sees a one-use address and opaque
   bytes. Endpoint acceptance starts only the applicable veto window.
   A failed exchange preserves the filing and blocks the affected
   step. No dependency on an active effect or a further X1 opening.
4. End use at purpose completion, revocation or the original D,
   whichever comes first. On key loss use [ordinary recovery](../051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery)
   only within its independent authority and deadlines. If standing
   cannot be re-established, accept the filing at the independent
   desk, withhold protected material and escalate the evidence gap.
   Preserve review of the procedure and repair. Stay disputed binding
   and end unsupported measures. Never identify someone to restore
   access or infer waiver from the loss of a route.

### Authority and dispatch {#authority}

Use the [P112 matrix](../112-nymosium.md#knowledge-matrix) for the
author's data. The following are checks within existing roles.

| Check | Permitted evidence and output |
| --- | --- |
| Origin and U1 reviewers | Verify the act, necessity, less invasive alternatives, S2/E2 minimum, conflicts, mandate and two independent signatures. Use a purpose-specific decision before merits dispatch. No finding or sanction follows from dispatch. |
| Custody quorum | Verify the complete binding to the authorized act, certificate, purpose, permitted operation, recipient and expiry using the request and proofs. Check the act inside custody. No personal effect, identity or history in that view. |
| X1 | Verify the scoped target and one-use authority. Return only the authenticated destination for this nonce. No act or case ID. |
| Execution owner and executor | Verify scoped authority, decision revision and instruction. Only effect execution checks the predicate transiently. The owner gets the authorized receipt. For confirmation dispatch require fresh authority, with no callback to origin. |

Bind local attestations to the same decision through protected,
audience-specific proofs. Check completeness and consistency before
use. Substituting another act, recipient, local decision or purpose
must fail even with individually valid signatures. A shared hash
that links views also fails. Repeat after restart and during audit
within the original deadlines. Reject expired proofs.
P112-003 owns the proof representation. Reject a design requiring a
wider view. No dispatch grant authorizes recording or application.

### Acceptance of a finding notice {#notice-proof}

Keep three checks separate. X1 authenticates the destination. The
endpoint accepts an exact encrypted envelope. A person confirms
receipt using the challenge inside. In J only the second check
supplies [earlier notice for I2](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#notice-acceptance).
Only the third starts the filing period.

At origin verify completeness against the signed ruling and bind
the encrypted notice to that revision. Verify endpoint acceptance
using a separate proof purpose and the live destination's possession
key. Bind to the exact ciphertext, dispatch nonce and audience.
A transport acknowledgment cannot answer the inner challenge.
Reject cross-purpose replay in either direction.

For every finding propagate verified acceptance and any correction
through the existing protected finding update. Authenticate the
result against the scoped keyed finding digest and revision. Use
the private projection's first verified commit time (`t_accept`)
for that revision. Repeated delivery cannot move it. A late update
cannot borrow an earlier time from the endpoint. Keep only
the scoped commit evidence on the existing entry within its R
retention limit. No address, dispatch signature, nonce, delivery
time or case key enters the projection. Keep local evidence within
D and erase transient routing and X1 material at their earlier cutoffs.

When the [count in scope](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting)
is at least three, with no live marker or competing measure,
test each fresh finding on the I2 route at its own T. Only the
act decided at the current T supplies A. Require `t_accept < A`
for at least one earlier finding still counted. Otherwise wait
for a fresh finding.
Never retry comparison for an old act on receipt of a warning.

Reserve once at the first qualifying T. Bind the comparison to
the three inputs selected by J and their original revisions. At R
preserve only the [bounded correction witness](#correction) for
later checks. A corrected premise must invalidate an unsupported
result without reconstructing the series or choosing a substitute.

P112-003 and P113-003 must demonstrate this within P112-001 r3.
Test a protected input from origin on every finding and a scoped
comparison against existing commit evidence. Keep A transient
inside the check. Never expose its value to the projection operator,
retain publication times, return a per-notice match or offer queries
with caller-chosen times. No callback to origin. Compare the same
owner's view with and without a qualifying history. If the check or
correction requires a wider view, block I2 and reopen matrix review.
Test [inference from outcomes](../112-nymosium.md#time-inference)
separately from direct access.

### Matrix review for F-06 {#retention-review}

The previous proposal erased the marker early when the count
fell below three. That allowed [more frequent restrictions](../113-federation-accountability-policies-and-delegated-sanction-authority.md#cadence)
for less frequent abuse. Use the existing [P112 R cutoff](../112-nymosium/alpha-baseline.md#clocks)
for each fact inside the private projection.

- `notice/commit-at` belongs to the revision of the warned finding.
  It cannot outlive that finding or count beyond its 30-day window.
- `reserved?` is a single private Threshold/Stage flag governed by
  the reserving finding's original erasure deadline, T + 44 days.
  It can outlast the entire live count but cannot carry a finding
  link or retain corrected inputs. Neither a drop nor reversal
  changes the deadline. Recover only the current flag and protected
  expiry for this check. No history of count changes is necessary.

The [disjoint windows](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#reservation-limit)
also limit each finding and warning to one I2 reservation. Check
the bounds on a successor and run [AP04](../113-federation-accountability-policies-and-delegated-sanction-authority.md#disjoint-inputs)
across handover. No persistent list of spent warnings is needed.

No new recipient, plaintext access, exception or longer clock is
authorized by this comparison. Verify this under [N13](../112-nymosium.md#reservation-erasure)
and N02/N08. Test [recovery after the count reaches zero](../113-federation-accountability-policies-and-delegated-sanction-authority.md#marker-order).
If storage, cleanup or restore exposes an additional association
or needs a longer lifetime, reopen the matrix before use.

### Evidence of due service {#service-checks}

Apply [J's three-attempt rule](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#due-service)
to the affected party on each merits or confirmation roster. It
provides a way to challenge the roster even when the person's client
never accepts. Keep it independent of certificate issuance and refill.
A changed roster invalidates the attempt set and requires fresh U1
approval even if the earlier approval has time left. Each attempt
has a new instruction and nonce. A transport retry adds no attempt.

- The responsible sender checks direct acceptance first. On failure
  require short-lived, authenticated evidence from the authorized
  lookup or delivery boundary and independent round health evidence.
  Check completeness, non-duplication, elapsed time and authority
  before counting. A failed lookup needs proof that the service was
  healthy and found no usable descriptor. A timeout alone cannot
  distinguish absence from a failed service.
- Use isolated procedural checks. Give the independent officer only
  proof of distinct valid failures, round spacing, health and lack
  of successful service, bound to this appointment. Issue a signed
  attestation only for that draw and revision. Give the separate
  advocate only fresh panel aliases, conflict categories, veto
  availability and a single-use way to respond. Screen both for
  conflicts with parties, decision makers, each other and delivery
  operators. Neither acts as J's representative or votes.
- Bind checks by audience-specific proofs. No common case reference,
  participant, act, trigger, route, locator, threshold, effect or
  other P112 field reaches either function. Do not expose exact
  attempt times to them. Retain the scoped procedural result with
  the draw proof under D. Never preserve an X1 proof, replay marker
  or address longer to count attempts. Require N02 and N07 to check
  combined observations including timing. If proving this requires
  a wider view, block substitution and reopen the matrix review.

Apply [J's inactivity rule](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#advocate-replacement)
to each appointment. On the first timeout require a screened alternate,
new scoped proof of appointment and acceptance and a full veto
window. Bind the independent officer's finding to the same roster
and verify it for the new appointment without disclosing any prior
aliases. Invalidate the old response capability atomically. Keep
the spent veto and the original confirmation deadline. Record
blocked seating, preserve the complaint and refer to independent
oversight if substitution lacks a mandate or replacement fails.

### Hearing, votes and publication {#hearings}

Apply the [two proceedings](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#schedule).
Both urgency assessments concern this act alone. Record each before
selection and at T respectively. Different results require reasons.
Both must be critical for I3. Missing evidence withholds escalation.
A panel can rule early after a full hearing and reasoned vote.
The deliberation period is time available. No party window may be
shortened. Without that interpretation the 96-hour trace cannot
qualify. J has only [local interim protection](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#interim).
No merits vote creates constitutional jurisdiction.

Require all three panelists and a majority. Preserve ADP §4 for
S3+ notices at origin and separate co-signatures for I2 at execution.
For I3 assign independent Evidence and RedTeam before voting. Two
yes votes without both required co-signatures fail. Never reassign
roles after seeing votes to manufacture approval.

Use the [veto clock](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#veto)
for each draw. Distinguish the panel's mandate from the revision of
its roster. Verify direct or duly substituted service on each new
roster, including alternates becoming members. Replacing a panelist
changes the roster and cancels its waivers. A party that exercised
its veto keeps conflict objections but gets no new veto until full
dissolution.
Without valid service withhold approval. Require full adversarial
review even in absence. A substitute cannot vote, confirm a finding
notice, receive reasons for the ruling or waive appeal.

For J each challenged determination has a three-person review floor,
including proportionality review of an automatic effect. Exclude all
original decision makers, contributing adjudicators and conflicted
controllers from the relevant cumulative review. Screen the standby
and appeal pools before use. After union erasure rely only on a
still-valid screened reserve. Follow [J's tier decisions](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#redress)
through the independent desk. Without an accepted eligible handoff
record `AppealBlocked` and recheck daily. Never send the record to
an unauthorized federation.

Keep detailed grounds in the authorized private views. For protected
draws reuse the blinded `case/hash` of the COI declaration within
the draw only. Verify the [draw proof](../../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md#protected-publication)
under restricted audit. Compare the public procedure report, draw
and panel publications, timestamps and aggregates together.
Suppress any release that would identify an act, reveal the
prerequisite or distinguish the private histories in AP13.

### Correction without reconstruction {#correction}

Commit the route at T and apply the [R deadline](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting)
on every attempt. Preserve the original finding on timeout. A
subsequent finding cannot revive an expired authorization. Require
a fresh eligible finding at or after T + 44 days to reserve again,
even after a drop, timeout or reversal.
Corrections may remove authority, never create it. Invalidate an
unsupported referral or effect without recalculating the route at T.
Reversing R after T cannot produce I2. On two critical assessments,
require proof that no R qualifies before choosing the I2 route.
If the status of R is unresolved at T, withhold both routes.
On rehearing keep the original act and cutoffs. A new ruling has
its own appeal rights but cannot count as a fresh finding to justify
escalation.

For AP04 the first three findings at days −29, −21 and 0 give R
on day 0. Acceptance commits on day −20 before the day −7 act.
Day 12 excludes both negative days. Its notice qualifies by day 15
before the next act on day 16. At day 18 or 22, only days 0 and 12
remain in the prior count. The day-0 marker blocks I2 until
day 44. A qualifying R and two critical assessments still allow
independent I3 review. Reversal before T invalidates R but
leaves the marker intact. In the control assign day −21 elsewhere.
Day 0 then produces neither a reservation nor R. At T the control
can qualify for I2 even on two critical assessments. Test the
exclusive issuance deadline on this control.

At R require a separately authorized [correction witness](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#correction).
Only authenticated changes to original premises may trigger matching.
Check the original order, notice basis and decision revision. Require
proof of complete processing through the approval snapshot. If that
proof is unavailable, withhold escalation and stop unsupported effects.
A new input cannot replace a necessary premise. The original owner
never receives the list of affected decisions. A case archive cannot
supply erased data.

## Trade-offs

Even without receiving A, the projection operator can sometimes
infer its range from a decision and the warning times or the I3
window relative to R. A sparse topic may identify one public act.
J accepts that residual risk subject to N02/N08 review. It grants
no authority to search for a match or repeat the comparison.

Refusing all endpoint deliveries can prevent new I2 and dependent
I3 even when substitute service preserves merits review. Accepting
a complete notice without personal confirmation leaves filing open.
A party offline after verified service can lose its veto. Filing remains
possible. Loss of all proof may leave only procedural review
and repair. The bounded witness preserves correction at the cost of a
limited ability to test dependencies. Disjoint custody and expiry
limit that ability. Public observers lose individual rulings in this
profile and can still scrutinize the rules and aggregate outcomes.

## Failure modes and acceptance {#vectors}

Use independent runs of the [P113 vectors](../113-federation-accountability-policies-and-delegated-sanction-authority.md#acceptance)
with a controlled clock. Hold unrelated inputs valid.

| Run | Positive and refusal checks |
| --- | --- |
| N02 / N07 / AP13 | Start from one valid U1 request. Mix signed views across acts, purposes, recipients and local revisions one at a time. Omit a required role. Repeat after restart. Each fails before dispatch with no new public or origin signal. |
| AP04 / N07 | Run [the endpoint cases](../113-federation-accountability-policies-and-delegated-sanction-authority.md#route-vectors). Allow R with A one tick after the verified acceptance commit without starting the appeal period. Withhold on a tie, late commit, act predating the warning, pre-warning series, missing or substituted proof. Check the AP13 views and refuse a publication time in projection storage, logs or recovery. Personal confirmation changes only the filing clock. |
| AP04 / AP08 | Replay the [fresh finding cases](../113-federation-accountability-policies-and-delegated-sanction-authority.md#episode-vectors). With no prior warning at three, allow the fourth finding to reserve R once. Check late warning, concurrent commits, crash, timeout, correction with a spare finding and expiry before insertion. With a drop or a continuous count, require the same expiry on [day 55](../113-federation-accountability-policies-and-delegated-sanction-authority.md#marker-vectors). Only a fresh eligible finding can reserve again. |
| N02 / N08 / AP13 | Run the [sparse-topic comparison](../112-nymosium.md#time-inference) for I2 and I3. Detect narrowing to one act, reject direct disclosure or probes and compare origin views. |
| AP04 / AP05 | Run the [two frequencies](../113-federation-accountability-policies-and-delegated-sanction-authority.md#cadence). An ordinary serious case without a marker and with timely signatures succeeds just before T + 24 h. At the cutoff, on retry after timeout or on earlier authority loss no fresh R. Preserve the initial expiry on replay of an already committed R. |
| AP06 | Reproduce 96 h. With one extra 12 h window and 48 h for replacement the example takes 156 h. Two such delays take 216 h. Reject K at 168 h or later. Test a valid majority without RedTeam, missing service without lawful substitution and an unauthorized injunction. |
| AP06 / N02 / N07 | Keep issuance available while the client refuses both roster challenges. Fix a valid R with earlier endpoint acceptance. Test valid destinations and a healthy but empty pool. Try at hours 0, 24 and 48 for ordinary merits, or 0, 6 and 12 on the critical track. Verify the full additional veto window. Run [both critical draws](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#schedule) to K at hour 122. At 182 refuse K without fallback. In a separate run without any earlier endpoint acceptance refuse I2. |
| AP06, refusals | Reject two attempts, a last start one tick early, same round, a replay after restart, prior roster authority still in time, an outage, forged evidence or common control. A direct success ends the attempt sequence. Have the advocate exercise a veto, replace the seat and reject a second veto. In a separate run race the returning party and advocate for one veto. Allow the returning party to veto after an early decline while time remains. |
| AP06, inactive advocate | Time out missing acceptance at V from appointment and a missing required response at the veto cutoff. Verify an independent replacement, fresh acceptance and full V. Reproduce K at hour 135. Reject the old response after restart. Check a veto just before hour 111, a spent veto on redraw and no appeal clock. With no mandate, no alternate or a second timeout, verify blocked seating, complaint retention and independent referral. No waiver or extension of C. |
| AP07, objection | Serve J's representative directly and the absent person through the advocate. No appeal clock. Deliver an incomplete notice, then obtain the person's receipt of a complete one. Allow at least 14 days from that receipt. Uphold a roster objection, set aside the ruling, correct dependent measures and rehear independently. Serve the new ruling. Preserve appeal rights without a fresh count or sanction deadline. Do not recover erased data. |
| AP06 / AP07 | Replace one seat, then exhaust alternates and redraw that seat. Preserve spent vetoes and prior objections. Restore one veto per party only on authorized full dissolution. Repeat on appeal. Refuse an undersized panel, a contributing reviewer under a new key and an unscreened fallback after union erasure. |
| AP07 / N07 | After X1 expiry continue using verified filing material. Reject another appeal's address, a stale challenge and a receipt alone. Lose all keys and retain independent filing without release. |
| AP08 / N13 | Last possible use day −34, first finding day −29, acceptance commit and personal receipt day −9, crossing act day −7, appeal day 4. Even an authorized seven-day hold ended by day 3. Deliver the roster and ruling through fresh replies. Challenge merits only, so K on day 33 remains possible. Reverse on day 34 after projection erasure on day 15. Repeat with disputed binding and stay execution. |
| AP08 / AP04 | In the critical crossing reverse only day −21 after T. Days 0, 12 and 18 still qualify. Refuse K and observe no I2 even on correction at T + 1 h, after restart or on replay. Compare reversal before T (marker remains) and no prior reservation (I2 eligible). |
| AP08 / AP09 | Reverse before K, after K, and across a restart with one correction missing. Refuse stale approval. Erase tags and keys by D even on restore. No reconstructed finding, enlarged archive view or stale reapplication. |
| AP11 / AP13 / AP14 | Reproduce a protected draw in restricted audit. Separately expose its seed, proof or invitation in a public feed, reuse its blinded hash in another draw or inject a recognizable rationale, stable hash or unique release time. Detect it in the combined public and origin views. Require equal safe releases for the same public inputs and suppress revealing differences. |

## Open questions

P112-003 and P113-003 must independently validate the proposed proofs,
key separation, revocation, erasure and observer limits. If validation
requires new access, reopen the affected design before Schema Gate.
Live panel availability and community adoption remain outside J.

## Next actions

**Separate comparison requested, 2027-01-01.** For the
[P076-048 r2 proposal](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-transition)
compare X2 together with V4 and V5, independent filing,
correction, the current act limit and the original R and D
cutoffs under P112-001 r4. Record any new inference or changed
procedure with its owner before use. No extension of the r3
review or approval of the new profile is implied.

Use these dispositions in the [P051 tracker](../051-swarm-membership-and-reputation-bootstrap.md#alpha-private-execution-tracker).
Replay the order-sensitive cases in P112-002 and P113-002 before
freezing bytes. P051-021 checks the integrated path with the owners
of P112 and P113. No simulation or design comparison qualifies Alpha.
