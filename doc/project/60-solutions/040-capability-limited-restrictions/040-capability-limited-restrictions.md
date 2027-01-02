# Capability-Limited Restrictions

Based on:

- `doc/project/40-proposals/018-layered-capability-limited-participant-restrictions.md`
- `doc/project/40-proposals/051-swarm-membership-and-reputation-bootstrap.md`
- `doc/project/50-requirements/requirements-015-newcomer-surface-limits.md`
- `doc/project/60-solutions/037-capability-registry/037-capability-registry.md`

Related schemas:

- `participant-capability-limits.v1`
- `participant-effective-limits.v1`
- `surface-access-policy.v1`
- `participant-restriction-source.v1`
- `participant-restriction-sources.v1`
- `responsibility-effect-request.v1`
- `responsibility-effect-receipt.v1`
- `participant-restriction-lifecycles.v2` (draft; inactive preparation at V2, not authoritative)
- `participant-restriction-lifecycle-request.v2` (draft; owner refuses at V1)
- `responsibility-effect-receipt.v2` (draft; no current v2 application receipt)
- `responsibility-lifecycle-readiness.local.v1` (draft; all components false at V1)

## M1 internal migration progress (2026-10-20)

The [maintenance contract](040-safe-maintenance-contracts.md#m1-internal-progress-checkpoint-2026-10-20)
records scoped input epochs, exact transaction deltas and progress of pinned
historical preparation despite v1 appends. Internal owner conformance covers
concurrency, bounded retry and WAL checkpointing outside admission. It does not
qualify the operator API, durable alerts, V3 composition or Q runtime; v1 and D7
are unchanged. F-04/F-05 and wider P051-015/016 remain open.

## M0 inactive maintenance contract freeze (2026-10-20)

The [maintenance/alignment contract](040-safe-maintenance-contracts.md) freezes
ten canonical draft schemas, separate future P072 grants, exact reserves, private
archive/index and missing-recipient behavior. Offline Gate/report conformance
does not implement maintenance or shadow runtime. Future new-protocol writes
require explicit first-write storage-v4 acknowledgment; M0 upgrades no database.
v1 remains authoritative and every D7 component remains false. Early P051-010
alignment does not complete repair; F-04/F-05, M1–M5/V3/Q and wider recovery remain open.

## Status

Implemented baseline solution, with separate draft lifecycle/maintenance extensions.

Current maintenance checkpoint (2026-10-23): M4/P066 operator ownership, CP-R
retention, M5/S039 bound alerts and V3a/V3b observational comparison are
implemented, with the final Q passage qualifying the named local fixture
maintenance/shadow matrix and its separate evidence classes. The local API/CLI
remains disabled by default. v1 still owns enforcement and all five D7 fields
remain false; no suspension writer, lifecycle cutover or portable restore is
qualified. Contract maturity remains draft and wider lifecycle remains partial.
See [the current maintenance status](040-safe-maintenance-contracts.md) and
`node:docs/evidence/local-accountability/2026-10-23-maintenance-shadow/passage-1/README.md`.

The 2026-10-14 Responsibility extension adds a separately qualified admitted
procurement entry-policy subset, composed with independent P018 sources. Its
six-case report is
`node:docs/evidence/local-accountability/2026-10-14-admitted-entry/passage-4/report.json`.
It uses host time and fixture-bound issuer/controller inputs; a verified Agora
record import is a candidate until local admission. This is not complete R015 or
P051-001/004 runtime coverage. Host normalization is separately tracked in
P051-015; historical reports do not qualify its migration, panel lifecycle or
portable recovery. Envelope `created-at` never replaces host observation time
when evaluating current restrictions.

The 2026-10-14 lifecycle V0/V1 contract/conformance checkpoint keeps the v1 source
set authoritative. Host owner gates refuse new suspend-policy activation and
lifecycle requests before any write; membership owns the incarnation used in the
all-false readiness declaration. An appeal under a required stay is accepted with
explicit unavailability, not suspension. Historical runtime evidence is unchanged.
V2 now prepares a separate inactive copy against pinned raw history, sequence,
digest and host incarnation, with resumable copy/verify checkpoints and typed
quarantine. Projection damage rebuilds from retained facts; immutable migration
damage refuses maintenance and emits a tracing diagnostic without disabling the authoritative v1 path.
Later v1 writes leave the pinned generation historical until an explicit new
preparation. This owner/storage conformance switches no reader, writer, CAS,
receipt or readiness component; it is not runtime suspension qualification.
See `node:docs/audits/RESPONSIBILITY-LIFECYCLE-V2-REVIEW-2026-10-14.md`.
The subsequent review withdrew its absence-of-P1/P2 claim. Integral-number JCS
comparisons and replies checked before pin/checkpoint commit are corrected.
The 2026-10-19 F-02 follow-up moves replay, indexing and conversion to an owner-local
WAL worker outside admission, with rolling roots, cached immutable source binding
and at most 100 clear/copy/verify rows per generation/step CAS commit. Pinning
retains the existing bounded baseline blob. These are local conformance/performance
checks, with unchanged v1 authority and closed D7; see
`node:docs/audits/RESPONSIBILITY-LIFECYCLE-F02-2026-10-19.md`. At that F-02 checkpoint, incarnation handling and bounded abandonment/retention
recovery remained open and the owner lane had no operator route. The subsequent
M2–M5 checkpoints and their separately scoped final Q qualification are summarized
above; the original F-02 evidence is not promoted.
See `node:docs/audits/RESPONSIBILITY-LIFECYCLE-V2-FINDINGS-2026-10-14.md`.

The accepted 2026-10-20
[F-02 test-contract amendment](../../40-proposals/051-swarm-membership-and-reputation-bootstrap.md#f-02-ordinary-regression-and-pinned-latency-qualification)
separates ordinary deterministic work and coarse timing guards from a pinned
full-wall-time latency qualification. Capture and application have two separately
measured gate holds; ordinary guards cover each complete hold's thread CPU and
wall time excluding only its own exact COMMIT interval. The pinned profile still
includes COMMIT. Neither subtraction nor a passing ordinary regression fixes
real admission latency. The amendment is implemented and all 36 controlled cost
cases preserve the work bounds, but one of twelve valid matrices refuses the
full-wall qualification: a post-load baseline without an active owned writer
reaches 1.040366792 seconds, almost entirely around COMMIT. The other eleven
matrices pass; this does not establish the unique cause of the tail or explain
historical failures. See
`node:docs/audits/F01-F05-OWNER-WORK-AND-REPLAY-2026-10-20.md` and the retained
`node:docs/evidence/local-accountability/2026-10-20-owner-work-io/README.md`.
The final ordinary frozen-image library run has 2,430 passed, two native
Sensorium failures of unassigned cause and 64 ignored in 747.64 seconds; the
F-01–F-05 Rust tests pass. Its independent latency qualifier nevertheless refuses
full holds of 2.030558125 and 4.253287458 seconds, despite passing non-COMMIT
wall/CPU guards. These separate uncontrolled-host observations are not pooled
with the twelve paired I/O matrices, and their unique causes remain unassigned.
This is neither a green whole-library regression nor clean pinned OS-profile
qualification. SQLite durability, source-set CAS, v1 authority and all-false D7
readiness remain unchanged.

The follow-up began with
`node:docs/development/RESPONSIBILITY-SAFE-MAINTENANCE-SHADOW-V3-PLAN-2026-10-19.md`:
M1 subsequently addresses pinned progress under ordinary v1 appends; M2/M3 add
foreign-generation history and capacity recovery; M4/M5 and V3 add the operator,
alert and shadow owners. The current execution plan is
`node:docs/development/RESPONSIBILITY-MAINTENANCE-SHADOW-EXECUTION-2026-10-23.md`.
The separately source-bound final Q passage qualifies only its named local
maintenance/shadow matrix; it does not promote earlier owner fixtures or reports.
v1 admission/scoring/diagnostics/CAS/writers/receipts remain authoritative and
every D7 component remains false. V4/V4s/V5 stay separate.

The draft quarantine contract preserves the source domain composition rule:
nonterminal quarantine blocks only its typed privileged-operation scope; null
means unknown scope and blocks all privileged operations for its subject.
A source that fails deserialization never recovers operations from raw fields.
Typed tombstones stay terminal; original effective diagnostics, map keys and
internal identifiers remain retained. Exactly authorized source-key withdrawal
must remain available even for quarantine. The v1 host now checks the complete
signed origin/case/independence proof and exact derived key before withdrawing a
corrupt payload under source-set CAS; unrelated cases/operators and terminal
fences remain intact. Its v2 writer equivalent still requires V4 qualification.
Reconciliation creates a separate verified fact/receipt, not a heuristic repair.

V4s requires exact equality outside two enumerated fail-closed classes:
`invalid-subject` (empty/oversized retained subject becomes `*`) and
`source-key-mismatch` (scoped quarantine under the stable key, potentially hardening
a soft source). No general superset gate is accepted. The qualification report
must identify every affected address/class and prove equal-or-stricter outcomes
inside those classes; unlisted differences block the switch. Qualified operator
alert delivery is required before applying deviations. M5 now has a recipient-bound
S039 owner; the final Q passage qualifies its named local delivery/inspection
paths. Earlier conformance or tracing diagnostics do not inherit that status. Subject/address cross-checking is deferred as a separate
decision; v1's raw subject selection after failed deserialization stays in place.
Composition, every writer, v2 receipts and atomic switch still require V3–V5 in `node:docs/development/RESPONSIBILITY-LIFECYCLE-V2-PLAN-2026-10-14.md`;
see `node:docs/audits/RESPONSIBILITY-LIFECYCLE-V0-V1-REVIEW-2026-10-14.md`.

This solution captures the implemented `participant-capability-limits.v1`
runtime slice. Newcomer and membership/sponsorship policies may project into
the same effective-limits vocabulary, but their social-policy source artifacts
remain outside this solution.

The source-aware social-correction adapter is implemented and requalified on
2026-10-10 for the explicit one-host test-subject profile. The reviewed evidence
proves targeted A correction while the profile is disabled, independent
B/operator restrictions, protected access, replay and expiry during service outage.
This extension is outside hard MVP and does not qualify sanctions against real
participants, complete entry-policy integration or the full social appeal process.

## Date

2026-07-03

Integration review: 2026-10-10.

## Executive Summary

Capability-Limited Restrictions are the host-owned enforcement layer for
temporarily reducing a participant's operational influence on specific
surfaces. The model is layered: protected floors remain available, hard blocks
deny selected privileged operations, and soft factors alter ranking or cooldown
without silently becoming bans.

The solution is intentionally auditable rather than folkloric. Imports are
schema-gated, stale or already-dead records are rejected, clear operations can
carry `reason/ref`, and replay reconstructs the current participant restriction
state from durable facts.

## Context and Problem Statement

Orbiplex needs practical ways to reduce harm without turning every incident into
a global identity ban. Newcomer limits, probation, sponsor liability, fraud
holds, and operator sanctions all need a common lower layer that can say:

```text
participant X may not use operation Y until time T
participant X is ranked lower for operation family Z
participant X has slower cooldown for operation family W
```

Before this solution, such restrictions risked becoming scattered across
procurement, messaging, governance, and UI-specific checks.

## Proposed Model / Decision

The participant capability-limits layer is a local host enforcement read model.
It consumes operator-imported restriction records and clear tombstones, then
exposes deterministic decisions to operation gates. The v1 record has no signature
field; schema validation and its `decision/author` field are not verification of a
social verdict. The signed-decision adapter verifies issuer, mandate,
target, scope, validity and revocation before admitting a case restriction.

Rules:

- protected floor operations cannot be hard-blocked by this layer;
- hard blocks fail closed for configured privileged operation families;
- soft priority factors affect ranking/scoring;
- soft rate-limit factors affect cooldown;
- stale imports do not overwrite newer facts or clear tombstones;
- already-expired hard blocks are rejected before mutating state;
- operator-visible refresh events are metadata-only.

### Social Correction Boundary

[P051](../../40-proposals/051-swarm-membership-and-reputation-bootstrap.md#25-close-the-correction-loop-without-creating-another-authority-plane)
owns case procedure, reviewer independence, appeal and reputation consequences.
S040 neither selects judges nor evaluates the truth of allegations. A valid
review result is input to a separately authorized application step, not an
automatic command. Room moderation and Corpus deliberation roles do not confer
restriction authority.

The implemented local adapter composes case-scoped effects into the existing
enforcement path and preserves these boundaries:

1. **Targeted correction.** Retract only effects derived from the challenged
   decision. Recompute remaining sanctions and entry defaults; do not translate
   one successful appeal into participant-wide `clear` or an unrestricted `allow`.
2. **All writers accounted for.** Existing operator imports remain independent
   sources. Serialize/fence their changes with case projections and expose
   unresolved legacy attribution; no adapter may overwrite unseen restrictions.
   Before enabling the adapter, inventory records and clear tombstones into a
   pinned baseline, preserve them as `legacy-operator-source` without inventing
   authorship, and verify effective-value equivalence for valid sources at the same
   evaluation time. Invalid/ambiguous sources retain evidence and a typed refusal;
   compatibility must not preserve a legacy fail-open result. Restart must resume
   this cutover before accepting case effects or corrections.
3. **Bound authority.** Pin the decision and source-set revision, then recheck
   current authority, revocation and time before applying a new restriction.
   An exactly accepted narrowing withdrawal retains its admission proof after
   mandate, policy or profile revocation; it grants no new authority. A fresh
   correction still requires an eligible current mandate. Historical replay is
   evidence, not permission to repeat an expired effect.
4. **Separate validity.** Each case effect, including soft penalties, has its own
   expiry. Admission must stop expired effects even if reconciliation is down.
   Removing one source must not renew another source's lifetime.
   Malformed or indeterminate validity is a typed recovery/admission failure, not
   evidence of expiry: refuse affected privileged admission with diagnostics while
   preserving the protected floor. A blocked appeal retains its prior finding as
   history; effects follow P051's explicit stay/validity policy, not an automatic
   participant clear or extension.
5. **Truthful recovery.** Persist the admitted transition before idempotent
   enforcement and record its outcome. Pending correction is visible; replay
   converges without duplicate effects. External harm requires compensation or
   corrective publication, not deletion of history.
6. **Usable protected access.** Reasons and bounded appeal remain accessible
   despite the affected restriction, Room removal or muted notifications. Soft
   cooldowns must not make the protected floor unusable; ordinary bounded
   anti-abuse protections remain in force.

### Proposed Alpha integration

For [P051 private execution](../../40-proposals/051-swarm-membership-and-reputation-bootstrap.md#private-execution),
the private executor evaluates thresholds in P051's restricted
projection. Keep it separate from eligibility, issuance, custody,
selection, ordinary case ownership and panel service. S040 accepts only the
separately mandated effect for a single case, decision revision, target,
operation, topic and term. Resolve targets inside the private adapter.
Reject unsupported scope, mismatched references and attempts to test
identity links. A U1 effect with `scope_granted = none` grants no
access to participant, node or nym identifiers for the deciding panel.

For quarantine, require current independent confirmation covering the
frozen pool and every exclusion, including reserves. Check the separate
measure evidence deadline. Reject missing or stale proof even on retry.
Never query case owners, import finding lists or copy the private
projection into restriction sources.
Reuse source-set revisions, expiry checks and targeted withdrawals.
Keep per-target receipts inside the enforcement boundary. Return the
case-bound effect receipt only to the designated case execution owner
and authorized oversight. On the [P112 schedule](../../40-proposals/112-nymosium.md#admission)
eligibility receives the operation, scope and term for the affected
participant. Omit act, nym and case details. Check indirect inference
against public status changes under N07/N17. Count time in the queue
toward the withdrawal bound.
Keep P051's encrypted notice and single-use appeal proof outside the
restriction source and eligibility readback.
P051 and P113 check the [issuance limit](../../40-proposals/113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting)
and verify prior warning for the act decided at the current T.
They own I2 reservation and correction upstream. Keep the private
[reservation marker](../../40-proposals/113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#reservation-limit)
out of S040. Enforce the original effect expiry even on retry.
Do not copy counting inputs, vetoes, reply keys or witnesses into
the restriction store. Exercise AP05 and AP09.

At [P076-048 handover](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#transitions)
use only the admitted scope and a currently authorized instruction.
A refused successor cannot cancel a valid effect. Missing current
authority withholds new effects. Preserve independent expiry, filing
and correction. Test NR07–NR08 without importing the count or private
I2 marker into the restriction store.

Repeat with the [proposed view change](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-transition).
Verify the [J1 scope and both signatures](../../40-proposals/113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#j1-view-change)
of A1 and A2 on the exact view change for M/2 separately from
approval of B, pack signing and the current grant cut. Withhold
adoption if the scope or either approval is missing. Require
the full J1 pinned from M/1. Reject a wider appointment supplied
with M/2. For a failed proposal verify both joint decisions and
their link. Check the original M/2 against its pin and the
required stream. For a valid approved pack follow the actual
successor chain. Loss of the grant cut alone neither cancels
restrictions nor proves that a pack never took effect.
Apply SC05 on both sides of the issuer write. Expire the private
instruction independently of any surviving bit. Neither a period
without a final nor V5 inference justifies a restriction.

For [recovery before delivery](../../40-proposals/051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery),
resolve `local/update-ref` only against the current effect source.
Never export it as a case identifier or treat it as authority.
Partial application stays pending until every required readback agrees.
Test lost replies, restart, key replacement and correction alongside
an unrelated limit. Verify protected filing during issuer outage and
inspect the eligibility view after key recovery under P112 N02/N07.
Vary the private threshold result while holding the reported act and
its remedy fixed. Require identical merits panel and reporter views
across restart, with no effect receipt or inferred escalation.
Verify that neutral closure alone never produces `applied`.
P018-15 tracks this work beyond the qualified local profile.

### Persona effects after Alpha (proposed)

For [P112-020](../../40-proposals/112-nymosium/nym-personas-and-operation-proofs.md#withdrawal)
apply only the authorized operation, target, scope and term. Grant
revocation and compromised-key retirement remain with their own
authorities. Check independent readback after reversal in NP07–NP08.
A correction cannot restore a retired key or a revoked grant.
Count scheduled status rounds and retries against the original
withdrawal deadline. In NP08 inspect public timing across W1 and W2,
including corrections. Keep that comparison in the synthetic harness.
Execution gains no permission to collect a persona's other acts.
Use [P112-018 F-08](../../40-proposals/112-nymosium/persona-proof-feasibility.md#activation)
to check a correction while key retirement or a suspension for
shared control remains in force. Neither grants authority to act
on another key or to withdraw a protected appeal.

In [P112-017 profile H on r2, draft 1](../../40-proposals/112-nymosium/persona-privacy-baseline.md#h-profile)
compare `H` with `r2` and `H+hold` with `r2+hold` separately. For
both hidden-use configurations, eligibility ends its role in the
request at qualification. It still receives the active X2 instruction
and keeps its local update reference for protected recourse only
until correction or expiry under D. Never return later outcomes,
individual matches or their count. Keep the participant identifier
and clear effect out of the issuer.

In NP09 change a restriction mid-round. Enforce it by the next
five-minute boundary or earlier if required. For issuance and reuse
check the applicable status round locally. Defer on missing or stale
evidence. Test zero matches and correction without exposing a
target index.

In [NP08](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#withdrawal)
both I2 and I3 must stop covered new and delayed submissions.
After grant expiry,
with the author offline, only I3 withdraws the existing influence in
W1 and W2. Verify the 15-minute bound from each decision, preserve
Z and check independent readback after correction. The path from an
instruction to the right effects under these views remains unproved.

### Implementation Seams and Compatibility Gate

The 2026-10-10 inspection found reusable code in
`node:daemon/src/execution_host.rs` (import/clear and operation admission),
`node:daemon/src/lib.rs` (validation, commit records and policy snapshots), and
`node:daemon/src/tests/participant_policy.rs` (protected floors and operator
routes). Reuse these hooks and their replay stream; do not introduce another
restriction engine in UI, Room, Corpus or a case service.

The adapter uses `node:daemon/src/responsibility_host.rs` for admitted policies,
mandates, mirrored procedural facts, source-set CAS and durable receipts.
`participant-restriction-source.v1` is the authoritative source fact; the source
set is an independently rebuildable projection. Every operator/case/admission
writer participates in the same host gate. Effect outboxes serialize changes per
source and retained retraction revisions fence late original effects.

v1 remains the operator-input format. Migration pins original records and clear
tombstones to a digest-bound baseline, preserves unknown authorship as
`legacy-operator-source`, and separates indefinite legacy soft factors from hard
expiry. Host replay resumes interrupted migration before case admission. Invalid
records or tombstones retain diagnostics and refuse affected privileged admission;
they no longer disappear through the former expiry parser's `.ok()?` path.
Protected case inspection and appeal survive this refusal.

| Boundary | Local behavior |
| --- | --- |
| Composition | Active hard blocks union; active per-operation soft factors take the minimum. Evaluation uses host observation time. |
| Correction | Retract only named effects of the bound decision. Other cases, operator sources and independent authorization remain intact. |
| v1 import | Write the operator source through the common gate, retaining raw evidence and timestamp conflicts. |
| v1 export | Refuse source compositions or targeted retractions that cannot be faithfully represented. |
| Legacy wide DELETE | Refuse active or unresolved case sources; use revision-bound operator-source retraction. |
| Expiry / outage | Independently expired soft/hard effects cease at admission without a live case service or Scheduler. |
| Failure | Pending, refusal and applied/retracted receipts remain distinct; timeout never means success. |

Canonical schemas and Node mirrors are registered in Schema Gate. The contract
and ownership guide is `node:docs/development/LOCAL-ACCOUNTABILITY-CONTRACT.md`;
the original historical report and conformance are retained under
`node:docs/evidence/local-accountability/2026-10-10-qualified-local/` (18 runtime
cases and two conformance bindings). The corrected-source review-v2 execution
passed 18 runtime cases and two conformance bindings, with 713 conformance checks
across 15 suites and 27 qualifier tests (one positive and 26 negative).
Its report is `node:docs/evidence/local-accountability/2026-10-10-review/passage-3/report.json`,
with SHA-256 `4c16aa570954c29bb2cb1c45317f837c9dad563e9d8b2871ad2dbaea96d91b72`.
The qualification and review findings remain beside that report and in the
parent review README; historical and failed-attempt bytes remain unchanged.

Host observation time now governs current operation admission, including old
envelopes whose `created_at` precedes a restriction. Envelope time remains
historical metadata; it is not authority to bypass current restrictions. A
checkpoint containing only legacy limits cannot restore source corrections.
New responsibility-bearing checkpoints require the matching SQLite source store;
consistent full data-directory backup is required, and portable backup/restore
is not qualified by the local profile.

The pure `node:membership-policy-core/src/lib.rs` projectors already retain source
references and accept sanction/appeal overlays, but later overlays replace earlier
values for the same operation. The case adapter composes admitted source facts independently; it does not
activate this pure entry-policy projector or make overlay order authoritative. P051 owns policy admission; S040's
existing protected floor and independent operation authorization still apply.

Use S028 temporal facts/projections for source tracking and a replayable outbox
for cross-store application; S020 Scheduler for bounded reconciliation; S043
causal/receipt primitives for effect evidence; and S039 for recipient-bound notices.
Their receipt, queue or delivery success is not the case's social outcome.
Case-owned deadlines survive scheduler loss; admission-time validity checks do not
depend on a cleanup launch. Without Scheduler or another declared trigger there is
no baseline promise of proactive timeout notification. Read-only inspection may
show overdue state; durable correction resumes only on an authorized execution
path. Do not add a private timing engine to S040.

## Must Implement

### Capability Limits Contract

Based on:

- `doc/project/40-proposals/018-layered-capability-limited-participant-restrictions.md`

Related schemas:

- `participant-capability-limits.v1`

Responsibilities:

- define the canonical restriction artifact;
- reject unsafe or unknown hard-block targets;
- keep protected floor operations unblocked;
- validate participant ids, reason refs, expiry windows, and soft factors.

Status:

- `done`

### Schema-Gated Import and Clear

Based on:

- `doc/project/40-proposals/018-layered-capability-limited-participant-restrictions.md`

Related schemas:

- `participant-capability-limits.v1`

Responsibilities:

- reject invalid, oversized, stale, already-dead, or already-expired imports;
- preserve monotonic `recorded-at` and `last_cleared_at` semantics;
- accept optional bounded `reason/ref` when clearing restrictions;
- emit clear tombstones instead of deleting history.

Status:

- `done`

### Operation Enforcement Hooks

Based on:

- `doc/project/40-proposals/018-layered-capability-limited-participant-restrictions.md`

Related schemas:

- `participant-capability-limits.v1`

Responsibilities:

- enforce hard blocks on the first privileged operation set;
- apply priority-factor penalties in procurement ranking;
- apply rate-limit-factor cooldowns at admitted operation gates;
- keep participant-side accept/dispute/reject controls separate from operator
  execution controls.

Status:

- `done`

### Durable Replay and Operator Visibility

Based on:

- `doc/project/40-proposals/018-layered-capability-limited-participant-restrictions.md`

Related schemas:

- `participant-capability-limits.v1`

Responsibilities:

- append imports and clear tombstones to the daemon commit log;
- replay the current read model deterministically;
- expose import, list, detail/export, and clear routes;
- emit metadata-only refresh events for operator surfaces.

Status:

- `done`

## May Implement

### Newcomer Effective-Limits Projection

Based on:

- `doc/project/50-requirements/requirements-015-newcomer-surface-limits.md`
- `doc/project/40-proposals/051-swarm-membership-and-reputation-bootstrap.md`

Related schemas:

- `participant-effective-limits.v1`
- `surface-access-policy.v1`

Responsibilities:

- project entry profile, surface access policy, sanctions, and appeals into one
  effective-limits read model;
- keep social membership policy outside the enforcement primitive;
- allow newcomer defaults and sanctions to share operation vocabulary without
  sharing authority.

Status:

- `post-MVP`

### Source-Aware Social-Correction Adapter

Based on:

- `doc/project/40-proposals/051-swarm-membership-and-reputation-bootstrap.md`
- `doc/project/40-proposals/018-layered-capability-limited-participant-restrictions.md`

Responsibilities:

- map admitted case effects into existing restriction enforcement without losing
  source, operation scope or per-effect validity;
- reconcile independent operator imports, targeted appeal corrections and expiry;
- preserve protected access and emit replayable application outcomes.

Status:

- `done` for the corrected-source `review-v2` local test-subject passage
  (P018-12/13/14); outside hard MVP.
  P051-004 and P051-008 remain partial for their broader scope.

Implementation tracker ownership:

- **P018-12:** source composition, compatibility and writer-fencing contract;
- **P018-13:** host application, expiry and replay integration;
- **P018-14:** two-case isolation, protected-access and failure evidence;
- **P051-004 / P051-008:** domain integration and cross-component acceptance.
- **P018-15 / P051-021:** private execution and separate views for
  P112 N07/N08/N12/N14 and P113 AP13. P051 owns oversight under AP14.

These are single-source tracker references, not a second copy of their statuses.
See [P018 implementation tracker](../../40-proposals/018-layered-capability-limited-participant-restrictions.md#implementation-status)
and [P051 acceptance](../../40-proposals/051-swarm-membership-and-reputation-bootstrap.md#cross-component-acceptance-local-accountability).

## Out of Scope

- moral classification of participants;
- global federation ban semantics;
- deciding membership or sponsorship status;
- replacing capability passports or operation-specific authorization;
- blocking protected floor operations.

## Consumes

- operator participant capability-limits records and admitted source facts;
- clear tombstones;
- operation admission context;
- procurement ranking inputs.

## Produces

- hard-block decisions;
- soft ranking/cooldown modifiers;
- durable replay state and exact effect receipts;
- metadata-only operator refresh events.

## Related Capability Data

- `040-capability-limited-restrictions-caps.edn`


## Lifecycle v2 fresh-format preparation decision (2026-10-29)

Accepted V4-prep direction: Node prepares one production-compiled lifecycle owner
on an isolated SQLite file while active v1 remains authoritative and all five D7
components remain false. The later V4s initializes a fresh Responsibility dataset
(host and case service, new epoch), detaches historical cases/outboxes/receipts,
and removes v1 restriction, export and legacy reconciliation paths. There is no
v1-to-v2 adoption/migration or equivalence gate; historical evidence is unchanged.
A source-local CAS orders changes independently of recording-clock monotonicity.
Admission never waits for durable resume materialization. Operator decisions have
content-derived identities, atomic slot replacement and durable terminal fences.
Operation identity and attempt identity are separate; recovered historical receipts
do not establish current application. Narrowing uses protected reserves and exact
authority; storage failure never becomes a successful effect.

Implementation checkpoints and qualification:
`node:docs/development/RESPONSIBILITY-V4-PREP-2026-10-29.md`. This decision does not
close V4-prep, V4s, V5 or broader P051 acceptance. M4/M5/V3/Q retain their scoped
2026-10-23 qualification, including the later lock-model qualification boundary.

### V4-prep qualified boundary — 2026-10-30

The fresh-format isolated software profile closes its preparation checkpoints
with 65 cases (18 runtime v1, 37 conformance v2, seven conformance v1/D7 and three
orientational cost controls). Source bindings are Node `04afd5a4` / Orbidocs
`1968960c`; evidence and exact report identity:
`node:docs/evidence/local-accountability/2026-10-30-v4-prep/README.md`. Original and extracted qualification
agree. The broader source-lifecycle capability remains partial/draft.

One production-compiled facts owner, isolated service outbox and shared core
receipt laws are prepared without a live v2 route, configuration switch or
scheduler hook. v1 remains authoritative; all five D7 components remain false.
No active source is migrated or adopted. V4s starts a fresh host/service epoch,
removes v1 paths and requires new I/O qualification on its actual WAL. V5, live
authority admission, encrypted source archival, restore and real-participant
readiness remain separate. Historical S040 and P018 completion scopes are
unchanged.

### Revised V4-prep qualification (2026-11-02)

`responsibility.v4-prep.fresh-format.v2` passed all 72 cases at Node `4f7ede5c`
and Orbidocs `58c492ae`: 18 runtime v1, 44 isolated conformance v2, seven
conformance v1/D7 and three orientational performance controls. Original and
extracted qualification agree exactly. The candidate passed 9,332 workspace
tests/doctests, zero failures, 128 explicit ignores, strict all-target Clippy,
fmt and check-paths; six portable qualifier controls passed. Evidence and review:
`node:docs/evidence/local-accountability/2026-11-02-v4-prep/README.md` and
`node:docs/audits/RESPONSIBILITY-V4-PREP-Q72-REVIEW-2026-11-02.md`.

This closes only the revised V4-prep profile, including same-source correction
after semantic refusal and default-closed owner readiness. Active v1 remains
authoritative and all five live D7 components false. Isolated WAL measurements
do not qualify V4s contention; fresh host/service cutover, explicit epoch rollover,
retirement of v1/shadow/migration paths, live authority wiring, archival/restore
and V5 readiness remain open. Broader P051/P018 tracker statuses, contract maturity,
hard-MVP and release readiness do not advance. Historical reports retain their
original bytes, sources and scopes.
