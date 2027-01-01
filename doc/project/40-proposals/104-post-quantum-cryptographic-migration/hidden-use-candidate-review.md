# P104-033 – Independent review of a hidden-use candidate

Status: **Review plan revision 1 candidate, 2027-01-01. Post-Alpha.**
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

## Proposed review protocol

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
verdict as the reviewer conclusion. No second manifest or amendment
to a sealed campaign is permitted.

| Return field | Required contents |
| --- | --- |
| `review/id` | Unique ID, review plan revision and source commit, stage, date, reviewer, independence record and authenticated decision. |
| `review/subject` | Exact manifest digest and scope ID, candidate artifact digest, finite run and property, role layout and protocol profile. Bind the owner findings by digest. In the assessment bind the preflight ID, calibration and measured run IDs and the digest of the HP01–HP07 evidence package where applicable. |
| `review/checks` | HR row, applicable HP, MS, HA, HI01 and NP cases, claims, assumptions, allowed observers, required evidence and its owner. Explain exclusions with reachability evidence. |
| `review/evidence` | Immutable references to permitted reports, independent analysis, contrary observations and control results. Record limits, missing returns and expiry. No raw proofs or new diagnostic archive. |
| `review/decision` | Per-scope preflight or per-claim assessment, reason, first counterexample or uncertainty, blocked dependants, next owner, conditions of reuse and any superseded decision. |

Verify prior inputs inside the manifest by content digest. Collect
the required authenticated owner findings separately against that
sealed manifest and scope. Check the complete set before clearance.
Keep both P104 decisions outside the manifest. A new or superseding
finding requires a fresh preflight. Changing an input also requires
a new manifest. Never replace an earlier return in place.

### Before protected execution {#preflight}

