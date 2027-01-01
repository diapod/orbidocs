# Proposal 081: Horizontal Protocol Primitives for Causality, Federated Synchronization, and Scoped Nym Claims

Based on:

- `doc/normative/30-core-values/en/CORE-VALUES.en.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/40-proposals/033-workflow-fan-out-and-temporal-orchestration.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`
- `doc/project/40-proposals/040-custodial-redelivery-and-tombstones.md`
- `doc/project/40-proposals/045-sensorium-local-enaction-stratum.md`
- `doc/project/40-proposals/053-raw-signal-access.md`
- `doc/project/40-proposals/055-bounded-deferred-operation-contract.md`
- `doc/project/40-proposals/058-contact-catalog.md`
- `doc/project/40-proposals/062-temporal-storage-convention.md`
- `doc/project/40-proposals/070-room-primitive.md`
- `doc/project/40-proposals/073-agent-orchestration-organ.md`
- `doc/project/40-proposals/074-multi-node-federation-harness-and-trace-explorer.md`
- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`
- `doc/project/40-proposals/079-cross-federation-alliance.md`
- `doc/project/40-proposals/080-multiplexed-middleware-channel-executor.md`
- `doc/project/40-proposals/082-sensorium-interfaces.md`
- `doc/project/60-solutions/006-capability-binding/006-capability-binding.md`
- `doc/project/60-solutions/020-scheduler/020-scheduler.md`
- `doc/project/60-solutions/023-artifact-delivery/023-artifact-delivery.md`
- `doc/project/60-solutions/028-temporal-storage-convention/028-temporal-storage-convention.md`
- `doc/project/60-solutions/029-bounded-deferred-operations/029-bounded-deferred-operations.md`
- `doc/project/60-solutions/043-horizontal-protocol-primitives/043-horizontal-protocol-primitives.md`

## Status

Implemented (Hard-MVP Complete)

## Date

2026-07-09

## Executive Summary

At proposal time, Orbiplex had strong vertical components and host-owned runtime
primitives, but three horizontal protocol gaps recurred across otherwise separate
domains:

1. causal identity and execution evidence are represented by several related but
   non-canonical fields and domain-specific outcomes;
2. federated replay and convergence are implemented separately by Seed Directory,
   Contact Catalog, Agora, Room, Shared Offer Catalog, and adjacent stores;
3. nyms could prove scoped authorship through certificates, but could not present a
   reusable, suite-neutral proof of a contextual claim without disclosing a root
   participant identity.

This proposal defines three small protocol families, now implemented for hard MVP,
and their implementation boundaries:

- `causal-context.v1` plus immutable `execution-receipt.v1` facts;
- bounded replication summary/delta/apply contracts for signed immutable facts;
- suite-neutral scoped-claim request and presentation contracts for nyms.

These are related because all three make independently owned components composable
without centralizing their authority. They MUST remain separate libraries and policy
boundaries. This proposal is an umbrella contract, not permission to create one
framework that owns workflow state, domain merge rules, identity policy, or
authorization.

The minimal slice defined under *Hard-MVP Scope* was a release blocker and is now
implemented. Full
cross-relay mesh replication, stronger anonymous-credential cryptography, universal
consumer migration, and a global trace or transaction service are explicitly not
hard-MVP requirements.

## Context and Problem Statement

### Causality Is Present but Not Yet Canonical

Orbiplex already carries causal and correlation metadata through many surfaces:

- Temporal Storage distinguishes local `causation_tx_id` from cross-store
  `correlation_id`;
- Raw Signal Access carries `causality_id` and an append-only component path;
- Middleware channel frames carry `trace/correlation-id`;
- Deferred Operations, Artifact Delivery, Sensorium, Workbench, Agent, Arca, Room,
  and Corpus each have operation, request, outcome, or continuation identifiers;
- Proposal 074 intends to infer strong, medium, and weak links across those stores.

The concepts are valid, but their shapes and trust semantics differ. The trace
explorer therefore needs adapter-specific knowledge and sometimes heuristic links.
Fan-in also demonstrates that a causal operation may have more than one predecessor,
while several local stores currently model only one prior transaction.

The missing primitive is not a global transaction registry. It is one small,
portable causal context that components can preserve or derive at boundaries, plus
an immutable receipt that links a host-observed transition to existing domain
outcomes.

### Federated Synchronization Is Repeated Domain by Domain

The project already contains useful pieces:

- Contact Catalog has a transport-neutral provider synchronizer with cursor,
  high-water, tombstone, sequence, origin, and loop-prevention semantics;
- Agora exposes count and digest primitives and anticipates future cross-relay
  anti-entropy;
- Seed Directory replays advertisements, capabilities, revocations, endorsements,
  and routing facts;
- Room tracks per-room sequence and high-water;
- Shared Offer Catalog consumes append-only offer snapshots and withdrawals;
- Memarium defines replication scope but deliberately keeps domain policy local.

Without a shared bounded exchange contract, each new replicated fact family still
needs its own summary, cursor, batch, retry, retention-gap, loop-prevention, and
diagnostic vocabulary. The missing layer should generalize mechanics only. It must
not generalize domain admission or merge semantics.

### Nym Privacy Stops Before Contextual Claims

The existing `nym-authorship-proof.v1` correctly binds a proof to an audience and
context and reserves `proof/suite` for future cryptographic profiles. The nym
roadmap also names accumulators, non-revocation proofs, group-scoped nullifiers, and
anonymous credentials as later directions.

What is missing is the protocol between those two layers: a request says which
claim must be demonstrated in which context, and a presentation proves only that
claim under an explicit linkability budget. Without it, Room, Contact Catalog,
marketplace, federation admission, and governance are likely to invent incompatible
proof envelopes or expose the participant root as a shortcut.

## Goals

- Freeze one causal-context vocabulary that distinguishes grouping, hierarchy, and
  causal predecessors.
- Preserve multi-parent causality for fan-in rather than forcing a false linear
  history.
- Define immutable execution receipts that reference domain outcomes without
  replacing them.
- Provide bounded, resumable, transport-neutral anti-entropy contracts over signed
  immutable facts and tombstones.
- Keep replication authority local: every receiver revalidates every fact and
  applies its own admission and merge policy.
- Define suite-neutral scoped claim requests and presentations for nyms.
- Bind scoped proofs to nonce, audience, context, expiry, and declared linkability.
- Reuse the current Ed25519 nym-certificate suite for the first implementation
  while preserving a clean path to stronger suites.
- Give Proposal 074 strong explicit links wherever participating components adopt
  the causal context.
- Make all three families bounded, schema-gated, replay-aware, and diagnosable.

## Non-Goals

- No global transaction manager, global operation database, or distributed ACID
  promise.
- No universal workflow engine and no replacement for Arca, Agent, Scheduler,
  Deferred Operations, Interaction Broker, or Sensorium.
- No universal CRDT and no generic merge policy for arbitrary domain objects.
- No automatic trust transfer from the replication source, Seed Directory,
  federation, or alliance.
- No automatic cross-federation Memarium widening.
- No anonymous public dump of private Contact Catalog, relationship, messaging, or
  personal-memory data.
- No requirement to implement BBS+, Idemix, AnonCreds, accumulator proofs, or another
  zero-knowledge suite in hard MVP.
- No globally stable nym nullifier or correlation handle.
- No claim proof that directly grants a capability. A verified claim remains policy
  evidence consumed by a local admission decision.
- No migration of every existing schema before hard-MVP release.

## Proposed Model

### Shared Contract Conventions

All JSON examples in this proposal are conceptual and illustrative. The normative
definitions live in the accepted schema files. Implementors MUST
NOT derive field cardinality, nullability, defaults, or closed/open object behavior
from examples alone.

Field names across all three families use kebab-with-slash keys of the form
`<group>/<name>`, such as `correlation/id`, `operation/id`, `attempt/no`, and
`recorded/by`. Nested compound values may use grouped keys such as `max/items` inside
a `limits` object. Schemas, not prose examples, own exact cardinality and
additional-property rules.

`schema/v` is a major contract version. A version bump means a breaking change to
fields, semantics, or trust model. Verifiers MUST refuse unknown major versions and
MAY accept known older versions only under local compatibility policy for the
declared deprecation window.

### 1. Causal Context Is Carrier Metadata, Not Authority

`causal-context.v1` gives one operation a locally meaningful causal identity. It
separates four relations that must not be conflated:

- `correlation/id` groups operations belonging to one workflow, saga, user intent,
  or support case;
- `operation/id` identifies the current operation;
- `parent/operation-id` represents structural containment, such as a workflow step
  spawning a delivery;
- `causation/refs[]` names one or more facts or receipts that caused this operation.

A fan-in operation may carry several `causation/refs`. Ordering the array has no
semantic meaning. Canonicalization first deduplicates refs by exact string equality
and then sorts the fully-qualified ref strings by lexicographic UTF-8 byte order
before digest or signature calculation. This rule is versioned with
`causal-context.v1`; changing it requires a new major schema version.

The host mints or canonicalizes the local context at every authority boundary. A
remote or middleware-supplied context is evidence only. The receiving host creates a
new local context and preserves the accepted upstream context by digest or reference;
it MUST NOT adopt a remote `origin/actor-ref` as an authenticated local actor.

Conceptual shape:

```json
{
  "schema": "causal-context.v1",
  "schema/v": 1,
  "context/id": "causal-context:01K0...",
  "correlation/id": "corr:story011:fish-water",
  "operation/id": "operation:01K0...",
  "parent/operation-id": "operation:01JZ...",
  "causation/refs": [
    "execution-receipt:01JZ...",
    "artifact:sha256:..."
  ],
  "origin/actor-ref": "component:arca",
  "diagnostic/idempotency-digest": "sha256:...",
  "classification/ref": "classification:public",
  "created/at": "2026-07-09T12:00:00Z"
}
```

`diagnostic/idempotency-digest` is optional and carries a digest rather than a raw key
so trace exports do not disclose replay credentials. It is diagnostic metadata; the
owning domain's idempotency store remains authoritative.

### 2. Execution Receipts Are Immutable Links

`execution-receipt.v1` records one host-observed transition. It does not become the
domain result and it does not claim that an external-world effect occurred unless it
references evidence from the domain that owns that claim.

Conceptual shape:

```json
{
  "schema": "execution-receipt.v1",
  "schema/v": 1,
  "receipt/id": "execution-receipt:01K0...",
  "causal/context": {
    "context/id": "causal-context:01K0...",
    "correlation/id": "corr:story011:fish-water",
    "operation/id": "operation:01K0...",
    "causation/refs": ["execution-receipt:01JZ..."]
  },
  "operation/id": "operation:01K0...",
  "capability/id": "artifact.delivery.send",
  "transition/from": "accepted",
  "transition/to": "completed",
  "attempt/no": 1,
  "recorded/by": "node:did:key:z6Mk...",
  "recorded/at": "2026-07-09T12:00:01Z",
  "policy/decision-ref": "policy-decision:01K0...",
  "effect/refs": ["delivery:01K0..."],
  "outcome/refs": ["artifact-delivery-outcome:01K0..."],
  "previous/receipt-ref": "execution-receipt:01JZ..."
}
```

Execution receipts are bodyless protocol facts. They carry refs, digests, ids,
timestamps, actors, policy decisions, and transition names, but MUST NOT carry raw
domain payloads, request bodies, proof material, or fields named `body`, `payload`,
`data`, or `raw_content`. Receipt validators reject unknown inline payload fields and
any inline diagnostic string longer than 256 bytes unless a future explicit
redaction policy authorizes it.

Values in `effect/refs[]` and `outcome/refs[]` MUST resolve to known ref families
or artifact schemas through the configured schema/ref registry. Unknown effect or
outcome shapes fail closed with `receipt/unknown-effect-schema`.

Receipts are append-only facts. Retrying, cancelling, denying, or superseding an
operation appends another receipt; it never rewrites the prior receipt. A domain may
project a current operation state from those facts, but the generic receipt family
does not own that projection.

#### Relationship to inference execution provenance

Proposal 090 may cite an `execution-receipt.v1` as evidence for dispatch,
completion, or causal linkage. The receipt does not itself decide whether model
execution was local, non-local, mixed, or unknown, and a completed receipt is not
proof of physical locality. The host-owned
`inference-execution-provenance.v1` descriptor remains the portable semantic
claim; P081 remains the owner of immutable execution linkage and receipt status.

The first closed transition vocabulary is:

```text
proposed | accepted | rejected | deferred | running |
completed | failed | cancelled | timed-out | superseded
```

Domains may map richer states to this diagnostic vocabulary while preserving their
own authoritative state machine.

### 3. Bounded Anti-Entropy Exchanges Signed Facts, Not Trust

The replication family consists of:

- `replication-summary.v1`;
- `replication-delta-request.v1`;
- `replication-delta-batch.v1`;
- `replication-apply-report.v1`.

Each configured dataset has a `replication/profile-id`. The profile defines:

- accepted artifact families;
- ordering or sequence interpretation;
- whether tombstones are required;
- digest profile;
- retention-gap behavior;
- source authorization and admission policy references;
- maximum batch items and bytes.

The generic protocol treats cursors as opaque. Cursor refs are serialized as
`cursor:<scheme>:<opaque>`, where `<scheme>` is a lowercase registered ASCII token
owned by the replication profile and `<opaque>` is profile-owned data. Generic code
may validate the shape, compare full canonical strings for equality, preserve them,
and display the scheme, but only the profile interprets ordering. This prevents a
local SQLite `tx_id`, an Agora topic high-water, and a Contact Catalog sequence from
becoming one false global sequence type.

Conceptual summary:

```json
{
  "schema": "replication-summary.v1",
  "schema/v": 1,
  "summary/id": "replication-summary:01K0...",
  "dataset/id": "seed-directory:revocations",
  "dataset/epoch": 3,
  "replication/profile-id": "seed-directory-revocations@v1",
  "source/node-id": "node:did:key:z6Mk...",
  "federation/id": "orbiplex-main",
  "high-water/cursor": "cursor:opaque:...",
  "retention/floor": "cursor:opaque:...",
  "records/count": 1832,
  "tombstones/high-water": "cursor:opaque:...",
  "digest": {
    "profile": "canonical-sequence-sha256-v1",
    "value": "sha256:..."
  },
  "generated/at": "2026-07-09T12:00:00Z",
  "expires/at": "2026-07-09T12:05:00Z",
  "signature": {}
}
```

Conceptual request and batch:

```json
{
  "schema": "replication-delta-request.v1",
  "schema/v": 1,
  "request/id": "replication-request:01K0...",
  "dataset/id": "seed-directory:revocations",
  "known/summary-ref": "replication-summary:01JZ...",
  "after/cursor": "cursor:opaque:...",
  "limits": { "max/items": 256, "max/bytes": 262144 },
  "include/tombstones": true,
  "causal/context": {
    "context/id": "causal-context:01K0...",
    "correlation/id": "corr:replication:revocations",
    "operation/id": "operation:01K0...",
    "causation/refs": []
  }
}
```

```json
{
  "schema": "replication-delta-batch.v1",
  "schema/v": 1,
  "batch/id": "replication-batch:01K0...",
  "request/ref": "replication-request:01K0...",
  "dataset/id": "seed-directory:revocations",
  "items": [
    {
      "item/id": "revocation:...",
      "item/kind": "fact",
      "artifact/schema": "capability-passport-revocation.v1",
      "artifact/digest": "sha256:...",
      "origin/node-id": "node:did:key:z6Mk...",
      "sequence/ref": "cursor:opaque:...",
      "artifact": {}
    }
  ],
  "next/cursor": "cursor:opaque:...",
  "complete": false,
  "batch/digest": "sha256:...",
  "signature": {}
}
```

Every item is schema-gated and domain-verified independently. Batch signature
validity does not make an item valid. A batch may therefore partially succeed, and
`replication-apply-report.v1` records bounded counts and item-level refusal codes
without echoing sensitive artifact bodies.

Conceptual apply report:

```json
{
  "schema": "replication-apply-report.v1",
  "schema/v": 1,
  "report/id": "replication-apply-report:01K0...",
  "batch/ref": "replication-batch:01K0...",
  "outcomes": {
    "inserted": 12,
    "replaced": 2,
    "stale": 1,
    "rejected": 1
  },
  "refusals": [
    { "item/id": "revocation:...", "reason/code": "signature-invalid" }
  ],
  "accepted/cursor": "cursor:opaque:...",
  "recorded/at": "2026-07-09T12:00:02Z"
}
```

The hard-MVP digest profile is `canonical-sequence-sha256-v1`: reuse each artifact's
canonical digest and digest the profile-ordered sequence of
`(item-id, artifact-digest, item-kind)`. Merkle range proofs are a compatible later
profile, not a first-slice requirement.

### 4. Scoped Claims Prove Predicates Without Becoming Capabilities

The scoped-claim family consists of:

- `scoped-claim-request.v1`;
- `scoped-claim-presentation.v1`;
- a suite registry and verifier interface;
- a later `claim-revocation-state.v1` profile for suites that use accumulators or
  independently distributed non-revocation state.

A verifier asks for predicates, not a complete credential. The request binds the
proof to one audience, context, nonce, and validity window.

```json
{
  "schema": "scoped-claim-request.v1",
  "schema/v": 1,
  "request/id": "scoped-claim-request:01K0...",
  "audience": "room-membership-admission",
  "context/domain": "room:participant:did:key:z6MkAuthority:01JROOM",
  "nonce": "base64url:...",
  "claims/requested": [
    {
      "claim/type": "nym/certificate-current",
      "predicate": "equals",
      "value": true
    }
  ],
  "linkability/max": "group-scoped",
  "issued/at": "2026-07-09T12:00:00Z",
  "expires/at": "2026-07-09T12:01:00Z"
}
```

```json
{
  "schema": "scoped-claim-presentation.v1",
  "schema/v": 1,
  "presentation/id": "scoped-claim-presentation:01K0...",
  "request/ref": "scoped-claim-request:01K0...",
  "request/digest": "sha256:...",
  "subject/kind": "nym",
  "subject/id": "nym:did:key:z6Mk...",
  "audience": "room-membership-admission",
  "context/domain": "room:participant:did:key:z6MkAuthority:01JROOM",
  "nonce": "base64url:...",
  "claims/proven": [
    {
      "claim/type": "nym/certificate-current",
      "predicate": "equals",
      "value": true
    }
  ],
  "proof/suite": "orbiplex.nym-ed25519-cert.v1",
  "proof/material": {
    "nym/certificate": {},
    "nym/signature": { "alg": "ed25519", "value": "base64url:..." }
  },
  "linkability/scope": "group-scoped",
  "nullifier": null,
  "revocation/evidence-ref": "nym-certificate:...",
  "issued/at": "2026-07-09T12:00:03Z",
  "expires/at": "2026-07-09T12:01:00Z"
}
```

The first suite maps existing nym-certificate scope into the limited claims it can
honestly prove. It does not simulate zero knowledge and it does not claim
non-revocation stronger than certificate freshness and the available revocation
reference. The initial claim registry contains:

- `nym/certificate-current`: the certificate is fresh, accepted under the configured
  issuer policy, and the presenter proved possession of the certified nym key by
  signing the request-bound presentation;
- `nym/context-authorized`: the certificate's existing scope fields cover the
  requested audience and context. The suite emits this claim only when those fields
  actually express the requested context.

For the first Room consumer, `nym/certificate-current` is evidence about the nym;
Room membership remains a separate membership-attestation and local-policy decision.
For the Agora consumer, `nym/context-authorized` may additionally be emitted when the
certificate's topic, record-kind, content-schema, disclosure, and federation scope
cover the ingest context.

The nym signature covers a domain-separated canonical digest of the request and the
presentation without `nym/signature`. A verifier recomputes `request/digest`; a
request id alone is not a content binding. The first suite may report
`linkability/scope = group-scoped` only when the certificate's declared
`privacy/linkability` and `privacy/context-domain` constrain the nym to the same
request context. Otherwise it reports the wider supported class or rejects a request
whose `linkability/max` would be exceeded.

Future suites may prove richer predicates or use a scoped nullifier. A nullifier MUST
be domain-separated by audience and context. A globally reusable nullifier is invalid
even if its underlying cryptographic proof verifies.

### 5. Verification, Admission, and Authority Stay Separate

All three families provide evidence and mechanics:

- causal context explains how operations relate;
- replication transports candidate facts and reports divergence;
- scoped claims prove bounded predicates.

None answers the local authorization question. Capability Binding, Room authority,
Artifact Delivery admission, federation-root policy, restriction policy, and domain
stores remain responsible for their existing decisions. A valid presentation can
still be denied. A valid replication batch can be fully refused. A valid causal
context can describe an unauthorized operation without authorizing it.

## Hard-MVP Scope

P081 was treated as a hard-MVP release blocker with the following bounded completion
contract, which the implementation now satisfies:

| Area | Required for hard MVP | Explicitly deferred |
|---|---|---|
| Causal contracts | Accepted schemas, protocol mirrors, schema-gate coverage, pure context derivation/join helpers, immutable receipt validation | Rewriting every historical domain artifact |
| Causal adoption | Scheduler, Bounded Deferred Operations, Artifact Delivery, and Sensorium preserve or derive context and append receipt links | Universal adoption by every middleware and UI surface |
| Trace consumption | P074 normalized trace adapters consume canonical context as strong links | Production global trace collection |
| Replication contracts | Summary, delta request, delta batch, and apply report schemas with bounded limits and typed failures | Universal CRDT or arbitrary-object merge |
| Replication runtime | One generic core plus two profiles: Contact Catalog trusted-provider sync and Seed Directory revocation/capability fact sync | Agora cross-relay mesh and federated Memarium replication |
| Scoped-claim contracts | Request/presentation schemas, verifier registry, replay cache, and existing Ed25519 nym-certificate suite | BBS+, Idemix, AnonCreds, accumulator, or ZK suite |
| Scoped-claim adoption | One nym-authored Agora verification path and one Room admission path consume the common verifier result | Marketplace, governance, reputation, and all Contact Catalog consumers |
| Acceptance | One repeatable multi-node smoke covers causal propagation, interrupted/resumed delta sync, digest mismatch, proof audience binding, nonce replay, expiry, and revocation-stale refusal | Production-scale performance and adversarial cryptographic audit |

Hard-MVP readiness requires all non-deferred tracker rows below to be `done` and the
acceptance smoke to pass from clean profiles.

## Required Changes to Existing Proposals

The following documents require targeted synchronization during implementation. The
listed change is normative for P081 adoption; unrelated parts of each proposal remain
owned by that proposal.

| Proposal(s) | Required change during P081 implementation |
|---|---|
| [P033](033-workflow-fan-out-and-temporal-orchestration.md) | Carry canonical causal context through fan-out and model fan-in with multiple `causation/refs`; append receipts without replacing `WorkflowStepDispatch`. |
| [P045](045-sensorium-local-enaction-stratum.md), [P071](071-sensorium-workbench.md), [P073](073-agent-orchestration-organ.md) | Link directives, Workbench operations, agent steps, effect proposals, and domain outcomes through the causal context and execution receipts. |
| [P082](082-sensorium-interfaces.md) | Preserve causal context on publication, grant, read, subscription, and revocation operations and append immutable execution receipts without treating either as interface authority. |
| [P053](053-raw-signal-access.md), [P080](080-multiplexed-middleware-channel-executor.md) | Project current `causality_id`, `trace.causality_id`, and `trace/correlation-id` fields into the canonical context; keep transport-local sequence and request ids distinct. |
| [P055](055-bounded-deferred-operation-contract.md), [P062](062-temporal-storage-convention.md) | Preserve context across continuation/recovery and map receipts into local temporal transactions without creating a global transaction registry. |
| [P074](074-multi-node-federation-harness-and-trace-explorer.md) | Make `trace-event.v1` and `trace-link.v1` consume canonical context and classify adopted links as strong rather than heuristic. |
| [P025](025-seed-directory-as-capability-catalog.md), [P054](054-user-maintained-federated-seed-directory.md) | Define Seed Directory replication profiles for capability and revocation facts, including source trust, rollback, retention-gap, and multi-directory semantics. |
| [P035](035-agora-topic-addressed-record-relay.md), [P040](040-custodial-redelivery-and-tombstones.md) | Align topic count/digest and future cross-relay anti-entropy with the shared replication family; keep automatic mesh replication deferred from hard MVP. |
| [P036](036-memarium.md), [P067](067-shared-offer-catalog-over-agora.md), [P070](070-room-primitive.md) | Reuse replication profiles where these domains later exchange signed fact streams; preserve explicit space promotion and domain-specific sequence/merge authority. |
| [P058](058-contact-catalog.md) | Adapt `CatalogSynchronizer` mechanics to the shared summary/delta/apply contracts without weakening provider authentication or private lookup policy. |
| [P076](076-federation-identity-and-network-selector.md), [P079](079-cross-federation-alliance.md) | Bind replication profiles to the active federation and state again that alliance is only admission input and never widens replication automatically. |
| [P015](015-nym-certificates-and-renewal-baseline.md), [P035](035-agora-topic-addressed-record-relay.md) | Map nym-certificate scope and Agora authorship verification into the first scoped-claim suite. |
| [P018](018-layered-capability-limited-participant-restrictions.md), [P024](024-capability-passports-and-network-ledger-delegation.md), [P051](051-swarm-membership-and-reputation-bootstrap.md) | Define that verified claims are evidence only; negative or non-revocation claims require fresh suite-specific evidence and never bypass current restrictions or passport policy. |
| [P058](058-contact-catalog.md), [P061](061-contact-attestation-service.md), [P065](065-local-relationship-layer.md), [P070](070-room-primitive.md) | Reuse scoped presentations for context-bound nym evidence while preserving local relationship and admission decisions. |
| [P059](059-participant-and-nym-key-role-derivation.md) | Store any suite-private holder material through the existing Pseudonym Vault private entry/envelope pattern. If a future suite needs a new holder-material entry type, add it as a private vault entry; do not add public participant recovery metadata or a standing `participant/dh` projection as part of P081. |

## Security and Privacy Invariants

1. Caller-supplied causal metadata never becomes authenticated actor identity.
2. Correlation and causation metadata grants no capability and carries no trust.
3. Exported traces use digests and refs by default; raw payloads and raw idempotency
   keys remain local.
4. A replication source is a transport peer, not an authority. Every item is
   independently schema-gated, signature-verified, freshness-checked, and admitted.
5. Replication is bounded by item count, byte count, deadline, retry budget, and
   configured dataset/profile allowlists.
6. Cursor rollback, epoch rollback, digest mismatch, retention gaps, and stale
   tombstones are explicit typed outcomes.
7. Private datasets require an authenticated direct profile; the generic protocol
   exposes no anonymous listing endpoint.
8. A scoped claim presentation never contains `participant:did:key:...` unless a
   future explicit disclosure mode separately authorizes that disclosure. The
   hard-MVP schemas forbid it.
9. Audience, context, nonce, request reference, and expiry are verification inputs,
   not advisory metadata.
10. A proof suite cannot widen requested predicates or linkability. The effective
    result is the intersection of request, presentation, suite capability, and local
    policy.
11. No negative claim such as "not restricted" is accepted without current,
    suite-defined non-revocation evidence.
12. Unknown replication profiles, claim types, proof suites, receipt transitions,
    or artifact families fail closed.

## Trade-offs

Benefits:

- components compose through shared evidence contracts without sharing mutable
  runtime state;
- Proposal 074 receives stronger causal links and fewer heuristic adapters;
- retries, continuation, fan-in, and effect outcomes become easier to diagnose;
- new replicated components reuse bounded sync mechanics instead of inventing a
  private protocol;
- public and private replication profiles share mechanics without sharing policy;
- nyms can accumulate contextual utility without making participant roots public;
- stronger privacy suites can replace certificate-based proof material without
  changing every consumer contract.

Costs:

- more schema families and registry surfaces;
- existing components need adapters and migration tests;
- causal metadata can become noisy unless receipt production is selective;
- generic replication must resist pressure to absorb domain merge policy;
- nonce/replay and replication cursor state require bounded durable storage;
- cryptographic suite evolution needs conformance vectors and independent review.

## Failure Modes and Mitigations

| Failure mode | Mitigation |
|---|---|
| Causal context becomes a global state service | Keep context value-like and receipts local; P074 remains a read-only projection. |
| Remote actor spoofing through propagated context | Receiving host derives local actor and stores remote context only as upstream evidence. |
| Fan-in is flattened to one false cause | `causation/refs[]` is bounded, unique, canonicalized, and multi-valued. |
| Receipt claims external success without evidence | `completed` receipts for effectful operations require domain `outcome/refs`. |
| Replication framework absorbs domain semantics | Generic core handles summary/delta/bounds only; profile and sink own validation and merge. |
| A valid batch signature launders invalid facts | Verify and admit every item independently; apply report supports partial success. |
| Cursor or epoch rollback resurrects stale state | Persist highest accepted epoch/cursor per source and profile; reject rollback before apply. |
| Retention gap is mistaken for an empty delta | Return `retention-gap` with current floor and stop hard-MVP delta application; snapshot recovery belongs to a domain-owned or post-MVP profile. |
| Sync loop amplifies traffic | Preserve origin and path metadata, reject self-originated items, cap hops and retries. |
| Claim presentation is replayed in another context | Require nonce, request ref, audience, context, short expiry, and bounded replay cache. |
| Scoped nullifier becomes globally correlatable | Domain-separate it by audience and context; reject wider-than-requested linkability. |
| First certificate suite is marketed as zero knowledge | Suite metadata states its actual disclosure and revocation properties; UI and docs label it honestly. |
| Revocation freshness is unavailable | Fail closed for claims whose validity depends on current non-revocation state. |

## Frozen Initial Decisions

1. P081 is one umbrella proposal but three implementation modules and policy
   boundaries.
2. `correlation/id`, `operation/id`, `parent/operation-id`, and
   `causation/refs[]` remain distinct concepts.
3. Causal context and execution receipts are metadata/evidence, never authority.
4. No global transaction or trace registry is introduced.
5. Hard-MVP replication uses opaque cursors and
   `canonical-sequence-sha256-v1`; Merkle profiles are deferred.
6. Contact Catalog and Seed Directory are the first replication consumers.
7. Replication items are independently verified and may partially succeed.
8. `orbiplex.nym-ed25519-cert.v1` is the first scoped-claim suite.
9. The first suite proves only predicates supported by existing certificate scope.
10. Proof verification and admission policy remain separate calls and data types.
11. Stronger anonymous-credential and non-revocation suites are post-MVP.
12. The hard-MVP acceptance pack is multi-node and exercises all three families.

## Resolved Deferred Decisions

Resolved on 2026-07-10:

1. `execution-receipt.v1` emission is selective. Hard-MVP receipts are emitted at
   authority boundaries, external effects, retry/cancel transitions, and terminal
   states. Components MAY keep richer local diagnostics, but P081 does not require a
   receipt for every internal diagnostic transition.
2. `replication/retention-gap` in hard MVP is a typed refusal/recovery condition,
   not an automatic data-repair flow. Snapshot transfer or other recovery policy is
   post-MVP unless a consuming domain already owns a stricter profile.
3. Runtime promotion after implementation should create three separate solution or
   capability surfaces for causal context, bounded replication, and scoped claims,
   after at least two consumers prove each boundary. P081 remains the umbrella
   proposal, not a monolithic runtime component.
4. Scoped-claim nonce replay cache retention is `expires/at` plus configured
   clock-skew, and the cache is durable across daemon restart for that window.
   Apply the [receiver window](#claim-window) before accepting the interval.
5. The first scoped-claim consumers are the nym-authored Agora ingest path and the
   Room admission path.
6. `canonical-sequence-sha256-v1` reuses the existing artifact canonical digest. The
   replication profile defines only the ordered sequence of
   `(item-id, artifact-digest, item-kind)`.

## Open Questions

No open question blocks the hard-MVP slice. The following decisions are deliberately
deferred:

1. Whether the first stronger anonymous suite uses an accumulator-based credential,
   Idemix/AnonCreds-style presentation, BBS+, or another independently reviewed
   construction.
2. Whether Agora cross-relay synchronization adopts range digests, Merkle segments,
   or both after the canonical-sequence profile is measured.
3. Whether exported cross-node execution receipts require node signatures by default
   or only when they leave a mutually authenticated session and local trace bundle.
4. Whether claim-type lifecycle belongs in a dedicated registry or a checked policy
   sidecar after the first two claim types prove the boundary.
5. Whether Inquirium operator-question and generated-operation authority boundaries
   should adopt P081 causal contexts and execution receipts, and which exact effects
   merit receipts. Adoption remains domain-by-domain rather than a blanket daemon
   migration.
6. Which host-owned boundary attests and verifies revocation snapshot signatures
   before constructing a scoped-claim verifier: the Seed Directory replication lane,
   the consuming runtime, or a dedicated evidence adapter; the decision must also
   define how `revocation/evidence-ref` binds the signed snapshot bytes.

Question 4 does not block P081-004. P081-004 creates the schema-gated claim-type
registry surface needed for the first two claim types, but does not define lifecycle
governance, deprecation, or policy-sidecar ownership for future claim types.
Question 5 does not weaken current consumers: Inquirium has not yet been declared a
P081 authority boundary. Question 6 preserves the hard-MVP trust boundary explicitly:
the first certificate suite consumes a host-verified snapshot and does not claim to
authenticate that snapshot itself.

**Alpha amendment (2026-12-15).** For [P112](112-nymosium.md#admission)
the consuming host owns signed status admission. Resolve the P015 stable
scope reference to authenticated current bytes. Record their digest and
revision locally. Preserve the boundary between `VerifiedClaims` and policy.
P081-022 covers this profile. Use bounded shared snapshots without
per-nym callbacks, subject groups or reasons. A short certificate
bounds new presentation. Consult live source status separately for
continuing influence. Preserve the withdrawal bound during batching,
retry and clock uncertainty. Question 6 stays open for other consumers.

**DOK-01 r1 input to P081-022.** Under
[P015-012](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#freshness)
the consuming host checks grant order independently of status
order. Prove coverage of the committed issue and the admitted
contribution in the selected epoch. A larger revision or a clear
bit alone proves neither. Verify the required administrative cut
and the [one-source assurance](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#replacement)
on the exact signed status head separately. Replay EC03, EC07
and EC08 with missing, stale, incomplete and conflicting coverage.
P015 and P013 own the domain rules and threshold choice.

**DOK-04 candidate for P081-022.** Replay
[TW05–06](015-nym-certificates-and-renewal-baseline/accountable-release-window.md#acceptance)
on both sides of restart. Keep the highest proved complete
instruction horizon separate from the signing time. Measure local
suspension, delivery and application independently, including when
no update can arrive. A newer signature alone cannot resume influence.

**DOK-05 candidate for P081-022.** Use the
[P015-019 floor](015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#advance)
on both live and final paths. Check the exact signed content,
complete domain and predecessor that the host can verify.
Exercise the producer's private completion evidence separately.
Loss of an intermediate publication can leave a provable view.
Loss of required instruction coverage cannot. Check the predecessor
against the shared publication order even after ambiguous delivery.
Require proof of first contact to start at the initial pin. A lost
store needs independent recovery. An unavailable closure response
cannot advance or replace a floor.

In [proposed V5](112-nymosium/alpha-baseline.md#r4-closure)
replay SC06–07 and N17 at the reader. Compare a delayed final,
a repeated final, an unavailable response and a lost delivery.
Use no private closure evidence or new query. A restore after
erasure can verify an old final but cannot give it live effect.

**DOK-09 candidate for P081-022.** Apply [PP07](015-nym-certificates-and-renewal-baseline/participant-publication.md#admission)
before relying on scoped evidence at a Whisper receiver. Require
the complete envelope and the exact projection before nonce
reservation. On [witnessed deferred intake](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#two-clock-sqlite-deferred-admission)
verify request, presentation and certificate validity again at
the original authenticated T0 for the same reserved bytes. Check
current policy, authorization, status and epoch at decision and
through T1 within the five-second commit budget. Without durable
T0 block that recovery. Apply current lifetime checks to any new
intake. Preserve replay protection. Count independently.

### Persona and proof linkage after Alpha {#persona-proofs}

[P112-018](112-nymosium/persona-proof-feasibility.md#relations) needs
[two checks](112-nymosium/nym-personas-and-operation-proofs.md#linkage).
Derive the visible author's scope from the signed envelope
and admitted profile. Independently check the presentation's disclosed
identifiers, scope and status against the request. Reject excess
linkage in either or in their combination. Author consent cannot
override a stricter audience policy. A one-shot nonce cannot make
a repeated public key unlinkable.

Keep the first suite's predicates and `linkability/max` semantics.
For any new suite bind both choices, the exact use and the candidate
to the request. Version insufficient shapes. Return verified facts
to the domain. No single-use guarantee across fresh requests follows
from local nonce consumption. Test changed persona, unchanged proof
and the inverse, including the same name on a different key.

For [G2–G3](112-nymosium/nym-personas-and-operation-proofs.md#gates)
distinguish a private, scope-bound uniqueness check from a public
presentation. Verify the approved relation, issuer, fresh challenge
and domain-derived scope. Return only the facts each owner needs.
A public reader receives no private tag. Keep the counter and
eligibility views separate. Do not admit a common tag across services.
In the [persona fixture](112-nymosium/persona-privacy-baseline.md#views)
require [profile A](112-nymosium/persona-proof-feasibility.md#proof-review)
for each counting purpose. At reservation check the scoped digest
and the horizon predicate for the same hidden scope and holder.
The counter receives no raw tag, lineage generation or prior end time.
Do not query eligibility or the issuer for this use before success.
Check NP04 against abandonment, including traces of failed requests.

For [both H profiles](112-nymosium/persona-privacy-hidden-use.md#issuance)
verify permission over the same hidden use as the preparation and
ticket. Eligibility receives one result at qualification under T.
Verify current [round clearance](112-nymosium/persona-privacy-hidden-use.md#rounds)
locally at issuer spend, release and new use, including a grant hit.
Require the active policy, complete restriction state and evaluation
time without a callback to eligibility. Reuse challenge, mandate
and freshness checks. P113
owns the decision. The host cannot select which prohibitions count.
Check an omitted prohibition, expiry at an unchanged revision and
a new restriction under the same policy. Test each owner separately
for target disclosure, including failure reasons and restored traces.

Bind each permit to the phase, recipient and hidden request. Verify
the positive presentation without disclosing the digest or a shared
serial. Bind the later detached final-ID evidence to the same
conditional commit. In [the hold profiles](112-nymosium/persona-privacy-hidden-use.md#local-resolution)
distinguish private preparation, local readiness and final commitment.
Neither of the first two can authorize publication. A readiness proof
cannot expose a shared decision ID or a list of the other owners.
Use [NP02, NP03 and NP06](112-nymosium/persona-proof-feasibility.md#vectors)
to vary holder, horizon and audience independently. A replay check
cannot establish any of these facts.

### Private benefit proofs after Alpha {#private-benefits}

[P114-003](114-private-reputation-and-benefits-across-nyms.md#reuse)
is a research consumer of P081-019. Reuse scoped requests, audience and
challenge checks, verifier dispatch and signed status admission. Assess
hidden holder equality, distinct inputs, corrections and unlinkability
separately. A verified predicate leaves the grant decision with the
domain. A presentation nonce cannot enforce single redemption across
issuers or fresh requests. The settlement owner checks durable spent
state under PB06–PB07. Review the two correction
[profiles](114-private-reputation-and-benefits-across-nyms.md#lifecycle)
separately. A spent check alone cannot show whether a particular
award was withdrawn before posting. The existing certificate suite
admits no new predicate or economic authority.

### Private Reconciliation after Alpha {#private-reconciliation}

**Design direction accepted on 2026-12-30.** A system should be able
to forget individual events while retaining the ability to show
that it accounted for them correctly. Use *Private Reconciliation*
as the working name for this shared abstraction.

An owner fixes the independently admitted input set, cutoff and
rules for classifying or allocating each item. Before the inputs
expire, verify exact coverage, authorized outcomes and conservation
where quantities apply. Advance a protected aggregate and its
coverage evidence together. A gap must remain distinguishable from
a verified zero. The owner defines what a reviewer may learn and
when the evidence itself expires. Require an independent check
of the expected end, including every empty partition. A valid
earlier checkpoint or silence about gaps cannot establish closure.
Keep the audit of a required follow-up action within its original
mandate. No shared primitive decides which actions an owner owes.

Start with [P112-024 availability](112-nymosium/private-threshold-counting.md#availability-review).
[P112-026](112-nymosium/private-reconciliation.md#experiment)
supplies the model, synthetic trials and comparison evidence.
Keep ADC and coordination in separate tally and cohort scopes.
Neither provides a second independent consumer for extraction.
Use [PR01–PR04 and PR06](112-nymosium/private-reconciliation.md#acceptance)
to review closure, omission, recovery and privacy. PR05 checks both
settlement and expiry of the pending amount in the synthetic control.
Compare [H qualification and issuance](112-nymosium/hidden-use-counting-experiment.md#origins)
using P112-027 evidence when available,
[P114 settlement](114-private-reputation-and-benefits-across-nyms.md#settlement)
and [Electum closure](103-electum-decision-and-voting-substrate.md#ballots)
under their own rules.

**Extraction decision.** P081-024 decides separately for sets and
balances. Require two independently reviewed uses of the same
transition. They must differ in accountable owner, mandate, unit of
account and retention clock. Two purposes of the same tally, another
replica or a synthetic replay by the same team cannot qualify.
Check each adapter's admission boundary, privacy, recovery and
erasure separately. A common model alone grants no implementation
authority.

Two qualifying set uses justify at most the set checks. To include
balances require at least one of the independent consumers to
demonstrate conservation of actual amounts in its own approved
test profile under [PB07](114-private-reputation-and-benefits-across-nyms.md#acceptance)
or equivalent criteria. Check splits, pending postings and a single
residual return. A P112 simulation cannot substitute for that review.
Keep unqualified code local. No new service, shared journal or
cross-domain lookup.

### One private suggestion after Alpha {#private-suggestions}

**P081-027, proposed 2026-12-31.** Compare the invitation and
author reminder in [P112-025 r2](112-nymosium/hidden-use-counting-experiment.md#actions).
Reuse scoped admission, bounded claims, ordered acceptance and
replay checks first. Test whether both owners can use the same
[P112-024 r2 transition](112-nymosium/private-threshold-counting.md#suggestions).
The candidate takes an independently authorized opportunity and
exact permitted act. It commits that act or terminal silence once.
Keep the predicate, roster, scope of possible overlap, law, utility
and follow-up rights with the domain. No shared service learns
the internal answer, draw or cross-purpose identity.

Compare [MS01–MS07](112-nymosium/private-threshold-counting.md#suggestion-tests)
by route. MS02 and requester checks apply only to reminders.
Separate allocation, booking, the single Slot claim, witnessed
decision and fixed delivery batches. One group outcome governs
all authorized recipients. Test empty places, an unknown
disposition and a closed slot after erasure. Keep the
two-group reference cap and each purpose's concrete clocks out
of any shared interface.

Compare crash traces before and after each terminal outcome.
Test substitution of the audience, action or permission, a new
draw after restore, selective abort and missing closure. Include
the entire finite sequence in the [likelihood check](112-nymosium/private-threshold-counting.md#suggestion-view).
Check two groups separately from one and keep timing residuals
and voluntary responses out of the model verdict.
Check that closing a group cannot refresh its budget.
Compare interruption after reservation with loss after commitment.
Keep a covered completion even with no recipients. Test whether
the [r2 observer controls](112-nymosium/hidden-use-counting-experiment.md#action-observers)
survive reuse, including post-settlement cancellation. Require the
[HA06–HA08 evidence](112-nymosium/hidden-use-counting-experiment.md#action-tests)
and separate owner review before reuse. Compare the
[P112-027 finite results](112-nymosium/hidden-use-finite-experiment.md#closure)
with [P112-029 measurements](112-nymosium/hidden-use-protected-experiment.md#closure)
under matching inputs. Require HP08 and the independent
[HR08 return](104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#acceptance)
for the same manifest and scope before relying on measured
evidence for reuse. A symbolic cost cannot qualify a runtime.
Release on independent evidence can reuse only the authority
and replay checks. It never uses
the probabilistic transition. [Private Reconciliation](#private-reconciliation)
may check coverage without the branch. Keep P081-024's independence
rule. Two H suggestions are one family. Defer extraction until a
second independent owner and use demonstrate the same contract.

## Completed Implementation Sequence

1. Added accepted schemas and positive/negative fixtures for the hard-MVP contract
   families.
2. Mirrored the schemas into Node protocol contracts and registered all boundary uses in
   schema-gate.
3. Implemented the pure causal context, replication, and scoped-claim verification
   cores before daemon integration.
4. Migrated the named first consumers without changing their domain authority.
5. Added the P081 logical multi-node acceptance pack and connected its trace output
   to P074.
6. Synchronized every affected proposal row above as its implementation landed.

## Implementation Guidance

### Layering and Ownership

Recommended strata:

```text
protocol
  schema-backed DTOs, canonical payloads, constants, error vocabulary

