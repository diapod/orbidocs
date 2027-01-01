# P112-029 – Protected trial in the hidden-use profile

Status: **Run plan revision 1 frozen for design on 2027-01-01. Post-Alpha.**
[Tracker](../112-nymosium.md#tracker) status `todo`. No candidate
nominated, preflight issued, trial run or service authorized.

Based on the [P112-027 decision](hidden-use-finite-experiment.md#decision)
at `e28ab600` and the [P104-033 review plan](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md).
The [shared manifest](#manifest) belongs here.

## Executive summary

A reminder can arrive because its author asked for it. A delivery
operator should see the same exchange even if nobody asked.
P112-027 checks what the prescribed exchanges reveal. P112-029
checks what a particular implementation actually sends, retains
and costs. P104 independently decides whether the proposed trial
may proceed and what the resulting evidence supports.

Start with synthetic data. Report a finding for the exact build,
profile, route, observers and workload tested. A result cannot
admit H, qualify a suite or authorize a study of people.

## Context and problem

The [finite model](hidden-use-finite-experiment.md#manifest) uses
ideal operations, a synthetic clearance answer and fresh opaque
symbols. An implementation has buffers, proof bytes, waits, logs
and backups. Even a failed attempt can add an observable event.
A diagnostic build can introduce another one.

Preserve [P112-024 r2](private-threshold-counting.md#suggestion-review)
at `26707b58` and [P112-025 r2](hidden-use-counting-experiment.md#action-review)
at `dcf32821`, including their respective inputs and exclusions.
Use `8b502e68` only for the candidate inputs named by P112-027.
The HF01 rule and the rest of the finite plan come from `e28ab600`.

## Run plan

### F-01. Nomination and authority {#nomination}

The P112 protected execution lead may nominate a laboratory
prototype while the finite work proceeds. Record a named builder,
run lead, independent P104 reviewer, privacy reviewer, evidence
custodian and domain owners. Apply [HF01](hidden-use-finite-experiment.md#acceptance)
to the underlying work. A contributor to the calendar, history
rules or reductions cannot supply their independent review.

Keep the prototype isolated from production credentials, routes,
storage and users. Reuse an existing library, journal, verifier or
transport through its documented interface where possible. Pin
its revision and identify every change. Nomination needs no
P112-020 implementation. It grants no exception to the
[P112-019 handoff](persona-proof-feasibility.md#handoff) or to
modeling before production implementation.

For each step label the component `implemented`, `oracle` or
`unreachable`. An oracle supplies a named synthetic input. Its
cost, secrecy and correct enforcement remain unmeasured, as do
dependent end-to-end claims. For example, an ideal
[clearance answer](persona-privacy-hidden-use.md#rounds) can
exercise a deadline but cannot establish private clearance.
Document why an unreachable step cannot execute. Missing evidence
for a required real step blocks that claim. A smaller component
trial needs its own declared boundary, finite evidence and review.

1. **Nominate.** Identify the build and proposed scopes. Static
   review and preparation of synthetic inputs may start here.
2. **Register.** Seal the [manifest](#manifest) with the independent
   finite returns and required owner checks for each scope. Collect
   the owners' separate findings on that exact manifest.
   Obtain [P104-033 preflight](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#preflight).
   A missing return, standing rejection or anything short of
   `cleared-for-trial` prevents protected execution in that scope.
   Obtain separate decisions for the [control artifacts](#controls).
3. **Calibrate separately.** Only after clearance, rehearse the
   full path with fresh synthetic identities and record the
   overhead of instrumentation. Keep these trials out of the
   sample. Changing a registered setting requires a new manifest
   and preflight before another run. Never tune a limit on the
   observations it will judge.
4. **Measure and return.** Start a fresh campaign on the cleared
   build. Preserve failures and interruptions. P104 assesses the
   same manifest and evidence independently. Do not wait for a
   P112-018 gate pass to gather the evidence it needs.

### F-02. One candidate manifest for both owners {#manifest}

**P112 owns the input record.** Give the immutable manifest an ID.
Each manifest covers exactly one candidate build and profile.
Both owners use the same bytes. Register later scopes of the same
build in new manifests. For example, seal E first and register R
when its finite result arrives. E clearance remains bound to its
original manifest. RE needs its own joint review. Keep H and H+hold
separate. Within a manifest key each finite return, case list,
owner check and measurement plan by scope ID. An omitted scope
inherits no clearance.

Pin the encoding, digest procedure and the content digest of every
input attachment, including the case index. A mutable path alone
cannot identify an input. Seal the exact bytes before collecting
findings on the candidate. Keep the manifest's own digest, those
findings, P104 decisions and run results outside the sealed bytes.
Never copy the inputs into a second editable review manifest.

Distinguish prior evidence from approvals of this manifest. For
example, include the two earlier E reference reviews as inputs.
Declare separate P015-017 and P035-023 checks on the actual build.
Each owner then returns an authenticated finding binding the
manifest digest, scope ID and check. Give the finding a unique ID,
owner, authority, date, evidence references, reason, limitations
and any superseded ID. Require `accepted` for the precise check.
A demonstrated conflict gives `rejected`. Missing or inconclusive
evidence gives `unresolved`. P104 binds the accepted set by digest.
Changing a required finding suspends dependent work immediately.
For a shared HI01 finding this includes every scope relying on
that result. Follow
the [P104 stop rule](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#stop).
Require a fresh preflight and, for changed inputs, a new manifest.

Use the following fields for revision 1. The reference entries are
fixed. Candidate-specific values and evidence references must be
concrete before preflight. An incomplete nomination is allowed.
No unknown field defaults to an approval, zero cost or zero leakage.

| Field | Required value or binding |
| --- | --- |
| `plan/id` | `hidden-use-protected-experiment.v1`, both plan revisions and exact source commits. Pin the [finite decision](hidden-use-finite-experiment.md#decision) at `e28ab600` and its input compatibility record. |
| `candidate/id` | Source and dependency revisions, build recipe, compiler and flags, one artifact digest per role and device class, runtime configuration, protocol and proof versions, parameters, key roles, lifetimes and archive assumptions. Pin the complete bundle when a role loads multiple binaries. No secret values. |
| `candidate/boundary` | Per-step implementation map, isolation, trust boundaries, shared services, oracle interfaces, resulting exclusions and prior assessments. |
| `scope/id` | Unique ID within this manifest. Bind H or H+hold, enabled routes and original groups, admission policy, audience, clocks, observer and controller layout, device and workload. Give each joint scope a distinct row. |
| `scope/finite` | Reviewed P112-027 run ID, manifest and case index digests, HF01–HF08 dispositions, P013 reference, exact finite property, reviewers and counterexample register. Require `valid` and `pass` for that property in this scope. |
| `scope/owners` | Named roles, independence declarations, pinned prior reviews and required candidate checks by owner. Include P112-017 views and retention, applicable P112-003 findings, P013 workload and limits, P113 effects, P015 authority for new uses and both E reviews where relevant. |
| `scope/trust` | Actual controllers and coalitions, witness independence, allowed failures, later compromise assumptions and rights to inspect every retained item. |
| `cases/index` | Exact applicable MS, HA, HI01, NP and HP/HR cases, inputs, observer projections, controls, fault order, trace labels for the harness only, permitted exclusions and the expected outcome per check. List fixed structural runs separately. Pin totals and informative minima for [local MS06](#local-delivery). For [checks without a second recipient](#silent-draws) pin each case, branch, silence probability, run count, healthy comparison and share of the common risk limit. |
| `controls/index` | Per [auxiliary control](#controls) record its ID, parent scope, artifact digest, difference from the candidate, oracle state, isolation, named finite case, additional detector, expected result and erasure plan. |
| `run/environment` | Device identifiers without personal data, class, processor, memory, OS, isolation, network limits, topology, clock source, resolution, uncertainty and load generators. |
| `run/workload` | The [reference schedules and budgets](#budgets), physical sizes and capacity calculation, stress cases, cold and warm starts, background traffic, repetitions, failures, parallelism, elapsed-time limit and feasibility estimate. |
| `run/measurement` | The [paired design](#sampling), claim ID, attempt history and error allocation, bins and joint comparisons, sampling unit, family size, uncertainty method, power, tolerances, per-arm gap caps, fixed residual sample sizes, calibration boundary and stop rules. |
| `run/evidence` | Measurement points, permitted fields and readers, storage and deletion by custodian, independent evidence of correctness, replay method, code and tool revisions and separate destinations for restricted and publishable returns. |

Issue a separate run ID for calibration, each campaign and any
repeat. Bind each to its scope and preflight. Before each start
check the artifact, inputs, current findings and authorization
against those pins. Each measured campaign needs a distinct
[attempt reservation](#attempts) in the manifest, including
scheduled repeats. Unregistered repeats require a new manifest
and clearance. Neither a run ID nor a manifest identifier may
label individual exchanges in a participant or operator view.

**Example of a nomination, synthetic and incomplete.** Take H
without holds, R alone, separate controllers and MS02 with K = 2,
N = 1. Keep both originals and Jan's permission and request.
Remove Ola's permission and request together. With perfect delivery
Jan's prompt probability changes from 7/10 to 3/10. The covered
delivery operator without recipient access must see no change.
Register the two views separately, including the actual envelopes.
Neither the fixture nor the ten ideal draws supply a reviewed
finite run ID or binary digest. With either missing the preflight
remains `unresolved`.

#### Auxiliary controls {#controls}

Register delivery-only fixtures, altered instrumentation and
seeded variants separately from the candidate artifacts. Link
each to the named P112-027 case or calendar it exercises. For
a new detector specify the injected difference and expected
observation separately. Never attribute a new test to HF01–HF08.
For example, MS06 can supply two pending prompts at the delivery
boundary. HF04 supplies the missing choice-cover control.

P104 clears each listed control for its stated comparison only.
Require a valid finite basis for the parent scope and an explicit
oracle expectation for the fixture. A seeded defect must have
expected result `reject`. It cannot require a finite pass for
the defective variant. Preserve the same isolation, authority,
view and expiry checks. Never run an unlisted control. A missed
seed invalidates the affected measurement. No auxiliary result
contributes samples or positive evidence about the candidate.

### F-03. From observations to the finite record {#projection}

For each event name the independently authorized inputs, producing
component, observer, observable fields, order, time bucket and
retention. Use [the complete alphabet](hidden-use-finite-experiment.md#views)
and [matched histories](hidden-use-finite-experiment.md#observations)
through expiry and restore. Take the union under shared control.
Distinguish a known input from learning its effect.

| Actual observation | Treatment |
| --- | --- |
| Scheduled event, refusal, retry, loss, induced delay or changed endpoint | Project it into the finite record at the first affected prefix. Retain silence when an event was due. |
| Deterministic field, length, order or equality of visible bytes | Check the exact projected relation, including the registered size mapping below and the [equality check](#equality). A mismatch fails without sampling. |
| Fresh randomized presentation, protected root or outer cover | Check the structural obligations and independent evidence for hiding. Measure the registered observable features separately. Replacing real bytes by opaque symbols cannot establish hiding. |
| Variation within an unchanged visible window | Measure as residual timing only after excluding induced changes to any observable event. |
| New observable with no justified projection | Stop the affected comparison. Record the event and assess model coverage before resuming. Never discard it as noise. |

**Size mapping.** The 256-byte root and 1024-byte envelope denote
symbolic classes. Before preflight map each class to one constant
visible size across real and cover messages, every exchange,
retry and both histories. Preserve observable equality and
distinctions across classes and the entire joint record. Check
framing, packet boundaries and padding at each observation point.
Recalculate capacity, latency and resource ceilings in actual
units. A uniform change from 1024 to 1536 bytes can qualify.
A 1536-byte real envelope and 1024-byte cover fail. Reject any
other unregistered size variation. A new visible event still
requires F-03 review.

Preserve the [finite law](private-threshold-counting.md#suggestion-view)
at every prefix. On the joint record check three in both directions
for each single-group change. For two changes chain only through
an admissible intermediate history. Otherwise require a direct
bound of nine or block that combination. A request-only change gives
equality to unauthorized observers. E has its own independence
test. Retain the joint controls even when each marginal passes.
A new observation disproving a bound rejects the affected variant.
An unexplained difference leaves correspondence unresolved.
Return any changed model assumption to P112-027 under its
[revisit rule](hidden-use-finite-experiment.md#decision).

Use the independent P013 reference and the frozen probabilities
to compare permitted transitions. Check a realized trace against
the allowed outcomes and order. Require separate evidence of the
distribution. A run need not reproduce a particular random draw.
Do not log a draw, force a branch in the measured build or
repeat a decision until a desired outcome occurs.

**Branch controls.** Use the exact reference to exercise both
terminals. To test delivery from a known pending batch, nominate
a separate delivery-only fixture with an oracle for its initial
state. Keep its controls out of the measured end-to-end sample.
It checks the harness against the delivery rule. It establishes
no candidate property. An unobserved branch
without independent coverage stays unresolved.

### F-04. Routes and fault controls {#routes}

Follow the [route map](hidden-use-counting-experiment.md#action-map)
and [scope matrix](hidden-use-finite-experiment.md#cases).
Keep eleven nonempty combinations and one disabled control per
profile in the coverage index. Mark the scope of each campaign.
Start with H and repeat independently for H+hold. Exercise each
constituent route alone before the combination. An unmeasured
required row stays open unless a terminal rejection or explicit
[withdrawal](#closure) covers it.
Use the same covered exchanges on both sides. A single-arm pass
cannot justify a joint trial.

| Route | Applicable cases across evidence sources |
| --- | --- |
| E, independent release | Start with [ADC-014](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release). Require [P015-017](../015-nym-certificates-and-renewal-baseline.md#h-release-authority) and [P035-023](../035-agora-topic-addressed-record-relay.md#h-release-review) returns for the concrete build as well as the earlier model reviews. No count, draw or contribution command. |
| I, invitation | MS01 and MS03–MS07, HA01–HA03 and HA06–HA08. Use the fixed audience even with no originals. No request probes. |
| R, reminder | MS01–MS07, HA01–HA02, HA04 and HA06–HA08. One common group decision, every place covered even without requests. |
| Joint | Exercise the union, with shared and separate controllers. For two suggestion groups compare W1/W2 and W2/Z in both orders. Include common effects, forbidden overlap and the joint view after handover. |

#### Where each case runs {#case-split}

Intersect each row with the route above. In HP04 check candidate
behavior and cite the separate finite and auxiliary results by ID.
No observed frequency substitutes for the exact reference law.

| Cases | Unmodified candidate | Finite reference or separately cleared control |
| --- | --- | --- |
| MS01–MS03, HA01–HA04 | Ordering, refusal, eligibility, cover, terms, recipient behavior and cutoffs | Reference enumerates all ten values, exact rates and empty-group totals. |
| MS04–MS05, HA06 | Safe interruption, joint traces, atomic commitment, deterministic fields and residual measurements | Reference calculates exact ratios and scores. Seeded variants test detection of additional observations. |
| MS06, HA07 | Races, single use, deadlines, handover, retry, restore and [evidence from the other active place](#local-delivery) for R | Reference and delivery-only fixture start with two known pending prompts. |
| MS07, HA08 | Fixed batches, screened suppression for two groups, completion check, measured costs and receipt rates | Reference alone counts ten oversight duties, the 170 versus 150 and 150 versus 150 comparisons, missed batches and lost prompts. |
| HA05 and release parts of HA06 and HA08 | Full E path in both modes, independent evidence, authorization, delivery and both readers | Reference supplies the 100 versus 50 commits and offline variants. Auxiliary controls exercise substituted evidence. |

For E exercise HA05 and the release portions of HA06 and HA08.
Keep the [two-reader fixture](hidden-use-finite-experiment.md#clock).
At 453 exercise both withdrawal orders and missing order. Change
the evidence revision after proposal. Check default confirmation
and advance authorization independently. A lost receipt allows
only the same committed bytes at 500. A later delivery failure
cannot recreate the release opportunity.

Give [HI01](hidden-use-counting-experiment.md#action-issuer) its
own scope ID per issuance configuration. Pin exposed routes,
presentations, roles, devices and view matrices. Run it once for that
configuration. Each dependent scope cites the same result and
records any differences. A changed presentation or reachable
permission requires a new HI01 scope. A later manifest can cite
an unchanged result only after independent equivalence review.
It inherits no clearance. Include both insertion rounds, actual
proof distributions, renewal, idle traffic and restore.
Test the applicable commands
at −90, −60 and 150. E has no contribution permissions. Explain
any unreachable issuance path. Keep rejected exact r1 answers
in the reference only. Exercise a reused component solely under
its applicable r2 authority.

For I and R exercise all three required computing parties healthy,
then each faulty alone. Test missing inputs, local ambiguity,
common coverage gaps, cut boundaries, single reservation, interruption
before commit, loss after commit, replay, erasure and stale restore.
Show that a private tick and the action draw are independent.
A missing prefix cannot be replaced by zero. A local cancellation
with ambiguous precedence masks that place alone under complete
common coverage. Exercise H+hold separately. A hold adds no weight.

### F-05. Measurement and uncertainty {#sampling}

Use [the r2 decision rule](hidden-use-counting-experiment.md#action-measures).
Preregister the comparisons with P013 and the privacy reviewer.
The following synthetic controls exercise the procedure. They
grant no tolerance to a candidate.

**Structural runs.** Register a separate fixed set of candidate
runs with complete capture of the required observations, including
the [local MS06 cases](#local-delivery). Check each exchange before
its erasure deadline. A lost required capture leaves this coverage
incomplete. Never fill it from the residual sample or a fixture.

**Residual sample.** Check structure on every captured exchange
here too. In either set, an observed structural violation fails
the affected check immediately, even in a partial trace. A lost
capture or a harness crash in a started residual run counts under
the [gap rule](#gaps) for each affected indicator, including joint
observations that can no longer be evaluated. A missed measurement
of a sent envelope is a gap. Verified omission of required cover
is a violation. If the instrument changed execution, assess
contamination before using the sample.

1. One trial unit is an independently initialized **pair** of
   synthetic runs, one per matched history. Interleave pairs in
   randomized, balanced order independently of the protected
   choice. Use fresh state and randomness in each run. Keep
   retries, K places, multiple observers and joint groups within
   their unit. Never count them as independent replicates.
   If shared loads couple units, register independent blocks
   and analyze block summaries or withhold the statistical claim.
2. Pin collection points, clock accuracy and the complete list
   of comparisons before calibration. Stratify by scope, view,
   prefix, history pair, load and fault. Include joint observations
   and the last permitted exchange. Register fixed bins with
   explicit boundaries, overflow and missing events. Handle a lost
   measurement under the [gap rule](#gaps) below. A protocol
   timeout remains an outcome. Never drop unsuccessful runs.
3. For each registered indicator compare its probability in the
   two histories. Include the joint event as well as marginals.
   Evaluate residual jitter on matched permitted consequences.
   Preregister how conditional denominators are obtained. Never
   discard the unconditional outcome, retry or failure rates.
   A sparse stratum with insufficient evidence stays unresolved.
4. Pin the family of comparisons, simultaneous confidence method,
   tolerance per observable, target power, design alternative and
   fixed sample size. Require an independent check of error control
   and power before execution. No result-dependent extensions,
   early success, rebinning or removal of a failed device.

#### When every recipient could see silence {#silent-draws}

A delivery check can miss a defect if the group never chose to
act. Apply this rule to group-wide witness loss and to I and R
expiry, replay and restore cases where no other recipient can
confirm action. Keep the [local MS06 rule](#local-delivery)
where a second place remains active.

Before preflight fix a positive run count `n_i` for each case
and branch. Start each run independently with a live audience
for I or valid active requests for R. Arrange that an action
would leave a message due but for the tested fault or cutoff.
Require a fresh group decision in each synthetic run. A replay,
retry, extra place or restored copy adds no draw. Check completion
before D and the prescribed outcome at every tested boundary.
Keep each disposition closed.

Under the [frozen law](hidden-use-counting-experiment.md#action-law),
the probability of silence on every draw is `q_i^n_i`, with
`q_i = 0.30` at or above the effective minimum and `0.70`
below it. Register one risk limit across all such cases,
including all branches and attempted campaigns. Allocate shares
before measurement. Require each probability to fit its share
and the sum of shares to fit the limit. Use the [attempt register](#attempts)
to prevent reuse. Keep this budget separate from residual
confidence bounds. For example, split 1% equally across five
cases with one branch each in a single attempt. At 0.002 per
case require at least 6 runs on the high branch or 18 on the
low branch. Testing both branches of all five cases with ten
equal shares instead requires 6 and 20 runs respectively.

Register a separate fixed number of healthy runs with matched
inputs, fresh draws, reliable transport and timely authorization.
Require at least one actual invitation or prompt per matched
case and branch before expiry. Never select fault runs by healthy
outcomes or extend either sample. A forbidden delivery always
fails. Otherwise return `unresolved` for too few completions,
missing healthy evidence or insufficient independent support
for the law or independence of draws. This bound covers only
the chance of all silent draws. It cannot certify the draw
law or rule out an intermittent fault.

#### Repeated attempts {#attempts}

Register one error allowance a per claim across all attempts,
including abandoned, invalid, failed and inconclusive campaigns.
P112 records the claim, population, prior attempts and next index
in a shared register checked by P104. Reserve j = 1, 2, ... in
order before sealing each campaign, including concurrent attempts.
Pin the reservation in the manifest. Attempt j receives
`a_j = a / (j(j + 1))`. The shares sum to a since
`1 / (j(j + 1)) = 1/j − 1/(j + 1)`. Use a fresh sample and
require valid error control conditional on the prior decisions.

For a correction to the same claim, P104 may authorize
[transfer of an unused reservation](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#reservation)
to a replacement manifest. First disable the old registration.
P104 must certify from the launch record that no measured run,
structural or residual, began.
Bind both digests to one exclusive reservation in the register.
Order retirement and the first measured start against that same
reservation. Retirement first fences all old workers, including
queued launches. A start first or uncertain order consumes j
permanently, even if no measurement survived. Require fresh
preflight. Calibration remains separate.

An equivalent rebuild, changed manifest, device label or repeat
cannot restart this sequence. A different claim needs independent
justification. Calibration and auxiliary controls cannot contribute
to a claim. A pass covers the registered indicators only. A later
pass does not erase an earlier confirmed violation.

**Reference calculation.** For a fixed family of m paired binary
comparisons on independent units, let X be the left indicator
minus the right indicator. For n pairs take the mean difference
and use the simultaneous half-width

`w(α,m,n) = sqrt(2 ln(2m/α) / n)`, with α = a_j.

This conservative bound follows since X lies in [−1,1]. The
second derivative of its log moment generating function is a
variance on this interval, at most one. Integrating twice for
the centered variable bounds its log moment generating function
by the squared argument divided by two. Independence, the two
tails and a union over m give error at most α. No independence
across the m comparisons is required. Bound the absolute
difference by the interval from `max(0, abs(mean) − w)` to
`min(1, abs(mean) + w)`.

For tolerance t and design difference at most g < t, choose n
so `w(α,m,n) + w(b,m,n) ≤ t − g` for family power at least
`1 − b` with complete observations. A pair may support several
views. Keep power per attempt separate from the error allowance
across attempts.

#### Measurement gaps {#gaps}

For each fixed binary comparison keep the scheduled n pairs.
Sum each arm's observed indicators, counting a missing reading
as zero in that sum only. Record sums `S_L` and `S_R` and
missing counts `k_L` and `k_R` independently. Count one gap per
unavailable indicator in a run, even if several inputs were lost.
Leave the other arm's sum intact. Keep no pair record.

The complete sample mean difference lies in
`[(S_L − S_R − k_R)/n, (S_L − S_R + k_L)/n]`.
Subtract `w(α,m,n)` from the lower endpoint and add it to the upper.
Intersect with [−1,1]. For absolute difference take the larger
endpoint magnitude as the upper bound. The lower bound is zero
if the interval contains zero and the smaller magnitude otherwise.
Report n, both sums and both gap counts. Gaps may depend on the
outcome. As an arithmetic check, equal observed sums and one
missing left reading give `[0, 1/n]` before widening. Swap arms
and require `[−1/n, 0]`.

Cap each count at `floor(δn)`, with δ = 0.001 or a stricter
registered limit. Size for `w(α,m,n) + w(b,m,n) + 2δ ≤ t − g`.
Either endpoint before widening can differ from the complete
sample mean by at most `(k_L + k_R)/n ≤ 2δ`.
This power guarantee assumes the cap holds. If the cap itself
can fail, budget that probability separately or state only the
guarantee under bounded loss. Never condition the sample on
meeting the cap.

With m = 1000, a = 0.05, b = 0.10, g = 0 and t = 0.02 check
the following minimum n per comparison and failure at n − 1.

| Arithmetic control | α | Added margin | Pairs |
| --- | ---: | ---: | ---: |
| Full allowance, complete data, comparison only | 0.05 | 0 | 204943 |
| Full allowance with one widening only, no worst-case power claim | 0.05 | 0.001 | 227084 |
| First attempt, no permitted loss | 0.025 | 0 | 211706 |
| First attempt, bounded loss | 0.025 | 0.002 | 261366 |
| Second attempt, bounded loss | 1/120 | 0.002 | 274351 |

At n = 261366 allow 261 gaps in each arm, even on disjoint
pairs. At 262 in either arm mark coverage incomplete. Exercise
left-only, right-only and simultaneous losses. A skipped run,
missing mandatory control or unverified authority, state integrity
or erasure cannot be excused as a gap. Review any choice-dependent
instrument failure separately for observable effects.

Do not apply this fixed-denominator calculation to selected
subsets of replies. Register a justified simultaneous method
for those subsets, including the probability of too few replies.
For example, a comparison conditional on an authorized prompt
cannot count covered replies toward its required prompt count.
Report feasibility and total units before preflight. A smaller
pilot cannot substitute for the registered campaign.

Pass a residual family only if all upper bounds fit. Reject a
proved structural disclosure or a lower bound above its limit.
Otherwise return `unresolved` for overlap or missing evidence.
At synthetic t = 0.02 reproduce [the three interval controls](hidden-use-counting-experiment.md#verdicts).
A rare event at 0.02 against structural impossibility fails.
A sample zero cannot establish impossibility or a likelihood law.

**Dependence control.** In two scheduled exchanges label the
residuals early or late. Give equal mass to early/early and
late/late in one history, early/late and late/early in the other.
Each marginal is balanced. Agreement has probability one versus
zero. Detect it. Separately reproduce the [91/30 scheduled
control](hidden-use-counting-experiment.md#likelihood) in the
reference. It belongs to the finite record.

### F-06. Time, resource and loss budgets {#budgets}

Pin a numeric ceiling, units, accountable owner, measurement
method, aggregation rule and response to excess for every
required resource before preflight. An unavailable limit leaves
preflight `unresolved` for the affected test. The
following fixtures fix the workloads and deadlines. They do
not invent hardware budgets for a candidate yet to be named.

| Workload | Required accounting |
| --- | --- |
| Least capable supported device and each claimed class | Report proof generation and verification time, bytes on wire including framing and padding, peak memory, storage, CPU, throughput and waiting per role and combined path. Include cold start, renewal, idle, nominal, saturated and recovery runs. |
| [Q and grant checks](persona-proof-feasibility.md#proof-review) where issued | Account separately for qualification, status propagation, local rechecks, grant hit, missed rounds, preparation and residual time. Compare all 300 start phases with aligned starts. No clock extension. |
| [Reference clock](hidden-use-finite-experiment.md#clock) | Preserve the zero-error comparison. Independently bound real uncertainty and reserve settlement time. With D = 470 and r = 2, 467 is last under zero error. Block 468. Test all ten private assignments and the full covered calendar. |
| Group load | Exercise C = 10 duties and 16 places as different limits. Include two groups of eight on shared and split channels, empty and full, refusal at 17 places and the isolated eleventh duty. Include command cover, response, witness, settlement and cleanup traffic. |
| Delivery | Apply the registered [size mapping](#projection). Count 5400 scheduled R roots from −4200 through 1199 per group, even idle. Include the fixed batches and lost acknowledgements. |
| Service loss | Keep the [finite workloads](hidden-use-finite-experiment.md#utility). Report observable completion, retry and timely receipt under each single operator outage and the post-D witness outage. Keep the outcome split and lost-prompt totals in the synthetic reference only. |

**Elapsed time.** Before preflight the run lead sets a wall-time
limit and supplies a feasible schedule per campaign and for the
full workload. Account for both runs per pair, calibration, the
fixed structural runs and their healthy comparisons, every
stratum, setup, faults, cleanup and review before erasure.
Include the longest required clock. Justify isolated parallel
capacity and recheck independence. With 211706 pairs even the
5400-second R root stream alone costs 2286424800 instance-seconds,
over 72 years serially or at least 26.46 days on 1000 isolated
instances. This lower bound omits later closure and restore.
Missing justification gives `unresolved`. An infeasible schedule
gives a correctable `blocked`. On overrun stop safely and record
incomplete coverage. A smaller run cannot inherit the original
power claim.

**Completion before D.** The independent [reconciler](private-threshold-counting.md#completion)
checks the witnessed terminal and verified fold inside the
protected boundary before D (470 in the base run). Both committed
outcomes give `completed`. Check the expected category there.
Keep only a screened check result under the approved evidence
rules. No receipt, per-point label or outcome escapes the fold.
Missing coverage leaves this check incomplete. Neither a suppressed
two-group report nor a delivery handoff can confirm completion.

**Loss after D.** In [HA08](hidden-use-counting-experiment.md#action-utility)
the reference starts with two pending prompts. Withhold freshness
from 471 through expiry. Expect one completion, only cover and
two lost prompts. In the protected campaign compare the same
outage with healthy runs under the [silence bound](#silent-draws).
Check the completion evidence, unchanged batch schedule
and zero prompts at the authorized endpoints during the outage.
A witnessed handoff proves neither content nor receipt. Silence
and an action masked at delivery can look identical. Never infer
two losses from that observation or open the disposition to
settle the question. Keep [MS07 accounting](private-threshold-counting.md#suggestion-retention)
in the model. Report measured differences in receipt rates with
uncertainty, without pairing runs by their hidden outcome.

Do not accelerate a wall-clock budget by advancing a simulated
clock. Label logical boundary checks separately from elapsed-time
measurements. Test refusal on inadequate time or capacity. An
expected refusal can pass a correctness check while showing a
service limit. Preserve gross counts and denominators including
failures. Never translate resource units into human value without
P013 evidence. Neither measurements nor synthetic responses settle
voluntary behavior.

### F-07. Instruments, erasure and recovery {#evidence}

Separate the independent synthetic reference, each role's actual
view and the evidence released to reviewers. The reference does
not supply missing state to the candidate. Keep the comparison
inside the approved isolation boundary. Do not give an operator
the joined view of test identities, recipient flags and outcomes.

| Custodian | Evidence and expiry |
| --- | --- |
| P013 reference lead | Synthetic input definitions and expected laws, stored separately from execution. No real mappings, recovered draws or candidate secrets. |
| Each candidate role | Apply its earlier owner deadlines and [r2 retention](private-threshold-counting.md#suggestion-retention) to memory, traces, queues, replicas and backups. No diagnostic exception. |
| Isolated measurement custodian | Compare transiently before the earliest applicable expiry. Fold approved indicators, counters and failure classes into screened aggregates. Erase raw samples, identifiers, temporary joins and mappings by that same deadline or earlier. Require separate review of [equality tags](#equality). |
| Independent reviewer | Receive manifest references, code versions, screened aggregates, coverage, uncertainty and minimal reproducible synthetic case descriptions. Register access and expiry for all retained material. No raw proof archive, opening, secret, participant history or private transcript. |

If comparison needs information across runs, register sufficient
aggregates that can be updated within each original deadline.
Require P112-017 review of the transient comparison of both
endpoints and any residual bin held between exchanges of one
run. Pin the reader, purpose and earliest expiry of each value.
Erase it on last use or at expiry, whichever comes first.
Leave comparisons that require longer retention unresolved.

For the [fixed-denominator bound](#gaps) fold each observed binary
reading into its arm's sum and observed count in one indivisible
update before erasure. Derive gaps as n minus the observed count
only after accounting for all n starts and verifying at most one
update per run and indicator. Test a crash on either side of the
update. A lost update costs one gap. A committed update with a
lost acknowledgement counts once. If duplicate or partial updates
cannot be ruled out, mark coverage incomplete. Never retain one
reading or a pair identifier to await its mate.

#### Equality across exchanges {#equality}

For example, the same visible envelope can recur at 480 and 600
after the delivery role has erased its first copy. Require
P112-017 review of the proposed separate measurement view,
derived state and clock, and P104 review of the comparison method
and its error. No permission follows from this plan alone.

Within the isolated measurement boundary use a fresh random key
per synthetic run and authorized observer view. Retain only a
keyed tag of the exact visible bytes under comparison. Use the
same key within that view across compared exchanges. Do not mix
the tick or route into the tag. Give a reviewed coalition its
own key. Compare equality patterns across histories, never raw
tags from separate runs. Seed repeated bytes at 480 and 600,
then distinct bytes, and require detection of both patterns.
Distinguish permitted exact replay from unexpected reuse.

Erase raw inputs at each exchange. Destroy tags and keys on
the last required comparison or any earlier individual cutoff,
no later than the exclusive delivery end for delivery inputs.
No export or restoration. Check erasure on every copy. If the
required comparison outlasts authorized retention, use separately
reviewed independent evidence or leave it unresolved. The
instrument cannot extend the delivery role's clock.

Compare instrumentation enabled and disabled on matched calibration
cases. In listed controls seed an observer-visible trace label
and simulate a diagnostic read after expiry with synthetic
markers. Never retain expired data for a control. Require
detection and invalidate contaminated evidence. If the measured
path needs a forbidden observation,
stop. Repeat on a fresh, reviewed run after correction.

#### Local cancellation and restore {#local-delivery}

For R use the [MS06 controls](private-threshold-counting.md#suggestion-tests)
separately from the [whole-group outage](#budgets). Start the
fixture with two pending prompts and the unmodified candidate
with two valid requests and an unforced common decision. Use
the [last-tick calendars](hidden-use-finite-experiment.md#clock).
Test both places in turn. Keep the other request active with
fresh evidence and use reliable transport for the final exchange.
Before retrieval at 1199 restore the batch from before 471.
In a separate run restore both that batch and the case replica
from before 471 and hand over authority. Apply the first three
rows to each restore. Run the last two races separately with
fresh state and both requests initially active.

| Tested place | Required delivery when the other place receives its prompt |
| --- | --- |
| Canceled at 471 after settlement, even if restored copies agree | Cover |
| Same recovery, no cancellation, current authorization proved | Prompt |
| No cancellation, fresh proof unavailable for this place alone | Cover |
| Separate race at 1199 with retrieval proved first | Prompt |
| Separate race with cancellation first or uncertain order | Cover |

On the candidate count a run as informative for this comparison
only when the other authorized endpoint receives its prompt at
the tested exchange. Verify the common decision rule separately.
Compare both endpoints transiently within the approved measurement
boundary at that exchange. Never export a per-run action flag.
Require both prompts in the healthy control or neither. Reject
an implementation that always masks the restored place on action.
A forbidden delivery always fails, even without a prompt at the
other place.

Before preflight specify a fixed total and a positive minimum
of informative runs for each case, tested place and order.
Justify the chance of falling short. Report both informative and
uninformative counts. With complete capture but too few informative
runs the check stays `unresolved` absent a demonstrated violation.
Never extend the sample to reach the minimum or use this subset
to estimate unconditional receipt rates.
Keep only screened aggregates. For group-wide witness loss both
places must receive cover, so use HP06 instead.

**Expiry checks across routes.** Apply the [silence bound](#silent-draws).
Use separate last-tick controls at 1199 for R and 43499 for I.
Erase delivery state by 1200 and 43500 respectively. Attempt
retrieval and replay at the exclusive end and after restore
one tick later. Require local refusal before reading restored
data, with no late exchange, even of cover.
Check screened oversight at 43500 and erasure at 129600, then
restore at 129601. Follow earlier and later independent clocks
under their own rules. A reviewer can replay the synthetic setup
and verify aggregate calculations without reproducing random
bytes. Never extend retention to make an experiment replayable.

### F-08. Acceptance and closure {#acceptance}

Apply each row to the registered scope. Keep independent MS and
HA results and join them by case reference. Inject negative
controls only in isolated, labeled fixtures. Detecting a planted
defect checks the harness. It says nothing about the unmodified
build.

| ID | Required observation and control |
| --- | --- |
| HP01 | Verify roles, isolation and owner findings. Admit the listed MS06 control separately. Detect a seeded rejection and prohibit use of either fixture as candidate evidence. Block a joint trial supported only by single-arm passes. |
| HP02 | Register E and later R on the same build with distinct manifests. Reject transferred clearance, a changed role artifact, index, layout or limit, and a finding for another scope. Stop on revocation. Suspend all dependants on rejection of a shared HI01 finding. |
| HP03 | Compare role and joint traces through restore. Exclude mismatched independent inputs. Detect a choice-induced retry and missing cover. Accept the constant size mapping only with recalculated capacity. Reject demand-dependent lengths. |
| HP04 | Reconcile each [case assignment](#case-split) and its HI01 scope. Preserve authority and single use. Detect substituted evidence, an action-only handoff and selective completion. Never require exact sample frequencies. |
| HP05 | Race transfer against first start in both orders. Charge a failed campaign as attempt 1 and the equivalent rebuild as attempt 2. Verify per-arm gaps, crash recovery, widths, power, interval decisions and the dependence control. A lost structural capture leaves coverage incomplete. A residual capture loss counts against the affected arm. Refuse an error reset. Missing power cannot give a pass. |
| HP06 | Reconcile cost, duration, capacity and receipt rates. An infeasible schedule gives a correctable `blocked`. Preserve correct refusal separately. Under loss of R freshness from 471 check completion before D and zero prompts under the [shared silence limit](#silent-draws). Require healthy receipts. Require two losses only in the positive reference. Missing fold evidence stays incomplete. |
| HP07 | Verify observer isolation, repeated bytes at 480 and 600, erasure of keys, tags and residual bins, diagnostics, cancellation and restore. Detect expired traces, stale delivery and unconditional masking. Require the [other active place](#local-delivery) in local cases. For expiry, replay and restore without it apply the [silence bound](#silent-draws) and check healthy delivery. Too few completions cannot pass. |
| HP08 | Reproduce the report and reconcile all attempts, failures, withdrawals and omissions. Require [HR08](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#assessment) for this package. Refuse substitution of another repeat. Send scoped results to the owners below. |

#### What closes {#closure}

Record integrity (`valid`, `invalid`, `incomplete`) separately
from each claim (`pass`, `reject`, `unresolved`). A missed seed,
contamination or broken pin invalidates the run. Otherwise missing
required cases or coverage outside the registered [gap rule](#gaps)
leave it incomplete. Both prevent a pass. Keep an independently
established counterexample even when the run
cannot otherwise support a conclusion. A run with all controls,
valid pins and complete coverage is `valid`. Record a `pass`
only with sufficient evidence for that claim on a valid run.
Missing information is never a measured zero.

For each claim return the manifest digest, scope and run IDs,
owner, applicable cases and observer, comparison and bound,
numerator and denominator, units, uncertainty, control outcomes,
integrity, disposition, limitations, review date and evidence
references. Include a register of attempted, failed, unrun and
excluded cases with reasons. Keep failed campaigns identifiable
without retaining expired events.

Seal the permitted HP01–HP07 evidence, actual case index and
run IDs as one package. Send it to P104 before finalizing HP08.
Check the manifest, preflight, scope, run IDs and package digest
in HR08. A changed package needs a new assessment. Preserve both
records if the owners disagree and withhold the disputed pass.

An independently confirmed violation may end its variant early.
Preserve a minimal permitted counterexample and identify the
checks it prevents. Continue independent controls. A definitive
preflight rejection can close a nomination through HR08 and HP08
with measurement `not run` and no measured package. Missing
prerequisites keep it pending.

On [revocation or a superseding owner finding](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#stop)
stop affected work immediately. Preserve any spent attempt and
apply the independent reviewer's disposition to existing evidence.
A correctable preflight block, such as a mismatched digest,
prevents execution without closing the nomination.

Close a measured scope after HP01–HP08, independent assessment
and delivery of the report. Complete but inconclusive evidence
can close a campaign as `unresolved`. An unaccounted omission
cannot. Use the same closure register as P104. The P112 protected
execution lead may withdraw a scope explicitly. Record
`withdrawn`, the owner, date, reason, affected checks and
dependent scopes in both returns. Keep the unsupported gate
`unresolved` and preserve any confirmed rejection. Withdrawal
supplies no evidence. Distinguish
it from a proven unreachable check and from revoked permission
to run. Close either tracker only once every required scope has
a reviewed return, a terminal rejection or an acknowledged
withdrawal. Unexplained omissions keep it open. No tracker
closure grants a gate pass.

- Attach separate finite, timing, proof, cost, authority, recovery
  and residual findings to [P112-018](persona-proof-feasibility.md#verdicts)
  by configuration and joint view using the [NP map](hidden-use-counting-experiment.md#action-map).
  Leave voluntary behavior with P013.
- Link the measured and independent returns from P112-027 without
  changing its historical report. Supply [P081-027](../081-horizontal-protocol-primitives.md#private-suggestions)
  with matched inputs and limits. E supplies separation evidence
  only. I and R are one family for reuse.

## Trade-offs

Full cover charges idle users' places too. Joint views and rare
failures make adequate samples expensive. A bounded component
result can still guide research when a complete claim is blocked.
It cannot establish the omitted property.

## Failure modes and mitigations

| Failure | Response |
| --- | --- |
| Calibration shows inadequate resources | Stop, record the shortfall and register a changed candidate separately. |
| A fault suppresses all late receipts | Retain the loss stratum and all scheduled opportunities. Do not sample only successes. |
| A review needs expired evidence | Withhold that finding. Redesign collection prospectively. Never restore an expired observation for review. |

## Open questions

Which prototype can demonstrate private clearance and atomic
execution on the least capable class? Which evidence can be
verified within the original expiry clocks? Can the proposed
sampling plan be supported at the registered load?

## Design decision {#decision}

**2027-01-01.** Freeze P112-029 revision 1 together with
[P104-033 revision 1](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#decision)
on common candidate `186a6c3a`. Requiring the production path
first would make feasibility depend on its own handoff. Use an
isolated prototype with independent preflight and assessment.

**Scope.** Freeze F-01–F-08, including the [shared manifest](#manifest)
for both plans, case assignments, measurement rules, controls,
[HP01–HP08](#acceptance) and [closure](#closure). Each registration
pins the commit containing both decisions as its plan source.
Actual builds, filled manifests, owner findings, runs, open
questions and next actions stay outside the freeze.

**Inputs and compatibility.** Use P112-024 r2 at `26707b58`,
P112-025 r2 at `dcf32821` and P112-027 r1 at `e28ab600` with
their own input pins. Retain `8b502e68` for the specified finite
inputs only. Use `707def72` for candidate obligations in P013,
P015 including P015-017, P035-023, P098 and P113. Pin
[P112-017 H draft 1](persona-privacy-hidden-use.md#next-actions),
[P112-018](persona-proof-feasibility.md#verdicts) and the
[P104 review questions](../104-post-quantum-cryptographic-migration.md#h-review-questions)
at `186a6c3a`. Apply the relevant P112-003 review. The execution
split, size mapping and controls change no upstream decision,
clock, permitted view or expected outcome. The silence bound
governs test coverage. Each measurement view still needs review.

**Revisit rule.** Changing a frozen rule, manifest field, control
or expected result requires a successor revision. Check the impact
on both plans and each upstream decision. Record compatible edits
in dated notes. Suspend affected work if equivalence is uncertain.
Preserve earlier records and pins. Changes to implementation bytes,
scope, views, settings or limits require a new manifest and preflight.
Cite earlier evidence only with explicit equivalence and provenance.

**Consequences.** P112-029 and P104-033 stay `todo`. No further
owner approval is inferred. This decision records no trial
clearance, measurement, gate verdict or service admission.

## Next actions

1. Estimate enumeration cost early in P112-027 with the small
   calendar and a bounded larger case.
   Preserve full coverage or justify equivalence under its rules.
2. Obtain the two independent E references and identify the first
   isolated candidate. Record all unresolved owner decisions.
3. Register and clear each campaign before protected execution.
   Keep the tracker open until the scoped returns are reviewed.
