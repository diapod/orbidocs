# Proposal 036: Memarium — Local Memory Organ for the Orbiplex Node

Based on:
- `doc/normative/20-vision/en/VISION.en.md` (Memarium definition, memory spaces)
- `doc/normative/40-constitution/en/CONSTITUTION.en.md` (Art. II.4, V.7 — Memarium as constitutional organ)
- `doc/normative/50-constitutional-ops/en/AUTONOMY-LEVELS.en.md` (memarium.read, memarium.index at A1/A2)
- `doc/project/30-stories/story-003-remote-memory-preservation.md` (remote memory preservation)
- `doc/project/40-proposals/012-learning-outcomes-and-archival-contracts.md` (archival contract family)
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md` (Agora orthogonality)
- `doc/project/40-proposals/079-cross-federation-alliance.md` (cross-federation alliance policy)
- `doc/project/50-requirements/requirements-003-memory-archivists.md` (archival handoff requirements)
- `doc/project/60-solutions/000-node/000-node.md` (node-attached roles, archivist/vault handoff)
- `doc/project/60-solutions/SOLUTIONS.en.md` (memarium provider as attached role)

## Status

Implemented v1

## Date

2026-04-14

## Executive Summary

Memarium is the local memory-and-knowledge organ of an Orbiplex Node. Its
constitutional mandate is to "preserve what should not disappear." This proposal
defines Memarium as an in-process Rust crate that participates in the Node's
middleware chain as a first-class `PeerMessageHandler`, giving it observational and
enrichment access to the message pipeline without introducing out-of-process
communication overhead.

The key decisions are:

1. Memarium is an **in-process crate** compiled with the daemon, not a separate
   sidecar process.
2. Memarium participates in the **middleware chain** by implementing
   `PeerMessageHandler`, gaining observation and enrichment capabilities on the
   peer message pipeline.
3. Memarium manages **four constitutionally defined memory spaces** (personal,
   community, public, crisis), each with its own encryption, replication,
   retention, anonymization, and right-to-forget policies.
4. Memarium is the Node's **local public memory**, orthogonal to Agora (remote
   public memory). An Agora client may record outbound submissions and their
   synchronization status as local Memarium facts.
5. Memarium exposes **host capabilities** (`memarium.read`, `memarium.write`,
   `memarium.index`, `memarium.cache`) consumable by agents at autonomy levels
   A1/A2 and by other middleware modules.
6. Memarium stands on the existing **storage trait boundary** (`StorageWrite`,
   `StorageRead`, `StorageReplay`) rather than inventing a parallel persistence
   mechanism.

## Context and Problem Statement

The Orbiplex vision document defines Memarium as "the memory-and-knowledge layer
whose purpose is to preserve what should not disappear." The constitution
(Art. II.4) elevates it to a named organ alongside Agent and Sensorium. Autonomy
level documents reference `memarium.read` and `memarium.index` as routine agent
operations.

Yet no implementation proposal exists. The current Node workspace has:

- a generic storage trait boundary (`storage/src/lib.rs`) with append-only commit
  log semantics, replay, import/export, and opaque payloads,
- storage backends (JSONL commit log, SQLite read model, projector, runtime),
- archival contract proposals (`ArchivalPackage`, `ArchivistAdvertisement`,
  `RetrievalRequest/Response`) in draft status,
- a middleware chain (`PeerMessageChain`) with `PreInput`, `InboundPeer`,
  `PreSend`, and `Audit` phases driven by `PeerMessageHandler` trait objects,
- Agora (proposal 035) as a topic-addressed record relay for remote public
  records.

What is missing:

- a domain layer that maps the four constitutionally defined memory spaces onto
  the storage boundary with space-specific policies,
- host capabilities for agents and middleware to read, write, index, and cache
  knowledge artifacts,
- chain participation that lets Memarium observe and enrich the peer message
  pipeline,
- a local record of Agora-bound submissions and their synchronization status,
- crisis space management as a constitutional duty.

## Goals

- Define Memarium as a full L2 organ with a clear trait boundary and runtime.
- Map the four memory spaces onto the existing storage boundary with explicit
  policy contracts.
- Integrate Memarium into the middleware chain as an in-process chain participant.
- Define host capabilities for agent and middleware consumption.
- Establish the Memarium-Agora relationship: local memory with optional remote
  publication tracking.
- Specify crisis space obligations and availability guarantees.

## Non-Goals

- This proposal does not define federated Memarium replication between nodes.
  That is future work once the local organ is stable.
- This proposal does not define the full curation or training pipeline. Those are
  downstream consumers of Memarium artifacts.
- This proposal does not require a specific full-text search or vector index
  implementation. Indexing strategy is a runtime concern. The solution-level
  boundary for semantic embeddings and vector backends is
  `doc/project/60-solutions/022-semantic-index/022-semantic-index.md`.
- This proposal does not freeze the archival contract schemas; it builds on them
  as currently proposed.

## Decision

### 1. In-Process Crate, Not Sidecar

Memarium is implemented as Rust crates compiled into the daemon binary:

- `memarium` — trait boundary, domain types, space policies, capability contracts
- `memarium-runtime` — default implementation over `StorageRuntime`

Rationale:

- Memarium is a constitutional organ, not an optional plugin. If the daemon is
  alive, Memarium must be alive. An out-of-process deployment adds a failure
  point to a component that has crisis-space obligations.
- Agents at A1/A2 perform `memarium.read` routinely within budgets. In-process
  calls avoid JSON serialization overhead on every read.
- The storage boundary (`StorageWrite`/`StorageRead`) is already in-process.
  Memarium adds a domain layer on top without duplicating persistence.
- The middleware chain's `PeerMessageHandler` trait is transport-agnostic. An
  in-process implementation is a first-class chain participant alongside
  out-of-process HTTP-backed handlers.

### 2. Middleware Chain Participation

Memarium integrates with the middleware chain through **observer slots** and an
optional **chain handler**, not through the main dispatch pipeline.

#### 2.1. Post-Chain Observation

Memarium participates in post-chain observation through a daemon-side adapter
(see proposal 027). The daemon owns the `PostChainObserver` trait and
`PostChainEvent` shape; `memarium-runtime` exposes the Memarium-domain
`observe_dispatch(message_kind, correlation_id, effective_payload)` entry point.
The adapter is invoked once per dispatch, after all chain phases complete
(including send, when a response was produced). At the daemon layer it can see:

- `input_payload` — the original envelope before any handler mutations,
- `effective_payload` — the envelope after all chain mutations,
- `response` — the response envelope (if any), after `pre-send` mutations,
- `outcome` — final dispatch outcome (`completed`, `handled`, `responded`,
  `dropped`, `unhandled`),
- `handler_id` — which handler claimed the message (when applicable),
- `message_kind`, `remote_node_id`, `correlation_id`, `elapsed`.

This is the primary integration point for fact recording. The daemon adapter
passes the Memarium-relevant slice of the event into the runtime, so Memarium
sees **what actually happened** (the effective payload, including modifications
by other middleware), not just what was originally submitted. This means
middleware that runs earlier in the chain (e.g. Agora on `PreInput` or
`InboundPeer`) can modify or annotate a message, and Memarium records the
modified version without depending on daemon-private dispatch types.

Future note: if the observation contract needs to grow beyond the current
`observe_dispatch(message_kind, correlation_id, effective_payload)` arguments,
the runtime-side abstraction should be a Memarium-domain value such as
`MemariumObservation`, not the daemon-private `PostChainObserver` or
`PostChainEvent`. `PostChainObserver` remains a daemon adapter concern;
`MemariumObservation` would be the stable semantic input understood by
`memarium-runtime`.

#### 2.2. Deklaratywne observe rules

Memarium does not hardcode which message types are worth remembering. Instead,
**each middleware declares what is a fact worth remembering** through a
`memarium` section in its own configuration.

Example: Agora declares in its config that `agora-record.v1` messages are
Agora-submission facts for the public space:

```json
{
  "agora": {
    "memarium": {
      "observe": [
        {
          "message_types": ["agora-record.v1"],
          "fact_kind": "agora-submission",
          "space": "public",
          "extract": {
            "topic": "payload.topic/key",
            "record_id": "payload.record/id",
            "content_hash": "payload.content/hash"
          }
        }
      ]
    }
  }
}
```

The daemon's existing configuration merge strategy (`deep_merge(factory_config,
node_config)`) naturally combines `memarium` sections from all middleware
configs into one effective observe rule set. Memarium compiles these rules at
startup, just as the daemon compiles `Predicate` filters for middleware
dispatch.

At runtime, when a post-chain observer event arrives:

1. match `message_kind` against compiled `message_types`,
2. optionally evaluate a `condition` predicate,
3. extract fields from the **effective payload** using declared paths,
4. build a `MemariumFact` with the declared `fact_kind` and `space`,
5. append to the target space.

This design has three consequences:

- **Memarium knows no semantics.** It is a fact-recording machine driven by
  data. Adding a new middleware that wants facts recorded requires zero changes
  to Memarium.
- **Middleware is the semantic expert.** Agora knows that `agora-record.v1` on
  topic X is worth remembering. Dator knows that `service-offer.v1` is worth
  tracking. Each module defines this at its own boundary.
- **The operator has control.** Node config can override any middleware's
  `memarium` section: disable observation, add new types, change target space.
  Standard `deep_merge` semantics apply.

#### 2.3. Phase Observers (optional)

For fine-grained observation, Memarium may also register as a **phase observer**
on specific chain phases (`pre-input`, `inbound-peer`, `pre-send`). Phase
observers are invoked after each phase completes — including when a handler
caused an early exit. They receive the input and effective envelopes for that
phase, plus the phase outcome and claiming handler identity.

Phase observers are optional in MVP. The post-chain observer covers the primary
use case (recording what happened). Phase observers add visibility into *where*
in the pipeline mutations occurred.

#### 2.4. PreInput Chain Handler — `MemariumContextEnricher` (optional)

Registers on the `PreInput` chain as a standard `PeerMessageHandler`. Before
inbound messages reach domain handlers, Memarium may annotate or enrich the
message context with cached knowledge artifacts relevant to the message type or
topic.

Returns `Passthrough` or `Annotate` (enrich context without modifying
payload). Never blocks or drops.

This handler is optional in MVP and may be deferred until agent integration
matures.

#### 2.5. What Memarium Does NOT Do in the Chain

- Does not implement `ServiceDispatchExecute`. Memarium is not a service
  processor; it does not handle work orders.
- Does not return `Drop`, `Reject`, `Return`, `Rewrite`, or `Respond` from any
  handler position. Memarium observes and enriches; it does not gate or mutate
  the pipeline.
- Does not participate as a handler in `InboundPeer`, `InboundBroadcast`,
  `InboundLocal`, or `PreSend` chains. Its handler surface is minimal: PreInput
  (optional enrichment only). Its observation surface is post-chain observer
  (always) and optionally per-phase observers.

### 3. Four Memory Spaces

Each memory space is a policy-governed domain partition within Memarium's storage
layer. Spaces are not separate databases; they are policy envelopes over the
shared storage boundary.

#### 3.1. Space Definitions

| Space | Purpose | Encryption | Replication | Retention | Right to Forget |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Personal** | Notes, world models, private idiolect, personal knowledge artifacts | Mandatory, operator-held key | Never leaves node without explicit export | Operator-controlled | Immediate on operator request |
| **Community** | Survival guides, legal knowledge, first-contact protocols, shared group knowledge | Mandatory, group-held key | Federated: bounded to peers sharing the local node's `federation_id` (Proposal 076); never crosses a federation boundary implicitly (future) | Group policy | Group-governed procedure |
| **Public** | Culture, texts, recordings, maps, libraries, Agora sync status | Optional (integrity-only by default) | May use Agora as remote substrate | Policy-controlled, defaults to durable | Tombstone with trace |
| **Crisis** | Emergency caches, triage procedures, survival knowledge, escape kits | Mandatory, operator-held key | Explicit crisis-replication policy | Constitutional minimum: must not expire without operator action | Restricted: crisis material persists unless operator overrides |

#### 3.2. Space as Policy Envelope

A `MemariumSpace` is not a storage backend; it is a typed policy contract:

```
MemariumSpace {
    space_id:          SpaceId,          // personal | community | public | crisis
    encryption_policy: EncryptionPolicy, // mandatory | optional | integrity-only
    replication_scope: ReplicationScope, // local-only | federated | agora-eligible
    retention_policy:  RetentionPolicy,  // operator | group | constitutional-minimum
    forget_policy:     ForgetPolicy,     // immediate | governed | tombstone | restricted
}
```

The storage layer sees opaque `StreamId` values. Memarium maps
`(SpaceId, artifact_kind)` to stream naming conventions and attaches policy
metadata through `RecordMetadata.policy_refs` and `RecordMetadata.attributes`.

`ReplicationScope::Federated` resolves against the local node's configured
`federation_id` (Proposal 076): a peer is in scope only when it shares that
`federation_id`, verified through the same root trust the node already uses for
discovery, never through an ad hoc trusted-peer allowlist. This is a hard
ceiling, not a default that a "group" concept may widen — a lighter,
cross-cutting cooperation concept that spans federations (Proposal 076 Open
Question 1) operates at the Room/Whisper/Corpus layer and must not cause
Community-space replication to cross a federation boundary on its own. See
*Space Boundaries Are Enforcement Points* below for how such sharing happens
instead.

#### 3.3. Space Boundaries Are Enforcement Points

Cross-space operations (e.g., promoting a personal artifact to community or
public) are explicit transitions with policy checks. A personal artifact does not
become public by accident. Promotion requires:

- explicit operator or agent action with sufficient autonomy level,
- policy validation at the target space boundary,
- a new Memarium fact recording the promotion with provenance.

The same discipline covers federation boundaries. Community-space knowledge
does not cross into another federation by accident, either: if a
cross-federation group or alliance (Proposal 079) needs to share it, that is
the same explicit Community-to-Public promotion, riding Agora's
federation-agnostic substrate, with the same policy validation and provenance
fact. `alliance-policy.v1` may be an admission input for cross-federation
cooperation, but it never widens Memarium Federated replication and never
promotes memory as a side effect of shared Room/group membership.

### 4. Domain Types

#### 4.1. `MemariumEntry`

The unit of knowledge stored in Memarium. This is an internal domain type, not
the public wire schema:

```
MemariumEntry {
    id:            EntryId,
    space:         SpaceId,
    artifact_kind: ArtifactKind,       // knowledge-artifact | learning-outcome |
                                       // agora-sync-record | archival-receipt |
                                       // crisis-procedure | free-form-note | ...
    tags:          Vec<Tag>,
    classification: Classification,    // classification.v1 source/effective label
    payload:       PayloadEnvelope,    // opaque body, explicit encoding/encryption envelope
    attributes:    Map<String, String>,// filterable/indexable metadata
    occurred_at:   Timestamp,          // domain time
    recorded_at:   Option<Timestamp>,  // storage acceptance time
}
```

Entries are immutable facts. Updates are new entries with provenance links to
prior entries. `classification.source_tier` is stamped at write/ingress time and
is immutable; declassification is represented by append-only policy facts and
an exact boundary projection, not by rewriting the entry. A context-free read
returns the source tier plus the complete trail, because a surface/topic-bound
exception cannot define one global lowered tier.

The entry payload is normalized before storage:

```
PayloadEnvelope {
    encoding:   PayloadEncoding,        // plaintext-json | sealed-json-v1 | sealed-bytes-v1
    media_type: Option<String>,
    body:       JsonValue,
    encryption: Option<EncryptionEnvelope>,
}
```

Earlier sketches placed `content_hash` and `provenance` directly on
`MemariumEntry`. MVP keeps those concerns stratified:

- content hashing belongs below or beside the Memarium domain contract until a
  canonical digest policy is defined for plaintext bodies, sealed envelopes,
  storage records, and higher-level artifacts;
- entry provenance is represented through attributes such as `source/entry-id`,
  `source/space`, and `promotion/reason`, or through a future provenance
  envelope once multiple concrete provenance modes justify it.

#### 4.2. `MemariumFact`

A lightweight record of an observed event relevant to memory. This is an
internal domain type, not the public wire schema:

```
MemariumFact {
    id:                    FactId,
    space:                 SpaceId,
    fact_kind:             FactKind,     // agora-submission | sync-confirmed |
                                         // archival-handoff | promotion |
                                         // agent-read | agent-cache-miss | ...
    tags:                  Vec<Tag>,
    classification:        Classification,
    fields:                Map<String, JsonValue>,
    source_message_kind:   Option<String>,
    source_correlation_id: Option<String>,
    recorded_at:           Timestamp,
}
```

Facts are the primary output of the post-chain observer. When a dispatch event
matches a compiled observe rule, Memarium builds a `MemariumFact` from the
extracted fields and appends it to the declared space. For example, Agora's
observe rule for `agora-record.v1` produces a fact of kind `agora-submission`
in the public space with topic, record id, and content hash extracted from the
effective payload.

Subsequent events (relay confirmation, failure, timeout) produce follow-up facts
(`sync-confirmed`, `sync-failed`, `sync-timeout`). No entry is mutated; the
current status is derived from the latest fact in the chain.

Like entries, facts carry first-class `classification.v1` labels. The label is
not stored inside `fields`; `fields` remain fact-kind-specific open-world data.
During the compatibility window, unlabeled producers may be stamped as
`Personal` with ingress quarantine, but the stable direction is explicit
classification on every write path.

Earlier sketches used top-level `subject` and `detail` fields. MVP represents
those concepts through fact-kind-specific `fields`: an entry-related fact may
carry `entry_id`, while an Agora fact may carry `topic`, `record_id`, and
`content_hash`. `source_message_kind` and `source_correlation_id` record the
minimal observer provenance without forcing every fact into an entry-subject
shape.

#### 4.3. `MemariumIndex`

An eventually-consistent read model derived from entries and facts:

```
MemariumIndex {
    space:           SpaceId,
    entry_count:     u64,
    last_updated_at: Timestamp,
    // Backend-specific index structures (tags, full-text, semantic)
    // are runtime concerns, not protocol contracts.
}
```

The index is a projection, not a source of truth. It can be rebuilt from the
commit log at any time.

### 5. Host Capabilities

Memarium exposes the following capabilities to agents and middleware through the
daemon's host capability surface:

| Capability | Autonomy | Description |
| :--- | :--- | :--- |
| `memarium.read` | A1+ | Read entries by id, by tag, by artifact kind, within a space. Returns matching entries respecting space policy. |
| `memarium.write` | A1+ | Append a new entry to a space. Subject to space policy validation. |
| `memarium.index` | A2+ | Query the index for entry counts, tag distributions, recent activity within a space. |
| `memarium.cache` | A1+ | Read-through cache: attempt index lookup, fall back to full scan, cache result. |
| `memarium.promote` | A0 | Promote an entry from one space to another. Requires operator approval by default (A0) because it crosses policy boundaries. |
| `memarium.forget` | contextual | Request right-to-forget on an entry. The required autonomy depends on space, outcome, and caller authority: personal immediate forget may be delegated through tightly scoped passports; public tombstone and shared-memory forget requests require operator approval or governed workflow; crisis forget is restricted. |
| `memarium.declassify` | A0 | Append a declassification/quarantine policy fact. Declassification never rewrites the source fact; it is authorized through `memarium-declassify@v1`, bound by space, surface, topic class, mode, and tier transition. |
| `memarium.quarantine` | A0 | List or append terminal accept/reject policy facts for pending quarantined entries and facts. It is a space-scoped grant used by operations on the `memarium.declassify` endpoint. |

These capabilities are registered through the same host capability binding
mechanism used by middleware modules (`/v1/host/capabilities/memarium.*`).
In-process callers (agents, NSE hooks) invoke them directly through trait
methods; out-of-process callers (middleware modules) invoke them through the
existing host capability HTTP surface.

Point reads retain an O(n) scan as the correctness fallback because the
storage-layer `RecordId` is not the Memarium domain id. The default Node runtime
now composes a rebuildable SQLite sidecar keyed by EntryId/FactId; write paths
also stamp storage `idempotency_key`, so sidecar rebuild or replacement does
not change the Memarium domain contract.

For `memarium.forget`, "operator approval" may later be represented as a
remembered operator decision rather than a one-click prompt for every request.
For example, the operator may allow a participant, agent, or module to forget a
bounded class of entries by default: one participant's personal entries, one
artifact kind, one memory class (`personal`, `community`, `public`), or a wider
scope explicitly accepted by the operator. Such remembered approvals are policy
facts with scope, reason, issuer, and revocation path; they do not let an agent
self-escalate beyond its contract.

### 6. Memarium-Agora Relationship

Agora is remote public memory (a topic-addressed record relay operated by
umbrella operators). Memarium is local memory of the Node.

Their relationship:

1. **Agora does not depend on Memarium.** A node may operate Agora without
   Memarium, and vice versa.
2. **Memarium records Agora-bound submissions through observe rules.** Agora
   declares in its configuration which message types are facts worth
   remembering. Memarium's post-chain observer matches these rules against
   dispatch events and records `MemariumFact` entries in the public space.
   Memarium itself has no knowledge of Agora semantics.
3. **Memarium tracks synchronization status.** Confirmation or failure of Agora
   relay acceptance is recorded as subsequent facts (`sync-confirmed`,
   `sync-failed`, `sync-timeout`) through additional observe rules. The current
   status of an Agora-bound entry is derived from the latest fact in the chain.
4. **Memarium is the local cache of what the node contributed to Agora.**
   An agent can query Memarium for "what did I submit to topic X?" without
   querying the remote relay.
5. **Agora is one possible substrate for Memarium's public space**, but not
   the only one. Memarium may also use direct peer replication, archivist
   handoff, or local-only retention for public artifacts.

### 7. Archival Integration

Memarium integrates with the archival contract family (proposal 012) as follows:

1. `LearningOutcome` from room correction flows may be promoted to
   `KnowledgeArtifact` and stored as a `MemariumEntry` in the appropriate space.
2. When an entry is selected for archival handoff, Memarium records the
   `ArchivalPackage` preparation and handoff lifecycle as append-only facts.
   The Node control implementation preflights package reads before submission,
   submits package deliveries through Artifact Delivery, and records
   `archival-handoff-requested` followed by either `archival-handoff-accepted`
   or `archival-handoff-failed`; failed facts include the failed package index
   and the indices already submitted, because transport rollback is not part of
   the v1 handoff contract.
3. `ArchivistAdvertisement` records received from peer archivists may be cached
   in the community or public space for later archivist selection.
4. `RetrievalRequest` for previously archived material is a queued outbound
   control flow: the Node builds a `retrieval-request.v1` artifact, submits it
   through Artifact Delivery, records `archival-retrieval-requested`, and records
   `archival-retrieval-unavailable` if the outbound request cannot be queued.
   `RetrievalResponse` admission and materialization remain a separate future
   archivist-service path; when added, it must append `found`, `denied`,
   `unavailable`, or `tombstoned` facts and materialize returned entries only
   through the normal Memarium write path.

### 8. Crisis Space Obligations

The constitution (Art. V.7) states that Memarium may maintain crisis spaces and
emergency caches if they serve to protect people. This proposal treats the crisis
space as a constitutional obligation, not an optional feature:

1. Crisis entries have a constitutional minimum retention: they must not expire
   without explicit operator action.
2. Crisis space encryption uses operator-held keys, not group keys. In a crisis,
   the operator must be able to access the material without group consensus.
3. Crisis replication policy is explicit and separate from general federation
   replication. A node may replicate crisis material to designated crisis peers
   without general federation membership.
4. Crisis procedures (triage, shelter info, legal contacts, escape kits) are
   pre-populated from a constitutional seed set and updated through explicit
   operator or federation action.

### 9. Crate Boundary

#### `memarium` crate

Defines:
- `MemariumSpace`, `SpaceId`, policy types
- `MemariumEntry`, `EntryId`, `ArtifactKind`
- `MemariumFact`, `FactId`, `FactKind`
- `MemariumRead` trait (query entries, facts, index)
- `MemariumWrite` trait (append entries, record facts)
- `MemariumIndex` trait (query projections)
- `MemariumError` error model
- Host capability request/response types

Does not depend on storage backend crates.

#### `memarium-runtime` crate

Implements:
- `MemariumRead`, `MemariumWrite`, `MemariumIndex` over `StorageRuntime`
- Space-to-stream mapping and policy enforcement
- `MemariumRuntime::observe_dispatch(...)` as the neutral post-chain observation
  port over Memarium-domain data
- `ObserveRuleCompiler` — compiles observe rules from merged middleware config
- optional `MemariumContextEnricher` semantics over Memarium-domain input
  (daemon-side chain adapters remain outside this crate)
- Index projection from commit log (via `storage-projector` patterns)

Depends on: `memarium`, `storage`, `storage-runtime`. It does not depend on the
daemon crate or daemon-private peer-message chain traits.

#### `daemon` integration layer

Implements:
- `MemariumPostChainAdapter` implementing the daemon-private
  `PostChainObserver` trait
- mapping from `PostChainEvent` to
  `MemariumRuntime::observe_dispatch(message_kind, correlation_id,
  effective_payload)`
- runtime construction from effective daemon/middleware config

Depends on: `memarium`, `memarium-runtime`, `storage-runtime`, and daemon-private
peer-message chain types.

The post-chain adapter is daemon-side because `PostChainEvent` and
`PostChainObserver` are daemon-private peer-message types. Hosting the adapter in
`memarium-runtime` would force the runtime crate to take a dependency on daemon
internals, violating the stratification contract: the L2 runtime does not depend
on L3 daemon types.

## Proposed Crate Layout

```
node/
  memarium/
    Cargo.toml
    src/
      lib.rs          -- trait boundary, domain types, policy contracts,
                         ObserveRule, ObserveRuleSet
  memarium-runtime/
    Cargo.toml
    src/
      lib.rs          -- runtime implementation and observe_dispatch port
      compiler.rs     -- ObserveRuleCompiler (config → compiled rules), if split out
      enricher.rs     -- future Memarium-domain enrichment semantics, if needed
      projection.rs   -- index projection from commit log
    tests/
      ...
  daemon/
    src/
      memarium_adapter.rs -- daemon-side PostChainObserver adapter:
                            PostChainEvent → MemariumRuntime::observe_dispatch(...)