causal-context core
  root/child/join derivation, canonicalization, receipt validation

replication core
  summary comparison, bounded delta planning, apply reports, profile traits

scoped-claims core
  request/presentation validation, verifier registry, verified-claim values

domain adapters
  Seed Directory, Contact Catalog, Room, Agora, AD, Sensorium, Agent

daemon / attached services
  authenticated caller binding, persistence, scheduling, transport, policy, audit
```

The first implementation may place very small causal types in `protocol` or
`host-vocabulary` rather than creating a crate prematurely. Replication and scoped
claim verification are substantial enough to justify substrate-free core crates once
their traits have two consumers. None of these core crates may depend on daemon,
HTTP, SQLite, async runtimes, UI, or a domain service.

### Causal Core Shapes

Illustrative Rust interfaces:

```rust
pub trait CausalContextCarrier {
    fn causal_context(&self) -> Option<&CausalContext>;
}

pub trait CausalContextFactory {
    fn root(&self, input: RootContextInput) -> Result<CausalContext, CausalError>;
    fn child(&self, parent: &CausalContext, input: ChildContextInput)
        -> Result<CausalContext, CausalError>;
    fn join(&self, parents: &[CausalContextRef], input: JoinContextInput)
        -> Result<CausalContext, CausalError>;
}

pub trait ExecutionReceiptSink {
    fn append(&self, receipt: &ExecutionReceipt) -> Result<(), ReceiptStoreError>;
}
```

`join` MUST deduplicate and canonicalize parent refs and enforce a configured maximum.
It does not inspect domain payloads. Receipt sinks append to the owning component's
temporal log or commit log; they do not all write to one database.

`operation/id` acts as the idempotency key for context creation. If the factory sees
the same `operation/id` with an identical canonical context request, it returns the
existing context. If the same `operation/id` is reused with different
`causation/refs[]`, parent, actor, or other context-defining fields, it fails with
`causal/operation-id-conflict`; the later caller must mint a new operation id.

`CausalContextCarrier` is intentionally read-only. Domain adapters attach context
through their own builders or constructors so P081 does not impose mutation
semantics on Scheduler, Sensorium, Artifact Delivery, or other carrier types.

Receipt emission is intentionally selective. The hard-MVP minimum is: append receipts
at authority boundaries, external effects, retry/cancel transitions, and terminal
states. Domains may emit additional local diagnostics, but P081 does not turn every
internal state transition into a shared protocol receipt.

Adapters should map existing fields without destructive migration:

```text
existing correlation/id         -> causal-context.correlation/id
existing causality_id           -> accepted upstream ref or context/id mapping
deferred operation/id           -> causal-context.operation/id or child operation
delivery/id / directive/id      -> effect/outcome refs, not replacement operation ids
local causation_tx_id           -> store-local projection link
```

### Replication Core Shapes

Illustrative interfaces:

```rust
pub trait ReplicatedFact {
    fn item_id(&self) -> &str;
    fn artifact_schema(&self) -> &str;
    fn canonical_digest(&self) -> &ArtifactDigest;
    fn origin_node_id(&self) -> Option<&str>;
    fn sequence_ref(&self) -> Option<&str>;
    fn item_kind(&self) -> ReplicationItemKind;
}

