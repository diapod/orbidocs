# Solution 011: Whisper — Social Signal Exchange — Implementation Guidelines

(Solution `011-whisper`; based on Proposal `013-whisper-social-signal-exchange`.)

Proposal: `doc/project/40-proposals/013-whisper-social-signal-exchange.md`

Cross-federation policy reference:
`doc/project/40-proposals/079-cross-federation-alliance.md`

Solution: `doc/project/60-solutions/011-whisper/011-whisper.md`

Capability catalog: `doc/project/60-solutions/011-whisper/011-whisper-caps.edn`

Related impl notes:
- `doc/project/60-solutions/008-agora/008-agora-topic-addressed-relay-impl.md` (carrier for public whispers)
- `doc/project/60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel-impl.md` (carrier for private whispers)

## Purpose of this document

This note is the implementation entry point for Orbiplex Whisper. It does
**not** duplicate solution-level responsibilities (that lives in
`whisper.md`), the per-capability status catalog (that lives in
`whisper-caps.edn`), or the fine-grained backlog (that lives in the
sibling `node` repository alongside the other Whisper implementation
notes).

It exists to:

- name the layers that have to be built,
- fix the invariants that hold *across* layers (envelope-vs-content
  split, signing domain, pseudonymous authorship semantics,
  `disclosure/scope` distribution rule),
- track current status per layer so the next implementer knows where
  to start,
- enumerate the open decisions that must be resolved before
  implementation can meaningfully proceed,
- give a stable commit order when shaping the whisper stack,
- own the post-M4 productization tracker formerly kept as a workspace-root draft
  note.

## Current implementation status

This implementation note started as a layer-by-layer build plan. The layer
tables below are useful for historical sequencing, but the authoritative current
status is:

- `whisper-signal.v1`, `whisper-threshold-reached.v1`, and
  `association-room-proposal.v1` are implemented for the Agora M4 public signal
  path.
- `whisper-trace.v1` is implemented as a strict content contract with positive
  and negative fixtures, runtime validation, sender-host consent resolution,
  authoring and inspection, ingress registration, metadata-only read models,
  and public Agora plus private AD/INAC carrier acceptance.
- Public/federated Whisper records are carried as `agora-record.v1` envelopes
  with `content/schema = "whisper-signal.v1"`.
- Public Whisper authorship is nym-authored at the envelope boundary:
  `author/participant-id = nym:did:key:...` requires verifier-usable
  `author/nym-proof`; private-correlation and direct-only signals are rejected
  on public Agora topics.
- `whisper-intake` exists as a bounded supervised Rust HTTP middleware with its
  own operator UI surface, local-private SQLite intake store, host-authenticated
  loopback API, sealed `personal` Memarium sync for raw/draft/quarantine/candidate
  stages, and manual retry for private sync.
- `whisper.redaction.prepare` is the stable redaction/paraphrase capability
  boundary. The first provider path is deterministic and local:
  JSON-e Flow calls `sensorium.directive.invoke`, and Sensorium OS runs a
  bounded `whisper.redaction.prepare` action. The provider returns a draft for
  human review; it never publishes to Agora and never marks a candidate approved.
- Node C's Agora projection can derive deterministic threshold/proposal state
  from two eligible public signals, sign derived records through the host signer,
  ingest them through the ordinary Agora path, and prevent derived-record loops.
- Story-005 now has a three-node laptop operator pack and English/Polish
  runbooks that exercise A/B Whisper Intake plus C Agora projection. The hard-MVP
  readiness snapshot treats this Story-005/M4 path as complete.

Post-M4 productization is tracked below in this document. It covers richer
external Inquirium/model-runtime redaction policy, outbound privacy realization,
production correlation, association-room lifecycle, production Monus/Sensorium
source integration, and explicit public-gossip promotion behind the same
Whisper/Agora envelope boundary.

## Migration: `signal/polarity` enum rename

Date: 2026-06-28.

`whisper-signal.v1` now uses `signal/polarity = "idea"` instead of the earlier
draft value `signal/polarity = "inspiration"`. This is a pre-compatibility
wire-contract rename, not a runtime migration with a grace period. Producers
MUST emit `idea`; schema gates MAY reject new `inspiration` records.

Existing historical records are not rewritten by this solution. Any replay or
import path that intentionally consumes old draft records must normalize
`inspiration -> idea` before validation, or handle those records as legacy data
outside the current public Whisper contract.

## Post-M4 productization invariants

These invariants apply to every later productization slice. They are stricter
than the current M4 smoke because the M4 smoke proves only the minimal public
correlation path.

1. **Host-owned authority.** Whisper may request redaction, routing,
   correlation, or publication, but host policy decides provider selection,
   privacy resolution, projection authority, and final publication authority.
   Model/runtime selection goes through Inquirium/model-runtime routing, not a
   caller-supplied raw model name. Outbound privacy is resolved by host policy,
   not by a caller naming a concrete relay.
2. **Facts before views.** Meaningful transitions should leave append-only
   facts before any read-model or UI view is updated: raw intake accepted,
   redaction requested, draft produced, candidate approved/rejected/quarantined,
   privacy resolution attempted, signal published/refused, threshold observed,
   room proposal created, participant invited/accepted/rejected/left, and
   public-gossip promotion proposed/approved/published/refused.
3. **Privacy is a policy boundary.** `routing/profile`,
   `routing/failure-mode`, `disclosure/scope`, and `classification` are not
   decorative metadata. Private-correlation and direct-only signals must not
   reach public Agora topics. `hard-fail + onion-relayed` must refuse when no
   onion-capable path exists. Providers may draft or diagnose, but may not
   approve, publish, or widen disclosure scope.
   - **Preflight decision binds to the exact candidate bytes (no TOCTOU).**
     `whisper-intake` computes a canonical `candidate_digest` for the candidate
     being preflighted, checks the existing private preflight-fact count before
     appending another fact, stores that digest in the private preflight fact, and
     requires any operator downgrade acknowledgement to carry the same digest. Publish
     re-checks that the signed Agora record content still matches the preflighted
     digest; a mismatch voids the ack and refuses publication. Relay evidence is
     point-in-time: publish re-resolves `agora.relay` evidence and re-computes the
     preflight from the current candidate rather than trusting a stale `Route`
     decision. Expiring or one-time downgrade ACK tokens are post-MVP hardening
     for multi-console replay resistance; hard-MVP binds ACK scope to candidate
     bytes and preserves retryability for the same candidate digest.
   - **Empty relay evidence is a valid fail-closed input.** When no
     passport-scoped `agora.relay` evidence is discoverable, `relayed`/`onion-relayed`
     with `hard-fail` MUST refuse and with `soft-fail` MUST downgrade visibly — the
     preflight ships without any relay infrastructure, it does not silently allow.
   - **The refuse path also leaves a fact.** Per *Facts before views*, a refused
     publish records a `privacy resolution attempted` / `signal refused` fact with
     the reason, not just a blocked call.
4. **Domain capability before provider mechanism.** The caller-facing redaction
   contract remains `whisper.redaction.prepare`. JSON-e Flow, Sensorium OS,
   Inquirium/model-runtime, simulator adapters, and remote model adapters are
   provider mechanisms behind that boundary. Neutral adapter output must be
   translated back into `whisper-redaction-prepare-response.v1` before Whisper
   consumes it.
5. **Deterministic smoke, richer production.** M4 deterministic matching remains
   the replayable baseline. Production correlation may add semantic features,
   trust-tier diversity, source-class weighting, and richer threshold policy,
   but every threshold decision must remain reconstructable from source facts
   and an explicit policy version.

## Post-M4 productization dependency map

The slice names are topical, not a strict build order.

- **Already closed for M4:** deterministic public/federated correlation over
  `topic/class + signal/similarity-key`, projection-authority threshold/proposal
  emission, the secretless Inquirium simulator adapter, and the Story-005 local
  profile acceptance bridge.
- **Hard prerequisite for model-backed redaction providers:** daemon
  `inquirium.generate` must invoke HTTP adapter instances through host-owned
  `runtime/ref` and `model.binding/ref`. This is implemented for the simulator
  and remote-provider adapter seam.
- **Independent contract tracks:** redaction provider policy, outbound privacy
  resolver data, semantic correlation policy data, source-class validation, and
  public-gossip promotion facts may evolve independently as long as they preserve
  the invariants above.
- **Strict runtime ordering:** association-room lifecycle runtime must exist
  before public-gossip promotion from room/case state can be productized.
  Monus/Sensorium source-class carry-through must exist before correlation can
  weight or exclude those sources.
- **Continuous hygiene:** any schema-visible source/evidence field must be
  mirrored into `node/protocol/contracts/schemas` and schema-gated before code
  starts enforcing it. Tracker status changes must update this document, the
  Node implementation ledger, and the MVP readiness snapshot when readiness
  interpretation changes.

## Matrix transport continuation (P035-004)