```

## Design Principles

1. **Facts over state**: Memarium stores immutable facts and entries. Status is
   derived from the latest fact in a chain, not from mutable state.
2. **Spaces are policy, not storage**: All four spaces share the storage
   boundary. Spaces are enforcement envelopes that govern what happens to data,
   not where it physically lives.
3. **Observation through observer slots, not dispatch handlers**: Memarium uses
   post-chain and per-phase observer slots that are invoked unconditionally,
   regardless of handler short-circuits. It does not participate in dispatch
   decisions.
4. **Declarative observe rules, not hardcoded semantics**: Memarium does not
   know what is worth remembering. Each middleware declares its own observe
   rules. Memarium compiles and executes them. This eliminates coupling between
   the memory organ and the semantic modules it observes.
5. **Agora orthogonality preserved**: Memarium does not depend on Agora. Agora
   does not depend on Memarium. Agora declares observe rules in its config;
   Memarium executes them without Agora-specific knowledge.
6. **Crisis is a duty, not a feature**: Crisis space has constitutional retention
   guarantees. It is not gated behind configuration or feature flags.

## Trade-offs

1. **In-process vs. out-of-process**:
   - Benefit: zero serialization overhead, guaranteed co-lifecycle with daemon,
     direct storage access.
   - Cost: Memarium is coupled to the Rust toolchain and daemon binary. A future
     operator who wants a non-Rust Memarium provider would need to introduce a
     proxy layer.
   - Mitigation: the trait boundary is thin and transport-agnostic. A future
     `MemariumHttpProxy` implementing the same traits is straightforward.

2. **Observer slots vs. dedicated API only**:
   - Benefit: Memarium sees the full message flow, including effective payloads
     after middleware mutations, without explicit notification plumbing.
   - Cost: Memarium depends on the observer slot contract and chain lifecycle.
   - Mitigation: Observers are fire-and-forget with no influence on dispatch.
     The coupling is observational, not decisional.

3. **Declarative observe rules vs. hardcoded fact recording**:
   - Benefit: zero coupling between Memarium and middleware semantics. Adding
     a new middleware that wants facts recorded requires no Memarium changes.
   - Cost: more configuration surface; observe rules must be validated at
     startup.
   - Mitigation: rule compilation is one-time at startup; the rule contract
     is small (message types, fact kind, space, extract paths, optional
     condition).

3. **Four spaces with policies vs. one flat store**:
   - Benefit: constitutionally correct, explicit enforcement boundaries, clear
     audit semantics.
   - Cost: more validation surface, policy management complexity.
   - Mitigation: spaces share one storage boundary; the overhead is in policy
     checks, not in storage duplication.

4. **Facts-over-state vs. mutable status fields**:
   - Benefit: append-only semantics, full audit trail, "as of" queries, no lost
     updates.
   - Cost: deriving current status requires scanning fact chain (mitigated by
     index projection).
   - Mitigation: `MemariumIndex` is a projection that caches derived state;
     point-read scans are acceptable for MVP and become a sidecar trigger only
     when p95 latency or per-space record counts exceed the operator budget.

## Failure Modes and Mitigations

| Failure Mode | Impact | Mitigation |
| :--- | :--- | :--- |
| Storage backend unavailable | Memarium cannot record facts or entries | Daemon enters degraded state; Memarium audit observer logs warnings but does not block pipeline (Audit is fire-and-forget). |
| Index projection falls behind commit log | Stale query results from `memarium.index` and `memarium.cache` | Index staleness is visible; consumers may fall back to direct scan. Projection catch-up is automatic on recovery. |
| Crisis entries accidentally deleted by operator | Loss of constitutional-minimum material | Forget policy for crisis space is `restricted`; deletion requires explicit constitutional override, not standard forget flow. |
| Personal entry promoted to public without operator consent | Privacy breach | Promotion requires A0 (operator approval). Cross-space promotion is never automatic. |
| Agora sync fact chain diverges from actual relay state | Node believes submission succeeded when it failed, or vice versa | Periodic reconciliation: agent may compare local sync facts against Agora relay query results and record correction facts. |
| Post-chain observer adds latency to message pipeline | Degraded peer message throughput | Observers are fire-and-forget by design. Writes are asynchronous appends to the commit log. |
| Observe rule extract path references a missing field | Fact recorded with incomplete fields | Extract paths that resolve to `null` are preserved as explicit `null` in the fact fields. Rule compilation validates path syntax at startup; missing runtime values are not errors. |
| Middleware config declares an invalid observe rule or non-existent space | Daemon would silently lose expected memory | Observe rule compilation fails startup/config activation; invalid rules are not skipped with a warning. |

## Resolved Decisions

1. `MemariumContextEnricher` is a read-only Memarium-domain trait. The daemon
   keeps it disabled by default; any attached PreInput adapter may annotate but
   must not mutate, drop, or admit peer messages.
2. The minimal crisis seed set is owned by Proposal 039 and applied
   synchronously during daemon startup. Seed v1 is intentionally unsigned and
   compiled into the reviewed Node binary; its pinned digest detects
   same-version drift. A future file-loaded seed requires a separate signature
   authority decision.
3. Community group keys are managed outside Memarium. Memarium enforces sealed
   payload envelopes and records facts; it does not own group-key lifecycle.
4. Agora sync fact reconciliation is append-only. Agora owns the semantic
   observe rules; Memarium records submission/confirmation/failure/timeout
   facts and allows later reconciliation facts without depending on Agora
   internals.
5. `MemariumFact.fields` remains open JSON throughout v1 with bounded shape and
   size. Semantic validation belongs to the domain owner that emits the fact.
6. `ArtifactKind` is an open token string in v1, not a closed enum.
7. Observe rule extraction uses simple literal dot paths only. Rule compilation
   rejects empty, wildcard, and array-index path syntax; missing runtime values
   are preserved as explicit `null` fields.
8. Observer slots are supported by both daemon in-process observers and
   middleware phase/post-chain observer routes. The Memarium runtime consumes
   the neutral `MemariumObservation` value and never depends on daemon-private
   peer-message types.

## Local custody of direct publication copies {#f2f-storage}

Proposed for [P040-F2F-002](040-custodial-redelivery-and-tombstones.md#f2f-tracker)
and [P042-F2F-002](042-inter-node-artifact-channel/f2f-admission-integration.md#storage).
Use the [P042 evidence levels](042-inter-node-artifact-channel/f2f-admission-baseline.md#evidence).
Bind a private claim to one verified attempt. Read its committed outcome
and its current availability separately, including after rotation.
Reuse the existing content store and owner-scoped facts. Keep the verified
record or opaque deposit separate from observations of sender, path,
time, authority and retention. Bind each claim to the admitted local
owner and space. Carry [P065 accounting references](065-local-relationship-layer/f2f-policy-baseline.md#limits)
from the verified host decision into P040 reservation and commit.
Reconcile the same forwarding contact's usage across device changes.
Never infer ownership from a node or add a friend's copy to a public
collection. Shared storage cannot reveal another owner's hold or
extend access. Rebuild only authorized views on restart.

Apply [P040 owner isolation](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#isolation)
at write, recovery and read. Reuse P036-014 producer bindings and
withdrawals. P036-012/013 and P024-011–013 govern human views. A sealed
deposit never enters those views. Scope the private receipt independently
of the admitted bytes. Exclude both from ordinary export and backup
unless a separate basis covers the specific operation.

At [FD06](042-inter-node-artifact-channel/f2f-disposition-probes.md#fd06)
supply B's allocation and a replacement under the same name.
[FD08](042-inter-node-artifact-channel/f2f-disposition-probes.md#fd08)
models a committed payload with a missing private receipt. At live
integration repeat with a separate store and Memarium as receipt
owner. Recover the receipt by the original commit without a second
payload write or a new claim. In
[FI08](042-inter-node-artifact-channel/f2f-admission-integration.md#fi08)
reopen each store independently. A committed copy with a missing
receipt needs repair. An uncommitted reservation needs fresh checks
of the original producer binding, allocation and deadline.

Use existing bounded hold and erasure mechanisms where their contract
fits. A single authorized deposit needs no dataset replication, public
index or relay service. Test F2F03, F2F06 and F2F09 against those limits.
Compare the [deadline and claim](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#lifetime)
with the actual durable commit. For [P040-F2F-005](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return)
exercise the archival request builder and the reverse AD delivery.
Check the returned original against the transfer digest after restart.
A parsed envelope, archived fact or queued retrieval cannot establish
that result.

In the [F2F06 cutover run](040-custodial-redelivery-and-tombstones.md#f2f-cutover)
reopen the existing claim in the same private space. Retain its exact
bytes, debit and deadline. Accept a new recovery binding only from
the verified owner path. Never derive it from a replacement node ID.
For new sealed deposits supply P042-F2F-006 with a current blob fixture
and a historical return control. If the existing envelope cannot carry
the current signer, record the missing binding and require a reviewed
successor before enabling new writes.

Supply [FW02](042-inter-node-artifact-channel/f2f-wire-probes.md#fw02)
with matching inline and nested-reference controls. Keep the saved
ciphertext for [FW07](042-inter-node-artifact-channel/f2f-wire-probes.md#fw07).
Check that returning it through recovery leaves the deposit unchanged.

## Federated Replication Through AD/INAC

Planned post-MVP continuation (2026-10-11), owned jointly with
[S002 Memarium](../60-solutions/002-memarium/002-memarium.md#federated-replication).
Compose [P081 replication contracts](081-horizontal-protocol-primitives.md)
with [S023 Artifact Delivery](../60-solutions/023-artifact-delivery/023-artifact-delivery.md)
and private INAC transfer. P081 owns bounded summary/delta/cursor mechanics;
Memarium owns eligibility, merge and space policy; AD owns delivery and exact
acceptor dispatch. Public P2P replication is an explicit alternative to Agora,
not an automatic fallback. Existing archival handoff/retrieval submissions
and P040 custody are antecedents, not evidence of this replication profile.

### Implementation Recommendations

Define a Memarium replication profile over existing entry/fact identities and
P081 dataset/source/sequence/digest bindings. Carry bounded batches with content
references, classification and source provenance; verify referenced payload bytes
and authorization before materialization through ordinary Memarium writes.
Do not replicate private local paths, host keys or raw database files.

Admission requires independently authorized source, destination, operation and
space. A community peer is not automatically entitled to every community entry;
personal space requires explicit export, and crisis replication retains its
separate operator policy. Re-evaluate export/declassification and revocation at
send and receive time. Replication preserves labels and never elevates a received
claim into locally trusted knowledge merely because its transport is valid.

Reuse P081 bounded apply, tombstone/retention-gap outcomes and per-source progress;
advance cursors only after domain commit, not AD queue acceptance. Pin the profile's
conflict and partial-apply rules. A gap requires an explicit authorized snapshot
recovery profile, not silent cursor advancement. Journal progress with accepted
facts and rebuild projections using S028; duplicate/reordered batches and echo
loops must not duplicate facts or resurrect tombstoned material. AD handles
delivery retries; S020 may launch bounded reconciliation, not a second send loop.

### Replication Tracker

All rows remain `todo`; the completed local organ baseline is unchanged.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P036-001 | Freeze Memarium replication profile | todo | P081/S043, S023, S028 | Pin dataset/source identity, exact schemas, payload references, space grants, labels, merge/tombstone/partial-apply rules, cursor persistence, gap recovery and bounded retention. Include negative cross-space/export fixtures. |
| P036-002 | Compose replication source and acceptor | todo | P036-001 | Existing Memarium source/write ports, shared bounded replication and AD/INAC are composed without a new listener, merge engine or transport queue. One authoritative acceptor validates before effects and atomically/journaledly associates applied facts and progress. |
| P036-003 | Retain multi-node replication acceptance | todo | P036-002 | Real authorized community and explicit public-P2P exchange survives outage, restart, duplicate/reordered batches and partial apply. Personal/crisis-policy violations, stale declassification, digest mismatch, tombstone resurrection and retention gaps refuse or surface the declared recovery state. Ledger/status distinguish delivered from applied. |

## Fact Retention Horizons and Personal Records (2026-10-27)

Planned continuation, owned jointly with
[S002 Memarium](../60-solutions/002-memarium/002-memarium.md#fact-retention-horizons-and-personal-records).
It is consumed by
[P013 dormant-fact resonance](013-whisper-social-signal-exchange.md#dormant-fact-resonance-2026-10-27)
and exercised by [Story 014](../30-stories/story-014-dormant-contest-entry.md).

### Current State (2026-10-27)

- **Fact.** `RetentionPolicy` in `node:memarium/src/lib.rs` is a qualitative
  label (`operator_controlled`, `group_governed`, `constitutional_minimum`)
  without a duration.
- **Fact.** Runtime expiry exists only for cache entries
  (`cache_max_ttl_seconds`, 300 seconds in personal space;
  `node:memarium-runtime/src/lib.rs`).
- **Fact.** `retention/max-duration-sec` in `node:memarium/src/export.rs` bounds
  archival export packages, not stored facts.
- **Fact.** `memarium.forget` addresses entries, records a decision and hides
  them in read projections. It neither physically deletes source bytes nor
  addresses Agent facts written through `write_fact`. The
  30-day default seen in Whisper material belongs to the local metadata view of
  `whisper-trace.v1`, not to Memarium.

The gap is minimization rather than usefulness. Nothing expires unless someone
remembers to forget it, and a participant cannot state that one record should
outlive the usual horizon.

### Retention Horizons

1. **Resolution.** Two P091 node settings, class-keyed by space and record
   kind in the manner of Inquirium's `ClassKeyed` configuration (P066
   Decision 6), give a default horizon and a ceiling. The ceiling is a privacy
   safeguard and follows the asymmetric P091 operator-decision rule: lowering
   applies at once, raising waits for operator confirmation, and modules cannot
   raise it.
2. **Decision as fact.** `memarium-retention-decision.v1` records the target
   ref, the requested horizon (a duration or `until-forget`), the effective
   horizon, a clamped flag, the ceiling `resolution/id`, actor, reason and
   time. The effective horizon is `min(requested, ceiling)`; `until-forget` is
   effective only under an unbounded ceiling. Every capture writes a decision,
   even when it only confirms the default, so later default changes neither
   shorten nor extend existing records silently. The latest decision for a
   target wins; earlier ordinary decisions remain history. Removable links have the
   finite private history specified below.
3. **Clock.** A horizon counts from the record's `recorded/at`, never from a
   claimed `event/at`.
4. **Warnings.** A clamp is shown inline during manual or assistant-mediated
   capture. Automatic capture emits a notice
   ([P057-016](057-user-and-operator-notifications.md#tracking)).
5. **Expiry.** An S020 job executes the space's ordinary forget path:
   immediate logical removal from personal entry views, a tombstone in public space.
   Physical fact retirement is a separate S028/P036-009–011 contract. Community
   expiry needs the governed path and crisis keeps its constitutional minimum,
   so both stay outside v1 and are skipped with a typed reason.
6. **Pre-expiry review.** A batched digest lists records that expire soon.
   Extending a record writes a new decision, again bounded by the ceiling.
7. **Derived artifacts.** Read-sidecar rows, indexes, embeddings, Harvester
   interest terms, scores and link candidates carry `derived-from` references
   and are purged no later than their source.
8. **Lowered ceiling.** Records whose effective horizon exceeds a new ceiling
   are re-clamped after a grace period, with a notice. The default grace period
   remains open for other classes. The removable authorship class below
   sets its own interval.
9. **Limitation.** Erasure in the live store does not erase existing backups or
   archival exports; their own retention applies.

#### Decision and policy binding v1

P036-004 owns the [decision shape](../../schemas/memarium-retention-decision.v1.schema.json)
and these semantic checks. Its [P091 settings](091-file-backed-configuration-and-explainable-composition.md#p036-memarium-retention-horizon-consumer)
supply two settings for one exact pair of space and record kind. Read both
from one applied P091 snapshot and bind its single `resolution/id`. Use
canonical UTC with nine fractional digits for both instants. A
missing class, invalid combination or inactive setting refuses capture.
Never infer an infinite horizon from a missing value.

Use a target-local stream keyed by space, record kind, target kind and an
owner-resolved reference. Check the actor, target and write authority under
the same owner guard. The owner supplies opaque, independently generated
32-byte references in canonical unpadded base64url. They grant no access.
Bind the actor to the verified decision context. For a removable link keep
the reference mapping and actor provenance exclusively inside the sealed
partition. Neither a public record ID nor a stable public pseudonym may
serve as that reference. Reject the removable kind outside Personal.

| Input or event | Owner rule |
| --- | --- |
| First capture | Commit revision 1 with the record. Use its trusted UTC `recorded/at`. A missing anchor refuses the operation. Omit event time. The reason `default` binds the actual resolved default. |
| Positive duration | Compute the minimum of requested seconds and the finite ceiling, or the request under an unbounded ceiling. Set `clamped` exactly on reduction. Add the effective seconds to the original instant with checked arithmetic, preserving fractions. Refuse out-of-range time. |
| `until-forget` | Allow only under `unbounded` for eligible ordinary records. The effective value is identical and the clamp flag is false. No deadline is synthesized. |
| Clamp | Expose requested and effective values and the warning before manual confirmation. For automatic capture commit the notice obligation with the decision. |
| Later decision | Require the current head and the same target and anchor. The next revision is exactly prior + 1. Reject gaps, forks and counter exhaustion. An exact repeated decision returns its saved outcome without a write or a clock reset. |
| Extension | Require fresh owner authority and a live record. Never resurrect an expired decision. A policy increase or a new default alone cannot extend an existing term. |
| Recall and expiry | Use the latest committed revision at the read boundary, with exclusive deadline. Retain prior ordinary decisions for history. For the removable class use the stricter rule below, including physical deletion. |
| Unsupported space | Return `community-governance-required` or `crisis-minimum-protected` before writing. Maintenance reports a typed skip and advances without rewriting the protected record. |

A first decision uses `default` or `explicit`. Later decisions are explicit
reductions, ceiling reductions or extensions. Use the actual effective
horizon to distinguish increases. Ceiling reductions retain the prior
requested term and reapply the new bound. Refuse attempts to change
history, backdate a decision before the anchor or the prior decision,
or extend after the previous horizon. A finite ordinary horizon cannot
become indefinite merely because a setting changes.

An authorized replay compares the complete decision, including reference,
actor, recorded time, revision and the shared resolution identity. A distinct
decision cannot reuse an earlier decision reference. Reject an unresolved
identity, a substituted ceiling or a claimed effective value differing from
the recomputed result. Use the same rule for preflight and commit. Require
a fresh review if any reviewed policy input changed. A failed operation
creates neither a successful decision nor an expiry notice. Keep history
and latest projection recoverable from the same commit.

P036-004 closes the contract only. Node `3e3589825` checks both descriptor
examples and class maps, clamps and the warning bit, bounded and indefinite
requests, original timestamps, extension, replay and history. The tests
include ordinary public facts and personal removable links. The P091
installation, durable capture and notification, expiry, derived views and
participant erasure still require their own runtime witnesses.

#### Removable authorship decision

P036-004 supplies the decision and horizon function for
`whisper-authored-reference`. P091 resolves class-keyed durations on the
node. Factory values are 30 days by default and a 90-day ceiling, independent
of intake. Use checked arithmetic and durations of 86,400 seconds per day.
Reject unbounded or nonpositive requests. Show clamps before a human
decision. The first local receipt fixes `recorded/at`. Reconciliation,
default changes, replay and extension never change it.

```text
policy_end    = recorded_at + ceiling
requested_end = recorded_at + requested_duration
decision_end  = min(requested_end, policy_end)
retain_until  = min(decision_end, end) if the present record has an end
              = decision_end otherwise