pub trait ReplicationSource<F: ReplicatedFact> {
    fn summary(&self, dataset: &DatasetRef) -> Result<ReplicationSummary, SourceError>;
    fn delta(&self, request: &ReplicationDeltaRequest)
        -> Result<ReplicationDeltaBatch<F>, SourceError>;
}

pub trait ReplicationSink<F: ReplicatedFact> {
    fn admit(&self, fact: F, context: &ReplicationAdmissionContext)
        -> ReplicationItemOutcome;
}

pub trait ReplicationProfile<F: ReplicatedFact> {
    fn profile_id(&self) -> &str;
    fn compare_sequence(&self, current: Option<&F>, candidate: &F)
        -> MergeDisposition;
    fn requires_tombstones(&self) -> bool;
    fn limits(&self) -> ReplicationLimits;
}
```

The source trait may gain an async adapter at the service layer, but the profile and
comparison logic should remain pure. HTTP, INAC, Artifact Delivery, or Matrix are
transports under the same contract, not part of the profile semantics.

The hard-MVP digest profile, `canonical-sequence-sha256-v1`, reuses each artifact's
canonical digest and canonicalizes only the profile-ordered sequence of
`(item-id, artifact-digest, item-kind)`. P081 does not define a second artifact
canonicalization system.

Cursor refs use the canonical on-wire form `cursor:<scheme>:<opaque>`. The profile
registry owns accepted schemes. The generic replication core validates lowercase
scheme shape and compares full strings, but never decodes or orders the opaque part.

`replication/retention-gap` is a typed outcome that stops hard-MVP delta application.
Automatic snapshot transfer is not part of the shared hard-MVP core unless a
consuming domain already defines and owns that recovery profile.

Persist per `(profile-id, dataset-id, source-node-id)`:

- highest accepted dataset epoch;
- last accepted cursor and summary digest;
- retention floor last observed;
- latest successful and failed sync time;
- bounded failure class and retry metadata;
- counted apply outcomes;
- no private artifact body in operator diagnostics.

### Scoped-Claim Core Shapes

The [P032 cross-artifact verification rule](032-key-delegation-passports.md#shared-verification-operations)
is broader than scoped claims. Its new
[Whisper profiles](013-whisper-social-signal-exchange.md#portable-verification-profiles)
reuse bounded evidence and the separation of verification from admission, but
do not make every stored signature a `scoped-claim-presentation.v1`. The existing
`ScopedClaimSuiteVerifier` owns request/nonce-bound predicates; P015 owns the
two-signature succession verifier, and LLR owns its accepted/current case effect.
Share lower-level byte/binding checks where their laws match. No new suite,
predicate, replay policy or P081 completion claim follows from that reuse.

Illustrative interfaces:

```rust
pub trait ScopedClaimVerifier {
    fn suite_id(&self) -> &str;
    fn verify(
        &self,
        request: &ScopedClaimRequest,
        presentation: &ScopedClaimPresentation,
        context: &ClaimVerificationContext,
    ) -> Result<VerifiedClaims, ClaimVerificationError>;
}

