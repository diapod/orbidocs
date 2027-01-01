# Proposal 018: Layered `capability_limited` Participant Restrictions

## Status

`promoted`

The implemented baseline is promoted. P018-12–P018-14 supplied a local
source-aware correction continuation, repaired and requalified on 2026-10-10
after review exposed authority, synchronization and acceptance defects. The
three scoped rows are done for the explicit local test-subject profile.
Corrected-source qualification is separate from baseline promotion.

Promoted to: `doc/project/60-solutions/040-capability-limited-restrictions/040-capability-limited-restrictions.md`

Social-correction integration (2026-10-10):
[P051](051-swarm-membership-and-reputation-bootstrap.md#25-close-the-correction-loop-without-creating-another-authority-plane)
owns case procedure and appeal authority. P018 owns the additional enforcement
adapter tracked below; the completed baseline is separate from the local multi-case correction
continuation and its corrected-source qualification.

## Context

The current Node runtime already uses `capability_limited` as a peer-quality
state when a remote peer is missing required transport capabilities. That solves
one narrow networking problem, but it does not yet define how participant-level
sanctions should work above transport.

This leaves an architectural gap:

- soft degradation is underspecified,
- hard operation blocks are ad hoc,
- and the system lacks one auditable artifact binding sanctions to a concrete
  participant subject, author, and expiry.

The gap matters because Orbiplex explicitly rejects both extremes:

- a harmless soft downgrade that leaves every privileged operation effectively
  available,
- and an opaque binary kill switch that collapses all escalation into permanent
  exclusion.

## Goals

- freeze a participant-scoped artifact for layered restriction state,
- keep soft degradation separate from hard blocked operations,
- preserve a non-blockable minimum participation floor,
- define the first minimal Node enforcement hooks without overloading the
  transport governor,
- and keep the blocked-operation namespace open for later growth.

## Non-Goals

- This proposal does not redefine transport-layer capability advertisement.
- This proposal does not make `capability_limited` a permanent exclusion state.
- This proposal does not yet define a global sanction registry or federation-wide
  propagation rail.
- This proposal does not yet standardize graduated time-based soft degradation
  curves.

## Decision

Orbiplex should model participant-scoped limited participation through one
layered artifact:

- `participant-capability-limits.v1`

The artifact represents one participant-level state:

- `status = capability_limited`

That state always carries a soft layer:

- `soft.priority-factor`
- `soft.rate-limit-factor`

and may additionally carry a hard layer:

- `hard.blocked-operations`
- `hard.reason/ref`
- `hard.decision/author`
- `hard.expires-at`

The hard layer is therefore:

- explicit,
- authored,
- bounded in time,
- and narrower than full removal from the network.

## Proposed Model

### 1. Separation of Layers

`capability_limited` is a composite state, not a single switch.

- The `soft` layer adds friction.
- The `hard` layer removes selected operational permissions.

This lets the system degrade participation without collapsing immediately into
ban semantics.

### 2. Scope

The first artifact is participant-scoped:

- `participant/id = participant:did:key:...`

This is deliberate. The participant is the right MVP target for service-facing
restrictions such as `procurement/offer` or `endorsement/emit`.

The proposal does not yet extend the same artifact family to `org` or `pod-user`.

### 3. Soft Layer

The MVP soft layer freezes two factors:

- `priority-factor`
- `rate-limit-factor`

Both are normalized to `(0.0, 1.0]`, where `1.0` means no degradation.

The first Node runtime SHOULD consume `priority-factor` on procurement ranking
and SHOULD consume `rate-limit-factor` through a small deterministic per-participant
operation cooldown hook for the first admitted daemon operations.

### 4. Hard Layer

The MVP hard layer is an open namespace of blocked operations rather than a closed
enum of privilege names.

Examples:

- `procurement/offer`
- `nym/issue`
- `endorsement/emit`
- `relay/serve`
- `arbitration/participate`

This keeps operation semantics above the transport layer and avoids confusing
blocked service permissions with handshake-time advertised capabilities.

### 5. Protected Operations

Some operations remain outside the admissible hard-block set in MVP:

- `core/messaging`
- `keepalive`
- `dispute/file`
- `ubc/claim`
- `signal-marker/send`

These form the minimum floor of continued presence, communication, and appeal.

**Private execution for Alpha.** For [P112-007/008](112-nymosium.md#accountability)
and [P051-021](051-swarm-membership-and-reputation-bootstrap.md#private-execution),
accept a separately authorized instruction for one case and decision
revision. Require the exact purpose, scope, validity and a case-bound
target reference. Only the private executor resolves confirmed bindings.
Require control separate from eligibility, issuance, evidence custody,
the selector, ordinary case owner and all panels. Keep stable sources inside
enforcement for replay and correction. A U1 restriction grants no
identifying disclosure (`scope_granted = none`). It permits no lookup by
nym, comparison of two references or return of target counts to the panel.
Eligibility enforces the active operation, scope and term for the
affected participant. Supply no nym, act, case or appeal reference.
Apply the [P112 status cadence](112-nymosium.md#admission) within the
original withdrawal bound. Even this limited view may imply the stage
or, combined with public status changes, identify a nym and act.

[P113-005](113-federation-accountability-policies-and-delegated-sanction-authority.md#profile)
requires a versioned effect for a named public Whisper operation and
topic. Preserve this scope through P112 withdrawal and S040 readback.
Refuse an unsupported scope instead of blocking the entire participant.
Even an automatic consequence needs a current application mandate,
its own source and expiry, and an independently correctable receipt.
In J require proof of a timely [I2 decision](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting)
upstream. Verify its authority, scope, revision and expiry at application.
A delayed delivery cannot renew that term. On correction use only the
authorized instruction. Keep the witness outside restriction storage.
For quarantine, verify the separate confirmation and complete exclusion
proof for this decision and frozen pool. Check the proof's own deadline
even after the counting window ends. A missing or stale proof blocks
quarantine. Never import a case list or ask owners to reconstruct it.
Preserve the protected floor through key replacement and issuer outage.
On appeal, recompute and read back each target without lifting unrelated
limits. Release an effect receipt only to the designated case execution
owner and authorized oversight. Keep the merits panel blind to both
threshold and effect. P051 supplies separate participant notices and
report-specific status. Procedural closure alone never proves application.
This Alpha integration goes beyond the qualified local profile.
The existing procurement and response vocabulary stays unchanged.

**DOK-05 candidate for P018-15.** In
[SC05](015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#acceptance)
correct the authorized decision source and verify the private
receipt. Preserve independent effects across restart. A corrected
decision does not clear a published exclusion or restore withdrawn
support. In the proposed [SC05 order](015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#recovery-cases)
a correction before durable application prevents the new bit.
After application the bit survives even without publication.
Keep fresh authorization separate from historical repair.

With P112 review the [r4 comparison](112-nymosium/alpha-baseline.md#r4-closure)
at that write and on restore. A set bit preserves no grounds or
permission to retain a corrected instruction. Do not classify
an imposed decision as a pending holder request.

### 6. Relationship to Existing Peer Governor State

This proposal complements the existing peer-quality downgrade path.

- peer governor state remains transport- and session-facing,
- participant restriction state remains actor- and operation-facing.

The two MAY correlate in later policy, but they are not the same layer and
should not be collapsed into one mutable flag.

## First Runtime Hooks

The first Node runtime rollout should stay small but real:

1. reject `procurement/request` when the asking participant is hard-blocked for
   that operation,
2. reject `procurement/offer` when the responder participant is hard-blocked for
   that operation,
3. reject `response/deliver` when the responding participant is hard-blocked for
   that operation,
4. reject `procurement/contract-accept` when the asking participant is
   hard-blocked for that operation,
5. reject `response/accept` when the asking participant is hard-blocked for that
   operation,
6. reject `response/reject` when the asking participant is hard-blocked for that
   operation,
7. apply `soft.priority-factor` as a deterministic procurement-ranking penalty,
8. apply `soft.rate-limit-factor` as a deterministic per-participant cooldown on
   currently admitted daemon operations such as `procurement/request`,
   `procurement/offer`, `procurement/contract-accept`, `response/deliver`,
   `response/accept`, `response/reject`, and `signal-marker/send`,
9. keep `signal-marker/send` explicitly admissible as a protected-floor operation
   even when the participant is otherwise limited,
10. expose participant-side `response/accept` and `response/reject` through a
    dedicated participant-scoped daemon control contract instead of reusing
    operator action endpoints.

The MVP rollout also persists imported restriction records in the daemon commit
log, replays them into the local read model after restart, exposes local
operator import/list/detail/clear control surfaces, and records clear operations
as daemon-local tombstones with optional `reason/ref`. The daemon keeps a
monotonic `last_cleared_at` read model so imports with `recorded-at` at or before
the latest clear tombstone cannot resurrect stale sanctions, including after
commit-log replay. Import rejects already-dead hard blocks where
`hard.expires-at <= recorded-at` or where `hard.expires-at` has already passed at
import time, rejects stale `recorded-at` overwrites of a newer local record, and
applies Rust-side defense-in-depth validation for participant id shape,
`reason/ref` bounds, and soft factors in `(0.0, 1.0]`. List/detail export paths
validate each emitted record through the same schema-gate family before returning
operator JSON, while import/clear bodies are bounded to a small local control
payload size. Import and clear also emit a metadata-only
`participant-capability-limits-changed` SSE event so operator surfaces can
refresh without scraping the commit log. Discovery visibility, broader operation
coverage, maximum hard-block renewal policy, and richer graduated governor
policies remain deferred to later work.

## Trade-offs

### Benefits

- sanctions become auditable rather than folkloric,
- hard blocks become narrow and time-bounded,
- the project preserves a protected minimum participation floor,
- runtime policy can grow incrementally without redesigning identifiers.

### Costs

- one more artifact family to keep in sync across docs and runtime,
- temporary asymmetry where soft factors are frozen before every soft hook is
  equally mature,
- a new distinction operators must understand between peer downgrade and
  participant restriction.

### Risks

- if the blocked-operation namespace drifts semantically, enforcement becomes
  confusing,
- if protected operations are not frozen early, ad hoc sanctions may overreach,
- if soft factors are not consumed by real runtime hooks, the artifact becomes a
  paper tiger.

## Open Questions

No unresolved questions remain for the original implemented slice. The decisions
below record its approved defaults. P018-12 additionally must settle the non-lossy
mapping of per-case effects, independent expiries and operator-imported sources;
the current participant-wide record/clear API is not a case-specific undo contract.

Resolved 2026-07-05:

1. The first cooldown grain remains `(participant, operation)`. A later
   `(participant, operation, question)` grain may be introduced only when
   multi-contract concurrency requires it.
2. Later review history belongs to a separate review/case family. The
   restriction record remains the active restriction fact rather than the full
   procedural history.
3. Organization restrictions use the same artifact family with `subject/kind`.
   This keeps the evaluator and read model shared across participant and
   organization subjects.
4. The first operation ids to elevate into a formal registry are messaging,
   broadcast, marketplace, governance, and public-publish operations.

## Implementation Status

| ID | Feature | Status | Notes |
|---|---|---|---|
| P018-01 | Canonical `participant-capability-limits.v1` schema and Node contract mirror | done | The schema is synchronized into Node protocol contracts and closed at the top-level security gate. |
| P018-02 | Schema-gated daemon import | done | Invalid JSON, oversized local bodies, invalid restriction records, already-dead or already-expired hard blocks, stale `recorded-at` overwrites, stale imports behind a clear tombstone, invalid participant ids, unsafe `reason/ref` values, and out-of-range soft factors are rejected before mutating runtime state. |
| P018-03 | Hard-block enforcement for first privileged operation set | done | Procurement and response operations fail closed when an active hard block matches the operation. |
| P018-04 | Protected-floor enforcement | done | `core/messaging`, `keepalive`, `dispute/file`, `ubc/claim`, and `signal-marker/send` are rejected at schema level as hard-block targets; runtime keeps `signal-marker/send` and participant-side `dispute/file` admissible. |
| P018-05 | Soft `priority-factor` ranking penalty | done | Procurement offer scoring consumes the imported participant restriction state deterministically. |
| P018-06 | Soft `rate-limit-factor` cooldown hook | done | The daemon applies per-participant operation cooldowns for the current admitted operation set. |
| P018-07 | Durable daemon replay | done | Imports and clear tombstones are appended to the daemon commit log; replay preserves monotonic `recorded-at` and `last_cleared_at` read models. |
| P018-08 | Operator control-plane surface | done | Local HTTP exposes import, schema-gated list/detail export, and clear operations; clear accepts optional bounded `reason/ref`, and import/clear emit metadata-only SSE refresh events. |
| P018-09 | Participant-scoped lifecycle controls stay separate from operator execution actions | done | Participant accept/dispute/reject surfaces remain distinct from infrastructure-operator execution controls. |
| P018-10 | `subject/kind = org` support using the same artifact family | deferred | Organization restrictions share evaluator and read-model semantics with participant restrictions; trigger this after P017 organization subject invariants are frozen. |
| P018-11 | Review/case history moves to a separate artifact family | deferred | Domain artifact/service work is now owned by P051-002/P051-003. This row tracks their boundary with restrictions, not a duplicate case service. The existing imported record remains authoritative for its legacy source; procedural history must not bloat it. |
| P018-12 | Source-aware restriction composition contract | done | Qualified review-v2 local contract: attributed source-set and effect request/receipt bindings, exact operations and independent validity; hard union / soft minimum, targeted retraction and shared revision/digest CAS. Legacy-only timing preserves exact RFC3339 instants. v1 remains operator input; export refuses loss and wide DELETE refuses case/unresolved sources. New authority is domain-only; exact retained historical proof permits narrowing/receipt recovery without new coercion. Canonical schemas, mirrors and negative fixtures: node:docs/development/LOCAL-ACCOUNTABILITY-CONTRACT.md; scoped evidence below. |
| P018-13 | Case-effect host adapter and bounded reconciliation | done | Host validates new effect authority and exact bindings; previously accepted narrowing retains its bound admission proof after revocation. Prepared evidence is checked before commit; typed mirror desync fences later effects. Ordered receipts, CAS-only inspection and retraction fences distinguish pending/refusal/application. Legacy migration preserves raw attribution and exact time, typed corrupt recovery and targeted fences; rejected operator writes cannot replay as accepted changes. Host expiry works during service outage. Automatic desync reconciliation and portable full backup remain unqualified. Evidence: node:docs/evidence/local-accountability/2026-10-10-review/passage-3/report.json and host-tests.json. |
| P018-14 | Social-correction enforcement conformance | done | review-v2 proves 18 actual runtime cases plus two conformance bindings, 713 checks across 15 suites and 27 qualifier tests (one positive and 26 negative). Actual daemon/channel service/ParticipantSession UI demonstrate A-only correction while profile-disabled, B/operator preservation, rejected clear and restart, independent expiry, direct/UI rights under revoked policy, prepared-evidence preflight and AppealBlocked without renewal. Named conformance covers authority loss, desync, concurrent writers, exact legacy timing, historical proof recovery and corrupted receipts. No real-participant sanction or full P051-008 qualification. Evidence: node:docs/evidence/local-accountability/2026-10-10-review/README.md and passage-3/qualification.json. |
| P018-15 | Private application and correction | todo | Reuse P018-12/13/14 under P113-003. Reject mixed roles, substituted targets and stale or partial exclusion proofs. Check the limited eligibility view in N02/N07. Replay across key changes, correct one source and preserve another across restart. Require identical owner, merits and reporter views in the applicable P051-021 fixtures. Supply the adapter for P112 N08/N12/N14 and P113 AP06/AP13. Under AP05 and AP09 distinguish a timely decision delivered late from a first commit outside the issuance window. Refuse renewal on retry. |

### Source-aware checkpoint: 2026-10-10

Review repaired and requalified P018-12/13/14 under
`local-accountability.test-subjects.review-v2`. The original v1 report remains
immutable historical evidence. Current qualification is
`node:docs/evidence/local-accountability/2026-10-10-review/passage-3/report.json`
and `qualification.json`: 18 runtime cases plus two conformance bindings,
713 checks across 15 suites and 27 qualifier tests (one positive, 26 negative).
The exact original report digest is
`sha256:4c16aa570954c29bb2cb1c45317f837c9dad563e9d8b2871ad2dbaea96d91b72`.
Findings, failed attempts and limits remain in the parent review README.
P051-004 remains partial because complete entry-policy admission and operation
mapping remain open; the separately qualified procurement subset is connected.
P051-008 remains partial because independent panel selection,
procedural scheduling and the wider matrix are absent. Existing baseline
completion, proposal adoption, hard-MVP membership and release readiness are
separate claims. New case effects default to disabled.

Maintenance/shadow checkpoint (2026-10-23): M4/P066 operator ownership, CP-R
retention, M5/S039 alerts and V3a/V3b comparison have scoped owner conformance and
a separate final Q qualification for the named local fixture maintenance/shadow
matrix. Evidence: `node:docs/evidence/local-accountability/2026-10-23-maintenance-shadow/passage-1/README.md`.
These additions do not expand the historical P018-12/13/14 qualification: v1
remains authoritative, every D7 field is false, and lifecycle writers, cutover
and suspension runtime remain separate. Draft maturity, default-off rollout and
hard-MVP/release status are unchanged.
See the [current S040 maintenance status](../60-solutions/040-capability-limited-restrictions/040-safe-maintenance-contracts.md).

V4-prep checkpoint (2026-10-30): the isolated fresh-format owner, operator slots,
source-local writers, receipt recovery and outbox preparation pass the scoped
65-case software profile at Node `04afd5a4` / Orbidocs `1968960c`. Evidence:
`node:docs/evidence/local-accountability/2026-10-30-v4-prep/README.md`. This includes 18 real v1 runtime
cases; the 37 v2 conformance cases, seven v1/D7 conformance cases and three cost
controls are distinct classes. v2 enforcement and V4s shared-WAL I/O are not
qualified. v1 remains authoritative and all five D7 fields remain false. P018-12,
13 and 14 retain their original qualified scope; fresh dataset cutover, encrypted
v2 archival, restore and V5 remain open.

### V4-prep review amendments (2026-11-01)

The frozen 2026-10-30 profile remains historical. Follow-up review identified a
same-source outbox stall after semantic refusal and a missing default-closed
readiness check inside the isolated owner. Current amendments separate terminal
refusals from CAS replan and capacity backoff, bind fixture readiness to the whole
host context, reject future operator decisions, preserve the core protective
policy and recover committed cache state in writer turns. Authenticated current
observation can confirm an unchanged source after incarnation change; receipt
recovery alone cannot. No active v1 or live D7 behavior is enabled.

Source/operation indexes are finite epoch-lifetime budgets. V4s must qualify an
explicit authorized epoch rollover, including draining obligations, protected
historical inspection, archive verification and crash-safe joint host/service
publication. Exhaustion cannot silently reset identity or drop live appeals.
V4s also removes historical shadow composition/types and migration paths, alongside
active v1 and legacy reconciliation. See
`node:docs/development/RESPONSIBILITY-LIFECYCLE-CONTRACT.md#review-amendments-2026-11-01`.
The new qualification profile is `responsibility.v4-prep.fresh-format.v2`; no
new runtime/performance result is inferred from native regression tests. Broader
tracker statuses and historical P018-12/13/14 closure remain unchanged.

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
