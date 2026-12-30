# P112-024 and P112-025 – Private counting of Whisper sources

Status: **Research plan, draft 1, 2026-12-30. Post-Alpha.**
Synthetic inputs only. No suite, operator mandate or deployment approved.

Based on:

- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/112-nymosium.md`
- [P112-017 profile H](persona-privacy-hidden-use.md#withdrawal)
- [P013 counting rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule)
- [P113 effects](../113-federation-accountability-policies-and-delegated-sanction-authority.md#persona-effects)

## Executive summary

A contributor reports two matters in topic W under different names
and then goes offline. A confirmed quarantine must remove both
contributions from current decisions in W. Publishing the two names
together would expose a relationship that the decision need not reveal.

**P112-024** specifies one private computation for an authorized
Whisper disclosure threshold. Keep matching and counting inside
secure multiparty computation (MPC). Only the designated P013 owner
receives the threshold result and its bound evidence. **P112-025**
first tests whether H can supply the inputs from existing ticket
handles. Recipients check the committed release. They receive no
change of status for either author. Success would cover only one
of [P013's two uses of source counts](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers).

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

Neither the 702-cell persona matrix nor Alpha authorizes computing
operators. Model them separately. Keep the existing P013 v1 counter,
publications, coordination and release rules intact. Do not mix
profiles in one total or run this experiment as a fallback.

## P112-024. Common decision contract {#contract}

P013 owns the question, inventory, counting rule and commit. P015
owns source and status verification. P113 owns the ordered remedy.
P112 owns private execution and its limits. The private counter that
reserves a unit before issuance never evaluates a disclosure condition.
Computing parties get no standing authority to open a case, inspect
individual contributions, sign a release or change a threshold.

### Inputs and result {#inputs}

1. **Fix one question.** Authenticate the original condition and
   effective narrowing, authorized purpose and recipient, issuer,
   federation, profile, context, counting audience, release audience,
   epoch, counting basis and minimum. Bind the decision to the complete
   admitted inventory commitment, policy, source status, effect revision,
   signed round, evaluation point and earliest deadline. Bind each
   evaluation to the original source, exact release slot, executor,
   intent where available and authorized phase and attempt.
   Use independently established coverage and order for each input.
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
4. **Evaluate.** Apply [P013's rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule)
   to eligible contributions after all applicable exclusions. Respect
   publication-time validity, retractions and current source status.
   Count each distinct `source/ref` once per scope. In the original epoch
   exclude the protected author's source and require N others. In
   an eligible later epoch require checked N + 1 without linking
   authors across epochs. Never add counts across scopes or epochs.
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
6. **Fence the decision.** At commit require a current result
   under [P013-ADC-012](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting).
   A changed basis invalidates the pending result. An exact retry
   adds no observation. Replay an accepted release from the journal
   without recounting. A later correction lifts only its own constraint.

**Separate coverage from observation.** Advance protected inputs in
fixed rounds, including unchanged cohorts. An effect applies at the
required cut even if nobody requests a decision. A round grants no
right to a bit. Before testing, pin a condition's permitted proposal
times, commit trigger, retry limit and expiry independently of I3.
Only evaluate at a due proposal or a real commit attempt for a
live slot with a valid proposal and required consent. At most one
answer per authorized point. Fence the commit against the current
cut. A failed fence cannot authorize another probe. A new point
needs independent authority under that schedule.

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

The question and result have the same meaning on both paths.
Use these internal values for comparison, without defining wire
bytes. Keep the two audiences distinct even when they coincide.

```text
Question = (condition, narrowing, purpose, recipient, phase, attempt,
            original_source, release_slot, executor, intent_if_bound,
            federation, profile, issuer, context, counting_audience,
            release_audience, epoch, counting_basis, minimum)
Cut      = (inventory_commitment, policy, source_status,
            effect_head, round, evaluation_time, deadline)
Decision = Verified(question_binding, cut_binding, met, evidence)
         | Deferred | Refused
