# P104-033 – Independent review of a hidden-use candidate

Status: **Review plan revision 1 frozen for design on 2027-01-01. Post-Alpha.**
[Tracker](../104-post-quantum-cryptographic-migration.md#p104-033)
status `todo`. No preflight or assessment issued.

Based on the [P112-027 decision](../112-nymosium/hidden-use-finite-experiment.md#decision)
at `e28ab600`, [P104's review questions](../104-post-quantum-cryptographic-migration.md#h-review-questions)
and the [P112-029 trial plan](../112-nymosium/hidden-use-protected-experiment.md).

## Executive summary

Before a protected run, P104 decides whether a particular build
may be exercised on the proposed synthetic cases. After the run,
P104 decides what its evidence establishes. Both returns cite
the same [candidate manifest](../112-nymosium/hidden-use-protected-experiment.md#manifest).
Neither approves a production suite, publication or participant study.

For example, the reviewers can clear a test of delivery under
loss of witness freshness. The preflight must establish that a
failed test cannot reach real recipients. Later, the reviewers
can check for an unchanged batch schedule and no real prompts.
Those observations alone cannot tell them how many prompts
would have arrived with a healthy witness.

## Context and problem

In the [finite plan](../112-nymosium/hidden-use-finite-experiment.md#views)
a fresh presentation is an opaque symbol. In a real trial the
issuer sees bytes, sizes, failures and order. The comparison
must preserve the role's legitimate knowledge while checking
whether the implementation adds a link. A favorable timing
sample cannot establish correctness of the underlying proof.

## Review protocol

### One record, independent returns {#record}

P112 owns nomination and the manifest bytes. P104 names a reviewer
independent of the candidate builders and both run leads. Record
responsibility, prior contributions and conflicts. A contributor
cannot attest their own work. Check [HF01](../112-nymosium/hidden-use-finite-experiment.md#acceptance)
independence separately. An author of a history rule or reduction
cannot supply its independent privacy confirmation. Missing
independent coverage leaves the affected claim unresolved.

P104 reads the immutable inputs directly, verifies their digests
and independently derives the applicable checks. Use the same
case identifiers and authority references. Do not copy the P112
verdict as the reviewer conclusion. P104 keeps no editable copy.
Register a later scope of the same build in a new shared manifest.
Each preflight covers only its original manifest and scopes.

| Return field | Required contents |
| --- | --- |
| `review/id` | Unique ID, review plan revision and source commit, stage, date, reviewer, independence record and authenticated decision. |
| `review/subject` | Manifest digest, scope ID, role and device artifacts, profile, finite run and property, HI01 scope if applicable and separate control IDs. Bind owner findings by digest. For assessment include preflight ID, attempt index, calibration and measured run IDs and HP01–HP07 package digest where applicable. |
| `review/checks` | HR row, applicable HP, MS, HA, HI01 and NP cases, claims, assumptions, allowed observers, required evidence and its owner. Explain exclusions with reachability evidence. |
| `review/evidence` | Immutable references to permitted reports, independent analysis, contrary observations and control results. Record limits, missing returns and expiry. No raw proofs or new diagnostic archive. |
| `review/decision` | Per-scope preflight or per-claim assessment, reason, first counterexample or uncertainty, blocked dependants, next owner, conditions of reuse and any superseded decision. |

Verify prior inputs inside the manifest by content digest. Collect
the required authenticated owner findings separately against that
sealed manifest and scope. Check the complete set before clearance.
Keep both P104 decisions outside the manifest. A change to the
required findings [suspends dependent work](#stop) and requires
a fresh preflight. Changing an input also requires a new manifest.
Never replace an earlier return in place.

### Before protected execution {#preflight}

Apply the following distinction to every [P104 question](../104-post-quantum-cryptographic-migration.md#h-review-questions).
Pin the classification before granting access to the trial.

| Required before clearance | What may await the run |
| --- | --- |
| Identity and integrity of the isolated build, actual roles, trust boundary, synthetic principals, storage, clock model and permitted instrumentation | Observed conformance to those limits, measured overhead and behavior on restore |
| A reviewed `valid` P112-027 run with `pass` for the precise finite property, independent reference and scope, including each joint claim | Correspondence of actual observations, residual timing and measured device cost |
| Reviewed authority, retention and exclusions for every exercised operation, with confinement independent of the property being tested | Whether the candidate actually preserves the expected permission, ordering, cancellation, delivery and erasure results |
| Pinned protocols, parameters, assumptions, prior evidence and an independent way to check each claim without disclosing protected inputs | Build-specific evidence and independent interpretation of remaining uncertainties |
| Registered controls, fixed structural runs, informative minima, shared silence limit, healthy comparisons, physical capacity, elapsed-time feasibility, residual sampling plan, attempt register, per-arm gap limits, coverage index, stop and deletion rules | Trial outcomes, actual coverage, measured receipt rates and simultaneous intervals |

Require P112-017 views and retention, applicable P112-003
evidence, P013 and P113 inputs and P015 authority for new uses.
For E verify the independent [P015-017](../015-nym-certificates-and-renewal-baseline.md#h-release-authority)
and [P035-023](../035-agora-topic-addressed-record-relay.md#h-release-review)
returns on both the reference and the nominated path.
Verify component exclusions. An inaccessible real check cannot
be deemed complete because an oracle gave the right answer.

**Controls.** Verify the [control index](../112-nymosium/hidden-use-protected-experiment.md#controls)
separately. Issue a decision per control ID bound to its digest,
parent scope, permitted oracle, isolation and expected disposition.
The parent still needs a reviewed finite pass. A planted failure
requires an expected rejection and detection. Requiring a finite
pass from that variant would defeat the control. Its clearance
permits only the isolated test. A required uncleared control
holds the dependent campaign. No control can replace a measured
candidate path.

| Decision | Consequence |
| --- | --- |
| `cleared-for-trial` | All prerequisites established, remaining questions explicitly assigned to measurement or excluded from the claim. Permit only the specified synthetic campaign and calibration or the separately named auxiliary control. |
| `blocked` | Demonstrated contradiction, prohibited view, unsafe collection, standing rejection or mismatched candidate. Identify the affected claim and prevent execution. |
| `unresolved` | Required evidence, authority, independent reviewer, assumptions or coverage missing. Withhold execution and name the next check. |

A proven blocker prevails over missing evidence. Preserve both.
Require `accepted` owner findings. A rejected finding blocks its
scope as `blocked`. An unresolved finding withholds execution
as `unresolved`.
Distinguish a correctable block from a proven terminal violation.
For example, a mismatched digest or an infeasible schedule gives
a correctable `blocked`. Verify the correction in a fresh preflight
before running. Neither defect alone closes a nomination.
Do not require the pending measurements, HP08 or a P112-018 gate
pass for preflight. Do not carry clearance from H to H+hold, from
one owner layout to another or from separate routes to a combination.

#### Suspension and revocation {#stop}

A change to a required owner finding immediately suspends every
dependent launch and active run. Include combinations and later
registrations relying on a shared HI01 scope. Apply the stop
procedure below without waiting for formal revocation. A
`rejected` finding gives `blocked` and an inconclusive one gives
`unresolved` absent a stronger blocker. Launch queued work only
with current accepted findings and fresh clearance. A campaign
that already started requires a new attempt.

P104 may revoke clearance by authenticated record naming the
preflight, scope, effective order, reason and affected evidence.
Check current authority before each start and enforce a stop
during execution. Unknown authority suspends work. On revocation
fence dependent launches and writes, stop collection and isolate
queued work. Allow only safe shutdown, necessary settlement and
on-time erasure. Never reopen a spent decision. Record the last
confirmed authorized boundary and keep every spent attempt debit.

Exclude later or ambiguously ordered observations from evidence.
Assess the earlier data for contamination. An interrupted sample
cannot earn a pass by truncation. Preserve established failures.
Require fresh clearance and a new attempt after a measured start.
Only a [certified unused reservation](#reservation) can transfer.
Revocation alone neither withdraws a scope nor proves rejection.

#### Unused attempt reservation {#reservation}

For a correction before measurement verify the same claim,
retirement of the old registration and a complete launch record
covering every worker. P104 may then certify that neither a
structural nor a residual run started. Bind both manifest digests,
claim, index and evidence to one exclusive transfer in the
[claim register](../112-nymosium/hidden-use-protected-experiment.md#attempts).
Check both orders of retirement and first measured start against
the same reservation. A queued worker cannot start under a retired
registration. A start first, an unaccounted worker or uncertain
order spends the attempt. Never transfer clearance or charge
two measured campaigns to one reservation.

### Independent evidence obligations {#obligations}

1. **Trust and scope.** Compare actual control with the
   [declared coalitions](../112-nymosium/hidden-use-finite-experiment.md#views).
   Include shared administration, witnesses, replicas, backups and
   monitoring. Pin the active capabilities, simultaneous faults,
   archive access and later compromise assumptions. Test each of
   three separately controlled computing parties faulty alone for
   suggestions. Require correct completion or safe interruption.
   Do not assume service remains available.
2. **Authenticity and privacy.** Apply [P104's persona review](../104-post-quantum-cryptographic-migration.md#persona-review)
   to the mechanisms actually used. Identify proof statements,
   versions, parameters, key owners, rotation and erasure. Assess
   post-quantum authenticity and soundness separately from lasting
   privacy of archived traffic. State the basis, dependencies,
   lifetime and unsupported claims for each. Check HI01 with real
   presentations, common redemption head, two insertion rounds,
   renewals and restored replicas. Distinguish pre-existing
   knowledge from added links. A successful verification does
   not establish unlinkability.
3. **Common action.** For I and R require independent evidence
   of the authorized law and atomic order. Review the binding of
   the plan before demand, scheduling independence, absence of
   preview, single-use reservation, bias and selective interruption.
   Require protected evidence for action and silence. Missing
   common coverage prevents a draw. Test ambiguous local order,
   withdrawal, I2, I3, correction and clearance at the required
   cut. A hold cannot supply authority or revive a spent right.
   Review replay and recovery without preserving the draw.
4. **Delivery and post-settlement state.** Check actual envelope
   and acknowledgement traffic when idle, full, interrupted and
   canceled. For R compare the witness at 471 with inactivity,
   including handover. At 1199 two stale copies cannot replace
   independent freshness. Check cover, late refusal and erasure
   on all copies against [the original clocks](../112-nymosium/private-threshold-counting.md#suggestion-retention).
   For [local MS06 cases](../112-nymosium/hidden-use-protected-experiment.md#local-delivery)
   verify fixed totals and positive minima per case, place and order.
   Count a candidate run as informative only when the other active
   place received its authorized prompt. For each restore verify
   both places in turn with cancellation, without it and with only
   local proof missing. Require delivery to both active places on
   action with current proof and reliable transport. Preserve
   violations even from uninformative runs. Assess group-wide
   witness loss separately with cover at both places. For that
   outage and for expiry, replay and restore without an active
   comparison place, recalculate the [silence bound](../112-nymosium/hidden-use-protected-experiment.md#silent-draws)
   per case and branch. Verify the total allocation across attempts,
   independent decisions, completed run counts and timely receipts
   in matched healthy runs. Check the law independently under HR04.
   A retry adds no draw. No exchange is allowed at or after expiry.
   Include the observations of each recipient and of combined
   controllers. Verify P112-017 coverage and erasure for the
   transient endpoint comparison and residual bins retained
   between exchanges. Verify the reconciler's protected completion check
   before D even when oversight is suppressed. A missing fold
   leaves coverage incomplete. Separate settlement from delivery.
   Review [the loss comparison](../112-nymosium/hidden-use-protected-experiment.md#budgets)
   without learning the hidden outcome. Check both branch controls
   in the reference. A delivery-only fixture with known starting
   state cannot supply end-to-end evidence.
5. **Independent release.** Require evidence of the prior schedule,
   exact issued bulletin, authority, ordered intent and offline
   verification at both readers. Compare approval of terms with
   the executor's later binding of the evidence revision. Reject
   private selection even with an authentic issuer. Check that
   there is no reachable counting or sampling path. Require no MS
   result, contribution permission or draw evidence for E alone.
6. **Costs and measurement.** Recalculate [resource and time margins](../112-nymosium/hidden-use-protected-experiment.md#budgets)
   on the least capable supported class and at the declared load.
   Verify the family of comparisons, dependence assumptions,
   denominators, power and simultaneous intervals independently.
   Reconcile all attempts, including failed and invalid ones, with
   the [claim register](../112-nymosium/hidden-use-protected-experiment.md#attempts).
   Require complete capture for the fixed structural cases. For
   the residual sample check structure wherever observed. Audit
   [per-arm bounds](../112-nymosium/hidden-use-protected-experiment.md#gaps)
   from the two sums and two missing counts at fixed n. Include
   capture losses and harness crashes without discarding the
   opposite reading. Check the [aggregate updates](../112-nymosium/hidden-use-protected-experiment.md#evidence)
   against all starts, including a lost acknowledgement. Require
   `0 ≤ S ≤ n − k` in each arm. Check the power margin separately.
   Verify that resource limits cover actual sizes, parallel isolation,
   longest clock and total elapsed time before clearance.
   Include failed runs, joint observations and measurement effects.
   Distinguish excess, insufficient evidence and expected losses.

Use the [route and gate assignments](../112-nymosium/hidden-use-counting-experiment.md#action-map)
and [case split](../112-nymosium/hidden-use-protected-experiment.md#case-split).
Require a distinct HI01 scope only where H issuance is reachable,
once per configuration across affected routes. Reuse an r1 obligation
only for a mechanism still exercised in r2. Never execute the
rejected exact-result paths.

### After measurement {#assessment}

P104 assesses the sealed HP01–HP07 package without waiting for HP08.
Verify its digest, scope and run IDs against the submission. A
replacement or a different repeat needs its own assessment even
when the manifest is unchanged.
Check the exact binary and configuration, calibration boundary,
attempt index, independent reference, observed prefix comparisons,
uncertainty calculations and all exceptions. Verify that erasure
removed transient evidence on time. An independent return can
cite a contemporaneous check made inside the authorized boundary.
It cannot require expired transcripts to be reconstructed.

| Claim result | Required basis |
| --- | --- |
| `pass` | Complete, independently reviewed applicable evidence for the stated property, with all controls and bounds satisfied. |
| `reject` | A demonstrated violation or hard excess. Preserve the smallest permitted counterexample and identify exposed scopes. |
| `unresolved` | No demonstrated violation, but evidence is incomplete, invalid, insufficient, outside the assessed boundary or inconclusive. Record the missing check. |

Report correspondence, authority, proof soundness, archived
privacy, fault behavior, residual timing, resource costs and
expiry separately. Never average across properties. A seeded
defect is a test of detection. A missed seed invalidates affected
evidence. Preserve any independently established violation even
when other results are unusable. If a disagreement with P112
cannot be resolved from authorized evidence, retain both records
and withhold the disputed pass.

### Acceptance and closure {#acceptance}

| ID | Independent check | Required control and disposition |
| --- | --- | --- |
| HR01 | HP01–HP02. Verify independence, manifest, scope, isolation and each control. | Refuse self-review. Missing findings or a joint result with only single-arm passes give `unresolved`. A substituted artifact or finding gives a correctable `blocked`. Clear only the named scope and separately listed controls. Detect attempted transfer from E to R. |
| HR02 | HP01, HP03–HP04. Check owner decisions, component boundaries, case assignments and projections. | A synthetic clearance cannot prove actual enforcement. Reopen finite comparison for a choice-induced retry. Reject a cover-only length difference. Verify constant remapping and capacity separately. |
| HR03 | HP03–HP04, HP07. Review HI01 scope, proof and equality checks, key lifetimes and archives. | Detect a stable label and a disclosed insertion round separately. Require reviewed tag isolation and erasure. Never rely on expired inputs. With authenticity established and lasting privacy unknown, keep privacy `unresolved`. |
| HR04 | HP04. Verify both terminals, final inputs, faults and commitment. | Reject action-only proof, selective completion or a recovered second opportunity. Distinguish an independent interruption that safely consumes the slot. Reject a demand for exactly seven observed actions in ten random trials. |
| HR05 | HP04, HP06–HP07. Review delivery, independent witnesses, restore and erasure. | Confirm completion before D without the sparse report. Require cover on missing freshness and detect masking on healthy restore. Verify the [silence limit](../112-nymosium/hidden-use-protected-experiment.md#silent-draws), including failure at one fewer run in each example. Absent a violation, insufficient informative local runs, completions or healthy receipts give `unresolved`. Reject inferred loss counts from cover, retained expired cancellations and roots refreshed only on change. |
| HR06 | HP04, HP07. Verify the independent E path and two readers. | No automatic release on a private trigger. Reject replaced evidence, a receipt used as authority or a changed retry. At 453 require both ordered outcomes and deferral when the order is unknown. |
| HR07 | HP05–HP07. Recompute bounds, budgets, receipt rates and diagnostic effects. | Verify exclusive transfer, attempts 1 and 2, the 261/262 boundary per arm, crash recovery and joint residual control. Detect a reset after a failed campaign. An infeasible schedule gives a correctable `blocked`. Distinguish interval overlap from hard excess. Exclude calibration. A lost structural capture leaves coverage incomplete. Apply the gap rule only to residual readings. |
| HR08 | Reconcile HP01–HP07 with all returns, exclusions and lifetimes. | Supply the assessment before HP08 closes. Detect substitution of a repeat. Stop on revocation or a changed finding, including all users of a rejected HI01 scope. Keep a definitive preflight rejection with measurement `not run`. Give no positive return for withdrawal or missing measurement. |

For each HR row record the preflight checks and the evidence
still owed. After measurement dispose of every applicable claim.
Mark a check `not applicable` only with proven absence of its path.
Give an unrun check its cause and affected scope. Missing required
coverage keeps the review open unless the scope is explicitly
withdrawn. A confirmed terminal rejection
can close that variant with justified skips. Complete evidence
can still yield an inconclusive assessment. If preflight itself
proves rejection, issue HR08 with that basis and no fabricated
post-run verdict. Missing prerequisites alone cannot close a row.

Send both returns to [P112-018](../112-nymosium/persona-proof-feasibility.md#verdicts)
and P112-029. Link them from P112-027 and supply [P081-027](../081-horizontal-protocol-primitives.md#private-suggestions)
with the relevant limits. P104 owns the G5 assessment. The other
gate owners retain their decisions. P104-033 stays outside
P104-011. Apply the [shared closure register](../112-nymosium/hidden-use-protected-experiment.md#closure).
Close only after a reviewed handoff, terminal rejection or explicit
`withdrawn` record for every required scope. Acknowledge the
withdrawal by the P112 protected execution lead, its reason,
date and dependants. Keep unsupported gates `unresolved`
and preserve confirmed violations. No implicit
withdrawal from missing evidence or revoked clearance.

## Trade-offs

An independent reviewer costs time and may withhold a result
after an expensive trial. Early refusal of an unsupported scope
saves that cost. Limited retention makes the design of independent
checks before the run essential.

## Failure modes and mitigations

| Failure | Response |
| --- | --- |
| The nomination changes after preflight | Suspend the affected scope. Require a new manifest and preflight. Preserve the earlier result. |
| A claimed property depends on an unmeasured oracle | Restrict the return to demonstrated components. Record the missing end-to-end evidence. |
| An instrument adds an observer or a private label | Stop the contaminated comparison. Require fresh evidence from a reviewed collection design. |

## Open questions

Which claims can be checked independently within each original
deadline? Which candidate assumptions still need evidence beyond
the synthetic trial? Record both answers before relying on a
candidate-specific assessment.

## Design decision {#decision}

**2027-01-01.** Freeze P104-033 revision 1 together with
[P112-029 revision 1](../112-nymosium/hidden-use-protected-experiment.md#decision)
on common candidate `186a6c3a`. A single retrospective opinion
would leave the collection boundary unchecked. Require independent
preflight and assessment on the same sealed registration.

**Scope.** Freeze the review protocol, including the [return fields](#record),
[shared manifest](../112-nymosium/hidden-use-protected-experiment.md#manifest),
control admission, suspension, revocation, evidence obligations,
decision rules, [HR01–HR08 and closure](#acceptance). Use the
commit containing both decisions as the plan source. Actual
builds, filled manifests, owner findings, runs, open questions
and next actions stay outside the freeze.

**Inputs and compatibility.** Use P112-024 r2 at `26707b58`,
P112-025 r2 at `dcf32821` and P112-027 r1 at `e28ab600` with
their own inputs. Retain `8b502e68` for the specified finite
inputs only. Use `707def72` for candidate obligations in P013,
P015 including P015-017, P035-023, P098 and P113. Pin
[P112-017 H draft 1](../112-nymosium/persona-privacy-hidden-use.md#next-actions),
[P112-018](../112-nymosium/persona-proof-feasibility.md#verdicts) and the
[P104 review questions](../104-post-quantum-cryptographic-migration.md#h-review-questions)
at `186a6c3a`. Apply the relevant P112-003 review. The evidence
split, silence bound and separate control admission change no
upstream expectation, permitted view or retention limit.

**Revisit rule.** Changing a frozen rule, field, control or
expected result requires a successor revision. Check both plans
and each upstream decision. Record compatible edits in dated
notes. Suspend affected work if equivalence is uncertain. Preserve
prior returns with their original pins, scope and assumptions.
Apply the P112-029 registration rule to changed candidates.

**Consequences.** P104-033 and P112-029 stay `todo`. No further
owner approval is inferred. This decision records no trial
clearance, measurement, gate verdict or service admission.

## Next actions

1. Register an independent reviewer and evidence custodian with
   the P112, P013 and privacy owners.
2. On nomination verify scope and prerequisites before any
   protected calibration. Return missing items to their owners.
3. Review the measured package, record every exception and
   deliver scoped findings before P112 closes the campaign.
