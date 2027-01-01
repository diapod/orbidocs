# P112-027 – Finite experiment in the hidden-use profile

Status: **Run plan revision 1 frozen for design on 2027-01-01.**
Post-Alpha. No experiment has run under this plan. See the
[design decision](#decision) and [P112 tracker](../112-nymosium.md#tracker).

Based on [the Sybil challenge](../../10-challenges/002-sybil.md),
[P112-024 r2](private-threshold-counting.md#suggestion-review)
and [P112-025 r2](hidden-use-counting-experiment.md#action-review).

## Executive summary

Could the authorized message or its absence reveal who mattered,
even if nobody sees the private computation? Enumerate what each
observer can learn from the finite mechanism. Compare it with
an independent derivation by the owners of Whisper (P013). Keep
the rejected exact answers as tests of the experiment itself.

For example, Jan and Ola both contribute and ask for a reminder.
Keep both public reports. Remove Ola's permission and request
together. With policy N = 1 and perfect delivery, Jan sees
seven prompts across the ten possible draws before removal
and three across the same ten after.
An operator who sees only the covered handoff must see identical
distributions. A count of successful decisions cannot check both.

## Context and problem

[MS01–MS07](private-threshold-counting.md#suggestion-tests) specify
the shared transition. [HA01–HA08](hidden-use-counting-experiment.md#action-tests)
apply it to invitations and reminders, and test a separate release
on independent evidence. These are frozen expectations. The
[execution plan](hidden-use-counting-experiment.md#action-run)
was left open by P112-025. This plan fixes the population, clocks,
comparisons, order of work and stopping rule. It changes no
permission, retention ceiling, expected outcome or gate.

## Run plan, revision 1

### F-01. Who runs what? {#ownership}

The P112 experiment lead owns the manifest, candidate model,
integration, coverage and review record. Appoint a named
lead, a distinct P013 reference lead and an independent privacy
reviewer before either derivation starts. No author reviews their own
derivation. The P112 lead reports missing evidence explicitly.

| Work | Responsible owner and required return |
| --- | --- |
| P112-027 | P112 runs the finite model and [retained r1 controls](hidden-use-counting-experiment.md#execution). P013 supplies independent expected histories. Report ideal operations, symbolic sizes and service loss. |
| Domain inputs | P015 checks source continuity, P113 supplies ordered effects, P035 reviews publication evidence. P112-017 supplies the views. The reviewer checks prior knowledge, omitted observations and counterexamples. |
| [P112-029](#protected) | The P112 protected execution lead names a concrete candidate and measures it on synthetic inputs after the required reviews. [P104-033](../104-post-quantum-cryptographic-migration.md#p104-033) independently reviews that candidate. |
| Subsequent choices | P013 owns the utility assumptions and any separate future study of voluntary behavior. This plan authorizes no contact with participants, monitoring or human trial. |

P112-027 remains the reporting point for the frozen HA assignments.
It records the protected and behavioral checks as unresolved with
their next owners. Link later returns without revising a historical
run. The finite specification models no deployable proof system
and grants no [P112-019 handoff](persona-proof-feasibility.md#handoff).

### F-02. Reference manifest {#manifest}

**Frozen synthetic values.** Use this one manifest per
configuration. Entries inherited from the linked cases prevail in
their named subtrials. The sizes, workload, schedule
choices and utility limits are synthetic test values. They imply
no operational capacity. Do not select different values after a run.

| Field | Value |
| --- | --- |
| `plan/id` | `hidden-use-finite-experiment.v1`, revision 1 |
| `plan/bases` | P112-024 r2 at `26707b58`, P112-025 r2 at `dcf32821`, including their r1 controls. Use `2b8614ba` for the P112-025 input baseline and the compatibility record in its decision. Keep P112-024's own baseline at `4ad8b58d`. |
| `plan/inputs` | P112-017 H draft 1, P013-COORD-002 r1, both [r2 permissions](../013-whisper-social-signal-exchange/long-lived-rumors.md#suggestion-permissions), the [route references](#references), P015 one-source rule and P113 order. Apply the [decision's input pins](#decision) and both upstream revisit rules. |
| `plan/candidate-inputs` | At `8b502e68` use P098, ADC-014, P015-017, P035-023 and [P112-018 candidate 2](persona-proof-feasibility.md#verdicts) including its joint row. |
| `plan/profiles` | [H and H+hold](persona-privacy-hidden-use.md#profiles), separately. Start with H. Repeat with holds, including uncertain local outcomes at Q. A hold adds no weight. |
| `plan/scope` | One synthetic federation, one community, one issuer, one policy revision and one audience per group. Two suggestion allocations total, including unused ones. Separate cross-community control with two communities. |
| `plan/groups` | Original scopes [10,20] and [21,30]. Use [15,25] as the bridge. One immutable purpose and one Slot per original group across all mandates. Use W1, W2 and Z separately, then the [paired scopes](#cases). |
| `plan/authority` | Independent policy and time witnesses. Use the P013 projection mandate for I, counting mandate for R, approved executor and scheduled bulletin issuer for E. Exercise shared control separately. |
| `plan/law` | Exact rational arithmetic. Ideal single choice uniform on 0 through 9. Act below 3 or below 7 respectively. Two independent groups use all 100 ordered pairs. No seed, sampling or Monte Carlo estimate. E has no draw. |
| `plan/inputs-private` | Complete synthetic inventory and ideal clearance by default. Inject faults explicitly. Use opaque operations for private checks, with fresh independent symbols for protected outputs. No assumption that real proof bytes have that distribution. |
| `plan/faults` | Three computing parties, all required. Healthy run, then each one faulty alone. Omit each required supplier, owner, witness and delivery step separately. Repeat the specified combined faults and stale restores. |
| `plan/terms` | Use the invitation and reminder texts from [P098](../098-alpha-ui.md). Use one policy link on both invitation branches. No public case update. For E use the [ADC-014 rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release) with the synthetic issue below. |
| `plan/limits` | Ratios 3 and 9 under [F-03](#observations). Use [F-06](#utility) for workload and loss. Runtime suite, device budgets, residual timing samples and confidence intervals are inapplicable to the finite run. |

#### Clock, capacity and delivery {#clock}

Use integer seconds, zero error, one witnessed prefix per tick and
half-open validity. Resolve ties by authenticated order. Use the
[C-07 guards](private-threshold-counting.md#reference) and the
[MS clock](private-threshold-counting.md#suggestion-tests).
Each variant starts with fresh state. Do not accumulate independent
controls on one live plan.

| Time or resource | Reference setting |
| --- | --- |
| Epoch and preparation | [−43200,43200). Status every 300. Seal the partition, roster and authority at −4201. Open intake at −4200. Use the [H qualification and spend traces](hidden-use-counting-experiment.md#issuance-clock) in their own relative clock. |
| Applications | Close at −600, book at −500. Fix a synthetic priority order before arrivals. Use A, B, C in the three-way race. Reverse arrivals, then reverse priority separately. Never derive priority from the draw. |
| R requests | Use an online author with an independently authorized draft. Use the [exchange calendar](#exchanges) even when idle. |
| Influence | Apply [H permissions and inventories](hidden-use-counting-experiment.md#action-reference). I3 follows cut 0. Cut 300 governs the base run. Test correction on either side of 300 and at 400. Only the separate 650 booking uses cut 600 and first handoff 680. |
| Decision | Reserve at 450, prepare at 451 and 452, atomic witnessed transition at 453. Window [450,470), settlement budget 2, D = 470, last admissible tick 467. Block 468. |
| Boundary injections | 299, 300, 301, 899, 900, 901. Test the cut predicate alone. These instants confer no scheduling exception. |
| Delivery | Handoffs at 480, 600 and 900. In the 650 control use 680 and 900. For last-tick cases use a separate calendar with only the final handoff, then repeat with a failed first exchange at 480 and final retry. R ends at 1200, I at 43500. Test end − 1, end, end + 1 and restored copies. |
| Oversight | Seal by 43350, review once at 43500, erase at 129600, restore at 129601. Apply earlier owner deadlines. Follow any longer independent input clock through its own erasure and first restore. |
| E only | Public schedule −200, case opening −100, issue 400, proposal 450, commitment 453, expiry 600. Both withdrawal orders at 453, unknown order, authorization loss, evidence substitution and two offline checks. |
| R witness | One 256-byte symbolic, freshly randomized root per group per second from −4200 through 1199, including idle ticks. Keep only the current head. Erase by 1200. Compare 471 with inactivity. |
| Cover | One 1024-byte symbolic envelope per place per scheduled exchange. Use the same covered intake, cancellation, polling and acknowledgement traffic when idle. Treat real and cover as distinct only for the authorized endpoint. |
| Capacity | C = 10 group duties per operator, channel, protocol step and tick. Separately reserve 16 physical places per shared channel, operator, step and tick. Apply C-07 applicant 8/24 and context 9/27 peak/epoch limits and ten applications per intake. Preserve the separate mixed reserve test. |

**Independent release fixture.** Use synthetic laboratory L,
series River, issue 1, schedule revision 1. Accept its final
publication at 400 as the sole predicate. At opening bind the
named executor, case key, audience of two readers, evidence
disclosure and exact redacted text "The north bank is closed."
The author selects confirmation or authorizes automatic release
at opening. Bind evidence revision 1 only after publication.
Confirm at 452 when online in default mode. Require confirmation
before commitment and expiry. In the offline control disconnect
after opening through expiry. Deliver to both readers at 480,
retry the identical committed bytes at 500 after a lost receipt.
Count both readers receiving before 600 as timely for this
workload. Preserve any later delivery obligations. This clock
does not authorize an expired proposal.

Use exact policy ticks in the base run. In a separate assignment
control give one group ten private ticks 450 through 459. For
each possible tick e bind [e,e+20), preparation at e+1 and e+2
and commitment at e+3 before intake. Keep cut 300 and first
handoff 480. At booking apply the uniform
[C-02 assignment](private-threshold-counting.md#opportunity)
independently of the action. Enumerate all 100 combinations of
tick and draw. Use the same [outer calendar](#exchanges)
for all ten assignments. The chosen tick changes only the
protected transition and its actual deadlines.

**Two capacity checks.** A scheduled batch uses one group duty
at that step. Its full width, including cover, uses the separate
place budget. Two independent eight-place batches on a shared
channel use 2 of 10 duties and 16 of 16 places. Admit both when
all other limits hold. Repeat with split operators. In a separate
load control increase one width to nine while keeping eight
entitlements. Refuse 17 places before intake. Isolate MS02's
eleventh duty with one place per duty and independent applicants
and contexts. This capacity injection grants no third allocation.
Test the mixed C-07 reserve separately. Check peak and cumulative
limits including retries, acknowledgements and closing steps.
Defer unknown capacity. Never charge padding to an author or
turn a place, probe or witness update into an extra tally duty.

#### Observable schedule {#exchanges}

Use the following finite calendars for suggestions. Select the
calendar before intake. Public variants replace the corresponding
base ticks. A private draw never selects a calendar. Keep fixed outer
traffic even when a private operation is skipped. Inside each
exchange order input, check, reply and acknowledgement at the
same tick. Include both orders of a competing cancellation and
the missing-order control. Use separate protocol steps for
requests, replies and acknowledgements, with the same capacity
checks. A missing reply or acknowledgement is an observation.
Use cover when an endpoint declines an operation. Model a
carrier outage separately, identically on both sides.

| Exchange | Ticks and options |
| --- | --- |
| Contribution choice, I and R | At −3590, −440, −250, −110, 301, 452 and 453 exchange one opt-in, withdrawal or cover per sealed entitlement, with the same outer reply and acknowledgement shape. Keep each command in its authorized private order. |
| R intake | At −800 and −790 send a request, exact retry, competing request or cover as applicable. Acknowledge the private receipt or omit the acknowledgement. No second accepted draft. |
| Quota | At −700 and −650, after the request slot and before intake closes, try or skip one distinct authenticated application per tick by the same principal. Repeat with an exact retry at −699 and −649 respectively. Use C-02 charges and fixed close. At −490 and 471 probe the closed intake only. Require the same refusal and no debit. |
| R cancellation | At −550, −490 and the final retrieval tick test one cancellation or cover. Also use 452, 453 and 471 in the exact 450 run, or 652, 653 and 671 in the exact 650 run. For private ticks use the full ranges below. |
| Public status | Readers with audience access can poll once at each of −124, 299, 300, 454, 901, end − 1 and end + 1. Compare with no poll. Use the same input schedule in both histories. No private command changes public status. |
| Delivery | Use the delivery ticks above. At each tick take or skip a private poll per R place. I uses scheduled dispatch. Deliver or lose the reply. Acknowledge a received reply or lose its acknowledgement at that tick. Retry only on the next scheduled exchange while pending. Never emit a second real copy after successful acknowledgement. |
| Boundaries | In each last-tick control attempt retrieval, acknowledgement and retry at end − 1, end and end + 1 in separate runs. At and after expiry refuse locally before reading restored data. Do not extend cover or write a new receipt. |

**Choice traffic.** Cover missing reports, absent permissions,
refusals and idle entitlements too. A cover item changes no
application state and spends no allowance. Keep [P013's
per-original reserve](../013-whisper-social-signal-exchange/long-lived-rumors.md#suggestion-permissions).
For concurrent commands on two originals or in the isolated
dual-purpose test, reserve a separate fixed step per command
position on both sides, even when unused. A real command still
requires the correct case and authority. The injected late
choice at 301 cannot change cut 300. For HI01 include −90, −60
and 150 in both traces, even for no change. In the early
preparation variant replace −3590 with −3560. For the 650
variant replace 452 and 453 with 652 and 653. Keep the
disconnect fixed in each matched pair. Stop all traffic
from that client then, including cover. The service keeps
scheduled batches padded without calling the client.

**Private ticks, inclusive ranges.** For every e in 450 through
459 cover reservation at 450 through 459, computation at 451
through 462 and R cancellation at 452 through 462 and 471
through 480. Use 452 through 462 for contribution changes in
place of the exact 452 and 453. Cover witness and settlement
traffic at every tick from 450 through 479, including idle
and failed runs. At 480 keep cancellation and retrieval distinct
and exercise both orders. Only a real authorized transition
alters state. Settle and erase against the actual D = e + 20.
Generate later padding independently of erased records. The
separate cancellation root still runs through 1199.

Fix command times independently of e before comparison. Sweep
absolute ticks, then classify them against the actual commit
and D inside the reference. Never instruct a client to act
relative to a hidden assignment. Compare timing, size and
absence of each exchange across assignments for observers
without that instruction. Seed traffic only at e + 2, e + 3
and e + 21 and reject the exposed assignment even when the
action rate is unchanged. Preserve an execution role's own
authorized instruction in its view. Count the full padded
schedule against capacity, including concurrent steps.

Use protected, isolated capacity probes in the model. Start
the last-unit control with one intake unit still available after
the fixed debit. A new qualifying probe consumes it with or
without a real request. A retry never consumes another. Do not
reopen admission, book a suggestion or expose the remaining
balance through a probe. Check the same intake at each quota
tick. An omitted first probe leaves its unit for the second.
After closure no probe can use it. Use the original MS, HA and r1 clocks
for their own injections. No unscheduled optional probes.

### F-03. Histories and observations {#observations}

Start from the [H origins](hidden-use-counting-experiment.md#origins),
the frozen MS and HA tables and the [r1 priors](hidden-use-counting-experiment.md#inference).
Use each named case as a separate base history. For each enabled
group, vary each person in turn, including aliases. Keep the
sealed audience, other people, independent public inputs, faults,
policy, other groups and observer strategy fixed.

**Start and input boundary.** Start every observer's record
immediately before sealing at −4201. If a fixture has earlier
setup, start before its first event instead. In E alone start
before −200. For a joint view take the earliest start and the
latest closure and restore.
Record each observer's authorized input channels and initial
knowledge before constructing pairs. A later arrival on an
input channel stays in the trace at its actual tick.

Generate the admissible product of these alternatives per person.
Keep explicit exclusions and the reason for each impossible pair.

- Zero, one or two originals of one source, including a duplicate,
  a second valid original and a forward as separate controls.
  Use the original key, another admitted key or a reset.
- No command, an effective permission, an ineffective command,
  withdrawal or expiry. Include wrong-purpose replay, a third
  activation attempt and the ordered, ambiguous and missing-prefix
  variants in HA02 and HA04.
- For R use zero, one or two drafts in a place. Order both ways.
  Exercise no request, either valid first request, exact retry,
  competing request, cancellation and individual authority loss.
  Repeat with each subset of the K places active in the online
  control. No offline author submits or polls after disconnection.
- Include simultaneous changes. In the [MS02 joint change](hidden-use-counting-experiment.md#action-observers)
  keep both public originals. Remove A's permission and request
  while B retains both. Expect (score, ratio) = (2/5, 7/3) for
  B's prompt and (0, 1) for the covered operators without access
  to the changed inputs or recipient view. Also vary the request
  alone at fixed contributions and permission alone at fixed
  public originals.

**Match by role.** Compare every pair with the same prior,
own choices and independently supplied acts that the role is
authorized to observe. Match those acts at their actual times
even when the fixture introduces them during the run. Vary only
what remains hidden from that observer.

| Observer | Hold fixed as input | Example of a remaining comparison |
| --- | --- | --- |
| Reader | Visible originals and the author's other independent public acts | Hidden permission, eligibility or reliance |
| Eligibility office | Applicants, qualifications and their visible attributes and times | Unused versus spent tickets without publication |
| Issuer and replicas | Redemptions, issuer-visible uses, timing, routes and independent public acts under [HI01](hidden-use-counting-experiment.md#issuer-observations) | Same two presentations from one entitlement or two, including fresh proofs |
| Case authority | Commands it is authorized to know | Hidden eligibility and reliance at the cut |
| Coalition or shared operator | Union of the members' input restrictions | Only facts still unknown in the combined view |

Test complete absence of a person's originals, permissions and
requests only if all matched inputs can remain identical, including
any visible qualification or spend. For example, match a spend
without publication to the same spend followed by publication
only where the latter is invisible. Inability to read an original
alone is insufficient. Keep the entitlement in the sealed audience
throughout. Do not fix the distributions of proofs, reactions or
protocol messages being tested.

Do not match away a mechanism-induced publication, changed
visibility, timing, refusal, gap or other consequence. A newly
decisive event fails. As a harness control delete a visible
original on one side at a reader. Do the same for a qualification
at eligibility and a redemption at the issuer. Detect all three
inadmissible pairs before scoring. Separately inject an extra
issuer call, traffic only on a real permission change and a public
revision caused by the private choice. Keep those pairs and
reject each one-sided observation. Record exclusions and
uncovered facts. An empty class proves nothing. Never match
on the eventual result for the overall bound.

#### Observation alphabet and observers {#views}

Project ordered events to tuples of tick, observer, channel,
event, visible fields and size class. Channels are issuance,
admission, private commands, computation, witness, delivery,
public evidence and oversight. The finite alphabet follows.

| Channel | Visible events where permitted |
| --- | --- |
| Issuance and admission | Qualification, spend, grant, expiry, booking, refusal, deferral, quota probe and close |
| Commands and computation | Command, receipt, cancellation, poll, status, scheduled duty, message, interruption and timeout |
| Witness and delivery | Update, gap, freshness evidence, envelope, read, retry, invitation, own prompt and acknowledgement |
| Public evidence | Proposal, confirmation, publication, proof, public revision and ordinary calendar event |
| Oversight and recovery | Seal, screened review, suppression, missing coverage, handover, restore, blocked write, erasure and closure |

Include scheduled absence after each due step, including terminal
silence. Use the exact visible fields of [C-05](private-threshold-counting.md#trust)
with the [r2 replacements](private-threshold-counting.md#suggestion-view).
Size classes are the fixed root, one envelope, the batch width,
the fixed fixture shape for each other message and absence.
Preserve equality of visible bytes and links, ordering, endpoints
and lengths. Rename fresh opaque symbols only up to consistent
renaming across the entire joint trace. Record reuse explicitly.
Reference identities, hidden coins, masks and counts never enter
projections unless a seeded fault discloses them.

Generate the following closed family, taking the union of actual
views under shared control. Deduplicate identical views only with
a recorded equivalence.

1. Every C-05 and r2 role alone, including each witness, reconciler,
   reviewer, verifier, supplier, operator, executor, reader, original
   author, applicant and recipient. Include the public-only view.
2. Each owner, office and admission verifier with each single
   computing party. Both P013 decision owners together and with
   each single party. Add the public view to each coalition.
3. Delivery with each owner, case authority, one party or any
   recipient subset. Both owners with delivery and one party.
   Compare every subset of requesters, including all together.
4. The cancellation witness with the case authority, delivery
   or both. Compare the author with a witness observing a gap.
   Repeat the [HC08 controller layouts](hidden-use-counting-experiment.md#inference)
   with and without the issuer, audience rights and common control.
5. For E include both readers together and the executor, publisher
   and audience views alone and combined. Compose the same
   observers' reachable views across enabled routes and archives.
6. Separately test the two-office linkage control and report
   out-of-model collusion. Never award protection against a
   coalition already able to join the handles.

At each ordered prefix through closure and restore, aggregate exact
probability mass by **observable** transcript. Include every allowed
poll, delivery, retry and quota probe in the [calendar](#exchanges),
with the same strategy on both sides. Branch on observations
only. Cover taking and skipping each optional probe at each
scheduled opportunity within quota, subject to the
[reduction rules](#reductions).
Use a shared prefix tree or justify an equivalent partition. Never
sum overlapping prefixes. Unknown coverage stays explicit.

Use equal prior weights for the two histories in each diagnostic
comparison. The ratio uses conditional masses, independently of
the prior. For masses p and q in a single-group comparison require
p ≤ 3q and q ≤ 3p. A one-sided event fails.
Sum positive mass differences over disjoint transcripts
for the score. Enforce the implied 1/2 bound and the certainty
rule. Require equal deterministic fields on matched authorized
outputs. A request-only change gives ratio 1 in unauthorized
views. Check each single-group change on the **joint** record.
For two changes prove both directions at nine, using an admissible
intermediate history or a direct check. Otherwise block the
combination. E alone requires equality for H dependence at fixed
authority and evidence plus its own certainty and selection tests.

### F-04. Configuration and case matrix {#cases}

I means invitation, R reminder and E one independent release.
A letter repeated twice uses disjoint original groups. E consumes
no suggestion allocation. Treat group labels symmetrically only
after checking both assignments when their inputs differ.

| Allocated suggestion groups | Without E | With E |
| --- | --- | --- |
| 0 | All disabled, separate baseline | E |
| 1 | I, R | IE, RE |
| 2 | II, IR, RR | IIE, IRE, RRE |

These are eleven nonempty combinations per profile, 22 across
both, plus two disabled controls. They are scopes to test, not
blanket authorizations. For each enabled arm use every applicable
subcase in the [frozen route map](hidden-use-counting-experiment.md#action-map).
Exercise each single case with the other arms fixed, then the
joint product of compatible histories. Cover late bridges,
shared facts, aliases, a third allocation, disabled arms, missing
comparators and reuse across epochs separately. Record expected
refusal for proved overlap and deferral for unknown separation.
Inject a prior r1 answer alongside a new act in the reference
only. Retain the old observation in the joint view. Never
authorize or reissue the rejected answer.
Test a second community separately. Its new allocations cannot
justify a global exposure bound.

**Two-group inputs.** For II, IR, RR and their E combinations
assign W1 and W2 to the two scopes, then W2 and Z. Reverse the
assignment too. Keep the same audience across a matched pair.
In W1/W2 one ordered I3 affects both inventories. In W2/Z it
affects W2 alone. Hold this common input fixed while varying
a local choice. Compare a change affecting both groups under
the joint rule. Never invent an intermediate history where an
indivisible I3 changes on just one side.

Apply the [partition check](private-threshold-counting.md#suggestion-booking)
first. Shared enforcement does not by itself prove disjointness.
Use separately authorized facts for the positive case. If both
scopes could expose the same protected fact, group them before
intake or refuse the second booking. Run any forbidden joint
answers as synthetic negative controls only.

| Route | Mandatory cases and reference inputs |
| --- | --- |
| I | MS01, MS03–MS07 excluding requester probes. HA01–HA03 and HA06–HA08. Fix the invitation audience to eight synthetic members, minimum two, independent authorization even without reports. |
| R | MS01–MS07. HA01–HA02, HA04, HA06–HA08. Eight entitlements, K = 8, policy N = 4, effective minimum five. MS01 separately uses N = 2. MS02 uses Jan and Ola, K = 2, N = 1. Include the one-member, spare-place and overflow controls. |
| E | HA05 and applicable HA06 and HA08. Show that every path to counting, permission use and sampling is absent. No MS execution. Vary evidence selection, custody, confirmation, authority and withdrawal order. |
| Combination | Union of the rows and all joint observations. Include ordinary publication with and without a prompt. Refuse use of a suggestion to select a release. |

Run [HI01](hidden-use-counting-experiment.md#action-issuer) once per
pinned issuance configuration. Include the entitlement test and
every reachable presentation, both choices separately, and the
isolated dual-choice control. Cover −90, −60 and 150 around
expiry −60. Share the result across exposed routes. Require a
reachability argument before marking an arm inapplicable. Use
symbolic proofs here. Measure their distributions in P112-029.

Keep the [r1 split](hidden-use-counting-experiment.md#execution).
Reproduce MV1–MV3, HC02 permission inference and every HC08
prior and score, including zero controls. Inject the joint answers
in the reference only. Reuse origins, completeness, Q, boundaries,
withdrawals, recovery and erasure only where assigned in r2.
Record exact release and pair execution, signing, first emission,
delivery and dedicated cost work as `not run, path rejected`.
Never generalize the r1 verdict to an r2 action.

#### Permitted reductions {#reductions}

1. **Interchangeable places.** Use a representative only under
   a permutation preserving authority, visible labels, prior
   knowledge, request and fault histories, delivery order and
   the observer's own place. Keep the multiplicity and inverse
   mapping to concrete cases.
2. **Independent groups.** Factor only with a reviewed proof
   that, conditional on fixed inputs, transitions, random choices
   and observable prefixes compose exactly. Otherwise enumerate
   jointly, including shared queues, effects, operators and
   adaptive probes. Independent draws alone do not justify
   factoring W1/W2.
3. **Passive probes.** Always take a probe only if taking it is
   legal at every represented prefix and provably leaves state,
   resource use, future outputs and other views unchanged. Show
   that skipping it is a causal projection of that trace for
   each observer and coalition. The same projection on both
   sides may depend only on observations retained so far and
   the fixed strategy. Never use a discarded reply to select
   later actions. Summing masses over each projection preserves
   both likelihood bounds. Recompute any required exact score
   or equality on the specified view. Do not treat strategies
   as random alternatives to average together.
4. **Remaining branches.** Keep stateful interactions explicit,
   including quota debits, cancellation, retrieval and receipt
   loss. Reuse an identical continuation only with the same
   remaining choices, transition law, observer knowledge and
   outstanding obligations. Preserve each observable prefix
   and its mass. Do not merge on current output alone.

**Small calendar for checking reductions.** Use MS02 with K = 2,
N = 1, each source count separately and fixed public originals.
Use Jan as the sole consenting contributor for the low branch,
then Jan and Ola for the high branch. Repeat with roles reversed.
Keep the 450/453 clock and fixed cover. For each place allow
no request, request at −800, or request then cancel at 471.
Take or skip one read-only public status poll at 454 per
place. Use one fixed exchange at 480 with successful
acknowledgements. Keep all other optional probes off. For each
fixed choice of contributors the full calendar has
3² × 2² × 10 = 360 concrete traces before reduction. Taking
both polls by default gives 90 traces before projection when
the passive-probe proof holds.
Check both individual and combined views, including asymmetric
cancellation. Separately lose the entire exchange at 480.
Compare two independent copies for the grouping check, then
inject one shared delivery queue where the second batch drops
only if the first contains a real prompt. Reject the resulting
dependency and retain its joint trace.

Compare reduced and full prefix distributions for every
strategy on this small calendar. With one active request and
a positive decision, seed a poll at 454 that consumes the last
retrieval unit and masks the prompt at 480. The checker
must disallow the passive reduction and detect the changed
trace. Record the proof for the target calendar, counts before
and after reduction and a replay witness. The small comparison
checks the reduction procedure only. It cannot replace full
coverage or an equivalence argument for the larger calendar.

### F-05. Independent references and controls {#references}

Before the first comparison, commit the P013 derivations and the
P112 model independently. Pin both revisions, the exact approved
manifest and its case index. Include expected exclusions, raw input
digests, tool versions, reviewer assignments and deterministic
replay instructions. These identifiers belong to the run record.
Do not invent revisions for unbuilt references. Pin a fresh run
after any change, retaining the original result.

| Independent input | What must exist for that slice |
| --- | --- |
| E first | [ADC-014](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release) with ADC-004 and ADC-011 as prior work. Require the synthetic review records from [P015-017](../015-nym-certificates-and-renewal-baseline.md#h-release-authority) and [P035-023](../035-agora-topic-addressed-record-relay.md#h-release-review). No dependency on an implemented counter. |
| Rejected controls | [ADC-012](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting) supplies MV1 and its part of MV3. [COORD-001](../013-whisper-social-signal-exchange.md#private-coordination) and [COORD-002 r1](../013-whisper-social-signal-exchange/long-lived-rumors.md#participation-authority) supply the remaining ordered controls. The full MI suite remains with P112-010. |
| I and R | [COORD-003](../013-whisper-social-signal-exchange.md#h-invitation) and [ADC-013](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#review-reminder) respectively. Use the retained order, counting semantics, [purpose permissions](../013-whisper-social-signal-exchange/long-lived-rumors.md#suggestion-permissions), P015 lineage and [P113 effects](../113-federation-accountability-policies-and-delegated-sanction-authority.md#persona-effects). |
| Joint cases | Every applicable reference above, independently verified admission, owner combinations and the same scheduled faults. No independent return for a required arm leaves that scope incomplete. |

Share neutral event formats, rational arithmetic, the clock unit,
synthetic inputs and reporting. P013 derives expected events and
views from its own rules. P112 applies the common transition
and the H mapping. Never share decisions about eligibility,
ordering, deduplication, recipients, delivery, observer projection
or disposition. Compare canonical traces before computing scores.
Use small hand-derived vectors to check the comparison itself.
A disagreement needs a minimal witness and independent resolution.
Agreement alone cannot settle a mismatch with a frozen expectation.

**Required detector checks.** Seed every failure named in MS and HA.
Use [HA06](hidden-use-counting-experiment.md#likelihood) for the
following exact checks. A missed seed or spurious failure of a
matched zero control invalidates the run.

| Control | Expected observation |
| --- | --- |
| Constant 1/2, or a request-only change for an unauthorized observer | Score 0, ratio 1 |
| One decision at 3/10 and 7/10, perfect delivery to a live recipient | Score 2/5, ratio 7/3. Identical copies add no draw. |
| Rates 1/4 and 3/4 | Score 1/2, ratio exactly 3. Accept this boundary only. |
| Rates 1/100 and 1/2, then the mirrored silence case | Reject ratio 50 despite score 49/100. |
| Two independent draws | Ratio 49/9. Reject within one group. Across two require both individual checks as well. |
| Three draws in one group, or the early-window leak | Reject 343/27 and 91/30 respectively. |
| 1/50 against a structural zero | Reject. An unseen event in a sample stays unresolved. |
| Leaked draw, selective abort, per-author exclusion, request-only lookup, purpose-specific grant, audience revision jump or root update only on change | Detect the specific additional observation, including its first distinguishing prefix. |

### F-06. Value, load and loss {#utility}

**Synthetic arithmetic check for P013 review before the run.**
At perfect delivery assign value v = 1 for a timely suggestion
at or above the minimum and cost c = 1 below it. Use prevalence
π = 1/2. Test the full grid of π in {1/5, 1/2, 4/5} and v/c in
{1/4, 3/7, 1/2, 1, 2, 7/3, 4}, holding c at one. Use exact
weights. A qualifying case is a model label, not evidence that
a recipient will find the message useful.

Compare on the same opportunities, recipient mix, ordinary
calendar and independent losses. For R the unit below is one
active requester on one opportunity. For I use one invitation
opportunity. Also report per group, per eligible person and per
delivered message. Carry empty groups in the group denominator.

| Strategy | Expected synthetic value before service cost | At π = 1/5, 1/2, 4/5 with v = c = 1 |
| --- | --- | --- |
| No suggestion | 0 | 0, 0, 0 |
| Always send | πv − (1 − π)c | −3/5, 0, 3/5 |
| Constant 1/2 | (πv − (1 − π)c)/2 | −3/10, 0, 3/10 |
| H | (7πv − 3(1 − π)c)/10 | −1/10, 1/5, 1/2 |

Report the region where H improves on the best constant strategy,
including ties. Put x = πv and y = (1 − π)c. The advantage
before service cost is the smaller of (7x − 3y)/10 and
(7y − 3x)/10. At π = 1/2 it is positive for 3/7 < v/c < 7/3.
At v = c = 1 it reaches 1/10 for 2/5 ≤ π ≤ 3/5. Exactly two
grid cells reach 1/10. At (π, v/c) = (1/5, 4) expect 8/25 and
at (1/2, 1) expect 1/5. At perfect delivery expect 3/10 sends
per below-minimum opportunity in every cell. Reproducing these
numbers checks the calculation only. Use the exact detector as
a rejected privacy control.

**Loss and interpretation.** Apply the synthetic margin of 1/10
and nuisance ceiling of 3/10 to the whole scheduled workload,
including failures. For each stratum count a missed delivery
as zero realized benefit and zero realized nuisance. Report
missed useful actions separately. Under equal independent
delivery loss f for every strategy, multiply the gross advantage
by (1 − f). At the central point before service costs, f = 1/2
just meets the margin. Greater loss misses it. Test f = 0, 1/4,
1/2, 3/4 and 1. For unequal losses recompute each strategy on
the matched inputs before selecting the best comparator.

Report gross advantage and the maximum extra service cost that
still leaves the required margin, in the same units. At the
central point with perfect delivery that allowance is 1/10.
Report any shortfall. Recompute from scheduled opportunities under each
failure, including the worst single operator outage. Charge
unused capacity, cover, witness updates and retries as separate
resource counts. Do not equate bytes with human value. An
expected shortfall is a valid model result. Keep the utility
verdict `unresolved` until P013 independently justifies prevalence,
relative value, workload, losses, cost and limits for the use
in question. A favorable grid cell cannot supply that evidence.
Any claim about actual responses still needs separate evidence.

Reproduce [HA08](hidden-use-counting-experiment.md#action-utility)
with 100 high and 100 low groups across fresh trials. Keep the
170 versus 150 and balanced 150 versus 150 prompt comparisons
separate. Record zero denominators as undefined. Report the
suppressed two-group oversight result alongside the ten-duty
MS07 injection. Distinguish an interrupted point, a completed
silence, a lost decision reply and failed delivery after success.
Lose witness freshness from 471 with both prompts pending.
Expect one completion, a sent cover batch when witnessed, no
real prompts and two delivery losses. Do not export the split
to operational oversight.

For [E](hidden-use-counting-experiment.md#release-utility) compare
explicit advance authorization against default confirmation on
100 matched, independently eligible releases with available
custody and timely confirmation whenever online. Set offline
share to 1/2, repeat at 0, 1/4, 3/4 and 1. Expect 100 automatic
commits against 50 in the base run and 100, 75, 25 and 0 in the
variants. Require the exact offline gain and online parity.
Require zero unauthorized publications. Remove custody and
test interruptions separately. Record timely delivery as well
as commit. No model result establishes voluntary response,
acceptability of interruptions or adoption.

### F-07. Acceptance and closure {#closure}

Use separate result fields per scope. Never map a completed stage
to a passing privacy or deployment verdict.

| Field | Rule |
| --- | --- |
| Run integrity | `invalid` for contaminated derivations, broken controls or an unexplained mismatch. `incomplete` for missing required cases, references or coverage. Otherwise `valid`. |
| Finite property | On a valid scope record `pass` only after exhaustive coverage or reviewed equivalence and all applicable checks. Record `reject` with a counterexample or `unresolved` for an unestablished property. |
| Utility | Report arithmetic conformance separately from the evidence for P013's assumptions. A matching calculation leaves real utility unresolved. |
| Residual timing and behavior | Two separate returns. Leave both `unresolved` in the finite report. Scheduled or induced timing belongs in the model. Record synthetic utility separately. |
| P112-018 gate | Model evidence alone can support `reject` or `unresolved`. Only the gate owner with all evidence can enter `pass`. A seeded defect tests the harness, not the unmodified candidate. |

#### Stage acceptance {#acceptance}

| ID | Evidence required for P112-027 |
| --- | --- |
| HF01 | Assign roles before derivation. Before each affected arm runs, record P013 and P112 confirmation of the manifest and workload, independent privacy review of history classes, observations and reductions, and applicable owner returns. Verify design and input revisions, independence, exact manifest and precommitted case index. Detect a changed fixture and a missing comparator. Missing confirmation blocks that arm and dependent combinations. |
| HF02 | Check P015-017 and P035-023 records. E alone reproduces HA05, its HA06 controls and HA08 parity and gain. Verify two readers. Show no path to a count or suggestion. |
| HF03 | Reproduce the [r1 controls and closure](hidden-use-counting-experiment.md#execution). Every skip cites the rejected path and every reused check has an r2 assignment. |
| HF04 | Per profile reproduce I and R independently. Verify each applicable MS and HA subcase including the six cut probes, both tie orders, corrections, all request masks and the HI01 applicability record. Exclude mismatched independent acts. Detect induced changes, missing choice cover and traffic indexed by the private tick. |
| HF05 | Cover both scope pairs, all combinations, disabled controls, shared and split owners and every prefix in the exchange calendar. Check adaptive probes and both bounds. Record exclusions, justify each reduction and reproduce the full [small calendar](#reductions) including the stateful poll control. |
| HF06 | Admit two duties with 16 places on the shared channel. Isolate refusal of 17 places from the eleventh duty. Reproduce MS06 and MS07, recovery, coverage gaps, stale witnesses, screening, closure and erasure. Count commitments, handoffs and actual deliveries separately. |
| HF07 | Reproduce all 21 cells, both qualifying cells, the half-loss boundary, matched loads and independent controls. Report shortfalls, cost headroom and unmeasured checks. No utility pass from assumed weights or an absent denominator. |
| HF08 | Replay the report from pins, reconcile expected and actual case indices, review exceptions and hand off each result with its evidence and next owner. |

**Closure rule.** Close the model stage only after HF01–HF08,
the separate r1 closure, independent review and handoff. Require
all scheduled views and prefixes or accepted equivalence, all
seeds detected and every permitted skip explained. A confirmed
counterexample can terminate that variant with rejection. Retain
its witness, run the remaining mandatory controls and explicitly
disposition dependent tests. No silent truncation. Missing required
enumeration keeps the stage open. Measurements assigned outside
this stage may remain unresolved without blocking its closure.

Expand the [P112-018 records](persona-proof-feasibility.md#verdicts)
by profile, combination, role layout, route, gate and input versions.
Send NP02 authority, NP08 effects, NP09 views and NP10 expiry,
replay and symbolic load per the [HA map](hidden-use-counting-experiment.md#action-map).
Include joint G1, G4 and G5 returns. Never transfer an individual
pass to a combination. Keep Alpha comparisons explicit. Report a
missing analogue separately. Deliver the transition comparison
to [P081-027](../081-horizontal-protocol-primitives.md#private-suggestions).
Neither P112-026 nor P081-024 closes through this work.

### F-08. Reproduction and evidence {#evidence}

**Proposed future locations.** No executable or evidence is claimed.

| Location | Contents |
| --- | --- |
| `node:tools/acceptance/whisper-hidden-use/` | Separate `reference/`, `model/`, `comparison/` and `fixtures/`. Prefer a small exact enumerator using the existing Python toolchain and rational arithmetic. |
| `node:docs/evidence/whisper-hidden-use/<date>-finite-r1/` | Manifest, source revisions, toolchain, replay command, checksums, expected and actual coverage, independent review and verdict index. Assign distinct immutable run IDs for repeats on the same day. |

**Record fields.** For each case retain a synthetic trace
identifier, fixture and variant, profile, observer and prior,
projection rule, observed prefix, exact numerator and denominator,
expected and actual disposition, comparison result, review date
and owner. Keep minimal synthetic counterexamples and reproducible
summaries.
Reconstruct full traces from pinned inputs. No participant data,
operational keys, raw protected transcripts or live receipt logs.
Exercise erasure inside every modeled custodian and restored copy.
The independent reference cannot supply deleted information to
the running model.

Reuse the Node acceptance conventions and existing release-order
vocabulary. Consider later proofs of one claim per Slot, expiry
after restore and independence of release authority in
`node:whisper-core/lean-release/`. Neither the existing Lean model
nor a passing reference comparison certifies protected execution.

### Separate protected trial, P112-029 {#protected}

**Execution handoff, 2027-01-01.** The [trial plan](hidden-use-protected-experiment.md#decision)
and [independent review plan](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#decision)
were frozen together at revision 1 with their shared manifest.
They remain outside the [finite plan decision](#decision).
Use this decision at `e28ab600` for the HF01 prerequisite.
Link both returns by [manifest](hidden-use-protected-experiment.md#manifest)
and scope. Preserve the original finite result.

P112 can select and document a candidate before P104-033
preflight. Selection alone authorizes no protected execution.
Name the exact implementation, responsible operator, proof
configuration, supported device classes, resource ceilings and
isolation boundary. For each profile, route or
combination and controller layout require a reviewed `valid`
run with a finite property `pass` for that exact scope. A missing
or `unresolved` finite result, invalid run or standing rejection
blocks execution. A passing arm cannot qualify a joint run.
Unmeasured timing and utility remain separate. Require applicable
P112-017 view and retention review, P015 authorization of new
uses, P015-017 and P035-023 review of the proposed publication
path where applicable, and a favorable independent
[P104-033 preflight](../104-post-quantum-cryptographic-migration.md#p104-033).
Keep the P113 and P013 owner inputs pinned. There is no approved
implementation candidate in this plan.

1. Before measurement register the campaign, matched workloads,
   bins, tolerances, power, sample sizes, simultaneous confidence
   method, budgets and stopping rules. Reproduce the applicable
   finite commitments on the exact candidate. Keep calibration
   separate from the preregistered run.
2. Check actual atomic choice and fault behavior, independence
   of draws, freshness, protected HI01 presentations, cover,
   polling, retention, archives and stale restore. Compare
   measured operations, bytes, memory, latency, throughput,
   availability and witness cost with the pinned budgets.
3. Return per-view uncertainty under the
   [separate measurement rules](hidden-use-counting-experiment.md#action-measures).
   A structural one-sided event fails even at low frequency.
   A sample zero cannot prove impossibility. Missing measurements
   or overlapping limits remain unresolved. Record failures and
   send the evidence to P104 for independent assessment and to
   P112-018. No live behavior or production approval follows.

## Trade-offs

Exact enumeration removes sampling error inside the declared model.
Its cost grows with joint views and adaptive strategies. Reducing
that space requires a reviewable equivalence argument. Independent
references cost more to maintain but can expose a shared mistaken
assumption when checked against the hand-derived cases. Ideal
operations leave cost, metadata and actual hiding open.

## Failure modes and mitigations

| Failure | Response |
| --- | --- |
| A decision label or the synthetic truth leaks into a view | Invalidate the affected run. Isolate the reference and repeat with new pins. |
| A protected choice affects an observable timeout | Keep the event in the finite record. Reject a proved violation even if latency averages agree. |
| An input revision changes authority, timing or observations | Apply both frozen revisit rules before relying on it. Stop the affected route on uncertainty. |
| A carrier or witness fails | Check the specific point, delivery and coverage outcomes independently. No replacement draw. |
| A required arm is missing | Keep that arm and dependent combinations incomplete. Preserve independent results elsewhere. |

## Open questions

Can P112-029 protect the atomic decision and expiry on supported
devices at the modeled load? Can a real controller layout preserve
the assumed priors? Do voluntary responses justify the full cost?
Which nuisance limits would participants accept? These questions
remain outside finite closure.

## Design decision for revision 1 {#decision}

**2027-01-01.** Freeze the P112-027 finite run plan for design,
based on candidate `8b502e68`. Separate finite comparisons from
protected execution so that the absence of an implementation
cannot prevent a decisive synthetic rejection.

**Scope.** Freeze F-01 through F-07, including the
[manifest](#manifest), [exchange calendar](#exchanges),
[history and observation rules](#observations), [cases](#cases),
[reductions](#reductions), [independent controls](#references),
[utility calculations](#utility), [HF01–HF08 and closure](#closure).
Freeze the evidence record fields in [F-08](#evidence).
File locations, tooling, implementation choices, P112-029,
P104-033, open questions and next actions stay outside this
decision.

**Inputs.** Use `8b502e68` for the P098 presentation, ADC-014
release reference, P015-017 and P035-023 review assignments
and P112-018 candidate 2 including joint evidence intake.
These pins identify the texts, without implying completed reviews.
Other inputs retain their [recorded baselines](#manifest).
Neither upstream design changes its own input pins.

**Compatibility.** Compared with the
[P112-025 r2 input record](hidden-use-counting-experiment.md#action-review),
the P013, P015 and P113 assignments specify who returns each
reference. P035 checks publication under existing authority.
Matching each role's visible independent acts applies HA06 and
HI01. The covered schedule applies C-02. P112-017 and P112-018
retain their views and gates. No eligibility rule, privacy bound,
deadline, erasure rule or expected result changes in P112-024
or P112-025.

**Revisit rule.** Changing a frozen value, trace, history class,
comparison, reduction, control, record field or HF outcome
requires a successor plan starting at revision 2. Compare changed
inputs before use. Record equivalent changes in dated compatibility
notes. Suspend the affected scope when equivalence is uncertain.
Apply each upstream decision's own revisit rule separately.
Completed runs retain their original pins.

**Consequences.** P112-027 stays `in-progress` until the model
stage closes. No further owner approval is inferred. HF01
confirmations are due before the affected arm runs. This decision
records no execution, approval of H or gate verdict.

## Next actions

1. Assign the independent leads and reviewer before derivation.
   Record HF01 confirmations by scope before execution.
2. Obtain P015-017 and P035-023 review of the E rules first.
   Deliver the independent E reference. Then run the r1
   controls, I, R, combinations and fault and utility comparisons.
   Require each arm's prerequisites only when it is reached.
3. Measure enumeration cost early with the small calendar and a
   bounded larger case. An estimate cannot replace coverage.
   P112 records HF01–HF08 and the outstanding P112-029 and P104-033
   returns. Record the candidate before preflight. Link later
   [HP](hidden-use-protected-experiment.md#acceptance) and
   [HR](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#acceptance)
   findings separately. Revisit reuse only on independent evidence.
