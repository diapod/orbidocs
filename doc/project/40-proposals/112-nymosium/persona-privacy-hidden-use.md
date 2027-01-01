# P112-017 – Persona privacy for hidden use

Status: **Profile H on P112-017 r2, draft 1, 2026-12-30. Post-Alpha.**
Synthetic inputs only. F-01–F-07 on this page refer to this profile
review. [P112-018](persona-proof-feasibility.md#verdicts) owns feasibility.

Based on:

- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/112-nymosium/persona-privacy-baseline.md`
- `doc/project/40-proposals/112-nymosium/persona-proof-feasibility.md`
- `doc/project/40-proposals/112-nymosium/authorship-continuity.md`
- `doc/project/40-proposals/113-federation-accountability-policies-and-delegated-sanction-authority.md`

## Executive summary

If Ola alone asks to rate a particular map and Sowa rates it, the
office that knows Ola may recognize Sowa's entire public history.
In **configuration H** the office checks whether Ola may act without
learning which map she chose. A private counter checks the slot.
The issuer sees the map and Sowa, without receiving Ola's identity.
Only the issuer records the spend. Eligibility must see the same
exchange whether Ola redeems the ticket or lets it expire.

This proposal also limits what each counter can keep when a joint
decision is uncertain. That rule needs its own review even if the
target can be hidden. Neither change authorizes use in a federation.

## Context and problem

[Article X.7](../../../normative/40-constitution/en/CONSTITUTION.en.md#const:art-10.7)
limits attribution. [Frozen r2](persona-privacy-baseline.md#revision-2)
is the exact-use control. Three [singleton cases](persona-proof-feasibility.md#inference)
already fail G1 there. Keep those results. H must still enforce the
same limits, including a withdrawal after the author goes offline.
The letter H in the [clock table](persona-privacy-baseline.md#clocks)
continues to mean local retention.

## Proposed decision

### Four independent configurations {#profiles}

Review two decisions separately. Who sees the requested use?
What can a counter keep after an uncertain joint decision?
Use these names for fixtures only. No configuration supersedes
another. Clock H retains its original meaning.

| Configuration | Issuance | Uncertain joint write at Q | Matrix input |
| --- | --- | --- | --- |
| `r2` | Exact use at eligibility | Commit only for U | Frozen r2 |
| `r2+hold` | Exact use at eligibility | F-06 | r2 with the hold rules only |
| `H` | Hidden use, F-02–F-05 | Commit only for U | r2 with the hidden-use changes only |
| `H+hold` | Hidden use, F-02–F-05 | F-06 | r2 with both changes |

Below, "H profiles" means `H` and `H+hold`. "Hold profiles" means
`r2+hold` and `H+hold`. Without a hold, preserve the
[r2 uncertainty rule](persona-privacy-baseline.md#clocks).
Erase pending data at Q. Only a proven commit can keep the digest
under U. Missing evidence cannot free capacity. Defer conflicting
work if safe reuse cannot be established. Reject a design that
requires retaining a hidden marker anyway.

### F-01. Expand the matrix by ID {#views}

1. Start with the complete [r2 expansion](persona-privacy-baseline.md#views)
   in its original role and field order. Confirm 27 distinct roles,
   26 fields and 702 cells. Check its inherited 273 cells against
   [Alpha r3](../112-nymosium.md#knowledge-matrix) **before** applying
   this delta. Reject a missing, duplicate or unrecognized input.
2. Expand all four independently. Change one code in each H profile.
   An empty view excludes transient access too. Keep the other 701
   codes there and all 702 in both exact-use profiles. The original
   Alpha and r2 matrices remain intact. Never union permissions.
3. Apply the meaning changes and checks below within the indicated
   cells. Preserve all remaining [r2 limits](persona-privacy-baseline.md#clocks),
   [separation of control](persona-privacy-baseline.md#control) and
   [lifecycle rules](persona-privacy-baseline.md#lifecycle). A field
   cannot move to another cell under a different name.

| Role | Field | Exact-use profiles | H profiles | Scope |
| --- | --- | --- | --- | --- |
| `eligibility` | `use-context` | L | – | No intended or actual target, including an unused request, batch item, renewal, retry, refusal or recovery. |

**H profiles only.** Replace the following meanings for both.

| Role | Fields and ceilings | Meaning in H profiles |
| --- | --- | --- |
| `eligibility` | `commitment`, `handle` L | Fresh hiding commitment and opaque single-use handle. No opening, public digest, target label, redemption flag or use-dependent expiry. See the [common withdrawal cutoff](#withdrawal). |
| `eligibility` | `permit` T | One preparation and one combined permission result at qualification only. Erase presentations even on refusal. No predicate trace, horizon, match index, per-rule reason or post-qualification check. |
| `eligibility` | `effect` D | [X2](#effects) for the authorized measure only. This field cannot carry the use that passed or failed the check. |
| `eligibility` | `lineage` E, `lineage-floor` M | The same enrollment and reset evidence. Neither becomes a use index. |
| `issuer` | `use-context`, `nym`, `handle`, `status-slot` L | Verify exact use at redemption. Serialize one spend by handle within the ticket lease. Preserve the minimal source withdrawal path. No participant, restriction instruction or list of sibling sources. |
| `issuer` | `permit` T | Check the preparation and current round for the same ticket locally. Erase private presentations on return, refusal or crash. |
| `final-verifier` | `permit`, `status-slot` T | Check the same use against current clearance at handoff, including a cached grant. No durable coordination record. |

Only the issuer and authorized execution quorum may check the
holder's issuance opening at T. X1 cannot. Existing producer,
relay and reader views carry only their authorized status evidence.

**Hold profiles only.** Apply these independently of the H changes.

| Role | Fields and ceilings | Meaning with F-06 |
| --- | --- | --- |
| `author-node` | `permit` Q | Separate readiness presentations per writing owner. |
| `domain-counter` | `horizon`, `permit` T, `reservation` Q, `tag-digest` Q/U, `unit-state` U | Check readiness at T and keep the local phase under Q. Only [F-06](#local-resolution) adds a reason to keep a digest at U. No raw tag, recognizable target or case. |

Any extra observable fact, join, owner, purpose or longer clock
requires further review before use. In particular no profile adds
a durable coordinator view.

### F-02. Authorize one hidden use {#issuance}

Reuse [holder continuity](nym-personas-and-operation-proofs.md#holder)
and the [one-act custody boundary](../112-nymosium.md#issuance).
Replace the clear eligibility leg for standing issuance in H profiles.
The shared counter still checks all admitted author modes. This
change grants no standing authority to a direct or narrow key.
Keep direct disclosures in their own control. Test whether a second
path with a visible use defeats H in a mixed domain.

1. **Choose locally.** Show the exact operation, target, audience,
   key, authority and deadlines under the [consent rules](persona-privacy-baseline.md#consent).
   Bind one intent to those choices. Registration alone grants no use.
2. **Reserve privately.** Before contacting either office for that
   use, prove the credential, horizon, hidden canonical unit and
   request to each required counter. Under [profile A](nym-personas-and-operation-proofs.md#counting)
   the holder proves the scoped digest of `PRF_s(scope)`. Each
   counter gets only its own digest. A refusal stops here, including
   on a grant hit. Prove success separately to each later recipient.
3. **Qualify.** The participant signs a fresh randomized commitment
   to the exact intent and key. Preserve the federation, issuer,
   enrollment revision, policy, seed envelope digest, redemption
   reply key, nonce and deadline bindings of the original request.
   Bind any target-revealing field inside the commitment. Replace
   the outer clear-use check with proof over that commitment.
   Eligibility checks possession, entitlement, preparation and
   [current permission](#effects) together. Bind that check to this
   holder, commitment, challenge, policy and ticket. Authenticate
   the scope through the commitment in the assertion and ticket.
   Omit the clear tuple and every recognizable substitute on this
   leg. A scope-specific issuer, route or deadline can fail G1.
   **Eligibility stops here for this request.** Charge its
   target-independent issuance quota once at qualification. Neither
   redemption, non-use nor failure changes that charge. Do not
   send the office a spend, release, cancellation or retry signal.
4. **Redeem and seal.** The issuer verifies the opening against the
   exact use, the same authorized holder, K, generation, preparation,
   reply key and fresh challenge. Verify one result per ticket.
   Preserve the custody receipts and the outer evidence, including
   the opening for the authorized quorum. Inside `sealed/binding`
   X1 can authenticate the signed commitment and enrollment only
   for the authorized check. Never give X1 the opening, K, clear use
   or its recognizable digest. Keep participant material out of
   issuer and quorum plaintext.
5. **Consume once.** For H profiles the ticket names one logical
   issuer. Its replicas serialize consumption under the opaque
   handle using [current clearance](#rounds). This replaces Alpha's
   eligibility-side spend for these profiles only. A second issuer
   cannot accept the ticket. A lost answer recovers only the same
   result within the lease, subject to current release checks.
   Withhold on uncertain spend history. No second grant, refund
   or eligibility query follows.
6. **Release and use.** Require custody receipts, fresh coverage
   of this grant, current clearance and consent before release.
   On a grant hit skip steps 3–5. Both paths need a fresh private
   preparation, final-ID checks and the same local clearance at
   handoff and effect admission. No per-act office callback. A
   failed check cannot trigger requalification or a mode switch
   automatically.

### F-03. Separate the restriction from the request {#effects}

Under [X2](../112-nymosium.md#view-exceptions) eligibility can know
that Ola is restricted in W, the operation, term and `local/update-ref`.
Erase the effect on correction or expiry, whichever comes first
under D. Preserve protected recovery and correction. The instruction
cannot authorize a record of whether Ola tried to publish in W.

- Eligibility enforces only target-independent quotas. Require
  permission and non-membership of the hidden use in the complete,
  authoritative set of applicable P113 prohibitions. Bind that set
  to the same entitlement, policy revision, independently current
  restriction revision and time of the check. A correction can
  change the set under unchanged policy. Expiry can change it even
  at the same revision. Reject omitted, stale or holder-selected
  inputs. Defer on uncertain freshness. No caller can vary the rules
  to ask a sequence of questions about one preparation.
- Put **all** target-dependent limits at the appropriate private
  counters, including when direct and narrow authors share a total.
  Require the same scope and continuity rules on every counted path.
  Keep separate views for a line, allowance and mute. Eligibility
  gets no raw tag, digest, deterministic participant/target key,
  per-target quota delta or record of an unsuccessful reservation.
- Preserve the original X2 disclosure. A changed restriction, a
  singleton allowed set or the qualification outcome may narrow
  the possibilities even without a target field. Apply [F-05](#inference).

#### One local check on both paths {#rounds}

**Design hypothesis for H profiles.** Separate the signed qualification
from evidence that the authorized use is still allowed. Use common
five-minute rounds, including empty rounds. Bind the latter proof to
the same hidden authorization, use, policy, effective restriction
revision and round. Accept only the current half-open round. Prove
complete ordered coverage across issuers and devices. A missing
update, gap, stale round or uncertain boundary suspends dependent
use. Neither an unexpired ticket nor a fresh signature fills a gap.

The issuer checks locally at spend and release. A final verifier
checks the same condition on a fresh grant and a grant hit. Producer,
relay and reader check current authorized status for each new effect.
Keep private inputs off the public path. On a round change obtain
fresh evidence through scheduled distribution independent of use or
defer. Never ask eligibility about a particular request, including
through a status lookup, recovery or a receipt. A holder can be
offline when an existing source loses influence.

Include each ordered X2 change by the next boundary or earlier if
required. At equality order the decision against the signed cut.
A decision ordered before the cut belongs to it. One ordered after
it belongs to the next cut. If coverage through the required cut
is missing, defer **from the boundary**, even if less than 15 minutes
have elapsed. Refuse a known effective prohibition. Never shift the
end of a measure. If a stricter cutoff cannot be met, stop dependent use.
The original 15-minute bound includes missed rounds, propagation
and clock error. A new round cannot renew a ticket, grant or Q.
How to prove clearance without disclosing matches remains open.

### F-04. Withdraw the right influence {#withdrawal}

For [P013-COORD-002 r1](../013-whisper-social-signal-exchange/long-lived-rumors.md#coordination-participation)
model the scoped participation command inside the P013 case boundary.
Document the case authority's existing view of the original, sender
and event timing and the proposed additional choice it processes.
Keep order and opt-in usage outside audience status. Test polling
across changes, including under shared case and counting or
projection control. Test the [case authority alone](hidden-use-counting-experiment.md#inference)
with its prior knowledge and public delivery history through the
deadline. Include private transport and the offices in coalition
tests. No new cells in H follow from a synthetic input. If
that choice, retained evidence or a cross-role observation needs
authority outside the reviewed profile, require a separate view
and retention review before use. The counting path receives only
protected inputs. Changes never trigger qualification or spend.

Reuse the [P113 decision](../113-federation-accountability-policies-and-delegated-sanction-authority.md#counting)
and [P015 status checks](../015-nym-certificates-and-renewal-baseline.md).
Test their effects on Whisper in both H profiles. They grant no
new sanction over ratings or replies.

| Decision in topic W | New submissions in W | Already admitted influence in W1 and W2 | Control Z |
| --- | --- | --- | --- |
| I2 | Block for the ordered interval, including unused tickets, renewals, delayed copies and cached grants. | Keep otherwise valid sources counting. | Unchanged. |
| I3 | Apply the same bar for its own interval. | Withdraw **all** affected current sources by the original deadline, even after both grants expire with the holder offline. | Unchanged. |
| Correction | Recheck current authority. | Restore only influence still eligible under the original epoch, status and decision. | Unchanged. |

The [private indexes](../112-nymosium.md#admission) bound the
permitted inputs. Eligibility maps a subject to opaque live handles.
The issuer maps a handle to its status slot and can maintain the
existing link from an opaque entitlement to a source. Give eligibility
no `source/ref`. Keep it out of X1 and the private counter too.

Erase ticket details and spend state within the five-minute ticket
lease. Reject expired tickets even when spend history is gone.
At eligibility a qualified handle represents **potential** influence.
Its lifetime cannot depend on redemption. For the same public
schedule keep only the minimal withdrawal association for every
such handle to the same predetermined L cutoff, including unused
tickets. Cap each grant and any covered influence at that cutoff.
For the source fixture the outer limit is epoch end (24 hours).
Never preserve a use timestamp, opening or request beyond its own
clock. If no common schedule can respect every applicable ceiling
without identifying the target, defer the profile. U independently
limits counter state.

In both H profiles I3 excludes live weight privately at
[every consuming decision](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers).
Do not publish a slot change for I3 or its correction. Keep independent
P015 revocations and the separate local check on new submissions.
A status cut updates protected inputs even when no decision is due.
Use the private reference alone to check exact exclusion in tests.
No status round by itself supplies a decision to a counting owner.
In the P112-025 r1 control readers check the required cut
**at commit** for a release or
[the first coordination pair](../013-whisper-social-signal-exchange.md#private-coordination).
An earlier pair remains historical. Its presence does not establish
current support. No reader can verify a named source's exclusion
from a status list.

**Open feasibility requirement.** Show how to apply the complete,
ordered instruction privately. Do not send matched handles, counts
or contexts back to eligibility, group siblings at the issuer or
give the issuer the participant or X2 instruction. Require no holder
renewal, second opening or fresh act lookup. A proof at issuance
alone cannot cover later decisions. Test [P112-024](private-threshold-counting.md#contract)
with the [existing H handles](hidden-use-counting-experiment.md#handles)
first. Matching stays inside the threshold computation. No individual
status answer follows. Keep [late binding](../112-nymosium.md#influence-lease)
independent. No operators, keys or views gain authority here.

**Negative control.** Test one-sided private set intersection (PSI)
with padded handles for a subject on one side and the issuer's
handles for W on the other. Only the issuer would receive matches.
A single per-person result can group sibling sources even without
a public change. That grouping fails the present view. Compare
against unrelated changes in the same round. Require an authorized
scope, completeness and verifiable execution without returning matches or their
number to eligibility. Padding alone establishes none of these.
No PSI construction or extra recipient is approved.

Use [scheduled rounds](#rounds). Measure from the original decision
through propagation and clock error, at most 15 minutes. Keep
unrelated effects available.
Suspend dependent use on missing clearance. A blanket suspension
cannot count as selective success. If completeness, privacy or
the deadline cannot be demonstrated, withhold this profile.

### F-05. Compare observations and disclose costs {#inference}

Keep X1 and X2 as the only execution exceptions. Preserve V1–V3.
Use [V4](../112-nymosium.md#view-exceptions) unchanged in Alpha
and the exact-use observation in both exact-use profiles. In H
profiles replace the assumption of a visible target at eligibility
with this risk assessment. Apply [PV1–PV4](persona-privacy-baseline.md#inference)
with these qualifications. None grants access.

| Disclosure | What to show before enrollment and on material change |
| --- | --- |
| V4 and PV2 | Eligibility knows the applicant, qualification time and active restrictions. It may infer the author from an allowed set, refusal, issuer choice, sparse round or public timing. It must receive no indication of redemption or release, even from cleanup or quota changes. The issuer sees K, exact use and redemption timing, including for grants never published. Colluding offices may join these observations. |
| PV1 and PV3 | One public K links a history. Status changes and corrections can associate two histories even in batches. No correction can recall an observation. |
| [MV1, private thresholds](private-threshold-counting.md#owner-view) | An owner who knows exact prior counts and both inventories may infer a common contributor when two decisions change after a known quarantine. Release timing can expose part of that signal to readers. Test every permitted observation together. |
| [MV2, first emission](private-threshold-counting.md#emission-inference) | Timing or final absence of a room proposal can narrow the set of possible contributors. With known complete evaluation, commit and delivery, silence can disclose a negative result. Apply the [HC08 admission rule](hidden-use-counting-experiment.md#inference) to readers, case authorities and the projection owner. Include the worst permitted joint consent rate per view, decisions before first emission and the combined view with MV1. |
| [MV3, combined answers](private-threshold-counting.md#joint-inference) | With a common basis, successful coordination and a negative ADC check bound the total. Prior knowledge can fix it exactly. Equal base minima reveal the total and, in the original epoch, participation of the author's source. Reject a combination that newly determines either protected fact. |
| PV4 | A counter recognizes a repeated unit. Public schedule, capacity loss and retry timing can narrow the scope. Collusion, backup access and direct authors can expose more. |

For [P112-025 r2](hidden-use-counting-experiment.md#actions) also
show the one applicable opt-in, public invitation rule and
single opportunity. A message may occur without support or be
absent despite support. Under [MS02–MS06](private-threshold-counting.md#suggestion-tests)
check private allocation, the common decision, fixed batches for
all K places even with no requests, scheduled retrieval,
authorized terminal evidence, erasure and the view after restore.
Apply the [likelihood bound](private-threshold-counting.md#suggestion-view)
to the joint finite record for one person in one group, including
scheduled times. Check two-group composition separately. Report
jitter and subsequent voluntary publication separately. Test the
recipient, case owner, projection, delivery and combined views.
Include the [reminder witness](hidden-use-counting-experiment.md#action-observers)
alone and in coalitions after settlement. Its current padded
root must hide changes and expire by the delivery deadline.
Separate prior knowledge of a command from learning its effect.
Check whether a separate public evidence source selects a private case.
Do not add an owner view of a comparison, draw, quota identity or
another party's reaction. A new view, use or clock needs review
before admission.

The [frozen r1 decision](hidden-use-counting-experiment.md#design-review)
rejects either exact output at G1 in H and H+hold. Holds add no
weight and both layouts admit decisive histories. Follow the
[P112-027 split](hidden-use-counting-experiment.md#execution) for
all r1 NP cases below. Reproduce the inference controls, skip
exact release and pair execution and measure reused mechanisms
only in their new scope. Further exposure remains unresolved.

Use [P112-018's controls](persona-proof-feasibility.md#inference)
on each ordinary and joint view, including administrators, replicas,
reader access and restored state. Freeze limits and observation
windows before testing. Compare to public information alone.
Reject any extra field, reliable identification by one ordinary
role or excess inference. Unknown bounds stay unresolved. Alignment,
a warning or a second participant alone cannot establish G1.

### F-06. Bound uncertainty at each counter {#local-resolution}

Only `r2+hold` and `H+hold` change the **commit-only** U rule.
Compare each against its counterpart without holds. In all four
profiles apply the same rule to a known commit. Before preparing,
disclose that a holder may lose a reply unit or the opportunity to
update a line or rating without publishing anything.

Only a **write** to a line, rating head or reply allowance can
create a hold. Require that owner to know its canonical private
digest and original U cutoff. A new line needs the actual signed
root bound privately, never just an opening nonce. Serialize reads
of an existing line or mute with the decision. A read creates no
new U state, including when a delivery fails.

Distinguish two phases within `reservation` at Q. A private
preparation alone cannot commit. Require each writing owner to
verify separately that the full set of checks succeeded for this
use and record readiness locally before contributing to a joint
decision. Bind each presentation to its owner without a shared ID
or list of other owners. Keep only the local phase under Q and
erase the proof at T. Require every contribution before the
[decision](persona-proof-feasibility.md#commit). Commit strictly
before `q − m`, where `q` is the earliest cutoff and `m` the positive
delivery and verification margin including clock uncertainty.
A refusal before readiness must look like abandonment at the same
point to every other owner.

| Local evidence at the exclusive Q cutoff | Atomic outcome at that counter |
| --- | --- |
| Denial or no accepted preparation | No new state from this attempt. Preserve earlier decisions. |
| Proven local non-entry into the required joint phase | Release the preparation. A complete local history proves this owner never contributed. Mere absence after a crash is insufficient. |
| Authoritative decision by a single owner or known local commit | Honor the decision once to the original U. A committed line or head without publication cannot serve as a visible predecessor. Preserve the last visible version. If the edge cannot be proved, [defer through the window](persona-proof-feasibility.md#commit). |
| Proven non-commit | Release privately. A missing token, a timeout or a round marker alone proves no such fact. |
| Locally ready for a possible joint commit, neither outcome proved | Keep only its `tag-digest` and minimum `unit-state` until the original U. Mark one reply unit unavailable once, or hold the line or rating slot against conflicting changes. Preserve any last admitted version. Keep every other digest available. |
| U ends at Q | Erase both. Nothing carries to a new unit or period. |

Erase Q state at the transition, including retry data. Keep no
reason, token, reservation ID, act link or cross-owner reference
under U. A hold creates no publication, source, mute, finding,
permit or public status. A late token cannot authorize release,
reverse the hold or cause another debit. Require the same transition
on restart and across replicas. Defer the affected operation if the
owner cannot prove the recovered state. No waiting for the holder
or suspension of an entire partition.

### F-07. Review and activate independently {#activation}

For each of the [four configurations](#profiles) require a separate
expansion, activation digest, mandate and consent. Bind the profile
name and design version, all 702 cells and meanings, purpose, clocks,
control graph, exceptions, disclosures, routes, spend authority,
round checks and decision rules. A code-only digest misses F-06.
Check independently trusted pins at review, Genesis, installation,
enrollment, restore, qualification, redemption and use. Repeat on
drift. Recheck consent before each disclosure and handoff. Reject
a switch even between profiles with identical cell codes.

[P076-048 r1](../076-federation-identity-and-network-selector/nymosium-policy-references.md#view)
still requires Alpha's `nym-role-view.v1` revision 3. NR04 and N01D
must refuse all four even with matching substituted references. No live
pin, new pack field or implicit upgrade is assigned. Preserve
historical verification, protected reporting, correction and appeals
under their own authority. Require new review, grants and consent
for a changed path. No mixed incompatible totals or silent downgrade.

## Trade-offs

Local verification trades a redemption callback for round coverage,
a single issuer's spend history and the cost of tracking potential
influence even on unused tickets. Cancellation returns no issuance
quota. A sparse round may still give away the author. In the two
hold profiles F-06 bounds the effect of a missing decision
to one affected unit per uncertain owner. A lost abort proof can
leave that unit unavailable for the rest of the window.

## Failure modes and mitigations

| Failure | Expected handling |
| --- | --- |
| A retry, counter or status response identifies the target | Stop the path before further disclosure. Review the view and rerun NP09. |
| A policy revision changes during redemption | Fence the old result. Require current authority before any release. |
| Only some owners can attest to the decision | Withhold handoff. Reconcile before Q. At Q apply F-06 only in hold profiles and the [commit-only rule](#profiles) otherwise. Never infer success from a hold. |
| Private withdrawal cannot distinguish W from Z | Keep the Whisper path closed. Reassess G1 and G4 together. |

## Open questions

Can eligibility verify complete enforcement without receiving a
match oracle? Can the issuer avoid learning a sibling group even
for a singleton decision? Can a joint decision survive a crash without adding
a durable coordinator view? Which proof and route can meet the
[combined budget](persona-proof-feasibility.md#proof-review) on the
weakest supported device? Each needs independent evidence.

## Acceptance inputs {#vectors}

Start with [r2 fixtures](persona-privacy-baseline.md#vectors) and
[P112-018 traces](persona-proof-feasibility.md#vectors). Keep their
expected controls separate. Run each comparison for the applicable
configurations. Record profile, purpose, changed input, owner, allowed
observations, outcome, effect count and original erasure deadline
without retaining real requests or proof transcripts.

| Trace | Change one fact at a time and check the result |
| --- | --- |
| NP01 | Expand all four independently. Against r2 require zero code changes for `r2+hold` and exactly one for each H profile. Verify every meaning change and four distinct test digests. Swap each pair in both directions. Reject a transferred digest, mandate or consent, omitted prohibition, duplicate role or L restored for eligibility use in H. Check three acts on K with independent grants and two readers. |
| NP02 | Substitute entitlement, committed target, preparation, opening, restriction set, policy revision, challenge or custody evidence. Change a measure or correct it under unchanged policy after preparation, then separately after consumption. Cross expiry before release with both revisions fixed. Defer on uncertain time. Refuse mismatches and stale checks. Inject clear use at eligibility and an opening at X1 separately. Detect both. Apply [MI02](private-threshold-counting.md#np-map) and the [H cases MH02 and HC03](hidden-use-counting-experiment.md#np-map). Require the latest mandatory witnessed checkpoint at spend. |
| NP02, H rounds | Start at 0. Qualify, race two issuer replicas and spend once by second 60. Try a different issuer, an exact retry and an expired ticket after erasure. Only the retry can recover the same result. At 119 there is no coverage for the new grant. With no change and fresh coverage at 120 permit release before Q at 300. In a separate run reuse that released grant at 180 with fresh preparation and current status. It expires at 360, before the next round at 420. |
| NP02, H boundaries | Test the clearance predicate independently of grant lifetime for rounds [−180, 120) and [120, 420). At 119, 120 and 121 require the correct round at each check. Order X2 at 119, on each side of the cut at 120, then at 121. Before-cut changes must be covered at 120 or use defers there. Repeat with missed coverage and an earlier mandatory cutoff. In the full run a bar at 119 blocks release at 120 even after a successful spend. Never extend the grant to test a later hit. |
| NP03 | Race two devices and two issuers, then renew across E and reset. Require the same M floor and domain horizon checks without giving the counter a generation number. In H profiles keep the target from eligibility. |
| NP04 | Race direct, narrow and standing aliases for one pair. Compare each private loser with abandonment. Lose a single counter's commit reply, then compare an uncertain joint advance. Only the hold profiles can keep the uncertain slot until the exclusive U cutoff. Compare proven abort and both commit-only controls. Repeat with Q equal to U on day 30 for map M. Nothing crosses into the next epoch. |
| NP05 | In the [joint reply trace](persona-proof-feasibility.md#local-resolution) compare seconds 269, 270 and 271 for Q at 300 and margin 30. Only 269 permits a new decision. At 300 compare missing commit, unproved abort and proved abort. Use the AU04 three-day budget variant with one free unit. For hold profiles require one unavailable unit in each uncertain run, none in the last, Jan unaffected, day 3 budget reset and day 7 line close. Require no such U marker in commit-only profiles. Repeat with cancellation and a concurrent mute. |
| NP05, before readiness | Refuse at the last check or abandon after the same earlier preparations. Compare earlier owners' timing, observations and remaining capacity after Q, including a grant hit and restore. Require equal capacity with no debit. Contrast loss after readiness. A read of the line or mute leaves no new digest under U in either phase. |
| NP05, committed but unseen | Cancel after line commit before publication. Keep the last visible predecessor. Try a successor pointing at the unpublished entry. Defer on a missing edge through thread close, including after restore. Repeat with a rating head through epoch end. |
| NP06 | Compare routes, discovery, issuers, deadlines and retries. In H profiles reject a ticket variant or probe that reveals the target to eligibility. Swap final IDs on the same route. No release. |
| NP07 | Retire K and interrupt renewal. Withhold successor use until the original fence holds. No new target evidence on status lookup or recovery. |
| NP08 | For [P112-025 r2](hidden-use-counting-experiment.md#action-reference) check the six probes in HA02 on the private basis and action rates, without an exact answer, public slot changes or a signed pair. Keep independent release out of the count. For P112-025 r1 in both H profiles run [F-04](#withdrawal) on W1, W2 and Z against the r2 controls. Exercise intervening unused tickets and cached grants, then repeat after grant expiry with the holder offline. At seconds 299, 300, 301, 899, 900 and 901 run independent synthetic [boundary tests](hidden-use-counting-experiment.md#boundaries) for each purpose. Require the admission margin separately. Require the current cut even at 899. Check the posting bar at producer and Agora. In the synthetic reference verify both exclusions for every live consumer, including an unchanged result. Check disabled uses cannot act on an earlier decision. At two independent readers verify only [commit evidence](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting-tests) for released material and [first-emission evidence](hidden-use-counting-experiment.md#coordination-acceptance) for a signed pair. Reject stale-at-commit proof. Deliver a pre-I3 commit after the deadline and verify it as history. No I3 slot change, negative receipt or inference of success from silence. Include sparse, mixed, empty and missed rounds, then correction during and after the epoch. Compare public linkage, matched subsets and erased joins. Reject a per-person PSI output that groups W1 and W2 at the issuer. Use MI01, MI03, MH01, HC01, HC02 and HC04. In coordination row two with complete coverage require all three pairs at 299 and only W2 and Z in each later probe. No timing probe may rearm a slot. |
| NP09 | Reproduce all three singleton failures in both exact-use configurations. In H profiles give eligibility public targets and its entire permitted view. Detect a seeded participant/target index. Remove it. Swap the private holder assignments in separate valid fixtures with the same public acts. Vary X2, allowed sets, mixed author modes, denials, clocks and restored logs. Repeat [joint observations](persona-privacy-baseline.md#control). Reject reliable linkage even with the right cell codes. Substitute Alpha and all four profile pins, including matched wrong pairs, and drift consent before handoff. Refuse before disclosure. |
| NP09, H redemption | Hold qualifications and public inputs fixed. Redeem neither, one or both tickets, vary time, lose the reply and cancel before handoff. Require identical eligibility observations through L and restore, including traffic, quota, handle deletion and audit. Seed a callback, an early cleanup and a quota refund separately. Detect each. Separately vary public timing and measure inference under PV2. Run [HI01](hidden-use-counting-experiment.md#issuer-observations) once per configuration. Always test entitlement. Only a proven disabled coordination path makes the participation control inapplicable. Otherwise compare initial choice, later opt-in and withdrawal before, at and after grant expiry. No issuer signal. Check [private case events](hidden-use-counting-experiment.md#inference) under shared case control, with projection and issuer and at a polling audience member. Detect a seeded revision jump. Run MI04 per purpose, MH03 for disclosure and HC08 for coordination. Include the [availability reviewer](private-threshold-counting.md#availability-review) and test inference from sparse operator totals. Compare the shared HI01 result with the reader's final observations in MV2. Require the [MV3 joint control](private-threshold-counting.md#reference) to detect the count and original-epoch participation even without an I3 timing signal. Test the count alone in a later-epoch control. Refuse changes to the evaluation time or selective cancellation by an observer. |
| NP09, H retention | Select two hidden targets with different actual ends inside the same permitted lifetime class. Compare expiry of eligibility's opaque associations at L−1, L and L+1 seconds on live and restored stores. Require the same erasure at L. Reject a schedule that identifies the target or needs longer retention than allowed. |
| NP10 | Cut delivery between every two owners. Inspect stores, queues, replicas and restored backups one second before, at and after Q, each U and L. Compare known local commit and missing decision, then retry with a late token. Require no renewed preparation, extra debit, late release or raw tag. Rerun the r2 clock sweep and measure the whole combined workload. Use MI05, MH04, HC05, HC06 and HC07. Check tally coverage after point erasure and deletion at the separate audit deadline. Check that no qualification path or update history survives L. |

## Next actions

1. Privacy, domain, continuity and UI owners review F-01–F-07,
   the four expansions, disclosures and expected vectors. Record
   the design decision in [P112-017](../112-nymosium.md#tracker).
2. P112-018 evaluates G1–G6 separately for each purpose and their
   composition. Review [r1 controls](hidden-use-counting-experiment.md#verdicts)
   and [P112-027 finite evidence](hidden-use-finite-experiment.md#views)
   separately for each H configuration tested. Check the combined
   role views, retention and scope before [P112-029](hidden-use-protected-experiment.md#nomination).
   Include instruments and restored copies. Review the isolated
   [byte equality check](hidden-use-protected-experiment.md#equality)
   separately for each observer and coalition, including the
   earliest erasure of the key and tags. Review the [transient
   comparison of both endpoints](hidden-use-protected-experiment.md#local-delivery)
   and any [residual bin](hidden-use-protected-experiment.md#evidence)
   held between exchanges of one run under the same rules.
   No new operator view or extension of delivery retention
   follows. Return the scoped
   review for [P104-033](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#preflight).
   Assess actual measurements separately from ideal operations. Require the
   applicable P112-003 review. A frozen matrix would specify
   permitted observations only. Missing proofs
   or measurements still block handoff to P112-019.