Apply the following distinction to every [P104 question](../104-post-quantum-cryptographic-migration.md#h-review-questions).
Pin the classification before granting access to the trial.

| Required before clearance | What may await the run |
| --- | --- |
| Identity and integrity of the isolated build, actual roles, trust boundary, synthetic principals, storage, clock model and permitted instrumentation | Observed conformance to those limits, measured overhead and behavior on restore |
| A reviewed `valid` P112-027 run with `pass` for the precise finite property, independent reference and scope, including each joint claim | Correspondence of actual observations, residual timing and measured device cost |
| Reviewed authority, retention and exclusions for every exercised operation, with confinement independent of the property being tested | Whether the candidate actually preserves the expected permission, ordering, cancellation, delivery and erasure results |
| Pinned protocols, parameters, assumptions, prior evidence and an independent way to check each claim without disclosing protected inputs | Build-specific evidence and independent interpretation of remaining uncertainties |
| Registered controls, resource limits, sampling plan, coverage index, stop and deletion rules | Trial outcomes, actual coverage, measured losses and simultaneous intervals |

Require P112-017 views and retention, applicable P112-003
evidence, P013 and P113 inputs and P015 authority for new uses.
For E verify the independent [P015-017](../015-nym-certificates-and-renewal-baseline.md#h-release-authority)
and [P035-023](../035-agora-topic-addressed-record-relay.md#h-release-review)
returns on both the reference and the nominated path.
Verify component exclusions. An inaccessible real check cannot
be deemed complete because an oracle gave the right answer.

| Decision | Consequence |
| --- | --- |
| `cleared-for-trial` | All prerequisites established, remaining questions explicitly assigned to measurement or excluded from the claim. Permit only the listed synthetic calibration and campaign. |
| `blocked` | Demonstrated contradiction, prohibited view, unsafe collection, standing rejection or mismatched candidate. Identify the affected claim and prevent execution. |
| `unresolved` | Required evidence, authority, independent reviewer, assumptions or coverage missing. Withhold execution and name the next check. |

A proven blocker prevails over missing evidence. Preserve both.
Do not require the pending measurements, HP08 or a P112-018 gate
pass for preflight. Do not carry clearance from H to H+hold, from
one owner layout to another or from separate routes to a combination.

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
   Include the observations of each recipient and of combined
   controllers. Separate a settled decision from actual delivery.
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
   Include all campaigns supporting one claim in its error budget.
   Include failed runs, joint observations and measurement effects.
   Distinguish excess, insufficient evidence and expected losses.

Use the [route and gate assignments](../112-nymosium/hidden-use-counting-experiment.md#action-map).
Require HI01 only where H issuance is reachable, once per
configuration across all affected routes. Reuse an r1 obligation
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
| HR01 | HP01–HP02. Verify roles, plan pins, manifest bytes, isolation and preflight scope. | Refuse self-review. A missing owner finding or an unresolved joint finite result with two passing arms leaves preflight `unresolved`. A substituted build, case index or finding from another scope is `blocked`. With every prerequisite satisfied, clear only the registered scope. |
| HR02 | HP01, HP03–HP04. Verify the owner decisions, component boundaries and complete observer projections. | A substituted clearance oracle cannot support a real enforcement claim. A new private-choice retry requires the finite comparison to be reopened for the affected scope. |
| HR03 | HP03–HP04. Review HI01, proof obligations, key lifetimes and archive exposure. | Detect a stable label and a disclosed insertion round separately. With authenticity established and lasting privacy unknown, keep privacy `unresolved`. |
| HR04 | HP04. Verify both suggestion terminals, final inputs, faults and commitment. | Reject action-only proof, selective completion or a recovered second opportunity. Distinguish an independent interruption that safely consumes the slot. |
| HR05 | HP04, HP06–HP07. Review every delivery place, the independent witness, restore and erasure. | With two stale replicas and no fresh proof expect cover only. Reject an inferred loss count from cover alone. A surviving cancellation history past expiry or a root refreshed only on change fails. |
| HR06 | HP04, HP07. Verify the independent E path and two readers. | No automatic release on a private trigger. Reject replaced evidence, a receipt used as authority or a changed retry. At 453 require both ordered outcomes and deferral when the order is unknown. |
| HR07 | HP05–HP07. Recompute bounds, costs, receipt rates and the effect of diagnostics. | Detect the joint residual control even when marginals match. Distinguish interval overlap from hard excess. Exclude calibration data. A missing failed run leaves coverage incomplete. |
| HR08 | Reconcile HP01–HP07 with all independent returns, exclusions and evidence lifetimes. | Supply the assessment to HP08 before it closes. Detect substitution of a different repeat under the same clearance. Preserve a decisive preflight rejection with measurement `not run`. Do not issue a positive return for an absent measurement. |

For each HR row record the preflight checks and the evidence
still owed. After measurement dispose of every applicable claim.
Mark a check `not applicable` only with proven absence of its path.
Give an unrun check its cause and affected scope. Missing required
coverage keeps the review open. A confirmed terminal rejection
can close that variant with justified skips. Complete evidence
can still yield an inconclusive assessment. If preflight itself
proves rejection, issue HR08 with that basis and no fabricated
post-run verdict. Missing prerequisites alone cannot close a row.

Send both returns to [P112-018](../112-nymosium/persona-proof-feasibility.md#verdicts)
and P112-029. Link them from P112-027 and supply [P081-027](../081-horizontal-protocol-primitives.md#private-suggestions)
with the relevant limits. P104 owns the G5 assessment. The other
gate owners retain their decisions. P104-033 stays outside
P104-011. Close the tracker only after adjudication and handoff
of all required scopes or a documented terminal rejection covering
the remainder.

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

## Proposed design decision {#decision}

**2027-01-01. Candidate for review.** A single retrospective
opinion would leave the collection boundary unchecked. Use a
preflight and independent assessment bound to the P112-029
manifest. The proposed scope includes the record, preflight,
evidence obligations, decision rules, HR01–HR08 and closure.
It leaves the choice of candidate, actual returns and next actions
open. Pin the P112-027 decision at `e28ab600` and the exact
P112-029 plan revision at review.

After freeze a changed requirement or control needs a successor
revision. Date compatible clarifications. Recheck affected inputs
against both design decisions. Preserve prior returns with their
original scope and assumptions. A changed candidate requires a
fresh preflight even if unchanged evidence can be cited again.

## Next actions

1. Review the plans together with the P112, P013 and privacy
   owners. Register an independent reviewer and evidence custodian.
2. On nomination verify scope and prerequisites before any
   protected calibration. Return missing items to their owners.
3. Review the measured package, record every exception and
   deliver scoped findings before P112 closes the campaign.