pub trait ClaimAdmissionPolicy {
    fn decide(
        &self,
        claims: &VerifiedClaims,
        operation: &ClaimedOperation,
    ) -> ClaimAdmissionDecision;
}
```

`VerifiedClaims` is deliberately not a capability grant and should expose no method
named `authorize`. The admission adapter combines verified claims with current
restrictions, revocation freshness, federation policy, Room policy, passport state,
and caller binding as required by the consuming operation.

The first consumers are the nym-authored Agora ingest path and the Room admission
path. Both consume `VerifiedClaims` as evidence and then call their own admission
policy; neither path treats a verified claim as an authorization grant.

**Evidence boundary, 2026-12-31.** At Node `1e42bfea5`, Agora calls the
adapter on ingest. Room exercises the service method in tests. P081-014
establishes verifier reuse. [P115 pilot A](115-scoped-subjects-and-identity-presentation.md#pilot-a)
tracks the separate caller evidence and replay orders. A local context
mismatch in Room can spend a nonce. Agora checks its candidate context
before nonce reservation.

The first suite adapter should reuse existing nym certificate verification and map
only:

- certificate freshness under the configured issuer policy;
- nym-key possession through a signature over the request-bound presentation digest;
- audience/request binding and certificate context scope coverage;
- certificate-authorized record or action class;
- available revocation/expiry evidence.

These are the positive allowlist for `orbiplex.nym-ed25519-cert.v1`. The suite MUST
NOT derive participant identity, reputation, unrestricted federation membership,
absence of sanctions, or any other predicate not explicitly listed above.

#### Receiver limit on claim lifetime {#claim-window}

**Design revision, 2026-12-31, P081-026.** Extend the
[existing replay rule](#resolved-deferred-decisions), item 4, with a
receiver limit on claim lifetime. A count limit
bounds simultaneous reservations. A signed expiry alone gives the
receiver no independent limit on how long a reservation lasts.

For each admitted audience and operation the receiver pins a finite,
positive maximum request lifetime and a separate bounded clock skew.
Before nonce reservation, check the following under that trusted policy.

1. Require `0 < expires/at − issued/at ≤ maximum` on the request. Check
   the presentation's own positive interval and containment in the
   request. A shorter presentation cannot cure an oversized request.
2. Require current validity of both records under the configured clock
   rule. Check all arithmetic, including expiry plus skew. Refuse missing
   bounds, overflow and excessive intervals without allocating a nonce
   or performing the effect. Do not truncate a signed interval.
3. For an accepted request preserve protection through the entire replay
   window, including skew and restart. Never shorten a live reservation
   on policy change or evict it to make room. Preserve the existing
   semantics for a repeated record and for a one-shot proof.

The profile owners must pin the numbers before enabling the revised
path. The one-minute example and an entry count give no such policy.
P081-012 and P081-014 retain their original evidence scope. Qualify
this additional check in [Room](070-room-primitive.md) and
[Agora](035-agora-topic-addressed-record-relay.md#p081-scoped-claim-ingest-path)
under [P115 pilot A](115-scoped-subjects-and-identity-presentation.md#pilot-a).

### Boundary Validation and Error Classes

All ingress and egress artifacts pass through schema-gate before typed parsing.
Runtime semantic validation additionally freezes at least these classes:

```text
causal/context-invalid
causal/actor-spoofed
causal/predecessor-limit-exceeded
causal/causation-refs-not-canonical
causal/operation-id-conflict
receipt/invalid-id-component
receipt/invalid-transition
receipt/missing-domain-evidence
receipt/unknown-effect-schema

