# P112-024 and P112-025 – Private counting of Whisper sources

Status: **Research plan, draft 2, 2026-12-30. Post-Alpha.**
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
May a custodian propose or commit a disclosure? May a projection
authority announce a crossing and propose a room? Matching, exclusion
and counting stay inside secure multiparty computation (MPC).
Each answer binds one purpose. **P112-025** tests both decisions
on synthetic H inputs, first separately and then together. Even
one bit per decision can reveal a common author to an observer
who already knows both inventories. [MV1 and MV2](#owner-view)
test this risk.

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

## P112-024. Common decision contract {#contract}

P013 owns the question, inventory, counting rule and commit. P015
owns source and status verification. P113 owns the ordered remedy.
P112 owns private execution and its limits. The private counter that
reserves a unit before issuance never evaluates either question.
Computing parties get no standing authority to open a case, inspect
individual contributions, sign an artifact or change a threshold.

### Two permitted questions {#purposes}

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

**Consume a decision point once.** Serialize each authorized point
across replicas before computing. Identify it by the owning scope,
condition or emission slot, phase and scheduled opportunity. The
first attempt pins the question and cut. A different nonce, policy,
threshold, inventory or cut cannot create another point. Even a
negative answer or a failed commit consumes this opportunity.
It leaves the emission or release slot unclaimed. After a lost
response replay only the same authorized result while valid.
If the outcome is uncertain, defer. Require a proven unclaimed slot
before the next authorized attempt. Test a bounded private record
of spent opportunities. Expire it when no replica can accept that
point again. If recovery requires exceeding a retention limit,
stop the experiment. No reader receives this record. A missing
row on a restored replica does not prove an unused opportunity.

Reject caller-selected subsets, overlapping probes and threshold changes
used to isolate a contribution. Bind retries to one authorized
decision. Bound inference across legitimate decisions too. A missing
round cannot silently restore a source or authorize release.
Never fall back to leases, clear counting or the last positive
decision. Failure creates no finding against an author.

### Two ways to supply a private match {#adapters}

| Input owner | Binding to verify inside MPC | Profile-specific limit |
| --- | --- | --- |
| P112-025, H first | Match protected qualification and issuance records by the existing scoped ticket handle, then resolve the admitted source and effect scope. | Keep eligibility blind to redemption. Test completeness through L. Add no public `influence/ref`. |
| P112-010, late binding | Compare epoch-protected `influence/ref` values bound to each presentation and the authorized withdrawal. | Keep the [shared PRF and encryption keys](../112-nymosium.md#influence-views), rerandomization, epoch isolation and holder reset in P112-010. |

Keep the input path distinct from the question. Bind both to the
profile. The two H purposes share the handle adapter. P112-010
supplies only its own disclosure input.
Use these internal values for comparison, without defining wire
bytes. Keep the two audiences distinct even when they coincide.

```text
Scope    = (federation, profile, issuer, context, counting_audience, epoch)
Purpose  = Disclosure(condition, narrowing, basis, original_source,
                      release_slot, release_audience, executor,
                      proposal_or_commit, intent_if_bound)
         | Coordination(participation_rule, projection_authority,
                        emission_slot, publication_audience, pair_intent)
Question = (input_path, scope, purpose, recipient, policy, minimum, attempt)
Cut      = (inventory_commitment, permission_head, source_status,
            effect_head, round, evaluation_time, deadline)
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

**What an offline reader checks.** A positive comparison proves
a result at evaluation time. Require separate authenticated evidence
that the owner accepted this exact intent against the required cut
at commit. Bind the decision, policy, authority, audience, epoch
and commit instant without publishing private heads or I3 timing.
A timestamp chosen during preparation cannot prove this. Test a
bounded acceptance receipt under an explicit trust model. State
who vouches for ordering and time. If current coverage at commit
cannot be established, leave the route unresolved. Delivery time
and the reader's current round have no bearing on the original
decision. The receipt carries no individual exclusion. Measure
indirect inference separately under [MV2](#emission-inference).

Each path supplies a protected decision input. Neither exposes a
lookup operation or hands a match list to the other. The H run
has no late-binding reset authority. Reuse the same decision tests
and independent reference results, never a mandate, key or verdict.

## P112-025. First experiment with H {#experiment}

Use [H without holds](persona-privacy-hidden-use.md#profiles) first.
Use a synthetic admitted snapshot, independently authorized test
decisions and the [NP08 clock](nym-personas-and-operation-proofs.md#public-correlation).
Treat a successful upstream admission as a fixture assumption.
Repeat separately for `H+hold` before making any claim for it.
Neither an uncertain hold nor an uncommitted preparation adds weight.

### Can the existing joins suffice? {#handles}

**Hypothesis.** Preserve the two existing private views. Each owner
contributes protected inputs on the common schedule. Pad traffic
and include empty rounds. The issuer knows its own redemptions.
Never send a person's handle set to an issuer or send the issuer's
coverage back to eligibility.

- Eligibility supplies the complete associations between the
  affected entitlement and **potential** handles, including unused
  tickets. Verify both inclusion and completeness as described
  [below](#coverage).
  Its quota, traffic, erasure and recovery behavior must be the same
  with and without redemption. No target-dependent index or callback.
- Each issuer supplies covered handle-to-slot and source bindings
  for its admitted scope. Prove consistency with the signed use,
  renewal history and admission evidence. Preserve one source across
  renewals. Distinguish an unused handle from an omitted issuer
  record by independent coverage. If a necessary edge cannot be
  proved under the [existing L limit](persona-privacy-hidden-use.md#withdrawal),
  stop. Do not retain a spent ticket past its lease or extend a join.
- The execution owner binds the approved measure, revision, interval
  and topic to the X1 target. Check that the input from eligibility
  covers that very target. A bare assertion by either office cannot
  move the effect to another person. Resolve topic membership inside
  MPC. Keep the instruction and grouped results away from the issuer.
- No operator may reuse a live ticket handle outside its authorized
  purpose. Start with one logical issuer and its replicas. Exercise
  migration or multiple issuers in separate scoped counts. Do not
  combine audiences or count the same source twice.

Prove that the H joins cover every eligible renewal and replica,
including a grant consumed just before a status cut. Bind a source
to the correct qualification without giving a single party both
maps. Test substitution of one valid handle for another as well as
omission. Keep only the authorized minimal associations through L.
A missing binding cannot mean "unaffected". A profile needing a new
link, operator view or clock must return to P112-017 for review.
Do not publish individual I3 slot changes alongside this experiment.
Such a second output would undo the privacy comparison. Existing
P015 admission and independent revocation checks still apply.

#### Eligibility coverage under L {#coverage}

**Candidate for testing.** Commit every potential handle to a private
qualification log for its entitlement before the ticket can leave
eligibility. Bind inserts to the same qualification and L cutoff.
Make retries idempotent and include every device, replica and renewal.
Require an independently witnessed, ordered checkpoint over all
partitions through the cut. Pin advancement against rollback and
forks. Test a checkpoint delayed past Q or ticket expiry. Defer
without extending either deadline. Pad updates on the common
schedule. A witness receives only a hiding batch commitment,
never an entitlement or its activity.

**At redemption.** Use the latest independently witnessed checkpoint
required by the common schedule at the instant of the serialized
spend. All replicas must agree on it. The holder proves inclusion
of this ticket's handle under the same hidden entitlement against
that checkpoint. Verify locally. No callback or handle-specific
update request. A later required head invalidates a prepared proof
before spend. Defer on missing coverage without extending Q or the
ticket lease. Refuse a proved fork, rollback or substitution.
A retry of an accepted spend cannot create a new spend.

Treat the presentation as an issuer observation in MH03. Hide the
entitlement, any stable lookup label or path, the position and the
first checkpoint containing the entry. Only the current common head
may be visible. Check that updates can be obtained without exposing
redemption. A single possible insertion interval can itself reveal
timing. Measure that residual from the ticket's permitted view.

**At the counting cut.** Use the checkpoint required for this
decision, even if it is newer than the one used at redemption.
Inside MPC verify that the supplied set is exactly the live range
for the X1 target. Check origins, continuity from the previous cut
and authorized expiry. Cover unused tickets too. Verify the issuer's
full admission history independently. Bind both offices' coverage
to the mandatory cut.
An inclusion receipt, an office's own latest head or signatures
on the selected rows alone cannot certify a complete live range.

Use synthetic checkpoints first. A gap or missing checkpoint defers
the dependent decision. A proved omission, equivocation or invalid
opening fails verification. Neither returns a bit. Test recovery
of the same head and timely erasure of rows, openings and backups
at L. Do not retain a chain of linkable per-person commitments.
This is a proof obligation. No witness, log or extra access is
authorized by H. If completeness needs a new view or longer retention,
stop and return the design to P112-017.

**Design precedents only.** Compare [CONIKS](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara),
[SEEMless](https://www.microsoft.com/en-us/research/publication/seemless-secure-end-to-end-encrypted-messaging-with-less-trust/)
and [Parakeet](https://www.ndss-symposium.org/wp-content/uploads/2023/02/ndss2023_f545_paper.pdf)
for checkpoint consistency and audit. Verify issuer privacy and
erasure separately. Reject a design that exposes a stable entitlement
label to the issuer or retains recoverable per-entitlement history
past L, including in update material, replicas or backups.

#### Issuer observations at redemption {#issuer-observations}

For MH03 use two new keys, two handles and two distinct contexts.
In one history the handles belong to one entitlement, in the other
to two. Hold public acts, issuer-visible uses, timing, routes and
the schedule fixed. Match the padded background load. Compare
distributions over fresh proofs, including sizes, failures, retries
and restored state. No issuer or coalition of its replicas may
distinguish the assignments beyond the predeclared limit. Repeat
with different insertion rounds under the same redemption head.
Use a checkpoint cadence allowing more than one insertion round
within the original ticket lease. If that is impossible, record
the timing bound and leave this comparison unresolved.
Detect controls with a stable entitlement label and a disclosed
first checkpoint separately. Report timing learned from existing
inputs separately from any additional signal in the proof. Stop
if the proof needs a new issuer view under H.

### Disclosure fixture {#fixture}

Use three separately authorized original-epoch conditions with
N = 4. Their protected authors are distinct from the participant
under review. The harness computes the following reference counts
after original-author exclusion and the indicated effects. In the
base fixture include one contribution by Ola in each matter under
distinct keys, other independent sources and one unused ticket.
Z is outside topic W. Keep all three decisions separate.

| Synthetic run | W1 | W2 | Z | Expected private decisions in that order |
| --- | --- | --- | --- | --- |
| Before the measure or after grant expiry alone | 4 | 7 | 4 | met, met, met |
| I2 | 4 | 7 | 4 | met, met, met |
| I3 | 3 | 6 | 4 | below, met, met |
| I3 with W2 initially at four | 3 | 3 | 4 | below, below, met |
| I3 with four independent contributors in W2 and no Ola there | 3 | 4 | 4 | below, met, met |
| Timely reversal of I3 in the first fixture, all else eligible | 4 | 7 | 4 | met, met, met |

In rows four and five start with four sources in W2. Replace Ola
by a control author in the fifth. Keep visible reports comparable
and compare both against the reference. This catches a blanket
withdrawal in W2. Each row has its own fixed inventory. Seeing W2
still meet the threshold in the third row cannot establish that its
seventh contribution was removed. Never lower N or probe a subset
of a live condition to find out. Test corrections on fresh authorized
evaluations before release. Preserve an earlier commit separately.

Disconnect Ola after admission, one hour before the decision at
`t_K`. Let both W grants expire. Use the 24-hour test epoch centered
on `t_K`. Apply each ordered change by the next five-minute cut
or sooner if required under [H](persona-privacy-hidden-use.md#rounds).
Include empty rounds. At the required boundary defer without fresh
coverage. Verify selective execution within 15 minutes of the
original decision including queues, computation, delivery and clock
error. Neither missed rounds nor restored state restart that limit.
Test new and delayed submissions in a separate run.

For each timing probe run a separate authorized history. Straddle
the first required cut with a valid proposal before I3 and a timely
commit attempt after it. Use fresh proposal checks at seconds 899,
900 and 901. Also test commit at those instants on an independently
eligible slot, with a proposal still valid then. Verify the same
clock and consent controls without I3. Expiry alone cannot pass
the exclusion test. A verified `below` at proposal cannot lead to
a commit query. Test a new proposal after correction where allowed.
Do not turn the fixture into repeated queries on one live slot.
Use the private reference for exact exclusions. At two independent
readers test the [proof at commit](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting).
Silence cannot prove a withdrawal.

### Coordination fixture {#coordination-fixture}

Test [P013-COORD-001](../013-whisper-social-signal-exchange.md#private-coordination)
independently of the [disclosure fixture](#fixture). Keep its offline
author, separate W1, W2 and Z decisions, 24-hour epoch and X1 order.
Use a policy minimum of two. Ola qualifies once in each matter,
under distinct keys. A renewal and a forward add no source. Her
grants expire before `t_K`. Each other source below is independent.
Use eligible, consenting reports unless testing exclusion.

**Synthetic clock.** Preassign opportunities ten minutes apart,
at seconds −150, 450 and 1050 relative to the test order. Fix
the schedule before introducing I3. At −150 each matter contains
only Ola, except for her replacement in W2 in the last row.
Admit all additional sources at −60. Maintain five-minute status
rounds from admission, including cuts at −300, 0, 300, 600 and
900. Order I3 just after the cut at 0. Require it in force by 300
even if the next opportunity is later. Missing coverage suspends
dependent action from that boundary. No read, retry or sanction
can move the schedule.

For NP08 use three independent schedules instead. Pin a single
first-emission opportunity in each at 899, 900 or 901 seconds,
respectively. Use coordination row two throughout, with the I3
order just after 0, no correction and no earlier emission. Require
cut 600 at 899 and cut 900 at 900 and 901. At each point the
reference counts are 1, 2 and 2. Freeze only the W2 and Z pairs.
Repeat with a missing cut. The private check must defer and emit
nothing, even when the previous evidence is only 300 seconds old.
Run the reader checks on a valid pair, a stale-at-commit pair
and a late delivery of a valid earlier pair.

| Independent history at 450 | W1 | W2 | Z | First pairs to freeze |
| --- | --- | --- | --- | --- |
| No measure, or I2 alone | 2 | 3 | 2 | W1, W2, Z |
| I3 | 1 | 2 | 2 | W2, Z |
| I3 with one fewer independent source in W2 | 1 | 1 | 2 | Z |
| Same sparse W2, replace Ola there with an independent author | 1 | 2 | 2 | W2, Z |

These numbers belong to the reference harness. The second row
detects a blanket ban on W. The last two distinguish private
exclusion from a ban on the matter. In a separate continuation
of row two correct I3 at 700, cover it by 900 and expect only
the first W1 pair at 1050. W2 and Z have already emitted.
In another history admit the second W1 source at −360, so that
W1 emits at −150. Deliver the frozen pair only after the cut at
300. Its historical proof must still verify. Expect no W1 evaluation
at 450 or 1050, even after correction. Separately admit the second
source at −60 and retract it at 60. With no other W1 source, this
transient crossing produces no pair.

### Same inventory, different questions {#joint-fixture}

In two independent histories use the original epoch, minimum two
for both purposes and a protected author A. B and C are other
sources. Keep all authorizations except those varied here fixed.

- A allows coordination and B participates. Only A and B have
  reports. Coordination reaches two. Disclosure has just one
  other source and stays below threshold.
- Admit A, B and C for disclosure. A and C are protected and
  exclude coordination. Only B participates. Disclosure reaches
  two others. Coordination stays below threshold.

Repeat the second history with C also allowing coordination.
Both decisions are positive at the same minimum and scope. Swap
their proofs. Refuse both swaps even if the same operator is
authorized for both purposes. A proposal to open a room is never
an ADC proposal, a membership grant or consent to publish the story.

## Implementation recommendations {#reuse}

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
   restore. Retain only authorized decision evidence. A review
   interval grants no extension to H handles.
5. Reuse P015's authenticated admission and retraction fold in the
   clear reference. Keep the participation filter and first-emission
   policy in P013. Use [S011's existing seams](../../60-solutions/011-whisper/011-whisper-impl.md#private-coordination)
   for planning, durable commit and recovery. Never transport a
   filtered source basis through the clear adapter. Model races
   between cut advance, two writers, recovery and replay as ordered
   events. Compare with the existing ADC model only on shared laws.

No new count for a closed epoch. Only the late-binding comparison
may [recompute an existing decision during review](../112-nymosium.md#influence-views)
under its original authority, inventory and destruction cutoff.
Never use a recomputation to issue a fresh release for that epoch.
After erasure handle corrections from the effect record and
authorized receipts, without reconstructing the inputs.

## Trade-offs

The counting infrastructure must remain available while the author
is offline. A successful count supplies no individual status answer.
A consumer that needs one requires a different review. In H the
two offices already share handles. Collusion could join their
records without MPC. Report that control separately and reject
any claim requiring privacy against that coalition. Do not inherit
[P112-010's stronger comparison](../112-nymosium.md#mpc-acceptance).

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

## Failure modes and mitigations

| Failure | Required response |
| --- | --- |
| Missing issuer partition, stale round or lost quorum | Defer dependent decisions. No inferred zero, cached positive, clear fallback or new sanction. |
| A per-person intersection, filtered count or differentiated receipt escapes | Reject the path even when every threshold result is correct. |
| A match requires the author to return or another custody opening | Fail offline enforcement. |
| A poll, subscription, replica retry or rebuild discloses a fresh threshold bit or schedules another emission | Reject the path. Restore only the original signed history. |
| Withdrawal suppresses unrelated decisions | Fail selectivity. Suspending all counts cannot pass the test. |

## Open questions

Can the owners demonstrate complete coverage without a shared
request log? Can they verify inclusion of the ordered effects
without learning which sources matched? Can the case owner audit
a decision after erasure? Which sparse cohorts fail the declared
inference bound? Keep each unanswered question with its verdict.

## Acceptance {#acceptance}

P112-024 owns MI01–MI05. Run them for each admitted combination
of purpose and input path under review. P112-025 runs both H
purposes with separate owners and then a joint observer. Keep the
disclosure vectors MH01–MH04 and the [coordination vectors](#coordination-acceptance)
distinct. Repeat the handle omissions, outages, time bounds and
erasure checks on both routes.

### Assignment to P112-018 {#np-map}

Each case has one primary NP assignment. Reuse its evidence in
other reviews. LC references are comparisons for P112-010 only.

| Review | Common | Disclosure | Coordination |
| --- | --- | --- | --- |
| NP02 · Binding and coverage | MI02 | MH02 | HC03 |
| NP08 · Selective effect and commit | MI01, MI03 | MH01 | HC01, HC02, HC04 |
| NP09 · Observations | MI04 | MH03 | HC08 |
| NP10 · Failure and recovery | MI05 | MH04 | HC05, HC06, HC07 |

### Common and disclosure cases {#decision-cases}

| Case | Expected result |
| --- | --- |
| MI01 · P013 parity | Compare below, at and above threshold. Exercise copies, renewal, two nyms for one source, retraction, revoked representatives and unrelated authors. Apply exact author exclusion and later-epoch N + 1 only in ADC where applicable. Test coordination participation and its unchanged minimum. Refuse mixed scopes and cross-purpose evidence. |
| MI02 · Authority and completeness | Omit a contribution, an issuer partition, an update or a correction. Substitute another entitlement, topic, audience, issuer or X1 instruction. A confirmed I3 without the proper X1 target and X1 alone both fail. No threshold bit on failure. |
| MI03 · Commit and recovery | Race a decision with changes to permission, withdrawal and loss of freshness before commit. Refuse stale success. Lose the reply after commit and replay identical evidence after erasure. No recount, second release, second pair or resurrection of an expired epoch. |
| MI04 · Observations | Include the owners in [MV1](#owner-view) and [MV2](#emission-inference) with exact prior counts, inventories and every authorized bit and its time. Compare an idle round with a seeded leak of one decision per round, including unused opportunities. Detect the leak. Require no fresh bit from a round alone, a retry or an out-of-schedule attempt. Pin observers, allowed views, coalition bound, trials and leakage limits first. Apply the [LC08 output comparison](../112-nymosium.md#mpc-acceptance) against matched Alpha and the declared ceiling. Compare equal public inputs and outputs separately from threshold flips. Refuse probes. Detect a seeded match leak. |
| MI05 · Outage and erasure | Drop quorum, delay a cut and restore a stale replica. Defer at the first missing boundary. Verify recovery, erasure and resource budgets across replicas and backups. No late decision or weaker route. |
| MH01 · NP08 and LC05 | Reproduce all [fixture rows](#fixture) offline. Test both sides of the five-minute cut and seconds 899, 900 and 901 after I3. At 899 do not accept a stale result that already missed its cut. With full coverage require selective withdrawal by 900. With a gap defer even at 900 and 901. Preserve Z and another author's weight. At each point require two readers to verify only committed releases, reject stale-at-commit evidence and observe no I3 slot update. No release yields no public result. Test a continuing effect in a new epoch without reusing the old joins. |
| MH02 · NP02 and LC07 | Cross devices, replicas, renewals and unused tickets. Give Ola one W2 admission path. In separate trials drop its redeemed handle at the issuer and its qualified handle at eligibility. Also leave it out before checkpointing and attempt redemption. Advance the required checkpoint between proof and spend. A proof for the old head cannot support a new spend. In row four the unchecked omission changes `below` to `met`. In row three it leaves `met` unchanged. Require no grant on a missing inclusion proof and no decision bit on incomplete coverage in either row. Omit an unused ticket too. Replay a stale checkpoint and fork one replica. Withhold an anchor and require deferral. Test a valid but unrelated X1 commitment and conflicting revisions. Check the original L cutoff and no fresh act lookup. |
| MH03 · NP09 and LC08 | Hold public observations fixed. Swap applicants and vary redemption independently. Require identical eligibility views for unused and used tickets, including cleanup. Run the [issuer comparison](#issuer-observations) with one and two entitlements. Detect both seeded leaks. Compare computing parties, both offices together and independent readers. Separately run [MV1](#owner-view) on rows four and five with pre-I3 proposals. Give the owner both inventories, exact baseline counts and the ordered proposal and commit bits with their times. Measure W2 participation and candidate-pair narrowing. Include release timing. Detect two flips in row four and only W1 in row five. Detect grouping by one-sided PSI. Measure sparse rounds and correction. Reject any excess over H's own limits as well. |
| MH04 · NP10 | Inspect every retained view at expiry and after restore. Require zero author traffic after disconnect. Simulate an interrupted run and a correction after epoch end. Preserve appeal and historical evidence without new weight. Record costs and any need for extra retention. |

### P013-COORD-001 and P112-025 acceptance {#coordination-acceptance}

P013 specifies these cases and supplies the expected decisions.
P112-025 tests them under H. Record one verdict per configuration,
purpose and case. A reference trace cannot qualify a proof system.

| Case | Expected result |
| --- | --- |
| HC01 · Eligibility | Reproduce all [coordination rows](#coordination-fixture). Vary grants, copies, retractions, status and two nyms for one source. Count each eligible source at most once per scope. Verify I2, I3, correction and Z with the offline author and no public I3 slot update. Repeat at 899, 900 and 901 with the three independent schedules. |
| HC02 · Purpose | Run [both asymmetric histories and the swaps](#joint-fixture). Omit the participation flag, then supply explicit permission. Check unchanged ADC consent. Even at threshold withhold both records when the audience cannot learn the context. Reject a different audience, purpose, minimum, epoch or authority. Allow no automatic enrollment or disclosure. |
| HC03 · Coverage | Repeat MH02 for coordination. In coordination row three omit Ola's W2 handle on either side. An unchecked omission would allow a pair. Refuse the invalid proof with no emission. Drop quorum or the required cut and defer. Repeat in row two, where both two and three would meet the threshold. A matching outcome alone cannot pass. |
| HC04 · Commit | Cross and drop between opportunities. Emit nothing. Pause after a positive result. Advance the status round, inventory, effect or participation head before commit. Require no stale pair even with a valid preparation timestamp. Substitute a receipt from another opportunity. Reject it. With an unchanged basis race two workers. Freeze exactly one pair. Rotate the key and refresh policy under the same authority. Require no new pair. At or after epoch end refuse first emission. Check status ages 299, 300 and 301 seconds independently of the required round. |
| HC05 · Crash | Crash before commitment, after acceptance but before finalizing drafts, after signing and between deliveries. Before acceptance require fresh authority once the original check is spent. After acceptance reproduce the same pair from the receipt, then reuse saved signed bytes. A partial pair cannot authorize a room step. Restore an old cache and replay a foreign pair. Neither rearms nor claims the local slot. Defer on uncertain history. |
| HC06 · Readers | Two independent readers verify the pair offline after expiry. Reject a substituted proposal, status cut, threshold link, missing proof or incompatible version. Compare two and many sources. Inspect envelopes, proof size, local views, feeds, audit exports and logs for filtered counts, contributor record IDs, commitments usable for guessing and hidden per-source changes. Detect a seeded v2 leak and a size that scales with the count. |
| HC07 · No polling | Poll, restart and rebuild before and after the crossing. Lose a negative response, race a second replica and retry the same opportunity with a changed cut or nonce. Require zero extra evaluations and no public negative result. Confirm the original pair survives an I3 drop, correction and epoch end. A new action requiring live support cannot rely on that pair. |
| HC08 · Inference | Apply MI04 to MV2 and then MV1 plus MV2. Vary sparse and mixed cohorts, retries and delayed delivery. Test the public observer, projection owner, ADC owner and their combined view. Compare coordination rows three and four at 43499, 43500 and 43501 with visible and hidden participation. Require the [MV2](#emission-inference) inference only under the stated completeness assumptions. Detect the two-public-report control. Reject excess inference or a hidden link across purposes. |

## Next actions

1. [P112-024](../112-nymosium.md#tracker) records the common contract
   and MI01–MI05 reference cases. [P013-ADC-012](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting)
   and [P013-COORD-001](../013-whisper-social-signal-exchange.md#private-coordination)
   define the two evidence reviews.
2. P112-025 runs H first. Return per-case evidence or a reason to
   stop to [P112-018](persona-proof-feasibility.md#verdicts). Record
   privacy, enforcement and feasibility separately. No trial here
   enables a profile or closes NP08 on other surfaces.
3. P112-010 reuses the common checks with its own inputs and
   [LC01–LC08](../112-nymosium.md#late-context-acceptance). Neither
   experiment requires the other to pass.