[P035-004](../../40-proposals/035-agora-topic-addressed-record-relay.md#matrix-carrier-tracker)
owns the opaque Agora carrier; Whisper consumes it. The reviewed 2026-10-12
`matrix-opaque-envelope` profile is qualified at clean Node `20c4c16c` and
Orbidocs `862586f`: four SQLite and 21 Matrix cases. It qualifies two independent
inline-proof `whisper-signal.v1` nym signals with confidence 0.5,
`whisper-trace.v1` regression, and host-signed `whisper-threshold-reached.v1`,
followed by restart and deterministic first-source carrier replay without
forwarding. Exact signed author bytes remain unchanged; admission and
proof/disclosure refusals retain their authority. `effective_weight` is a gossip
projection result, not a threshold field.

Every Node-created full PDU fits the protocol bound (maximum 50,043 bytes).
Full-PDU enforcement is a separate environment result for the disclosed pinned
Conduit/Ruma fixture; direct boundary events reach 65,534 bytes, with actual
refusal codes retained. Initial v0.7.0 oversize evidence and the qualifier refusal
remain unchanged. Retained qualified evidence is
`node:docs/evidence/matrix-opaque-envelope/2026-10-12-review/qualification.json`.
The frozen run selected v2 explicitly under the former default-v1 policy. The
accepted write policy now defaults to v2 with explicit legacy v1.
[P035-006](../../40-proposals/035-agora-topic-addressed-record-relay.md#matrix-write-default-decision-2026-10-12)
owns the separately implemented and qualified Node-default change below;
the policy decision alone did not add Whisper runtime evidence.

These qualified families do not close all Whisper, nym issuance, production
key custody, external redaction, Anon egress or inter-homeserver federation.
P035-005 independently qualified official unmodified Synapse v1.162.0/PostgreSQL
16.13 room v10 on 2026-10-13 at clean Node `dcc8133c` / Orbidocs `c84df99`:
four SQLite and 22 Matrix cases. The same permitted signal confidence 0.5,
trace and host-signed threshold families preserve exact bytes through restart
and first-source replay. Both gates pass: 42 Node full PDUs, maximum 49,927
within 65,536; separate direct protocol maximum 65,535 and actual HTTP 413
`M_TOO_LARGE` below the request-body ceiling. Full stock serialization verifies
hashes, server signatures and event IDs. Homeserver/database restart, real
limited-sync backfill and late room binding are covered. Original failures and
Conduit evidence stay frozen. Qualification:
`node:docs/evidence/matrix-opaque-envelope/2026-10-13-synapse/qualification.json`.
This remains explicit v2; P035-006 and the other Whisper exclusions above remain
independent.

P035-006 separately qualifies the omitted-config default-v2 path on 2026-10-14 at
Node `42fde666` / Orbidocs `4ecec76`, with five SQLite and 27 Matrix cases on stock
Synapse room v10. The same permitted signal confidence 0.5, trace and host-signed
threshold families preserve author bytes through restart and source replay.
All 692 Node full PDUs fit 65,536 (maximum 49,927); the independent homeserver gate
passes. First-intent, filtered history/bootstrap and archive equivalence controls
also pass. Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-14-default-v2/README.md`.
This transport default does not extend the qualified Whisper families, nym
issuance, key custody, Anon, federation or production scope described above.

## Two-node publication and correction

[The P035 publication contract](../../40-proposals/035-agora-topic-addressed-record-relay.md#publication-intent-and-destination-readback)
defines the relay-owned outcome consumed by the author. The
[P013 joining continuation](../../40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md#contextual-corrections-and-source-retraction)
owns source references, route continuity, correction and retraction.
Their trackers distinguish SQLite readback, dual-clock deferred admission
and the independent operator exercise. Follow those rows for acceptance.

## Post-M4 productization tracker

Status values:

- `done` — implemented and covered by tests, schema validation, or documented
  operator evidence;
- `partial` — contract or primitive exists, but runtime/UI/product behavior is
  incomplete;
- `not-started` — not yet implemented beyond conceptual documentation;
- `deferred` — intentionally postponed beyond the current productization pass.

### Redaction provider policy and simulator bridge

| Work item | Status | Evidence / remaining work |
|---|---|---|
| Keep `whisper.redaction.prepare` as the domain boundary above provider mechanisms | done | Solution text and Story-005 docs preserve the boundary; adapters do not become publication authorities. |
| Host-owned provider policy for local deterministic, local model, supervised HTTP adapter, and external model adapter classes | partial | Policy shape is documented and the simulator/remote adapter substrate exists; full operator-facing provider policy UX and remote deployment profiles remain later work. |
| Inquirium/model-runtime provider selection by `runtime/ref` or profile, not raw caller model name | done | Daemon `inquirium.generate` routes through host-owned runtime/model-binding context and rejects model override. |
| Translate neutral adapter or `GenerateResponse` output into `whisper-redaction-prepare-response.v1` | partial | Boundary requirement is documented; deterministic provider path is implemented. Full model-backed redaction bridge for production providers remains a later slice. |
| Metadata-only diagnostics for provider calls | partial | Inquirium trace records are metadata-only; Whisper-specific provider-call diagnostic views remain product work. |
| JSON-e Flow inference grants for `inquirium.generate` provider bridges | done | Host capability path fails closed without explicit inference grants. |
| Secretless supervised Inquirium simulator adapter | done | Story-005 simulator is opt-in, egress-free, exposes simulated bindings, rejects unknown bindings, and is tested through daemon Host API. |
| Story-005 simulator local profile and acceptance checks | done | Local profile enables the simulator explicitly, verifies routability, generation, fail-closed unknown binding, stop/start non-routability, and restoration. |

### Anon / outbound privacy realization

| Work item | Status | Evidence / remaining work |
|---|---|---|
| Host-owned outbound privacy resolver contract | done | `whisper-core` parses routing failure mode, relay constraints, forwarding hops, and forwarding budget; `whisper-intake` now consumes the resolver before public/private publish. |
| Represent `direct`, `relayed`, and `onion-relayed` routability states | done | `whisper-core` carries typed posture data. |
| Fail closed for `hard-fail + onion-relayed` without an onion-capable path | done | Core contract and tests cover refusal semantics. |
| Relay capability discovery based on capability evidence | partial | `whisper-intake` now reads host-owned `agora.relay` capability provider evidence for publish preflight and requires passport-scoped relay class data rather than deriving classes from module labels. Federation-scale relay discovery and Anon relay routing remain Node/Anon runtime work. |
| Derived forwarding nym scope, TTL, replay, and idempotency rules | partial | Scope contract exists in the Anon/Whisper implementation ledger row; concrete relay runtime consumption remains partial. |
| First derived-nym relay transport path for Whisper egress | not-started | Required post-MVP Anon runtime work. |
| Operator/user visibility for privacy downgrade before publication | partial | `whisper-intake` returns operator-visible preflight reasons, queries existing preflight facts through host `memarium.read`, enforces a per-intake preflight fact limit, writes a private preflight fact through host `memarium.write`, binds downgrade acknowledgement to the canonical candidate digest, validates host signing/write responses, and requires explicit downgrade acknowledgement before publish. Richer UI plus expiring/one-time ACK tokens remain product hardening. |
| Acceptance proving `soft-fail` and `hard-fail` egress behavior end to end | partial | Core behavior and `whisper-intake` preflight behavior are covered; full Anon relay runtime acceptance remains pending. |

### Production correlation policy

| Work item | Status | Evidence / remaining work |
|---|---|---|
| Keep M4 deterministic rule as `correlation_policy = deterministic-m4` | done | M4 projection uses deterministic `topic/class + signal/similarity-key`. |
| Policy fact schema for richer threshold configuration | partial | Production-shaped policy primitives exist; durable policy-fact lifecycle remains product work. |
| Trust-tier diversity option | partial | Schema fields expose trust summaries/tiers; runtime threshold weighting remains pending. |
| Semantic feature extraction contract without raw rumor-text exposure | not-started | Needs explicit feature/digest contract and provider path. |
| Treat embeddings as derived sensitive content with bounded persistence | not-started | Must be defined with Inquirium embedding/data-plane policy. |
| Semantic correlation explainability surface | not-started | Needs threshold explanation read model and operator diagnostics. |
| Source-class weighting and exclusion rules | partial | `source/class` is carried and parsed; weighting/exclusion policy is not productized. |
| Version policy used by every threshold decision | partial | Deterministic M4 is replayable; richer policy-version facts remain pending. |
| Replay-equivalence tests across policy versions | not-started | Required once richer policy facts exist. |

#### Participant reply authority (DOK-11 r1)

| Owner | Status | Delivery and checks |
|---|---|---|
| [P015-018](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#decision) | design frozen in r1 | Apply the ordinary A exception only with verified P076-053 support before real export and registration. Keep preparation, import, observation and withdrawal outside the frozen nym command family. Check [P076-053](../../40-proposals/076-limited-messaging-grants-decision.md#mandate-withdrawal) across registers. Replay BM03 and BM06–08 for expired unused children, terminal non-signing, stop after consumption, retry closure, S031 capacity and peer erasure. |
| [P015-010](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#models) | partial | Reuse the P024 verifier, possession and registration checks and INAC writer. Replace operator selection and global retry and key lookup on this route. Keep one selected parent through both local writes for each reply. Replay BM01–BM08 and WA02–WA04 with a real ceremony. An injected unlocked delegate cannot qualify this path. |

Node `7f4b636a7` exercised native O/P/Q isolation up to a pending
key offer. Repeat [BM01](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#acceptance)
with inherited ownership and P as O. Observe the durable approval,
child issuance and INAC commitment separately in BM06. Include WA01,
WA09 and WA10 when integrating the participant sessions.

Draft intake, issuer preparation and refusal tests can proceed independently.
Do not require DOK-01, later private counting or the accountable exchange
for this single publication window.

#### Publication context across epochs (DOK-01 r1) {#publication-context-across-epochs-dok-01-candidate}

| Work item | Status | Evidence still required |
| --- | --- | --- |
| [P015-012](../../40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#models) | not-started | Consume the policy, mandatory administrative cut, staged grant and exact use at live boundaries. Suspend disputed scope and dependent successors. EC01–05 cover old readers, issuance, relation admission, recovery and migration. |
| [P013-ADC-015](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting) | not-started | Separate historical opening, exact membership trigger and fresh guard in `LocalAdcCounter`. Reuse the per-epoch evaluator. Bind counting and release audiences independently. Require current proven scope assurance. Compare the full distinct count with N + 1 in every epoch, including e0. Keep legacy subtraction isolated. EC06–08 cover h = 13, confirmation across refresh, replacement at equal totals, legacy reset, stale evidence, timing with and without the author and two independent readers. |

Keep the implementation ledger distinct from design progress.
The historical v2 witness and a one-window join cannot establish
either result.

#### Time to use a certificate (DOK-04 candidate) {#issuance-timing}

Use the [P015-014 timing cases](../../40-proposals/015-nym-certificates-and-renewal-baseline/accountable-release-window.md#acceptance)
to compare the symbolic paths with the actual preview, signature
and receiving boundaries. TW01–04 exercise both lease clocks and
the scheduled cuts. TW05–08 separate local suspension, renewal,
replacement and observed traffic. Keep the terminal age test and
the live ADC guard distinct. Record a positive end-to-end window
in WB10 and the forced stop in WC04 before claiming runtime support.

#### Quota and capacity checks (DOK-06 candidate) {#issuance-quota}

Replay [IQ01–IQ08](../../40-proposals/015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#acceptance)
against both issuer fronts. Reuse eligibility continuity, redemption
ordering and the shared status allocator. Charge each attempt once
against q across contexts. Enforce the signed 2048 ceiling per
context and epoch at the issuer alongside pool capacity. Keep no second
subject tally by context. Separate refusal causes in
isolated tests. For WB10 show Q receiving and using a certificate
after P spends its full q in the same context. Check that Q
can also spend its entire q. Repeat with
Q between stages of the conditional EC07 control. In Alpha
check the independent withdrawal path and a fresh continuation.
Use the ordinary qualification and redemption path. Charge q
once with the new ticket and reserve capacity before signing.
Under the [r4 proposal](../../40-proposals/112-nymosium/alpha-baseline.md#r4-accounting)
replay [IQ02](../../40-proposals/015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#credit-tests)
in WB02–05 and compare refusals in WB08. Serialize each binding
change with spending. Test a gap against a continuous change
before and after the first debit. Replaying a proved opening
zero after a debit must fail. Include the opening cohort and
service burst in WB10. During a profile switch check [NR11](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-migration-tests)
at eligibility and both fronts. Losing the current grant cut
stops dependent work even with valid status.
In WB01/05/10 exercise the [switch preconditions](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-boundary-tests).
Withhold D1 for one unfilled r1 ordinal or an oversized repair.
Exercise [selection rounds](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-choice-tests).
Verify the predecessor circle's separate mandate and ordinary
quorum. Compare the selected raw pin across both offices and
all fronts in the incoming file before activation. Test a
replacement with the old front fenced. Omit a comparison, then supply
a different assembly of the same payload to a restored office.
Neither case permits activation or an advance of the floor.
Check each incoming site's dedicated key against all its duties.
Compare the four-site and five-site plans under NR09. Swap
staging and closure purposes and refuse. Verify replacement at
the disputed position and separately after it.
Repeat at an ordinary node with a complete set issued before
any office starts. With one silent front check offline startup
without contacting the offices. Withhold office activation when
its current evidence expires. Require the complete set's file
on reconciliation. Race the last statement against closure and
restore the losing writer. Refuse a second digest in either
phase and any mixed set. After reconciliation on the same file
reuse the first full set. At first startup and on restore
supply a complete Z through a locally skipped X. Defer import
and startup of Z when one X statement is missing. Separately
withhold attestation of Z on that gap. Supply both sets and
start Z only. Check each duty map at its own position.

In [F017](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-exclusion)
prove L lost before signing. With all remaining statements and
the ordinary exclusion quorum admit X for succession only.
Require replacement in Z and independent registry and issuer
history. Lose two sites and defer. Compare RC10 subtotals of
28 and 30 without exclusion, and 32 with four sites at each
step and exclusion at X.

For [F016](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-evidence)
keep the X pin and Z active after an isolated late Guardian vote
or front signature for Y. Retain the report and use all evidence
on restore. Complete Y with a last statement contradicting a
closure and suspend both positions, including on first contact.
With no file established conflicting closures block recovery.
They cannot reopen X alone. Two accepted pins halt the chain.
In WB01 and WB05 replay a [staged G2](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-staged)
with one compatible and one excessive scope. Compare old and new
readers at 86400. In WB10 replay both [recovery histories](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery-tests)
with a missing epoch decision, a stale front and a lost reply.
Keep the original grant digest and charges. Record the first
usable cut separately from the startup time.
Repeat WB01/05/10 with a [late skip](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-skip).
Distinguish a proved empty epoch from an incomplete K1 log and
from G2 ordered at 86200. Replay across both fronts after a lost
reply. A skip and G3 ordered after cut 172800 permit fresh use
no earlier than 173100. Repeat the [return cases](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return-tests)
for late K2, the same K2 after a crash and K3 after active K2.
Recover G2 confirmed at 86405 even if neither office received it.
Try a stale signer, an unresolved command and a missing final
head separately. Repeat after a successful epoch 2 with a later
outage and first fresh use at 259500. Preserve the writer's
order, both offices' charges and the EC02–03 controls.

In WB01/05/10 compare [empty epoch 2](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests)
under continuous K2 with a short outage ending at 150000.
Expect the same first usable cut at 173100. With a G2 command
at 172750 defer on an unknown result even without a restart.
Recover G2 recorded at 172799 and require G3 to link it.
With cut 172800 signed on time and verified at 172801, first
use G3 at 173100. With confirmation still unknown to K2
at 172800, leave that cut absent, resolve at 172801 and order G3
after cut 173100. Withhold through 173399 and retry at 173400.
An authenticated empty prefix contradicted by that G2 suspends
the chain. Exercise the [append and closure races](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-confirmation-tests).
Test eligibility with a dedicated registry key and the separate
operator path. Fail shared control with the grant signer. Drop
an update from the issuer copy, then restore a stale registry.
Check the mismatch reports without exposing ticket data.
Recover the exact confirmed entry or prove permanent closure
of its ID in the complete order. Otherwise defer. A retry never
signs again. Even without confirmation a late contradictory
signature suspends under EC03. For identical terms under two
IDs retain one confirmed entry in both arrival orders, even
on proof of separate release. Report the incident. Compare a
copy seen before confirmation with one seen afterwards. An
empty prefix at 86415 defers use. A matching grant confirmed
at 86420 still needs cut 86700. With the escaped copy and proved
final absence at 172800 suspend and refuse a skip. With an
incomplete history defer instead.
Drop the registry alone with an unchanged order. With proven
uninterrupted control require fresh cuts at 200100, 200400
and 200700.
Repeat with a gap in reservations or stop coverage. Defer at the
first missing cut. Keep a pending stop through closure and failover.
Withhold affected cuts through resolution.
Check that a replacement stop can commit during the hold.
Separately refuse a new G2 at 172800 without filling the gap.
Remove late skip power and verify G3 stays pending in that case.

Compare restoration after a one-sided refund with a full refund
in IQ03. In IQ07 charge work across both fronts after either
outcome. Run IQ04 with both L purposes proved and with each
proof missing. Vary the earlier hold across 299, 300 and 301 seconds.
Race two continuations after a proved stop. Check that the
winner alone spends a fresh unit after settlement. On a refund
check scope opening independently. Race compensation against
exclusion across both fronts in IQ03 and SC01. Check both axes,
lost replies and restore. Preserve all three charges once either
axis excludes the position. After safe cancellation isolate a
later occupant from stale work on the old claim. Replay IQ02
with spare credit for both contenders. In IQ04 charge additional
work before and after the covering cut separately. Measure
abandoned work even when credit returns. Record state and
erasure checks apart from throughput.

#### Renewal, withdrawal and replacement (DOK-07 candidate) {#source-withdrawal}

Use [SW01–SW08](../../40-proposals/015-nym-certificates-and-renewal-baseline/source-withdrawal-and-replacement.md#acceptance)
to compare both issuer orders with the two reader histories.
Disable combined replacement in Alpha. Check withdrawal after
ticket erasure. Test the 86069/86070 admission boundary and
the late block across both fronts. In SW02 separate the retry's
reply window from expired pickup. After early approval expiry
test fresh withdrawal while issuance stays blocked. Resolve
the existing order first. Require the issuer commit
before reporting withdrawal and proved drain before inviting
a fresh continuation. Include every possibly signed renewal
on both axes. With an incomplete claim set defer
confirmation and activation. Race the single successor under
IQ04 and SW05. Restore the spent fence before accepting work.
Keep the local author index across replacement. Refuse an own
prior target and suspend unproved references after restore.
Require the issuer trace for non-overlap even if the readers
cannot link S to S2. Repeat WB05/10 and WC11 on the admitted
family. The legacy exact-exclusion example cannot qualify it.

#### Participant publication (DOK-09 candidate) {#participant-publication}

Run [PP01–PP08](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-publication.md#acceptance)
at C0/C1. Select one complete signal tuple for all three acts
at issue and renewal. Keep the exact act and target in the
reviewed content and its proof. Never dispatch on the narrow
PP01 control. Reject partial coverage and approval reuse.
Compare office views in PP08 and N17. Keep older applicant and
recipient tests for their own families.
Add one owner check at certification choice,
applicant projection and participant work read, ahead of any
private disclosure. Preserve the active enrollment and the exact
operation through held signing, handoff and result release.
Reuse the local author index, P035 journal and private execution
origin. In PP03 seal the verified opening fact at first issue.
Renew before any publication after exchange erasure. Test the
missing witness and a rolled-back index. In PP07 recover the
original durable T0 for publication checks. Replay TW04 and test
an exclusion between decision and commit. Repeat with the fresh
decision after the cut and vary only the submission bit.
Bind the origin at the ordinary producer before sealing.
Test every worker through the participant owner, including
reconciliation and stop. A guard only at POST misses disclosure
and adoption. Do not select operator storage on recovery.

Use the same traces for a pure owner decision and the host.
Change only the operation reference, enrollment, activation,
receiver or grant. A missing comparison must expose a failing
control. Show a fresh authorized read after logout without
restoring the return key. Replay WC03/06/09/10/11 and demonstrate
both WC01 directions with independent receivers before release.

#### Current standing and closure (DOK-05 candidate) {#whisper-standing}

Reuse the admitted projection and per-epoch evaluator with the
[P015-019 standing checks](../../40-proposals/015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#standing).
Keep pending input outside the admitted inventory. Exercise SC04–05
and SC08 at each consumer, including retraction and correction on
restore. Use SC02–03 and SC06 for missed publications, lost
instructions and historical replay. Compare idle and active
traffic under SC07, including delayed and absent finals. Check
correction before the atomic issuer write and after it but
before publication. Expect no new exclusions in the first case
and both in the second. With the first mapping impossible
after erasure for a required instruction, expect no final
through the last opportunity. Contrast a lost pending request
with a lost reply after commit. On proved mandatory coverage
and issuer order only the latter adds exclusions. Detect a
completeness statement that distinguishes a lost empty batch
from one with only a pending request. Test the corresponding
N17 inference. Under [proposed V5](../../40-proposals/112-nymosium/alpha-baseline.md#r4-closure)
distinguish local loss from unavailable closure. At 86701 or
87001 according to the schedule verify that no unpublished
aggregate survives. Report a gap even on a correct refusal.
Restore a lost store separately from initial contact. Test the original
900-second bound across the epoch change. Keep SC01 issuance out of
the reader's view. These checks remain open for WB06/08 and
WC04/05/08/11.

#### Accountable route checks (DOK-03 candidate) {#whisper-routes}

Exercise [WR01–WR08](../010-anon/whisper-accountable-routes.md#acceptance)
with one participant per node. Compare the shared pool with a route
that reaches only the two fronts of one issuer. Check scheduled
discovery and return evidence in the common public fetch. Include
readers without nyms and verify that loss of a route proof causes
no separate lookup. Compare the first intermediary's
view with public times. Replay WR08 with selective delays on
the private and public paths separately. Also lose both public
copies at one reader's access link. Check that the other reader
can still use current status and report the residual inference
to P112 under N17. Charge both public transfers on each round,
including under single-path loss.
Require both paths at admission. Detect cancellation of the
other request on first success.
Read status from the verified local cohort
view. Check foreground requests, background refresh and
restored watches for a direct issuer contact or a matter-specific
fetch. Pair zero direct attempts with a positive protected return
and timely verified use. Preserve the earlier family's behavior
only on its own admitted path.

#### Exchange migration checks (DOK-02 candidate) {#exchange-families}

Pin the [XF01–XF08 catalogue](../../40-proposals/015-nym-certificates-and-renewal-baseline/private-exchange-families.md#acceptance)
at both ends. Test old bytes and lost replies before enabling a
writer. Share closed row selection across preview, signing, dispatch
and recovery. Cut over new conversations together by cohort and
round. Exercise later phases on the pinned rows. At the receiver
race both formats against one operation history, including restore
without one store. Keep permission checks with each owner. For WB09 run
ordinary issuance, Gate B and all four ADC cells with their own
witness classes. Keep the new path isolated until qualification.

#### Private coordination after Alpha {#private-coordination}

| Work item | Status | Evidence / remaining work |
| --- | --- | --- |
| [P013-COORD-001](../../40-proposals/013-whisper-social-signal-exchange.md#private-coordination) in H | deferred | Supply the [negative controls](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#execution) for MV2, MV3, HC02 consent and HC08 scores. Keep emission, signing and delivery of the exact pair out of P112-027. No change to M4, v2 or ADC. |
| [P013-COORD-002 r1](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#participation-command) in H | deferred | Supply the independent case-command histories for [HI01 and HC](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#participation-review). Test replay across exclusion, delayed authority evidence, both orders at 300 and 454, same-original floods before authentication, free redundant refusals, expiry under both witness plans, offline refresh, visible retractions, shared and separate controllers, inference from final silence under the [HC08 consent distributions](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#inference), audience polling, expiry and restore. Keep live signing and transport disabled pending review. |

**[P112-025 r2](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#action-tests),
design only.** Keep three deferred owner tasks for P112-027.
For [HF01–HF08](../../40-proposals/112-nymosium/hidden-use-finite-experiment.md#acceptance)
pin the P013 derivations before comparison. Start with ADC-014
after the [P015-017](../../40-proposals/015-nym-certificates-and-renewal-baseline/independent-release-authority.md#returns)
and [P035-023](../../40-proposals/035-agora-topic-addressed-record-relay/independent-release-verification.md#returns)
reference reviews. Reuse fixture formats and ordering vocabulary.
Derive the reference logic and observer views without
calling the P112 candidate. Preserve disabled and missing arms.
Return per-profile and joint records. A deferred reference blocks
only the cases that depend on it.

| Work item | Status | Evidence / remaining work |
| --- | --- | --- |
| P013-COORD-003 | deferred | Reuse the private case order and withdrawal reserve with new invitation terms. Test one witnessed action or silence, fixed policy link, no threshold record, stable retries, interruption cost and independent membership. |
| P013-ADC-013 | deferred | Test one applicable permission, K against all audience entitlements independently of drafts, one comparison at N + 1, one draw for all K places, fixed batches even without requests, competing drafts on two devices, cancellation checks after D and after restore, hidden opt-in under HI01 and scheduled private retrieval. Exercise fresh publication with and without a prompt. No executor access. |
| P013-ADC-014 | deferred | Use [E order](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order), ER01–ER08 and EP01–EP08. Reuse ADC-011 transitions with the independent publication predicate. Test both modes, loss of authority, withdrawal order, two offline readers and exact retry. Reject content predicates and selection by suggestions. Keep build findings before preflight separate from HP04, HP07 and HR06 observations. |

Keep both suggestion decisions out of the v2 projection and
release journal. Supply independent reference inputs for
[MS01–MS07](../../40-proposals/112-nymosium/private-threshold-counting.md#suggestion-tests).
Apply MS02 and request probes only to reminders.
Reuse the existing order and expiry checks for isolated intake,
a single due reservation and two equally final dispositions.
Model a withdrawal with ambiguous local order separately from
missing coverage. Verify delivery retries without re-evaluation,
witnessed settlement before point erasure and separate closure.
Use [the HA assignments](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#action-map)
for recovery, observer comparisons and utility. Derive the
cut, atomic disposition and observable delivery separately.
Inject failures on either side of the witnessed commit.
Compare cancellation at 471 with an idle witness update.
Require cover on stale evidence, including two agreeing restores.
Match recipient volume as well as scheduled opportunities.
Count pending prompts lost during a witness outage separately
from the settled decision. For HA05 and HA08 use confirmation
as the baseline and derive both outcomes from ADC-014.
No implementation evidence transfers from r1.

The [P112-029 trial](../../40-proposals/112-nymosium/hidden-use-protected-experiment.md#acceptance)
and [P104-033 review](../../40-proposals/104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#acceptance)
remain `todo`. Their revision 1 plans and shared manifest were
frozen for design on 2027-01-01. Nominate an isolated candidate. Pin the
[shared manifest](../../40-proposals/112-nymosium/hidden-use-protected-experiment.md#manifest)
and the P112-027 decision at `e28ab600`. Start calibration only
after a valid run with a finite pass in scope, the applicable
owner reviews and a favorable preflight. Clear controls separately
under the [case assignments](../../40-proposals/112-nymosium/hidden-use-protected-experiment.md#case-split).
Keep exact frequencies and synthetic loss totals in the model.
Register later scopes on new manifests. Link each applicable
route to its HI01 scope. Check duration and physical capacity
before clearance. Keep failed attempts in the same error budget.
Stop affected work on revocation. Use separate fresh campaign
inputs. Reuse typed transitions and replay fixtures
without sharing P013 decision logic with the candidate.

Compare actual presentations, witness traffic, timing, load and
recovery. Identify the earliest changed event within the original
retention limits. Test a new retry, correlated delays and an
observer-visible diagnostic label. Check the protected fold
before D even with suppressed oversight. Require P112-017 review
before using equality tags across retries, comparing endpoints or
holding a residual bin between exchanges. Apply the [silence bound](../../40-proposals/112-nymosium/hidden-use-protected-experiment.md#silent-draws)
and healthy comparisons when no second recipient can confirm action.
Compare observed receipt rates. Keep the two lost prompts in
the positive HA08 reference separate from a measured absence.
Respect expiry in the instruments too. Supply HP01–HP07 for
independent assessment and attach HR08 before closing HP08.
No result changes S011 capability status or authorizes collection
of user behavior.

**Reference behavior for the r1 controls, 2026-12-31.**
Use the procedures below to derive synthetic observations.
Do not implement the rejected pair. Execute shared mechanisms
only where r2 uses them, under the r2 rules.

Reuse the typed case transitions, durable acceptance and checkpoints
of [the case authority](../../40-proposals/013-whisper-social-signal-exchange/private-case-continuity.md#one-case-authority).
Order private commands against case closure without changing
the audience head. Reserve withdrawal and replay resources per
original. Use a separate budget to check signatures and scope.
Test overload after restart. Refuse redundant opt-ins from command
history alone. Check immutable terms across refresh.
Check the closed roster and apply the opt-in cap using protected
P015 source equivalence. Keep raw commands out of the comparison.
Use S026 for the dedicated command. Exercise the private exchange
without exposing the choice to the issuer or triggering a callback.
Confirm permission coverage through acceptance across stores.
Verify continuity of the counted representatives and their
permissions without disclosing the set. Withhold on every visible
retraction in scope between evaluation and acceptance. Compare
against private withdrawal and a new report. Check consent, request
and transport erasure separately from pair recovery. Reproduce the
r1 counterexamples separately from any exposure measurements.

1. Use `node:whisper-core/src/contextual.rs` and the existing
   P015 contribution rules as a clear test reference. Apply the
   coordination filter and private exclusions before deduplication.
   The H adapter consumes the [purpose-bound decision](../../40-proposals/112-nymosium/private-threshold-counting.md#purposes).
   Never synthesize `EpochSourceBasis`, a count or representatives
   from `met`. Keep the existing clear path isolated.
2. Verify the schedule at final admission, including the exact tick
   or the single private draw per round after its last intake.
   Check both time margins. Compare [booking calendars](../../40-proposals/112-nymosium/private-threshold-counting.md#booking-calendar).
   Order whole schedules by independent priority. Serialize withdrawal
   with admission and carry epoch usage across round closes. Apply
   [retention changes](../../40-proposals/112-nymosium/private-threshold-counting.md#shortening)
   to their own scope. Withdrawal of a pending ADC request cannot
   stop coordination bookings. Require evidence of final admission
   after recovery. Keep pending checkpoints inside admission.
   Check projection authority limits directly. Keep [ADC author proofs](../../40-proposals/112-nymosium/private-threshold-counting.md#author-quota)
   and spent serials outside coordination.
   Check the entire witness sequence for every permitted assignment.
   Enforce applicant and context limits, ADC capacity protection
   and one immutable assignment across restarts. Reject an appended or
   shifted check or selective cancellation before reservation.
   Reserve once across replicas before MPC.
   Reuse the admission owner's durable ordering and recovery.
   A spent opportunity and a committed pair are different facts.
   Bind the first to its fixed inputs and expire it under the
   [decision rule](../../40-proposals/112-nymosium/private-threshold-counting.md#inputs).
   A signing retry, lost reply or changed nonce cannot buy a new
   observation. Apply the [r1 schedule](../../40-proposals/112-nymosium/private-threshold-counting.md#opportunity)
   and [MV3 review](../../40-proposals/112-nymosium/private-threshold-counting.md#joint-inference)
   before reservation. An interrupted reservation spends that point.
   Account for interruptions once under [independent review](../../40-proposals/112-nymosium/private-threshold-counting.md#availability-review).
   Admit peak padded demand and reserve time for the complete
   witness plan and verified tally update before point erasure.
   Compare a required owner omission after a positive result with
   a lawful stop. Keep the phase and bit out of the totals.
   Verify the final close separately for each purpose, including
   empty partitions. One pair contributes one cohort unit.
   Test [missing and invalid shares](../../40-proposals/112-nymosium/private-threshold-counting.md#contribution)
   against independent delivery evidence. Preserve any coverage gap
   through the protected review. Keep acceptance evidence separate
   from channel logs. Erase witness gaps and follow-up by the tally
   cutoff. Neither can supply evidence to P113.
   Keep points, interruption evidence and totals out of the public
   change feed. A timeout alone identifies no culprit.
   For [P112-026](../../40-proposals/112-nymosium/private-reconciliation.md#acceptance)
   run PR06 against a lost request and a proven owner omission.
   Compare the revision fence in `commit_inner` and the bounded
   `sweep_existing` pass in `node:whisper-case-service/src/store.rs`
   and `retention.rs` respectively. Test rollback and missed erasure
   deadlines independently. Reuse the recovery rules without copying
   case events into the tally.
3. Reuse projection signer selection and pair assembly from
   `node:whisper-authorship/src/aggregate.rs`. Fix the two logical
   IDs, authority, scope, audience and public proposal fields in
   a pair intent before proving success. Omit the proof, final
   content addresses and derived back-reference from this intent.
   Bind the proof to this intent and the required cut. The
   evaluation time belongs to the preparation. Acceptance time
   comes from the owner's commit. Neither a later signature nor
   delivery can supply that time.
4. Reuse `node:agora-relay-sqlite/src/contextual/aggregation.rs`
   for the revision check and durable first-emission boundary.
   Prepare outside the write transaction. Inside it check the
   [P015 fence](../../40-proposals/015-nym-certificates-and-renewal-baseline.md#h-coordination)
   and both unclaimed slots. Claim both in one transaction with
   a conditional acceptance binding intent, signer, decision
   evidence and journal position. Check [r1 coverage](../../40-proposals/112-nymosium/private-threshold-counting.md#input-coverage)
   and record the time and order needed for [offline evidence](../../40-proposals/112-nymosium/private-threshold-counting.md#commit).
   Fence competing writers until the witnessed prefixes resolve
   acceptance. If the time bounds cross a required boundary, defer
   without accepting the pair. Withhold delivery while evidence
   is incomplete. Finalize the receipt only on verified acceptance.
   Pin exact recovery bytes under the [record limits](../../40-proposals/112-nymosium/private-threshold-counting.md#retention).
   Reuse the transaction boundary only. The existing evaluation
   persists membership and counts, which H cannot supply.
5. From that receipt finalize the exact threshold draft first,
   then link the proposal to its record ID. Persist the pair
   before signing or delivery. Run signing and network calls outside
   the transaction. Recovery uses only the accepted inputs or
   saved bytes. Never issue another query. Verify the same intent
   from the signed pair. Require explicit version pairing at Schema
   Gate, relay and UI. Block room actions on a partial pair. Missing
   or inconsistent durable history blocks another claim. Never
   reopen on restore, policy refresh or key rotation.
6. Keep a separate H read view. Return only permitted historical
   pair references and proof verification status. Omit
   `current/sources`, `last-evaluation`, membership digests, links
   to contributing records and a live threshold Boolean. Do not
   populate the v2 projection or membership-change journal from H
   results. Check `current_view.rs`, `result_changes.rs`, event
   streams, UI, logs, exports and recovery. No read can evaluate
   the predicate or distinguish a failed check from an idle round.
   Cover the [consumer inventory](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers),
   including Layer 7. A historical pair cannot authorize promotion.

### Association-room lifecycle

#### Association-room transport and replication decision

Status: accepted for post-MVP implementation.

An association room MUST NOT be modeled as a room that lives on one Agora
server, Matrix room, or any other single transport host. The room's source of
truth is a verified, append-only room event log. Local room state is a
projection rebuilt from signed room events that may be fetched from multiple
replicas.

Implications:

- Association-room servers, Agora relays, Matrix mailbox rooms, and object-store
  fetch surfaces are carriers or caches, not semantic authorities.
- Future room artifacts should be shaped as signed events such as
  `association-room-event.v1`, `association-room-message.v1`,
  `association-room-membership.v1`, and
  `association-room-moderation-event.v1`.
- Room messages and lifecycle events should be transported through Artifact
  Delivery so the same idempotency, retry, admission, route policy, and
  operator trace machinery applies to room traffic.
- Multi-Agora availability should be achieved by fanout to several Agora relay
  targets and by read-side merge of verified events from several replicas.
  A relay outage must not redefine room state.
- A replica may advertise bounded retention, for example "last N days" or
  "last N events". It MUST expose a compact retention/status view that tells
  clients where the retained log starts and how many room events are currently
  available, so operators can distinguish a complete room history from a
  bounded window.
- Privacy remains `private-correlation`: Agora-visible room data should be
  encrypted envelopes, opaque refs, or minimal metadata. Plain room transcripts
  do not belong on public Agora topics.
- Membership and moderation consequences must be derived from signed room
  events plus current membership/capability policy, not from the server that
  happened to deliver an event.
- Events that continue an exchange should carry both the predecessor event id
  and the predecessor digest. This is a per-thread or per-lineage integrity
  link, not a global linear blockchain for the whole room. It lets a receiver
  prove that a reply chain is complete within the retained window or up to a
  known checkpoint, and detect missing, substituted, or reordered predecessor
  events. If a predecessor falls before a replica's retention boundary, the
  replica should report the lineage as pruned rather than complete.

The initial implementation may start with best-effort fanout and local retry.
Stronger `k-of-n` write visibility, per-epoch room keys, and richer replica
selection are later hardening layers.

| Work item | Status | Evidence / remaining work |
|---|---|---|
| Decide module ownership: Whisper proposal semantics vs dedicated association runtime | partial | Whisper owns proposal semantics; `agora-projections` now owns the first local association-room read model and lifecycle fact seed. Dedicated room/case-management runtime remains later work. |
| Define room lifecycle facts | partial | `association-room-proposal.v1` exists; Node now persists bounded local `association_room_lifecycle_facts` for room state transitions with FK-backed proposal references. Richer room/case facts remain pending. |
| Invite/accept/reject/expire transitions | partial | Node now exposes minimal operator-driven transitions using the `whisper-core` FSM, with authenticated actor binding and path/request bounds on the operator control route. Enrollment UX and expiration scheduler remain pending. |
| Define association-room signed event log and replica model | not-started | Decision accepted above: room state is a projection over verified signed events from multiple carriers, not a server-hosted room. Event schemas and runtime are pending. |
| Transport room events through Artifact Delivery | not-started | Required so association-room traffic reuses AD idempotency, retry, route policy, admission, and trace machinery. |
| Multi-Agora fanout and read-side merge | not-started | Required to avoid a single Agora relay as room availability/source-of-truth bottleneck. |
| Replica retention and log-range status | not-started | Replicas may keep bounded windows such as last N days or last N events, but must expose retained-log start and event-count status so clients can reason about completeness. |
| Per-thread predecessor id + digest links | not-started | Message/continuation events should link to predecessor event id and digest for lineage integrity without imposing one global room chain. Completeness is scoped to retained windows or explicit checkpoints; older missing predecessors must be reported as pruned. |
| Moderation/witness policy data | not-started | Required room/runtime policy work. |
| Room transcript/storage classification policy | not-started | Required before real case-management rooms. |
| Operator/user UI for opt-in enrollment | partial | Operator HTTP API can transition proposals into rooms; full user enrollment UX is not built. |
| Close/leave/retention semantics | partial | The FSM supports close/leave and Node persists transitions; retention policy and room transcript storage remain pending. |
| Acceptance proving no automatic human enrollment from threshold/proposal | done | M4 threshold/proposal smoke stops at proposal state. |

### Monus/Sensorium production sources

| Work item | Status | Evidence / remaining work |
|---|---|---|
| Source-class validation in `whisper-core` | done | `direct-user`, `pod-user`, `operator-observed`, `derived-local`, `monus-derived`, and `monus-sensorium-derived` are parsed. |
| `monus-derived` draft submission contract | not-started | Monus remains planned/partial; no production handoff runtime. |
| `monus-sensorium-derived` evidence requirement for Sensorium host capability at author time | partial | `whisper-intake` now requires a source evidence ref before publishing `monus-sensorium-derived` candidates. Live Sensorium evidence verification remains pending. |
| Protocol-visible evidence refs, schema sync, and schema-gate fixtures if needed | not-started | Add only when evidence refs become wire-visible. |
| Stricter review defaults for machine-derived signals | not-started | Needs Whisper intake policy/UI work. |
| Help-mode/emergency diversion policy | partial | `whisper-intake` now fails closed for Monus-derived candidates that indicate help-mode diversion. Full emergency/help workflow remains pending. |
| Preserve source class through candidate and public signal metadata | partial | Content schema/core can carry it; complete source integrations remain pending. |
| UI indicators for machine-derived and sensor-informed drafts | not-started | Product/UI work. |

### Public-gossip promotion

| Work item | Status | Evidence / remaining work |
|---|---|---|
| Promotion proposal fact from room/case state to `public-gossip.v1` draft | partial | Node now stores explicit public-gossip promotion drafts from accepted association rooms with bounded opaque lineage refs. Publication remains a separate act. |
| Approval policy: participant quorum, moderator approval, or local governance policy | not-started | Required before promotion runtime. |
| Final redaction review at promotion time | not-started | Required before `public-gossip.v1` publication from rooms. |
| Publish `public-gossip.v1` only as a separate explicit act | done | Story/Solution semantics forbid automatic threshold/proposal promotion. |
| Lineage refs to threshold/proposal/room decision without leaking private rumor text | partial | Promotion drafts now persist opaque lineage refs. Schema-level public promotion artifacts and tombstone semantics remain pending. |
| Refusal, withdrawal, and tombstone semantics | not-started | Required public-gossip lifecycle work. |
| Acceptance proving threshold/proposal does not automatically emit public gossip | done | M4 smoke asserts threshold/proposal stops below public gossip. |

### Artifact trace statements

| Work item | Status | Evidence / remaining work |
|---|---|---|
| Separate `whisper-trace.v1` from `signal/polarity` | done | The trace is a separate content contract and record kind; `problem` and `idea` remain social-signal polarities. |
| Digest-only and consent-bound inline shapes | done | Canonical schema and positive/negative examples cover dispatch, held-artifact, forbidden inline-without-consent, forbidden content in digest-only mode, and routing hop bounds; inline content is capped at 32 KiB, the extensions namespace at 8 KiB, and the full trace JSON at 128 KiB. |
| Exact inline digest and byte-length verification | done | `whisper-core` transiently decodes bounded inline bytes, enforces the 32 KiB cap, and rejects digest or size mismatches before signing or admission; read models retain metadata only. |
| Digest privacy and classification preflight | done | Pure validation emits stable `digest-linkable` and `digest-may-be-guessable` findings. Authoring and inspection surfaces expose those findings without treating digest-only disclosure as anonymity. |
| Agora ingress schema/disclosure gate | done | `schema-gate` registers the trace family; Agora accepts only the conventional public topic and public/federated posture, rejects private traces, and projects metadata without feeding signal threshold/association state. |
| Sender-host consent authority | done | Inline authoring resolves an active one-time operator consent bound to the exact canonical intent digest, subject, capability, requester, scope, and expiry; the opaque `consent/ref` alone grants no authority. |
| Operator/user trace authoring and inspection UI | done | Whisper Intake exposes consent and publish forms with digest-only defaults plus bounded metadata list/detail views. Raw inline content is transient and absent from the read model. |
| Idempotent authoring and bounded local retention | done | SQLite atomically reserves each `(idempotency/key, request digest)`, conflicts while a publish is active, replays completed results, permits retry only after failure, and prevents one-time consent reuse. Metadata-only trace rows are pruned under a 30-day default retention window at startup and on writes. |
| AD/INAC private trace acceptor smoke | done | Story-005 sends a private/direct trace through the existing AD/INAC carrier, verifies the signed Agora envelope and exact topic/scope, asserts `inac-direct` rather than local fallback, and proves the private record is absent from the Agora projection. The public trace analogously asserts `agora-publish`; the same smoke guards the pre-existing private signal path. |

Implementation order is contract-first and refusal-first:

1. add pure base64 decode, decoded-size, and SHA-256 verification without I/O;
2. resolve sender-host consent and classification policy for the exact candidate;
3. register `record/kind = "whisper-trace"` and
   `content/schema = "whisper-trace.v1"` at Agora authoring/ingress boundaries;
4. add the metadata-only read model while keeping inline bytes transient;
5. bind private/direct acceptance to the existing AD/INAC carrier;
6. expose bounded authoring/inspection UI and run public plus private carrier
   smoke tests.

## Architectural posture

Whisper is **not** a transport; it is a **content family plus an
authoring/reception pipeline** that rides on two distribution surfaces:

1. **Agora** (proposal 035) — for `disclosure/scope` values other than
   `private-correlation`; topic convention:
   `ai.orbiplex.whispers/<topic-class>` (proposal 046).
2. **INAC** (proposal 042) — for `private-correlation`, for
   `routing/profile = direct`, and for any scope the participant
   prefers to keep off a public substrate.

The wire format on both surfaces is the **same** signed
`agora-record.v1` envelope; only the transport and the addressable
scope differ. The `whisper-signal.v1` schema validates only the
content body — identity, authorship, timing, and routing key live in
the envelope.

## Invariants that cross layers

These must be identical wherever they appear. If they drift between
layers, pseudonymous authorship, cross-surface verification, or
threshold detection will silently diverge.

1. **Envelope-vs-content split.**
   - `whisper-signal.v1` validates the content body **only**.
     `required` starts with the const discriminator
     `schema: "whisper-signal.v1"`.
   - All identity, authorship signature, nym certificate reference,
     authoring timestamp, record id, and topic routing key are
     envelope concerns (proposal 035 §3).
   - Any implementation that re-introduces `signal/id`, `created-at`,
     `sender/*`, `rumor/nym`, `auth/nym-certificate`, or
     `auth/nym-signature` into the content body is regressing this
     split and MUST be rejected at review.

2. **Signing domain.** `AGORA_RECORD_DOMAIN_V1 = "agora.record.v1"` is
   the sole signing domain for whisper envelopes. The signing key is
   the author's when `author/participant-id` begins with
   `participant:did:key:…`, and the nym's when it begins with
   `nym:did:key:…`. No separate whisper-specific signing domain.

3. **Pseudonymity is an envelope property.** Pseudonymous whispers
   are expressed in the envelope through:
   - `author/participant-id = "nym:did:key:…"`,
   - `author/nym-certificate-ref` pointing at a
     `nym-certificate.v1`,
   - envelope `signature` made by the nym private key.

   The attestation-gate (proposal 041 §5) is the single authority
   that validates nym certificates and enforces council/scope
   policy. Whisper code does not re-implement this check.

4. **`disclosure/scope` as distribution-surface selector.**
   - `private-correlation` → INAC direct exchange.
   - `federation-scoped`, `cross-federation`, `public-aggregate-only`
     → Agora.
   - Public Agora deployments SHOULD refuse `private-correlation` at
     ingest (proposal 013 §Distribution note on intentional SHOULD);
     closed federations MAY relax. The rule lives in each relay's
     ingest policy, not in whisper code.

5. **Transport-identifier separation.** `sender/node-id` and
   `sender/federation-id` are peer-session concerns; they MUST NOT
   leak into the signed content body or the envelope. Transport
   identity and authored identity are distinct axes.

6. **Byte-identical envelopes across surfaces.** A whisper authored
   for INAC delivery and later promoted to Agora (threshold crossing,
   §Layer 7) MUST carry the **same** envelope bytes. No re-signing
   on surface migration; `record/id` is stable.

## Historical build plan (Layers 0–8) — NOT authoritative for current status

> **Read this before trusting any status below.** The per-layer tables in
> Layers 0–8, the "Open decisions blocking implementation", and the
> "Recommended commit order" are the **original greenfield build plan** kept for
> historical sequencing. Their `❌ not started` / `🟡` / "new crate" markers are
> **stale and contradict the current status and the post-M4 tracker above**,
> which are authoritative. Examples of layer statuses that are now wrong:
> `whisper-core` exists (it is not a "new crate" suggestion and is consumed by
> the privacy preflight), `whisper-signal.v1` is done, the threshold/proposal
> path and projection-authority emission are implemented, `whisper-intake` is a
> built supervised middleware, and the outbound-privacy resolver is wired. Do
> **not** re-plan or re-decide from this section; use the *Current
> implementation status* and *Post-M4 productization tracker* sections as the
> source of truth. This section should be pruned or folded into the tracker on
> the next pass; until then, treat every status marker here as historical only.

## Layer 0 — JSON Schemas

Canonical schemas (historical shape — inline statuses removed as stale;
this lists schema *shape and purpose*, not build state, which lives in
the Post-M4 tracker above):

- `whisper-signal.v1` — content body (content-body-only after
  proposal 013 Next Action #7).
- `whisper-interest.v1` — interest registration artifact for
  threshold detection (fields and lifecycle are an open decision,
  see §Open decisions).
- `whisper-threshold-reached.v1` — aggregate notice after threshold
  crossing.
- `association-room-proposal.v1` — bootstrap artifact for opt-in
  association rooms.
- `nym-certificate.v1` — reused from proposal 015.
- `agora-record.v1` — reused from proposal 035.

Publication: schemas are served through the daemon's schema surface
(same style as `key-delegation`). Schema names are stable; surface
(Agora vs INAC) is not encoded in the schema id.

### Status

_Per-component status table removed as stale — see the Post-M4
productization tracker above for authoritative status._

## Layer 1 — Kind registration

Whisper must be registered as a first-class kind in every substrate
that carries or stores it.

_(Status columns removed as stale — see the Post-M4 tracker above.)_

| Where | What to register |
|---|---|
| Agora kinds table (proposal 035 §3) | `whisper-signal.v1` + topic convention for `ai.orbiplex.whispers/<topic-class>` |
| Agora kinds table | `whisper-durable.v1` for threshold-promoted whispers |
| Artifact Delivery inbound acceptor for INAC-carried private/direct artifacts | `whisper-signal.v1` acceptor + authorization modes allowed |
| Memarium observe rules | capture envelope byte-identically + action-trace for whisper lifecycle |

## Layer 2 — Envelope builder and canonicalization

One authoring primitive that produces a signed `agora-record.v1`
envelope from validated whisper content:

```
build_whisper_envelope(
  content: WhisperSignalV1,            // schema-validated
  author: ParticipantOrNym,
  nym_cert_ref: Option<NymCertRef>,    // required when author is Nym
  topic_key: Option<String>,           // Some("ai.orbiplex.whispers/<topic-class>") for Agora, Some("private/<name>") for INAC
  authored_at: DateTime<Utc>,
  signer: SigningService,              // proposal 037
) -> Result<AgoraRecord, WhisperEnvelopeError>
```

Responsibilities:

- JCS canonicalization of the unsigned envelope,
- `record/id = sha256:<base64url-no-pad(sha256(canonical_bytes))>`,
- signature in `agora.record.v1` domain using the author's or nym's
  private key via the signing service,
- verification that the signer's returned `key_public` binds to
  `author/participant-id` (same hard-check rule as `agora-core` sign
  adapter, proposal 035 impl §Layer 1),
- population of `record/id`, `signature.value`, and
  `author/nym-certificate-ref` when applicable.

Crate placement suggestion: `node/whisper-core` (new crate), modeled
on `agora-core`'s sign adapter but specialized for whisper content
validation and the nym-or-participant authorship choice.

### Status

_Per-component status table removed as stale — see the Post-M4
productization tracker above for authoritative status. (Note: the
canonicalization, `record/id`, and signing responsibilities described
here are realized in the `whisper-core` crate; the "golden vectors"
testing note still stands as future work.)_

## Layer 3 — Authoring flow (whisper-core)

The authoring pipeline turns raw rumor input into a publish-ready
envelope. Stages:

1. **Intake** — from a direct user, pod-user, operator observation,
   derived-local producer, Monus, or Monus+Sensorium (mapped to
   `source/class` enum).
2. **Redaction and idiolect flattening** — bounded local workflow,
   sanitizes text before publication (proposal 013 Must-Implement
   §Rumor Intake and Publication). Output is the value that lands in
   `signal/text`.
3. **User approval** — MUST be explicit before publication; no
   silent publishing. Approval is a Memarium action-trace entry.
4. **Content validation** — against `whisper-signal.v1`, including
   the `allOf` routing consistency rules.
5. **Envelope building** — §Layer 2.
6. **Distribution-surface selection** — §Layer 4.

### Status

_Per-component status table removed as stale — see the Post-M4
productization tracker above for authoritative status._

## Layer 4 — Distribution routing

Policy router chooses the outbound path per whisper:

```
route_whisper(envelope, content) =
  match (content.disclosure_scope, content.routing_profile):
    ("private-correlation", _)        → INAC::push(…, inac.invitation passport)
    (_, "direct")                     → INAC::push(…)
    (_, "relayed" | "onion-relayed")  → Agora::publish(topic = envelope.topic_key)
```

> **This pseudocode does NOT reflect the implemented routing.** The
> production model is `whisper-core::resolve_outbound_privacy`
> (`OutboundPrivacyDecision::{Route, Refuse}` + `RoutabilityState` +
> relay capability evidence), which is strictly richer than this
> `(disclosure_scope, routing_profile)` match — the match models no
> relay evidence at all. Do not copy this block as a contract; read it
> only for the failure-mode prose below, which remains accurate.

Both paths share the same envelope bytes. The router also enforces
`routing/failure-mode`:

- `soft-fail`: if the selected surface is unavailable, downgrade per
  policy (e.g. publish as `whisper-durable` on Agora only after the
  operator-configured soft-fail rule allows it),
- `hard-fail`: refuse to publish at all rather than leak through an
  unapproved surface.

### Status

_Per-component status table removed as stale — see the Post-M4
productization tracker above for authoritative status (routing and
`routing/failure-mode` enforcement are realized in `whisper-core`)._

## Layer 5 — Reception

Receiver-side ingest is split across the two surfaces but uses the
**same** attestation-gate (proposal 041 §9).

### Agora ingest (public whispers)

- Topic ACL (proposal 035 §5) evaluates before persistence.
- Attestation-gate (proposal 041) validates:
  - `nym-certificate` presence and scope when
    `author/participant-id` is `nym:`,
  - `disclosure/scope` against relay policy (public deployments
    SHOULD refuse `private-correlation`; enforcement is per-relay
    ingest policy),
  - rate budget per author and per topic,
  - any deployment-specific predicates
    (`nym_council_in`, `pseudonymous_authorship`, etc.).
- Accepted records: subject-index update, SSE broadcast, Matrix
  federation bridge.
- Memarium write on the receiver's side (if the receiver is a
  subscriber).

### INAC ingest (private whispers)

- Same attestation-gate (one verifier + one cache across surfaces).
- Authorization source: typically `inac.invitation` passport for
  direct delivery, or `whisper.receive` general passport for
  subscribers known to the sender.
- Memarium write is the primary side effect; there is no public
  index.

### Status

_Per-component status table removed as stale — see the Post-M4
productization tracker above for authoritative status. The
attestation-gate, shared passport cache, nym-certificate resolver, and
ingest-predicate grammar remain design targets; the predicate grammar
is an open decision in proposal 041 (see §Open decisions)._

## Layer 6 — Memarium integration

Memarium is the local authoritative archive for every whisper the
node authored or received (proposal 013 §Distribution →
§Memarium as local storage).

Concerns (status tracked in the Post-M4 tracker above, not here):

- Store envelope byte-identically (author and receiver) — Memarium has
  the byte-identical storage primitive; a whisper-specific observe rule
  is still a design target.
- Action-trace for whisper lifecycle (draft, redact, approve, publish,
  forward, interest-count, threshold-crossing).
- Per-whisper privacy policy (replay, forward, expose) — a new policy
  class.
- Indefinite self-custody default for own whispers (inherited from
  proposal 040 §4).
- Retention policy for received whispers (receiver's own choice) —
  generic Memarium retention applies; whisper-specific defaults unset.

## Layer 7 — Threshold detection and durable promotion {#layer-7-threshold-detection-and-durable-promotion}

From proposal 013 §5: when enough whispers correlate on
`topic/class` + `context/facets`, the signal may be promoted to
durable public presence as `whisper-durable.v1`.

Components (status tracked in the Post-M4 tracker above, not here;
note that `whisper-core` already carries threshold/promotion primitives
such as `threshold_ids` and `public_gossip_*`):

- Local correlation index over `topic/class` + `context/facets`
  (computed from Memarium).
- Threshold policy (count, time window, per-federation variance) — a
  policy decision, not protocol.
- `whisper-interest.v1` registration flow (schema also pending).
- `whisper-threshold-reached.v1` emission on crossing.
- Explicit consent step before durable promotion (013 §6).
- `whisper-durable.v1` content schema.
- Agora kind registration for `whisper-durable.v1`.
- Cross-surface migration (same envelope bytes, different surface;
  §Invariant 6).

## Layer 8 — Source integrations

_(Status column removed as stale — see the Post-M4 tracker above.)_

| Source | Integration contract |
|---|---|
| Direct user (compose UI) | Node UI composer → whisper-core intake adapter |
| Pod-user | Pod → daemon whisper submit endpoint → intake adapter |
| Operator-observed | Operator middleware → intake adapter with `operator-observed` source/class |
| Derived-local | Local producer → intake adapter with `derived-local` |
| Monus | Monus host capability → draft producer → intake adapter with `monus-derived` |
| Monus + Sensorium | Sensorium → Monus → intake adapter with `monus-sensorium-derived` |

## Open decisions blocking implementation

These must be resolved (short decisions, not full proposals) before
Layer 1+ can be built coherently.

1. **Topic-key convention for Agora whispers.** Resolved by proposal
   046: public/federated whispers use
   `ai.orbiplex.whispers/<topic-class>`. Direct/private
   `private-correlation` artefacts use `private/<name>` while on INAC
   and MUST NOT be submitted to Agora.

2. **Predicate grammar for `disclosure/scope` filtering in
   attestation-gate.** **Resolved 2026-07-03:** the specialised
   `disclosure_scope_in(values)` predicate, not the generic
   `content_field_in(path, values)` — minimal trusted core and fast
   audit of a security gate; any future filter over another field is
   a deliberate, explicit gate-contract change. Canonical record in
   proposal 041 §5.

3. **`whisper-interest.v1` contract.** **Resolved 2026-07-03:**
   counting/deduplication is **per-node with a diversity guard**
   (consistent with P014 per-node rate limiting; threshold policy MAY
   require source diversity — e.g. minimum distinct federations or
   trust tiers — post-MVP to resist single-operator inflation), and
   the artifact is **scope-driven on both surfaces**, mirroring
   `whisper-signal.v1`: `disclosure/scope` selects Agora (signed
   record) vs INAC (private artifact). Fields/lifecycle details land
   with the schema.

4. **`whisper-durable.v1` content schema shape.** **Resolved
   2026-07-03:** **aggregates plus a content-addressed ref** to the
   original `whisper-signal.v1` — the durable artifact stays light,
   content is verifiably linked rather than republished, and text
   redacted under one scope is never re-published under another.

5. **Threshold policy home.** **Resolved 2026-07-03:** **layered —
   per-topic-class defaults in the kind registry with a per-node
   operator override.** Sensible defaults travel with the kind
   definition; the operator keeps the local last word; both layers
   are explicit and auditable. Federation-pack-level tuning was
   rejected as too heavy a change cycle for a tuning parameter.

## MVP boundaries

> **Note:** these are the *original* MVP boundaries, and this section
> sits outside the "Historical build plan" banner above. Several have
> been overtaken by the M4 path in the authoritative status at the top
> (e.g. `whisper-threshold-reached.v1` and `association-room-proposal.v1`
> are implemented for the Agora M4 path). The still-live constraints are
> the design restrictions below; the schema-scope bullet is corrected to
> match the tracker.

Keep these restrictions explicit in both code and docs during MVP:

- one author per whisper; no co-signatures,
- `source/class = monus-sensorium-derived` requires a present
  Sensorium host capability at author time (fail-closed),
- `routing/profile = onion-relayed` is accepted as intent but the
  MVP does not ship an onion-routing realization; requests with
  `hard-fail` + `onion-relayed` on a node without such capability
  MUST refuse to publish,
- threshold detection is local-only in MVP; no cross-federation
  gossip of interest counts. Any future cross-federation interest exchange
  must use Proposal 079 alliance policy as an admission input without replacing
  Whisper's author/disclosure/publication checks,
- durable promotion requires an explicit user consent step; no
  automatic promotion in MVP,
- `whisper-threshold-reached.v1` and `association-room-proposal.v1`
  are implemented on the Agora M4 path (association-room as schema +
  bounded local lifecycle facts; richer room/case facts still pending).
  `whisper-interest.v1` is no longer blocked on a direction decision:
  the per-node counting, diversity-guard, and scope-driven surface choices
  in §Open decisions are resolved; the still-pending work is the concrete
  schema and registration flow.

## Recommended commit order

Each step should leave the tree in a compiling state.

1. **Apply resolved predicate grammar.** Add the specialised
   `disclosure_scope_in(values)` predicate from proposal 041 §5 to the
   attestation-gate implementation and negative tests.
2. **Layer 0.** `whisper-interest.v1` schema using the resolved per-node
   counting, diversity-guard, and scope-driven surface choices.
3. **Layer 2 — envelope builder.** `whisper-core` crate with
   content validator + envelope sign adapter. Golden vectors.
4. **Attestation-gate (dependency, proposal 041).** Cross-cutting
   primitive used by all receivers.
5. **Layer 5 — Agora ingest path.** Whisper-specific predicates
   wired through attestation-gate; Matrix bridge allowlist for
   `ai.orbiplex.whispers/*`. This lets public whispers start flowing.
6. **Layer 4 — router (Agora branch only).** Router that publishes
   to Agora; returns explicit error for `private-correlation`
   until INAC exists.
7. **Layer 6 — Memarium observe rules + action-trace.** Whisper
   lifecycle facts.
8. **Layer 3 — authoring pipeline.** Intake → redact → approve →
   validate → envelope → route.
9. **INAC (proposal 042 impl).** Separate track; see
   `042-inter-node-artifact-channel-impl.md`. When INAC lands, the
   router's INAC branch flips on.
10. **Layer 7 — threshold detection + durable promotion.**
11. **Layer 8 — source integrations** (UI, Monus, Sensorium).

## Testing posture

- **Golden vectors** for `canonical_signed_bytes` and `record/id`
  in `whisper-core/tests/` — one vector per representative
  whisper shape (rumor vs weak-signal; problem vs idea
  polarity; participant vs nym authorship). These vectors are a
  federation-level contract.
- **Round-trip tests** for content-body-only validation:
  `WhisperSignalV1 → JCS → parse → WhisperSignalV1` must be
  byte-identical on re-serialization.
- **Envelope-vs-content regression tests**: assert that none of
  the removed fields (`signal/id`, `created-at`, `sender/*`,
  `rumor/nym`, `auth/*`) appear in the content body after build.
- **Nym-authorship binding tests**: given a nym private key, the
  built envelope must have `author/participant-id` beginning with
  `nym:` and envelope `signature` verifiable against the nym
  public key.
- **Surface-migration tests**: a whisper authored for INAC and
  republished to Agora must pass `record/id` equality.
- **Attestation-gate tests** (shared with proposal 041): reject
  `private-correlation` on a public-deployment relay; accept on a
  closed-federation relay.


### First reviewed Matrix publication and status-cache withdrawal (2026-11-06)

The source-bound Sensorium fixture independently verifies A's private AD
certificate, reviewed protected v3 UI signing and Matrix HTTP 202/public readback.
Its separately pinned campaign reaches 21/131, with 110 missing and identical
ordinary/optimized results. B fails startup before export: status-cache compaction
requires a formerly adopted profile absent from current configuration. C is
reaped; no common-receiver, threshold, complete-PDU or full A/B credit follows.
The earlier SQLite 22/131 retains its separate source and result.

The owner correction validates retained canonical bytes, digest and source links
before withholding unadopted status. It preserves facts and existing budgets,
refuses current use without adoption and restores signature/cursor verification
only on exact readoption. Other adopted profiles can operate and missing
projections can rebuild; corruption remains a refusal. Component regressions
pass and the next v3 conformance selection requires both withdrawal/corruption
assertions. Fresh current-source native/runtime and Matrix qualification remain
open; no historical gate or production adoption is renewed. See
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-FIRST-MATRIX-PUBLICATION-20261106.md`
and `node:daemon/docs/CONTEXTUAL-NYM-CERTIFICATION.md`.


### Scoped reviewed-v3 Matrix first pair (2026-11-07)

Two ordinary reviewed producers and an independent C/D projection form one
verified first pair on Synapse. A separate client and native reader bind every
complete PDU to the original author buffer. The expiry proof reuses persisted
current-view verification because status-only evaluation does not rewrite
membership-change history. Existing phase-1 acceptance retains its original scope;
this scoped v3 checkpoint does not close full A/B or production readiness.

The independently composed campaign verifies **25/131**, with **106 missing**,
and identical ordinary/optimized incomplete results. Runtime/capture Node
`985964ee83` / Orbidocs `2b5ea4fd` and corrected reader Node `d83a9a0f` remain
separately pinned. Both original reader refusals and every source observation are
preserved; no certification/publication retry, production adoption or historical
gate renewal follows. Current implementation evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-MATRIX-FIRST-PAIR-20261107.md`.

### Later 2026-11-07 fixture replica/window checkpoint

The source-bound campaign now verifies **29/131**, with **102 missing**, identically
in ordinary and optimized readers. Exact-predecessor A2 renewal on a distinct
registered node of A's participant retains one source and no first emission at
independent C. A newly started C reads the same signed records after the single
aligned window ends. Runtime `985964ee83` / `2b5ea4fd`, capture `845bf6f7` /
`ca9b73c9` and window reader `fb4301fb` remain separate pins. Earlier source-bound
reports and the original four-PDU scope remain unchanged.

This adds two replica/source-count and two window/history obligations. It does
not qualify certificate-at-boundary, all-producer end refusal, old-node v2 cutoff,
complete public/P082 direct-peer/Room/gossip privacy or full Gate A/B. Production
is not adopted. The remaining fixture matrix and existing parent trackers stay
open; another profile digest does not automatically preserve source continuity.
Current implementation evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-REPLICA-WINDOW-20261107.md`.

### Later 2026-11-07 SQLite/late-receipt checkpoint

The SQLite/late-receipt fixture checkpoint verifies **32/131**, with **99 missing**,
identically in ordinary and optimized readers. One reviewed Harvester v3 owner
completed protected UI preview/sign across restart, SQLite publication (201) and
a signed receipt. A new SDK receiving store first admitted the exact original
author bytes/receipt after certificate expiry plus skew, using the real clock,
and retained its facts across close/reopen. This is not an HTTP import, common
SQLite threshold/room proof, second publication or full Gate A/B.

Runtime `985964ee83` / `2b5ea4fd`, capture `fe7c595e` / `65a4b8a3`, receiver
build `2995a9f7` and final reader `ba4a235b` stay separate. All previous29
original predicates reverify. The earlier wrong-backend runtime refusal,
unattempted late SDK, incomplete reader and empty-stderr campaign refusal remain
preserved; corrections use new cases or read-only views, without retrying an
uncertain publication. Backend readiness now precedes certification. The bounded
thirteen-root retention review leaves all217 exact-copy candidates blocked;
no retirement action or production adoption occurred. Parent trackers and the
remaining99 obligations stay open, including all-producer end refusal, boundary/
old-node-v2 cutoff and full P082/gossip privacy.

Current implementation evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-SQLITE-LATE-RECEIPT-20261107.md`.

### Native owner-policy checkpoint (2026-11-07)

The native policy checkpoint verifies **37/131**, with **94 missing**,
identically in ordinary and optimized readers, exit 2. All previous32 original
predicates reverify. Five native AD/P091 obligations add inactive/complete
adoption, editorial versus normative factory identity, separate ceiling refusal
and unchanged old claim terms. Eleven actual system-clock stages include restored
controls and owner reopen; three coherently rehashed scratch substitutions each
refuse and restore the original positive.

Native build `190552c41`, capture `a8933630` and final reader `714e0bc10` remain
separate from existing runtime `985964ee83` / normative `2b5ea4fd`. Original
rehearsals, cold-WAL collector refusal and hold-field reader refusal remain
preserved; the successful runtime was not repeated for reader correction.
Full gates and production adoption remain open, and parent statuses are unchanged.

Complete v3 reception/mixed classes, all-producer end refusal and both complete
Gate A/B campaigns remain separate mandatory qualifications.
Policy checkpoint evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-NATIVE-POLICY-20261107.md`.

### Native claim and transfer checkpoint (2026-11-07)

The native claim checkpoint verifies **41/131**, with **90 missing**, identically
in ordinary and optimized readers (incomplete, exit 2). All previous37 original
predicates reverify. Four native AD obligations add same-key parameter conflict,
overlapping concurrent retain and lost-response reopen/retry, atomic transfer/
claim/first-result commit, and explicit live extension with real expiry controls.
Four coherently rehashed scratch substitutions each refuse with a restored
original positive. The native build/capture `069e95bbd` and corrected reader
`b7d0d6fc8` stay separate from unchanged runtime `985964ee83` / normative
`2b5ea4fd`; the original reader expiry-model refusal remains preserved.

No signing, first-publication or receiver qualification is inferred from
these native owner effects.
Full gates and production adoption remain open; parent statuses are unchanged.
Claim checkpoint evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-NATIVE-CLAIMS-20261107.md`.

### Native legacy checkpoint (2026-11-07)

The native legacy checkpoint verified **43/131**, with **88 missing**,
identically in ordinary and optimized readers (incomplete, exit 2). All previous41
predicates reverify. Two native AD rows add digest collision/monotonic interest
through ordinary release, actual expiry/sweep and unadopted reopen, plus explicit
native operator-method release with a withdrawn admission witness. Same-object,
managed-only GC and healthy controls establish the causes; four rehashed scratch
substitutions each refuse and restore the original. Native build/capture/reader
`6fcf49a3d` / `35c23a9c` remains separate from runtime `985964ee83` / normative
`2b5ea4fd`. Both pre-effect preparation refusals remain preserved.

Native owner cleanup does not qualify authoring, first publication or
complete receiver behavior.
Full gates and production remain open; parent statuses are unchanged.
Legacy checkpoint evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-NATIVE-LEGACY-20261107.md`.

### Original bytes and explicit revalidation checkpoint (2026-11-07)

At this original-byte checkpoint the campaign verified **48/131**, with **83 missing**,
identically in ordinary and optimized readers (incomplete, exit 2). All previous 43
cases reverify. Five composed predicates cover exact original transfer/inline
representation custody, actual gzip and typed ISO-8859-2 refusal without handoff,
original-preserved extractor omissions, acquisition horizons and three explicit 304
through delayed review, restart and replay. Two owners are reaped; no unsolicited
fetch or renewed claim occurs. Six coherently rehashed controls per mode each
refuse then restore original positives. 73 Python tests per mode pass.

Capture `dade45982` and corrected reader `945a2bf9c` / Orbidocs `e37021ad` remain
separate from the pinned runtime `985964ee83` / normative `2b5ea4fd`. The original
capture runs once; three reader precondition refusals remain preserved. No
production Rust, schema or capability contract changed. Ten-root catalog/dry-run
review records 158 selected files/6264441 bytes, seven exact duplicate-output
candidates 1767461 bytes and zero eligible. Active 48 evidence/authority remains
protected; no retained deletion/move/retirement authorization/execution occurred.

This checkpoint stops at a reviewed local draft; signing, publication, full receiver/privacy and window/cutoff requirements remain separate.
Full gates and production remain open; parent statuses are unchanged.
Original-byte checkpoint evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-ORIGINAL-BYTES-20261107.md`.

### Finding origin and adopted monitoring checkpoint (2026-11-07)

The original-input campaign verifies **51/131**, with **80 missing**, identically
in ordinary and optimized readers (incomplete, exit 2). All previous 48 cases
reverify. Three new rows cover all nine canonical finding-class mappings,
non-web Sensorium/mixed material, and collection bound to an adopted configuration
after its real 60-second interval. Thirteen immutable reviews replay across an
actual owner restart, with two web snapshots and four exact custody refs.
Scalar metadata cannot create web, monitoring or model lineage. These synthetic
operator-inline finding classes imply no mail/filesystem/device acquisition or
signed author-class reception. Scheduler is disabled; due execution is explicit.

Collector/reader `bfb0d90b0` / Orbidocs `f2abbe21` remain separate from runtime
`985964ee83` / normative `2b5ea4fd`. Six coherently rehashed controls per mode
refuse, each followed by a restored-original positive; 82 Python tests per mode
pass. The original capture is unchanged and runs once. Six-root catalog/dry-run
review records 138 selected files/4863454 bytes, three duplicate-output candidates
1294585 bytes and zero eligible. Active qualification and authority dependencies
remain protected; no retained deletion/move/retirement authorization/execution.
These numbers are run observations, not contract thresholds.

Full processing/inference provenance, signed v2 absence versus v3 unknown,
author-class reception, mixed authorship holds, clock/load/fault, all-producer
window/cutoff, P082/gossip privacy and full two-backend gates remain open. Parent
statuses and production adoption are unchanged.
Current measured evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-ORIGIN-MONITORING-20261107.md`.

## Contextual grouping and related authoring

The [P013 grouping and joining contract](../../40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md)
owns the author preview, holder verification and signed relation.
Gate A qualified the first two on independent Nodes, including the
in-epoch configuration update and epoch boundary. Gate B qualified the
signed relation and manual private join proposals on SQLite and one stock
Synapse homeserver. Evidence:
`node:docs/evidence/whisper-contextual-grouping/2026-11-29-gate-a/README.md` and
`node:docs/evidence/whisper-contextual-grouping/2026-11-30-gate-b/README.md`.