replication/profile-unknown
replication/cursor-format-invalid
replication/cursor-rollback
replication/epoch-rollback
replication/digest-mismatch
replication/retention-gap
replication/item-invalid
replication/source-unauthorized
replication/transient-unavailable

claim/suite-unsupported
claim/audience-mismatch
claim/context-mismatch
claim/nonce-replay
claim/expired
claim/proof-invalid
claim/revocation-stale
claim/linkability-too-wide
claim/participant-id-disallowed
claim/nullifier-not-supported
```

Retryability is part of the error value, not an operator guess. Runtime errors SHOULD
carry a compact retry advice structure:

```text
{ code: "claim/nonce-replay", retryable: false }
{ code: "replication/source-unauthorized", retryable: false }
{ code: "replication/transient-unavailable", retryable: true,
  after/kind: "exponential-backoff", after/ms-min: 1000, after/ms-max: 60000 }
```

Retention gaps, stale revocation state, and transient source unavailability may be
retryable after refresh or a domain-owned snapshot transfer. Invalid proof, digest
mismatch, rollback, actor spoofing, and unsupported profiles are not retried without
a changed input or policy.

### Storage, Replay, and Bounds

- Causal contexts are immutable values. A component may inline them in a local fact
  or store them once by digest and reference them.
- Execution receipts use the Temporal Storage Convention and replay into
  component-local projections.
- Replication cursors and summaries are durable operational state, but replicated
  domain facts remain in domain-owned stores.
- Nonce replay state is bounded by `expires/at` plus configured clock-skew and
  survives daemon restart for that proof window. The reference Node implementation
  stores it in a node-owned, consumer-local durable registry backed by SQLite WAL,
  keyed by `(audience, context/domain, nonce)` with TTL cleanup after the proof
  window. The shared runtime defines the semantics; consumers own separate stores
  under their host-managed data directories rather than sharing a global replay
  authority.
- All arrays have explicit item caps; all artifacts have byte caps; all remote work
  has deadlines and bounded retries.
- Trace exports redact proof material, credential bodies, private artifacts, and raw
  idempotency keys.

### Named Acceptance Invariants

P081 acceptance uses named invariants so prose requirements map to concrete tests:

- `inv-p081-causation-ref-canonical-sort`: `causation/refs[]` deduplicates by string
  equality and sorts by fully-qualified ref string before digest/signature.
- `inv-p081-operation-id-conflict`: duplicate `operation/id` with different
  context-defining input fails with `causal/operation-id-conflict`.
- `inv-p081-no-participant-leak`: a scoped-claim presentation containing
  `participant:did:key:...` or any `participant:*` identifier at any depth is refused
  with `claim/participant-id-disallowed`.
- `inv-p081-nullifier-domain-separated`: the first certificate suite rejects every
  nullifier with `claim/nullifier-not-supported`; any future suite that accepts one
  must prove domain separation by audience and context, and globally reusable
  nullifiers remain invalid.
- `inv-p081-rollback-detected`: cursor rollback and epoch rollback are rejected
  before apply.
- `inv-p081-retention-gap-typed`: a retention gap is reported as
  `replication/retention-gap`, never as an empty delta.
- `inv-p081-apply-report-redacted`: apply reports expose counts, refs, digests, and
  refusal codes, but never artifact bodies.
- `inv-p081-receipt-bodyless`: receipts reject raw `body`, `payload`, `data`,
  `raw_content`, proof material, and oversized inline diagnostics.
- `inv-p081-effect-ref-known`: `effect/refs[]` and `outcome/refs[]` resolve to known
  schema/ref families before a receipt is accepted.
- `inv-p081-suite-allowlist-only`: the first Ed25519 suite emits only the allowlisted
  predicates and refuses widened or hidden predicates.

### Acceptance Shape

The repeatable hard-MVP acceptance profile uses distinct logical source and target
node identities and proves:

1. a scheduler-launched deferred operation retains canonical context through one AD
   delivery and Sensorium outcome;
2. P074 projection links those facts only through explicit strong identifiers;
3. Contact Catalog or Seed Directory sync resumes after interruption from its stored
   cursor without duplicate current facts;
4. cursor rollback, digest mismatch, and retention gap fail with distinct classes;
5. a valid scoped nym presentation succeeds only for its requested audience and
   context;
6. nonce replay, expiry, widened linkability, stale revocation evidence, and hidden
   participant-id leakage all fail closed;
7. operator diagnostics expose refs, digests, counts, and failure classes but no
   private payloads or proof secrets.

## Implementation Tracker

Status values: `todo`, `in-progress`, `done`, `deferred`.

| ID | Deliverable | Status | Done criteria / evidence |
|---|---|---|---|
| P081-001 | Freeze umbrella architecture, boundaries, hard-MVP scope, affected proposals, and implementation guidance | done | This proposal defines three separate primitives, explicit non-goals, initial contracts, first consumers, and blocker criteria. |
| P081-002 | Add canonical causal-context and execution-receipt schemas with fixtures | done | Schemas and fixtures cover canonical contexts, bodyless receipts, unknown fields, predecessor overflow, inline payload refusal, actor spoof semantics, operation-id conflict, invalid transitions, missing evidence, and unknown effect/outcome ref families. |
| P081-003 | Add replication summary, delta request, delta batch, and apply-report schemas with fixtures | done | Summary, delta request, delta batch, and apply-report schemas plus fixtures cover bounded limits, opaque cursors, canonical-sequence digests, tombstones, partial apply, retry advice, rollback, digest mismatch, and typed retention gaps. |
| P081-004 | Add scoped-claim request and presentation schemas plus suite/claim registry surface seed | done | Request, presentation, and claim-type registry schemas are present; the first two named claim types are seeded; core tests cover audience, context binding, nonce replay, expiry, linkability widening, and participant-id leak rejection. Durable nonce storage and the concrete Ed25519 nym-certificate adapter remain separately tracked by P081-012/P081-013. |
| P081-005 | Mirror all hard-MVP schemas into Node protocol contracts and register schema-gate boundaries | done | Node protocol mirrors exist for all hard-MVP schemas; schema-gate registers causal/receipt, replication, and scoped-claim families; contract tests validate positive fixtures, negative fixtures, and unsupported-boundary refusal. |
| P081-006 | Implement pure causal-context derivation, child, fan-in join, canonicalization, and receipt validation | done | `orbiplex-node-horizontal-protocol-core` implements substrate-free root/child/join helpers, byte-canonical causation refs, deterministic digests, exact `causal-context.v1` schema and major-version refusal, distinct non-canonical-ref and operation-conflict failures, an operation-context conflict registry, bounded predecessor validation, host-actor comparison, a one-way receipt transition graph, a shared component-domain-separated receipt-id builder, and known ref-family validation. Unit/property tests cover permutation invariance, unknown schema/version refusal, conflicts, overflow, actor spoofing, receipt-id separation, invalid transitions, and missing/unknown evidence. |
| P081-007 | Adopt causal context and receipts in Scheduler, Bounded Deferred Operations, Artifact Delivery, and Sensorium | done | All four consumers derive or preserve canonical context and append schema-gated receipt chains through the shared component-domain-separated receipt-id builder. Scheduler and Artifact Delivery preserve predecessor binding and exactly-once terminal restart/interruption facts; Sensorium outcomes and deferred status expose the canonical evidence without replacing their domain result contracts. |
| P081-008 | Align P074 trace schemas and first adapters with canonical causal context | done | Canonical `trace-event.v1` and `trace-link.v1` schemas are mirrored and schema-gated. `trace-explorer-core` projects Scheduler, Artifact Delivery, and Sensorium receipts into redacted events and explicit strong links; privacy tests prove that payloads and receipt diagnostics are not exported, and no global trace source of truth is introduced. |
| P081-009 | Implement transport-neutral bounded replication core and profile traits | done | `orbiplex-node-horizontal-protocol-core` implements cursor parsing, canonical ordered sequence digests, artifact-digest verification, summary comparison, rollback/digest/retention-gap decisions, profile and fact traits, bounded contiguous delta planning, pre-effect loop validation, and documented per-item partial apply reports. Mixed retention-window and arbitrary cursor tests preserve the opaque-cursor boundary. Contact Catalog and Seed Directory prove the shared boundary without moving domain merge authority into the core. |
| P081-010 | Adapt Contact Catalog trusted-provider sync to the shared replication contracts | done | Trusted-provider claim and tombstone refresh constructs schema-gated P081 batches, enforces direct source/origin binding and bounded apply before the existing SQLite merge, and keeps provider auth, private lookup, cursor, high-water, tombstone, and no-public-dump invariants green. |
| P081-011 | Add Seed Directory capability/revocation replication profiles | done | Capability and revocation lanes produce schema-gated summaries and bounded deltas, sign batches, verify source and every artifact independently, preserve revocation dominance, reject digest/source/rollback failures, and resume from persisted cursors after target restart. |
| P081-012 | Implement scoped-claim verifier registry and bounded durable nonce replay cache | done | The shared runtime schema-gates raw request/presentation values, dispatches allowlisted suites, binds request validity to presentation validity, rejects participant leakage and widened linkability, and uses bounded SQLite replay state that survives restart, expires by request window plus skew, and never evicts a live nonce to admit another proof. Tests cover concurrent cache instances, disabled/expired windows, and `(audience, context, nonce)` key separation. |
| P081-013 | Implement `orbiplex.nym-ed25519-cert.v1` scoped-claim adapter | done | The adapter verifies trusted council signatures, certified nym possession, freshness, request scope, linkability, and fresh local revocation evidence; golden tests cover fresh, expired, revoked, stale-revocation, signature-mismatch, widened-linkability, audience-mismatch, and unsupported-nullifier refusal. |
| P081-014 | Adopt scoped-claim verification in the nym-authored Agora ingest path and one Room admission path | done | Agora optionally consumes paired scoped request/presentation values inside `author/nym-proof`, verifies the signed candidate before consuming the nonce, binds the proof to canonical candidate bytes, bounds configured clock skew to 300 seconds, and then applies its own publish policy. `room-service` exposes a schema-gated scoped-claim join path with typed verification errors that binds room, nym, and current-certificate evidence before its independent local policy and transport authorization. Tests prove valid evidence can still be denied and nonce state is audience-partitioned. |
| P081-015 | Add repeatable multi-node P081 acceptance smoke and failure matrix | done | `node/tools/acceptance/p081-horizontal-protocol/run.py` executes 13 focused checks across one integrated Scheduler -> Artifact Delivery -> Sensorium causal chain, component receipts, Contact/Seed replication, restart resume, digest/source/rollback, audience/expiry/replay/revocation, and Agora/Room consumers. The Seed check uses distinct source/target node identities and durable stores, including target restart; this is a logical multi-node hard-MVP smoke, not a multi-process federation harness. The runner emits a metadata-only redacted `trace-event.v1` bundle under `target/`. |
| P081-016 | Synchronize affected proposals, Node implementation ledger/MVP tracker, architecture map, and MVP readiness snapshot | done | P015/P025/P035/P054/P058/P070/P074, Node MVP/implementation ledger, generated solution capability matrix, Solution 043, and the MVP readiness snapshot record the implemented hard-MVP surfaces and keep deferred mesh/ZK/universal migration work explicit. |
| P081-017 | Promote stable runtime ownership into solution components and capability sidecars | done | Solution 043 promotes separate causal-context, bounded-replication, and scoped-claims surfaces after each has at least two consumers; its sidecar keeps evidence mechanics distinct from domain authorization and merge authority. |
| P081-018 | Add Agora cross-relay mesh and range/Merkle digest profiles | deferred | Post-MVP resilience layer after bounded canonical-sequence profile measurements. |
| P081-019 | Add stronger anonymous-credential and non-revocation suites | deferred | Requires independent cryptographic review, conformance vectors, migration plan, and explicit privacy analysis. |
| P081-020 | Migrate additional Room, Inquirium, Marketplace, Contact Catalog, Messaging, Reputation, Governance, and Memarium consumers | deferred | Domain-by-domain post-MVP adoption; no blanket migration. Inquirium adoption remains subject to Open Question 5. |
| P081-021 | Define signed revocation-snapshot admission and attestation ownership | deferred | Post-MVP hardening after Open Question 6; the current certificate suite consumes host-verified snapshot state and does not authenticate the snapshot itself. |
| P081-022 | Admit signed status for Nymosium at the consuming host | todo | Mandatory for Alpha after P112-003. Reuse P081-012–014 and the P015 status checks. Bind exact scope, digest, signer mandate, coverage, revision and expiry. Reject a substituted snapshot, rollback and equivocation across restart. Supply [N11 and N17](112-nymosium.md#acceptance) reader vectors to P112-006. For the [DOK-05 candidate](015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#acceptance) replay SC02–08. For the DOK-01 r1 family include [EC03/08](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#acceptance). Distinguish stale evidence from a revoked slot and from certificate expiry. No dependency on P081-019 or the full P081-021 rollout. Compare delayed and unavailable closure under proposed V5 without importing issuer state. |
| P081-023 | Check [persona and proof linkage](#persona-proofs) after Alpha | deferred | After P112-019 and P081-022 specify a separate admitted profile and replay the [P112-018 traces](112-nymosium/persona-proof-feasibility.md#vectors) for NP02–NP06 and NP09–NP10. Include matching and mismatched proofs, the NP04 observer comparison and erasure on failure. Bind the reviewed profile. For H profiles require hidden qualification and current local clearance without redemption signals. For hold profiles distinguish readiness from commit. Preserve existing suite behavior and host ownership of status. |
| P081-024 | Decide [Private Reconciliation](#private-reconciliation) reuse | deferred | Assess the [P112-026 evidence](112-nymosium/private-reconciliation.md#acceptance) and independent consumer reports. Require distinct owners, mandates, units and retention clocks. Check independent closure, cohort isolation and omitted completion under PR01–PR04 and PR06. Record separate set and balance verdicts. Require PB07 or equivalent consumer evidence for amounts beyond the two synthetic PR05 branches. Defer extraction wherever evidence is missing. |
| P081-025 | Review Room nonce order with P070 | todo | Use one durable replay store for X and Y. Compare wrong room, invalid proof, missing or false `nym/certificate-current`, denial after binding, concurrent use and restart. Prefer binding audience, context, verified subject and the required true claim before reservation. Record a dated owner decision and model changed transitions before implementation. Preserve Agora's record-bound retry and the one-shot Room rule after binding. Track actual caller evidence in [P115-012](115-scoped-subjects-and-identity-presentation.md#tracker). |
| P081-026 | Enforce the [receiver window](#claim-window) | todo | P081 and consuming hosts pin lifetime and skew per operation. Check both intervals before reservation. Exercise zero, exact maximum, one tick over, short presentation under an oversized request, overflow, absent policy, clock boundaries, full store and restart. Assert refusal with no new reservation, preservation of live entries and ordinary reuse after expiry. Report Room and Agora separately. |
| P081-027 | Compare [private suggestion](#private-suggestions) transitions | deferred | [P112-028](112-nymosium/private-threshold-counting.md#suggestion-review) froze the P112-024 r2 design. Require [P112-027 finite evidence](112-nymosium/hidden-use-finite-experiment.md#closure), [P112-029 HP08](112-nymosium/hidden-use-protected-experiment.md#closure) and the [P104-033 HR08 assessment](104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#acceptance) on matching scope and manifest for any protected reuse. Compare MS01–MS07 with HA01–HA04 and HA06–HA08 by route, including the shared outcome and fixed batches with no demand. Reject exposure through receipts, cancellation, recovery or a second opportunity. Separate interruption from completion and loss at delivery. Compare witness views after settlement. Use HA05 only to check separation of release authority. No common runtime or change to P081-024 on H evidence alone. |