```

All deadlines are exclusive. Only a verified present lifecycle can supply
the optional end. Uncertainty cannot stand for an unbounded lifecycle.
Opening and maintenance enforce the same minimum. Only a fresh authorized
decision on a live link may extend it. No extension survives the end of
the bound record lifecycle.

A lower ceiling immediately bounds new decisions. For this class the
P036 notice interval is seven days from policy activation. Queue a private
notice durably at activation with the effective instant. A delayed notice
delivery or restart cannot slide that instant. Keep the prior decision
during notice, limited by its existing expiry and record end. At the
effective instant re-clamp from the original anchor, including immediate
expiry if required. Further reductions cannot postpone earlier deadlines.
An unsuccessful extension cannot shorten the protected term. A higher
ceiling needs operator confirmation and never lengthens an existing decision.

P013 owns the only stored representation, including all versions of the
decision. The target is a fresh opaque reference. Exclude public IDs and
cross-links from general fact streams, sidecars and audit. Within the
private partition keep decision history only for the life of the link.
P036-005's ordinary logical hide cannot acknowledge a completed purge.
P036-006 requires deletion of every derivative by its owner. See the
[private reference protocol](013-whisper-social-signal-exchange.md#private-authorship-memory).
This exception leaves the retention of ordinary personal facts unchanged.

### Personal Records

`memarium-personal-record.v1` is a neutral record of something the participant
did or experienced. It is not a rumor, opinion or trace. Memarium owns the
schema because several producers share it: assistant capture (P066), manual UI
entry, and future mail or file adapters. In line with Resolved Decision 5, the
capture path validates the record before the write.

- `record/kind` reuses the artifact verbs of `whisper-trace.v1`
  (`artifact-created`, `artifact-dispatched`, `artifact-received`,
  `artifact-held`) and admits open domain kinds.
- `event/at` is a claim; `recorded/at` is host time. `provenance/class` is
  `first-person-report` or `observed-source`, which carry different evidential
  weight.
- Counterparty, subject title and a free note describe the event.
- Each attachment has a role (`original` or `text-representation`), the source
  path as given, a SHA-256 digest of the bytes, media type and size. Content is
  inline text, an embedded attachment, or a `memarium-blob.v1` reference;
  inline and embedded forms are bounded by size limits.
- The classification is `personal`; nothing leaves the node without
  declassification.

A recorded path is personal data and becomes stale when the file moves; the
digest still identifies the bytes that were meant at capture time.

#### Capture boundary for P036-007

The [personal record](../../schemas/memarium-personal-record.v1.schema.json)
accepts a calendar date when only the day of the event is known. A time
claim requires an explicit offset. Only the owner supplies the canonical
UTC recording instant. An inert draft omits that field. Apply P036-004
to the exact Personal entry kind and the recording instant. An open
kind in the schema conveys no authority to invent a retention class.

Bound the draft to 1 MiB before parsing. Check at most eight attachments.
For each, verify the SHA-256 digest and exact byte count of the original
content of that attachment, including its original line endings.
Inline text uses at most 64 KiB of UTF-8. Embedded bytes use canonical
unpadded base64url and decode to at most 256 KiB. For a blob reference,
require live owner evidence for the exact admitted envelope and its
verified plaintext digest, length and media type. A blob ID identifies
the envelope alone. Ciphertext custody alone is insufficient. Never
open a file from recorded provenance or retrieve a remote attachment.

Recheck the participant, write grant and reviewed bytes at the guarded
commit. Commit the sealed record, membership and retention decision
together with any clamp notice. Replays use the original recording
instant. Keep all record fields out of diagnostics. The
[Story 014 example](../../schemas/examples/story-014.memarium-personal-record.v1.json)
contains a synthetic submission and its text representation. Assistant
proposal acceptance remains with P066-DFR-003.

#### Participant manual capture

Two direct, host-local P024 permissions govern the
[command](../../schemas/memarium-personal-capture-command.local.v1.schema.json)
and its [reply](../../schemas/memarium-personal-capture-result.local.v1.schema.json).
Require an authenticated participant, an unlocked lease and current
authority at the owner boundary, before append and on release. The
session selects the partition and its protected audience. No module,
operator selector or command field supplies a participant.

1. `memarium.participant.review` checks an inert draft and optional
   requested duration against the acknowledged P091 class. Start with
   `artifact-dispatched`. Check the full record schema and attachment
   evidence before returning an offer. Show the requested term (including
   a resolved default), effective term and any clamp. Issue a random
   capture reference and a short-lived session binding over that reference,
   exact canonical draft, explicit or default choice, applied generation,
   resolved terms and review deadline. No write follows from review.
2. `memarium.participant.capture` requires a fresh presentation and
   explicit confirmation of the offer, including any clamp. Recheck
   the same draft, policy, content evidence and rights. Anchor the
   actual term to owner time on first capture. Commit the Personal
   entry, assertion and decision together. An acknowledgement contains
   only the opaque references, recorded time, terms and clamp result.
3. After an uncertain response, present the identical capture under a
   current capture grant. The existing journal can return the original
   receipt without renewing the term, including after a session change.
   An expired or foreign offer cannot create a new record. A changed
   draft or request cannot replay a receipt. A new review creates a
   distinct intent. Recover the earlier outcome before starting another.

The initial installation admits inline and embedded content. Without
an authorized plaintext owner, refuse blob references even when a
custody envelope is present. Neither permission grants read access to
the stored content, publication or assistant capture.

### Fact–Rumor Link Decisions

`memarium-fact-rumor-link.v1` records one decision about a link candidate: the
record ref, the rumor `record/id`, the rumor context (`topic/class` plus
`signal/similarity-key`, or the P015 context digest), the decision
(`confirmed`, `rejected` or `deferred`), the rejection scope (`pair` or
`rumor-context`), the finding ref, actor and time. One fact serves both
projections: the record view and the P013 rumor curation view. The matcher
treats rejections as suppression inputs. Link decisions derive from the record
and expire with it.

#### Link decision owner for P036-008

Use a [sealed link fact](../../schemas/memarium-fact-rumor-link.v1.schema.json)
inside one enrolled participant partition. The actor is the represented
participant. Resolve the immutable Personal entry lifecycle through
P036-014. Resolve the finding and its public target under live authority
before accepting an action. Preserve the exact admitted context digest
when present. Otherwise use both exact vocabulary fields together.
These two key spaces are disjoint. Never derive an epoch-independent
identity from free text or discard a profile binding. The same record ID
must retain one context in the admitted view.

A decision reference identifies one immutable intent within this
partition. Check access, live lifecycle and complete authenticated history
before considering replay. An exact replay recovers the first decision
and its original owner timestamp, even after a later choice. A changed
intent with the same reference conflicts. Compare the expected previous
decision with the current head of the same (record lifecycle, rumor ID)
pair under the writer. Use null only for an empty pair. A fresh finding
cannot reset this check. Atomically append and advance that head. Stale
notifications cannot replace a later choice.

Derive both private projections from the same current heads. Include
all three choices in detail. Only confirmed links contribute to the
P013-DFR-003 related list. A deferred choice does not suppress a future
match. A rejected pair suppresses that exact rumor for that lifecycle.
A context rejection also suppresses other rumors with the same context
for that lifecycle. The matcher consults all current rejections. Neither
epoch nor finding identity narrows a rejection. A separate participant
or newly created record lifecycle inherits no decision. Withhold matching
on missing coverage. Expiry and forgetting remove these derived facts
and indexes under P036-006. Remove every version for the ended record
lifecycle. Deleting only the latest decision could revive an earlier
choice. Preserve the order of every surviving history. Never use an
unresolved source as evidence of expiry. No decision recreates an
authorship link.

#### Participant decisions and projections

The local [command](../../schemas/memarium-link-command.local.v1.schema.json)
and [reply](../../schemas/memarium-link-result.local.v1.schema.json) use
separate direct P024 permissions under an unlocked participant lease.

| Permission | Selection and result |
|---|---|
| `memarium.participant.link-decide` | Bind the decision to the exact finding, lifecycle, rumor and expected predecessor. Return one receipt on append or exact replay. |
| `memarium.participant.link-record` | Return the current choice for each rumor on one live Personal lifecycle. |
| `memarium.participant.link-rumor` | Return the current choice for each live Personal lifecycle on one admitted rumor. |
| `memarium.participant.link-related` | Return only confirmed pairs on live records for the related view. |

The supervisor binds the participant, finding and viewer authority.
The finding owner resolves the exact public context for a new decision.
Verify that authority against the same participant, finding, lifecycle
and public ID. Recheck the live grant at commit and at release.
Withhold a projection on lost authority or missing source coverage.
Keep actor, finding, content and matching context out of the reply.
A decision alone grants no content access.

The initial local profile reserves a separate removable checkpoint
per newly enrolled participant. Bound it to 128 total decision rows
and 4 MiB of encoded state. Refuse overflow without evicting any
choice or preventing exact replay or removal. Use random private
envelope slots. The removal instruction identifies only survivors.
Before deciding, reclaim histories with proven ended sources under
the same Personal owner exclusion. Recovery completes an armed
removal before any projection. A selected end always hides the
history, even before physical cleanup. S020 owns background cleanup.
A process interruption can leave an uncertain outcome. Resolve it
with the same decision reference and intent under current authority.

#### Rumor-side projection through the supervised viewer

The P013-DFR-003 participant route for one explicitly selected rumor
requires both a P026 detail presentation and a P036 link-by-rumor
presentation. Bind both to the same public ID and the same session.
Before reading membership or decisions, the installed viewer checks the
adopted inventory, permitted topic, retained eligible record and the
live Agora visibility decision. Use the same refusal for an absent,
hidden or topic-ineligible target. Never send Personal references, finding
IDs, decisions or link-derived selections to Agora. The visibility request
uses only the public selection and the viewer's ordinary policy inputs.

After service calls, recheck the adopted audience, both grants and the
same channel generation. Preserve the existing source and retention checks
through release. Return only the private P036 projection. The viewer
cannot vouch for findings, append decisions or infer authorship. This
route does not authorize the related list or the record-side projection.

For a rendered result, hold the output until a second check of the
same protected selection. Revalidate public visibility on the original
channel and read the private decisions again with the same presentations.
Discard the result if either grant expires, the audience or channel
changes, the source ends or the selected receipts differ. Run the
renderer outside the session lock and Personal writer.

#### Personal projections over an ordinary viewer page

A participant can combine an admitted P026 list or continuation with
one independent P036 record or related presentation in the same session.
The viewer selects and verifies the ordinary page first. Its cursor,
lookahead, visibility requests and eligibility rules are independent of
the link journal. Never send a selection derived from Personal data to
the service. Never include a cursor anchor or lookahead in a private
selection unless it is an actual row on that page.

Use only returned public IDs to select Personal decisions before checking
the selected source lifecycles. Record reads select the current choice on
that record. Related reads select confirmed pairs only. Render the two
validated responses under the same live authority. On any failure release
neither response. The private UI walks ordinary viewer pages even when
the current intersection is empty. Do not derive a private count or
exhaustion from a single page. No page grants finding or write authority.

For a saved decision view the trusted supervisor pins a single selected
Personal lifecycle before login. Require independent list, continuation
and `link-record` grants. Show the current choice, rejection scope and
recording time alongside each matching visible statement in public page
order. Use only its summary until an explicit, independently admitted
detail read. Recheck the same page and private receipts after rendering.
Withhold the output if any receipt changes, even when its choice stays
the same. An empty page may still have a continuation.

A saved rejection remains visible for this lifecycle while its source
and the public statement remain available, even after it suppresses
the suggestion. Do not query findings, select a different lifecycle,
read Personal content or offer a decision write on this surface.
The [participant UI](098-alpha-ui.md#8-participant-access-contract-memarium-and-whisper)
uses a separate read session. A record selection requires independent
authority upstream. It cannot be inferred from a browser field.

For the related list and both saved decision views, compute the earliest
finite end among the live Personal sources of exactly the displayed
decisions. Pass this bound only to the local renderer. Leave it absent
when no selected source has a finite end, including on an empty page.
Recheck both the selected decisions and their bound before releasing
the fragment. Keep the link result schema unchanged.

The [local renderer](098-alpha-ui.md#6-rumors-as-a-distinct-configurable-category)
also limits a populated panel by the current Vault lease. Compare
the original source bounds across rendering so a shorter lease
cannot hide a change to the selected source.
At the effective bound remove the entire private panel, including its controls.
Recheck on return before revealing a hidden page. Neither event issues
a new link query. A fresh read may still show longer-lived decisions.
This display bound cannot extend source retention or authorize an action.

#### Reviewing a bounded page of link candidates

The host-only `memarium.participant.link-candidates` permission selects
`candidates` in the draft link command. The request names no finding,
record, participant or scope. Pair it with an independently authorized
ordinary P026 page in the same live session. It authorizes neither a
decision nor an unfiltered query about a source or a rejection.

The supervisor supplies a live, participant-bound set of at most 128
[review candidates](078-weak-signal-harvester.md#dormant-candidate-review-boundary).
Use only public page rows. Resolve the exact admitted grouping context
from the local inventory. Retractions are never statements. Check source
membership, lifetime, authority and every current rejection under the
same owner cut. A superseded rejection cannot suppress a match. An
unrelated later decision cannot override a current rejection.
A changed finding ID or scan epoch alone cannot release a suppressed pair.
Omit withdrawn or expired lifecycles. Refuse on missing evidence.

Return only the finding ID, lifecycle reference and public record ID for
surviving matches, sorted by public record ID then Personal reference.
No score, explanation, policy, source content or
suppression reason crosses this boundary. A candidate is not a decision.
Neither the viewer nor the matcher may write a decision as a side effect.
Recheck both grants, finding snapshot and viewer channel before release.

#### Reviewing matches for a selected Personal record

For a review launched from one Personal record, compose three independent
presentations in the same live session. Use an ordinary viewer page,
`link-candidates` and `link-record` for exactly that lifecycle. Use the
ordinary continuation even on an empty intersection. The Personal
selection and finding must never affect the request to Agora. The host
joins only surviving candidates on that record to the current pair heads.
A first choice has no predecessor. Display an existing choice even when
it is a deferral. A suppressed pair cannot reappear through this review.

Bind the selection to the generation of the complete P078 batch before
opening the public page. A replacement invalidates the review even when
the visible pair and every finding ID remain identical. Withhold a late
form and refuse a submission from an earlier generation. Reopen the
suggestion for a fresh choice. Keep the generation local to the host.

Validate the complete batch through release. For the source bound,
use only the selected Personal record's finite end, even before the
first decision. Apply the same lease limit to the list and the opened
review, including its controls. An empty or suppressed selection
reveals no deadline. Another record in the batch can interrupt release
but cannot supply this display bound. No deadline enters the candidate
result or the public viewer request.

Check the same public selection, producer, display bound and both private
projections again after rendering. Discard the whole output on change, including a
new receipt with the same displayed choice. Hold only private server-side
selections. Keep the finding, lifecycle and predecessor out of the form.
The review does not open Personal content or grant a write. This
interactive profile requires an independent decision grant in advance.
Pin all four grant generations. A fresh grant cannot revive a stale
form. Keep every selection inactive until both checks succeed. Bind an
explicit choice to the reviewed pair, session and exact predecessor,
with one fresh decision reference per intent. Submit through the
independently authorized decision path below. A stale selection must
never be rebased onto a later head. A lost result can be recovered
with the same intent while authority and the selection remain valid.

#### Deciding a match on a supervised page

Consume a fresh ordinary list or continuation and the independent
`memarium.participant.link-decide` command for the same participant.
A candidate listing conveys no permission to decide. Resolve the exact
finding ID, Personal lifecycle and rumor against the same bounded P078
validation used for listing and the currently displayed P026 rows.
Derive the grouping context from the admitted public record. The
participant cannot supply a visibility assertion or context. Keep the
public scan independent of the private selection.

Under the Personal writer, recheck current rejections before creating
a pair. A sibling context rejection between display and commit blocks
creation. Changing an existing choice requires its exact predecessor.
An exact replay still recovers the original receipt under live authority.
Keep the page deadline, session, channel and finding authority live
through commit and release. Loss after a possible append yields an
unknown result. Recover with the same intent and decision reference
under new presentations. Never retry with a fresh decision reference.

#### Timed link removal without a participant session

For immutable Personal decisions the owner supplies the exact effective
end of the selected lifecycle to the link writer. An explicit unbounded
end is valid only on a verified live source. Missing source evidence
withholds the write. Never compute the end from the link timestamp.

Commit the protected cleanup schedule in the same private checkpoint
as its link history. The installation can open only the ordered slot
deadlines and a clock floor. Bind the schedule to this installation,
partition, purpose and exact ordered envelopes. Exclude Personal IDs,
public IDs, choices, actors and Vault keys. Reject a missing or invalid
schedule on a nonempty history. Older histories need verified owner
migration before use.

On an S020 turn, use the partition's persisted observation time.
No participant session, finding grant or decryption of links is needed.
Remove all slots whose end has arrived at that cut. Keep the order of
the remaining envelopes. Arm only the surviving random slots and
their replacement sealed schedule under the existing removal fence.
Check the prior head and interruption before arming. Recover an armed
removal even after interruption. Reject clock regression behind a
persisted removal. Return no counts or content to the scheduler.

A maintenance delay never extends a read. Explicit forgetting and
changes to a source deadline must also update or remove every dependent
slot before the owner can acknowledge completion. A timer alone cannot
prove that these separate actions ran. This mechanism removes derived
link state. S028 remains responsible for source fact retirement.

#### Explicit Personal forgetting and dependent link removal

A direct supervised P024 participant may exercise the separate host-local
`memarium.participant.forget` grant with
[`memarium-personal-forget-command.local.v1`](../../schemas/memarium-personal-forget-command.local.v1.schema.json).
One opaque record reference selects a manually captured Personal lifecycle
in that participant's partition. The caller cannot supply a binding, actor,
clock, policy or body. Unknown and foreign references have the same denial.
A capture or link grant alone does not permit forgetting.

Under participant writer exclusion the owner resolves the original assertion
from the verified S028 membership journal. It appends one withdrawal using
the reserved slot and a fresh owner-generated operation stored in the withdrawal. A retry
uses the same assertion and operation even when the head is the withdrawal.
Neither current ranking nor the availability of the P091 policy or the inner
content is a prerequisite. Normal projections already exclude withdrawn sources.

After withdrawal the owner removes **all** decisions for the lifecycle,
including superseded choices and negative matches, from the active link
checkpoint and its schedule. It verifies absence and current authority
before releasing [the minimal result](../../schemas/memarium-personal-forget-result.local.v1.schema.json).
An uncertain commit withholds success. If withdrawal is durable but removal
cannot be established, report cleanup pending. Repeat the same command with
current authority after repair or restart, including after a lost reply.
Do not infer cleanup from a hidden projection or promise unattended recovery
of a pending manual request.

This boundary covers the active fact-rumor derivative of the manual family.
Other derivatives need their own completion checks before expanding the claim.
It does not erase encrypted S028 history, public rumors, independent copies
or backups and does not perform P013 authorship forgetting.

### Retention and Records Tracker

These post-MVP rows distinguish contract and installed owner coverage.
At Node `323d79fa1` the Story 014 record passes import and export.
At `ba85686c9` five P036-007 owner tests check the draft and first
retention decision before a writer callback. Node `8b1f4ab3d` and
`de512b99b` exercise an enrolled Personal writer with a real S028
stream. A single row binds membership, separately sealed record,
first decision and the automatic clamp notice obligation. Exact
retry after lost authority recovers the first receipt. A withdrawn
assertion stays closed. Membership rebuild and expiry checks do not
open the inner payload. The writer reserves a withdrawal per live
assertion in 64 slots of 4 MiB each. Its 1020 KiB sealed limit is
independent of the draft parser limit. Larger captures require smaller
drafts or verified blob references. Tests use fixture grants, sealing
and blob evidence. At `fd9eb5c5b` an installation test uses the
[P091 class pair](091-file-backed-configuration-and-explainable-composition.md#p036-memarium-retention-horizon-consumer)
to admit Personal / `artifact-dispatched` and compute the initial term
after restart. Until notice and expiry work covers this class, the
installation refuses a lower ceiling before starting a timer pass.
At `046762050` fresh participant enrollment creates a separate Personal
stream before the directory accepts the enrollment. It shares the
protected audience with intake. Each stream has its own layout, lock,
capacity and head. Two installation tests exercise the empty stream
across restart, substitution, concurrency and loss of its head.
Opening a session grants no repair authority. Existing installations
still require a separate migration. At Node `6178fec36` the
supervised participant port admits manual review and capture for
inline and embedded data. A two-participant installation test exercises
changed drafts, omitted versus explicit terms, clamp review, replacement
of grants, policy changes and receipt recovery after restart. A separate
journal test interrupts authority before and after append. The blob
owner, participant UI, delivery of notices and expiry jobs remain open.

For P036-008, Node `51b4a5794` checks the link schema and supplies
eight Lean theorems. Node `bf7b022f3` checks the same 108 transition and
matching cases, plus reconstruction of both projections from one
history. Node `7709a247e` exercises both directions and the related list
at the same verified lifecycle end. Missing policy history withholds the
view. At Node `eec89c936` the Personal
source is an enrolled and reopened journal. Only the exact selected
lifecycles gate a view. Two records for one rumor expire independently.
The source owner stays locked across a dependent write and its permission
check rejects clock rollback or expiry. Link history and grants are fixtures.
At Node `16b4414d7` two more Lean theorems cover the exact surviving
histories and idempotence. Rust reconstructs fixture history after
selecting all ended decisions under a verified source cut. At Node `f4f0c7df3` the supervised
participant port appends sealed decisions in a separate checkpoint.
A two-participant fixture exercises both directions and the related
list, replay across restart and a policy change, and refusal on a
missing fence or locked Vault. An expired lifecycle drops out of
projections. A later decision removes its complete history while
preserving another record on the same rumor. Finding and viewer
authority are supplied by test adapters. Node `66f8fc4ec`
models ordered schedules and refusal of unequal lengths. Node `b38581fdc`
covers S020 link removal at the source deadline without a participant
session. The check includes a surviving slot just before the deadline
and another sweep after removal. Node `485fd8ecc` models interrupted withdrawal
and recovery. At `9597cab84` a reopened Personal journal repeats a manual
withdrawal with no additional append or body open. At `2439fdb32`
an installed participant test withholds acknowledgment on a missing link
fence. After repair and restart the withdrawn record is hidden even before
both slots are removed. A new grant and the same reference complete removal
without touching the other lifecycle. At Node `313531c9e`, two enrolled
participants consult the same selected rumor through a supervised Agora
service. Only the participant with a confirmed link receives its receipt.
This test supplies the finding and audience decisions. At Node
`ddacb6a4a` and `86d868439` the record and related projections use
the same ordinary public pages as a plain browse. A three-page test
excludes the lookahead and anchor and refuses a private presentation
from another session. Node `15dd46722` and `a109576e9` check
candidate review with two scan epochs, fresh finding IDs and the
installed Agora channel. A pair rejection preserves the sibling.
A context rejection hides both. A superseding deferral restores both
in the same order even when the producer reverses its input. The test
supplies synthetic findings.

Node `a02aca4da` checks the displayed match again when the participant
decides. A new context rejection blocks a first decision on a sibling.
Replaying the original confirmation returns the same receipt and leaves
the later rejection in force. A stale producer snapshot withholds replay.
Node `0d533c422` models these writer checks. At Node `b859aa680` the
test retrieved two public pages from the installed Agora service, one
for review and one for confirmation. The Personal writer recorded the
synthetic participant's choice locally. Four Chromium logins on each
of two fresh installations checked the result across restarts. P saw
the linked statement. Q saw it only in ordinary browsing.

At Node `0cd070068` the supervised Browse session can read current
choices for one selected rumor under a separate grant. Seven Chromium
logins included two with that permission. P read the confirmation and
Q saw an empty decision view on the same statement. Both results held
after reload. Ordinary and Related logins had no such action. The service
test revoked the private read during rendering and withheld the result.

At Node `86855a41a` a supervised test adapter reviewed a supplied
finding and deferred the match before confirming it. The installed
owner refused an unreleased control, discarded a page when a read grant
changed during rendering and rejected a stale predecessor. Replacing
the decision grant also invalidated the prepared choice. Retrying both
decisions returned the original receipts and preserved the confirmation.
Seven Chromium logins checked the resulting read views. The adapter made
the decisions before browser login.

At Node `fa930db31` the supervisor supplied one selected record
and a synthetic finding. In a separate browser session P opened the
statement and deferred the match. After restart P confirmed it. P saw
the related item and Q did not. After P rejected the context, a new
session found no suggestion on either page. The forms refused reused
controls and extra owner fields. A separate UI test simulated an
uncertain result and checked that a reload never wrote a decision.
Only explicit retry resubmitted the original intent.

At Node `79e12af5c` four separate read-only browser sessions
checked the same selected Personal record. The first saw no decision.
The next two saw the deferral and confirmation respectively. After
suppression, the last still saw the context rejection. The supervisor
provided no finding or edit grant to these readers. An installed viewer
test also withheld the result when the read grant changed during
rendering.

Node `d047433e7` exercises replacement during rendering on the installed
Agora channel. A synthetic producer supplied identical findings twice.
The host withheld the late form and refused the previous intent at the
submission check. The new review passed that check.

Production finding integration, interactive Personal record selection,
unattended recovery, deadline changes and migration remain open.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P036-004 | Freeze the fact retention horizon contract | done | P091; S028 | `memarium-retention-decision.v1` schema; class-keyed default and ceiling descriptors with the asymmetric ceiling rule. Fixtures: clamp with warning, `until-forget` refused under a bounded ceiling, latest decision wins, history retained, clock from `recorded/at`. [Contract fixtures](#decision-and-policy-binding-v1) at Node `3e3589825` and Orbidocs `acdf0141`. |
| P036-005 | Expire through the ordinary forget path | todo | P036-004; S020 | An S020 job logically hides expired personal entries and tombstones public ones through the existing forget path; it does not physically erase Agent facts. Community and crisis records are skipped with a typed reason. Restart is idempotent, a sidecar rebuild shows no resurrection, and receipts carry no content. |
| P036-006 | Cascade forget and expiry to derived artifacts | partial | P036-005 | [Timed removal](#timed-link-removal-without-a-participant-session) and [explicit forgetting](#explicit-personal-forgetting-and-dependent-link-removal) cover links on immutable manual Personal lifecycles. Verify recovery after a durable withdrawal and an unavailable link checkpoint. Broader cleanup remains open. `derived-from` references on sidecar rows, indexes and Harvester artifacts; forget or expiry purges them. Negative fixture: the matcher cannot see an expired record. A lowered ceiling re-clamps after the grace period with a notice. |
| P036-007 | Freeze the personal record contract | partial | P036-004; `memarium-blob.v1` | `memarium-personal-record.v1` with attachments, digests, the three content forms and size bounds. Capture validates before the write. A Story 014 record fixture passes, and diagnostics carry no path or content. |
| P036-008 | Record fact–rumor link decisions | partial | P036-007 | `memarium-fact-rumor-link.v1`; decisions are idempotent and both projections show them. Pair and context suppression is proven over two epochs, and decisions expire with the record. |

### Participant memory view tracker — 2026-11-06

[P098 §8](098-alpha-ui.md#8-participant-access-contract-memarium-and-whisper)
requires owner-selected participant views, not broad Personal-space grants.
The tasks below own the data/API work; P098 owns its UI integration. P036-012
defines selection and provenance independently of the profile that authorizes
it in P024-011. This ordering avoids a profile/view-definition dependency cycle.
The existing P036-004–008 retention/record work remains required where consumed;
these rows neither replace it nor change its status. P036-014 supplies the producer
binding seam before the read-view runtime in P036-013. Private Whisper intake
consumes that seam and its own custody contract; it need not wait for the explorer.

| ID | Item | Status | Dependencies | Deliverable and gate | Consumers (not prerequisites) |
|---|---|---|---|---|---|
| P036-012 | [Freeze participant resource bindings and read views](#participant-resource-selection-v1) | done | P024-009 | Freeze canonical binding/view/read API contracts over existing entry/fact references: trusted producer/domain owner, participant or explicit shared collection, stable view reference/revision and append-only correction/revocation. Define legacy attribution, owner-journal/private-intake exclusions, current classification/retention predicate, bounded materialization, links/counts and continuation invalidation. New membership must obey the pinned selection rule; widening/reassignment needs fresh admission. Personal-record content forms remain P036-007's contract. Membership assertions and withdrawals are append-only facts with producer, recorded time and referenced binding; absent binding excludes a record. No legacy attribution is required to start. Continuation uses an opaque/authenticated participant/view-revision/filter-digest token with a stable `(recorded_at, record_ref)` keyset position, bounded validity and typed refresh; record references include the kind where needed for uniqueness. Freeze insertion/high-water and tie semantics without claiming snapshot isolation from an offset. | P024-011; P036-013; P013-PA-001; P098-010b; P036-014; P024-013 |
| P036-013 | Deliver participant memory views at the owner boundary | todo | P036-012; P036-014; P024-013; P036-004; P036-005; P036-006; P036-007 | Consume owner binding facts and provisioned view grants; implement filtered list/detail/attachment/count reads and bounded content/continuation through Memarium host/runtime/sidecar. Intersect current membership, classification, quarantine, forget and retention before selection or metadata disclosure. Prove P/Q isolation, explicit legacy migration/exclusion, policy changes between pages, no resurrection after rebuild and no raw/unscoped fallback. Generic entry/fact reads may be an earlier partial output; completion includes personal records and retention. A participant/view/time sidecar index accelerates selection; the host remains the decision boundary and checks current policy. Rebuild replays binding/withdrawal facts and cannot create membership. | P047-001; P098-009 |
| P036-014 | Deliver trusted producer bindings and withdrawals | todo | P036-012; P024-010 | Implement the host-owned append-only binding/withdrawal seam independently of participant explorer reads. Authenticate the producer and, for participant-bound writes, the admitted participant under existing owner write authority, validate record/collection scope and replay idempotency, preserve provenance, and refuse cross-owner attachment or legacy inference. Rebuild derives membership only from accepted facts; writes cannot grant reads. Qualify P/Q and a private-intake producer with owner fixtures, including withdrawal and restart. Domain owners retain their own custody/retention duties. Qualify the [shared archive producer](#shared-public-archive-producer) separately. Node `42b67a4c2` and `9f2c2c2d2` check the pure membership transition against 72 Lean cases. Node `e6b358ed5` and `79942ddd5` check a sealed journal with a test access port, including rebuild, withdrawal reservation and withheld replies after authority loss. Node `bdc7aaaa6` checks private audience enrollment and reopening under the participant Vault, including loss, lock and substitution. Node `f4b292f45`, `c6fe9e7ab` and `7ed73aaf3` cover revision replacement, authorized intake and recovery in owner tests. Node `0ebc5afd0` checks private intake withdrawal by S020 with a matching lease. At `c3a12d095` the registered daemon job preserves pending withdrawals through restart while locked. Each participant's lease advances only its own membership head and a repeated pass leaves both heads unchanged. The test controls session time, daemon phase and grants. Node `d4a88fe18` and `e654c2b7b` add an explicitly enrolled shared layout. With fixture grants, owner tests recover a sealed assertion and its exact bytes after a withheld acknowledgement, check independent observation and reject a changed retry or reactivation. Node `b45457e3f` exercises the P013 producer on two local B07 paths with fixture grants. A fresh process verifies live membership before it acknowledges the interrupted write. Node `42750caaf` and `4f67de564` verify separate inspection without stream repair, fence promotion or append authority. The tests cover contention and both sides of an interrupted append. In a managed B11 test at Node `9575f2e96`, the driver invokes registered S020 ticks. With both Vaults locked the two membership withdrawals remain pending. Only the returning owner’s lease permits settlement. Each head advances once across repeated ticks and both settlements survive restart. At Node `d4c41e058` the managed daemon runs S020 automatically on startup and again after both deadlines. The second launch purges both drafts with locked keys. Settlement after unlock still uses explicitly requested ticks. Operational grants and runtime qualification remain open. No dependency on the read-view grant, personal-record explorer or P098. | P013-ARCHIVE-001; P013-PA-002; P024-013; P036-013 |

#### Participant resource selection v1

P036-012 closes the contract for a local owner port. Node checks all four
document families in `schema-gate/tests/participant_memory.rs`. Runtime
selection and producer admission remain open under P036-013 and P036-014.
[P024-009](024-capability-passports-and-network-ledger-delegation.md#represented-participant-admission-v1)
identifies the live represented participant. P024-011 owns the matching
view grant, P024-013 its provisioning and P036-014 the producer port.
A caller can present selectors. Only the owner resolves resources, assigns
membership and applies read policy. These contracts confer no authority.

##### Membership facts

The [membership fact](../../schemas/memarium-membership.local.v1.schema.json)
is a sealed owner fact. Bind one existing entry or fact to exactly one
participant or explicitly shared collection. The owner maps the pair
`(record/type, record/ref)` to one immutable local identity, space, class
and lifecycle. Use a random opaque reference for each lifecycle. Bind
participants through the local enrollment, independently of operator
selection. Keep the durable mapping private. Issue each new reference
once as a uniformly random 32-byte value in canonical unpadded base64url.
Check uniqueness before admission. Reuse it only for the same object
and purpose. Preserve original IDs behind this mapping, including the entry
or fact kind. A change of operator cannot transfer any private mapping.

Resolve the producer and its exact domain authority from the authenticated
host port. For a module verify the current package, execution grant,
instance and exact operation. For a participant write require the current
participant and write grant as well. A trusted host-only shared producer
requires an explicit collection grant. Verify the record, space, class
and collection under the same owner serialization as the final append.
The two audiences cannot substitute for one another. A private Whisper
intake binding is for owner synchronization only. Reject any attempt to
give that record shared or explorer membership. Exclude owner journals,
suppression tags and removable authorship decisions from this port.

The producer retains its operation reference for exact retry. Within
its admitted domain, bind that reference to the canonical JCS assertion
or withdrawal input, including resource and audience. Recheck authority
before returning a saved result. A changed input under the same key
conflicts. Only the owner assigns fact references, UTC recording times
and append order. The latter is authoritative for ties and reconstruction.
An assertion's fact reference is the binding reference. A withdrawal
names one earlier live assertion with the same producer, resource and
audience. Refuse an orphan or a mismatched producer. An exact replay
after withdrawal returns the historical result without reviving it.

Only one live binding per record lifecycle is permitted. A correction
withdraws the previous binding and asserts a fresh one under fresh
admission, serialized so readers never combine both. A replacement
cannot widen an existing view. Rebuild in append order from verified
facts. Gaps, incomplete withdrawals and loss of the owner checkpoint
withhold the affected selection. Exclude unbound records, including
legacy rows. Explicit migration requires a fresh, owner-approved
attribution with verified provenance. Never infer it from content, a
login, a tag or the current operator.

For a private producer that replaces material in place, each Personal
entry names one immutable revision in a producer-owned series. The
protected assertion binds the exact sealed material held by the producer.
The membership stream carries no second copy. Only a verified current
revision can replace a binding. Withdraw the previous binding first.
An interruption may leave the series unbound. Resume from the verified
facts, including a completed withdrawal. Never reactivate a withdrawn
revision or interpret missing coverage as a successful withdrawal.
The producer enforces current access and retention even when membership
is behind. Checking membership grants no write or explorer access.

A producer's existing finite retention decision authorizes owner
maintenance to withdraw an expired private series. This narrow authority
requires the original owner partition, elapsed deadline, a committed
removal with no remaining live draft, a current activation and an existing
lease for that same subject. Recheck it through append. It grants no
participant command, assertion or read. The producer retires its recovery
marker only after matching the protected stream or completing the exact
withdrawal. A lost acknowledgement permits the same check again.

##### View and reads

A [view definition](../../schemas/memarium-participant-view.local.v1.schema.json)
pins one participant and an exact set of selection clauses. Each clause
matches all its fields, including the producer. A Personal view
selects only the participant's own bindings. A separate shared view
selects Community or Public bindings for explicitly admitted collections.
Never mix the two modes. Each shared clause names a single collection. Require the exact
collection and community authority independently. Exclude Crisis from
this version. Preserve space and community restrictions. No wildcard, implicit sharing
or raw space fallback exists. Match clauses by set union and
deduplicate selected records. Require 1–32 clauses, sorted in ascending
JCS byte order without duplicates. Refuse unsupported producer classes.
A generic view cannot select a private intake producer, even through
an otherwise valid Personal clause. An unchanged rule admits
new matching records. Replace any changed rule under a new increasing
revision, requiring fresh admission. A new subject needs a new reference.
Revoked definitions and superseded revisions cannot be selected again.

The [read request](../../schemas/memarium-view-read.local.v1.schema.json)
and [result](../../schemas/memarium-view-result.local.v1.schema.json)
are private host documents. Bind the exact operation, view reference,
revision, normalized request and caller generation through P024. Resolve
the active definition and matching subject-bound grant for each call.
Listing grants no detail, count or attachment access. Apply the same
intersection before selection and again before disclosure, including to
each endpoint of a link.

```text
current session and subject + current exact view grant + live assertion
+ pinned selection clause + space and community authority
+ classification, quarantine, disclosure, custody, retention and forget checks
```

A missing decision cannot count as permission. Derived rows only
accelerate this test. Never materialize content or metadata before
selection. Expose kind, reference and time only for eligible summaries.
Return detail and attachment bytes only after their own checks. Project
only authorized links. Withhold an over-budget projection as a whole.
Accept only supported, authorized text for detail, at most 64 KiB of
UTF-8. Never substitute ciphertext. Limit each detail to 64 links and
64 attachment references. Limit each requested binary chunk to 64 KiB.
Check canonical base64url, offset, actual byte length and chunk finality against the authorized immutable object.
Offsets start at zero. Each nonfinal chunk fills the request. The final
chunk is nonempty except for an empty object at offset zero.
Total canonical result size is at most 128 KiB. No secret-bearing raw
object, audit data or producer mapping belongs in a result. An exact
count requires its own grant and complete selection. Never return a
partial count or the number of excluded rows.

Order pages by descending UTC `recorded/at` (nanoseconds), then descending
`(record/type, record/ref)` in ASCII byte order. The timestamp is the
original record time. Use an exclusive position, even after its record
disappears. Filter before taking 1–64 visible rows and look ahead by one
eligible row. Return `next/after` only with that witness. Freeze the
selection's admitted membership high-water on the first page. Exclude
later assertions, including backdated inserts and corrected memberships.
Recheck withdrawals on every page. These pages do not form a snapshot.

Seal the continuation locally for at most ten minutes, bounded also by
the original session and grant. Bind subject, receiver, session and
permission generations, view and revision, policy generation, source
continuity, visible selection boundary, filter digest, limit, position
and absolute expiry. Use the JCS array
`["orbiplex.memarium-view-filter.v1", filter]` with SHA-256 and an empty
object for an omitted filter. Omit the token on the last page. Never
expose a global counter. Unrelated writes cannot invalidate the cursor.
Use an owner-local bounded index. Count only eligible rows against
the limit of 4,096 per count request. Refuse larger exact counts with
`limit-exceeded`. A hidden row must never turn a valid count into a
refusal. Resolve list pages from a scoped index, independent of counts.
If the index cannot establish complete coverage under the current
policy, return `owner-unavailable` without any partial result.
Return `refresh-required` for invalid, expired or stale continuation
under a still authorized request. Indistinguishably refuse foreign,
excluded and absent point targets. Lost authority takes precedence over
refresh. Never disclose a target, cursor or count in an error.

| Refusal | Recovery |
|---|---|
| `invalid-request` | Correct the shape or operation before retrying. |
| `not-authorized` | Establish current session and exact authority. |
| `key-locked` | Unlock explicitly where required by the view, before any target lookup. |
| `refresh-required` | Discard continuation and restart from the current admitted definition. |
| `not-available` | No accessible projection. Retry only after an authorized change. |
| `owner-unavailable` | Restore the owner, current policy or complete index. |
| `limit-exceeded` | Narrow the query or request a supported representation. |

Exercise both audiences, immutable correction history, legacy exclusion,
same-time entry and fact ties, concurrent insertions and withdrawals,
cursor substitution and a locked participant. P036-013 and P036-014
retain the live P/Q, restart, producer and sidecar gates.

#### Shared public archive producer

P036-012 and P036-014 distinguish participant-bound writes from an
explicitly shared collection. Require the admitted participant and
producer together for the former. For the latter, verify the host
producer's live authority for that exact collection, operation and
record class, independently of any participant session. Missing participant
information never selects shared mode. For the [public rumor archive](013-whisper-social-signal-exchange.md#shared-public-archive)
the sole admitted producer is the P013 archive consumer. No author UI
or recovery callback acquires that grant. Shared membership gives no
read or disclosure rights and cannot widen the original policy.

Acknowledge storage only when both the exact immutable envelope and its
unique membership are durable. An interrupted write resumes idempotently,
including after loss of the acknowledgement. Compare bytes on duplicate
identity. A mismatch refuses progress. Rebuild uses accepted membership
facts only. Never encode a participant, authorship flag, local route,
publication effect, intent, memory choice or a derivative in the shared
membership, withdrawal, index or archive audit. Signed public provenance
stays intact.

The owner reports one of four lifecycle observations to an authorized
local caller. `NotYetStored` requires known absence of the first write.
`Present` supplies the exact lifecycle reference and an optional deadline.
An absent deadline denotes a durable envelope with no fixed end.
`TemporarilyUnavailable` includes lock, dependency loss and uncertainty.
`Ended` requires authoritative termination of that specific lifecycle.
An independent observer checks the existing committed prefix under
the owner's exclusion. It has no append, recovery or migration authority.
An interrupted append, uncertain coverage or missing ownership state
withholds even an absence result. Only the producer can recover and
publish a settled prefix. Verify current authority for the exact entry
before inspection and again before releasing the lifecycle. This port
returns neither payload nor collection inventory.

A filter or empty query cannot prove termination. Reimport under a new
lifecycle cannot revive a previous private link. Test producer loss,
replay and a participant-free pass, as well as an ordinary private intake
that cannot claim the shared grant.

For [optional direct copies](#f2f-storage), exercise P036-014 with
two local owners and the same bytes. In P036-013 show only the
currently authorized readable observation. Include a negative
F2F05/06 control for a hidden or sealed claim and its metadata.

## Next Actions

1. Keep deployment telemetry on read-sidecar p95 and per-space row counts;
   batch fact-policy reads or add a SQLite read pool only if the single
   correctness-first connection exceeds the operator budget.
2. Continue production monitoring for the classification strict-mode gate.
   The reference default is the self-arming `StrictRequired` mode: it keeps
   stamping until 2026-06-30 and seven consecutive completed, active,
   fallback-free UTC days, then refuses unlabeled writes with
   `classification_missing`. The window ends on the previous UTC day. An active
   day requires a successful authorized Memarium host write, attributed to the
   UTC day captured at admission for both fallback and activity evidence; downtime and
   write-free days interrupt the window. Migrate producers that are refused to
   explicit labels; `stamp-then-warn` remains an explicit operator opt-out.
3. Treat richer Node UI batch affordances for quarantine, declassification, and
   archival handoff inspection as UX work, not as blockers for Proposal 036 v1.

## Historical Whisper Verification Material

**DOK-01 · Design frozen, r1.** For the [new family](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#migration)
keep the original policy, grant and use evidence with the
authorized historical proof or its verifiable references. Check
EC01 and EC06 after active status expires. A later grant cannot
supply missing historical evidence. No new retention period or
reconstruction of an erased issuer association is authorized.

Planned consumer integration (2026-10-28). The contract owner is
[P013 long-lived rumors](013-whisper-social-signal-exchange/long-lived-rumors.md#long-lived-rumors-and-historical-authorship);
[P035-019](035-agora-topic-addressed-record-relay.md#portable-admission-receipts-2026-10-27)
owns portable receipts. **P013-LLR-003** qualifies keeping the exact envelope,
certificate and admitted receipt/proof material together under the same bounded
retention, including the detached embargo manifest binding when present. Attach
proof beside the envelope; do not rewrite signed or historically qualified bytes.

Missing proof produces an explicit incomplete historical-verification result.
Expiry/forget removes the corresponding local projections and derived material;
retaining bytes alone cannot claim retained verification. The case-key lifetime
in S026 cannot exceed the anchor's evidence horizon. User-selected horizons and
ceilings remain governed by P036-004–006, not by certificate validity or a count
window. Test co-retention, partial bundle loss, expiry and redelivery offline.

For a [reviewed detached ADC source](013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-source-custody),
the opening reservation fixes its receipt profile together with the original
provider, policy and deadlines. A verified matching receipt consumes the
reservation in the same capture event. Its signed case deadline supplies the
detached check, and the original proof horizon survives capture. An opening
written before the profile was recorded keeps its full-record interpretation.

P036-006 and P036-008 own lifecycle/link contracts before their consumers:
P078-013 and P013-DFR-003 respectively. Consumer acceptance must prove the joined
behavior, but it is not a reverse implementation dependency of these contracts.

## Portable admission custody profile (2026-10-30)

The bounded LLR-003 runtime qualification below passed. P036 owns retention
and erasure; LLR adds no independent retention policy. P036-004a freezes this
bounded profile and P036-005a implements it without closing their parent rows.

Every custody capture, including the first import at a new holder, derives its
absolute payload horizon from original verified admission time, bounded by the
local P091 ceiling and, for detached material, `case/not-after`. Import time is
an audit fact, never a renewed lease. Missing finite policy refuses capture.
Evidence holds never extend payload retention. Proof dependencies are content
addressed and held while their receipts are retained; no public access follows
from using an unencrypted proof CAS. The pure lifetime laws are shared with Agora;
transactions and storage remain owned by each component.

All payload classes use independent random DEKs and existing AEAD. No derivation
from a durable root and no DEK backups in v1. AAD binds schema/purpose, entry ID,
signature-bearing commitment and absolute `until`. The journal stores references,
not inline plaintext or base64 bundles. Detached metadata, tombstones and key
handles never expose the unsigned private record ID.

Capture commits in this order: durable DEK file, durable ciphertext blob, then
journal fact. Each fact binds `provider/revision`. Recovery destroys orphan keys
and blobs before serving requests. A journal ahead of its provider triggers
reconciliation, never silent revision reset. Erasure commits `erase-requested`,
drains/cancels bounded key-use leases, unlinks the key and fsyncs its directory,
then commits `erased`. Startup completes interrupted erasures before decrypting.
Restored keys contradicted by journal facts are destroyed with `re-erased`;
missing keys without an erasure fact produce `payload-unavailable`. Minimal
erasure knowledge lives in the journal at least until the original payload
horizon. Every key open/use checks the horizon with the shared observed-time fence.

After `erased`, the local provider holds no key that can decrypt the payload,
and no Memarium operation, projection, export or journal replay yields its
plaintext. Exclusions: copies already exported to other holders; simultaneous
restoration of provider and journal from before erasure; physical media remanence.
The provider assurance projection explicitly reports `rollback-anchor: absent`
in v1; no independent anchor is configured. A common rollback of
provider, journal and time fence cannot be detected without an independent anchor.
The built-in application backup reads journal facts and never reads provider
keys or payload files. This is the `by-construction` scope of `backup/exclusion`; it is
not a full custody recovery backup. Exported proof/ciphertext replicas require
separate retention metadata. External backups and volume encryption are reported
as `unknown`; operator-declared snapshot retention is not evidence of destruction.
Relay NULL/WAL removal is only `unreachable`.

The acceptance criteria distinguish two levels of custody completeness: `verifiable` contains the LLR-002 basis;
`ingestible` additionally contains the P041 revocation basis. These are evaluation criteria, not persisted summary flags: the summary reports
payload/evidence availability only. Recompute LLR-002 or P041 with current local
trust and time to determine the respective level. They convey neither imported
trust nor cached authorization. Evidence
can be appended with local first-seen facts without renewing payload horizons.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P036-004a | Bounded portable-admission custody retention contract | done | P036-004; P035-019 | Finite origin-bound horizons, P091 ceilings, separate payload/proof holds, replay and first-import laws. |
| P036-005a | Erasable portable-admission custody | done | P036-004a; custody fence | Real capture/export/import, key-destroyed gate, crash recovery, provider/journal rollback reconciliation, detached privacy and bounded carriers. No media sanitization claim. |
| P036-005b | Custody backup and replica adapter | todo | P036-005a | Replicate journal/checkpoints, ciphertext and proof CAS with bounded retention; exclude DEKs, verify restore and explicit provider replacement. Existing selected-fact backup is not this adapter. |

### Recovery and release boundaries (review, 2026-10-30)

Custody has a dedicated owner stream per scope, not a tag-filtered personal fact
stream. A committed checkpoint selects the live entries, provider identity/head,
and erasure knowledge still within its original horizon, followed by a new tail.
The checkpoint head is committed after its bounded snapshot. Recovery never
replays earlier generations. Limits apply to live entries (16,384), individual
facts and evaluation work, not the number of facts since installation. Legacy
personal facts migrate once by reserved kind, without a personal-history page cap.
Snapshot work is amortized over at least max(128, live entries) tail facts;
restarts retain that accounting. Historical generations remain append-only;
checkpointing bounds replay, not total disk usage or retirement authority.

`replace-provider` is an explicit authenticated operator action. It binds a new
provider identity to the existing journal and marks older payloads unavailable
without changing their horizons or erasure/tombstone facts. A missing provider
root also makes its proof CAS unavailable. If only `keys/` was lost, replacement
preserves `blobs/` and `proofs/`; proof-only exports remain possible. An existing
healthy provider is never silently reset. Interrupted replacement is retryable
through its durable intent and journal fact. New custody captures work afterwards.

The storage classes are distinct even when under one private root: `keys/` must
not enter backups; ciphertext `blobs/`, public proof `proofs/`, owner journal and
checkpoint records may be replicated under their own horizons and holds. The
existing selected-personal-facts backup does not include these custody streams
or implement a custody backup. P036-005b owns that missing adapter; losing the
entire provider currently loses both payload and proof, without disabling future
custody. Do not infer a recoverable replica from the assurance label.

`export` and `read-private` resolve the current local
`disclosure/classification` under P091 and use the Memarium egress gate. Missing
classification is quarantined and refuses. The local operator route accepts only
Personal-to-Personal disclosure; it performs no implicit declassification.
`read-private` has a closed request, requires local operator authentication,
checks provider health, erasure and horizon, and commits a payload-read fact before
returning exact bytes. Failed audit returns no bytes. Portable detached exports
still exclude private payloads. `status` reads availability facts without releasing
payload. Neither authentication alone nor receipt trust authorizes disclosure. Operator
responses use HTTP no-store. These additions correct the unreleased local-v1
request/export contracts; unknown operations still refuse under closed schemas.

### Bounded acceptance, 2026-10-30

P036-004a and P036-005a passed their bounded gates at Node `db1153640f234cfa3e8c049e3e55ddbc5d93bc5f`
and Orbidocs `d7a0eaaa3a5fb6e07ad4a849d994600842a6d938`. The joint run passed
543 Rust component tests (one pre-existing ignored), four cold custody processes
and five historical-store cases under measured OS network denial, separate
HTTP/current-presenter checks, scoped Clippy and 14 qualifier mutations. Extracted
replay and two-store retrieval agreed for bundle `8c2f6a078c6232997c0a66d365ad19119beedf2a2783b4ca106b258c52bfbd9c`.
Evidence: `node:docs/evidence/portable-admission/2026-10-30-custody-qualified/README.md`; audit: `node:docs/audits/ACCEPTANCE-PORTABLE-CUSTODY-2026-10-30.md`.
V2 certificates remain synthetic; P015-005 certificate exchange, P036 parent
tasks, LLR-009, remote-human presentation, external-backup erasure, simultaneous
journal/provider rollback, media sanitization and release readiness remain separate.

### Custody boundary requalification (2026-10-30)

Boundary review requalification at clean Node febf8b33 / Orbidocs 6eb1f6b6 passed 593
component tests, one existing ignored case, four cold custody consumers and six isolated
historical cases, scoped Clippy and 16 mutation refusals. Extracted replay and
both-store retrieval agree for bundle
4c2dba4a43c2d6670f3c9397aa5164955d5b216931a96057f9932bc8f1a19600. Dedicated checkpoints,
explicit provider replacement, current operator disclosure/private read, bounded local
observations and independent historical sequences are covered. P036-005b full backup and
publisher/key-destruction liveness remain separate. See
`node:docs/audits/ACCEPTANCE-PORTABLE-CUSTODY-REVIEW-2026-10-30.md`.

The prior dated qualification remains unchanged. This follow-up preserves the
bounded claim and does not close parent P036, P015-005 or LLR-009.

## Owned runtime fact streams (P026-012c, 2026-10-29)

This is separate from P036-004–008 personal-entry horizons. Physical stream
mechanics are owned by [S028](../60-solutions/028-temporal-storage-convention/028-temporal-storage-convention.md#owned-stream-retirement-tracker).
The [P026 continuation design](026-assessment-dependent-context.md) is its first
consumer. Legacy mixed Personal remains protected; no historical erasure is claimed.

| ID | Task | Status | Depends on | Completion gate |
| --- | --- | --- | --- | --- |
| P036-009 | Freeze private owner fact streams | done | S028-OS-001 | Owner-only read/write/import, no generic Personal view/export/index exposure, per-schema fact identity and retired-stream refusal. |
| P036-010 | Cut over Agent writes at startup | done | P036-009; S028-OS-002 | Expected-head barrier before Agent load, digest-verified locator, new generation after barrier, old writer/recovery/import fenced; no legacy copy or deletion. |
| P036-011 | Qualify dedicated versus legacy recovery | done | P036-010; S028-OS-003 | Fresh S=0 and actual previous-binary legacy, cutover crash matrix, old-binary refusal, bounded range I/O and exact unchanged legacy bytes. |


The 2026-10-29 Node implementation installs the owner journal before Agent load
and admission. It preserves the immutable legacy prefix, appends an expected-head
barrier, checks an exact descriptor and routes new facts outside Personal discovery.
The owner port exposes no generic import/export/read surface; ordinary Memarium
owner-tag writes refuse before idempotency. Per-schema identities and controlled
restart/refusal tests live in `node:memarium-runtime/docs/OWNER-JOURNALS.md` and
`node:memarium-runtime/docs/AGENT-FACT-IDENTITIES.md`. The bounded clean executable profile is qualified at Node `d5ad1392` / Orbidocs
`365a3796`: eight exact legacy facts, one barrier, two dedicated facts, current
restart and previous-binary exit 2 on the exact unknown schema. Normal/-O loose
and extracted results agree; twenty controls refuse in each variant. See
`node:docs/evidence/agent-runtime/2026-10-29-p026-012c-01/README.md`.
P036-009/010/011 close only this owner-journal/cutover profile. Controlled
interruption, capacity and locator/allocator faults remain component evidence;
at that checkpoint, independent S028 physical-failure/cost qualification remained partial. No physical
erasure, audit-unit retirement or total-Node startup bound is implied.


### Owner-journal review boundary (2026-10-29)

A subsequent critical review found that generic JSONL materialization could repair
a torn owner suffix during append/seal/retirement verification. The owner contract
requires non-repairing validation for every such read, not only startup replay;
refused bytes must remain unchanged. Current-head discovery also needs exact
byte-bound EOF and stable anchors in the presence of legitimate trailing blank lines.
Agent recovery must bind the persisted wrapper identity, schema metadata and source
correlation to the complete validated domain payload before registry admission.

The prior checkpoint and v1 qualifier remain frozen. Its independent checker did
not bind all owner facts to the same Agent/request, so it is insufficient for the
stronger reviewed claim. A versioned verifier must preserve the old source pin,
verify fact/command/session links and complete anchor extents, exercise an ordinary
fresh S=0 restart as well as previous-binary legacy, and observe temporary-root
cleanup before reporting it. New component and ordinary-process evidence are
recorded separately; none of these requirements establishes physical media erasure
or independent S028 failure/cost qualification.


The reviewed profile is qualified separately at clean Node `5d62641f` / Orbidocs
`9690ac42` (ordinary run 02). It verifies eight unchanged legacy facts plus the
barrier and two dedicated resume records, and a fresh S=0 case with eight dedicated
facts unchanged across restart. Normal/-O loose/extracted results agree; 41 controls
refuse per variant (164 refusals). The final implementation materializes verified
envelopes directly from one non-repairing scanner; it never invokes generic repair
for owned lifecycle reads. All 155 storage/Memarium and six Agent-adapter tests pass.
See `node:docs/evidence/agent-runtime/2026-10-29-p026-012c-01-review/README.md`.
P036's named cutover profile remains done; independent S028 failure/cost gates and
later P026 audit/context work remain partial or open. Historical v1 is preserved,
including its explicitly demonstrated verifier limitation.

The subsequent S028 checkpoint at clean Node `6fc81f7d` / Orbidocs `050d8d58`
renews the same named previous/current-daemon cutover profile and corrects the
remaining post-append generic-reader call. Its independent public-API/cost cases
are recorded in the [Node storage report](https://github.com/diapod/node/blob/main/docs/evidence/agent-runtime/2026-10-29-p026-012c-01-storage/README.md).
Native ENOSPC remains unqualified after image-mount refusal. P036-009/010/011 stay
done only within their named cutover profile; S028-OS-003 and parent stage01 are
not closed by this renewal.

The later clean Node `4f8369ff` / Orbidocs `c85d213f` run 05 renews this same
ordinary legacy/fresh restart and prior-binary refusal bridge with all 11 scoped
S028 native/cost cases qualified. See the [retained closeout](https://github.com/diapod/node/blob/main/docs/evidence/agent-runtime/2026-10-29-p026-012c-01-storage/README.md).
S028-OS-003 and P026-012c-01 are now done within the frozen local profile;
P036-009/010/011 retain their named scope. General Personal forget remains logical,
legacy facts remain protected, and later cross-owner audit-unit/dispatch/context
retention is not implemented or qualified by this result.

### Startup and source-retention limits (2026-10-29 review)

Before upgrading, the operator must allow for the initial Personal discovery limit:
1,000,000 records and 512 MiB, including facts unrelated to Agent. Exceeding it
refuses the whole daemon's startup; isolated Agent degradation is not implemented.
The selected Agent replay limit is shared across legacy and dedicated facts:
100,000 wrappers / 256 MiB. The dedicated stream also has an independent encoded
JSONL-envelope ceiling, which can refuse sooner because it includes framing.
These are admission/recovery bounds, not retention or a supported pruning recipe.
The protected legacy prefix currently fences relocation, archive and compaction
of the entire Personal fact stream indefinitely. Stage01 has no release operation;
a future replacement-source protocol must discharge this dependency explicitly.

### Catalog-v3 review renewal (2026-10-29)

The [v3 qualification](https://github.com/diapod/node/blob/main/docs/evidence/agent-runtime/2026-10-29-p026-012c-01-storage-v3/README.md)
at Node `0ec8dbac` / Orbidocs `1b870593` renews the fresh/legacy ordinary-daemon
restart and previous-binary refusal proof with S028 byte-anchor recovery and
physical reclamation. Startup transfers the verified owner projection once to
Agent load; subsequent explicit recovery rechecks it. The documented shared
recovery ceilings, whole-daemon discovery refusal and permanent Personal fence
remain unchanged. No context authority, retention saga or memory is restored.


### Source-bound portable admission custody (2026-11-13)

P035-019a/019b produce current receipt v2 and material v3. A capture that discards
`source/evidence` cannot establish later LLR-002 custody. The explicit
`memarium-admission-custody-request.local.v2` and export v2 carry material v3;
frozen v1 remains closed. Both versions use the same operator authority and
existing P036 owner, deadlines and erasure journal. Recognizing a source grants
neither policy adoption nor disclosure.

Required source metadata remains proof material. Full Matrix PDU buffers are
payload: they are sealed with the author under the same per-entry erasure key
and payload deadline, and never stored in the proof directory. The private
versioned payload container preserves exact buffers; raw historical payloads
keep their declared encoding. Source material v3 has one receipt, so at most one
full PDU joins the author in that container. A bounded 192 KiB private encrypted
container covers both existing per-buffer limits and JSON/base64 overhead; wire,
proof and evidence-retention budgets do not increase. Unreferenced source
objects and payload-bearing enrichment refuse before persistence. Erasure, provider loss and restored retired keys
must make both unreachable, even under a longer metadata hold. This is not a
new public PDU digest, transport or lifetime policy.

The compact intake basis of a full-record SQLite v3 case receipt is also
payload. Capture authenticates it by reconstructing the exact signed intake
commitment with the author buffer, profile and T0 status. Verify the decision
status at the final decision under P036's independently adopted inspection
grant. The case owner's grant and current decision remain separate. Obtain
the exact payload reference from this verified basis. The receipt's intake
and policy digests commit to different values. Retain the basis beside the
author under the same payload key and horizon. Keep both signed clock
statuses in proof metadata, including on enrichment. The source-aware P036
operator route v2 uses the existing material v2 envelope for this metadata-only
enrichment and for export after payload loss. It preserves the exact v3 signed
receipt and the retained entry's source-aware encoding. While payload is live,
export carries material v3. Metadata-only material cannot satisfy a complete
deferred case proof. The legacy P036 route refuses this family on enrichment
and export. Byte and retention limits remain those of the versioned payload
container and existing owner.

Capture verifies the complete original source proof before storage. Enrichment
may change cumulative status/closure knowledge but cannot replace source facts,
add payload or restore erased bytes. Explicit versioned export and local reads
must recover the original source objects while payload remains live, and omit
it after erasure. Missing source material refuses custody; no timestamp fallback
or synthetic anchor may satisfy ordinary-v1 Gate B. Implementation conformance
and actual SQLite/Synapse continuity qualification remain separate claims.

### Finite authoring buffer contract (P015-011, 2026-11-16)

The [accepted P015-011 contract](orbidocs:doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/authoring-output-retention.md)
limits the protected authoring retry buffer and adopts existing local full-record
inspection under current operator/Vault authority. The owner confirms capture
without opening payload; detached private bytes remain outside this adoption.
Read-private audit is not a confidentiality barrier against authorized local
full-record inspection. The bounded P015-011 runtime passed loose/extracted and
fresh both-store qualification at Node `c15ec3e13`. The accepted identity-bound
replica exception proves isolated integrity/extraction, with primary retirement
blocked until additive full isolated adoption; qualifier filesystem hermeticity
is not claimed. Final software gates, review, owned-cache cleanup and fresh
qualification after cleanup passed; the full-record task/capability is done as
of 2026-11-17. Private detached readback remains a separate extension.
See `node:docs/evidence/matrix-opaque-envelope/2026-11-16-authoring-retention/README.md`.
