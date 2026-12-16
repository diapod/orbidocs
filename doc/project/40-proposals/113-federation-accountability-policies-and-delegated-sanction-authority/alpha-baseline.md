# P113-001 – Alpha accountability baseline

Status: **Design frozen, revision 1, 2026-12-16**. Synthetic jurisdiction only.

Based on:

- [Challenge 002](../../10-challenges/002-sybil.md)
- [P113](../113-federation-accountability-policies-and-delegated-sanction-authority.md#profile)
- [P112-001 revision 3](../112-nymosium/alpha-baseline.md#revision-3)

## Executive summary

Use one fixed `accountability-alpha.v1` policy for public Whisper.
Three independent reports can open review. Three independently upheld
acts can restrict publication. Topic-wide withdrawal requires a new
serious act and independent approval. Every effect has a private
challenge, a hard end and a correction path.

## Context and scope {#revision-1}

This revision fixes test inputs and expected decisions for P051,
P076-048 and P113-002. It grants no live jurisdiction. Joint review of
the draft procedures, signed fixtures, implementation and qualification
remain separate. Compare against Orbidocs `efffb956` for the following
inputs, retaining their original meaning for historical decisions.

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
  composition. Serve procedural aliases through protected channels.
  Filing a report gives no seat or cumulative case notice. Preserve
  every additional party's rights where applicable. Apply the
  [veto clock](#veto) to each party. Missing votes never count as
  approval. The representative challenges only a blinded roster. No
  additional finding, threshold, effect or linked identifier goes
  to that role.
  Never contact an origin to exercise a cumulative veto.

#### Veto opportunity in J {#veto}

For each composition give every party the procedural roster, grounds
for recusal at category level and a protected way to veto. Only the
affected person's dispatch uses [X1](../112-nymosium.md#return-pool).
Before the merits draw require independent U1 authority for this
procedural purpose under the same S2/E2 minimum, conflict and
two-role checks. It permits neither recording guilt nor applying an effect.
Never rely on the prospective ruling for that authority. Require a
fresh authorized dispatch for confirmation. Use separate Evidence
and RedTeam officers in the execution owner's view for that instruction.
No origin callback or dependence on a panel yet to be seated.

X1 authenticates the current destination. Its signature alone proves
no dispatch. Require independently verifiable acceptance of the
encrypted challenge by the participant's receiving endpoint before
the dispatch and destination expire. Bind that evidence to the exact
envelope, audience, nonce and roster revision. A local enqueue or
relay acknowledgment is insufficient. Verify equivalent dispatch
to the representative's authorized procedural endpoint. Provide the
full response window at the endpoint without retaining a dispatch
grant or extending pickup. A failed, stale or unverifiable dispatch
blocks approval. Retry only with fresh authority and a full window.

In J start the common window at the last verified dispatch. Accept a
reasoned veto until the exclusive cutoff. After a full 48 h (ordinary)
or 12 h (critical) without a veto, record waiver for this composition
alone. Never shorten the window for early responses. A valid veto
requires replacement and a fresh opportunity for parties retaining
their veto under §6. A roster change invalidates prior dispatch proof.
No waiver substitutes for a vote, hearing, finding notice or the
participant's confirmed receipt that starts the appeal clock.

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
epoch. For equal times use the projection owner's committed order.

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
3. For I2 require a crossing from two to three and confirmed receipt
   **before T** for at least one of the two still-counted prior findings.
   Otherwise withhold, refer unproven delivery for review and never
   backdate on delivery. Apply `restricted` once for 24 hours from
   decision commit R. Recheck authority and required co-signatures
   at R. Rearm only below three and on a fresh qualifying crossing.
   Expiry, reversal and replay alone can never create a new effect.

| Route at T | Consequence |
| --- | --- |
| Non-serious finding, either ordinary assessment, or no qualifying prior R | Evaluate I2 normally, including for a serious act. Never start I3 on a mixed track. |
| Independently substantiated serious act, both [critical assessments](#schedule) and a qualifying prior R | Refer only to I3, even on an I2 crossing. Never apply I2 later for that finding if confirmation fails. |

For I3 take only the latest R committed in scope before A. Require
`R + 24 h ≤ A < R + 30 days`, a still-supported basis and an unused R.
Never fall back to an older R. Missing proof of a known decision
blocks reliance on it and requires review. At K recheck the complete
basis, clocks, critical track and authority. Atomically consume R
with the first valid K. Only then apply `quarantined` for 48 hours.
A failed attempt leaves R available for a distinct qualifying act
on its own clock. After K commits, replay returns the same decision
and no other act can reuse R, even after expiry. Serialize contenders.
Reject overlapping or queued terms. A crossing during a running term
cannot extend it or create a later entitlement.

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

For this fixture a panel may finish early after hearing the parties,
completing review and recording a reasoned vote. Never require an
early ruling or shorten a protected window. The seven-day **confirmation
limit** C runs from A irrespective of review time. An unfinished
proceeding continues for review and repair when C expires. It can
no longer authorize quarantine for that act.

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

#### Protection pending a ruling {#interim}

The two-hour local item hold cannot be renewed. In the example, from
hour 2 to seating at hour 24 rely only on independent local protections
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

**Notice and standing.** Use [X1 and the return pool](../112-nymosium.md#return-pool)
and [P051 recovery](../051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery).
Verify the exact destination and dispatch proof before encryption.
Only confirmed receipt starts the 14-day filing window. Preserve longer
rights. Reissue never shortens it. Use a fresh challenge and independent
standing check. On device loss before delivery, start from the private
refusal alone while the effect is active. After expiry or correction
reject the old reference. Accept a protected filing at J's independent
oversight desk even without a reference or old key. Verify continuity and
standing privately before releasing anything. If proof is unavailable,
record the filing, preserve review and withhold disclosure.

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
commit order, three qualifying inputs and prior confirmed notice.
Authenticate that check against the resulting decision revision.
Preserve only a decision-specific validity witness in the case
execution owner's D evidence. **The correction witness contains no
matrix field.** Never archive the signed threshold predicate, its
plaintext inputs or a decryptable snapshot. A private recheck at K
must validate R and the new serious finding. Bind K to that exact R.
Neither the exclusion union nor the separate ADP §8 archive can
supply this proof or extend access.

**Feasibility sketch for P113-003.** Test the following construction
against [P112 revision 3](../112-nymosium.md#knowledge-matrix).

1. Reuse each origin's random finding reference. Bind the revision
   and its notice evidence. Provide a freshly sealed input for the
   isolated tagging operation with every finding and update. Keep
   the original at origin under its own D. The live projection
   selects opaque inputs at T without an origin callback. Erase the
   sealed inputs with the projection entry or earlier on invalidation.
2. Under independent custody at the P112 finding reference key service,
   use a fresh key per decision revision in a separate
   `decision-correction` domain. In an isolated operation tag the
   selected references and revisions with that key. Authenticate a
   shuffled, padded fixed-size set against the original decision
   commitment. Keep keys, input order, counts, times and comparable
   identifiers out of the owner's copy. Expose no references, grouping
   or stable key slots to the service operator. Clear working data on
   every exit.
3. Feed authenticated corrections through the same P051 outbox.
   Match the superseded input under each live decision key in a bounded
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

Re-evaluate the **original** crossing, including notice and ordering.
Invalidating one necessary premise defeats that crossing. A later
fourth finding cannot replace it. Invalidate dependent screening and
decisions, withdraw only affected P018 sources, verify receipts, notify
and repair even after effect expiry. If current proof is unavailable,
withhold escalation and end any unsupported measure.

| AP08 run | Required result |
| --- | --- |
| Findings at days −29, −10 and 0, delivered notice before R at day 0 | Erase the oldest projection entry on day 15. Independently validate R at K on day 33. Do not query origins or restore that entry. |
| Timely appeal of the first finding, confirmed notice on day −9, filing day 4, reversal day 34 | Keep only authorized review evidence. Correct R and the running quarantine, leave an unrelated source intact. Repeat with reversal before K and refuse K. |
| Swap witnesses between decisions or replay an invalidated revision | Reject substitution and stale evidence. Compare two decisions sharing an input. No common tag, lookup or count at the owner. Recover no key or tag from backup at D. |
| Missing proof after restart or a missing correction in transit | Never infer validity from silence. Withhold an unverified effect. Require current readback before claiming correction. |
| Filing-clock input only, valid receipt on day 85 if independently available | On day 90 erase that decision's D evidence. A filing on day 98 still reaches independent redress. Record the evidence gap and provide repair without renewed access. |

Never manufacture the day-85 receipt from expired X1 material.
Repeat with no receipt at all. The filing right remains open. Apply
the earliest applicable cutoff to each input. A pending review,
later decision or restore cannot renew projection retention, D
access or opening rights. Never shorten the 14-day filing guarantee.

### Oversight {#oversight}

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
| Proposed body B | F, G, J, M/1, stream S, revision 1, no predecessor, predeclared `issued-at` of t0 + 2 h and effective time t0 + 4 h, profile `accountability-alpha.v1` and exactly the rules, rights, procedures and clocks of this baseline. |
| Adoption and policy | Both A1 and A2 approve the domain-separated digest of B under J1. The canonical policy payload P is B plus that adoption proof. P1 and P2 sign the exact P under the P104 policy domain. Signatures are detached. |
| Mandate M/1 | Pin J1, O, roster, purpose, validity and threshold above, fixed mode, S/1 and digest of P. Admit only the listed operations, limits, procedures, oversight and protected floor. Pin revision 3 and the common P112 view digest. No delegation, onward delegation or ratchet. |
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
| 2 | Permit I4, extend I2 past 24 h, remove the protected corridor or let I2 withdraw prior influence | Reject excess power. |
| 3 | Permit 13 days to appeal, start on send, allow recognizable acts in proportionality review or erase the union before day 37 | Reject weaker protection or inconsistent clocks. |
| 4 | Require four of three keys, share the selector with projection or exhaust the independent appeal reserve | Reject unreachable quorum or failed independence. |
| 5 | Present an otherwise authorized signed S/2 with M/1 unchanged | Reject an unpinned replacement. Never select by latest timestamp. |
| 6 | Use a properly approved successor pack pinning M/2 and S/2 with previous payload digest, fresh approvals and the same bounds | Accept prospectively. Retain the old rule and authority evidence for earlier acts. Recheck current authority before a new effect. |
| 7 | Starting from AP02 row 6, replay the old pack or omit required predecessor evidence | Reject rollback or incomplete history. Preserve historical verification. |

## Trade-offs

The fixed profile makes refusals comparable across implementations.
A veto, replacement or full hearing can defeat a critical referral.
J accepts that even a crossing may then yield only the merits remedy.
A late I2 fallback would reopen a settled route. Verified dispatch
can also exhaust an offline party's veto. Preserve a full hearing
and an appeal based on confirmed receipt. A broader appeal view would
require a successor to the P112 matrix. The narrow view preserves
a private challenge at the cost of a separate recheck.

## Failure modes and mitigations

Missing proof blocks the affected power. Preserve the underlying
complaint, independent appeal and bounded repair. Test the failure at
the decision owner and final consumer, including after a restart.
A simulated clock or an offline role declaration cannot demonstrate
actual independence, delivery or timely withdrawal.

## Open questions

[P051-022](../051-swarm-membership-and-reputation-bootstrap.md#alpha-private-execution-tracker)
must review early rulings, dispatch and waiver, interim protection,
standby arrangements and correction proof boundaries before modeling.
If a required waiting period makes AP06 unreachable,
withhold qualification and revise the affected designs together.
No live jurisdiction, formal adoption or new disclosure power follows.

## Next actions

Use these decisions in [P113's tracker](../113-federation-accountability-policies-and-delegated-sanction-authority.md#tracker).
Compare AP01–AP02 and N01 at P105-019. Model the timed decisions and
correction path before freezing bytes. Require separate qualification
of P112 and P113.