```

`met` is a Boolean only in `Verified`. Keep error detail local to
its authorized owner. Do not expose which private check failed,
even on repeated calls. Commit checks the pinned heads again.
A different cut requires a new authorized evaluation. No caller
chooses a cut to probe a change.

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

Inside MPC verify that the supplied set is exactly the live range
for the X1 target against that checkpoint. Check origins, continuity
from the previous cut and authorized expiry. Cover unused tickets
too. Require the issuer to verify inclusion of the same handle
under the qualified entitlement before accepting a ticket. Keep
the entitlement and log position hidden. No spend callback.
Verify the issuer's own full admission history independently.
An authentic subset, an office's own latest head or a signature
on every supplied row cannot show that a handle was never omitted.

Use synthetic checkpoints first. A gap or missing checkpoint defers
the dependent decision. A proved omission, equivocation or invalid
opening fails verification. Neither returns a bit. Test recovery
of the same head and timely erasure of rows, openings and backups
at L. Do not retain a chain of linkable per-person commitments.
This is a proof obligation. No witness, log or extra access is
authorized by H. If completeness needs a new view or longer retention,
stop and return the design to P112-017.

### Synthetic decision sequence {#fixture}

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

With four sources in each matter two successful proposals followed
by two negative commit checks can expose participation in W1 and W2
to an owner who knows of one isolated I3. The inventories narrow
the possible pairs of nyms. A flip need not identify the pair by
itself. Row five separates this signal from withdrawal in W1 alone.
A threshold bit can reveal an exact count given enough prior facts.
Measure that inference even when the protocol exports no count.
Disclose it before enrollment and on material change. MV1 grants
no access. Reject excess inference even for correct outputs.

## Failure modes and mitigations

| Failure | Required response |
| --- | --- |
| Missing issuer partition, stale round or lost quorum | Defer dependent decisions. No inferred zero, cached positive, clear fallback or new sanction. |
| A per-person intersection, filtered count or differentiated receipt escapes | Reject the path even when every threshold result is correct. |
| A match requires the author to return or another custody opening | Fail offline enforcement. |
| Withdrawal suppresses unrelated decisions | Fail selectivity. Suspending all counts cannot pass the test. |

## Open questions

Can the owners demonstrate complete coverage without a shared
request log? Can they verify inclusion of the ordered effects
without learning which sources matched? Can the case owner audit
a decision after erasure? Which sparse cohorts fail the declared
inference bound? Keep each unanswered question with its verdict.

## Acceptance {#acceptance}

P112-024 owns the common checks. Run them with each input path.
P112-025 owns the first H comparison. Use the same event order
and independent observations throughout.

| Case | Expected result |
| --- | --- |
| MI01 · P013 parity | Compare below, at and above threshold. Exercise copies, renewal, two nyms for one source, retraction, revoked representatives and unrelated authors. Exclude the exact original author. Test later-epoch N + 1 separately on a profile allowing it. Refuse mixed scopes. |
| MI02 · Authority and completeness | Omit a contribution, an issuer partition, an update or a correction. Substitute another entitlement, topic, audience, issuer or X1 instruction. A confirmed I3 without the proper X1 target and X1 alone both fail. No threshold bit on failure. |
| MI03 · Commit and recovery | Race a decision with narrowing, withdrawal and loss of freshness before commit. Refuse stale success. Lose the reply after commit and replay the identical receipt after erasure. No recount, second release or resurrection of an expired epoch. |
| MI04 · Observations | Include the [MV1 owner](#owner-view) with exact prior counts, inventories and the whole sequence of permitted bits across cuts. Require no fresh bit from a round alone, a retry or an out-of-schedule attempt. Pin observers, allowed views, coalition bound, trials and leakage limits first. Apply the [LC08 output comparison](../112-nymosium.md#mpc-acceptance) against matched Alpha and the declared ceiling. Compare equal public inputs and outputs separately from threshold flips. Refuse probes. Detect a seeded match leak. |
| MI05 · Outage and erasure | Drop quorum, delay a cut and restore a stale replica. Defer at the first missing boundary. Verify recovery, erasure and resource budgets across replicas and backups. No late decision or weaker route. |
| MH01 · NP08 and LC05 | Reproduce all [fixture rows](#fixture) offline. Test both sides of the five-minute cut and seconds 899, 900 and 901 after I3. At 899 do not accept a stale result that already missed its cut. With full coverage require selective withdrawal by 900. With a gap defer even at 900 and 901. Preserve Z and another author's weight. At each point require two readers to verify only committed releases, reject stale-at-commit evidence and observe no I3 slot update. No release yields no public result. Test a continuing effect in a new epoch without reusing the old joins. |
| MH02 · NP02 and LC07 | Cross devices, replicas, renewals and unused tickets. Independently omit a redeemed handle at the issuer and Ola's W2 handle at eligibility. In row four the unchecked omission changes `below` to `met`. In row three it leaves `met` unchanged. In both require failed coverage and no bit. Omit an unused ticket too. Replay a stale checkpoint and fork one replica. Withhold an anchor and require deferral. Test a valid but unrelated X1 commitment and conflicting revisions. Check the original L cutoff and no fresh act lookup. |
| MH03 · NP09 and LC08 | Hold public observations fixed. Swap applicants and vary redemption independently. Require identical eligibility views for unused and used tickets, including cleanup. Compare issuer, computing parties, both offices together and independent readers. Separately run [MV1](#owner-view) on rows four and five with pre-I3 proposals. Measure W2 participation and candidate-pair narrowing from inventories, exact baseline counts and proposal-to-commit results. Include release timing. Detect two flips in row four and only W1 in row five. Detect grouping by one-sided PSI. Measure sparse rounds and correction. Reject any excess over H's own limits as well. |
| MH04 · NP10 | Inspect every retained view at expiry and after restore. Require zero author traffic after disconnect. Simulate an interrupted run and a correction after epoch end. Preserve appeal and historical evidence without new weight. Record costs and any need for extra retention. |

## Next actions

1. [P112-024](../112-nymosium.md#tracker) records the common contract
   and MI01–MI05 reference cases. [P013-ADC-012](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting)
   defines the separate evidence review.
2. P112-025 runs H first. Return per-case evidence or a reason to
   stop to [P112-018](persona-proof-feasibility.md#verdicts). Record
   privacy, enforcement and feasibility separately. No trial here
   enables a profile or closes NP08 on other surfaces.
3. P112-010 reuses the common checks with its own inputs and
   [LC01–LC08](../112-nymosium.md#late-context-acceptance). Neither
   experiment requires the other to pass.
