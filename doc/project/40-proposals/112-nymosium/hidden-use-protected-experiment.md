# P112-029 – Protected trial in the hidden-use profile

Status: **Run plan revision 1 candidate, 2027-01-01. Post-Alpha.**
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

## Proposed plan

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
Use one per build and profile, shared with P104. Keep H and H+hold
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
manifest digest, scope ID and check. P104 binds the accepted set
of findings in its preflight. Replacing a finding requires a fresh
preflight. Changing an input also requires a new manifest.

Use the following fields for revision 1. The reference entries are
fixed. Candidate-specific values and evidence references must be
concrete before preflight. An incomplete nomination is allowed.
No unknown field defaults to an approval, zero cost or zero leakage.

| Field | Required value or binding |
| --- | --- |
| `plan/id` | `hidden-use-protected-experiment.v1`, both plan revisions and exact source commits. Pin the [finite decision](hidden-use-finite-experiment.md#decision) at `e28ab600` and its input compatibility record. |
| `candidate/id` | Source and dependency revisions, build recipe, compiler and flags, artifact digest, runtime configuration, protocol and proof versions, parameters, key roles, lifetimes and archive assumptions. No secret values. |
| `candidate/boundary` | Per-step implementation map, isolation, trust boundaries, shared services, oracle interfaces, resulting exclusions and prior assessments. |
| `scope/id` | Unique ID within this manifest. Bind H or H+hold, enabled routes and original groups, admission policy, audience, clocks, observer and controller layout, device and workload. Give each joint scope a distinct row. |
| `scope/finite` | Reviewed P112-027 run ID, manifest and case index digests, HF01–HF08 dispositions, P013 reference, exact finite property, reviewers and counterexample register. Require `valid` and `pass` for that property in this scope. |
| `scope/owners` | Named roles, independence declarations, pinned prior reviews and required candidate checks by owner. Include P112-017 views and retention, applicable P112-003 findings, P013 workload and limits, P113 effects, P015 authority for new uses and both E reviews where relevant. |
| `scope/trust` | Actual controllers and coalitions, witness independence, allowed failures, later compromise assumptions and rights to inspect every retained item. |
| `cases/index` | Exact applicable MS, HA, HI01, NP and HP/HR cases, inputs, observer projections, controls, fault order, trace labels for the harness only, permitted exclusions and the expected outcome per check. |
| `run/environment` | Device identifiers without personal data, class, processor, memory, OS, isolation, network limits, topology, clock source, resolution, uncertainty and load generators. |
| `run/workload` | The [reference schedules and budgets](#budgets), selected stress cases, counts, cold and warm starts, matched background traffic, repetitions and failures. |
| `run/measurement` | The [paired design](#sampling), observable bins and joint comparisons, sampling unit, family size, uncertainty method, power, tolerances, fixed sample sizes, calibration boundary and stop rules. |
| `run/evidence` | Measurement points, permitted fields and readers, storage and deletion by custodian, independent evidence of correctness, replay method, code and tool revisions and separate destinations for restricted and publishable returns. |

Issue a separate run ID for calibration, each campaign and any
repeat. Bind each to its scope and preflight. Before each start
check the artifact, inputs, current findings and authorization
against those pins. A repeat outside the approved schedule needs
new clearance. Neither a run ID nor a manifest identifier may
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
| Deterministic field, length, order or equality of visible bytes | Check the exact projected relation. A mismatch fails without sampling. Keep repeated bytes recognizable across the whole joint trace. |
| Fresh randomized presentation, protected root or outer cover | Check the structural obligations and independent evidence for hiding. Measure the registered observable features separately. Replacing real bytes by opaque symbols cannot establish hiding. |
| Variation within an unchanged visible window | Measure as residual timing only after excluding induced changes to any observable event. |
| New observable with no justified projection | Stop the affected comparison. Record the event and assess model coverage before resuming. Never discard it as noise. |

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
It can check the delivery rule, never the distribution, secrecy
or atomicity of the preceding decision. An unobserved branch
without independent coverage stays unresolved.

### F-04. Routes and fault controls {#routes}

Follow the [route map](hidden-use-counting-experiment.md#action-map)
and [scope matrix](hidden-use-finite-experiment.md#cases).
Keep eleven nonempty combinations and one disabled control per
profile in the coverage index. Mark the scope of each campaign.
Start with H and repeat independently for H+hold. Exercise each
constituent route alone before the combination. An unmeasured
required row stays open unless a terminal rejection covers it.
Use the same covered exchanges on both sides. A single-arm pass
cannot justify a joint trial.

| Route | Mandatory comparison in its cleared scope |
| --- | --- |
| E, independent release | Start with [ADC-014](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release). Require [P015-017](../015-nym-certificates-and-renewal-baseline.md#h-release-authority) and [P035-023](../035-agora-topic-addressed-record-relay.md#h-release-review) returns for the concrete build as well as the earlier model reviews. No count, draw or contribution command. |
| I, invitation | MS01 and MS03–MS07, HA01–HA03 and HA06–HA08. Use the fixed audience even with no originals. No request probes. |
| R, reminder | MS01–MS07, HA01–HA02, HA04 and HA06–HA08. One common group decision, every place covered even without requests. |
| Joint | Exercise the union, with shared and separate controllers. For two suggestion groups compare W1/W2 and W2/Z in both orders. Include common effects, forbidden overlap and the joint view after handover. |

For E exercise HA05 and the release portions of HA06 and HA08.
Keep the [two-reader fixture](hidden-use-finite-experiment.md#clock).
At 453 exercise both withdrawal orders and missing order. Change
the evidence revision after proposal. Check default confirmation
and advance authorization independently. A lost receipt allows
only the same committed bytes at 500. A later delivery failure
cannot recreate the release opportunity.

Run [HI01](hidden-use-counting-experiment.md#action-issuer) once
per pinned issuance configuration and cite it from each exposed
route. Include both insertion rounds, actual proof distributions,
renewal, idle traffic and restore. Test the applicable commands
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
   explicit boundaries, overflow and missing events. A missing
   observation due to instrumentation is a coverage gap. A protocol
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

Register which comparisons support each reported claim, including
any repeats or combinations used for that claim. Splitting them
across campaigns does not reset the error allowance. A pass for
selected indicators is limited to those indicators. It cannot
establish equality of the complete distributions.

**Reference calculation.** For a fixed family of m paired binary
comparisons on independent units, let X be the left indicator
minus the right indicator. For n pairs take the mean difference
and use the simultaneous half-width

`w(a,m,n) = sqrt(2 ln(2m/a) / n)`.

This conservative bound follows since X lies in [−1,1]. The
second derivative of its log moment generating function is a
variance on this interval, at most one. Integrating twice for
the centered variable bounds its log moment generating function
by the squared argument divided by two. Independence, the two
tails and a union over m give error at most a. No independence
across the m comparisons is required. Bound the absolute
difference by the interval from `max(0, abs(mean) − w)` to
`min(1, abs(mean) + w)`.

For tolerance t and design difference at most g < t, choose n
so `w(a,m,n) + w(b,m,n) ≤ t − g` for family power at least
`1 − b` under those assumptions. For the arithmetic control
m = 1000, a = 0.05, b = 0.10, g = 0 and t = 0.02 require
204943 pairs per comparison. A pair may support several views.
At 204942 pairs the registered inequality still fails.
Do not apply this fixed-denominator calculation to selected
subsets of replies. Register a justified simultaneous method
for those subsets, including the probability of too few replies.
For example, a comparison conditional on an authorized prompt
cannot count covered replies toward its required prompt count.
Report feasibility and total units before launch. A smaller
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
required resource before preflight. Denote an unavailable limit
explicitly. It blocks clearance for the affected test. The
following fixtures fix the workloads and deadlines. They do
not invent hardware budgets for a candidate yet to be named.

| Workload | Required accounting |
| --- | --- |
| Least capable supported device and each claimed class | Report proof generation and verification time, bytes on wire including framing and padding, peak memory, storage, CPU, throughput and waiting per role and combined path. Include cold start, renewal, idle, nominal, saturated and recovery runs. |
| [Q and grant checks](persona-proof-feasibility.md#proof-review) where issued | Account separately for qualification, status propagation, local rechecks, grant hit, missed rounds, preparation and residual time. Compare all 300 start phases with aligned starts. No clock extension. |
| [Reference clock](hidden-use-finite-experiment.md#clock) | Preserve the zero-error comparison. Independently bound real uncertainty and reserve settlement time. With D = 470 and r = 2, 467 is last under zero error. Block 468. Test all ten private assignments and the full covered calendar. |
| Group load | Exercise C = 10 duties and 16 places as different limits. Include two groups of eight on shared and split channels, empty and full, refusal at 17 places and the isolated eleventh duty. Include command cover, response, witness, settlement and cleanup traffic. |
| Delivery | Compare actual sizes and visible classes with the symbolic 256-byte root and 1024-byte envelope. Count 5400 scheduled R roots from −4200 through 1199 per group, even idle. Include the fixed batches and lost acknowledgements. Explain every size change under F-03 before relying on model evidence. |
| Service loss | Keep the [finite workloads](hidden-use-finite-experiment.md#utility). Report observable completion, retry and timely receipt under each single operator outage and the post-D witness outage. Keep the outcome split and lost-prompt totals in the synthetic reference only. |

**Loss after D.** In [HA08](hidden-use-counting-experiment.md#action-utility)
the reference starts with two pending prompts. Withhold freshness
from 471 through expiry. Expect one completion, only cover and
two lost prompts. In the protected campaign compare the same
outage with a healthy run on matched inputs, each with a fresh
draw. Check the completion evidence, unchanged batch schedule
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
| Isolated measurement custodian | Compare transiently before the earliest applicable expiry. Fold approved indicators, counters and failure classes into screened aggregates. Erase raw samples, identifiers, temporary joins and mappings by that same deadline or earlier. |
| Independent reviewer | Receive manifest references, code versions, screened aggregates, coverage, uncertainty and minimal reproducible synthetic case descriptions. Register access and expiry for all retained material. No raw proof archive, opening, secret, participant history or private transcript. |

If comparison needs information across runs, register sufficient
aggregates that can be updated within each original deadline.
For the fixed-denominator bound, separate indicator sums and
verified coverage of both arms suffice. Do not retain the first
trace while waiting for the second. An unavailable lawful
comparison stays unresolved.

Compare instrumentation enabled and disabled on matched calibration
cases. Seed an observer-visible trace label and an extra diagnostic
read after expiry. Require detection and invalidate contaminated
evidence. If the measured path needs a forbidden observation,
stop. Repeat on a fresh, reviewed run after correction.

For R use the [MS06 controls](private-threshold-counting.md#suggestion-tests)
separately from the whole-group outage. Use two pending prompts
in the delivery-only fixture. Cancel one place at 471 after
settlement. At 1199 restore the older batch alone, then
in a fresh run restore both stale copies and hand over authority.
Require cover at that place and preserve the other place with
fresh evidence. Separately race retrieval and cancellation at
1199. Only retrieval proved first permits a real prompt. Mask
uncertain order. Erase by 1200 and block at 1201.
Check I at 43499, 43500 and 43501.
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
| HP01 | Show the nominated boundary, independent roles and applicable reviews. Block an oracle presented as measured clearance and a joint request supported only by single-arm passes. |
| HP02 | Resolve every manifest pin and the exact preflight. Change the binary, case index, controller layout or campaign limits under the same ID. Prevent execution. Repeat with an owner finding for another scope. |
| HP03 | Compare the permitted role and joint traces through restore. Detect a private-choice retry and a missing covered exchange at the first differing prefix. Exclude mismatched independent acts before scoring. |
| HP04 | Reproduce each applicable [route obligation](#routes) and HI01. Preserve both terminal branches, single use and authority. Detect substituted release evidence, an action-only handoff and a fault that selects completion by branch. |
| HP05 | Verify the sample plan, full family, denominators, interval decisions and dependence control. Detect the seeded correlation even when each marginal passes. Missing power cannot give a pass. |
| HP06 | Reconcile measured costs, ceilings, load and receipt rates. Reject a demonstrated hard excess. Preserve correct refusal separately. Under loss of R witness freshness from 471 check completion and zero prompts. Detect the same zero receipts under committed silence. Require two lost prompts only in the positive reference control. |
| HP07 | Verify observer isolation, the instrumentation controls, cancellation order, erasure and first restore at every applicable cutoff. Detect an expired trace and prevent a stale delivery. |
| HP08 | Reproduce the report from its pins and permitted aggregates. Account for all failures, omissions and exclusions. Require [P104's independent return](../104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#assessment) for this evidence package. Refuse an assessment from a different repeat on the same manifest. Send each scoped result to the owners below. |

#### What closes {#closure}

Record integrity (`valid`, `invalid`, `incomplete`) separately
from each claim (`pass`, `reject`, `unresolved`). A missed seed,
contamination or broken pin invalidates the run. Otherwise missing
required cases or coverage leave it incomplete. Both prevent a pass. Keep
an independently established counterexample even when the run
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

Close a measured scope after HP01–HP08, independent assessment
and delivery of the report. Complete but inconclusive evidence
can close a campaign as `unresolved`. An unaccounted omission
cannot. Close the tracker only with a reviewed register covering
the declared program, including exclusions and terminal rejections.
Keep outstanding required scopes open. No tracker closure grants
a gate pass.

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

## Proposed design decision {#decision}

**2027-01-01. Candidate for review.** Requiring the eventual
production path first would make feasibility depend on its own
handoff. Use an isolated candidate and a single immutable manifest
with separate reviews instead. Start from the P112-027 decision
at `e28ab600`. The proposed scope is F-01–F-08, the shared
manifest contract and HP01–HP08. Actual candidates, measurements,
owner approvals and next actions remain outside it.

Changing a plan rule or expected result after freeze needs a
successor revision. Date compatible clarifications. Reassess
changed inputs against both upstream decisions. Any change to
candidate bytes, scope, views, settings or limits needs a fresh
manifest and preflight. Preserve earlier records and identify
the affected comparisons. A new review may cite unchanged
evidence only with explicit equivalence and provenance.

## Next actions

1. Review the two plans together. Estimate enumeration cost early
   in P112-027 with the small calendar and a bounded larger case.
   Preserve full coverage or justify equivalence under its rules.
2. Obtain the two independent E references and identify the first
   isolated candidate. Record all unresolved owner decisions.
3. Register and clear each campaign before protected execution.
   Keep the tracker open until the scoped returns are reviewed.
