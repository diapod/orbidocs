# P112-024 – Private counting of Whisper sources

<a id="p112-024-and-p112-025-private-counting-of-whisper-sources"></a>

Status: **P112-024 revisions 1 and 2 frozen for design.**
[Revision 1](#design-review) covers exact results (2026-12-30).
[Revision 2](#suggestion-review) covers private suggestions and
[MS01–MS07](#suggestion-tests) under P112-028 (2026-12-31).
[P112-025](hidden-use-counting-experiment.md) specifies the H trials.
P112-027 owns execution. The P013 references remain separate.
Synthetic inputs only. No suite, operator mandate or deployment approved.

Based on:

- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/112-nymosium.md`
- [P112-017 profile H](persona-privacy-hidden-use.md#withdrawal)
- [P013 coordination](../013-whisper-social-signal-exchange.md#private-coordination)
- [P013 counting rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule)
- [P113 effects](../113-federation-accountability-policies-and-delegated-sanction-authority.md#persona-effects)

## Executive summary

A contributor reports two matters in topic W under different names
and then goes offline. A confirmed quarantine must remove both
contributions from current decisions in W. Publishing the two names
together would expose a relationship that the decision need not reveal.

**P112-024** defines one private threshold check for two questions.
Does the source count meet the condition for proposing or committing
a disclosure? Does it meet the minimum for proposing a room?
Matching, exclusion and counting stay inside secure multiparty
computation (MPC).
Each answer binds one purpose. **P112-025** specifies both tests
on synthetic H inputs, first separately and then together. Even
one bit per decision can reveal a common author to an observer
who already knows both inventories. [MV1](#owner-view) and [MV2](#emission-inference)
test this risk. [MV3](#joint-inference) shows how two correct answers
can reveal the exact count even without a change of status.

## Context and decision {#decision}

**Research decision, 2026-12-30.** Extract the counting step of
[P112-010](../112-nymosium.md#private-influence-counting). Keep its
late binding, epoch keys and lease comparison independent. Start
with H because its issuer already verifies the exact use at redemption.
This lets us test the decision boundary without first introducing
a public ciphertext or completing late binding.

| Alternative | Disposition |
| --- | --- |
| Give the issuer the intersection for one person | Negative control. A single answer can group that person's sources even if the participant is hidden. |
| Require authors to renew influence | Keep as the [lease comparison](../112-nymosium.md#holder-lease). Ordinary absence would cost an eligible author influence. |
| Apply the effect inside the threshold computation | First experiment. Test whether the inputs are complete, the decision timely and the observations within the permitted views. |

**Draft 2, 2026-12-30.** Draft 1 covered disclosure alone.
Keep that experiment and add a separate first-emission decision.
Reuse the computation. Each P013 owner retains its own trigger,
policy, verifier and commit. P112-010 still tests only disclosure
with late binding. Coordination with that input remains unreviewed.

Neither the 702-cell persona matrix nor Alpha authorizes computing
operators. Model them separately. Keep the existing P013 v1 counter,
publications, coordination and release rules intact. Do not mix
profiles in one total or run this experiment as a fallback.

**Revision 1, 2026-12-30.** The [frozen contract](#design-review)
supersedes the shared rules in draft 2. Keep two independent
questions. A common counter with an unrestricted query interface
would let owners isolate contributions. Review combinations before
enabling them, even with separate owners. Retain the joint experiment
as a negative control where that review fails.

## P112-024. Common decision contract {#contract}

P013 owns the question, inventory, counting rule and commit. P015
owns source and status verification. P113 owns the ordered remedy.
P112 owns private execution and its limits. The private counter that
reserves a unit before issuance never evaluates either question.
Computing parties get no standing authority to open a case, inspect
individual contributions, sign an artifact or change a threshold.

### C-01. Two permitted questions {#purposes}

Review each purpose and their composition separately. The [MV3 rule](#joint-inference)
applies before the schedule can authorize a point. Passing one
purpose alone grants no permission to combine the observations.

| Purpose and owner | Eligible inventory and rule | Authorized use of a positive decision |
| --- | --- | --- |
| [Disclosure](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting), the condition's counting authority | Apply the effective condition. In the original epoch exclude the protected author's exact source and require N others. In an eligible later epoch use checked N + 1 without linking authors across epochs. | Propose to the specified executor or check again at release commit with the required consent. Each phase has a separate authorization. |
| [Coordination](../013-whisper-social-signal-exchange.md#private-coordination), the admitted projection authority | Apply the participation policy before reducing contributions to sources. Protected signals default to excluded. Count every eligible source once against the policy minimum in this epoch. No author exception or later-epoch increment. | Freeze one threshold announcement and the linked room proposal. No release, automatic membership or ongoing right to query. |

The same admitted signal can qualify for one question and fail the
other. A protected signal needs explicit coordination permission
even if its disclosure condition has been met. A source contributes
when at least one of its original reports passes every check for
that purpose. A forward cannot confer participation rights.
Bind the complete inventory before applying the private filters.
Refuse a caller's preselected subset.

### Inputs and result {#inputs}

1. **Fix one question.** Authenticate one [purpose](#purposes),
   its authorized recipient, signed policy, scope, audiences,
   minimum, phase and scheduled attempt. Check all fields for
   that purpose. Refuse mixed or incomplete forms. Bind to the
   complete admitted inventory, current participation or consent,
   source status, effect head, signed round, evaluation point and
   earliest deadline. Establish coverage and order for each input.
2. **Verify the scope.** Feed protected evidence of the full inventory
   for that decision and the applicable ordered effects. Include
   corrections and expiry. Completeness concerns the pinned local view.
   A signature on a selected subset cannot prove coverage. Require
   continuity from the admission and effect owners through the cut.
   Missing coverage, ambiguous joins or a missing quorum defer the
   decision. Refuse a proven substitution or unauthorized request.
3. **Match privately.** For quarantine require the current P113
   authority and independent evidence from the original X1 check
   binding that instruction to the same entitlement. Verify both
   inside the computation. X1 learns no context. Never reopen another
   act. Apply I3 to every matching source of the topic in its own
   counting scope. I2 leaves existing weight intact. Both still bar
   new covered submissions on the separate admission path.
4. **Evaluate.** Check publication-time validity, retractions,
   current status and exclusions before deduplication. Apply
   coordination participation only to the coordination question.
   A refusal to join a room has no effect on either count.
   Count each distinct `source/ref` once in the authorized scope
   and compare with its effective minimum. Keep the [ADC rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule)
   local to disclosure. Never pool counts across issuers, profiles,
   audiences, contexts, purposes or epochs.
5. **Return privately.** For a complete decision return only
   `met` or `below` with evidence for those exact inputs. Keep the
   equality tests, matched handles, excluded sources, intermediate
   sets, filtered counts and per-person deltas inside the computation.
   Include what the owner can infer from its own inventory in MI04.
   Unavailable evidence yields no threshold bit. Give no office
   a per-subject receipt or match count. Test a common round receipt
   that proves coverage without reporting which effects matched.
   Its soundness is an open requirement. Test omission of a valid
   order that leaves all threshold bits unchanged. Correct bits
   alone cannot demonstrate that every order was processed.
6. **Fence the decision.** Check freshness and all pinned heads
   again at the owning commit. Bind the exact operation, authority,
   audience and slot to that commit. Any relevant change invalidates
   the pending result. An exact retry adds no observation. Recover
   committed bytes and evidence from the owner's journal without
   recounting. A later correction lifts only its own constraint.

**Separate coverage from observation.** Advance protected inputs in
fixed rounds, including unchanged cohorts. An effect applies at the
required cut even if nobody requests a decision. A round grants no
right to a bit. Before testing, pin a finite schedule, retry limits
and expiry independently of I3. Admit only a due disclosure proposal,
a real release attempt with a valid proposal and required consent,
or a scheduled coordination check for an unclaimed emission slot.
Stop coordination checks after first emission.

**Duty after comparison.** At admission P013 binds each phase to
a required owner action and its deadline or explicitly permits
discretion. Missing terms fail admission. The reference profile
requires the owner to record the proposal, decide an authorized
release request or commit a permitted pair when all phase conditions
hold. No point obliges anyone to supply consent, submit an intent
or join a room. A positive comparison alone grants no authority.
[Account for completion](#completion) separately from spending
the opportunity.

### C-02. One scheduled opportunity across replicas {#opportunity}

At admission fix one finite schedule under the independently
reviewed observation policy. The author binds the ADC terms to
the original condition. The authority admitting the coordination
policy binds its terms. Require independent evidence of admission
even for one purpose. The policy fixes the mode before applications
open. No applicant, decision owner, computing party or witness
chooses the mode or draws a preferred instant.

- **Exact tick.** Bind the policy's evaluation instants directly.
- **Private tick within a round.** Bind the rounds, point ordinals,
  admissible tick sets and window rule. Fix all intakes that may
  supply a round before opening the first. Collect applications
  through the last cutoff. Earlier intakes confer no positions,
  priority or advance view of occupancy. Pool contenders across
  intakes before selection. Draw privately once per round, independently
  and uniformly over all complete assignments allowed by the fixed
  rule. Commit the draw at final admission. Where each tick can take
  at most one point, draw a uniform injection of the selected points
  into the full set of admissible ticks. The draw also determines
  which ticks stay unused. Never truncate the tick set to the number
  of points or reserve positions for an earlier intake.

    Give the author a hiding confirmation of the bound terms. Reveal
    no tick, position, exact window or seed in that response. Operators
    receive no provisional bookings. Keep the mapping inside protected
    assignment until each execution role needs its own instruction.
    Check the assignment privately against the original terms at use.
    Require no author callback at assignment or evaluation. Test
    prompts, withdrawals, receipts and delivery times in MI04.

In both modes each point now has one immutable instant, an input
ordering rule, a half-open acceptance window and a finite retry
allowance. The window allows time to finish. Never move a point,
redraw after withdrawal, restart or failure, or let a retry change
the assignment. A missed evaluation is unavailable. No catch-up.
A retry can recover only an existing outcome.

**Check the whole window at admission.** Pin the witness cadence,
resolution, maximum jitter and absolute clock error. Let `g > 0`
be the maximum spacing between witnessed observations (including
resolution and jitter) plus the clock error. For an evaluation at
`e` in the required status round `[R, B)`, use the earliest mandatory
cut boundary for B. Require `R ≤ a < b` and `b + g ≤ B` for the
acceptance window `[a, b)`.

**Reserve time for reconciliation.** Pin the absolute clock error
`ε`, the earliest local erasure tick `D = b − ε` and a positive
budget `r` for obtaining disposition evidence, verifying the tally
update and durably witnessing it under the declared load. Include
delivery, padding, checkpoint cadence and uncertainty. Use an earlier
D if an applicable input expires sooner. Pin the latest permissible
terminal tick `d` with `d + r < D`. Equality collides with erasure.
Require the entire [witness sequence](#commit) for every allowed
outcome to fit in `[max(a, e), b)` with each upper bound at most d.
Allow time for reservation, computation, delivery and every required
contribution before the respective observations. Pin the last tick
for exposing a result that still leaves time for the owner action.
The budget r includes proving absence through d. Keep both guards.
Never increase d, reuse an unused margin or extend expiry on retry.

**Capacity.** At admission pin a fixed batch capacity C in slots
per operator, channel, protocol step and tick. Reserve the peak
concurrent demand across **all** schedules sharing that capacity,
including retries, acknowledgements, corrections and the final
message. Check shared physical limits too. Serialize competing
admissions privately. A joint batch requires separate allocations
for each purpose. Never rely on a negative result freeing a slot.
Refuse excess before admitting more work. Defer on unknown load.
Keep packet size and cadence fixed. Neither overflow nor a rejected
schedule can establish a duty or a miss for the excess work. If an
admitted capacity assumption fails, defer affected work and require
independent evidence for any attribution. Screen what admission
responses reveal about other schedules in MI04.

**Allocation before acceptance.** Bind the following rules to the
independently approved admission policy before taking requests.

1. Limit peak and cumulative epoch demand per applicant and per
   context. Charge ADC to the authorized author and coordination
   to the public projection authority. Check the latter directly.
   For ADC require [unlinkable author quotas](#author-quota) even
   across contexts. Count all schedules across replicas, signer
   changes and handovers. A cap per nym alone cannot establish a
   cap per author. Defer if continuity or privacy is unproven.
2. Keep a positive share at every bottleneck out of reach of any
   single applicant. On shared channels reserve an ADC share that
   coordination cannot borrow. Include the same protections for
   acknowledgements, completion and reconciliation. Fix a bounded
   booking horizon under one [calendar](#booking-calendar) for the
   shared resource. Before opening, pin an independent priority rule
   including tie breaking. Apply it to the whole pool, irrespective
   of arrival time. In that order test each complete schedule against
   all limits and the work already selected. Skip an incompatible
   schedule in full and continue. Never award part of a request.
3. For private assignment check timing, permissions, phase order
   and expiry at **every** possible tick. Check C, quotas and all
   reservations jointly for every allowed assignment, including
   previously booked work. With spare ticks, the real load at a tick
   can vary across draws. Keep padded traffic fixed. Exclude an
   incompatible request before drawing. Never sample until an
   assignment fits.
4. Charge a distinct authenticated application to its intake once,
   including a probe later refused for capacity. Use one durable order
   for applications, withdrawals, [retention changes](#shortening)
   and the admission commit. A withdrawal ordered first removes the
   pending schedule from selection. The request keeps its intake
   charge and spends no peak or epoch units. Commit
   the selected schedules, assignments and charges atomically
   against that same application set. After commit only the
   cancellation rules below apply. No charge or capacity returns,
   even before delivery. A retry adds no charge. Give one private
   decision per remaining application at a common size and cadence.
   Maintain padding when a request disappears. Disclose no
   withdrawal, competing applicant, free count or bottleneck.
   Include the admission decision itself in MI04.
5. Seal each intake before erasing its application charges. Seal
   the rounds covered by each admission commit. Never reopen them.
   At the last booking close stop admission for the epoch, even on
   restore. Apply [C-06](#retention) separately to peak and cumulative
   consumption. Preserve prior commitments.

Only admitted schedules create due points. A later refusal to act
cannot remove one. Test a separate screened capacity signal in
[MI04](#reference) only. No live refusal counter or new inspection
right follows from this contract.

Apply d to acceptance, completion of `below` and the last required
contribution. No new decision after d. Use the remaining time only
to establish the outcome and update the [tally](#availability-review).
A point without a request also needs a provable disposition by
erasure. If the update remains unverified at D, mark
coverage incomplete. It cannot revoke an already accepted decision,
extend retention or authorize another attempt.

Return `Refused` for an incompatible schedule before reservation
or disclosure of a bit. If required bounds are unavailable, defer.
If they fail after admission, defer affected points without retiming
them. Always check the [actual interval](#commit) at acceptance.

```text
Point = (scope, original_authority, original_slot, phase, ordinal)
Phase = adc_proposal | adc_release_commit | coordination_first_emission
```

For ADC use the original condition and logical release slot for the
audience, including across narrowing. For coordination use the
joint claim on [both P015 slots](#adapters). Ordinals name disjoint
windows per phase. Preserve the original point identities across
narrowing, key changes, policy revisions, handover and restart.
Bind the schedule, current authority, executor, intent and nonce
as applicable to the attempt. A replacement signer inherits the
spent history.

Never append, move, renumber or restore a point. Only an authorized
closure of the entire remaining phase or an accepted author-signed
ADC narrowing may cancel future points. Apply the latter exactly
as signed. Neither displaces a spent claim. Check these rules
against the original schedule and all accepted cancellations before
reservation. Refuse an invalid amendment without changing either
record. A missed check, loss of eligibility or a valid withdrawal
can block use without rewriting the schedule. Include repeated
admissions and selective non-execution in the observation review.
A new label cannot bypass the limits on overlapping queries.

| Ordered event | Private result and durable consequence |
| --- | --- |
| Before reservation | Refuse an unauthorized, malformed, conflicting or out-of-window request. Defer on uncertain authority, history or required inputs. Neither spends the point. Check the [joint policy](#joint-inference) first. |
| Reserve | In one durable order verify eligibility for this phase, the open slot and the due instant on the admitted schedule. Pin the complete question and cut to the point before computation. Exactly one replica wins. |
| Finish or lose the attempt | Every reservation spends the point, including abort, negative result, lost reply and failed acceptance. An exact retry can recover a previously exposed result only while authorized and valid. Defer on unknown outcome. Never rerun it. Refuse a different binding. |
| Accept | Only a verified positive result can advance the authorized phase under the [commit fence](#commit). An ADC proposal records its own acceptance and leaves the release slot open. A release or first emission claims its slot once. |
| Account | Establish [one disposition](#completion) for every scheduled point, including an unused one. Recovery of a committed decision can never supply a missing audit update after expiry. |
| Advance | Only a separately scheduled point may try again. Prove the terminal slot unclaimed and fence out delayed writers for earlier points of that phase before reserving. Unknown history blocks advancement. An empty restored row proves nothing. |

Keep a proposal and its subsequent commit check distinct. A commit
point needs a valid accepted proposal and the required consent.
A failed attempt cannot extend either. A fresh check after correction
requires its own point. Stop at the earliest applicable deadline.

Reject caller-selected subsets, overlapping probes and threshold changes
used to isolate a contribution. Bind retries to one authorized
decision. Bound inference across legitimate decisions too. A missing
round cannot silently restore a source or authorize release.
Never fall back to leases, clear counting or the last positive
decision. Failure creates no finding against an author.

#### Booking calendar {#booking-calendar}

For each pool fix the last intake cutoff, a later admission close
and enough time to select, draw and commit before the earliest
evaluation. Assign each round to exactly one pool. The last intake
cutoff ends applications. Admission close seals their disposition.
Keep the same calendar across owners, purposes and replicas sharing
capacity. Never switch calendars in response to demand or results.

| Calendar | Admission and scope |
| --- | --- |
| Epoch, reference | Pool every intake for all rounds sharing the epoch budget. Admit whole schedules together before the first evaluation. Each private round still has its own single draw. |
| Per round, comparison only | Pool every intake for one round. Accept only complete schedules that fit it, including both ADC phases where required. Refuse a schedule spanning rounds. Never split it or grant permission to add points later. Carry cumulative limits forward until the last booking close of the epoch. |

In either calendar an application missing the cutoff cannot enter
that pool. A new condition may seek a later open pool only within
its original authority and validity. Do not roll over an application,
move an admitted point or extend a disclosure window. In the comparison,
check later pools against earlier commitments, including joint
observation limits. No readmission of an existing schedule.

#### Shortened retention {#shortening}

Before opening, the admission policy names the shared dependencies
of each pool and who can change their deadlines. Classify data by
which decisions need them. Storing requests in one batch gives no
applicant authority over another request or the shared clock.

**One application.** Refuse only the request if its initial deadline
cannot cover admission. Bind a withdrawal or shortening to the
authorized controller, pool and exact pending request. Reject a
substitution. Replaying a removal has no further effect.

A valid shortening withdraws that request alone. Erase the admission
copy of the condition, its individual proofs and other request data
by the new deadline under [C-06](#retention). This deadline cannot
change the lifetime of the shared spent set. The application charge
stands until intake close. If intake already closed, leave it sealed.
No peak or epoch charge, due point or interruption follows.

Preserve the cutoff and the relative priority of the remaining
requests. Select from the surviving set once at the scheduled close.
A competitor may now fit.

**Shared input.** Only an authorized change to a prerequisite for
the pool, such as its policy, common inventory, status coverage,
capacity or quota evidence, can change the pool close. Refuse an
incompatible calendar before opening. If the deadline shortens
after opening, keep the scheduled close whenever it still fits.
If it no longer fits, allow an earlier internal commit only under
a predeclared rule after the original last intake cutoff. Preserve
eligibility, priority, one draw, sufficient time for erasure and
outward cadence. Never select from a truncated intake.

If neither close fits, defer the affected pool. Seal it against further
applications before erasure, even if the cutoff has yet to pass.
No partial booking, redraw or refund of application charges. If
cumulative evidence must expire, close the remaining epoch budget
as well. In both cases a change ordered after commit preserves
charges and cannot rearm a point. Recheck live authority at use.

**Recovery before admission.** A withdrawal changes the pending set
while leaving the spent set unchanged. Reuse the [coverage witnesses](#trust)
to attest one current hiding checkpoint for the pool. Bind the
pending set, quota state and intake seals at the same position in
the admission order. Refresh the padded commitment on a fixed
cadence, even when idle. Expose no request identifier, change flag
or per-request proof.

Fold each withdrawal into protected state before erasing its inputs.
Verification of the next checkpoint must work without the removed
request. Never delay erasure for a witness. Before serving retries,
writing or committing selection after restore, verify freshness
against the current independently witnessed state, including intake
closure. Fence stale writers. Never combine an earlier pending set
with newer quota evidence. Missing inputs cannot prove withdrawal.
At close, defer the whole affected pool if its joint state remains
unverified. Seal the outcome in the admission manifest and retire
the checkpoint. Only final admissions create due points.

#### Unlinkable ADC author quotas {#author-quota}

Hold the contexts, their counters, permitted outcomes and traffic
constant. Admission must be unable to distinguish two reservations
by one author in different contexts from one by each of two authors.
Apply this to the joint view across intakes, replicas and handovers.
An opaque value repeated per author and epoch fails this test.
Measure inference from the outcomes themselves separately in MI04.
A quota refusal gives no authority to identify or trace its author.

**Research dependency.** Require the [holder continuity property](../112-nymosium.md#epoch-secret)
for the entire booking period. Bind one hidden quota secret per
authorized author across all eligible nyms, devices, renewals and
recovery paths. Prove this binding under a current credential.
Neither changing keys nor losing the secret grants fresh allowances.
Defer ADC admission when continuity is unknown. Use a separate quota
domain. Never share a source tag or expose a condition to eligibility.
The synthetic reference may model this property. A real ADC adapter
needs evidence for it and [P104 review](../104-post-quantum-cryptographic-migration.md#persona-review).
This does not require adopting late binding for H.

**Candidate for comparison.** Use bounded one-use tokens. Keep the
serial private even from the admission verifier. Verify a
zero-knowledge proof of the relation
`serial = PRF(s_quota, encode(domain, resource, family, period, i))`.
Bind the same authorized holder to the condition and all charges
in a request. Prove the hidden index is in range and the units
cover the entire request, including retries and final messages.
Bind the proof to a fresh challenge, intake, committed request,
policy and allowed assignments. Derive serials only from the fixed
quota inputs above. An intake change resets only the application
allowance. Changing context, signer or policy revision resets none.

| Family | Stable resource and period | Reference allowance |
| --- | --- | --- |
| Peak | Shared operator capacity, channel, step and absolute tick | Indices 1–8. In the mixed run only index 1 may claim the protected ADC share. |
| Epoch | Same capacity, channel and step over the booking epoch | Indices 1–24 across intakes and ticks. |
| Application | Entire shared admission pool and intake | Indices 1–10 across contexts, including refused probes. |

Keep resource identities stable across operator changes. Check
context limits separately. For private ticks the holder authorizes
the possible charges in advance. Protect even the unused serials
and comparisons from observers. Require distinct units for duties
that can coincide and a separate epoch unit for every duty even
when ticks differ. If all duties can land together on a single tick
in a permitted assignment, peak limits effectively cap the round
at eight per author and nine per context in the reference run.
Overlapping candidate sets alone do not imply this. An injective
draw rules out that collision. Check the maximum joint load for
each channel and step, including later messages.
Spend only the assigned peak units and the actual epoch demand once.
Discard unused alternatives. An application charge stands even if
no schedule is admitted.

**Verifier boundary.** Check proof bindings, candidate conflicts
and spent-set membership inside protected computation. Update the
protected spent sets atomically with the corresponding charges.
Bind evidence to the current pool, policy, authorized assignments
and transition between witnessed states. The verifier checks the
whole transition. It cannot request a comparison for a subset,
alternative ordering or hypothetical draw. Deliver each private
decision only to its applicant.

Neither the verifier nor any operator receives clear candidate,
selected or spent serials, indices, equality bits or stable substitutes
such as deterministic digests. Hide repeated access patterns too.
Require fresh hiding presentations and apply the [coalition tests](#trust).
If the verifier needs clear serials, reject that design.

Equal candidate serials can occur in two contexts when the same
author reuses an index across overlapping tick sets. Accept this
overlap only if every permitted assignment keeps actual spends
distinct. Check even unused alternatives privately. No public
comparison or disjointness requirement across the entire round.

Deduplicate an exact retry only while both intake and request
remain open. Once withdrawn, neither the original submission nor
a fresh proof for the same spent unit can recreate the request.
A new application needs fresh authority and a new intake unit.
Never carry a submission into another intake on retry. No issuer
lookup, tracing on excess use or recovery of the holder secret.
See [retention](#retention).

Compare the use limits in [k-Times Anonymous Authentication](https://doi.org/10.1007/978-3-540-30539-2_22)
and periodic bounds in [How to Win the Clone Wars](https://www.microsoft.com/en-us/research/publication/how-to-win-the-clone-wars-efficient-periodic-n-times-anonymous-authentication/).
Exclude their identification mechanisms. Neither precedent qualifies
a suite, a post-quantum profile or the private assignment protocol.

### Two ways to supply a private match {#adapters}

| Input owner | Binding to verify inside MPC | Profile-specific limit |
| --- | --- | --- |
| P112-025, H first | Match protected qualification and issuance records by the existing scoped ticket handle, then resolve the admitted source and effect scope. | Keep eligibility blind to redemption. Test completeness through L. Add no public `influence/ref`. |
| P112-010, late binding | Compare epoch-protected `influence/ref` values bound to each presentation and the authorized withdrawal. | Keep the [shared PRF and encryption keys](../112-nymosium.md#influence-views), rerandomization, epoch isolation and holder reset in P112-010. |

Keep the input path distinct from the question. Bind both to the
profile. The two H purposes share the handle adapter. P112-010
supplies only its own disclosure input. H cannot reset a late-bound
source. Neither adapter exposes a lookup operation, transfers a
match list or inherits another path's mandate, keys or verdict.

Use these internal values for comparison, without defining wire
bytes. Keep the two audiences distinct even when they coincide.

```text
Scope    = (federation, profile, issuer, context, counting_audience, epoch)
Purpose  = Disclosure(condition, narrowing, basis, original_source,
                      release_slot, release_audience, executor,
                      proposal_or_commit, intent_if_bound)
         | Coordination(participation_rule, projection_authority,
                        emission_slot, publication_audience, pair_intent)
Question = (input_path, scope, purpose, recipient, policy, minimum,
            point, attempt_binding, schedule_root, cancellation_head, mandate,
            allocation_policy, assignment_commitment,
            completion_rule, witness_plan,
            observation_policy)
Cut      = (coverage, round, evaluation_time, deadline)
Coverage = (inventory, permission, source_status, ordered_effects,
            match_inputs, scope_and_topic_rule)
Entry    = (owner, scope_binding, revision, head, through, validity,
            continuity_evidence)
Decision = Verified(question_binding, cut_binding, met, evidence)
         | Deferred | Refused
```

`met` is a Boolean only in `Verified`. Bind the purpose tag and its
full payload even when the scope, minimum and Boolean are identical.
Keep internal bindings private. A recipient verifies a separate
purpose-specific statement for a successful commit. A negative
decision, refusal or deferral produces no public artifact.
Keep error detail local to its authorized owner. Never expose
which private check failed, even on repeated calls. A different
cut requires a new authorized evaluation. No caller chooses a cut
to probe a change.

For coordination the first crossing means the first scheduled
positive check to commit. A transient crossing between opportunities
can go unannounced. Reuse [P015's slot](../015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#renewal-preview-and-first-emission)
`(profile, context, epoch, kind, authority)` for both kinds in one
transaction. The decision pins the audiences and policy. Changing
a policy revision, proof or signing key cannot create a fresh slot
for the same authority. Each authority can attest only to its own
admitted view. No global first crossing follows.

### C-03. Complete inputs at one cut {#input-coverage}

Each component of `Coverage` binds one or more protected `Entry`
values. The signed profile defines required owners and partitions,
including empty ones. Check the full set against that independent
manifest. `through` attests an ordered prefix complete through the
required boundary. Pin the reference to its predecessor and validate
authorized additions, corrections and expiry. Never export these
entries in a public receipt.

| Input | Authority and check |
| --- | --- |
| Inventory and permission | P013 binds all admitted contributions and retractions, the authorized audience and the current condition, consent or participation state for the phase. |
| Source status | P015 supplies publication validity, source and renewal continuity and status for every required partition. |
| Ordered effects and scope | The P113 execution owner supplies the complete applicable prefix, including corrections and empty rounds. Verify X1 targeting and the authenticated mapping of contexts to topics for that revision inside the computation. |
| Match inputs | H proves [both offices' coverage](#coverage) independently. Late binding supplies its own presentation and withdrawal evidence. Pin the adapter and its complete coverage to the question. |

Require an authenticated common cut across these **different**
revision sequences. For each cross-owner reference verify that the
referenced entry belongs to the certified prefix and was effective
there. Require the exact heads effective for the phase. A pending
change belongs to its ordered boundary. Do not equate
revision numbers or choose the latest available head independently
at each owner. A round receipt covers all required updates, including
those that leave the bit unchanged. It cannot certify an arbitrary
subset supplied by the requester.

Refuse a demonstrated substitution, omission, fork, rollback or
incompatible binding. Otherwise defer if a required prefix, freshness,
order, match or quorum cannot be established. A malformed question
is distinct from a missing response to a valid question. Only a
complete authorized evaluation can return `Verified(false)` or
`Verified(true)`. The distinction between failures stays with the
authorized owner. No per-person error channel.

### C-04. Evaluation and acceptance {#commit}

The P013 owner serializes each proposed transition with changes to
its own heads. Independently witnessed input boundaries establish
which external revisions are effective. An independent time and
order witness certifies padded journal prefixes on a fixed cadence.
Require continuity even for empty intervals. The witness vouches
for time and order alone.

**Bound the transition on both sides.** Use the last authenticated
prefix that excludes the transition as the lower fence and the first
authenticated prefix that includes it as the upper fence. Prove
append order, position and both time bounds against the same journal.
Allow for resolution and clock error on both sides. A witness first
covering the entry later supplies only that later upper bound. Late
delivery of an earlier authenticated observation preserves its
original bound. Preparation time and the owner's clock cannot narrow
the interval.

**Order of observations.** Pin one plan at admission. In both
plans prepare the authorized intent first. Use the same input cut
and order all intervening changes against the owner's journal.

- **Atomic.** In one conditional transition verify the comparison
  and, if positive and still authorized, accept the bound intent.
  One closing prefix can cover both. Release no bit until
  that transition is witnessed and resolved. On failure withhold the
  bit and account for the failed attempt. Never prepare an intent
  from an answer learned inside this transition.
- **Sequential.** Verify the first witnessed interval before exposing
  the bit to the owner. For a positive answer require a later prefix
  covering the owner transition, allowing for delivery and processing.
  A prefix already closed cannot include an action taken in response
  to it. Reserve both observations even when `below` will use only
  the first. If the second can no longer fit, withhold the first
  bit too. An exact retry cannot be a first exposure after the
  delivery deadline.

At acceptance recheck authority, phase, slot, intent, permissions,
all effective heads, time and the spent point in one ordered step.
Require the whole interval to start at or after evaluation and fit
the same effective cut, point window and all freshness and consent
limits. Enforce [the terminal bound](#opportunity) on the entire
interval for bit release and acceptance under the selected plan.
Account for a bit already exposed even if acceptance later fails.
Refuse a provably stale or late preparation. Defer if the interval
straddles a required boundary or order is unknown. Use [H's rule at equality](persona-privacy-hidden-use.md#rounds).
In H status age at most 300 seconds and the current five-minute
round are independent requirements. Charge uncertainty to the
original deadline. No permitted clock error extends it.

Record the decision binding, intent, authority, signer, audience,
epoch, effective cut and conditional slot transition atomically.
Bind the coordination intent before deriving record IDs. The
transition takes effect at its original position only when these
checks establish acceptance. Until resolved, fence competing
writers and withhold delivery. If the best provable interval still
straddles a required boundary, close that attempt as `Deferred`
without accepting the transition. The point remains spent. If the
disposition itself is unknown, defer any new claim until the journal
proves it. Recover an accepted result without another query and
respect the original hand-over limit.
Keep a proposal private to the counting authority and executor.

**Offline verification.** The recipient verifies the original mandate,
the positive comparison and independent evidence of acceptance of
this intent at the required cut. Bind the effective policy, authority,
audience, epoch and witnessed commit interval. Keep private heads,
individual exclusions and I3 timing out of the statement. Verify delivery
against any separate hand-over rule. Neither delivery time nor the
reader's current round changes historical acceptance. If a candidate
cannot attest that order and time privately, leave the route unresolved.

### C-05. Trust boundary for the reference run {#trust}

Declare the following roles even on one synthetic host. Use three
separately controlled computing parties for the reference faults.
Require all three for a result. Test privacy and correct result or
abort with any one faulty party. No availability claim under faults.
This is a test assumption. A different quorum needs its own review.

| Role | Permitted observation and limit |
| --- | --- |
| Eligibility, issuer, execution and X1 | Only their own authorized inputs. No indication of another role's matches, redemptions or counting activity through responses, errors or cleanup. |
| Coverage witnesses | Padded hiding checkpoints for [pending state](#shortening), fixed rounds, continuity and completeness of required partitions and admissions. No activity label, membership or personal receipt. |
| Protected schedule admission | The verifier checks evidence of [protected quota accounting](#author-quota) and allocation. Bind ticks only at final admission. No clear serial, equality signal, schedule lookup or caller-chosen permutation. |
| Independent reconciler | Protected transitions and expected closing checkpoints under a separate mandate. No clear question, attempt, threshold bit or incremental total. Attest coverage privately to the delayed review. |
| Time and order witness | Padded journal and contribution commitments, scheduled operators, order and clock bounds. No visible per-question position, participant, result or distinction between a real and empty batch. |
| Contribution delivery witness | Ordered padded delivery and acknowledgement prefixes, channel identity and bounds. No clear share, duty or per-question receipt. |
| Computing party | Its protected input shares and fixed public schedule. No reconstructed row, intersection, result or caller-selected failure detail. |
| P013 owners | Each owner's existing inventory and decisions for its authorized phase. Model their combined observations even under separate control. |
| Independent availability reviewer | Only the delayed, screened [operator totals](#availability-review) and coverage status. No attempt log, condition identifier or threshold decision. |
| Executor and readers | The executor can receive a valid ADC proposal. Readers see only the applicable historical public evidence and observable delivery or silence. |

Keep witnesses independent of input suppliers, decision owners and
computing parties. Assume honest time and independent reference
checkpoints for the fixture. A missing witness blocks acceptance.
Test malicious suppliers singly against those anchors, including
an omission before signing. An undetectable omission fails the route.
Test each owner or office together with one computing party, both
decision owners together with one party, and the public observer
with each. Include the admission verifier alone and with any one
party handling protected quota checks. Compare with the information
already held by each group.
Run the [two-office control](#limits) separately. Retain the stronger
[late-binding tests](../112-nymosium.md#mpc-acceptance) on that path.

**Availability limit.** The owner, any one computing party and any
indispensable witness can each prevent a decision. A failure before
reservation can waste a scheduled instant. After reservation even
an abort spends the point. Repetition can silently exhaust a
condition's entire schedule, including one protecting a whistleblower.
This is a censorship risk even with correct counts. Never lower
the quorum, switch to clear counting or issue replacement points.

**Reference assumptions.** Separate control of journal time and
order, contribution delivery, coverage, reconciliation and review.
The reconciler operates independently of the owners, input suppliers
and decision quorum. Keep private assignment independent of those
roles, the reconciler and the author. These are synthetic roles.
Require P112-017 review of any additional H observation or retention
before adopting an H profile.
The reference model relies on independent attestation of the
protected fold. P112-026 may compare proof-based verification.
Neither the decision quorum nor its owner can veto a coverage gap.
No witness decides fault.

| Failure under test | Evidence still required | Disposition |
| --- | --- | --- |
| Unmet operator duty with both witnesses intact | Complete prefixes and verified duty | Attribute the first proven failure once. |
| Delivery witness fails | Independent terminal abort evidence, separate evidence of witness failure and verified fold | Use `unknown` only if that failure prevents attribution. A verifiable signed abort still identifies its operator. |
| Journal order or time lost | No independent bound on the transition | Defer acceptance. An unresolved disposition at expiry leaves a gap. |
| Missing schedule coverage, reconciliation or closing checkpoint | No independent confirmation of the required update | Incomplete coverage even if the decision succeeded. |

For the second row, model a witnessed terminal abort of the
computation without a named operator and a separately attested
outage of the delivery witness. For this control the independent
time journal covers the terminal marker and coverage witnesses
attest failure of the scheduled delivery checkpoint. A missing
sender batch alone proves no witness outage. If either fact is
unavailable, report a gap. A shared failure that also destroys
evidence of the update cannot qualify for `unknown`.

#### Evidence of a missed contribution {#contribution}

Require identifiable interruptions in the reference run. Before
any attempt, fix each computing party's duties, delivery channel
and deadlines for every protocol step, including the final message.
At a fixed cadence each operator submits an authenticated, fixed-size
batch of hiding commitments through the time and order witness.
Use fresh padding at every step, including idle rounds and rounds
after an abort. The witness can observe which operator's batch is
missing. It must see no activity per question.

Bind a real duty privately to a verified reservation, party, step
and deadline. Require both a valid, timely commitment and a valid
matching share made available on time through the agreed channel.
A valid share cannot replace a missing or invalid commitment.
A commitment alone cannot establish delivery. Require a complete
witnessed prefix for each channel through its own cutoff, covering
every scheduled sender. Witness delivery independently of the
commitment. Pad both channels and their acknowledgements on the
same fixed schedule, including empty rounds. An empty required
slot in a complete prefix can prove absence. A gap in the prefix
cannot. Verify timely delivery or its absence privately
before erasure. The witness attests time and order only. It never
evaluates a share or learns which obligations were real. A claim
by a recipient alone cannot establish omission.

For an interrupted attempt require independent evidence of the
first terminal event. Check a signed abort against its reservation.
For a missing or invalid contribution prove the duty and either
absence at the cutoff or an authenticated violation. Ignore forged
traffic and superseded errors corrected on time. Charge no duty
after termination or for padding. Predeclare a deterministic
tie-break for simultaneous failures. Before discarding shares at
completion or abort, secure the protected disposition evidence
needed for the fold. Account for `below` as completed without
copying the bit. Bind the category and applicable role and operator
to the existing claim until the [C-06 cutoff](#retention).
No transferable point label, share, caller-supplied reason or
public complaint. Reject any design that needs cooperation from
the failing party to detect its omission.

Compare [Ishai, Ostrovsky and Zikas (CRYPTO 2014)](https://crypto.ethz.ch/publications/IsOsZi14.html)
on identifiable abort. Here a missed contribution identifies the
unmet duty. A partition can produce the same evidence as deliberate
silence. Neither establishes intent or personal fault.

#### Completion after a reservation {#completion}

Classify one scheduled point in private. Check the first decisive
event in the admitted order, including [contribution failures](#contribution).
Before reservation count an owner miss only for a proven eligible
duty with a complete journal showing no reservation. Exclude an
authorized cancellation or proven ineligibility. Any remaining
uncertainty at expiry leaves a gap. After reservation use
the following cases when no earlier interruption decides the point.

| Established history | Protected disposition |
| --- | --- |
| Verified `below` or witnessed acceptance of the required intent | Completed. Loss of the reply or later delivery failure cannot change this result. |
| Valid withdrawal, expired consent, superseded basis or another proved stop before acceptance and no later than the action deadline | Lawful stop under the phase rule. No duty to override consent. |
| An admitted discretionary choice followed the authorized procedure | Lawful conclusion. Never infer discretion from silence. |
| Mandatory step remained due through its deadline and the owner did nothing | Count one owner miss if the evidence below is complete. |
| Delivery, continuing authority, order or disposition cannot be established | Unresolved. Carry a gap at erasure. |

For a sequential miss prove timely delivery of the actionable
result to the owner, the previously admitted duty, intact permission
and sufficient time to act. Require a complete journal through the
deadline proving neither action nor lawful stop. In the atomic plan
check the duty to submit the prepared transition using the same
test of readiness and absence, without exposing a preliminary bit.
A missing receipt, a missing personal confirmation or a timeout
alone cannot establish a miss. Resolve ties by the signed procedure,
never by a later observer's choice.

Merge early and late owner misses in one category. Keep stage,
reason and answer out of the tally. Apply the disclosure check
even if an observer knows which requests were reserved. Include any
inference from that category in MI04. No retry, automatic acceptance
or duty to publish follows from this accounting.

#### Protected availability review {#availability-review}

At admission name a reviewer independent of the decision owners,
operators and witnesses. Reuse the [P113 oversight route](../113-federation-accountability-policies-and-delegated-sanction-authority.md#oversight).
Preserve alternate intake. Repeated interruptions or missing audit
coverage trigger an availability investigation and, where warranted,
review of the operator's mandate. These counts cannot establish intent,
sanction anyone, reopen a point or alert a condition's author.
An author notification would need a separate observation review.

**Bounded follow-up.** The independent reviewer controls the referral
and all follow-up within the original audit interval. Pin enough
time for review and response before admitting the policy. At the
tally deadline close any unfinished inquiry as inconclusive and
erase the referral, work notes, outputs and copies. An ordinary
P113 case can proceed only on a separate mandate and independent
evidence. It may not inherit the tally or preserve any audit trace.

Each P013 owner supplies evidence for **every** scheduled point,
including ones with no request. The independent reconciler verifies
the protected fold before point erasure, in durable order of closure.
A retry, restore or handover cannot add another increment. Account
for exactly one disposition and at most one interruption per point.

- After reservation count at most one [interruption](#contribution)
  per point. Attribute an authenticated abort to its role and operator.
  Count a proven failure of either the commitment or the delivery
  under `missed-contribution` for the responsible role and operator.
  Count affected points. A retry or a second failed message for
  the same point adds nothing.
- Use `unknown` only when an independently proven abort cannot be
  attributed because a required witness failed. Keep it outside
  operator totals. Require independent evidence of witness failure
  and a verified tally update. A timeout alone proves neither abort
  nor omission. If these checks fail, mark coverage incomplete.
  Failure to attribute a proven breach with intact witnesses also
  fails the reference trial.
- Count a proven owner miss for an eligible point without a
  reservation or for an omitted [required completion](#completion).
  Invalid requests do not excuse skipping a due check.
- Exclude authorized cancellations, proven ineligibility, lawful
  stops, discretionary conclusions and completed decisions.

**Independent close.** Before intake the coverage witnesses bind
the authorized calendar and expected pool closes to a hiding
manifest for each mandate, purpose and evaluation epoch.
Include every owner and partition, even empty ones, with their
deadlines and expected closing sequence. As decisions occur, chain
admissions, pool closes and authorized changes in order. Require
a closed prefix even for an empty or deferred pool. An unverified
close leaves a gap. Never extend an existing schedule. Pin the
final close after all point deadlines and before review.
Keep an independent copy of the expected closing commitment on
the protected oversight path. Only fixed cadence and padded roots
may reach the witnesses outside their own authorized inputs.

Before each D the reconciler must verify the transition from
the previous checkpoint against the due prefix. Advance the tally,
coverage and closure position together. Propagate gaps irreversibly.
At the scheduled final close attest that the last verified position
covers every required partition through its terminal boundary. Use
only the protected accumulated state. No rereading expired points.
At review the independent oversight route checks the seal against
the expected end inside the screening step, before anyone sees a
result. A stale, missing or unverifiable seal yields incomplete coverage
by default, even if the owner and reconciler both disappear without
reporting a gap. Only an authenticated complete empty close proves
zero obligations. A demonstrated contradiction invalidates the
claim and triggers review under the same screening rules.

**Coverage.** Check the fold against the independently admitted
schedule, effective cancellations and witnessed journal before point
erasure. The time witness certifies only time and order. Require
independent evidence for each outcome, including ineligibility.
If an owner goes silent, a commit remains unresolved or a replica
crashes, verify the outcome and the tally update by the original
erasure deadline. Otherwise mark coverage incomplete through review.
Never infer a zero, an abort or a free slot from missing evidence.
With partial coverage, independently verified disjoint increments
give lower bounds only. If their integrity is uncertain, withhold
even those bounds. Screen every bound and gap as a disclosure.

Bind tally and coverage to a hiding commitment at each witnessed
checkpoint. Fence stale writers. Pad updates even when idle. Store
only epoch, role, operator, category and count in the tally. No
condition, point, topic, participant, exact time, bit or reason.
Keep no readable intermediate totals or events that reveal increments.
Apply [Private Reconciliation](private-reconciliation.md#experiment)
to the full admitted schedule. Its proof remains open. Require
independent control of the audit even if a computing party blocks
every decision and then refuses to cooperate. The protected update
must be recoverable without the owner's final report. Reject a route
that cannot detect omissions. A missing proof never postpones
erasure.

Allow one delayed review per closed epoch. Pin the delay, minimum
cohort, escalation criteria, suppression rules and erasure deadline
at admission. Schedule the review strictly before tally erasure.
Screen the complete view, including coverage flags, referrals,
complementary totals and differences across epochs. Apply these
checks before the reviewer sees any values.

**Separate cohorts.** Keep independent tally namespaces, keys,
checkpoints and review thresholds per mandate, purpose and evaluation
epoch. Group across conditions and contexts only inside that scope.
Apply the escalation threshold per role and operator inside it.
Handover preserves the original obligation and the operator on duty.
Never combine purposes to meet a minimum or trigger a referral.

Check the cohort at admission and as points close, without keeping
a list of contributors to the tally. Count independent conditions
for ADC and independent emission slots for coordination. Three
attempts on one condition do not form three independent cases.
Count the original ADC condition once across proposal, release,
audiences and narrowing. The two P015 slots claimed by one pair
supply one coordination unit. Changes of key, replica, operator
or policy cannot multiply either unit. Require private evidence of
distinctness before relying on the minimum. Suppress on uncertainty.
If a breakdown or even an alert would identify a condition or
coordination slot, withhold it. Use the same scheduled general
check for sparse cohorts even when no interruption occurred. No
running totals, public breakdown or transfer to P113 case statistics.
Test the reviewer with the other observers in MI04.

### C-06. Retention and historical review {#retention}

Before reservation bind the following limits to the profile. Apply
the earliest owner limit to every copy, including restored backups.
If the limits cannot coexist, stop that route.

| Record and owner | Last use and erasure |
| --- | --- |
| Inputs at their owners | H erases spend details by ticket expiry and potential and actual joins at their shared [L cutoff](persona-privacy-hidden-use.md#withdrawal). Late binding keeps its own epoch destruction rule. A pending attempt grants no extension. |
| Working shares, matches, openings, private diagnostics | Computing parties erase at completion or abort, including crash cleanup before resuming. Abort by the earliest input expiry or point deadline. |
| Preparation and private result at P013 | End reuse on acceptance, invalidation, point close or earlier expiry. Erase by that boundary. Keep only the authorized proposal or acceptance evidence under its own deadline. |
| Spent or missed point at P013 | Retain only the claim or miss and protected interruption evidence until the earliest possible close. Erase any point bindings in contribution proofs and witness material by the same cutoff. Fence old writers, including restored replicas. If clock or order is uncertain, block writes. Never extend retention. |
| Application intake | Keep protected spent application serials independent of pending requests. No link to a condition or requester. A withdrawal never restores the unit. Seal intake before erasing its spent set and probe state at intake close. |
| Admission checkpoint | Replace the hiding checkpoint as the pool advances. Erase it at pool close. Openings, retry state, ordered updates and recovery copies expire with their respective inputs. Keep no identifying tombstone or history of removed requests. |
| Individual pending request | Erase the request, condition copies, proofs, candidate serials, alternatives, charge authorizations and reply route by the earlier of pool close and its own retention deadline. On withdrawal exclude it from the current protected set before erasure. Fence stale copies on restore. |
| Shared pool state | Close and erase by the earliest applicable **shared input owner's retention deadline**, independently of the action deadline d. Apply the [shortening rule](#shortening). Erase the draw seed, protected spent peak set and round loads at pool close once ticks are sealed against further booking. No applicant history or refusal log. |
| Shared epoch budget | Retain only protected spent epoch serials, cumulative authority and context consumption and any capacity bounds needed by later pools. Erase at the last booking close for that epoch, even if rounds have yet to execute. If required erasure comes earlier, seal the epoch against further booking first. Preserve the hiding closure checkpoint under the manifest deadline. |
| Assigned points | Keep each binding separately from the draw. Erase its opening and point links by the point cutoff. No quota material in the acceptance journal. |
| Contribution channels at witnesses | Keep commitment, delivery and acknowledgement journals separate from acceptance. Erase point links and openings by the applicable point cutoff. Expire padded batches, sender gaps, times, indices and copies on a fixed schedule after their last required check, at the latest by the tally cutoff. No P113 use, including as independent evidence. |
| Protected availability tally and coverage | Erase all copies, including suppressed cells, referrals, investigation notes, review outputs and checkpoint openings, at epoch end plus the finite audit interval. No extension for late review, investigation or restore. Never keep per-point material under this clock. |
| Slot and historical acceptance at P013 | The owner's journal preserves the claim, accepted intent and evidence under the existing slot, audit and hand-over rules. Pin these deadlines separately. Loss of history never opens a slot. No private input, failed bit or reusable match in this record. |
| Released statement or pair | The authorized publication follows its own retention policy. Its bounded evidence must remain verifiable offline for its permitted lifetime. No access to the private journal. |

Of the witness material only hiding roots and bounded acceptance
proofs required for historical verification may survive the audit
under the accepted evidence deadline. The acceptance journal must
verify without opening the contribution journals or revealing gaps,
senders, batch positions or activity. Include the manifest, protected
closure state and final seal in tally erasure. Expire all per-point
material used for closure with the original point.

After input erasure an auditor can check the authorized decision,
scope, evidence and order at acceptance. The auditor cannot reconstruct
the contributor set or settle an unknown outcome by recounting. Never
extend H for review. Only the [late-binding exception](#review)
permits recomputation within its original review period.

## P112-025. First experiment with H {#experiment}

**2026-12-30.** The [H design](hidden-use-counting-experiment.md#experiment)
and its cases now live together. P112-027 owns the run. The shared
revision 1 decision and its acceptance cases are unchanged.

### H inputs {#handles}

[Permitted joins and their limits](hidden-use-counting-experiment.md#handles)

#### Qualification coverage {#coverage}

[Independent obligations](hidden-use-counting-experiment.md#origins)
and [complete live ranges](hidden-use-counting-experiment.md#coverage)

#### Issuer observations {#issuer-observations}

[Comparison at redemption](hidden-use-counting-experiment.md#issuer-observations)

### Disclosure fixture {#fixture}

[H disclosure histories](hidden-use-counting-experiment.md#fixture)

### Coordination fixture {#coordination-fixture}

[H first pairs](hidden-use-counting-experiment.md#coordination-fixture)

### Same inventory, different questions {#joint-fixture}

[Joint comparison](hidden-use-counting-experiment.md#joint-fixture)

## Implementation recommendations {#reuse}

For availability use the [P112-026 model](private-reconciliation.md#reuse).
Compare the same obligation and outcome checks against qualification
coverage in H. Keep operator mandates and checkpoints separate.
No successful tally grants a new counting opportunity.

1. Start with [P013's evaluator and journal](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#implementation-recommendations).
   Compare an isolated clear reference with a model of the permitted
   inputs and outputs on the same events. Keep exact filtered
   counts and truth labels in the harness. A model can disprove
   a design but cannot qualify MPC.
2. Before evaluating a suite, document every input owner, signed
   coverage boundary, failure output and deletion time. Reuse P015
   status validation, P081 claim checks and P113 effect ordering.
   Require separate controllers for computing operators, both offices,
   the counting owner and execution custody. Specify tolerated
   collusion, quorum, malicious inputs, abort and recovery. No
   general decryption or matching service.
3. For an independently reviewed candidate, repeat with isolated
   parties. Measure worst withdrawal delay, unavailable decisions,
   work, bytes, storage, retries and author wakeups against fixed
   budgets. Include refusals and recovery. Require [P104 review](../104-post-quantum-cryptographic-migration.md#persona-review)
   of each path separately. Bind evidence to the exact candidate
   and fixture. Record an unrun test as unresolved.
4. Erase intermediate matches at the end of each evaluation or abort.
   Pin bounds for shares, transcripts, logs and backups before
   testing. Respect each earlier owner deadline, including after
   restore. Retain only authorized decision evidence and the
   separately bounded [availability tally](#availability-review).
   A review interval grants no extension to H handles.
5. Reuse P015's authenticated admission and retraction fold in the
   clear reference. Keep the participation filter and first-emission
   policy in P013. Use [S011's existing seams](../../60-solutions/011-whisper/011-whisper-impl.md#private-coordination)
   for planning, durable commit and recovery. Never transport a
   filtered source basis through the clear adapter. Model races
   between cut advance, two writers, recovery and replay as ordered
   events. Compare with the existing ADC model only on shared laws.

### Review after epoch close {#review}

No new count for a closed epoch. Only the late-binding comparison
may [recompute an existing decision during review](../112-nymosium.md#influence-views)
under its original authority, inventory and destruction cutoff.
Never use a recomputation to issue a fresh release for that epoch.
After erasure handle corrections from the effect record and
authorized receipts, without reconstructing the inputs.

## Trade-offs {#limits}

The counting infrastructure must remain available while the author
is offline. A successful count supplies no individual status answer.
A consumer that needs one requires a different review. In H the
two offices already share handles. Collusion could join their
records without MPC. Report that control separately and reject
any claim requiring privacy against that coalition. Do not inherit
[P112-010's stronger comparison](../112-nymosium.md#mpc-acceptance).

The [availability review](#availability-review) can detect repeated
missing contributions without an operator's admission. It cannot
ensure progress, distinguish sabotage from a broken link or protect
against loss of the witness. Sparse cohorts can force suppression
even of a referral. A short audit interval can end an investigation
before it resolves. Budgeting for reconciliation also removes late
decision opportunities. Atomic acceptance saves an observation
but requires the intent to be ready before comparison. Sequential
delivery can expose a bit even if the owner subsequently stops.
A witness who remembers a missing batch can combine it with an
author's schedule. Erasure cannot undo that inference. Private
ticks hide less when only one instant fits or an owner, computing
party or timed public output reveals the assignment. The author
also loses precise timing. A party that learns the final mapping
can still locate a check. Check those coalitions explicitly.

The [epoch calendar](#booking-calendar) delays confirmation. A new
ADC condition just past cutoff can wait roughly an epoch for its
first check, or expire without one. Per-round intake can shorten
that wait. It retains protected epoch consumption longer, exposes
more admission outcomes and gives earlier rounds first claim on
the cumulative budget. It also excludes schedules that need more
than one round. Compare these costs before any change of profile.

Reserving capacity can leave slots idle. Limits reduce advance
capture by one principal. They do not guarantee access against a
coalition, a flood across identities or exhausted context limits.
The availability tally covers admitted work only. Publishing exact
refusal totals could expose demand for a protected condition. A
separate admission review would need an independent denominator,
privacy limits, retention and authority. Hiding candidate equality
preserves the per-tick allowance at the cost of protected conflict
and spent-set checks. Budget for those checks and witnessed
recovery before admission.

If the last copy of the updated state is lost after erasure but
before the next witnessed checkpoint, recovery cannot distinguish
a withdrawal from the loss of an eligible request. One withdrawal
combined with that failure can cost the whole pool its booking
opportunity. Deferral protects applicants from silent removal
without extending retention.

A private refusal can still distinguish holders when a permitted
assignment would spend the same unit twice. Test what an applicant
and its permitted coalition learn from that outcome separately from
what the verifier sees. Reject the profile if that inference exceeds
the declared limit. If unlinkable author limits prove infeasible,
private ADC admission remains unavailable. Assess coordination
separately under its public authority limit.

### Disclosure to test before admitting the profile {#owner-view}

**MV1. Inference by the counting owner.** The owner already knows
the admitted inventory and can count it exactly before private
exclusions. Model its retained counts, representatives, status
history, all authorized results and their timing. Include one owner
for both matters, separate owners and their joint view. Compare
with and without outside knowledge of the quarantine and its time.

With four other sources in each matter two successful proposals followed
by two negative commit checks can expose participation in W1 and W2
to an owner who knows of one isolated I3. The inventories narrow
the possible pairs of nyms. A flip need not identify the pair by
itself. Row five separates this signal from withdrawal in W1 alone.
A threshold bit can reveal an exact count given enough prior facts.
Measure that inference even when the protocol exports no count.
Disclose it before enrollment and on material change. MV1 grants
no access. Reject excess inference even for correct outputs.

#### MV2. First-emission timing {#emission-inference}

An announcement discloses a lower bound at a known opportunity.
Its absence, delay or coincidence with another crossing can narrow
the possible authors even without a count. A projection owner may
know the exact admitted inventory and every authorized failed
check before success. Measure these observations together with
MV1, including release timing, direct access to public reports
and a combined owner. If two public reports already identify the
pair, concealing the count cannot erase that observation.
Apply the same disclosure and rejection rules as MV1.

For the public-report control assume participation of unprotected
reports is visible to the same audience as the reports. This is
a worst-case fixture assumption, not a new public field. Protected
participation remains private. Repeat with participation hidden
to separate its contribution from timing and inventory knowledge.

Compare coordination rows three and four with the same visible
reports, two prior sources in W2 and one known I3. At 450 only
row four emits for W2. The owner can observe the two decisions.
Delay the W2 pair in row four. Before delivery a reader can see
the same silence in both histories.

For the bounded-delivery control assume a public epoch end at
43200 and delivery of every accepted pair to this audience by
43500 inclusive. These are synthetic seconds relative to `t_K`.
Observe just before, at and after the deadline, processing due
deliveries first. If delivery is known to be complete, a missing
pair at that point rules out emission. If every scheduled check is known
to have completed and a positive result would have committed,
absence also reveals that none met the threshold. Compare the
resulting inference with the owner's. Repeat with an unavailable
check, failed commit and unbounded delivery separately. Silence
alone cannot distinguish these causes. Never emit a negative
receipt or use absence to establish an exclusion.

#### MV3. Combining authorized answers {#joint-inference}

Fix one counting audience, inventory and effective cut. Let S
contain the distinct sources after all shared checks and private
exclusions. Coordination counts a subset of S against minimum M.
Use N for the condition's effective minimum of **other** sources
after narrowing, before any later-epoch increment. With verified
coordination `met` and ADC `below` the joint observer learns

```text
M ≤ participating ≤ |S| ≤ N
```

- In the original epoch ADC excludes at most one source A belonging
  to the protected author. At most N − 1 others survive. When M = N,
  exactly N sources survive, including A, and all participate. With
  multiple reports by A this need not identify the permitted report.
- In an eligible later epoch ADC tests N + 1 without excluding A.
  At M = N the total is again exact. Neither bit establishes whether
  the original author contributed in that epoch.
- If M < N, intersect the interval with the observer's prior knowledge
  under [MV1](#owner-view). A range can collapse to one value. If
  M > N, the pair of answers contradicts the shared assumptions.
  Check the bindings and the reference result before making any claim.

No such deduction follows from a deferral or missing announcement
alone, or across cuts without proof of an unchanged common basis.
These answers grant no permission to identify an author or publish.

**Decision for revision 1.** Review the combination of schedules,
owners, audiences and possible overlapping observations before
authorizing a profile. Include legitimate queries, public outputs,
corrections, retries, retained histories and coalitions in [C-05](#trust).
If combining available answers can newly determine an exact protected
total or protected participation, reject that combination. Test
whether the fact was already determined from each observer's prior
view or by either answer alone. Record those exposures under MV1
and MV2 too. Apply the [LC08 limits](../112-nymosium.md#mpc-acceptance)
to residual inference with separate targets for totals, participation
and linking. Predeclare ceilings, sample sizes and uncertainty rules.
An unreviewed combination remains disabled.

Pin the admitted purposes in the signed observation policy. A
single-purpose alternative needs a separate review including any
observable overlap with other profiles. Never suppress only revealing
outcomes, reschedule after a failure or ask either owner about a
person's activity to decide whether to run. The same suppression
pattern could itself disclose the answer. Losing a combination
can cost the community a useful room proposal.

## Failure modes and mitigations

| Failure | Required response |
| --- | --- |
| One principal tries to prebook the channel or force a redraw | Enforce the horizon, independent allocation, quotas and reserved capacity before admission. Preserve accepted assignments. No interruption charge for rejected work. |
| A requester shortens a private deadline or claims control of a shared one | Withdraw only for a valid change to its pending request. Reject unauthorized changes to shared deadlines. Preserve unrelated applications and the spent intake unit. |
| A restored replica has the correct spent set but an old pending set | Fence the replica. Require the current joint checkpoint before admitting or serving retries. A spent unit alone cannot prove a request is pending. |
| A verifier needs clear candidate serials or a stable comparison label | Reject the route even if actual spends are distinct. Run the same-index control in MI04. |
| Missing issuer partition, unavailable current round or lost quorum | Defer dependent decisions. No inferred zero, cached positive, clear fallback or new sanction. |
| A per-person intersection, filtered count or differentiated receipt escapes | Reject the path even when every threshold result is correct. |
| One operator aborts or withholds a required share at every attempt | Defer each attempt. Check the duty privately, including a network partition as a control. Review screened totals after point erasure. Report availability separately from correctness. |
| Owner accepts the result but omits a required action | Check timely delivery and continued authority privately. Count at most one owner miss. Withhold an unsafe breakdown. |
| A replica omits a missed check or restores an earlier tally | Fence the replica. Mark coverage incomplete if the latest totals cannot be verified. No retry or extension of point retention. |
| A match requires the author to return or another custody opening | Fail offline enforcement. |
| A poll, subscription, replica retry or rebuild discloses a fresh threshold bit or schedules another emission | Reject the path. Restore only the original signed history. |
| Two valid results jointly determine a protected count or participation unknown to that observer from either answer alone | Reject the combination before reservation. Preserve the negative control. |
| Withdrawal suppresses unrelated decisions | Fail selectivity. Suspending all counts cannot pass the test. |

## Open questions

Can a candidate implement independent coverage and time witnessing
within the pinned views and deadlines? Can the owners demonstrate
complete coverage without a shared request log? Can they verify the
ordered effects without learning which sources matched? Can the
case owner audit acceptance after erasure from bounded evidence
alone? Can oversight verify the tally without retaining point
identifiers or learning about individual failures? Which sparse
cohorts fail the declared inference bound?
Keep each unanswered question with its verdict.

## Acceptance {#acceptance}

P112-024 owns MI01–MI05. Run them for each admitted combination
of purpose and input path under review. Keep
[the H cases](hidden-use-counting-experiment.md#acceptance)
and their execution in P112-027 separate.

### Assignment to P112-018 {#np-map}

Each common case has one primary NP assignment. P112-010 reuses
the MI cases directly under its own [LC review](../112-nymosium.md#late-context-acceptance).

| Review | Common |
| --- | --- |
| NP02 · Binding and coverage | MI02 |
| NP08 · Selective effect and commit | MI01, MI03 |
| NP09 · Observations | MI04 |
| NP10 · Failure and recovery | MI05 |

### C-07. Revision 1 reference outcomes {#reference}

Use the same synthetic traces for each applicable adapter. Fix one
issuer, scope, audience and current policy. Unless stated otherwise,
use the original epoch, minimum two, protected author A, independent
sources B and C and valid originals with coordination allowed.
Use fresh slots and independent histories except where order is
explicit. Give ADC release attempts an accepted proposal and valid
consent. Run the two purposes separately before combining views.
Exact sets and counts below exist only in the clear reference.

**Reference clock.** Use integer seconds with one-second resolution,
zero clock error and a witnessed prefix closing every tick. A prefix
at t covers all transitions through tick t inclusive. In these
traces only, the last excluding prefix at p and first including
prefix at q give the inclusive bounds `[p + 1 − ε, q + ε]`.
Use half-open windows and status issued at each 300-second boundary.
Unless a case specifies otherwise, keep the epoch open and all
other deadlines later than 911.
Use `r = 2` seconds with no earlier erasure constraint. Choose the
largest integer d satisfying `d + r < D`. In the admission arithmetic
assume the first transition can be covered one tick after evaluation.
Use the atomic plan unless stated otherwise. For sequential delivery
allow one more tick for the owner transition.
Each prefix closes the tick before the next transition can use it.
Measure the required work separately before operational use.
Unless explicitly omitted, all observations arrive on time.
The error variants change only the indicated time bounds. The
evaluation cut is pinned independently. For a live writer at tick t
use `[t − ε, t + ε]`. Block writes as soon as the upper
bound reaches the exclusive deadline. Erase by the earliest possible
expiry. Before resuming writes, verify a monotonic closure boundary
across replicas against the witnessed journal. It can only exclude
old windows. Never use an upper time bound to open a future point.
If closure history is uncertain, defer. Clock rollback or a missing
claim cannot reopen a closed window.

**Boundary tests.** First exercise normal [schedule admission](#opportunity).
Then inject the crossing window and the 899, 900 and 901 probes
directly into the synthetic evaluation and acceptance tests. These
exercise the second check even when admission would have refused
the schedule. They grant no exception to a real scheduler.

**Availability trials for MI04 and MI05.** Close the epoch at 43200.
Require the final seal by 43350. Review once at 43500. Erase the
tally, batch logs and gap records at 129600, including restores. For the
offline verification control keep an accepted statement with a
later, independently authorized expiry.
In the covered run assign the same operator and schedule to ten
independent conditions or ten independent coordination slots. Use
only source A in each inventory. Healthy checks return `below` for
both purposes, so no earlier proposal or emission removes a later
opportunity. Schedule three checks at 150, 450 and 750 with windows
`[e, e + 20)`. Set the minimum cohort to ten. Trigger operator
review on three affected points for one role and operator across
attributed aborts, missed contributions and proven owner misses.
Review incomplete coverage separately. Screen the entire view
before referral. Assume no auxiliary information isolating a
condition and test that assumption separately.

**Allocation control.** Pin C = 10 on each channel per operator,
step and tick. In the single-purpose runs use ten independent
applicants and contexts on the same computing operator. Limit
one applicant to eight slots per tick and 24 per epoch, one
context to nine and 27 respectively, per channel and step. Unless
testing the per-round calendar, book the current epoch before its
first scheduled evaluation. In a separate mixed run reserve two
slots per tick for ADC, at most one per applicant. Allocate the
other eight to coordination. Keep both tally scopes separate.
Allow at most ten distinct applications per principal per intake.
Run epoch-limit tests over multiple intakes before the due checks.
In the split control take six applications in `[0, 5)` and four in
`[5, 10)`. At 10 close submissions. At 20 commit the pooled selection,
assignments and charges and close admission. The first possible
evaluation is at 30. Assume sufficient processing time and input
lifetimes in this control. Exercise a missed close separately.
Where capacity binds, the listed order gives independent priority
unless a case overrides it. Repeat with reversed arrivals at fixed
priority. Only the priority reversal may change who wins.

**Calendar comparison.** Use two eligible rounds in an epoch of
43200 seconds. In the reference run close submissions for both at
10 and commit at 20. In the per-round run keep those times for the
first round only. Take the second pool in `[300, 310)` and commit
at 320. In separate histories use exact ADC proposal and release
points at 30 and 60 relative to the start of the chosen round.
Assume continuing authority, disjoint windows and available capacity.
For the 6 + 4 comparison split `[300, 310)` at 305.
Use the staggered offsets below in each round with fresh complete
schedules. Keep the three-round silent operator trial on the
reference calendar.

In the concurrent control reserve ten first duties at e + 1,
final messages at e + 2 and a terminal observation at e + 3.
Apply the same step offsets to the staggered control. Allow no
retransmission on these full channels in these runs. Assume ten
simultaneous closes fit the protected fold.
For a sequential check use e + 3 for the first observation,
e + 4 for timely acceptance and d as the owner's deadline.
Require action except in the discretionary control.
Test withdrawal before acceptance independently.

**Silent operator control.** In a separate run distribute the ten
checks within each round at `e = 30 + 24j + 300k`, for slots
`j = 0…9` and rounds `k = 0…2`. Assign one check per condition per
round by a uniform injective draw after the last intake. Each point
admits all ten offsets in its round. With ten points each offset
receives one point. Draw independently per round.
For the matched exact control bind those same instants openly to
the respective applicants. Keep the same window length and input
histories. Send padded batches every tick, even
when idle. In both runs require X's first contribution at e + 1.
In the staggered run with all ten points exactly one real point
depends on each of the batches at 151, 451 and 751. Keep failure
times fixed while varying the affected conditions. These parameters
apply only to the fixture.

| Case and variation | Expected observation |
| --- | --- |
| MI01. Admit A alone, then A and B, then A, B and C, then add D | In separate ADC trials expect `below, below, met, met`. For coordination expect `below, met, met, met`. These are verified Booleans. |
| MI01. A, B and C. Exclude A and C from coordination. Retract one of two valid originals of B | ADC stays `met`, coordination stays `below`. Withdraw B's last eligible original and both are `below`. Copies, forwards and renewal cannot replace it. |
| MI01. Eligible later epoch with two or three sources, author absent | ADC requires three and returns `below` then `met`. Run only on an admitted multi-epoch fixture. Refuse an out-of-window epoch. Coordination uses its own unchanged minimum in each eligible epoch. |
| MI01. Under each plan compare a completed negative, an accepted positive and a withdrawal ordered before acceptance on otherwise positive inputs | Same threshold rule. Only the accepted positive advances the phase. A lawful stop leaves the slot unclaimed. Never expose a preliminary atomic bit. |
| MI02. Before reservation supply a wrong purpose or audience, then try the authentic request | `Refused` with no spend. The authentic request can still reserve once. |
| MI02. Withhold a required prefix or lose quorum. Separately prove an omission, or combine authentic heads where a referenced admission is outside the certified inventory prefix | `Deferred` on missing evidence. `Refused` on demonstrated omission or incompatible heads even if the answer would be unchanged. No bit or publication. |
| MI02. Omit the completion rule or change a required action to discretionary after admission. Separately omit a schedule partition from the reconciliation manifest | Refuse the missing or substituted mandate before reservation. Detect the proven omission independently of the threshold result. Without full evidence withhold complete coverage. |
| MI03. Evaluate at 895 with B = 900, one-second witness spacing and zero error | Admit `[890, 899)`. Last terminal tick 896 permits reconciliation through 898. Refuse `[890, 900)` and `[890, 910)` on the round guard. With one second of error refuse `[890, 899)` too. No bit or miss on rejected schedules. |
| MI03. With one second of error and a witness every tick, evaluate at 892 | Refuse `[890, 897)` even though the round guard fits. Admit `[890, 898)` with D = 897 and d = 894. Witness exclusion at 892 and inclusion at 893. Verify acceptance over [892, 894] and the update by 896. Recover the same acceptance after 900. With evaluation at 895 refuse both schedules. |
| MI03. Repeat the 892 trial sequentially. Then move evaluation to 891 in a separately admitted schedule | At 892 only the prefix closing 893 fits. Refuse sequential admission before any bit. At 891 use prefixes closing 892 and 893 with bounds [891, 893] and [892, 894]. Verify delivery before the second transition and reconcile by 896. A shared prefix cannot prove this sequence. |
| MI03. With one ADC author use different nyms and devices across contexts. Try a ninth peak unit, a 25th epoch unit across intakes and an eleventh application in one intake including refused probes. Try using a second protected slot in the mixed run | Refuse each excess independently. Check the same limits through key rotation, recovery and handover. Defer on missing continuity. Apply coordination limits directly. |
| MI03. Mix holders across families, substitute a request or period, replay a unit concurrently and retry an identical submission. Assign a private tick with ten alternatives | Reject substitution and double spend. Retry adds no charge. Verify all alternatives, debit just the assigned peak and actual epoch duties. No charge for nine unused alternatives. |
| MI03. Rank eleven independent one-unit schedules on a step with C = 10. Separately exceed a full step with a required retry or final message | Admit ranks 1–10. Refuse the whole schedule that cannot fit. Unknown capacity defers. No extra packet, bit, reservation or miss. |
| MI03. In one ADC context A offers one indivisible schedule costing eight units on a single step and tick. B and C each offer one unit there. Rank A, B, C. Then rank B, C, A | At context limit nine admit A and B only. With B and C first, admit both and refuse all eight units of A. Seven unused context units cannot buy part of A. Test the ninth unit under A's new signer separately. |
| MI03. In the mixed run rank nine one-unit coordination requests ahead of two independent ADC requests, all in separate contexts | Admit the first eight coordination requests and both ADC requests. Refuse rank nine in coordination. No refusal enters the due set. |
| MI03. Offer nine independent one-unit schedules by one author across contexts, then ten by distinct authors in one context. Permit all to coincide. Repeat with one duty per tick on every step | Admit eight and nine respectively before drawing in the collision cases. With distinct ticks peak limits alone exclude none. Enforce 24 per applicant and 27 per context across ticks. Reject even one unsafe assignment before drawing. |
| MI03. Two otherwise eligible schedules seek the last capacity unit. Race withdrawal of the higher priority request with the pooled commit. Retry and restore in both orders | Withdrawal first consumes only its application allowance. Select the other schedule. Commit first consumes all charges. Even authorized cancellation returns nothing and cannot promote the losing request. No second charge, draw or moved point. |
| MI03. Create a condition at 11. Compare [calendars](#booking-calendar). Separately offer a schedule spanning the two rounds before 10 | Epoch booking gives the late condition no point this epoch. With fresh timely admission next epoch the first possible check is 43230. Per-round booking permits a new request at 300 for 330 and 360. Admit the timely spanning schedule only in the epoch run. Never split, append or roll over points. |
| MI03. At zero error in the admitted 895 trial move acceptance to 897. Separately delay the first covering witness from 896 to 897 | Refuse the provably late acceptance. Defer the straddling interval [896, 897]. Neither permits advancing the slot or releasing a late bit. The point stays spent. |
| MI03. Two workers claim one point. Crash after reservation, before returning a result | One reservation, at most one evaluation. Unknown outcome defers. No rerun or second claim. Reject a changed binding. Fence the old writer before a later point. |
| MI03. In a point open over `[890, 910)`, evaluate at 899 against cut 600. Attempt acceptance at 900 when cut 900 is required | Refuse that stale preparation even at age 300. If the required order cannot be proved, defer. Neither outcome claims a slot. The point stays spent. |
| MI03. Instead witness exclusion at 898 and inclusion at 899, lose the reply, deliver at 901 within the hand-over limit | The interval is [899, 899]. On recovery reproduce one acceptance from the journal. Both readers verify it against cut 600. Reject a preparation timestamp in place of acceptance evidence. |
| MI03. Repeat with one second of witness error. Separately keep zero error, omit the 899 observation and first cover the entry at 900 after exclusion at 898 | The intervals are [898, 900] and [899, 900]. Both cross the cut. Require `Deferred`, a spent point and no delivery. A local timestamp of 899 cannot help. |
| MI03. Accept a proposal before a consent change. Withhold evidence of the ordering at release. Separately prove consent was withdrawn first | Defer on uncertainty. Refuse release on proven withdrawal. The proposal never substitutes for the release check. |
| MI04. After a known I3 append a new ordinal just after the cut. Separately move the evaluation within its original window or selectively cancel one predictable check without an author amendment | For each purpose alone and both together require `Refused` before reservation. No bit, spend or schedule change. Also refuse reinstatement after valid phase closure or author narrowing. |
| MI04. Set M = 2 and N = 3. Combine coordination `met` with ADC `below` | Infer two to three survivors. With a prior allowing only one, three or four, infer exactly three. Test the combination against the disclosure limit. |
| MI04. In a permitted later epoch use M = N = 2 and two participating survivors. Repeat with and without the original author | Both runs give coordination `met` and ADC `below` against three. Infer exactly two survivors without inferring the author's presence. This synthetic control cannot enable additional epochs. |
| MI04. Compare three aborts by X on one condition with one on each of three conditions. Repeat for coordination. Keep one abort per check time and all public outcomes fixed | Require identical screened totals and no distinguishing traffic, timing or referral for the reviewer. Measure what the audit adds to each coalition's prior knowledge. |
| MI04. Give the observer one eligible condition or full histories of the other nine. Compare three aborts on the remaining condition with none | Detect the leak from an unscreened cell or an investigation triggered only on failure. Withhold revealing totals, complements and differences across epochs. Require identical outward checks in both cases. |
| MI04. Compare idle and full padded batches, one affected condition and three, and real versus padding-only omissions at the same operator and ticks | The witness sees the same scheduled traffic and operator gaps. Require no distinguishing label, size, timing, position, retry or follow-up per question. Detect a seeded per-point receipt. Suppress a referral that reveals a condition in combination with the outage. Test the witness in coalition with the owner and with X. |
| MI04. Compare two ADC reservations in different contexts by one author with the same reservations by two. Match public data, context counters, decisions, request sizes and timing. Include admission, its retained state, handover, issuer and witness views under the coalition bound | No distinguishing signal from proofs, serials, bindings, assignment or recovery. Detect a planted stable opaque author tag even if it rotates each epoch. Repeat with refusals and attempted reuse. Isolate what outcomes alone reveal. No tracing on excess use. |
| MI04. Give two ADC requests in different contexts the same channel, step, ten candidate ticks and peak index. Use distinct epoch and application units. Compare one author with two under an injective draw | The one-author control has ten equal candidate pairs and distinct spends. Admit both requests in both histories. Require indistinguishable verifier views including proofs, storage and access traces. Detect a planted clear serial, stable digest or repeated access signal. |
| MI04. Ask the verifier to retest a subset or a different draw. In a separate authorized control allow a common tick with the same two requests, fixed priority and spare capacity | Refuse the probe without a comparison. In the control reject the lower priority request before drawing for one author. Admit both for two authors. Export no conflict detail. Measure inference from the different decisions separately under the declared coalition bound. |
| MI04. Match remaining requests and outcomes across individual shortening, ordinary withdrawal and padded absence. Include peers, the verifier and witnesses under their respective views | Match decisions and cadence for peers. Detect a change flag, an unchanged root on idle ticks or a removal signal in cleanup or restore traffic. Separately measure changed outcomes when a competitor qualifies or the withdrawn applicant exhausts its intake allowance. Reject excess inference. |
| MI04. Split the staggered control 6 + 4 in each calendar. Give the author and witness intake membership and gaps. Inspect operator traffic before the draw. Expose six positions at the first cutoff as a control | In each matched private run all ten positions remain possible for each late applicant. The leaking control leaves four. Check the distribution too. Reject provisional maps or a second draw. Measure additional inference from successive admission results, carry-over limits, shortened retention and execution. |
| MI04. Repeat the 6 + 4 split with the pre-commit withdrawal in MI05. Give each surviving point all ten offsets. As a control shuffle only the first nine | In the private draw each of the nine points has probability 1/10 at each offset. Each offset is vacant with probability 1/10 and retains padded traffic. Detect the fixed vacancy in the control. A gap at an idle offset counts no missed duty. |
| MI04. On matched staggered histories combine the author and batch witness at 151, 451 and 751. Compare exact and private ticks before adding delivery, the owner or X | Exact timing can locate the affected check. With no other clues the private confirmation and the gap must leave all ten positions possible per round. Detect an exposed window and a singleton. Measure narrowing from retained history, other assignments, execution, acceptance and delivery. Reject excess inference even under private assignment. |
| MI04. Repeat advance booking with real and idle traffic. Compare refusals from a personal limit, a full context and a protected share. Test a synthetic capacity-refusal aggregate for the delayed reviewer | Match the response shape and cadence. No detailed reason, free count or alert to another applicant. Test inference from the decision itself and repeated probes. In the harness count unique otherwise eligible refusals once against all eligible applications. Screen that separate view, including complements and sparse alerts. No addition to the live tally. |
| MI04. Try nine ADC conditions plus one coordination slot, five pairs, multiple audiences, narrowing and handover. Split three misses by the same operator two plus one across purposes | Neither cohort reaches ten. No combined referral. Compare early and late owner misses under identical totals. Suppress any result revealing a reserved point or positive bit. |
| MI04. Combine the two verified decisions below | Detect the new exact fact. Reject combined authorization before any real query. An unreviewed combination produces no bit. |
| MI05. Lose one of three computing parties after reservation. Restore a replica from before that claim | Defer without a bit. The point stays spent. On recovery reject the old writer even after the claim expires. Do not recover from a cached positive answer. |
| MI05. Reserve at 899 in `[890, 910)`. Lose the reply. Try the old writer at 909, 910 and 911 | At 909 d has passed and the claim still prevents another evaluation. At 910 the window excludes the writer and the claim expires. At 911 restoring an empty row cannot reopen it. |
| MI05. Repeat the closing-window check with one second of clock error | At 909 the write interval [908, 910] touches the exclusive end. Block writes and erase the claim conservatively. Restore a pre-claim replica and reduce the error to zero. Require the previous upper bound of 910 to keep the window closed. |
| MI05. Complete `below` at 896 with zero error in the 895 trial. Repeat at upper bound 894 in the one-second error trial | Verify the protected update by 898 and 896 respectively. No interruption. Erase point evidence at 899 and 897. Withhold the update until erasure and require incomplete coverage. A late proof or restored copy cannot repair it. |
| MI05. Give one condition three due proposal points. Repeat with three due checks for one unclaimed emission slot. Inject a signed abort by computing party X after each reservation. Retry and restore a replica | Three spent points, three `Deferred` results. Verify attribution before erasure. No bit, proposal, replacement point or fallback. In the covered run the reviewer sees exactly three aborts by X after all attempt records are gone. Refer for investigation. In the sparse run verify three only in the synthetic reference and suppress the breakdown. |
| MI05. X omits the three scheduled batches in the staggered control. Repeat with an external link cut and with no assistance from X during audit | In either covered run verify three spent deferred points, 27 healthy checks and a single `missed-contribution` total of three for X after point erasure. Trigger the same screened review. No finding of fault. With ten simultaneous duties at each loss expect 30 affected points. An idle batch loss adds zero. |
| MI05. Deliver a valid share on time but omit its commitment, submit an authenticated invalid commitment or commit after the deadline. Repeat with both requirements missed. Separately correct the error before the cutoff | With complete prefixes and no earlier terminal event, defer the failed point without a bit. Count one `missed-contribution` for X even if both duties failed. A timely valid correction leaves no miss. Padding cannot satisfy a real duty. |
| MI05. On one reserved point supply an authenticated invalid share, withhold a committed share or replay an earlier batch. Independently test two failed steps, a retry, a later signed abort and a false recipient complaint | Count each proven breach once per affected point in the first terminal category. Reject substitution. No second charge. An independently verified valid delivery defeats a false complaint. |
| MI05. Omit a witness prefix. Independently vary proof of abort, loss of the witness needed for attribution and verification of the tally update. Repeat with intact witnesses but an operator withholding its own report | Never infer a breach from the gap. Only a proven abort left unattributed by proven witness failure with a verified update gives one `unknown` outside operator totals. Missing any of these proofs leaves incomplete coverage. Two verified disjoint misses then give only a screened lower bound of two. With intact witnesses require attribution of the proven missed duty or fail the trial. |
| MI05. On one schedule lose the delivery witness needed for attribution. Prove the abort independently. Restore witnessing and skip the next two eligible checks. On another schedule lawfully close the remaining phase | In the synthetic tally expect one `unknown` abort and two misses by the scheduled owner. No count for cancellations or healthy controls. Suppress one miss or falsely label it ineligible. Require detection and independent review of incomplete coverage. No reconstruction from erased attempts. |
| MI05. Drop the owner's entire report. Separately crash between the last checkpoint and point erasure, then restore a stale tally | With intact independent evidence reproduce the update without the report. With no verifiable fold by erasure require incomplete coverage, even if a replica reports zero. Never extend retention. If a valid checkpoint already includes the update, recover it once. |
| MI05. In a sequential positive trial with A, B and C lose the time witness after the first witnessed comparison was delivered but before witnessed acceptance | Defer acceptance. If unresolved at erasure mark coverage incomplete. Charge the already observed bit to MI04. No new query, publication or presumed abort. A missing receipt alone cannot establish the slot is free. |
| MI05. With intact witnesses deliver `met` under the sequential plan. The owner ignores a mandatory proposal, authorized release request or pair through d. Repeat with timely acceptance, withdrawal, discretion, lost delivery evidence and `below` | One proven owner miss per abandoned duty. No miss for valid completion, lawful stop or authorized discretion. Unproved delivery leaves a gap. No forced publication, bit in the tally or replacement point. Repeat the atomic omission before submission with independent evidence of readiness. |
| MI05. Suppress the final seal and the gap report, replay an older valid checkpoint or drop an entire partition. Separately certify an empty epoch. Compare a seal witnessed at 43350 with one first witnessed at 43351 | Accept the timely seal if complete. The late seal cannot cure the gap. No complete verdict on a missing tail. Reject a proven substitution. Verify zero obligations only in the independently closed empty run. A lost acknowledgement after a durable close recovers the same seal once. |
| MI05. Check both channel witnesses at point and channel erasure and restore them at 129601. Attempt to use sender gaps as independent P113 evidence | No point association survives D. No batch, gap, timing index or backup survives the audit deadline. Deny P113 reuse even before expiry. Verify a still-authorized historical acceptance offline without those journals. |
| MI05. Restore after 5, 10, 20, 320, point expiry and epoch expiry. Replay a closed application. Lose the admission commit | The first intake closes at 5, the pool stops taking applications at 10. At 20 seal both rounds in the epoch run, only round one in the comparison. Defer on uncertain history or missed close. Never redraw. Check erasure on every copy. |
| MI05. In the per-round run reach 24 author units across distinct ticks in round one. Restore after 20. Try a fresh epoch unit in round two. Repeat with 27 context units. Lose the carried evidence separately | Keep protected cumulative consumption through the last booking decision. Refuse the excess even with fresh peak capacity. Lost history blocks further booking. After 320 no quota history and no more admission in either run. Preserve prior commitments. |
| MI05. In the 6 + 4 pool one author applies at 6 and at 7 shortens only that request's deadline to 9. Use independent applicants with spare capacity. At 9 try both exact replay and a fresh proof for the spent unit. Submit the last independent request at 9 | Erase the affected request by 9. Neither retry restores it or earns a new charge. At 10 seal intake and erase its spent set. Admit all nine remaining eligible schedules at 20 in unchanged relative priority. No peak or epoch spend, due point or miss for the removed request. With no other ADC conditions, reconcile nine internally and suppress operator totals at the minimum of ten. |
| MI05. At 9 restore a replica from before withdrawal with the correct spent set. Try a stale checkpoint and a mixed snapshot. Repeat with the next witness checkpoint delayed beyond erasure | Fence the replica before exposing expired data, serving retries or selecting. Erase by 9 even on witness delay. With the protected update intact, verify the next checkpoint before close without the removed data and admit all nine at 20. |
| MI05. After erasure at 9 lose the last updated copy before the next witnessed checkpoint. Only the earlier checkpoint survives at 20. Repeat with the same inputs missing through loss of an eligible request | In both cases defer and seal the entire affected pool at 20. No inferred withdrawal, partial selection, late draw or new due points. An unverified close leaves a coverage gap. |
| MI05. In a separate run at 12 shorten the pending request's deadline to 14 after intake closes at 10. Try the same removal against another request and replay it after commit at 20 | Remove only the authorized pending request and erase by 14. Never reopen intake or recreate its spent set. Reject substitution. No late refund, cancellation or second draw. |
| MI05. A shared capacity input expires at 19. Declare this before opening with normal close at 20. Separately shorten its lifetime at 7. Test a preauthorized close at 18, a delay past 19 and expiry at 9 instead | Refuse the known conflict before intake. On shortening, if safe, retain cutoff 10, commit at 18 and erase by 19 with unchanged external cadence. In both infeasible runs defer and seal the entire pending pool, erase by the new deadline and admit no subset. Seal the epoch if cumulative evidence expires. |
| MI05. Leave the availability investigation open through tick 129599 | At 129600 close it as inconclusive. Erase all referrals, working copies and results. Restore at 129601 and verify no audit material survives, including at the oversight recipient. No automatic transfer to P113. |
| MI05. Inspect each retention boundary one tick before, at and after it and repeat after restore | Erase by the applicable cutoff. No early or repeated release of totals. At 129600 recover neither the tally nor its coverage from a restored checkpoint. Reproduce accepted public evidence within its own lifetime. No recovery of erased inputs or new evaluation from a receipt. |

**MI04 joint control.** Fix the same admitted inventory A, B, C.
Vary only which sources remain after private exclusions. Use one
original per source. Compare the following possible worlds before
adding other side information. List ADC first.

| Eligible set | ADC | Coordination |
| --- | --- | --- |
| A | below | below |
| A, B | below | met |
| B, C | met | met |
| A, B, C | met | met |

The second row matches the first on the ADC bit
alone and the last two on the coordination bit alone. Together
the bits determine two surviving sources including A, even if the
observer cannot tell B from C. Repeat with A and C as the surviving
pair. Hide A's flag and compare with A excluded from coordination.
For the same two sources the latter gives two negatives.
Then give coordination A, B and C at an earlier cut and ADC only
A at a later cut. The same two bits no longer prove a total of two.
With all three eligible, replace the ADC response by `Deferred`.
Coordination still succeeds and no exact total follows. Test which
facts were already known with each owner's actual information.
A correct reference answer and a rejected combined profile are
compatible outcomes.

### Common and disclosure cases {#decision-cases}

| Case | Expected result |
| --- | --- |
| MI01 · P013 parity | Compare below, at and above threshold. Exercise copies, renewal, two nyms for one source, retraction, revoked representatives and unrelated authors. Apply exact author exclusion and later-epoch N + 1 only in ADC where applicable. Test coordination participation and its unchanged minimum. Refuse mixed scopes and cross-purpose evidence. |
| MI02 · Authority and completeness | Omit a contribution, an issuer partition, an update or a correction. Substitute another entitlement, topic, audience, issuer or X1 instruction. A confirmed I3 without the proper X1 target and X1 alone both fail. No threshold bit on failure. |
| MI03 · Commit and recovery | Check all three [quota families](#author-quota), context limits, independent priority, withdrawal order, both [calendars](#booking-calendar), both tick modes, both schedule guards, reconciliation time, both clock bounds, a late first observation and late delivery of timely evidence. Race a decision with changes to permission, withdrawal and loss of freshness before commit. Refuse stale success. Lose the reply after commit and replay identical evidence after erasure. No recount, second release, second pair or resurrection of an expired epoch. |
| MI04 · Observations | Compare one author with two across contexts, verifier views of overlapping candidates, split intakes, withdrawals, admission refusals, private and exact ticks, immutable schedules, selective cancellation, abort attribution, padded [contribution evidence](#contribution), sparse [availability totals](#availability-review) and unequal and later-epoch thresholds. Include the owners in [MV1](#owner-view) and [MV2](#emission-inference) with exact prior counts, inventories and every authorized bit and its time. Compare an idle round with a seeded leak of one decision per round, including unused opportunities. Detect the leak. Require no fresh bit from a round alone, a retry or an out-of-schedule attempt. Pin observers, allowed views, coalition bound, trials and leakage limits first. Test [MV3](#joint-inference) with [the matched histories](#reference) for joint H. Reject the leaking combination independently of statistical scores. Apply the [LC08 output comparison](../112-nymosium.md#mpc-acceptance) against matched Alpha and the declared ceiling. Compare equal public inputs and outputs separately from threshold flips. Refuse probes. Detect a seeded match leak. |
| MI05 · Outage and erasure | Test the last permissible tick, missing or invalid contributions, lost witnesses, omitted owner actions, independent closure, stale pending state with valid spend history, individual and shared retention cuts, quota expiry in both calendars and an open investigation at expiry. Exhaust a schedule, distinguish proven abort from silence and test uncertain window closure. Verify independent review after point erasure, missing coverage, deduplication and final tally erasure. Drop quorum, delay a cut and restore a stale replica. Defer at the first missing boundary. Verify recovery, erasure and resource budgets across replicas and backups. No late decision or weaker route. P112-026 reuses MI04–MI05 in [PR01–PR04](private-reconciliation.md#acceptance) with a separate verdict. |

### H acceptance {#coordination-acceptance}

P112-027 runs [MH01–MH04](hidden-use-counting-experiment.md#disclosure-acceptance)
and [HC01–HC08](hidden-use-counting-experiment.md#coordination-acceptance)
against independent P013 references. The [H assignments](hidden-use-counting-experiment.md#np-map)
include one [shared issuer check](hidden-use-counting-experiment.md#issuer-acceptance)
per configuration.

## Design review for revision 1 {#design-review}

**2026-12-30. Design decision.** Freeze C-01–C-07, MV1–MV3 and
MI01–MI05 as P112-024 revision 1. This closes the shared design
review. Changes to its rules, authority boundaries or expected
outcomes require a new revision linked to this one.

The table derives the expected outcomes from owner rules and
synthetic histories. It records no operator approval or runtime
result. The H and late-binding trials have separate verdicts.

| Scope | Independent check for the design decision | Evidence still due |
| --- | --- | --- |
| C-01, MI01 | From [ADC](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule) and [coordination](../013-whisper-social-signal-exchange.md#private-coordination), A and B give one other author but two participants. At minimum two only coordination passes. | P013 supplies independent executable cases for each purpose. |
| C-02, C-03, MI02 | Start from the admitted inventory, [P015 slots](../015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#renewal-preview-and-first-emission) and [P113 effects](../113-federation-accountability-policies-and-delegated-sanction-authority.md#persona-effects). An unchanged Boolean cannot repair an omitted input or authorize an extra point. | Each adapter demonstrates coverage and continuity under omission and restore. |
| C-02, MI03–MI05 | A per-epoch author tag or overlapping serials visible to a verifier distinguish the two-context histories. An early assignment of six known positions leaves four. After one withdrawal each of nine points can occupy any of ten ticks. Individual expiry alone removes one request. Shared expiry or an unverifiable joint state at close can defer the pool. | P112 and P013 must demonstrate [holder continuity](../112-nymosium.md#epoch-secret), protected spending for all [three families](#author-quota), the pooled draw and irreversible close. P104 reviews the proof and joint views before any real ADC use. Keep the synthetic verdict separate. |
| C-02, C-04, MI03 | With ε = 1 and D = 897 the bound is 894. An observation at q needs q − 1 ≥ e and q + 1 ≤ 894. At 892 only one prefix fits. Ten duties fill C. Priority selects nine or two units in the indivisible 8 + 1 + 1 case. Check every possible assignment and compare [calendar](#booking-calendar) delay with retention. | P013 verifies both journal orders and admission under measured load. |
| C-05, MI04 | Enumerate [MV3](#joint-inference) with A and B surviving. At equal minima the two answers together determine the protected total. Reject joint use. Screen oversight independently. | [P104](../104-post-quantum-cryptographic-migration.md#persona-review) and privacy reviewers assess real views and archives. |
| C-05, C-06, MI05 | Count one disposition per scheduled point. Three missed batches affect three or thirty duties. Missing closure cannot support a verified zero. Restore after both erasure boundaries. | [P112-026](private-reconciliation.md#acceptance) tests independent reconciliation. [P081-024](../081-horizontal-protocol-primitives.md#private-reconciliation) decides reuse separately. |
| C-07, MI01–MI05 | Compare the histories above for each authorized purpose. Keep contradictory, incomplete and withheld outcomes distinct. | P112-027 executes the P112-025 design. P112-010 supplies its own disclosure trial. |

## Next actions

1. **2026-12-31, H assignment.** The [P112-025 r1 rejection](hidden-use-counting-experiment.md#design-review)
   leaves [C-01–C-07 and MI01–MI05](#design-review) intact.
   [P013-ADC-012](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting)
   retains the executable disclosure reference for P112-010.
   [P013-COORD-001](../013-whisper-social-signal-exchange.md#private-coordination)
   supplies the independent synthetic coordination controls.
2. Apply the [P112-027 execution split](hidden-use-counting-experiment.md#execution)
   to [H acceptance](#coordination-acceptance). Report the negative
   controls, skipped mechanics and reused checks separately to
   [P112-018](persona-proof-feasibility.md#verdicts). No trial here
   enables a profile or closes NP08 on other surfaces.
3. P112-010 reuses the common checks with its own inputs and
   [LC01–LC08](../112-nymosium.md#late-context-acceptance). Neither
   experiment requires the other to pass.
4. [P112-026](private-reconciliation.md#experiment) tests availability
   first using MI04–MI05. Keep its verdict separate from threshold
   correctness and the P112-024 design review.

## Revision 2. Private suggestions {#suggestions}

**Frozen for design on 2026-12-31 under [P112-028](#suggestion-review).**
[Revision 1](#design-review) remains the exact-result contract
for P112-010 and the H controls.
Even perfect private counting can reveal who mattered through a
deterministic answer. In r2 P013 can authorize one group decision
even with zero reports. The count changes its probability. No one
receives a threshold answer. [P112-025 r2](hidden-use-counting-experiment.md#actions)
supplies the H applications. Use synthetic inputs only.

Apply this section in place of the r1 rules listed below for fresh
r2 bookings. Keep all other r1 safeguards. Refuse mixed terms and
conversions of existing rights. Neither r1 results nor approvals
carry over. The [design decision](#suggestion-review) specifies
the frozen scope and the evidence still due.

| r1 boundary | r2 decision |
| --- | --- |
| C-01, inputs and result | Replace both questions, returns and follow-up duties with the two phases below. No release, room or executor authority. |
| C-02 | Retain capacity, quotas, clocks, authenticated order and erasure. Replace demand-based booking and charges, point identity, cancellation and advancement with [allocation and reservation](#suggestion-booking). |
| C-03 | Retain complete inputs, status and effect proofs. Apply separate original permissions and the requester rule below. No exposed Boolean. |
| C-04 | Use only the witnessed atomic plan with the [r2 terminal decision](#suggestion-commit). Replace positive-only acceptance, the sequential plan and evidence of a positive comparison. |
| C-05, MV1–MV3 | Preserve the fault model, witnesses, screened oversight and joint observers. Apply [r2 observation limits](#suggestion-view) and count independent r2 opportunities. |
| C-06 | Preserve the earliest erasure limits. Replace proposal, pair and release records with the [bounded r2 records](#suggestion-retention). |
| C-07, MI01–MI05 | Keep as r1 controls. Reuse the clock for [MS01–MS07](#suggestion-tests). No r1 answer serves as an r2 verdict. |

### What the owner can request {#suggestion-contract}

P013 owns two mandates and their private decision journals. Each
appoints a decision owner and a delivery role. Bind the eligible
audience, time, expiry, cancellation authority, protected channel
and permitted text to the phase before booking. Never derive them
from actual interest.

| Phase and owner | Authorized input and private comparison | Only permitted delivery |
| --- | --- | --- |
| `invitation`, P013 projection authority | Independently authorized topic and audience. Count consenting sources against the published policy minimum. | [One neutral invitation](../013-whisper-social-signal-exchange.md#h-invitation) with the fixed public policy link. No pair, room, membership or ranking. |
| `review_reminder`, P013 counting authority | One policy minimum N, one eligible inventory and one comparison against N + 1 for the entire group. | [One private prompt](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#review-reminder) per valid requester for their own draft on the same positive outcome. No attestation or publication right. |

For reminders fix a single context, audience, epoch, cut and
source rule before intake. Require P015 evidence of at most
one source per participant in that scope across keys, renewals
and resets. Count every consenting source once, even a requester's
own. At N + 1 each requester has at least N other sources. An
absent source costs the extra unit too. Never join epochs or
issue a grant to identify a requester. Defer missing evidence.
Refuse overflow, incompatible profiles, client minima, differing
inventories or individual exclusions. Even a shared random value
can give different answers with different comparisons. A request
only controls receipt. It never grants influence. No private input
or outcome can authorize [independent release](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release).

### Allocation and reservation {#suggestion-booking}

**One opportunity for the matter.** Before intake the independent
P013 observation policy authenticates a finite partition of the
admitted scopes and their calendar. Group opportunities that
could expose the same protected fact to any allowed observer.
Include aliases, audiences, purposes, authorities, epochs, shared
permissions, earlier approvals and observable r1 paths. Group by
possible reuse of the protected fact. Mere eligibility of a person
in two independent matters does not merge them.
Take the transitive closure of possible overlaps. Require evidence
that groups are disjoint using policy facts alone.
No lookup of actual choices, authors or occupied places.

The synthetic community admits at most **two groups** across
its entire reference plan. Count allocations, including unused
ones, across revisions and epochs. Authenticate continuity before
admitting a successor. After two, close the plan to new groups.
Different groups may have the same reporters. [Report composition](#suggestion-view)
separately. A larger or renewed budget requires another review.
This cap does not bound a person's combined exposure across
communities. Assess any joint deployment separately.

Fix one purpose, owner mandate, slot and admissible round per group.
The public partition may describe independently known matters only.
For private requests preassign opaque capacity under a protected
manifest independently of demand. Do not publish a case directory.
Use the following logical keys only inside the protected order.

```text
Slot = (federation, original_group)
Terms[Slot] = (original_mandate, original_slot, purpose, phase,
               assigned_round, ordinal_zero, plan_digest)
```

The sealed partition names each original group independently of
purpose and mandate. Both P013 journals must fence the same
protected claim across replicas and handovers. Seal the terms
at booking, including the assigned round even if privately drawn.
Bind the original partition, eligible input universe, quota
evidence, time plan and action law. At reservation check the
sealed terms and current writer authority atomically with the
one claim on **Slot**. A conflicting writer cannot spend the
opportunity by arriving first. A successor must prove continuity
and fence the old writer. A change of signer, recipient, mandate,
slot label, purpose, phase or round never creates a new claim.
Never expose a common identifier across purposes.
Refuse proved overlap with an existing allocation. Where
disjointness or closure evidence is missing, defer admission.
Neither outcome creates a new point.

**Isolation before requests.** Retain [C-02](#opportunity) for
independent allocation of capacity before learning private demand.
Prove every simultaneous use fits, including peak work, delivery,
retries, cancellation, cover and audit. Reserve intake and reply
capacity separately for each place. An invitation has a fixed
audience.

**Reminder capacity.** Fix K and an authenticated snapshot of
the audience entitlements before intake, independently of drafts,
reports and requests. Count every distinct entitlement to that
audience once across aliases and devices, even for someone who
has never written a draft. Place every entitlement in one of
the K protected places. Pad any spare places. Refuse any audience
larger than K before opening. If completeness, distinctness or
isolation is uncertain, defer opening. A new draft cannot change
admission, capacity, fees or timing. Check the right to that draft
privately only inside the assigned place on request. Expose no
readable identity, author list or cross-context index.

Seal the snapshot with the plan. Later joins cannot take spare
or vacated places. Require the original entitlement and current
authority at request, commitment and every retrieval. Mask a
place on individual loss or uncertainty. Keep the duty, cover
and other places unchanged. A call triggered only by an active
request fails MS02. Never reassign a place or reopen a group.

Apply C-02 limits to the independently authorized plan. Reserve
the full invitation load against projection limits or the maximum
reminder load against the ADC reserve, context and individual
author limits. Reserve physical capacity for all K places,
including padding. Reserve application and execution allowances
once per snapshot entitlement even when idle. Padding consumes
no person's quota. Bind these budgets before requests. Keep
the same availability to other uses through the original
deadlines. No demand-based release or extra debit.
A place is neither an application nor a separate audit duty.
Verify that each private command fits its allowance. Preserve
C-06 erasure, withdrawal and replay protections. A later quota
probe must reveal nothing about use. For private ticks assign the
whole booked schedule at pool close under C-02, independently of
the action draw. Never sample recipients.

**Request handling.** Use the same covered, fixed cadence at
intake and on cancellation as for delivery. Protect the record
writes and their acknowledgements even if a place stays idle.
A valid request privately binds one draft and recipient. Order
submissions, private receipts, withdrawals and expiries under
cover, including rejected commands. Within a place accept the
first valid request in authenticated order. An exact retry is
idempotent. A competing draft cannot replace it or take effect
on cancellation. If precedence cannot be established, mask
that place. Keep invalid signatures, late submissions and
earlier individual deadlines local to the affected place.
Do not let one author change the group duty, another recipient
or the common input. Withhold the prompt if a place lacks
positive authority. A missing request prefix cannot establish
a withdrawal. Fence the affected place alone when the integrity
of other places and the common computation is independently
established. Otherwise defer on the common failure.

| Ordered step | Effect inside the protected journal |
| --- | --- |
| Allocate before intake | Seal the partition, mandate, purpose and capacity. No request, cut or decision yet. |
| Book at pool close | Admit the exact group plan once, even with no requests or all canceled. Keep the assigned capacity. Record valid recipient instructions privately. |
| Reserve when due | Check common authority, coverage and cut. Exactly one replica durably claims Slot before computing. Proven invalidity gives `Refused`, uncertainty gives `Deferred`. Neither authorizes a draw. Account for an unreserved point under C-05. |
| Resolve once | A reservation spends the opportunity even on abort, timeout or lost reply. Only the witnessed transition below can commit. No sequential fallback or advance to a new point. |
| Deliver | Exchange a fixed protected batch on schedule for every group. Only authorized real messages may be opened. Retry identical inner bytes within deadline under fresh cover. No computation on read. |

Only authorized closure of the entire phase can end the duty
before reservation. A requester can cancel their own prompt.
A failure before reservation cannot create a later point.
After the sole due instant account for a missing reservation,
including a proven owner miss, under [C-05](#completion).

### One witnessed decision {#suggestion-commit}

Retain [C-03](#input-coverage) for every partition, even if
empty. Apply P113 effects at the mandatory cut, with independent
X1 targeting and P015 coverage. I2 prevents new submissions. I3
also removes matching influence privately. Correct only the
affected constraint. Never expose a list or use a stale cut.

At the cut keep eligible originals with [effective permission](../013-whisper-social-signal-exchange/long-lived-rumors.md#suggestion-permissions)
for the allocated purpose. Check complete intervening prefixes
through acceptance. Keep only continuously valid contributions.
A late addition, renewal of consent or correction cannot add a
source back to this decision. Count once per surviving source
after filtering. A forward supplies no authority.

| Boundary | Rule in the same atomic transition |
| --- | --- |
| Group authority | Recheck mandate, phase, slot and eligible audience. A proved common cancellation or expiry stops the act. Unknown common authority blocks commitment. |
| Individual request | Require an authenticated valid request for a real prompt. Cancel on expiry, withdrawal ordered first or unresolved local precedence at the same tick. Mask only that place. A later cancellation suppresses pending delivery and retry, without undoing commitment or recalling an opened prompt. |
| Individual contribution | Remove on retraction, loss of influence or expiry at or before acceptance. For a same-tick withdrawal use witnessed order. If a valid withdrawal could precede commitment, exclude that original unless commitment is proved first. A committed result stands. |
| Coverage and time | The conservative rule requires authenticated, complete inputs with only the local precedence ambiguous. It cannot repair a missing interval, unknown action authority, fork or stale cut. Refuse proven contradictions. Defer missing coverage, including a witness outage. Never substitute zero for a gap. |
| Erasure | Only the deadline for retaining necessary evidence shortens [D](#opportunity). Expiry of influence alone leaves the authorized evidence of expiry available for settlement. Where that evidence must disappear sooner, shorten D or decline the plan. |

Witness the entire transition within one cut, window and action
mandate. Apply the same conservative exclusion when an individual
expiry can fall inside the witnessed interval. Pin the latest
terminal tick d with `d + r < D`. Reserve capacity for the final
check, including updates after the last ordinary contribution.
Earlier messages can prepare conditional inputs only. The protected
transition orders effective changes or conservatively excludes
the ambiguous original, computes the final basis, chooses once
and appends the disposition inseparably. If this
cannot fit, decline the schedule. Never reuse a precomputed outcome
or ask for another sample after a change.

For a valid group choose once with the independently authorized
low or high probability. Pin both strictly between zero and one
and check [both outcomes](#suggestion-view) before intake. Verified
empty input takes the low rate. Missing common input never reaches
a draw. A reminder group always evaluates, including when nobody
asks. Apply the same result to every place, masking all recipients
without effective requests. No participant may preview, suppress
selectively, bias, reopen or recover the draw. Treat independent
hidden sampling and atomic execution as model assumptions.

| Journal evidence, protected from individual operators | Consequence |
| --- | --- |
| `CommittedAction` | Bind the authorized invitation or all authorized prompts in one transition. A positive reminder decision with no valid requests has zero real recipients. Only recipients can verify their own permitted message. |
| `CommittedSilence` | Equally final, evidenced privately, no real message or negative receipt. |
| `Aborted` | No real delivery. Distinguish lawful stops, proved interruptions and owner omissions under C-05. |
| Disposition unknown | Fence real delivery and replay. Resolve from the original witnessed journal only. At D record a gap if still unresolved. |

A prearranged cover path runs independently of the journal.
At the scheduled handoff and every retry or poll it provides one
fixed-size opaque batch per group, with all K reminder places
or the fixed invitation audience. Replace cover privately only
on proven authority. Keep the same cadence, endpoints, padding
and acknowledgements through the delivery boundary, even after
silence, cancellation, abort, loss of a reply or no requests.
No action-only transfer, decryptable manifest or per-recipient
success signal. A common outage may interrupt service. It must
be independent of private choices. Require independent protected
evidence of both outcomes. Neither can create a room, issue a
certificate or release a draft.

### Observation policy {#suggestion-view}

**Views.** Apply [C-05](#trust) with these r2 replacements and
additions. Record each role's actual observations under shared
control as well. A protected operation does not authorize its
operator to inspect its inputs or distinguish cover. A role
that is also a recipient has the union of both views.

| Observer | Allowed view in r2 |
| --- | --- |
| P013 admission and decision owners | Own independently authorized inventory, fixed policy, plan capacity, scheduled group duty and protected settlement. No readable request set, recipient mask, draw or disposition. |
| P013 case authority for reminders | Fixed protected cancellation order per place. No readable requests, draft list, cancellation flags or recipients. No audience case event. |
| Time and order witness for reminders | One padded root per group on the fixed cadence. No visible places, changes or cancellation flags. |
| Delivery role | Public schedule, preassigned opaque routes, fixed envelopes and retry fences. No request, cancellation, occupancy, outcome or acknowledgement of real use. |
| Applicant or recipient | Own commands and private receipts. Only an authorized recipient may see their own message. No information about other requests through polling, quota or cancellation. |
| Executor, audience and readers | No ADC proposal, count or room pair. Observe only their authorized output and ordinary public consequences. |

Include the delivery role alone, with each owner, with the
case authority, with one computing party and with recipients.
Include both owners with delivery and one party, all requesters
comparing outputs and the corresponding public views.
Exercise the C-05 coalitions
and common case control. Fix an observer's own inputs and prior
knowledge. A person's own request is known to them. Never treat
a fact deduced from this run as prior knowledge. Test every
protected fact for those who lack it, including whether another
person asked, canceled, received a prompt or contributed.

**Finite mechanism record.** Compare admissible histories differing
in **one person in one group**. Hold the sealed audience snapshot
fixed. Absence means no originals, permissions or requests, never
a smaller audience. Include simultaneous changes to that person's
originals, aliases, permissions, withdrawals and requests there.
Hold other people, other groups, independent inputs, exogenous
fault schedule, observer strategy and prior information fixed.
Include induced changes, adaptive interactions and later
consequences. Predeclare a finite observation alphabet
and horizon through closure and restore, including grant metadata,
admission, refusals, scheduled times, clock buckets, errors, cover,
polling, retries, action, absence, delivery and cleanup.

For each observer and coalition at **every prefix** require for
every observable event E, with probabilities p and q in the two
histories, both `p ≤ 3q` and `q ≤ 3p`. A one-sided event fails.
Zero in both adds no evidence. Prove this for every distinct
transcript in the declared finite model. Summing gives the event
bounds. At each horizon sum the positive probability differences
over its disjoint transcripts for the best distinguishing score.
Never sum overlapping prefixes or average over observers or
histories. For p ≥ q the gap is bounded by both 2q and 2(1 − p)
by the complement. Thus every gap is at most 0.5. Prior odds can
grow at most threefold, from even odds to at most 75% certainty.
No newly conclusive disclosure is allowed. Require equal
deterministic fields given matched permitted outputs.

**Shared result check.** With fixed requests and perfect delivery
all active recipients together see one of two vectors, all
prompts or none. With no recipients they see only the empty
vector. Copying one outcome costs at most its original ratio
if the remaining observable behavior, conditional on that outcome,
has the same law in both histories. Check this premise separately.
At fixed contributions a change of request alone must leave
unauthorized views identically distributed, including every
other requester's view. The requesting author knows their own
choice. A recipient who already knows someone else has a live
request can infer their common decision. Promise no independent
decision secrecy between those recipients. Protect actual
retrieval, cancellation and interest from unscheduled signals.

For two groups apply each individual bound on the joint record
holding the other group fixed. Report joint exposure separately.
If the intermediate one-group change is admissible, chaining
gives at most nine in either direction when both change. Otherwise
prove nine directly or block combination. No reset at a new epoch.

**Separate verdicts.** Keep scheduled or induced timing effects in
the finite record. For residual jitter predeclare bins, tolerances,
sample size and simultaneous confidence bounds. Require every upper
bound on absolute differences to fit. A proved one-sided event
fails even at small frequency. A sample zero cannot prove it.
Compare voluntary responses separately with a constant 0.50 trial
under the same conditions. Require prespecified usefulness and
nuisance limits. A proved excess or additional conclusive disclosure
blocks adoption. Missing or inconclusive evidence is unresolved.
Neither measurement can certify or repair the finite model.

### Composition, recovery and expiry {#suggestion-recovery}

P013 fixes the last input, exclusive decision deadline, delivery
and retry end and policy succession rule before intake. Test
aliases and transitive overlaps against all original scopes.
Reject late bridges, splits or mergers that would spend a group
twice. Require independent evidence of disjointness. An ordinary
calendar can continue without private inputs after any outcome.

Use policy-defined slots with immutable end times. Fence decision
writers after d. Cancellation and delivery keep their own deadline.
Durable time and policy continuity must reject a stale writer
before it can read or mutate restored state. At the final
delivery boundary require independent closure of every dispatch
path, including empty ones. No late first submission or retry.
An earlier missed audit update remains a gap. Missing closure
blocks conflicting admission. A new approval cannot revive an
old scope. Reuse only independently demonstrated disjoint groups
within the original cap. If this needs retained private history,
decline the plan.

**Pending prompts.** Order each retrieval or retry atomically
with cancellations for that place. A cancellation ordered first
blocks delivery. A later one leaves the delivered copy alone
and blocks every retry. On uncertain order send only cover.
At every retrieval or retry, including after D, verify the case
authority's current head privately against the independent time
and order witness. Require coverage through that retrieval and
continuity through handover. A stale checkpoint or two matching
restored copies cannot establish freshness. Send only cover
without fresh proof. Never read an expired decision record to
authorize delivery.

**Trade-offs.** All K places cost capacity even with no demand.
A common comparison rules out personalized minima and exclusions.
A single decision can prompt many authors or none. Recipients
comparing intact copies see at most one draw. This says nothing
about metadata, correlated faults or their voluntary reactions.
Any indispensable operator or witness can consume the sole chance
by interrupting execution. Measure that loss. No backup draw or
fallback on an exact predicate.

#### What survives each deadline {#suggestion-retention}

Use [C-06](#retention) for all unaffected records and all copies.
Set the following bounds before intake. Shorter applicable owner
limits prevail. A missing record can never justify another draw.
Bind the independent close to the fixed schedule at admission.
The delivery role seals even empty schedules on the same cadence,
without publishing receipts. At delivery end erase delivery links
and retain only an authorized non-identifying closure checkpoint
within the original audit term. Enforce later rejection from
the immutable policy and time fences alone. If closed status
cannot be established after erasure, fail closed.

| Custodian | Evidence and latest use |
| --- | --- |
| P013 admission | Bind the static partition, cap, purpose and immutable dates to the independently authorized policy. Preserve only policy facts needed across revisions, without applicant, interest or usage history. Erase working mappings, admission copies and private openings by pool close. Pass the fixed plan and protected recipient instructions to execution. Apply C-06 to quota state. |
| P013 decision owner and computing parties | Keep protected instructions only through execution or earlier expiry. Erase working inputs, coins and matches at completion or abort. By D settle the point and erase claims, openings, interruptions, silence evidence and point links. No restored point may decide again. |
| P013 case authority for reminders | Maintain a protected cancellation order per place from intake through the exclusive delivery end, including after D. Keep only the authenticated head of the current prefix, replay fence and cancellation state under cover. No draft, decision, opening or point history. Erase every copy by the delivery end, sooner on an earlier data limit. Missing or stale evidence permits cover only. |
| Time and order witness for reminders | From intake keep one padded root of the current cancellation heads per group. Replace and re-randomize it on the fixed cadence even when nothing changes. Retain no previous roots. The witness sees no places, changes or flags. Erase every copy by the exclusive delivery end. |
| Authorized delivery role | Keep fixed protected batches, minimum private authorization evidence and retry fences on the same schedule. For reminders check the current cancellation prefix on every retrieval or retry, including after D. Require private proof that delivery is still permitted. Erase transient copies after each exchange. At any earlier individual deadline replace that payload and its state with cover. Erase the full delivery state by its exclusive end. Never authorize a retry from an older restored mask. No pending result in audience status or a public release journal. |
| Independent reconciler and reviewer | Before D fold the disposition on the independently witnessed schedule. Apply the original fixed seals, screening, channel erasure and tally expiry. Keep final delivery closure separate from point settlement. No reopening for a delayed receipt. |

Use [C-05](#availability-review) separately per purpose, mandate
and epoch. Count each independently admitted group once, regardless
of K, originals, keys, retries or operator changes. Never count
padding or multiply units by recipients. Both committed dispositions are
`completed`, even on delivery failure. Keep lawful stops, proved
interruptions, owner misses and incomplete coverage distinct.
Suppress sparse cohorts. Keep utilization and delivery loss in the
synthetic model only. [P112-026](private-reconciliation.md#experiment)
can check the fold independently without an outcome split.

**Delivery diagnostic, synthetic only.** P112-027 separately
counts missed fixed batches by delivery role and operator.
Use the precommitted dispatch calendar and an independent
witness of timely handoffs. Count each scheduled dispatch once
against the operator responsible at its deadline. Record sent
on proof of timely handoff, missing on proof of absence through
the deadline and unverified otherwise. A duplicate observation
or late retry cannot repair a miss. Use the synthetic reference
alone for this classification. Retain no extra delivery logs.
A handoff proves neither content nor receipt. Count cover too,
without recipient, request or disposition labels. Check the
same observations under action and silence. No operational
counter or new referral follows. Delivery can outlast the
point tally seal. A live review would require its own timing,
screening, observation and retention decision.

### Acceptance for private suggestions {#suggestion-tests}

**P112-028 supplies these oracles. P112-027 runs them.** Use
independent P013 references. Apply MS01 and MS03–MS07 to each
suggestion as applicable. MS02 and all request-specific probes
belong only to reminders. H case numbers are downstream links.
Keep r1 MI, MH and HC separate. HA05 checks separation only.

**Clock.** Use [C-07](#reference) in an H epoch ending at 43200.
Use exact ticks and one group per run. For reminders default to
K = 8 with eight independent audience entitlements, even with
one request or no reports. Keep that snapshot fixed across
matched histories. MS02 uses a separate two-person audience.
Use ten equiprobable hidden values 0 through 9.
Act below 3 on the low branch and below 7 on the high branch.
Seal allocations before intake. Close applications at −600,
book at −500, apply cut 300, reserve at 450. Prepare at 451
and 452. Include the final ordered check in the atomic transition
witnessed at 453. Use [450, 470), zero error, r = 2, D = 470
and d = 467. These times assume one final conditional transition
fits. Require capacity proof separately. Use bounded deliveries
ending at 1200 for prompts and 43500 for invitations, exclusive.
Test each deadline immediately before, at and after it and repeat
after restore. Simulate independent data at each new trial.

| ID | Input and independent expectation | H cases |
| --- | --- | --- |
| MS01 | With inputs A alone, A+B, A+B+C at invitation minimum two expect 3, 7, 7 actions. For reminders with policy N = 2 require three sources and expect 3, 3, 7, whether A requests or not. Repeat with none of the requesters contributing. Missing continuity evidence defers, certified empty input gives 3. Refuse per-author minima, exclusions, unsupported profiles, substitution or use for release. | HA01, HA03–HA05 |
| MS02 | With K = 2 and policy N = 1 fix Jan and Ola as the only audience entitlements. In separate runs use one or both as consenting sources, independently of requests. Check the audience controls below. Test neither request, Jan alone, Ola alone and both. Over all ten values with timely delivery expect 3 prompts per active requester with one source and 7 with two. When both request they receive the same outcome. Repeat with cancellation before and after booking. Keep the same duty and batch, including when empty. Match decision, delivery, case, admission and coalition views with and without each request. Require identical distributions at fixed contributions, including later quota probes, packet lengths, polls, replies, outages and cleanup. Reject action-only handoff, a readable mask, request-only work or a last-unit race. | HA04, HA06–HA07 |
| MS03 | For one pivotal original withdrawn at 452, first at 453 or locally unordered against commit expect 3 actions in ten. If commitment precedes withdrawal expect 7. Expiry at 453 gives 3, at 454 gives 7. A second continuously valid original preserves 7. Loss of group authority stops both. A missing mandatory prefix defers. Reject unchanged evidence erasure at 455 because 453 + 2 is too late. At D = 470 allow 467 and reject 468. Cancel one request first at 453 or leave its local order ambiguous and mask that place only. Cancel after commitment and suppress pending delivery without undoing completion. Preserve the other recipient and duty. Repeat the six cut and I3 probes independently. | HA01–HA02, HA04 |
| MS04 | For the synthetic law commit the act for values 0–2 below and 0–6 at the minimum. Commit silence for every other value. Seed a leaked draw, shared tick seed, preview followed by selective abort, outcome substitution and redraw on retry. Reject each even with correct aggregate frequencies. An independent interruption after reservation consumes the point with no fallback. Withhold the closing witness and expect no observable preliminary decision. | HA01, HA03, HA06–HA08 |
| MS05 | Compare [finite views](#suggestion-view). Expect 7/3 for one bare outcome and its identical copies. Reject 49/9 for two independent draws in one group. For early delivery given action at 0.65 high and 0.50 low reject (0.70 × 0.65)/(0.30 × 0.50) = 91/30. For two independent groups allow 49/9 jointly only with both single-group checks. Reject a third group. Compare jitter and human responses independently. A passing sample cannot repair a model failure. | HA06, HA08 |
| MS06 | Race replicas with equal terms. Race the invitation and reminder mandates on one original group across both journals. Also vary just the slot label, round or phase. Only the sealed terms may win, with one claim even if the conflicting writer arrives first. Lose a reply and restore before and after D. Recover identical authorized bytes or no delivery. Never recreate silence as an act. An undelivered action is retryable at 1199 or 43499 respectively, never at 1200 or 43500. A restored silence sends only cover. Run the cancellation and restore controls below. Test late retries, missing seals and a new signer. With scopes [10,20] and [21,30] admit both if otherwise independent. Adding [15,25] before intake merges them into one group. After both bookings refuse that bridge, relabeling or a split that renews authority. No admission through uncertain closure. | HA04, HA07 |
| MS07 | Use ten independent groups in a separate synthetic **oversight-only** fixture with a common mandate and purpose. Three independent missed contributions by X, four actions and three silences give three misses and seven completions even if delivery fails. Trigger screened review under the C-07 assumptions. Nine groups plus one of another purpose cannot qualify. Drop an update before D and require incomplete coverage. Seal by 43350, review once at 43500, erase at 129600 and restore at 129601. No outcome split, witness gaps or point records survive. | HA07–HA08 |

**MS02 audience controls.** Admit without drafts. Add one draft,
then several per person. Keep admission, budgets and observable
schedules identical. Reverse arrivals, replay aliases, restore
and inject a stale signer. Race two valid drafts for one place
from different devices. Reverse their authenticated order.
In each run only the first may receive a prompt. Retry it,
then cancel it. Neither draft may receive a pending prompt.
No extra place, debit or public status change.
In a separate admission control refuse a third entitlement
without a draft before intake. Defer if snapshot completeness
is unknown. In another run seal one entitlement with K = 2.
A later join gets no place. Cover both channels and charge only
the original entitlement. With two live requests revoke one
entitlement before retrieval. Mask that place alone. Separately
refuse eleven concurrent duties at C = 10.

**MS06 cancellation controls.** Start with two pending prompts.
Cancel one at 471, after D. Restore an older batch alone, then
in a separate run restore both the batch and the case replica
from before 471 and hand over authority. In both runs require
cover at 1199 even if the stale copies agree. Check against
the witness's current root. Separately withhold fresh proof
and require cover again. In fresh runs race an authorized
retrieval and cancellation at 1199. Only retrieval proved
first may deliver the prompt. Test both orders and unknown order. Keep
the other place unchanged. Erase every cancellation copy,
including the witness root, by 1200 and block restored delivery
at 1201.

**MS07 delivery control.** In separate runs schedule protected
batches at 480, 600 and 900. Witness the first, prove the second
missing and lose independent coverage of the third. Expect one
sent, one missing and one unverified, with one completed group
under action, silence or no requests. Duplicate the first record
and retry the second late. Neither changes the totals. In a
separate invitation run omit the last scheduled batch at 43499.
Expect one miss with complete witness coverage through the
exclusive end at 43500, otherwise one unverified batch.
Neither result changes the 43350 seal.

MS07 injects test obligations directly into the protected fold.
It cannot authorize a larger community plan. At the two-group
limit the reference cohort of ten is unreachable. Expect suppression
and the ordinary scheduled general check. Expose that loss of
oversight in the utility report. Do not silently relax the minimum.

### Design decision for revision 2 {#suggestion-review}

**2026-12-31. Design decision.** Freeze P112-024 revision 2
for design and close P112-028. Adopt one covered opportunity
per original group, with one policy comparison and one shared draw.
This avoids repeated threshold observations and keeps private
demand out of scheduling. The cost is reserving the full audience
capacity even without requests. Keep [revision 1](#design-review)
and the [negative H decision](hidden-use-counting-experiment.md#design-review)
independent.

**Scope of the freeze.** Freeze the [r1 inheritance
table](#suggestions), [mandates](#suggestion-contract),
[allocation and reservation](#suggestion-booking), [atomic
decision](#suggestion-commit), [observation policy](#suggestion-view),
[recovery and expiry](#suggestion-recovery), [retention and
delivery accounting](#suggestion-retention) and the reference
clock, inputs and expected results of [MS01–MS07](#suggestion-tests).
The delivery diagnostic stays synthetic. H case mappings and
execution assignments do not determine the common verdict.

**Inputs outside this freeze.** The reference assumes
[P112-017 H draft 1](persona-privacy-hidden-use.md#profiles),
[P013-COORD-002 r1](../013-whisper-social-signal-exchange/long-lived-rumors.md#participation-authority),
[both P013 contribution permissions for r2](../013-whisper-social-signal-exchange/long-lived-rumors.md#suggestion-permissions),
[P013-COORD-003](../013-whisper-social-signal-exchange.md#h-invitation),
[P013-ADC-013](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#review-reminder),
[P015's one-source guarantee](../015-nym-certificates-and-renewal-baseline.md#h-coordination)
and [P113 effects in H](../113-federation-accountability-policies-and-delegated-sanction-authority.md#persona-effects).
Use synthetic evidence for current authority and complete inputs.
Their private verification still needs independent review.
The procedures and evidence remain with their owners. No
approval of H, P112-025 r2 or an implementation is implied.

**Revisit rule.** Compare unnumbered inputs against commit
`4ad8b58d`. For numbered inputs use the versions listed above.
Before relying on a changed input, compare its authority,
scope, source bound, admissible histories, observations, clocks
and retention against these assumptions. Suspend the
affected route and reopen review if any can change a decision,
the privacy bound or an expected result, or if compatibility is
unknown. Record the comparison when the contract is preserved.
Any change to a frozen rule, authority boundary or expected
outcome requires a new revision linked to this decision.

**Review record.** No further owner approval is inferred.
The owners below retain the checks for their respective inputs
and the evidence required before use. Verify each expected
outcome independently.

| Review | Owner checks | Evidence still due |
| --- | --- | --- |
| [Mandates](#suggestion-contract) and [booking](#suggestion-booking), MS01–MS02 | P013 and P112 check both phases, isolated intake, K and the distinction between booking, reservation and delivery. | Demonstrate private distinctness, costs, quota isolation and coverage. |
| [Atomic decision](#suggestion-commit), MS01, MS03 | P015 and P113 verify the source bound, permissions, current cut, corrections and clock examples. | Demonstrate finalization with intervening changes under load. |
| [Observation policy](#suggestion-view), MS02, MS04–MS06 | P013 and privacy reviewers check the partition, fixed audience, comparison unit, cap and model limits. P104 reviews the assumed choice and abort boundary. | Prove enforceability, analyze permitted joint observations, measure residual timing and utility. |
| [Recovery](#suggestion-recovery) and [retention](#suggestion-retention), MS06–MS07 | Decision owners, witnesses and oversight check durable outcomes, fresh cancellation evidence, restore, closure, deletion and suppression. | P112-027 executes, P112-026 tests reconciliation separately. P081-027 reviews reuse only after independent evidence. |

**Open questions and next actions.** Can protected allocation,
atomic sampling and the closure fences be implemented without
new knowledge or longer retention? Can the service remain useful
at this cap and under interruption? Require P112-017 review of new
views or clocks. P112-027 must test feasibility, cost and utility
under the two-group cap and report to P112-018. Missing evidence
remains unresolved. No implementation mandate, profile approval
or G1–G6 result follows from this freeze.
