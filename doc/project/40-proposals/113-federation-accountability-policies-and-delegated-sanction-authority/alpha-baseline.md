# P113-001 – Alpha accountability baseline

Status: **Design frozen, revision 4, 2026-12-16**. Synthetic jurisdiction only.

Based on:

- [Challenge 002](../../10-challenges/002-sybil.md)
- [P113](../113-federation-accountability-policies-and-delegated-sanction-authority.md#profile)
- [P112-001 revision 3](../112-nymosium/alpha-baseline.md#revision-3)

## Executive summary

Use one fixed `accountability-alpha.v1` policy for public Whisper.
Three independent reports can open review. For I2 require at least
three upheld findings in 30 days and a fresh finding for an act
after verified warning. Allow at most one reservation per person
and topic in any half-open 44-day interval within J. Topic-wide
withdrawal requires a new serious act, critical proceedings on
both merits and confirmation, and independent approval. Every
effect has a private challenge, a hard end and a correction path.

## Context and scope {#revision-4}

**Design decision, 2026-12-16.** Freeze the [fixed interval](#reservation-limit)
and disjoint I2 inputs proposed in Orbidocs `cadd5141` for J.
Use this revision with [P051-022 revision 3](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#retention-review)
and P112-001 revision 3 for P076-048 and P113-002. It supersedes
revision 2 for new synthetic runs. Keep earlier fixtures isolated.
Never reinterpret an earlier act, rebuild an expired marker or
replace an existing S/1 in place.

This decision fixes the procedure and logical acceptance vectors.
Signed bytes, independent review of proofs, implementation, adoption
and qualification remain open. No live jurisdiction follows.

### Revision 3 {#revision-3}

Orbidocs `15ece729` proposed erasure on a drop below three or
after 44 days, whichever came first. That made [less frequent
findings](../113-federation-accountability-policies-and-delegated-sanction-authority.md#cadence) eligible for more restrictions.
[Revision 4](#revision-4) drops early erasure.

### Revision 2 {#revision-2}

Orbidocs `45c51b1d` froze revision 2 with one reservation per
episode. Its marker could outlive every contributing finding.

### Revision 1 {#revision-1}

Revision 1 is preserved at Orbidocs `1f295c66` with its original
inputs at `efffb956`. Revision 2 changed I2 issuance, correction,
service, veto continuity, appeal and publication rules.

### Sources for the test profile {#sources-for-the-proposed-profile}

| Source | What this profile preserves |
| --- | --- |
| [P112 jurisdiction](../112-nymosium/alpha-baseline.md#jurisdiction), [matrix](../112-nymosium.md#knowledge-matrix), X1–V4 and [clocks](../112-nymosium/alpha-baseline.md#clocks) | One F, J, 21 roles, 13 fields and all original cutoffs. The same view revision and digest bind accountability and review. No additional cleartext joins. |
| [IUB §4.2](../../../normative/50-constitutional-ops/en/IDENTITY-UNSEALING-BOARD.en.md), [ADP §§3–4, 7–9](../../../normative/50-constitutional-ops/en/ABUSE-DISCLOSURE-PROTOCOL.en.md) | Authorize recording, enforcement and disclosure separately. Only U1 with both scopes `none`. No identifying deposit or release. |
| [Procedural reputation §2](../../../normative/50-constitutional-ops/en/PROCEDURAL-REPUTATION-SPEC.en.md), [P051](../051-swarm-membership-and-reputation-bootstrap.md#private-execution) | Authenticate each finding. Keep counting private, scores in shadow and case correction separate from effect application. |
| [Panel Selection §§3–11](../../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md) | Apply the full draw, conflicts, party challenges, replacement and independent appeal rules. Use §7 windows even where §13 lists smaller minima. |

## Decisions for the test jurisdiction

### People and authority {#authority}

Reuse F's single Responsibility case service, separate execution owner,
selector, projection, standing verifier and P112 custody quorum. Pin
their independent controllers, including recovery. Custody requires two
of three independent shares and grants no power to decide a case.
Policy signers have no case mandate. Name a responsible person for
every decision, including application of the automatic rule. Under the
[draft Constitution, X.10 and XVI](../../../normative/40-constitution/en/CONSTITUTION.en.md)
record both modes and their reasons. Use justice for accountability,
care for assistance and normal operation for the fixture. Urgency
does not declare a system crisis. Document why a narrower step
cannot suffice and when repair, correction or expiry ends the need.
Restore eligibility subject to other live limits. Never revive a
withdrawn credential.

- Assign separate Triage, Evidence and RedTeam officers. Triage checks
  admission and urgency. A merits panel decides one act. Evidence and
  RedTeam must independently co-sign each case-specific U1 instruction
  after recusals, including purpose, executor, permitted use and expiry.
  A valid opening permits only that use. The case execution owner
  issues a separate instruction under the rule. Effect execution
  verifies authority and applies it. The owner checks the receipt.
- Apply ADP §4 to every S3+ sanction. For the individual notice
  require Evidence and RedTeam at origin to co-sign independently
  of any cumulative decision. For I2 require separate, independent
  Evidence and RedTeam co-signatures on the exact instruction within
  the case execution owner's view. They check authority and scope
  without receiving the act, threshold result or prior findings.
  Never call back to the origin or waive a required signature.
- For I3 require both the independent confirmation vote
  and ADP co-signatures. Assign fresh Evidence and RedTeam roles within
  that panel before the vote. Both must approve the exact measure in
  the confirmation view. Replace a recused officer with a qualified
  alternate and recheck both requirements. Origin officers never
  see the threshold.
- Use three disjoint pools of ten eligible people for the current
  merits, confirmation and appeal draws, plus an independent standby
  pool of ten for an unavailable or implicated body. Count these
  capacities **after** exclusions. Require active membership, completed
  bootstrap, IAL3 or higher and the §3 procedural floor of 0.6. Supply
  synthetic eligibility facts. Never operationalize a shadow score.
  Require at least five valid commitments and five reveals per draw.
  Seat three plus two alternates. All three must participate and at
  least two must vote yes. Preserve stricter co-signature rules.
- Screen the complete pool, alternates, observers and appeal reserve
  using [P112 exclusions](../112-nymosium.md#exclusions). For cumulative
  confirmation and its appeal exclude all contributing adjudicators
  and the current deciders across keys. Exclude prior service in the
  same case and implicated controllers throughout. Freeze an independent
  appeal reserve before approval. Recheck at use. After union erasure
  only the proven screened reserve is available for that decision.
- For the test dispute the affected person and an independent procedural
  representative for J each have one unconditional, reasoned veto per
  constituted panel. Serve procedural aliases through protected channels.
  Filing a report gives no seat or cumulative case notice. Preserve
  every additional party's rights where applicable. Apply the
  [veto clock](#veto) to each party. Missing votes never count as
  approval. The representative challenges only a blinded roster. No
  additional finding, threshold, effect or linked identifier goes
  to that role.
  Never contact an origin to exercise a cumulative veto.

#### Veto opportunity in J {#veto}

For each composition give every party the procedural roster, grounds
for recusal at category level and a protected way to veto. Use
[X1](../112-nymosium.md#return-pool) for initial service to the affected
person. An appeal can use [verified replies](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#continuation).
Verify [U1 in separate views](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#authority) for each opening.
Before the merits draw require independent U1 authority for this
procedural purpose under the same S2/E2 minimum, conflict and
two-role checks. It permits neither recording guilt nor applying an effect.
Never rely on the prospective ruling for that authority. Require a
fresh authorized dispatch for confirmation. Use separate Evidence
and RedTeam officers in the execution owner's view for that instruction.
No origin callback or dependence on a panel yet to be seated.

Bind each procedural U1 instruction to one proceeding, roster revision,
purpose, audience, dispatch nonce and deadline through [separate views](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#authority).
Keep roster details local to the owner.
Require fresh approval for every new attempt and every changed roster,
even during an earlier authorization's validity. Use a new nonce
for each attempt and a fresh destination for each new send. Only
an [exact retry](../112-nymosium.md#retention)
may reuse the same proof. It never counts as another attempt. Preserve
all opening cutoffs.

X1 authenticates a pooled destination. Its signature alone proves
no dispatch. Require independently verifiable acceptance of the
encrypted challenge by the participant's receiving endpoint before
the dispatch and destination expire. Bind that evidence to the exact
envelope, audience, nonce and roster revision. A local enqueue or
relay acknowledgment is insufficient. Verify equivalent dispatch
to the representative's authorized procedural endpoint. Provide the
full response window at the endpoint without retaining a dispatch
grant or extending pickup. If direct service fails, withhold seating
unless the [due service procedure](#due-service) succeeds. Without
a mandate record the block, preserve the complaint and refer it to
independent oversight. Oversight cannot seat the panel by exception.

In J start the common veto window V at the last verified acceptance
for all parties, including any duly appointed substitute. Allow the
full 48 h (ordinary) or 12 h (critical) even on early responses.
Accept a reasoned veto until the exclusive cutoff. On expiry record
waiver of an unused veto for this roster only after direct service or
the substitute's express decision to decline. A valid veto
requires replacement. On any roster change invalidate earlier dispatch
proof, serve every party and restart the full window for unused vetoes.
A waiver lapses with that roster. An exercised veto stays spent through
substitutions and partial redraws. Preserve conflict objections. Only
a lawful full dissolution under §10.4 restores all parties' vetoes.
Apply [§6.4](../../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md#veto-budget)
independently to merits, confirmation and appeal. No restart extends C.
No waiver substitutes for a vote, hearing, finding notice or the
participant's confirmed receipt that starts the appeal clock.

#### Due service when the person is unreachable {#due-service}

J authorizes [substitute service](../../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md#due-service)
for the affected person's **roster challenge only**, separately on
merits and I3 confirmation, including the critical track. These steps
cannot substitute for appeal service, receipt of a finding, consent,
a vote or a right to inspect evidence.

1. For the same roster require three independently evidenced failures
   in distinct five-minute P112 rounds. Start the last at least V
   after the first. Close each attempt before counting it. Direct
   acceptance before appointment ends the absence path.
2. Count a verified lack of a current descriptor at an authorized
   lookup or a verified attempt to a live destination without acceptance
   by expiry. Require independent evidence of healthy delivery and
   complete processing for each round. Withhold on an outage, expired
   authority, substituted proof, stale send, uncertain time or missing
   evidence. Silence or the sender's log alone proves nothing.
3. An independent officer may sign a reasoned finding of unreachability
   for this roster only. Require a second, independent conflict-screened
   advocate for the person, separate from J's representative. Use the
   [blinded service checks](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#service-checks). Missing
   independence, attestation or advocate acceptance blocks seating.
4. Verify acceptance of the blinded challenge by the advocate before
   starting V. The advocate can exercise the person's remaining
   veto with reasons or explicitly decline. Require a
   response during V if the veto remains available. On silence
   [replace the advocate](#advocate-replacement). Never count failed
   attempts toward V or treat absence itself as waiver.
   On verified return before cutoff the
   person controls the remaining opportunity, even after an advocate's
   early decline. Serialize handover and use. No second veto or reset.

Keep direct participation available. Hear the parties who appear,
consider all submissions and require independent adversarial review
even in absence. A completed hearing may then proceed to a reasoned
ruling without the absent party. Never infer fault or urgency from
absence. Only the person's own endpoint can satisfy the [earlier
notice prerequisite](#notice-acceptance). Apply [review of service](#redress)
on return.

#### Replacing an inactive advocate {#advocate-replacement}

Use V (48 h ordinary, 12 h critical) as the acceptance timeout from
appointment. Once served, require the decision within the applicable
window if a veto remains. Missing acceptance or a required response
at its exclusive deadline blocks seating. Record the lapse, expire
that appointment and reject late replies even after restart.

J allows one replacement per party and roster. Recheck the roster,
absence evidence, mandate and conflicts. Appoint a fresh independent
advocate with a new nonce and verify acceptance anew. If the common
window never began, start it at the last acceptance. Otherwise allow
a full V from replacement acceptance for the represented party.
Keep the other party's closed window and all spent vetoes intact.
Changing the advocate alone does not change the panel. On timely
return the person still controls the remaining veto.

Count all delays against C where applicable. If replacement fails,
including a second timeout, record blocked seating, preserve the
complaint and refer to independent oversight. No waiver, shortened
window, deadline extension or authority to decide by default.

### Evidence and time {#evidence}

Use one public topic W with exact contexts W1 and W2, and control
topic Z. Admit only verified public acts. Use the earliest independently
authenticated publication of the exact signed act under the admitted
[P015 time profile](../015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md)
as A. Require the original publication evidence, lineage and clock
bounds. A claimed author time, later observation, relay, report or
replay cannot move A. If evidence conflicts or uncertainty straddles a
boundary, withhold escalation. Use elapsed UTC time, 24-hour days,
and half-open effects. Test one tick on both sides of each cutoff.

| Event | Decision in J |
| --- | --- |
| Alarm | Require three admissible reports from three independent origins on the same act. Deduplicate, exclude interested or conflicted sources and count a coordinated cluster at most once. Require three remaining clean origins. Unresolved contamination goes to blind review without counting the disputed support. |
| Urgent protection | One evidenced serious report can go directly to independent triage. For a documented immediate risk the local moderation owner may authorize one reversible hold on that item for at most two hours from approval under a separate mandate. Record grounds, notify privately, allow immediate challenge and repair. Lift on earlier clearance. No renewal, U1 authority, finding or escalation credit follows. |
| Ordinary publication abuse | For this test use unauthorized publication of protected contact details with demonstrated harm to a person. Require proof of the applicable duty, breach, harm and authorship, a merits ruling, at least S2/E2 and the independent U1 checks. Use synthetic material only. |
| Serious publication abuse | Require independently evidenced severe harm or significant ongoing risk from a new act, e.g. targeted retaliation exposing a protected reporter. Require S3/E3 or higher, an auditable trace, adversarial review and fresh U1 authority. A pattern or prior sanction alone cannot qualify this act. |
| Outside the rule | Disputed truth, downvotes, poor scores, a complaint alone, missing authority or unverified attribution supply no count. Preserve local protection and protected reporting, including against an implicated operator. |

### Counting and scope {#counting}

Count once per original act across nyms, keys, contexts and relays in
the same F, J, private subject, topic and rule family. Do not combine
topics or federations. Count adjudicated publication abuse, never raw
Whisper sources. Keep source counts separate by context, audience and
epoch. At a shared instant process due expiries first, then apply
corrections and findings in the projection owner's committed order.
This order cannot establish prior warning.

1. At each qualifying finding commit T, exclude entries outside
   `(T − 30 days, T]` from the count before inserting the new finding.
   Erasure follows the separate 44-day deadline. Send a private
   finding notice with a duty to correct and review rights for each.
   The first is `notice` (I1). Keep the merits view and local remedy
   independent of history.
2. At T the private projection chooses one route using the table
   below. Bind the choice, finding and policy revisions to the same
   snapshot. A retry cannot reclassify the act. A missing or
   inconsistent urgency assessment for a serious finding blocks both
   routes pending review. Never infer ordinary urgency from silence.
3. For each fresh finding on the I2 route, require at least three
   findings including this one in the window at T. Require [prior
   warning](#notice-acceptance) for at least one earlier finding
   still counted. Test `t_accept < A` only for the act decided at
   this T. Require no live I2 marker and no pending or active
   competing measure in scope. A failed check skips this finding.
   Refer unproven delivery for review. Delivery, replay and
   correction cannot trigger a decision on an old act.

**Reservation.** At the first qualifying T atomically reserve one
I2 decision and set the [marker](#reservation-limit). Serialize by
finding commit order. Freeze exactly three inputs for correction
and exclusions, even with more findings in scope. Use the current
finding, the prior finding with the earliest qualifying acceptance
commit and the oldest other prior finding still counted. Break
selection ties by finding commit order. Keep the choice private.
A later finding cannot replace these inputs or restart the issuance
window.

**I2 issuance.** Require `T ≤ R < T + 24 h` in committed order.
A shorter authority or evidence deadline controls. At R verify the
original snapshot, corrections, uninterrupted authority, required
co-signatures and absence of a competing term atomically. Apply
`restricted` once for 24 hours from R. Return the original R on
exact retry without restarting the term. Missing the issuance
deadline permanently closes that authorization.

#### Reservation limit {#reservation-limit}

For the same private subject, topic and rule family in F and J,
the marker blocks another I2 reservation throughout
`[T, T + 44 days)`. T is the commit of the reserving finding.
Use its original [P112 matrix R deadline](../112-nymosium/alpha-baseline.md#clocks).
The restriction decision R, if issued, has a separate clock.

**Audit invariant.** In this scope each finding and its warning
can support at most one I2 reservation. For consecutive reservations
at T and U, `U ≥ T + 44 days`. Every input to the second has an
original finding time in `(U − 30 days, U]`, strictly after
`T + 14 days`. The first three inputs are all at or before T.
A later acceptance, redelivery or rehearing cannot move the finding
into a new window. Verify [disjoint inputs](../113-federation-accountability-policies-and-delegated-sanction-authority.md#disjoint-inputs)
from the time bounds without retaining a history of used inputs.

Keep the flag until that deadline even if the count falls to zero,
the finding is reversed or issuance fails. Aging, correction, retry,
key rotation and later findings neither clear nor renew it. Retain
no invalidated input for its sake. The flag prevents a second I2
reservation. It grants no power, supplies no count and cannot prevent
an independently justified I3 referral.

Aging after T leaves a pending reservation on its original snapshot
and deadline. Invalidation of a required input defeats that decision.
Neither outcome queues a future restriction. Erase the flag at cutoff
before processing a simultaneous finding. Require a fresh eligible
finding to reserve again. Never reconsider a skipped act.

For recovery verify [current marker state](../113-federation-accountability-policies-and-delegated-sanction-authority.md#marker-order)
in the protected projection. Its fixed expiry, or verified absence
of a live marker, suffices for this check. No history of count changes
is needed. Separately verify the live count, prior warning, pending
decisions and effects. If freshness or the order relative to cutoff
is uncertain, withhold I2 pending review. Uncertainty cannot extend
retention. Keep expiry, appeal and repair available.

#### Route selection and correction

**Corrections only reduce authority.** Recheck the premises of the
route committed at T. Never rerun route selection. Invalidating R
cancels a dependent referral or ends its quarantine. It cannot create
I2 or turn a referral into an I2 reservation. Keep the merits remedy separate.

| Route at T | Consequence |
| --- | --- |
| Non-serious finding | Apply the count, warning and reservation checks for I2. |
| Serious finding with either assessment missing or inconsistent | Withhold both routes for review. |
| Serious finding with both assessments verified and at least one ordinary result | Evaluate I2. Never start I3 on a mixed track. |
| Serious finding with two [critical assessments](#schedule) | Check the latest prior R. If it qualifies, refer only to I3. If verified evidence rules out a qualifying R, evaluate I2. If unresolved, withhold both routes. |

For I3 take only the latest R committed in scope before A. Require
`R + 24 h ≤ A < R + 30 days`, a still-supported basis and an unused R.
Never fall back to an older R. If both tracks are critical and the
prerequisite cannot be determined at T, withhold both routes and
refer for review. A gap in proof cannot establish absence of R.
Later repair cannot select a route retroactively. A verified reversal
before T can establish ineligibility of the latest R.
At K recheck the complete basis, clocks, critical track and
authority. Atomically consume R with the first valid K. Only then
apply `quarantined` for 48 hours.
A failed attempt leaves a still-valid R available for another act
on its own clock. After K commits, replay returns the same decision
and no other act can reuse R, even after expiry. Serialize contenders.
Reject overlapping or queued terms. A finding while a prior term
or reservation blocks I2 cannot extend it or queue a later effect.
The I3 route is independent of the I2 reservation marker. Never
use an I3 referral as an I2 candidate, even if confirmation fails.

Both effects deny new public submissions to W, directly or via delayed
delivery. I2 preserves existing influence. I3 also withdraws current
influence throughout W, including W2 after an act in W1. Preserve
historical verification. Check at producer, Agora and independent
consumer with the P112 five-minute cadence and 15-minute outer bound
from R or K. Respect each original expiry even on late application.
Refuse activation if the withdrawal bound cannot be met. For AP06
publish fresh test contributions by the same subject
in W1 and W2 an hour before K, within an epoch lasting past K + 15 min.
Their certificates have expired by K. The serious act at day 29 has
already left its own epoch. Do not use it to prove withdrawal.

#### Prior notice for I2 {#notice-acceptance}

J explicitly adopts endpoint acceptance under
[ADP §7.6](../../../normative/50-constitutional-ops/en/ABUSE-DISCLOSURE-PROTOCOL.en.md#prior-warning).
J never skips `notice`. Preserve the separate §9 filing rule.

For every finding the owner signs the complete notice, including the
finding and revision, allegation, permitted evidence, reasons, duty
to correct, remedy, appeal period and protected reply path. After
substitution include the [roster objection material](#redress).
Verify completeness and bind the signed notice to the exact
encrypted envelope. Require authenticated acceptance by
the person's authorized endpoint, bound to that envelope, audience
and fresh dispatch nonce while the destination and authority are live.
A send, queue entry, relay acknowledgment, X1 proof, roster challenge
or advocate's response cannot meet this test.

Use the same [private check](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#notice-proof)
on every finding. Let `t_accept` be the authenticated time the private
projection first commits verified acceptance for this notice revision.
Replays and repeat delivery leave it unchanged. A claimed delivery
time cannot move it back. Compare it only with [A](#evidence) of the act decided
at the current T. Require the latest possible
`t_accept` to precede the earliest possible A. Equality, overlapping
clock bounds or acceptance between A and T cannot qualify. Keep the
30-day count and route selection at T and the issuance limit from T.

No reading or separate personal confirmation is required for I2.
Only [confirmed personal receipt](../112-nymosium.md#notice-and-standing)
starts the appeal period. Endpoint acceptance alone proves neither
receipt nor standing.

### Two independent proceedings {#schedule}

J adopts the [Entrenchment Clause §3.3](../../../normative/50-constitutional-ops/en/ENTRENCHMENT-CLAUSE.en.md)
criterion for `critical` review, "delay may cause irreversible harm".
Triage records which harm and why. Evidence and RedTeam independently
attest the assessment before merits selection and reassess at T for
possible confirmation. Supply both signed results with **every**
serious finding, including ordinary results. Bind them to this act
and time without consulting history. A change of track requires a
reason. No selective callback. Neither severity, prior findings nor
a short remaining budget proves urgency.

**In J, I3 requires two critical proceedings.** This is a policy
choice. The full draws alone take 216 h for two ordinary tracks,
130 h for mixed tracks and 44 h for two critical tracks. Adding
the example's 52 h outside selection gives 268, 182 and 96 h.
A faster mixed case might fit C arithmetically. It still takes
the I2 route. Confirmers must independently sustain urgency.
If it lapses after referral, withhold I3 without switching routes.

| Step | Ordinary | Critical |
| --- | --- | --- |
| Conflict declarations, commit, reveal, veto | 24 + 24 + 12 + 48 = 108 h | 4 + 4 + 2 + 12 = 22 h |
| Deliberation available from seating | 30 days | 7 days |
| Replacement extension | 7 days | 2 days |

For this fixture a panel may finish early after a complete hearing
under [the service rules](#due-service) and a reasoned vote.
Never require an early ruling or shorten a protected window. The
seven-day **confirmation limit** C runs from A irrespective of
review time. An unfinished proceeding continues for review and repair
when C expires. It can no longer authorize quarantine for that act.

**AP06 success trace.** Set A to day 29 from R. Use the full windows
below, including separate conflicts and challenges for each draw.
Times are hours after A.

| Elapsed | Required event |
| --- | --- |
| 0–2 | Verify publication, urgency, intake and procedural U1 authority. |
| 2–24 | Merits selection. Verify last dispatch at hour 12, then allow the full 12-hour veto window. |
| 24–48 | Hear both sides. Obtain the merits ruling, U1 approvals and authorization to record. Commit T with the fresh urgency assessment at hour 48. |
| 48–50 | Process the private referral from T and screen the full confirmation pool and appeal reserve. |
| 50–72 | Independent confirmation selection with fresh positions. Last verified dispatch at hour 60, veto through the next 12 hours. |
| 72–96 | Complete the hearing, vote and co-signatures. Recheck authority, evidence, remaining time and roster proof. Commit K at hour 96, day 33. |

Require `A ≤ K < A + 168 h`. The trace assumes timely dispatch at the
draw boundaries. Any dispatch delay consumes the remaining budget.
Keep legitimate replacement extensions, redraws and vetoes even if
they make approval too late. Test one veto with a valid alternate,
then an exhausted reserve, a delayed report, lost quorum and a
replacement pushing K to exactly hour 168. Only timely complete
approval can pass. Retain the independent [day-37 tests](../113-federation-accountability-policies-and-delegated-sanction-authority.md#late-act-vectors).

**AP06 without direct acceptance.** Replay both critical draws with
healthy rounds and an unreachable participant. Keep R and its earlier
endpoint acceptance fixed. Start merits attempts at hours 12, 18 and 24.
After the last attempt expires, attest absence and verify advocate
acceptance at hour 25. Close V at 37. Finish merits at 61. Screen
through 63. After the next draw's first ten hours, try at 73, 79
and 85. Complete fresh certification and service at 86. Close V at
98 and commit K at 122. Use distinct advocates. Both expressly
decline a veto. Complete both hearings. A further 60 h would put K
at 182 and bar I3. Do not extend C. Move the fresh W1 and W2 inputs
with K.

**AP06 with a silent advocate.** Keep the same merits trace. Let the
confirmation advocate accept at 86 and miss the response cutoff at 98.
Reject a reply exactly at 98. Verify the alternate's appointment and
acceptance at 99. After an express decline, close the full V at 111
and commit K at 135. Reject the old advocate's reply after restart.
Keep the other party's window closed. Repeat with a reasoned veto
by the new advocate just before 111. Replace the panelist, serve both
parties again and reject another veto from the represented party.
Neither response confirms a finding or starts an appeal clock.
Repeat with no initial acceptance for V from appointment. Start the
common window only on verified service to all. Test an unavailable
alternate, a second silence and K exactly at 168. None allows approval.

#### Protection pending a ruling {#interim}

The two-hour local item hold cannot be renewed. In the example, from
hour 2 to seating (hour 24 or 37 in the traces) rely only on local protection
such as recipient filtering, blocking and protected assistance. They
cannot continue the expired hold or withdraw topic-wide influence.
The harm may remain visible elsewhere.

J does not confer constitutional jurisdiction on the merits panel.
A separate competent constitutional panel may act under Entrenchment
§3.3 on a challenger's reasoned request. Require two of three drawn
members within 48 hours **from request**, suspension of the challenged
action only until the full ruling or earlier expiry, and an Article XIV
exception record with reason, risk level, owner and expiry. No such
mandate is enabled in J. Test refusal in J even with two merits votes.
Neither a request nor an injunction supplies I3 authority or resets C.

### Redress and protected actions {#redress}

**Floor.** At intake, during either effect and after key loss, allow
private inspection, notices, reporting, objections, appeal, correction,
export, exit, access to the rules, basic consented communication,
orientation, emergency and care access with the protected compute
minimum. Test W reads and Z publication under ordinary admission.
If the ordinary route is unsafe provide an isolated equivalent.
No effect grants contact consent or disables independent oversight.

**Notice and standing.** For initial service use [X1 and the return pool](../112-nymosium.md#return-pool)
and [P051 recovery](../051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery).
Verify the exact destination and dispatch proof before encryption.
Only personal receipt confirmed under P112 starts the 14-day
filing window. Preserve longer rights. Reissue never shortens it.
Use a fresh challenge and independent standing check. On device
loss before delivery, start from the private refusal alone while
the effect is active. After expiry or correction reject the old
reference. Accept a protected filing at J's independent oversight
desk even without a reference or old key. Verify continuity and
standing privately before releasing anything. If proof is unavailable,
record the filing, preserve review and withhold disclosure.

For later exchanges bind a fresh reply address to verified standing
under [P051-022](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#continuation). Require control at the
original authorized exchange and again for the specific reply.
No further X1 opening. No stored case reference at the verifier.
Keep the original D even on reissue or replacement. Never convert
a missing proof into a waiver.

**Appeal size.** Apply [P051 §16](../051-swarm-membership-and-reputation-bootstrap.md#appeal-size).
Require three independent voters per challenged determination in J,
including automatic I2. Take the union of exclusions for cumulative
review. Do not sum panel sizes or let a reserve lower the floor.

**Challenge to the roster.** On return privately give the person
the service basis, roster, substitute's response, objection route and
ruling. The filing period of at least 14 days starts only on their
confirmed receipt of the complete notice. Accept earlier objections.
Review service and composition independently. If upheld, set aside
the affected ruling, correct dependent measures and hear the matter
again before a fresh panel. Preserve spent deadlines, including C.
A rehearing of an already counted act revises its original finding.
It is never a fresh insertion at T. Preserve the original counting
and erasure cutoffs. Neither a new panel nor a new ruling reference
can reserve another I2, refer that act again or revive a cancelled
effect. Give the new ruling its own notice and appeal opportunity.
After erasure preserve independent repair without rebuilding links.

**Views.** Apply [P113 appeal views](../113-federation-accountability-policies-and-delegated-sanction-authority.md#appeal-views).
A single-finding panel can see that act under D. A proportionality
panel gets the rule, stage, measure, local review reference and transient
predicate. Even with consent it receives no act, recognizable excerpt
or digest, nym, exact context, case chronology or original identifier.
For AP07 allow only appellant-selected, standardized grounds for a
private recheck (e.g. disputed independence or missing notice). Strip
duplicates and order. Omit counts, free text and identifying detail.
Preview the exact fields, audience, linkage risk and cutoff. Require
fresh consent after any change. Declining still permits full review.
Apply the same limits to logs and copies. Clear threshold plaintext
on return from each check (matrix T). A tally or screening receipt cannot
serve as a retained copy of the signed predicate.

**Stay and transfer.** A filing alone leaves a supported effect on
its original clock. Stay execution on contested binding, loss of an
independent hearing, or a required procedural stay. End unsupported
effects. Resume only by current authority within the original term.
Preserve separate protection. Use the screened standby pool on recusal
or operator implication. Record the disposition of each Panel Selection
§8 tier. Tier 1 is inapplicable because J fixes the 0.6 floor. Tiers
2 and 3 lack an allied mandate. At Tier 4 J's independent oversight
desk seeks an authorized inter-federation governance panel from at
least three federations. No transfer relaxes exclusions or view limits.
Require an authorized recipient's acceptance. Otherwise record
`AppealBlocked`, retain filing and recheck daily. The desk cannot
decide merits. No confirmation during blockage.

### Correction across erasure {#correction}

At R the live projection verifies the rule revision, original T,
commit order, three qualifying inputs and the private proof that
`t_accept < A` for the act decided at the reserved T. Bind it to the
original notice and act revisions and the resulting decision.
A later acceptance cannot replace a missing premise.
Preserve only a decision-specific validity witness in the case
execution owner's D evidence. **The correction witness contains no
matrix field.** Never archive the signed threshold predicate, its
plaintext inputs or a decryptable snapshot. A private recheck at K
must validate R and the new serious finding. Bind K to that exact R.
Neither the exclusion union nor the separate ADP §8 archive can
supply this proof or extend access.

**Feasibility sketch for P113-003.** Test the following construction
against [P112 revision 3](../112-nymosium.md#knowledge-matrix).

1. Use the live projection's authorized keyed finding digests, with
   their revisions and verified ordering result. Do not copy A or
   acceptance times into the witness. At R pass only the three opaque
   inputs selected at T into an isolated operation. Keep raw references at
   origin. Never store an extra sealed copy in the projection. On every
   authorized correction the original digest must be reproducible under
   the same scoped derivation within the relevant D limits. Require
   independent key custody and continuity across rotation.
2. At the P112 finding reference key service use a fresh key per
   decision revision in a separate `decision-correction` domain to
   tag those inputs. Authenticate a shuffled, padded fixed-size set
   against the original decision commitment. Keep keys, input order,
   counts, times and comparable identifiers out of the owner's copy.
   Expose no references, grouping or stable key slots to the service
   operator. Clear working data on every exit.
3. Feed authenticated corrections through the same P051 outbox.
   Match the superseded digest under each live decision key in a bounded
   private check. No caller-selected probes, origin feedback or
   retained index. Only effect execution gets a transient validity
   result (matrix T). Return only authorized commands and receipts to the
   case execution owner. Fence approval on complete correction
   processing through the commit snapshot. Retry on revision change.
4. Erase keys, tags and recoverable copies at the earlier of purpose
   end and that decision's D cutoff (90 days). K cannot renew R or
   a premise's D. The 24/48-hour instructions expire independently.
   Reject any construction requiring a new view, a copied projection
   digest, post-erasure recount or longer retention.

Recheck the **original** three inputs, including notice and ordering.
Invalidating one defeats that decision. No other finding, even one
counted at T, can replace it. Invalidate dependent screening and
decisions, withdraw only affected P018 sources, verify receipts, notify
and repair even after effect expiry. If current proof is unavailable,
withhold escalation and end any unsupported measure.

| AP08 run | Required result |
| --- | --- |
| Findings at days −29, −10 and 0. For the first finding commit verified acceptance on day −9. The act decided on day 0 occurred on day −7. T and R fall on day 0 | Erase the oldest projection entry on day 15. Independently validate R at K on day 33. Do not query origins or restore that entry. |
| Timely merits appeal of the first finding, last possible use day −34, confirmed notice and standing exchange day −9, filing day 4, reversal day 34 | Even a seven-day hold ended by day 3. Use fresh [verified replies](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors) for the appeal roster and ruling. With no stay, admit K on day 33. Correct R and the running quarantine, leave an unrelated source intact. Repeat with reversal before K. Refuse K and observe no I2 for the referred finding. |
| Swap witnesses between decisions or replay an invalidated revision | Reject substitution and stale evidence. In two isolated fixture runs reuse one synthetic input under distinct decision keys. Require different tags and no lookup or count at the owner. Never authorize overlapping I2 inputs in one history. Recover no key or tag from backup at D. |
| Missing proof after restart or a missing correction in transit | Never infer validity from silence. Withhold an unverified effect. Require current readback before claiming correction. |
| Filing-clock input only, valid receipt on day 85 if independently available | On day 90 erase that decision's D evidence. A filing on day 98 still reaches independent redress. Record the evidence gap and provide repair without renewed access. |

Repeat with contested binding and stay execution. The day −29
decision's D expires by day 61. The filing cannot extend that limit.
After expiry accept a filing but refuse reuse of its proof.

For AP08 also use the [critical crossing](../113-federation-accountability-policies-and-delegated-sanction-authority.md#route-vectors).
On day −8 accept a merits appeal of the day −21 finding with no
stay. Reverse just that finding on day 19, after T on day 18 and
before the planned K on day 20. This invalidates R from day 0 but
leaves days 0, 12 and 18 intact.
Cancel the referral, refuse K and observe no rerouting. Repeat one
hour after T and after restart. If correction invalidates R **before**
T, select the I2 route at T. In both runs the day-0 marker blocks
a new I2 until day 44. Verify the route inside the protected check.
The absence of a second restriction alone cannot distinguish them.

Never manufacture the day-85 receipt from expired X1 material.
Repeat with no receipt at all. The filing right remains open. Apply
the earliest applicable cutoff to each input. A pending review,
later decision or restore cannot renew projection retention, D
access or opening rights. Never shorten the 14-day filing guarantee.

### Oversight {#oversight}

In protected proceedings publish the rules and safe aggregate results
under [Panel Selection §9.3](../../../normative/50-constitutional-ops/en/PANEL-SELECTION-PROTOCOL.en.md#protected-publication).
Keep individual draw seeds and proofs, rosters, pseudonyms, dates,
hashes and rulings private. Preserve restricted verification of the draw.
Test all release channels together, including report timing.

Use disjoint UTC calendar months by event commit, a 30-day delay
after month end and a minimum of five distinct cases or demands
per published cell, according to the series. Use the [P113 categories](../113-federation-accountability-policies-and-delegated-sanction-authority.md#oversight).
Count one case per category and month. Count external
demands once per demand, state and month (received, challenged,
fulfilled), including overlapping states. Count a compelled release
as a separate incident once even when several offices were involved.
Use confidential aggregate inputs. No subject lookup or public
case-level data. Require independent oversight outside the implicated
operator, alternate protected intake and an accepted handoff.

Suppress small groups including zero and any complementary cells,
totals or later releases permitting reconstruction. Check previous
releases and overlapping categories before publication. Withhold
the entire breakdown on doubt. AP14 tests 4 versus 5, a hidden 4
recoverable from 9 minus 5, a repeated demand changing state and
adjacent releases disclosing a difference of one. Recheck a notice
bar daily and notify safely as soon as permitted. Use synthetic
demands only. For AP15 use a refusal-only emergency test with review
due within 24 hours and safe notice within 48 hours of the request.
Record a missed deadline as an incident. Objection, absent reserve,
expired authority or failed delivery blocks release. Even complete
inputs confer no identifying release authority in J.

### Offline inputs for P076-048 {#offline}

These are logical vectors. Symbols stand for separate test identities,
verified artifacts and exact canonical digests. P113-003 owns encoding
and signature bytes. Reuse [N01](../112-nymosium/alpha-baseline.md#jurisdiction)
and [P076-048](../076-federation-identity-and-network-selector.md#nymosium-policies).
The test grant J1 authorizes two independent approvers A1 and A2
acting jointly for J. It predates the policy and is independently
verified against the admitted test instrument. No policy can appoint
its own approvers.

| Input | Fixed positive instance |
| --- | --- |
| Lineage and authority | F, preassigned Genesis identifier G, J, grant J1, mandate M revision 1. Policy organization O has three independent, consenting `sanction-policy` keys P1, P2, P3 in roster 1. Require two distinct eligible keys, outside root custody. |
| Time | Use UTC origin t0, a 365-day authority interval from t0, adoption at +1 h, `issued-at` and policy signatures at +2 h, pack approval at +3 h, effectiveness at +4 h and verification at +5 h. Expiry is exclusive at t0 + 365 days. Supply authenticated time, roster, withdrawal and control evidence offline. |
| Proposed body B | F, G, J, M/1, stream S, revision 1, no predecessor, predeclared `issued-at` of t0 + 2 h and effective time t0 + 4 h, expiry t0 + 365 days, profile `accountability-alpha.v1` and P113-001 revision 4 as reviewed in P051-022 revision 3, including its warning-before-act rule, fixed marker expiry at T + 44 days independent of count or outcome, deterministic three inputs, exclusive issuance limit, advocate replacement, veto continuity, appeal, witness, publication and expiry rules. |
| Adoption and policy | Both A1 and A2 approve the domain-separated digest of B under J1. The canonical policy payload P is B plus that adoption proof. P1 and P2 sign the exact P under the P104 policy domain. Signatures are detached. |
| Mandate M/1 | Pin J1, O, roster, purpose, validity and threshold above, fixed mode, S/1 and digest of P. Admit only the listed operations, limits, procedures, oversight and protected floor. Pin P112-001 revision 3 and the common P112 view digest. No delegation, onward delegation or ratchet. |
| Pack | Pin the four N01 documents including the digest of M/1 as `sanction/review-policy-ref`. Require independent P076-044 approval. Neither B nor P contains an enclosing mandate or pack digest. Only a later case binds all three digests. |

Run every row through Genesis G4 and CLI, loader and Responsibility
with the same offline bundle. G4 reviews prospective validity at the
proposed effective time before root signing. Preflight cannot activate
the policy. At import require authenticated pack approval as well.
Compare the same effective policy, role limits and rejection reason
after restart. Each listed alternative is a **separate** mutation.
Rebuild all unaffected proofs and enclosing signatures for semantic
faults. A failed check blocks the affected action and grants no power.
Keep a still-valid predecessor, filing, expiry and correction available.

| AP01 | Single variation from the positive instance | Expected decision |
| --- | --- | --- |
| 0 | None | Accept M/1 and S/1 at +5 h with only the declared powers. |
| 1 | Remove one root reference, duplicate one, omit an offline proof or mix federations | Reject an incomplete set, duplicate, missing proof or foreign authority respectively. |
| 2 | Change pinned bytes without updating the digest, or substitute the view digest only in review | Reject broken binding. Repeat N01 A–C, including shared recovery and missing V3 or V4. |
| 3 | Remove A2 approval or change B (including `issued-at` by one tick) under the original approvals with fresh valid policy signatures | Reject the adoption basis. |
| 4 | Use only P1, repeat P1, revoke P2 before signing, omit consent or use a root signature instead | Reject insufficient distinct eligible signers, missing consent or wrong purpose as applicable. |
| 5 | Replace J1 authority with an endorsement, or verify exactly at expiry | Reject missing authority or expired mandate. |
| 6 | Evaluate at +4 h minus one tick, then exactly at +4 h | No early activation. Accept at the inclusive start. |

| AP02 | Single variation | Expected decision |
| --- | --- | --- |
| 0 | Omit all four references | Valid unconfigured mode only outside Alpha. No accountable publication or sanction power. |
| 1 | Unknown mandatory operation, ambiguous overlap, delegated mode or unsupported ratchet | Reject unsupported or ambiguous policy. |
| 2 | Permit I4, extend I2 past 24 h, remove the protected corridor, allow R exactly at T + 24 h, create I2 on correction of a referral, treat a rehearing as a new act, treat an unverified R as absent, count a substitute or a queue receipt as earlier notice, compare acceptance only with T, allow equality with A, use an act not decided at the current T, evaluate only the rise to three, clear the marker on timeout, reversal, a drop below three or the 30-day count cutoff, time it from R, renew it on a later finding, retain it beyond T + 44 days, issue on erasure alone, use the marker to block I3, or let I2 withdraw prior influence | Reject excess power or a different reservation rule. |
| 3 | Permit 13 days to appeal, start on send or endpoint acceptance alone, allow recognizable acts in proportionality review, require a live X1 opening to file, publish a protected draw proof or ruling, retain a readable threshold at the owner or erase a valid union before day 37 | Reject weaker protection or inconsistent clocks. |
| 4 | Require four of three keys, share the selector with projection, reuse U1 on a new roster, count two attempts as due service, let J represent both parties, treat advocate silence as waiver, permit a second replacement of the advocate for one roster, shorten the replacement window, restore vetoes on a seat replacement, seat two appeal voters or exhaust the independent appeal reserve | Reject unreachable quorum, defective service or failed independence. |
| 5 | Present an otherwise authorized signed S/2 with M/1 unchanged | Reject an unpinned replacement. Never select by latest timestamp. |
| 6 | Use a properly approved successor pack pinning M/2 and S/2 with previous payload digest, fresh approvals and the same bounds | Accept prospectively. Retain the old rule and authority evidence for earlier acts. Recheck current authority before a new effect. |
| 7 | Starting from AP02 row 6, replay the old pack or omit required predecessor evidence | Reject rollback or incomplete history. Preserve historical verification. |
| 8 | Starting from row 6, shorten the reservation interval to 30 days minus one tick. Separately widen the counting window to 44 days plus one tick. | Reject either overlap even with fresh approvals. An interval equal to the window would avoid overlap but still fail J's fixed 44-day and 30-day bounds. |
| 9 | Starting from row 6, allow a new policy revision to reset a live marker, restart its clock or count an earlier finding from its notice or rehearing time. | Reject the changed time basis. The same scope must preserve the original deadlines across the transition. |

## Trade-offs

The fixed profile makes refusals comparable across implementations.
A veto, replacement or full hearing can defeat a critical referral.
J accepts that even a serious act may then yield only the merits
remedy. Correction cannot turn the referral into a new punishment.
Substitute service costs at least V per unsuccessful
draw before the actual veto window. An advocate may miss a conflict
known only to the person. Verified direct dispatch can also exhaust
an offline party's veto. Preserve a full hearing and an appeal based on
confirmed receipt. A broader appeal view would require a successor
to the P112 matrix. The narrow view preserves a private challenge
at the cost of a separate recheck.

Endpoint acceptance can support a 24-hour I2 before the person
reads the warning. Only personal receipt starts the filing period.
The strict ordering prevents retroactive warnings but sets no
minimum reading time. A later act can qualify without a new
threshold crossing. Early erasure on a drop below three would
allow restrictions every 11 days for one pattern of abuse while
a denser pattern would have to wait at least 44 days. A fixed
interval removes that incentive and avoids recording past drops.

A person who stops and returns within the interval keeps protection
against a second I2. The same applies after a missed issuance deadline
or reversal. The private flag can therefore outlast all live findings
within the original retention limit. Merits remedies and the separate
I3 procedure remain available. The 44 days separate reservations.
With R 18 hours after the first T and immediate issuance at the next
eligible T, the decisions can be only 43 days and 6 hours apart.

The check does not send A to the projection operator. Outcomes can
still bound A relative to known warning commits or the I3 act window.
In a sparse topic this may single out a public act. J accepts this
[inference risk](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#notice-proof) subject to N02/N08 review.

Refusal of every complete notice keeps the person at I1 with merits
remedies. It prevents a new R and thus I3 based on that R. Refusal
cannot undo an existing valid R. J accepts this limit to protect
unreachable people. Neither an advocate nor a condition on nym
issuance can replace notice.

## Failure modes and mitigations

Missing proof blocks the affected power. Preserve the underlying
complaint, independent appeal and bounded repair. Test the failure at
the decision owner and final consumer, including after a restart.
A simulated clock or an offline role declaration cannot demonstrate
actual independence, delivery or timely withdrawal.

## Open questions

[P051-022](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#decisions) resolves the procedure for J.
P112-003 and P113-003 must verify that the separate views, reply
proof and correction witness fit the stated authority and cutoffs.
If modeling contradicts the trace or needs a wider view, reopen the
affected design before freezing bytes.
No live jurisdiction, formal adoption or new disclosure power follows.

## Next actions

**Outside the frozen examples · 2027-01-01.** Compare the
[P076-048 r2 proposal](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-transition)
separately. Repeat AP01–AP02 with P112-001 r4 in both pins.
Test the original predecessor without extra powers and the
[separate positive transition](#j1-view-change). Preserve
marker deadlines, powers and existing remedies. P113 must
confirm compatibility before use. This does not revise M/1
or the expected results above.

Use these decisions in [P113's tracker](../113-federation-accountability-policies-and-delegated-sanction-authority.md#tracker).
Compare AP01–AP02 and N01 at P105-019. Model the timed decisions and
correction path before freezing bytes. Require separate qualification
of P112 and P113.

### J1 view change · candidate, 2027-01-02 {#j1-view-change}

Use a separate test federation for the positive upgrade.
Before adopting its first B, independently establish J1 with
both adoption of B and [joint approval of the view](../113-federation-accountability-policies-and-delegated-sanction-authority.md#validation)
in scope, including the joint replacement of an approval for
a failed proposal below. Pin that exact J1 in M/1 from the start.
Verify the predecessor under r1 with its r3 view and its own
pack digest.
Require M/2 to pin the same J1. Recheck authority under the
predecessor before accepting either signature on the change.
Keep the original [AP01–AP02](#offline) fixtures intact.

For this candidate check [the r1 positions and D2 reserve](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-before-change)
before A1 and A2 sign D1. In the [boundary controls](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-boundary-tests)
withhold D1 on the missing Q decision and on the 258-check
recovery plan. Require the independent selection of the exact
file only after assembly. J1 grants no such power.
Bind the independent r2 selection mandate digest in D1 and D2.
In [F008](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-choice-tests)
supply both J1 approvals without the ordinary selection quorum
of the predecessor. Withhold admission. Conversely a complete
selection proof cannot supply either missing J1 signature.

Repeat the candidate AP01–AP02 comparison under [F017](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-exclusion).
A1 and A2 cannot replace the ordinary exclusion quorum of the
predecessor circle, even if they approved the exact view.
With one site lost before signing, its exclusion plus all
remaining statements can establish the file for succession.
Keep it inactive. Require both J1 approvals independently.
With two sites missing, withhold the successor. Preserve every
prior duty, private marker deadline and right to a remedy.

After fresh adoption of B, signatures on P and construction of M/2,
have A1 and A2 sign the same canonical [transition statement](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-switch)
under the distinct view-change purpose. Bind J1 and its exact scope.
Verify both independent appointments, consent, time and status.
Keep this proof outside B, P, M/2 and the pack. Check it before
pack approval and again on admission. No circular digest or
per-epoch renewal of that approval.

In the AP01–AP02 upgrade replay with NR02, NR04 and NR07, keep
the ordinary approvals valid. With the full J1, both signatures
and all other checks satisfied, accept the proposed change for the
named boundary. Separately omit the statement, remove only the
additional scope, omit either signature, repeat A1, reuse approval
of B or change the view under the original signatures. Refuse each
variant even with matching pack pins and a fresh grant cut.
Conversely, approval of the view cannot replace adoption of B.
In a separate history start with a valid M/1 pinning a J1 that
allows adoption of B alone. Keep both signatures on the change.
Substituting broader J1 bytes breaks the predecessor pin. Keeping
the correct bytes leaves the signers without the required scope.
Neither M/2 nor an assertion by the signers supplies that scope.
Reject even a separately signed extension offered for the first
time with M/2. This upgrade admits no successor to a narrower J1.
Restore the positive history without proof of scope. Withhold new
authority and preserve historical checks, filing and correction.

Run the [failed switch controls](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery-tests).
For a conclusively failed proposal require A1 and A2 to authorize
the replacement together under that same J1. Verify the link to
the first statement, both sets of signatures at their respective
times and fresh adoption of the corrected policy. Omit either new
signature and refuse the replacement. Repeat with full Guardian
approval of the incompatible M/2 and S/1 pinned by the first
statement. Verify the original targets offline. The signatures
cannot remedy that conflict. A stale copy of a valid target
cannot justify replacement. For a valid approved pack require
ordinary succession even if one reader never saw it.
Neither statement can undo an accepted act or renew a marker.
