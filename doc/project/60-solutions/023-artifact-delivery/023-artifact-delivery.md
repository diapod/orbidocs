# Artifact Delivery

`Artifact Delivery` is the host-owned delivery and admission plane for moving
schema-bound artifacts between Orbiplex components, nodes, and public/federated
substrates without forcing every component to own transport connections or
interpret peer topology.

Status: `partial`

Date: `2026-05-08`

## Executive Summary

Artifact Delivery separates a component's intent from the concrete transport used
to satisfy that intent.

A component should be able to say:

```text
deliver this artifact envelope under delivery plan P
```

The host-owned Artifact Delivery runtime then performs:

```text
outbound authorization
  -> recipient resolution
  -> transport selection
  -> transport execution
  -> inbound admission
  -> exactly one domain acceptor
```

INAC becomes the private/direct node-to-node transport adapter inside this plane,
not the top-level abstraction. Agora remains the public/federated record
substrate. Middleware and node-attached components can opt into Artifact Delivery
through explicit inbound acceptor and outbound send declarations, visible to the
operator as data. The delivery plan may contain a single recipient selector,
multiple destinations executed in parallel, or staged fallback routes such as
`node -> on failure -> agora`.

The key decision is strict: inbound artifact admission is single-owner, not a
middleware chain. A given artifact kind has at most one authoritative acceptor.
If a domain needs fan-out, it must do so behind one explicit acceptor that owns
that domain semantics.

[Proposal 088: Pull-Based Artifact Acquisition](../../40-proposals/088-pull-based-artifact-acquisition.md)
defines future operator-admitted pull from independent sources. It reuses this
solution's inbound admission and exact acceptor registry after carrier-neutral
verification; it does not become another outbound transport adapter and does not
change Artifact Delivery's single-owner rule.

P088 may also consume bounded plural location advice received through INAC. Such
advice can point to an exact alternate, an exact fallback, or a related artifact,
including a parseable carrier that embeds a portable package. It remains inert
retrieval guidance: resolving a URI, extracting a candidate, and verifying its
bytes do not select or bypass an Artifact Delivery acceptor. Only the ordinary
inbound admission path may hand the verified artifact to one authoritative domain
owner.

## Context and Problem Statement

### Planned Consumer Profiles and Single-Source Trackers

The following continuations, first collected on 2026-10-11, reuse this plane.
They are planned consumer bindings, not additional implemented adapters or a new universal wire
protocol. Each owner freezes exact artifact/admission shapes before runtime
exposure; new public contracts go through Schema Gate and normal compatibility
review. Existing completed delivery profiles retain their status.

The operator promoted the Node-owned Agora publisher binding P035-001–003 to
mandatory Node hard-MVP completion conditions on 2026-11-04. All three tasks must
close before hard MVP or `alpha-node` can be ready; the existing AD MVP adapter
does not complete the producer migration. This changes only that consumer
binding's release scope, not the scope of the other continuations below.

| Consumer path | Delivery/admission composition | Authoritative plan and tracker |
|---|---|---|
| Node-owned Agora publishers | Sign first; AD `agora-default`; ordinary Agora admission | [P035-001–003](../../40-proposals/035-agora-topic-addressed-record-relay.md#delivery-integration-tracker), consumed by P026/P067 and Seed publishers |

For [Agora producer publication](../../40-proposals/035-agora-topic-addressed-record-relay.md#publication-intent-and-destination-readback),
AD owns the exact transport effect and its bounded retry after handoff.
One AD delivery can represent a Matrix room send used by several relay
outcomes. Agora supplies the independently authenticated admission decision
per destination. The transport result leaves that decision to the relay.
| Nym issuance and renewal | Private AD/INAC with separate issuer/applicant acceptors | [P015-001–003](../../40-proposals/015-nym-certificates-and-renewal-baseline.md#delivery-integration-tracker) |
| Memarium federation replication | P081 bounded replication, AD/INAC, Memarium policy/write port | [P036-001–003](../../40-proposals/036-memarium.md#replication-tracker) |
| Schema/contract transfer | INAC or P088 acquisition -> AD exact descriptor acceptor | [P028-001–003](../../40-proposals/028-service-schema-catalog.md#descriptor-integration-tracker), [P024-008](../../40-proposals/024-capability-passports-and-network-ledger-delegation.md#capability-schema-acquisition) |
| Template sharing | Private INAC or explicit public profile; inert template acceptor | [P029-001–003](../../40-proposals/029-workflow-template-catalog.md#sharing-integration-tracker) |
| Outbound privacy provider | Privacy-aware route selection; no assumed INAC anonymity | [S010-001–003](../010-anon/010-anon.md#privacy-integration-tracker) |
| Alliance policy distribution | Independent bootstrap grant; private INAC or admitted acquisition | [P079-005a–005c](../../40-proposals/079-cross-federation-alliance.md#implementation-tracker) |
| Whisper cooperative cover requests | Private AD `inac-direct`; one cover acceptor; the [minimal-trace profile](#minimal-trace-delivery-profile) | [P013-CIM-001–008](../../40-proposals/013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking), [S023-001–002](#minimal-trace-delivery-profile) |
| Messaging consent-loss recovery | Frozen attempts; typed INAC outcomes and body-free historical reconciliation; one retry owner | [S027-009-01–05](../027-messaging-middleware/027-messaging-middleware.md#consent-loss-recovery-tracker), registered 2026-10-28 |

Shared implementation constraints:

- Reuse `artifact-delivery-core`, `artifact-delivery`, `ad-host`, existing INAC
  bridges, object retention and deferred-operation status. Domain adapters call
  these ports; they do not own peer listeners or a second transport retry queue.
- Carry exact artifact schema/version, digest/size, caller/recipient authority
  and domain correlation using existing contracts wherever possible. Delivery ids
  are not domain transaction ids; receipt is not publication everywhere, issuance,
  replication apply, installation or policy activation.
- Authorization precedes retention/enqueue and domain effects. Revalidate
  time-dependent and revoked authority before delayed effects; neither retries
  nor a cached positive decision can extend a grant. Policy checks at the final
  domain acceptor remain independent of carrier admission.
- Define recoverable domain-intent-to-AD-submission binding, bounded retention and
  redacted status. Follow S028 and `node:DEV-GUIDELINES.md`; one authoritative
  acceptor invokes existing domain write ports rather than a parallel importer.
- Preserve direct relay interoperability, discovery/lookup, peer-session bootstrap
  and live Room/Sensorium traffic. These continuations do not mandate moving them
  into durable artifact delivery, nor permit private-to-public fallback.
- Each tracker closes on retained producer/carrier/acceptor/restart evidence,
  explicit real versus substituted boundaries and Node ledger reconciliation,
  not documentation changes or adapter-only unit tests. Missing dependencies keep
  that consumer profile incomplete without reopening unrelated completed baselines.

### Proposed persona handoff after Alpha {#persona-handoff}

For [P035-022](../../40-proposals/035-agora-topic-addressed-record-relay.md#persona-admission)
the producer checks the domain decision, required detached evidence
and current consent before publication handoff. A failed private
reservation produces the same publication traffic as an abandoned
draft. Evaluate the private exchange separately under the
[P112-018 transport review](../../40-proposals/112-nymosium/persona-proof-feasibility.md#transport).
Existing delivery support alone establishes no privacy guarantee.

In NP06 preserve the signed bytes and required detached evidence on
each authorized route. Relay consent alone triggers no peer probe.
In NP09 cancel after commit but before handoff. Enqueue nothing and
leave the committed slot occupied. In NP10 reconcile uncertain handoff
through authorized readback without resending. Erase private intent
links and queued preparations by
[Q](../../40-proposals/112-nymosium/persona-privacy-baseline.md#clocks)
even on restart. Defer on uncertainty. A delivery ID cannot recover
an erased private association or authorize another publication.

An uncertain joint decision blocks handoff in
[all four trials](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#profiles).
Only `r2+hold` and `H+hold` test a [local hold](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#local-resolution).
In NP10 verify after restart that the hold never enters the queue,
receipt or readback request. Neither its expiry nor a late decision
token triggers a send. No delivery retry may contact eligibility
after qualification in `H` or `H+hold`.

**Independent release in H, proposed 2027-01-01.** Apply
[EP05–EP06](../../40-proposals/035-agora-topic-addressed-record-relay/independent-release-verification.md#replay)
to a separate ADC-014 case. P013 orders withdrawal against
release. Once the case authority accepts the exact intent, a later
case withdrawal leaves its delivery obligations intact. The
P035-022 cancellation control above concerns a different operation.
Preserve the reserved handoff binding. Assign the delivery ID
only at AD admission. Before admission, reconcile by reservation.
After admission, AD alone owns transport retries under that ID.
AD still checks transport authority, access and deadlines. A lost
reply cannot establish absence or authorize a second release.
No new transport permission follows.

### Existing Delivery Plane

The Inter-Node Artifact Channel (INAC) solution defines a direct artifact transfer
surface between authenticated nodes. During design review, a sharper separation
emerged:

- INAC should own private/direct node-to-node artifact transport.
- A higher layer should own component-facing delivery intent, recipient resolution,
  outbound permission, operator-visible routing, and inbound admission dispatch.
- Components must not each create their own peer listeners, Matrix rooms, retry
  loops, or transport-specific connection managers.
- Existing middleware `input_chains` are useful precedent for declarative
  runtime registration, but their chain semantics are too broad for artifact
  admission.

Without this layer, every component that needs inter-node artifact movement would
need to know whether to call INAC, Agora, Seed Directory, peer-message dispatch,
or Matrix mailbox. That would duplicate transport logic and
make policy invisible to the operator.

With this layer, components request artifact delivery through one host-owned
interface, and the host keeps transport, policy, and admission routing coherent.

Current implementation status:

- `node/artifact-delivery-core` owns pure envelope validation, route expansion,
  recipient resolution for the MVP selector set, outbound authorization,
  deterministic delivery ids, target deduplication, and failure classes.
  Startup/config validation now also rejects duplicate route/default/group ids,
  unknown outbound route refs, recursive or unresolved configured defaults,
  nested groups, empty groups, and invalid route plans before the first
  delivery request is accepted.
- `node/artifact-delivery` owns the host runtime, exact transport adapter
  selection by resolved `adapter_scheme`, stage/target outcomes, idempotent
  retry by deterministic delivery id, and a SQLite delivery ledger at
  `<node-data-dir>/storage/artifact-delivery.sqlite`.
  The SQLite ledger uses explicit `user_version` migrations, `busy_timeout`,
  `foreign_keys`, and WAL-oriented pragmas; idempotent retry preserves the
  original submission timestamp.
- `node/ad-host` is the in-process host-service composer for Artifact Delivery.
  It owns the composed runtime handle, the background recovery worker, Matrix
  mailbox transport/worker/chunk-store ownership, AD route/status snapshots,
  AD-owned transport cache status, and inbound acceptor construction. It does
  not know daemon HTTP routes, `EndpointRuntimeContext`, or daemon config types;
  the daemon maps layered config into `AdHostConfig`, owns lifecycle/local HTTP,
  and supplies future peer/INAC/middleware/object-store seams through
  consumer-side traits rather than reverse dependencies. The token-protected
  object-store fetch path is likewise mediated through the `ad-host`
  object-store seam, so AD HTTP routes do not reach into daemon store internals
  directly. The `inac-direct`, `agora-publish`, Matrix mailbox, and
  `object-store-indirect` transport adapters, `agora-record:` and
  `inac-peer-artifact:` payload resolvers, peer-artifact transport cache,
  tracing observer, supervised channel acceptor, in-process acceptors, and
  JSON-e Flow acceptors now live behind this boundary; the daemon supplies only
  consumer-side `PeerSender`, `ArtifactObjectStore`, `ArtifactObjectFetchIssuer`,
  `InacAdmissionBridge`, middleware, Memarium, contact-request, and Matrix
  sealing shims until future host-service crates take over their native seams.
  The daemon-local AD HTTP routes are now a domain route module over the
  `AdHost` API, not a place where transport adapters, recovery workers,
  acceptors, or object-store internals are composed.
- The daemon exposes `artifact.delivery.send` and the narrower host-local
  `artifact.delivery.retain`. Retain accepts one caller-owned, digest-and-size
  bound object, returns its immutable `artifact-store:` ref and a P081 receipt,
  and grants neither read, delivery, publication, nor recipient authority.
  Its first consumer is P084 Sensorium Web representation retention.
  The daemon also exposes
  `GET /v1/artifact-delivery/routes`,
  `GET /v1/artifact-delivery/deliveries`, and per-delivery lookup.
- Node UI exposes `/admin/artifact-delivery` as an operator view over routes,
  adapters, config diagnostics, and recent deliveries.
- The daemon registers the `agora-default` publish adapter. It accepts
  byte-identical `agora-record.v1` artifacts and submits them to the configured
  Agora HTTP endpoint. That endpoint may be a local supervised `agora-service`
  or a remote/thin-node relay endpoint configured in the adapter. Artifact
  Delivery must not require every publishing node to run a local Agora service.
- `agora-default` does not sign records. Components that need host custody use a
  separate host capability such as `agora.record.sign` first, then pass the
  already signed `agora-record.v1` through Artifact Delivery.
  Story-005's local acceptance profile is a narrow exception for repeatable
  laptop smoke tests: public Whisper candidates may be signed by a deterministic
  nym fixture only when the middleware is started with an explicit acceptance
  mode guard. That fixture certificate is topic-scoped and short-lived, and is
  not a production signing path.
- For S027-009 the local `artifact.delivery.reconcile` capability reads the exact
  prepared submission binding of the authenticated Messaging component. The
  [request](../../../schemas/artifact-delivery-reconcile.local.v1.schema.json)
  and [result](../../../schemas/artifact-delivery-reconciliation.local.v1.schema.json)
  contain correlation data and observations. The owner selects the original peer
  from the saved projection and performs at most one query on an established,
  authenticated WSS session. The exact binding can still correlate the handle
  after the execution record has been removed. Matrix-only routing returns
  unavailable for this read.
  Before the first body push, AD seals the peer's admission support observed
  over the existing authenticated session in that same binding. The pin binds
  the original exact query and receiver. The first possible emission time is
  saved when AD records its first debit. The `receiver-coverage` purpose
  requires both facts and makes one current support-only query to the original
  authenticated peer. The ordinary historical purpose can still correlate a
  result when coverage evidence is absent.
  The original admission-support probe and the fresh retry check share a
  per-peer slot and can wait for it within their original deadlines. The
  historical point read keeps its own per-peer slot. A timeout retains a
  typed availability result and provides no coverage evidence.
  An uncertain retry freezes the receiver and exact earlier generations in
  `policy.messaging/retry-coverage`. AD checks the resolved node, prior
  execution state and retained pins against a fresh support-only observation
  before each possible emission debit. The current contract, epoch, coverage
  start and original resume horizon all participate in the check.
  On inbound Messaging pushes, AD carries the host-owned reservation context
  only to the Messaging acceptor. That acceptor verifies it against the host's
  active INAC reservation before applying current receive authority.
- `ad-host` owns the `inac-direct` adapter. Local targets use the local
  `InacRuntime` short-circuit; remote targets use the daemon-supplied
  `PeerSender` seam over the peer supervisor's authenticated WSS peer-message
  session with `msg = "inac.v1"`. `ad-host` also owns the Matrix mailbox
  store-and-forward transport, inbound worker, and sealed chunk store; the
  daemon supplies only the concrete node-key sealer shim and Matrix sink
  configuration. Matrix mailbox is enabled only through explicit
  routes/fallbacks.
  The `inac/authorization.mode` carried by an AD target is explicit and
  mode-bound: `invitation-passport` for receiver-issued invitation passports,
  `capability-passport` for generic capability-scoped pushes such as
  `messaging-receive@v1`, and `custody-passport` for Memarium custody pushes.
  AD forwards this proof; INAC remains the receiver-side authority gate.
  Remote WSS inbound `offer`/`push` frames are fail-closed by default and must
  match `inac_peer_transport.inbound_allowed_peers`
  before they reach Artifact Delivery admission. A configured-but-unavailable
  peer session is retryable; a disabled peer transport is a permanent delivery
  configuration failure.
- Matrix mailbox is a carrier, not an authority. Outbound mailbox delivery
  requires explicit INAC authorization in the target addressing, seals the
  `inac-control.v1` frame as `artifact-mailbox-sealed.v1` to the recipient
  node, and posts it as a Matrix event. The current suite
  `node-static-x25519+a256gcm` derives a shared secret from the two nodes'
  static keys. A successful open implicitly authenticates the sender to the
  recipient. P104-005 plans the hybrid suite `x25519-mlkem768+a256gcm@v1`
  and a dated v1 network read window. P104-018 specifies how v2 authenticates
  the sender and when erasing the recipient's key protects stored envelopes.
  Only the authenticated sender identity reaches INAC. [P104 §6.1, Mailbox v2 security requirements](../../40-proposals/104-post-quantum-cryptographic-migration.md#61-mailbox-v2-security-requirements)
  The receiver may reassemble sealed chunks in its bounded transport store.
  It unseals, revalidates size and `sha256:*`, feeds the frame through the same INAC/Artifact Delivery
  admission path used by WSS, including the same explicit
  invitation/capability/custody passport modes, and only caches inline payload
  bytes in the host-owned peer artifact store after the frame is accepted.
  Replay protection is not delegated to Matrix ordering: it relies on AD
  idempotency keys and INAC invitation/passport consumption semantics. The
  inbound worker exposes bounded
  operator-visible status (`enabled`, `running`, received/accepted/rejected
  counters, panic count, cache write failures, last error, last event time)
  through the AD status surface without exposing payloads, passport bodies, or
  Matrix event bodies.
- The local `inac-direct` adapter is governed by Artifact Delivery outbound
  allowlists when it is reached through `artifact.delivery.send`. Direct
  component calls to INAC host capabilities such as `inac.offer`,
  `inac.request`, or `inac.push` are governed by the separate INAC outbound
  allow gate. These gates are intentionally distinct until a shared policy
  registry is proven necessary.
- The runtime has the first inbound acceptor registry with single-owner conflict
  detection for `(artifact schema, content type)` classes, deterministic
  inbound admission ids, receiver-local admission/refusal ledger, and
  operator-visible admission status APIs. Inline inbound artifacts are checked
  for `size/bytes` and non-empty `sha256:*` byte identity before an acceptor is
  invoked. Exact content-type acceptors may coexist with one wildcard acceptor
  for the same schema; exact matches win and the wildcard remains the fallback.
  `ad-host` now owns concrete host/component acceptor adapters for supervised
  HTTP middleware, in-process `inac.push`, `agora-record.v1`,
  `memarium-blob.v1`, `contact-request.v1`, and explicitly configured pure
  JSON-e Flow acceptors. The daemon supplies only the effect shims for
  middleware calls, Memarium custody, contact-request persistence/notification,
  and local INAC admission. `POST /v1/artifact-delivery/admissions` remains the
  shared inbound admission path. Remote INAC WSS peer messages feed this same
  admission path on the receiver.
- Current production adapters can resolve referenced payloads through an
  explicit resolver registry. The initial production resolver is
  `artifact-store:`, rooted at `<node-data-dir>/storage/artifact-store`; it
  canonicalizes paths, rejects symlink/path escapes, limits relative ref suffix
  length, opens without following final symlinks on Unix, caps size, and
  verifies the declared `sha256:` digest before invoking a transport adapter or
  acceptor. Small resolved payloads remain inline; larger local/resolved
  payloads become file-backed values so stream-capable adapters can avoid
  materializing one large JSON body.
  The daemon also registers separate public-space Memarium resolver schemes:
  `memarium-public-entry:<entry-id>` resolves to the entry payload body and
  `memarium-public-fact:<fact-id>` resolves to the full fact, both as canonical
  JSON with size and digest verification. Scoped Memarium resolver schemes
  `memarium-entry:<space>:<entry-id>` and `memarium-fact:<space>:<fact-id>`
  are also available for spaces such as `personal`, `community`, `public`, and
  `crisis`, but they require outbound component context and reuse the host's
  `memarium.read` passport gate before reading. `agora-record:<record-id>` is
  available as an explicit opt-in resolver: it fetches the record from the
  configured Agora endpoint, rejects declared or advertised response sizes above
  the resolver limit, and still treats the envelope digest as the source of
  truth. `inac-peer-artifact:<node-id>:<artifact-id>` is also available as an
  explicit opt-in resolver backed by the host-owned peer artifact cache; it is a
  digest-bound local cache lookup, not a remote fetcher and not a trust source.
  The peer artifact cache is an AD transport cache, not Memarium and not a
  temporal/fact store: it carries no provenance, may be evicted by TTL/count/byte
  policy, and is reconstructable from the transport source.
  Other schemes such as `http:` or `file:` are not implicitly enabled.
- The runtime records, validates, and enforces the mechanical subset of
  `policy`: route/selector allowlists, fan-out and byte caps, delivery timeout,
  retry budget, idempotency, and the privacy-vs-transport invariant that
  `privacy = private | private-direct` can use only adapter schemes explicitly
  reviewed as private-safe. The reviewed private-safe set is `inac-direct`,
  `matrix-mailbox`, and `object-store-indirect`;
  public/federated or merely unreviewed adapters fail closed. Envelopes may
  carry optional top-level `classification`; guarded INAC/private routes require
  it and apply the shared classification egress guard before transport. Domain
  retention and revocation freshness semantics remain owned by adapters or
  domain acceptors and must fail closed if unsupported.
- Story-005 uses both sides of this path: public candidates go through
  `AD -> agora-default`, while private/direct candidates are signed as
  byte-identical `agora-record.v1` artifacts and transported through
  `AD -> inac-direct` to the configured peer. A private/direct record is not a
  public Agora publication. The Story-005 smoke pre-warms the direct A -> B peer
  session with the host-owned `peer.session.establish` capability and gives the
  private AD route a longer timeout than public Agora publication, because
  private/direct delivery may have to wait for a WSS peer session.
- `capability-many`, `participant`, `org`, and `routing-subject` selectors may
  carry `max/nodes` to bound fan-out at resolution time before the route-level
  target cap is enforced. Participant and routing-subject resolution is
  host-composed through Seed Directory projections and has a daemon-side TTL
  cache; `org` resolution is fail-closed through an explicit host-composed
  resolver that currently maps configured org custodians to participant node
  candidates. The core crate only sees lookup traits. Public routing-subject
  lookup only returns `public-unlinked` bindings. Other disclosure modes are
  stored facts, not enumerable public routing results until a separate
  authorized presentation path exists.
- Discovery-backed direct delivery now has a transport evidence bridge for
  node endpoints. When Seed Directory can provide `node-address-attestation.v1`
  for a resolved participant or routing-subject node, the daemon records the
  selected `endpoint/certificate` fingerprint and advisory route id in the peer
  supervisor's endpoint evidence companion. The subsequent WSS dial carries the
  fingerprint into `DialCandidate.expected_tls_certificate_sha256` and the
  advisory route id into the TLS CN consistency check; both fail closed on
  mismatch before INAC or Artifact Delivery payload exchange. For
  `routing-subject` selectors, the daemon additionally requires the attested
  endpoint certificate advisory route id to equal the requested
  `routing:did:key:...` subject before producing a direct target. Advisory
  `route:` ids must be non-empty, and delegated `routing:did:key:...` advisory
  ids are protocol-validated as Ed25519 did:key material before endpoint
  evidence is accepted. This bridge
  keeps transport evidence in daemon composition; Artifact Delivery core
  continues to see only resolved targets and route policy.
- Discovery and routing freshness are governed by
  `peer_discovery.freshness_policy`. Deployment-class defaults encode the
  current public profile recommendation: endpoint advertisements are short-lived
  reachability candidates, endpoint attestations are short-to-medium evidence,
  service CA material and routing bindings live longer, and resolver cache TTLs
  remain short.
- For direct subject-node delivery, endpoint evidence is not merely diagnostic.
  A resolved subject node is promoted to a concrete direct target only when the
  Seed Directory attestation provides usable `endpoint/certificate` evidence for
  the selected endpoint. `fresh` evidence can be used immediately; `usable`
  evidence still carries a certificate pin but may require a fresh probe or peer
  handshake before sensitive payload exchange. Stale or dead evidence is not
  used for direct/private delivery.
- Service CA material follows a separate trust-policy path. The daemon exposes
  `service_ca_trust_policy` and an operator evaluation endpoint for
  `service-ca-material.v1`; cryptographic signature verification must succeed
  before local policy evaluation is meaningful, and accepting a candidate under
  local policy does not automatically install it as a runtime trust root.

The hard-MVP implementation now includes the generic object-store indirect
transport: the schema and selector vocabulary are backed by a daemon adapter,
token-bound HTTP fetch, sealed Matrix mailbox control dispatch, and
receiver-side rehydration before normal admission. INAC authorization/invitations,
`agora-record:` payload resolution, public/scoped Memarium referenced payload
resolution, configurable Memarium custody target-space policy for
`memarium-blob.v1`, lightweight AD profiling counters, WSS stream chunks above
the inline ceiling, the `inac.stream.chunk.binary.v1` chunk carrier with
JSON/base64url fallback, Matrix mailbox store-and-forward with room lifecycle
repair and larger-object event chunking, metadata-only read-only observers, and
`inac-peer-artifact:` peer artifact resolution are implemented at MVP level.
The MVP also includes a P055-style
deferred submit mode, a manual recovery pass, and a daemon background recovery
worker enabled by default:
`artifact.delivery.send?mode=deferred` persists an accepted delivery and returns
`deferred-operation.v1` with a stable `operation/id`, `expires_at`,
`audit/outcome-ref`, and a `status_href` that resolves to canonical
`deferred-operation-status.v1`. `POST /v1/artifact-delivery/recover` retries
recoverable ledger records, preserves previous attempts in `retry/history`, and
returns schema-gated `artifact-delivery-recovery.v1`. The background worker is
host-owned, has configurable interval/batch/pass-deadline limits, shuts down
cooperatively with the daemon, and is visible in the Artifact Delivery operator
status. If a daemon exits while a delivery is `running`, the SQLite ledger
marks that interrupted record as `failed-retryable` on the next open; normal
recovery still only executes `accepted` and `failed-retryable` records, so live
in-process streams are not duplicated.

The daemon-level knobs are intentionally small:

- `artifact_delivery_recovery.enabled` defaults to `true`;
- `artifact_delivery_recovery.interval_ms`, `batch_limit`, and
  `pass_deadline_ms` bound automatic recovery work;
- `artifact_delivery_acceptors.http_admission_allowed_source_adapters` is the
  control-plane HTTP admission source allowlist. Empty means deny-all for
  `POST /v1/artifact-delivery/admissions`; in-process transport adapters such
  as the WSS INAC peer handler may still call the runtime admission path
  directly after their own transport policy gates;
- `artifact_delivery_acceptors.supervised_channel` declares supervised channel
  middleware acceptors with `component_id`, `artifact_schema`,
  optional `content_type`, `invoke_path`, request timeout, and response size
  limit. The referenced component must exist in the daemon middleware config at
  startup;
- `artifact_delivery_acceptors.in_process` declares host-composed acceptors
  built by `ad-host`. The daemon supplies effect shims. Supported examples
  include `invoke = "inac.push"`, `invoke = "agora.record.ingest"`,
  `invoke = "memarium.inac.accept"` and `invoke = "contact.request"`.
- `artifact_delivery_acceptors.json_e_flow` declares pure JSON-e Flow inbound
  acceptors. These flows are compiled once at daemon startup, must contain a
  `respond` step that yields an `InboundAdmissionResult`, and cannot declare host
  capability calls.
- `inac_peer_transport.inbound_allowed_peers` is the
  receiver-side remote WSS INAC allowlist. Empty means deny-all; this prevents
  ambient authority unless a later INAC gate accepts an invitation or capability
  passport.
- `artifact_delivery_adapters.matrix_mailbox.enabled` defaults to `false`.
  Enabling it requires a Matrix homeserver URL, access token, mailbox room alias
  prefix, server name, event type, event payload byte limit, and retention
  window for the host-owned peer artifact cache. The current implementation
  always seals mailbox control frames before posting them; `seal_plain_payloads`
  remains a conservative configuration marker and must not be treated as a
  plaintext bypass. Single Matrix events carry `artifact-mailbox-sealed.v1`.
  When the sealed payload would exceed the configured event byte limit, the
  sender emits `artifact-mailbox-chunk.v1` events in the same deterministic
  recipient room. The receiver stores chunks under
  `<data-dir>/storage/artifact-delivery/matrix-mailbox-chunks/`, validates
  per-chunk digests, total sealed digest, count, size, TTL, and duplicate
  consistency, then unseals and enters the normal AD/INAC admission path. Room
  `ensure` is retried around send failures and status exposes room readiness,
  room errors, chunked transfer counters, chunk event counters, and inbound
  worker counters without payload/passport bodies. The current Matrix mailbox
  chunker still materializes the sealed payload locally and caps that path at
  the AD default resolved-payload budget (64 MiB); Matrix media or a streaming
  object-store protocol remains a later layer. Peer artifact cache cleanup runs
  at startup and
  opportunistically after a bounded number of writes; corrupt indices, expired
  entries and orphaned content files are removed before count/byte cap eviction.
  Resolver reads also fail as retryable cache misses when an index is expired or
  its content file has disappeared, so evicted cache state does not surface later
  as an acceptor-level file I/O failure.
  `peer_artifact_cache_max_entries` defaults to `4096`,
  `peer_artifact_cache_max_bytes` defaults to `256 MiB`, and zero is invalid
  when Matrix mailbox is enabled. These limits are transport-cache hygiene, not
  Memarium retention policy.

## Proposed Model / Decision

Artifact Delivery is a node-attached host runtime composed by the daemon or host.
It is not a separate public protocol and not a workflow engine.

Its responsibilities are:

1. Accept component delivery requests.
2. Authorize outbound artifact schemas per component.
3. Resolve recipient selectors into concrete delivery targets.
4. Choose and invoke a transport adapter.
5. Receive artifacts from transport adapters.
6. Authorize inbound delivery.
7. Dispatch to exactly one authoritative acceptor.
8. Expose route tables, conflicts, counters, and refusals to the operator.

### Layering

```mermaid
flowchart TD
  C["Component intent"] --> AD["Artifact Delivery runtime"]
  AD --> OA["Outbound allow table"]
  AD --> R["Recipient resolver"]
  R --> TS["Transport selector"]
  TS --> INAC["INAC transport adapter"]
  TS --> AGORA["Agora publish adapter"]
  TS --> MATRIX["Matrix mailbox adapter"]
  INAC --> ADIN["Artifact Delivery inbound admission"]
  MATRIX --> ADIN
  AGORA --> AGORAA["Agora admission"]
  ADIN --> IA["Inbound acceptor table"]
  IA --> D["Domain component acceptor"]
```

The diagram is intentionally asymmetric: publishing to Agora is not the same as
private delivery to a node. Agora is a public/federated record substrate with its
own admission rules. INAC WSS and Matrix mailbox transports feed Artifact
Delivery inbound admission for private/direct artifacts.

### Core Vocabulary

| Term | Meaning |
|---|---|
| Artifact | A byte-identical payload with a declared schema/kind, content type, digest, size, and optional envelope id. |
| Component | A supervised middleware, in-process node-attached component, or other host-composed actor allowed to request delivery or accept inbound artifacts. |
| Outbound allow | A config/report declaration that a component may send artifacts of selected schemas through Artifact Delivery. |
| Delivery envelope | One single-arity request object carrying component identity, artifact, delivery plan, and policy. |
| Recipient selector | A transport-neutral target expression such as node, participant, capability-first, configured-default, or agora-default. |
| Recipient resolver | Host-owned resolver that turns a recipient selector into one or more concrete transport targets. |
| Delivery plan | A declarative route plan containing one or more stages. Each stage has targets, execution mode, success policy, and optional fallback behavior. |
| Destination group | A locally configured set of recipient selectors, for example future user-defined groups such as friends, family, work, or synchronizers. |
| Transport adapter | A concrete delivery mechanism such as INAC over WSS, Matrix mailbox store-and-forward, or Agora publish. |
| Inbound acceptor | Exactly one authoritative component endpoint for one artifact schema/content-type class. |
| Admission | The host-owned inbound gate that checks transport context, authorization, budgets, idempotency, and acceptor lookup before calling the acceptor. |

### Delivery Envelope Shape

The eventual wire/control shape should be formalized as a schema such as
`artifact-delivery-envelope.v1`. The important point is single arity: the
component submits one delivery envelope, and the `delivery/plan` inside that
envelope chooses the recipient mode, fan-out, and fallback behavior. The
component API should not grow separate methods for `send_to_node`,
`send_to_participant`, `send_to_capability`, `send_to_group`, or
`publish_to_agora`.

The host capability name is `artifact.delivery.send`.
The default call is synchronous from the caller's perspective: the host persists
the delivery and attempts transport execution before returning
`artifact-delivery-result.v1`. A caller that explicitly opts into
`?mode=deferred` receives canonical `deferred-operation.v1` instead; the
delivery can then be observed through
`/v1/artifact-delivery/deliveries/{delivery-id}/operation-status` and retried by
the host's recovery pass. `?mode=deferred` is the only canonical URI selector;
boolean aliases such as `?deferred=true` are not part of the contract. This
keeps P055 as the shared deferred response contract while Artifact Delivery
continues to own its own delivery ledger and transport semantics.

An exact submission on the standard durable ledger may request a shared
emission budget through `policy.emission/budget`. AD retains the policy with the
bound plan. It reserves an emission after the current execution guard and before
adapter entry. The first debit opens the window, limited by the delivery deadline.
All targets and subsequent recovery calls use the same durable count and cap.
The host may impose a lower count. Support probes and historical admission
reads incur no emission debit. Both the first support probe and a retry coverage
check use the receiver's support-only budget, separate from exact admission
reads. A committed debit can outlive an interrupted handoff.

The solution-level shape is:

```json
{
  "schema": "artifact-delivery-envelope.v1",
  "component/id": "vendor.middleware",
  "artifact": {
    "schema": "vendor.foo.v1",
    "content/type": "application/json",
    "digest": "sha256:...",
    "size/bytes": 1234,
    "bytes/base64": "..."
  },
  "delivery/plan": {
    "mode": "sequence",
    "stages": [
      {
        "stage/id": "direct-node",
        "mode": "parallel",
        "targets": [
          {
            "selector/kind": "node",
            "node/id": "node:did:key:..."
          }
        ],
        "success/policy": "all"
      }
    ]
  },
  "policy": {
    "privacy": "private",
    "delivery": "at-least-once",
    "max/recipients": 1,
    "timeout/ms": 5000
  }
}
```

The artifact bytes remain domain-owned. Artifact Delivery may validate the outer
envelope, content type, size, digest, authorization, delivery plan, recipient
selectors, and delivery policy, but it must not reinterpret the domain payload.

For ergonomic MVP implementations, a single `recipient` selector may be accepted
as syntactic sugar and normalized immediately into a one-stage `delivery/plan`.
The normalized plan is the internal contract.

### Delivery Plans

The delivery plan is the place where multiple destinations and fallback live. It
is not a workflow engine: it only describes how to deliver the same artifact to
one or more transport targets.

A `delivery/plan` may either contain inline `stages` or a `route/ref` pointing to
a configured route. Route references are normalized to concrete stages before
authorization and execution.

Route ids are stable operator-facing names. A route may carry an internal
`route/version`; the delivery ledger records the expanded normalized plan so
historical runs remain auditable after a route changes.

Recommended plan vocabulary:

| Field | Meaning |
|---|---|
| `route/ref` | Optional configured route id. Mutually exclusive with inline `stages` in the request envelope. |
| `mode` | Plan execution mode. MVP: `sequence`. Later: `parallel` for independent top-level stages. |
| `stages` | Ordered stage list. In `sequence` mode, the next stage runs only if the current stage fails under its success policy. |
| `stage/id` | Stable local id for diagnostics and idempotency. |
| `targets` | One or more recipient selectors resolved by the host. |
| `success/policy` | Stage success rule: `all`, `any`, or `quorum`. |
| `quorum/min-success` | Required when `success/policy = quorum`. |
| `on/failure` | Optional next stage id for explicit fallback routing. If omitted in `sequence` mode, the next listed stage is the fallback. |

Validation and resolution failures are not delivery failures. A malformed
selector, such as `selector/kind = node` without `node/id`, fails before any
transport adapter is invoked. An unresolved configured default or group is also
a route/configuration error. Fallback applies only after a valid target has been
resolved and a delivery attempt fails under the stage's success policy.

Direct node with Agora fallback:

```json
{
  "mode": "sequence",
  "stages": [
    {
      "stage/id": "direct-node",
      "mode": "parallel",
      "targets": [
        {
          "selector/kind": "node",
          "node/id": "node:did:key:..."
        }
      ],
      "success/policy": "all",
      "on/failure": "public-agora"
    },
    {
      "stage/id": "public-agora",
      "mode": "parallel",
      "targets": [
        {
          "selector/kind": "agora-default"
        }
      ],
      "success/policy": "all"
    }
  ]
}
```

Send to an explicit node, a configured group, and Agora at once:

```json
{
  "mode": "sequence",
  "stages": [
    {
      "stage/id": "fanout",
      "mode": "parallel",
      "targets": [
        {
          "selector/kind": "node",
          "node/id": "node:did:key:..."
        },
        {
          "selector/kind": "group",
          "group/id": "friends"
        },
        {
          "selector/kind": "agora-default"
        }
      ],
      "success/policy": "all"
    }
  ]
}
```

Group fallback where the group succeeds if at least one member succeeds:

```json
{
  "mode": "sequence",
  "stages": [
    {
      "stage/id": "primary-node",
      "targets": [
        {
          "selector/kind": "node",
          "node/id": "node:did:key:..."
        }
      ],
      "success/policy": "all",
      "on/failure": "synchronizers"
    },
    {
      "stage/id": "synchronizers",
      "targets": [
        {
          "selector/kind": "group",
          "group/id": "synchronizers"
        }
      ],
      "success/policy": "any"
    }
  ]
}
```

Group expansion is policy-sensitive. A group selector resolves to zero or more
concrete recipient selectors, and the stage's `success/policy` decides whether
the expanded group fails on the first member failure (`all`), only when every
member fails (`any`), or when fewer than a configured number succeed (`quorum`).

Stages may mix explicit targets and configured targets. For example, one stage
may include explicit `node` selectors, a `configured-default`, a `group`, and a
future `capability-many` selector such as "up to two acceptable `agora.relay`
providers". All selectors are first resolved into concrete canonical targets,
then deduplicated, and only then counted against fan-out limits and executed.

Resolution order:

```text
inline targets / route ref
  -> resolve configured-default
  -> expand groups
  -> resolve capability selectors
  -> produce canonical concrete targets
  -> deduplicate by canonical target key
  -> enforce fan-out and target allow limits
  -> execute transport adapters
```

Example canonical target keys:

- `inac:node:<node-id>` for direct node delivery;
- `agora:default:<topic-or-route-id>` for the local default Agora route;
- `agora:node:<node-id>:<topic-or-route-id>` for a future explicit node-hosted
  Agora target;
- `matrix-mailbox:node:<node-id>` for the Matrix mailbox store-and-forward
  transport.

This deduplication happens after full resolution because only then can the host
see that an explicit `node/id`, a configured default, a group member, and a
capability resolver result all point to the same concrete destination.

When multiple selectors resolve to the same concrete target, the retained target
keeps the first provenance in this priority order:

```text
explicit -> configured-default -> group -> capability/subject/org
```

This keeps operator diagnostics stable: the target is delivered once, but the UI
can still explain why that target was selected.

### Configured Routes and Groups

The preferred operational shape is config-driven. Components may request a named
route, and the host config decides whether that route delivers to one node,
several nodes, a future user-defined group, Agora, or staged fallback targets.

The config may also pin a named default to a concrete `node/id`. This does not
create a separate selector kind. The selector kind remains `node`; the configured
default simply resolves to a concrete node selector. This keeps the protocol
small while allowing an operator to say "the default private destination for
this component is exactly this node".

Example effective config fragment:

```json
{
  "artifact_delivery": {
    "defaults": [
      {
        "name": "primary-recipient-node",
        "selector": {
          "selector/kind": "node",
          "node/id": "node:did:key:..."
        }
      }
    ],
    "groups": [
      {
        "group/id": "synchronizers",
        "members": [
          {
            "selector/kind": "node",
            "node/id": "node:did:key:..."
          },
          {
            "selector/kind": "node",
            "node/id": "node:did:key:..."
          }
        ]
      }
    ],
    "routes": [
      {
        "route/id": "private-whisper-default",
        "plan": {
          "mode": "sequence",
          "stages": [
            {
              "stage/id": "direct-recipient",
              "targets": [
                {
                  "selector/kind": "configured-default",
                  "name": "primary-recipient-node"
                }
              ],
              "success/policy": "all",
              "on/failure": "synchronizer-group"
            },
            {
              "stage/id": "synchronizer-group",
              "targets": [
                {
                  "selector/kind": "group",
                  "group/id": "synchronizers"
                }
              ],
              "success/policy": "any"
            }
          ]
        }
      }
    ]
  }
}
```

The component-facing envelope can then stay small:

```json
{
  "schema": "artifact-delivery-envelope.v1",
  "component/id": "whisper-intake",
  "artifact": {
    "schema": "whisper-private-transfer.v1",
    "content/type": "application/json",
    "digest": "sha256:...",
    "size/bytes": 1234,
    "bytes/base64": "..."
  },
  "delivery/plan": {
    "route/ref": "private-whisper-default"
  }
}
```

Route references are still subject to outbound authorization. A component is not
allowed to smuggle a wider route through a named config entry unless its
outbound allow permits that route id, target selector classes, and fan-out
limits.

`recipient/selectors` in an outbound allow is an authorization allowlist, not a
routing plan and not a fallback order. For example, allowing both `node` and
`agora-default` means the component may use either selector when the
`delivery/plan` or configured `route/ref` explicitly selects it. It MUST NOT
mean "try node, and if `node/id` is missing, publish to Agora".

`configured-default` may also be used as one target inside a larger stage, not
only as a whole `route/ref`. This lets a sender combine explicit recipients with
operator-owned defaults without knowing whether the default expands to one node,
a group, or a local public/federated route:

```json
{
  "mode": "sequence",
  "stages": [
    {
      "stage/id": "fanout",
      "mode": "parallel",
      "targets": [
        {
          "selector/kind": "node",
          "node/id": "node:did:key:A"
        },
        {
          "selector/kind": "configured-default",
          "name": "private-whisper-default-targets"
        }
      ],
      "success/policy": "any"
    }
  ]
}
```

### Recipient Selectors

Implemented recipient selector kinds:

| Kind | Meaning | Likely transport |
|---|---|---|
| `node` | Send to one explicit node id. | INAC WSS |
| `configured-default` | Resolve a named local default from host config; the default may resolve to a concrete `node` selector. | Configured adapter |
| `agora-default` | Publish an Agora record to the default local/federated Agora route. | Agora publish |
| `capability-first` | Pick the first acceptable node advertising a capability. | Seed Directory + policy |
| `capability-many` | Pick up to N acceptable nodes advertising a capability. | Seed Directory + policy |
| `participant` | Resolve an explicitly public/operator participant to one or more reachable node ids under local policy. This is opt-in disclosure, not the privacy-preserving default. | Seed Directory + policy |
| `org` | Resolve an organization through an explicit host-composed org lookup. The current daemon resolver uses configured org custodians plus Seed Directory participant projections and fails closed when no evidence is available. | Org custody/policy + Seed Directory |
| `routing-subject` | Resolve a delegated, scoped contact/delivery identity to one or more reachable node ids without publishing the root participant id. | Seed Directory + policy |
| `contact-lookup` | Resolve a lookup-safe contact index through a host-composed Contact Catalog consumer path, then normalize the result to a `routing-subject` or concrete `node` target. MVP supports `lookup/mode = invitation-only`, `blinded-digest` or `psi`, `purpose = messaging`, `selector/purpose = contact-request/messaging`, and `max/nodes = 1`. A node may use a local provider when one is configured, but the consumer role is separate from running `contact-catalog-service`. | `contact.lookup` host capability / Contact Catalog client + Seed Directory subject lookup |

Later recipient selector kinds:

| Kind | Meaning | Resolver |
|---|---|---|
| `group` | Resolve a user-defined local group such as friends, family, work, or synchronizers. | Host config + policy |
| `agora-node` | Publish to an explicitly selected node-hosted Agora endpoint. | Agora endpoint resolver |
| `matrix-mailbox-node` | Leave a private artifact control message in a node mailbox room. | Matrix mailbox adapter |

`capability-first` and `capability-many` were added after the initial MVP once
the route/default/group core was stable. They remain transport-neutral
selectors: Seed Directory resolves candidates, Artifact Delivery still performs
local outbound authorization and adapter selection.

`contact-lookup` is deliberately a recipient selector, not an `artifact/ref`
resolver scheme. For the Story-010 messaging path, `selector/purpose` is
`contact-request/messaging`: the first segment names the AD use case and the
second segment names the domain being approached. This allows host policy to
permit contact lookup for `contact-request.v1` while still denying full message
delivery until the receiver has issued a scoped `messaging-receive` passport.
Slash-separated values are acceptable for this field because they are semantic
tags, not route
paths or resolver scheme names.

Contact lookup is not the Contact Catalog synchronization channel. It performs
one recipient-resolution lookup for a delivery plan. Provider-to-provider
Contact Catalog sync belongs to the catalog/provider surface: host-authorized
control plane, direct catalog data plane, and no Agora publication path. The
host-composed AD resolver first tries the local Contact Catalog lookup
surface and may fall back to trusted remote Contact Catalog providers discovered
through Seed Directory when the local provider is unavailable. Remote fallback
is mode-aware: the provider passport must advertise the requested
`lookup/mode`, so a `psi` or `blinded-digest` selector is not silently routed to
an invitation-only provider. The result is only addressability: it
produces `routing-subject` or `node` delivery candidates. It does not authorize
the eventual push; INAC/AD passport and admission gates still decide whether the
artifact is accepted.

For the inbound side of the same first-contact flow, AD/INAC runs a
schema-registered `contact-request.v1` preflight before the contact-request
acceptor. The hook is deliberately narrow: it can opt out by local config,
extract block candidates from the request, deny candidates that match Local
Relationship `status = blocked`, and attach a logical dedupe hint. It cannot
accept the artifact by itself, cannot create a relationship, and does not widen
unknown-peer admission for `message-envelope.v1` or other schemas.

The daemon exposes the same Contact Catalog consumer path to the user UI through
the host `contact.lookup` capability, but that path is a discovery/read-model
surface rather than a delivery admission surface. It may surface a
`routing-subject` match whose Seed Directory binding has no fresh
`endpoint/certificate` evidence yet, so the operator can see that the contact is
known. Direct AD delivery to a `routing-subject` remains stricter: the delivery
resolver still requires usable endpoint evidence with
`endpoint/certificate.advisory/route-id` matching the requested routing subject.

The current capability selector filter is intentionally narrow: it supports
`target/node-ids` as a local allowlist/intersection filter. Issuer,
endorsement, and passport-profile filters belong to the next policy iteration;
until then the daemon accepts only Seed Directory entries whose capability
passport verifies against the configured sovereign authority set and whose
`node_id` / `capability_id` match the requested capability.

Participant and routing-subject resolution are deliberately split:

- `participant` is for explicit public/operator disclosure. The expected Seed
  Directory source is a verified `node-operator-binding.v1` bundle, where the
  participant issued the `node-primary-operator` passport and the node signed
  the corresponding acceptance.
- `routing-subject` is the privacy-preserving contact/delivery direction. It is
  a delegated, scoped identity that can be indexed by Seed Directory without
  publishing the root `participant:did:key`.
- Both selectors resolve to concrete node candidates before transport
  execution. Transport adapters still connect to `node-id`; neither
  participant nor nym becomes a transport-layer identity.
- Candidate ordering should use the local Seed Directory projection timestamp
  (`accepted_at` / `received_at`) descending, with `node_id` ascending as a
  deterministic tie-break. Remote-declared timestamps are input facts, not the
  ranking authority.

For nym-authored public posts, Artifact Delivery should treat contact as a
separate routing problem:

- the public post may carry an optional `contact/ref` or equivalent hint;
- that hint resolves to a `routing-subject`, not to the hidden root
  participant;
- AD then resolves `routing-subject -> node candidates`, encrypts or carries the
  already encrypted private reply according to the artifact contract, and
  delivers to the selected `node-id`;
- if the post has no contact hint, AD must not infer a route from the nym's
  author identity alone.

### Outbound Allow Table

Inbound support must not imply outbound authority. A component may accept
`vendor.foo.v1` and still be forbidden from sending it.

A component can send through Artifact Delivery only when an explicit outbound
allow exists:

```json
{
  "component/id": "vendor.middleware",
  "schema": "vendor.foo.v1",
  "recipient/selectors": ["node", "configured-default", "group", "agora-default"],
  "route/refs": ["private-whisper-default"],
  "target/node-ids": ["node:did:key:..."],
  "artifact/ref-schemes": ["memarium-public-entry"],
  "fanout/max-targets": 3,
  "fallback/max-stages": 2,
  "max/bytes": 262144,
  "requires/capability": "artifact-delivery.send"
}
```

If a component needs both input and output for the same schema, the schema must
appear in both the inbound acceptor table and outbound allow table.

Referenced payload schemes are also authorization surface. When an outbound
allow carries `artifact/ref-schemes`, Artifact Delivery checks the `artifact/ref`
prefix before invoking a resolver. This lets operators authorize
`memarium-public-entry` without also authorizing `memarium-public-fact`, even
though both resolvers are backed by the same Memarium runtime.

Missing transport-specific selector parameters are a fast failure with
diagnostics. A `node` selector without `node/id` should produce a malformed or
semantically invalid envelope response, while a `configured-default` that does
not resolve to a concrete target should produce a route/configuration conflict
or disabled route. Neither case may silently fall back to `agora-default`.

Policy fields are part of the audited envelope contract, but they are not a
license to assume behavior the selected route cannot provide. Artifact Delivery
enforces the mechanical policy subset it owns directly: selector/route
allowlists, fan-out, byte caps, timeouts, retry/idempotency, and private policy
adapter allowlisting. Other policy terms must either be proved at the selected
route/adapter or domain acceptor boundary, or the delivery must be rejected with
a clear diagnostic. Examples include retention class, revocation freshness,
classification semantics, and operator-review requirements.

Route and adapter diagnostics should expose a `policy/support` projection rather
than leaving policy coverage implicit. The projection is descriptive, not the
source of authority: enforcement remains in route validation, outbound
authorization, adapter selection, and domain acceptor gates. Its purpose is to
let the operator see which policy fields are enforced by the core, which are
enforced by the selected adapter/domain layer, and which would fail closed as
unsupported before a delivery is accepted.

### Inbound Acceptor Table

Inbound admission is single-owner:

```json
{
  "schema": "vendor.foo.v1",
  "content/types": ["application/json"],
  "component/id": "vendor.middleware",
  "target/kind": "supervised-http",
  "invoke/path": "/v1/artifacts/accept",
  "max/bytes": 262144
}
```

For in-process node-attached components the same declarative row should exist,
but its target is a host-composed function rather than a loopback HTTP path:

```json
{
  "schema": "memarium-blob.v1",
  "component/id": "memarium",
  "target/kind": "in-process",
  "invoke": "memarium.inac.accept"
}
```

This is deliberately data-first: the operator should be able to inspect that
`memarium-blob.v1` delivered through Artifact Delivery will be accepted by
Memarium even if Memarium is compiled into the host rather than running as a
supervised channel middleware.

Artifact Delivery is a host-owned runtime service composed by the daemon, not a
separate supervised middleware process. The communication path to the concrete
acceptor depends on component placement:

- in-process Rust components are invoked through host-composed trait objects or
  functions;
- supervised middleware is invoked through daemon/middleware-runtime loopback
  HTTP using the component endpoint, auth token, lifecycle state, and timeout
  known to the host;
- JSON-e or JSON-e Flow participate only behind an explicit host-composed
  acceptor declaration.

The `artifact-delivery` runtime crate owns the admission registry, idempotency,
ledger, and status model. It must not own loopback HTTP clients, supervised
process lifecycle, or middleware auth details; those belong to daemon
composition.

Before payload resolution and acceptor invocation, the runtime may run
schema-registered `ArtifactAdmissionPreflight` hooks. A preflight is weaker than
an acceptor: it can deny cheaply or attach non-authoritative hints, but it
cannot accept an artifact, create domain state, issue passports, create
notifications, or fetch remote `artifact/ref` payloads. The runtime passes only
the artifact descriptor and inline bytes that fit the hook's declared
`max_input_bytes` budget, plus an explicit payload availability state so hooks
can distinguish inline bytes from missing or oversized payloads. This lets
domains such as Messaging add fast block, quota, or logical-dedupe checks
without teaching AD/INAC the semantics of `contact-request.v1` or
`message-envelope.v1`.

Before invoking an acceptor, the runtime validates the local artifact boundary:
schema and content type must be non-empty, the digest must be a non-empty
`sha256:*` content address, inline bytes must match both `size/bytes` and
digest, and non-inline artifacts must carry a non-empty `artifact/ref`. Inline
bytes and `artifact/ref` are mutually exclusive, so admission never has to infer
which payload location is authoritative. A byte-identity failure is recorded as
a receiver-local rejected admission and must not invoke the domain acceptor.

### Acceptor Response Contract

An acceptor returns a small admission result:

```json
{
  "status": "accepted",
  "artifact/ref": "memarium-public-entry:...",
  "idempotency/key": "sha256:..."
}
```

Allowed status values:

- `accepted`
- `already-present`
- `rejected`
- `retryable`

Artifact Delivery maps these to transport-level responses and operator-visible
counters. The acceptor owns any domain workflow it starts after admission.

`retryable` is an observation of an unsuccessful attempt, not final admission.
An exact subsequent request may rerun validation and the acceptor. The receiver
serializes concurrent work for the same admission identity, preserves prior
attempt facts, and projects the latest result. Accepted, already-present and
rejected outcomes remain final for exact replay. A crash during domain handling
still requires the acceptor's own idempotency contract; transport serialization
does not promise exactly-once domain execution.

A deferred-operation handle proves queue admission only. Dator may mark its
result delivery complete only after a successful domain delivery result, not
on HTTP 202 or a handle alone. Artifact bytes and idempotency identity remain
unchanged through delivery retries; no retry reexecutes the role.

JSON-e Flow may be an inbound acceptor only through an explicit declaration
bound to a concrete JSON-e Flow instance/template. A valid schema alone never
injects an artifact into JSON-e Flow. The operator-visible route table must show
which instance accepts a given schema/content-type class.

### Planned Messaging Delivery Recovery {#messaging-delivery-recovery}

[S027-009](../027-messaging-middleware/027-messaging-middleware.md#consent-loss-recovery)
owns the planned Messaging binding. S027-009-01/03 carry existing INAC refusal,
retryability and retry-after fields through durable AD outcomes and the proposed
`artifact.delivery.reconcile` port; a missing local delivery record is unknown,
not proof of non-delivery. A handle, Matrix publication or object-store write
cannot stand in for recipient domain admission.

S027-009-02/04 reuse immutable prepared artifact bytes and generation idempotency
before submission; bind the AD ID when known and recover lost replies by that
identity. AD alone owns transient pushes within a generation (the Messaging
profile allows at most five in 15 minutes, with stricter host policy winning).
Persist budgets/deadlines across restart; Messaging creates only explicit new
generations through its owner, with current authority/consent checks. Historical
acceptance does not authorize another push. This differs from the authority of an
accepted Whisper release commit even where prepared-byte recovery can be reused.

The [S027 retention profile](../027-messaging-middleware/027-messaging-middleware.md#retention-and-failure-boundaries)
protects outcomes and keys through safe reconciliation; neither generic cleanup
nor a retry worker may turn missing history into a fresh send. Qualification must
correlate producer, AD, INAC and domain outcomes, including late results and crashes.
Task status remains in S027, and existing AD qualifications are unchanged.

### Arca/Dator Service-Order Transport Consumer

The first marketplace consumer pair for Artifact Delivery is Arca/Dator remote
service-order execution:

- Arca sends private `service-order.dispatch.request.v1` artifacts through
  `artifact.delivery.send?mode=deferred` and records the deferred operation,
  status href, audit reference, request id, and correlation id on the workflow
  step.
- Dator owns the single `service-order.dispatch.request.v1` supervised acceptor,
  admits and deduplicates by `request_id` plus buyer/order identity, and starts
  provider-side execution only after admission gates pass.
- Dator sends terminal `service-order.result.v1` artifacts back to the request's
  domain `reply/target`.
- Arca owns the single `service-order.result.v1` supervised acceptor, correlates
  by `(workflow/run-id, workflow/phase-id, request_id)`, treats identical
  redelivery as `already-present`, rejects conflicting result digests, and closes
  the workflow step exactly once.

The provenance-bearing profile additionally admits `service-order.result.v2`
in Dator's outbound rule and Arca's acceptor allowlist. It preserves the exact
committed bytes and delegates independent inference-policy evaluation to the
buyer host. P090-008c proves this result path over real local WSS/AD with
supervised roles, restart and one paid release; its deterministic inference
server and explicit input/workflow preconditions are not physical federation
or end-to-end workflow-runner acceptance. External descriptor resolution remains
outside that profile.

The approved 2026-10-11 draft V2 portable-object extension carries up to three
exact external provenance descriptors in `execution/provenance-objects`, within
the same authenticated AD artifact and existing result allowance. The buyer
resolves only those bytes and verifies canonical digest, size and DAG semantics
before independent policy admission. It grants neither remote object fetching
nor locality authority. Historical inline deployment evidence is not renewed
by the component implementation; composed P094 operator qualification is open.

Status: the direct node-to-node, inline-JSON thin slice is implemented in the
Node reference Arca and Dator modules. Private-safe staged fallback
(`matrix-mailbox` / `object-store-indirect`) and object-store-indirect result
payloads for this specific service-order path remain later hardening layers.
The older peer-message service-order dispatch path remains as a compatibility
fallback, not as the source of new transport semantics.

### Implementation Guidance

The implementation should be stratified into four layers:

1. **Pure core**: synchronous, side-effect-free DTOs, validation,
   normalization, recipient resolution traits, target deduplication, outbound
   authorization, dispatch-plan construction, and stable failure classes. This
   layer must not depend on networking, SQLite, the daemon, Tokio, Agora, INAC,
   Memarium, or the system clock.
2. **Runtime**: adapter registries, inbound acceptor registries, durable delivery
   and admission ledgers, status lookup, retries, deadlines, bounded stage
   execution, idempotency, and error classification. This layer exposes
   acceptor traits but remains transport- and lifecycle-agnostic. Runtime
   deadlines are cooperative for synchronous adapters: every transport adapter
   must set its own I/O timeout or explicitly honor the deadline passed through
   the bounded work context.
3. **Host-service composition**: `ad-host` owns narrow edge implementations for
   INAC, Agora publish, Matrix mailbox delivery, supervised channel acceptors,
   in-process acceptors, explicitly configured JSON-e Flow acceptors, recovery
   workers, and AD-owned transport caches. It receives daemon-owned effects
   through consumer-side traits instead of importing daemon types.
4. **Daemon composition**: effective config loading, module-report ingestion,
   readiness diagnostics, host capability exposure, operator APIs, UI, and
   concrete shims for middleware, Memarium, contact-request, Matrix sealing,
   object-store, peer, and INAC effects.

The pure core pipeline should be explicit:

```text
validate envelope
  -> expand route/default/group plan
  -> resolve targets
  -> deduplicate by canonical target key
  -> authorize outbound plan
  -> build canonical dispatch plan
```

Failure classes are part of the wire/ledger contract and should not be derived
from internal error strings. The initial stable set is:

- `envelope-malformed`
- `envelope-invalid`
- `route-unresolved`
- `admission-conflict`
- `kind-not-supported`
- `outbound-denied`
- `adapter-transient`
- `adapter-permanent`
- `stage-timeout`
- `admission-timeout`
- `ledger-error`

Transport adapters are selected by exact `adapter_scheme` from each resolved
target, not by a soft `can_deliver(target)` probe. An adapter receives one
`DispatchTarget` plus one shared immutable artifact reference. It must not see
the whole dispatch plan and must not decide fallback order.

Inline payload fan-out should avoid copying large byte arrays. A simple
`Arc<[u8]>`-style shared byte value is sufficient for the first implementation;
the protocol does not need a separate bytes abstraction just for fan-out.

The runtime must persist the accepted submission and canonical dispatch plan
before invoking the first transport adapter. The dispatch plan should be stored
as canonical JSON using the project-wide JCS profile. A deterministic
`delivery/id` should be computed from a domain-separated, length-framed tuple of
sender-local fields, such as component id, artifact digest, normalized delivery
plan digest, and idempotency key. The receiver must not treat this sender-local
`delivery/id` as its admission identity; inbound admission needs its own
receiver-local `admission/id` and idempotency key.

The durable ledger should live in its own SQLite file under the node data dir
and record at least:

- submissions and canonical expanded plans;
- per-stage and per-target outcomes;
- inbound admissions;
- route and acceptor conflicts;
- timestamps, deadlines, and retry counters.

SQLite setup should follow existing node storage practice: explicit migrations,
WAL where appropriate, busy timeout, foreign keys, and transaction boundaries
around state transitions.

Effective config validation should fail readiness for unknown route refs,
unresolved configured defaults, empty groups, recursive groups, invalid quorum,
missing adapter schemes, and conflicting inbound acceptors.

### Multiple Dispatch Rule

Multiple authoritative acceptors for the same schema/content-type class are not
allowed in the MVP.

Startup/readiness behavior:

- no acceptor: inbound request returns `kind-not-supported`;
- one acceptor: route is active;
- more than one acceptor: readiness conflict, route disabled until resolved.

If a domain genuinely needs fan-out, it should register one explicit router
acceptor. That router then owns the domain fan-out semantics after Artifact
Delivery admission.

### Relationship to Middleware `input_chains`

Artifact Delivery should reuse the useful parts of the module report idiom:

- component declares capabilities as data;
- declarations include invoke paths and limits;
- host compiles the effective route table at startup;
- conflicts are operator-visible before first request.

It should not reuse chain semantics. Artifact Delivery admission is not an
`input_chains` pass, not a fan-out, and not a general middleware pipeline.

Preferred naming:

```text
inbound_acceptors
outbound_allows
```

Avoid naming this surface `handles_artifact_kinds`, because `handles` suggests a
chain or general workflow. `acceptor` says this is an admission boundary.

### JSON-e and JSON-e Flow

JSON-e and JSON-e Flow are not automatic Artifact Delivery consumers.

They may participate only when explicitly configured as an acceptor target or
when a domain component uses them internally after accepting an artifact. A valid
JSON schema alone must never cause an artifact to be injected into JSON-e Flow.

Valid models:

```text
artifact schema X -> DomainComponent acceptor -> DomainComponent may run JSON-e Flow
```

or, explicitly:

```text
artifact schema X -> configured json-e-flow acceptor template T
```

The second model requires an operator-visible declaration and normal outbound or
inbound capability checks.

### Relationship to INAC

INAC is the private/direct transport adapter under Artifact Delivery.

It owns:

- WSS peer session use;
- Matrix mailbox transport use;
- INAC control messages such as offer/request/push;
- session-scoped stream chunks when payloads exceed the inline ceiling;
- transport-level retries, peer budgets, and transport diagnostics.

It does not own:

- component-facing recipient selector semantics;
- capability-first or participant recipient resolution;
- outbound schema permissions;
- the global inbound acceptor table;
- domain workflow after an artifact is admitted.

The AD-to-INAC path and the direct INAC host capability path have separate
authorization gates in the current implementation. Artifact Delivery outbound
allowlists authorize components to use an AD route that happens to resolve to
`inac-direct`; INAC outbound allowlists authorize direct `inac.*` host
capability calls. This prevents a component that may use one surface from
implicitly gaining authority on the other.

### Relationship to Agora

Agora is not a private artifact courier. It is the durable public/federated record
substrate.

Artifact Delivery may route an outbound envelope to Agora only when the
recipient selector is explicitly Agora-shaped, for example `agora-default` or
`agora-node`, and the artifact is an acceptable Agora publication artifact. This
path goes through Agora's own publish/admission policy.

Do not silently replace a private node delivery request with an Agora publish.
For `privacy = private | private-direct`, Artifact Delivery denies every adapter
scheme except those explicitly marked private-safe by the host runtime. Today
that means `inac-direct`, `matrix-mailbox`, and `object-store-indirect`; new
adapters are denied under private policy until reviewed. Guarded INAC/private
routes also require a first-class `classification` label and reject missing or
over-restrictive labels before transport dispatch.

### Relationship to Seed Directory

Seed Directory is a recipient resolver input, not a transport.

Recipient selectors such as `capability-first` and `capability-many` may use Seed
Directory to find candidate nodes, but Artifact Delivery still owns the local
policy decision that selects a concrete target and transport.

`participant` and `routing-subject` selectors follow the same boundary.
Seed Directory provides projections such as public operator
`participant-id -> node candidates` and privacy-preserving
`routing-subject-id -> node candidates`, but AD remains responsible for outbound
authorization, route selection, deduplication, and adapter execution. The
privacy default is not to publish root `participant-id -> node-id`; that mapping
is reserved for explicit public/operator disclosure.

The daemon-side lookup treats remote Seed Directory responses as untrusted
input: response bodies are size-limited before JSON deserialization, entries are
verified against capability passport rules, and only matching `node_id` /
`capability_id` pairs are returned to AD.
The same daemon-owned Seed Directory query policy applies to AD capability,
participant, routing-subject, org-custodian, and Contact Catalog provider
discovery: `preferred-directory`, `quorum`, or `weighted-trust` selects discovery
sources, while AD still owns route policy and INAC/passport authorization.

Deferred lookup refinements are tracked in the implementation notes rather than
treated as current contract bugs: short negative caching for empty capability
results, endpoint-level retry/backoff, a shared blocking HTTP client, and
query-level result limits. These should be added only with explicit cache TTL,
diagnostic, and partial-result semantics.

### Relationship to Memarium

Memarium may be an inbound acceptor for `memarium-blob.v1` and a custody target
for domains that explicitly choose custody. Artifact Delivery must not decide on
its own to store arbitrary unknown artifacts in Memarium. Opaque storage is only
valid when the envelope kind itself is the contract, such as `memarium-blob.v1`,
or when a configured custody acceptor explicitly owns that policy.

### Relationship to Local Relationship Layer

Selector `kind = "group"` is resolved against Solution 032 (Local
Relationship Layer). Artifact Delivery calls
`local-relationship.group.resolve(group_id)` and receives a list of
`ResolvedRelationshipCandidate` records carrying `contact/ref`,
`class/id`, `relationship/fact-id`, and optional route hints. **AD does
not know what `friends` or `contacts` mean** — it only consumes resolved
candidates and applies its own passport/capability checks against each.

Group resolution is candidate selection, never authorization.
Relationship membership is one input to AD policy; the actual delivery
authority still flows through passports, outbound allows, and admission
gates. AD inbound acceptors may additionally require relationship-policy
predicates for autonomous custody / acceptance decisions; the predicate
evaluator returns a `relationship-policy-decision.v1` that AD treats as
one decision input alongside its existing checks.

Where Recipient Selector tables and examples in this document mention
groups like `friends` as illustrative names, the actual class semantics
live in Solution 032; this document references them but does not own
them.

### Direct-copy consumer design {#f2f-delivery}

[P042-F2F-001 revision 1](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#revision-1)
defines the handoff rules. [P042-F2F-003](../../40-proposals/042-inter-node-artifact-channel.md#f2f-tracker)
must demonstrate them through AD. In F2F01 compare a named route with inline
group and node selectors for the same classification, payload and approved
audience. Check recipient and grant collisions before node deduplication.
Reuse `expand_plan`, `resolve_targets`, outbound checks and the runtime's
`execute_stage` with its shared artifact and ordered target outcomes. Keep
the stage aggregate separate from publication readback. An INAC target
requires classification even when its inner record is public.

For [P065-F2F-003](../../40-proposals/065-local-relationship-layer/f2f-policy-probes.md#dispatch)
capture selected bindings before `resolve_targets` and compare them
at dispatch. At Node `16e6cbe7e` the resolver context identifies a
component and the daemon lookup defaults to the first operator.
Have the host resolve the represented participant's groups first.
Try explicit nodes with per-target `inac/authorization` before
extending the resolver. Preserve original route and egress constraints.

Use a recording `DeliveryTransportAdapter` in the existing runtime.
At this revision `dedupe_targets` compares canonical keys and priority.
The INAC node key omits the receiving owner and grant. The runtime
can also copy the plan key into each `TransportDeliveryRequest`.
Check both the authorization on the target and the idempotency key
on the request. Repeat with different recipients on distinct nodes
to detect a shared key even when no target was deduplicated.
Compare two explicit calls under the same budgets before proposing
any runtime change. Test a disallowed source route and a two-peer
plan with a one-target cap. The resolved singletons alone cannot
reconstruct those constraints. Retain the existing group and
routing-subject authorization tests as controls.

Keep the execution checks that precede handoff. A recording adapter
must observe each request as supplied, without filling a missing key,
class or grant from fixture data. Check call counts as well as targets.
The [INAC frame checks](../017-inter-node-artifact-channel/017-inter-node-artifact-channel.md#f2f-copies)
require separate observations after the real adapter builds the frames.

For [P024-F2F-002](../../40-proposals/024-capability-passports-and-network-ledger-delegation.md#f2f-cutover)
reuse per-target authorization and the recording adapter. Compare
the chosen profile, owner, grant digest and attempt with the actual
[INAC frames](../../40-proposals/042-inter-node-artifact-channel.md#f2f-proof).
Exercise an old queued peer leg after restart. Never substitute a
new ID or grant on the old attempt. Reconcile uncertain work before
a fresh approval. Keep the relay intent independent. Repeat both
directions of [F2F06](../../40-proposals/040-custodial-redelivery-and-tombstones.md#f2f-cutover)
without reserializing the stored deposit.

Record [P042-F2F-006 wire probe plan revision 1](../../40-proposals/042-inter-node-artifact-channel/f2f-wire-probes.md#revision-1)
with each adapter result. Keep the two identity profiles separate.
For [FW01–FW02](../../40-proposals/042-inter-node-artifact-channel/f2f-wire-probes.md#fw01)
check `inac_offer_frame` and `inac_push_frame` in
`node:ad-host/src/transport.rs` at Node `16e6cbe7e`. A standard offer
can synthesize a reference from the digest. A malformed grant can be
dropped while building a push. Neither behavior is valid on a reserved
leg. Trace [FW06](../../40-proposals/042-inter-node-artifact-channel/f2f-wire-probes.md#fw06)
through `legacy_inac_artifact_id`, `next_inac_delivery_correlation_id`
and `inac_response_to_target_outcome`. Check what reaches each peer
and what reply metadata survives in diagnostics. Preserve ordinary
transport behavior in the compatibility run.

Follow the [P042 handoff table](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#plans).
Resolve a frozen audience before node deduplication. Use the approved
target binding to project a reserved descriptor on the peer leg only.
If the adapter cannot isolate the class, grant, attempt key or retry,
choose independent AD calls before the first send. Never export a
common stage key, journal key or another recipient's identity.
For F2F03 bind readiness to the authenticated session at dispatch.
The ordinary adapter may stream even a small file-backed artifact.
Refuse file-backed, local and indirect paths for these classes
before any handoff. Test that the adapter emits no first chunk.

Use separate requests up front for incompatible grants, deadlines,
carriers or retry guarantees. Exercise unresolved groups before dispatch,
then partial failure and lost acknowledgement. Prove safe target recovery
before using a shared stage with retries. Supply the smallest failing input
before proposing any AD extension. Keep relationship and kind semantics
in the resolver and domain owners. No new transport or per-kind send API.

### Proposed receiver composition {#f2f-intake}

[P042-F2F-005](../../40-proposals/042-inter-node-artifact-channel.md#f2f-disposition)
keeps one acceptor per dispatch key. Reuse the pure evaluator within
that owner when configured. The existing `json_e_flow` acceptor returns
an admission result directly. It cannot perform a storage write.
Configuring `memarium.inac.accept` and
`artifact_delivery_acceptors.memarium_blob_custody` selects a space for
encrypted blob facts only. It supplies no direct-copy policy for
`agora-record.v1`.
Do not register a second acceptor to run after it. Compare a static
choice and a Flow choice through one validated effect path in F2F03.
Use the same [local policy outcome](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#rules)
for both. Recheck owner, contact, terms and revisions at commit.
Keep the decision private even on a node also running Agora.

The [P042-F2F-005 probe plan, revision 1](../../40-proposals/042-inter-node-artifact-channel/f2f-disposition-probes.md#revision-1)
is frozen. Node results are pending.
Run [FD01–FD10](../../40-proposals/042-inter-node-artifact-channel/f2f-disposition-probes.md#acceptance)
through the real local entry and [record the owner calls](../../40-proposals/042-inter-node-artifact-channel/f2f-disposition-probes.md#effects).
Reuse the exact registration and durable input checks in
`node:artifact-delivery/src/minimal_trace/admission.rs` where they fit.
Its binding omits the receiving participant and grant. Check current
authority before both standard and minimal replay shortcuts. Preserve
the scope and transport limits of existing profiles. Try the interrupted
admission tests with recorded pending, failed and committed owner
states before adding a ledger. A retryable AD status cannot settle an
uncertain storage write.

Verify the native record or blob identity separately from the AD
transfer ID. Compare retained bytes to the original transfer digest.
A resolver returning the whole canonical Memarium fact cannot replace
the original payload. For F2F09 try existing AD custody claim and hold
operations under their actual lifetime and size bounds. Record unmet
[P040 requirements](../../40-proposals/040-custodial-redelivery-and-tombstones.md#f2f-limits)
before extending a port. Keep quota ownership with the receiving store.

In [P040-F2F-002](../../40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#lifetime)
compare `retain_inline` and `retain_transfer` against the actual owner
commit. The AD reservation or capture time may precede acceptance.
Exercise `retained_result`, `read` and `release` separately. Report
the granted deadline and refuse an incompatible store before promising
custody. In F2F06 disallow nested reference payloads. Exercise one
private [return](../../40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return)
through the existing request and reverse delivery machinery. Verify
direction, authorized destination, live claim and exact bytes. Keep
the return isolated from generic blob, relay and deposit handlers.

Require the [verified attempt](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#attempt)
before cached replay. Route the exact reserved pair to one host
owner. Refuse a missing owner, an unknown profile or a wildcard
match. Keep offer and readback metadata outside the author bytes.
In `node:artifact-delivery/src/lib.rs`, standard `admit` can return a
final ledger entry without invoking the acceptor. Its generic identity
does not independently bind the local recipient, purpose or grant.
Verify those bindings before replay and test a cached success after
rotation. Reconcile a committed storage decision after a lost AD result
by its original attempt. Never run a second replacement to repair it.
Keep per-target recovery inside the existing retry owner. A retryable
transport error after possible emission must enter reconciliation
before another adapter send, including on automatic recovery.

For [P042-F2F-002](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#handoff)
compare the verified INAC input with what reaches AD before either
replay shortcut. Run [FI01](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#fi01)
with one explicit target. Use [FI08](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#fi08)
to distinguish an interrupted write from a lost receipt. At restart
check current authority over the original terms from the first
store open. AD's `open_custody` invokes recovery before returning
the owner. For [FI09](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#fi09)
verify the actual send path discarded the reply and trace the
worker before manual readback. A generic target success or an
unverified response field cannot establish current availability.

## Must Implement

### Host-Owned Artifact Delivery Runtime

Based on:

- `doc/project/40-proposals/042-inter-node-artifact-channel.md`
- `doc/project/60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md`
- `doc/project/60-solutions/019-middleware/019-middleware.md`

Responsibilities:

- expose one component-facing send surface;
- expose `artifact.delivery.send` as the component-facing host capability;
- keep transport connections centralized in the host;
- compile route tables from factory config, effective config, in-process
  manifests, and middleware module reports;
- return delivery ids for accepted asynchronous deliveries and expose delivery
  status lookup;
- keep pure validation, normalization, recipient resolution, target
  deduplication, and outbound authorization in a synchronous side-effect-free
  core layer;
- persist accepted submissions before transport execution;
- expose route table and conflict state to the operator.

Status:

- `mvp-implemented`: the Node workspace now has
  `artifact-delivery-core`, `artifact-delivery`, JSON schemas, schema-gate
  coverage, daemon configuration, `artifact.delivery.send`, route/status
  operator APIs, deterministic delivery ids, in-memory test ledger,
  SQLite-backed runtime ledger, the Agora publish adapter, a local INAC direct
  short-circuit adapter, inbound acceptor registry conflict detection,
  receiver-local inbound admission ledger, admission idempotency, admission
  status APIs, bounded transport retry/deadline execution through
  `bounded-work-runtime`, P055 deferred submit, P055 operation-status endpoint,
  manual recovery pass with `retry/history` and `artifact-delivery-recovery.v1`,
  daemon background recovery enabled by default, supervised channel and in-process
  `inac.push` acceptor adapters, explicit pure JSON-e Flow acceptors,
  `artifact-store:` referenced payload resolution, remote INAC WSS peer
  transport feeding the shared `POST /v1/artifact-delivery/admissions` path,
  capability-first/many recipient resolution through the daemon's Seed Directory
  capability lookup, participant/routing-subject recipient resolution through
  Seed Directory projections, Story-005 public Whisper via `agora-default`,
  fail-closed org recipient resolution through configured org custodians plus
  Seed Directory participant projections, public and capability-gated scoped
  Memarium referenced payload resolution, `agora-record:<record-id>` referenced
  payload resolution with allowlist and digest validation, mechanical
  delivery-policy enforcement including private-to-Agora rejection,
  Story-005 private/direct Whisper via `inac-direct`, a full three-daemon Story-005 AD
  observability smoke that asserts A/B are thin Agora clients publishing to
  node C rather than running a local `agora-service`, large private/direct
  payload streaming over the existing WSS peer-message session with
  `inac.stream.chunk.binary.v1` preferred and JSON/base64url chunks retained as
  compatibility fallback, Matrix mailbox store-and-forward with
  operator-visible worker metrics and bounded peer artifact cache limits,
  `inac-peer-artifact:` peer artifact resolution, Matrix mailbox room lifecycle
  repair, larger-object mailbox event chunking, and regression tests. INAC
  WSS now provides invitation, generic `inac-push@v1`,
  and `memarium-custody@v1` passport authorization before AD inbound admission.
  The baseline `memarium-blob.v1` acceptor requires explicit
  `signature.key/public`, rejects plaintext custody, and records accepted
  custody facts in the daemon-local target space selected by
  `artifact_delivery_acceptors.memarium_blob_custody`. The default target space
  remains `public`; `personal` and `community` may be allowed by local config;
  `crisis` is rejected until a separate crisis-custody contract exists.

### Outbound Authorization and Recipient Resolution

Based on:

- `doc/project/60-solutions/006-capability-binding/006-capability-binding.md`
- `doc/project/60-solutions/007-capability-advertisement/007-capability-advertisement.md`
- `doc/project/60-solutions/021-agora-authority/021-agora-authority.md`

Responsibilities:

- require explicit outbound schema declarations per component;
- normalize single-recipient envelopes into `delivery/plan`;
- resolve named route refs plus `node`, `configured-default`, and
  `agora-default` recipient selectors for the MVP;
- allow one stage to mix explicit targets, configured defaults, groups, and
  later capability resolver targets;
- deduplicate concrete targets after full resolution and before transport
  execution;
- treat selector allowlists as permissions, not fallback order;
- fail malformed or unresolved selector targets before transport execution;
- execute staged delivery plans with `all`, `any`, and `quorum` success
  policies;
- support configured fallback such as direct node first, then Agora or a
  configured group;
- authorize route refs, selector classes, concrete target node ids, fan-out
  limits, and fallback depth per component;
- keep route ids stable, carry route versions inside route definitions, and
  persist expanded normalized plans in the ledger;
- resolve capability-first/many, participant, routing-subject, org, and
  contact-lookup selectors through host-composed resolver adapters;
- deny valid-schema sends when the component lacks an outbound allow.

Status:

- `mvp-implemented`: explicit component/schema outbound allowlists, route refs,
  configured defaults, groups, `node`, `agora-default`, fan-out limits,
  fallback-depth limits, runtime stage target caps, deterministic dedupe,
  content digest validation, route-plan validation, and `all`/`any`/`quorum`
  stage evaluation are implemented in the pure core/runtime split. Capability
  (`capability-first`, `capability-many`), subject (`participant`,
  `routing-subject`), organization (`org`), and contact-lookup selectors are
  also implemented as host-composed resolver layers: the core crate owns typed
  selector DTOs and lookup traits, the runtime accepts injected lookup
  adapters, and the daemon composes those adapters from Seed Directory
  projections, configured organization custodian policy, Contact Catalog lookup,
  endpoint evidence, and local outbound allow rules. These resolver layers are
  part of the current MVP implementation, not deferred post-MVP work.

### Single-Owner Inbound Admission

Based on:

- `doc/project/60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md`
- `doc/project/60-solutions/019-middleware/019-middleware.md`

Responsibilities:

- enforce at most one authoritative acceptor per schema/content-type class;
- fail readiness on conflicting acceptors;
- return `kind-not-supported` when no acceptor is available;
- persist receiver-local admission/refusal records with deterministic
  `admission/id` and idempotent replay behavior;
- declare supervised channel and in-process acceptors in the same effective
  route-table shape;
- call supervised channel, in-process, or explicitly configured JSON-e Flow
  acceptors through the same conceptual admission contract;
- require JSON-e Flow acceptors to be bound to explicit operator-visible
  instances/templates;
- record receiver-local admission ids separately from sender-local delivery ids.

Status:

- `mvp-foundation-implemented`: the runtime has an inbound acceptor trait,
  single-owner registry conflict detection, exact and wildcard content-type
  lookup, deterministic receiver-local `admission/id` generation, a persistent
  admission/refusal ledger, idempotent replay of already-recorded admissions,
  pre-acceptor inline byte-identity checks, route snapshots that expose
  registered acceptors, read APIs for recent admissions and admission detail,
  operator UI coverage, and a daemon-owned `POST
  /v1/artifact-delivery/admissions` ingress for explicitly allowlisted
  control-plane transport adapters. Concrete
  host/component acceptor adapters remain outside the pure runtime: `ad-host`
  currently composes supervised channel middleware acceptors, in-process
  `inac.push`, `agora-record.v1`, `memarium-blob.v1`, `contact-request.v1`
  acceptors, and explicit pure JSON-e Flow acceptors, while the pure Artifact
  Delivery runtime still owns no loopback HTTP client, supervised process
  lifecycle, or middleware auth logic. The daemon supplies the concrete effect
  shims; it no longer owns the AD acceptor implementations.

### Transport Adapter Registry

Based on:

- `doc/project/60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md`
- `doc/project/60-solutions/008-agora/008-agora.md`

Responsibilities:

- register INAC as the MVP private/direct node transport;
- register Agora publish as the MVP public/federated publication adapter;
- keep Matrix mailbox support behind the same adapter boundary;
- select adapters by exact adapter scheme from resolved targets;
- pass only one dispatch target and one shared immutable artifact reference to
  each adapter, keeping fallback decisions in the runtime;
- ensure transport adapters feed inbound admission instead of owning their own
  domain-specific dispatch tables.

Status:

- `mvp-foundation-implemented`: the runtime has an exact adapter-scheme
  registry, conflict detection, route/status exposure, the production
  `agora-default` publish adapter, and an `inac-direct` adapter that uses a
  local short-circuit for local targets and authenticated WSS peer messages for
  remote direct-node targets. Remote WSS INAC push frames feed the shared
  Artifact Delivery inbound admission path. Matrix mailbox is now present as the
  first explicit store-and-forward fallback adapter and feeds the same inbound
  admission path after unsealing and revalidation. `object-store-indirect` is
  enabled for the hard-MVP path: the sender writes payload bytes into the
  daemon object store, emits a small `artifact-object-pointer.v1` through sealed
  Matrix mailbox control, keeps the fetch token in sealed metadata only, and the
  receiver fetches, verifies, rehydrates, and admits the original artifact rather
  than the pointer.

## Implemented and Optional Extensions

### Capability-Based Recipient Resolver

Based on:

- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/60-solutions/007-capability-advertisement/007-capability-advertisement.md`

Responsibilities:

- resolve `capability-first` and `capability-many` recipient selectors through
  Seed Directory and local policy;
- preserve revocation freshness and capability profile checks;
- expose candidate selection diagnostics.

Status:

- `implemented`: `artifact-delivery-core` owns the transport-neutral selector
  DTOs and `CapabilityNodeLookup` trait; the daemon composes a Seed
  Directory-backed lookup that reuses the existing capability discovery cache,
  verifies capability passports, applies local filters, and returns concrete
  node targets to Artifact Delivery. The blocking Seed Directory fetch path
  also enforces a bounded response body before deserialization.

### Subject-Based Recipient Resolver

Based on:

- `doc/project/20-memos/nym-layer-roadmap-and-revocable-anonymity.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`

Responsibilities:

- resolve public/operator `participant` selectors only when the operator chose
  explicit disclosure, typically via a published `node-operator-binding.v1`;
- resolve `routing-subject` selectors as scoped contact/delivery
  identities without requiring root participant disclosure;
- support nym reply/contact flows where a public nym-authored artifact carries
  an optional contact hint that resolves to a routing subject;
- preserve the invariant that transport still routes to `node-id`, not `nym` or
  participant identity;
- expose ordering and privacy diagnostics to the operator.

Status:

- `implemented`: `artifact-delivery-core` owns `ParticipantNodeLookup`,
  `RoutingSubjectNodeLookup`, and subject-aware recipient resolution. The daemon
  composes those lookups with the same Seed Directory query path used for
  capability discovery. Seed Directory exposes `GET /participant/{participant-id}`
  from accepted `node-operator-binding.v1` entries and
  `GET /routing-subject/{routing-subject-id}` from accepted
  `routing-subject-binding.v1` entries. Both projections sort candidates by local
  accepted/received time descending and then by `node_id` for stable results.
  Participant and routing-subject selectors accept `max/nodes`; the daemon caches
  positive subject lookup results with the same short TTL class as capability
  lookup. Public routing-subject reads return only `public-unlinked` entries.

### Organization Custodian Recipient Resolver

Based on:

- `doc/project/40-proposals/017-organization-subjects-and-org-did-key.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`

Responsibilities:

- resolve `org` recipient selectors through explicit host policy, not through a
  public global `org -> node` directory;
- map an organization id to configured participant custodians under local
  operator policy;
- reuse Seed Directory participant projections to turn those custodians into
  reachable node candidates;
- fail closed when the organization has no configured custodians, the custodian
  list is empty, or no custodian node has usable endpoint evidence;
- keep organization policy/evidence metadata in the resolved target so the
  ledger can explain why that node was selected.

Status:

- `implemented`: `artifact-delivery-core` owns `OrgNodeLookup`,
  `ResolvedOrgNode`, `RecipientSelector::Org`, selector-class authorization,
  validation, target conversion, and unit coverage for org provenance. The
  daemon composes `OrgNodeLookup` from `organization_custodians`, Seed Directory
  participant candidate lookup, and endpoint certificate evidence. The resolver
  skips custodian candidates without usable endpoint evidence and returns
  concrete AD targets with `org/id`, policy ref, evidence digest, route kind,
  endpoint URL, and certificate pin metadata.

### Matrix Mailbox Transport Adapter

Based on:

- `doc/project/60-solutions/008-agora/008-agora.md`
- `doc/project/60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md`

Responsibilities:

- use deterministic node-mailbox room aliases for asynchronous artifact control
  messages;
- treat Matrix as transport only, never as trust source;
- act as the first store-and-forward fallback transport for private delivery;
- require the same envelope/INAC authorization/passport proof that WSS would
  require; receiving a Matrix event is never authority by itself;
- seal plaintext/JSON payloads by default into an `artifact-mailbox-sealed.v1`
  transport envelope encrypted to the recipient key before posting to Matrix;
- split sealed mailbox payloads into `artifact-mailbox-chunk.v1` events when a
  single Matrix event would exceed the configured event byte limit;
- keep the current implementation fail-closed by always sealing the
  `inac-control.v1` frame before posting to Matrix. A future already-encrypted
  opaque-custody bypass would require an explicit route policy and a separate
  review;
- unseal on the receiver, then revalidate the original artifact descriptor
  (`size/bytes`, `sha256:*`, schema, content type) before normal AD/INAC
  admission;
- feed the same Artifact Delivery inbound admission path used by INAC WSS.
- maintain deterministic recipient mailbox room lifecycle through idempotent
  room ensure and send-time repair.

Status:

- `implemented`: Matrix mailbox is disabled by default and explicit-route only.
  It seals plaintext/JSON payloads as `artifact-mailbox-sealed.v1`, chunks
  oversized sealed payloads as `artifact-mailbox-chunk.v1`, validates chunks
  before unseal/admission, maintains deterministic room ensure/repair, and
  exposes room/chunk/worker counters through AD status/UI.

#### Mailbox v2 security design decision {#mailbox-v2-design-decision}

Status: `accepted design for the isolated v2 profile` (2026-12-02).
P104-018 owns this decision; P104-005 owns runtime qualification. This
decision neither enables a production route nor certifies physical erasure.
The [December 18 decision](#mailbox-isolated-custody) selects the
signing and custody profile used for isolated qualification.

**Context and alternatives.** P104 §6.1 requires sender authentication and
protection of stored ciphertext after later recipient compromise. The
deterministic P059 role key and the v1 node-static key remain recoverable
from retained material, so neither can establish recipient forward secrecy.
The selected design uses a fresh random X-Wing key for each signed epoch.
Software custody is an available best-effort backend. A deadline-backed
backend is a separate qualification target, not an assumed property of the
software implementation.

**Decision.** The recipient publishes a purpose-bound agreement binding and
the signed epoch record described below. The first profile fixes the E, W,
T, R and prepublication bounds in the [time profile](#mailbox-v2-time-profile).
The [wire profile](#mailbox-v2-wire-profile) signs the exact directed header
and complete INAC-frame digest with the online composite node identity key,
then encrypts the proof and frame to the selected epoch key. The proof is
transferable: an authorized recipient can disclose it to a third party.
This profile does **not** promise sender deniability. A Matrix account,
room or event author supplies transport context, never Orbiplex sender
authority. Isolated enrollment supplies the sender-to-signer binding only
under its own root; production identity and succession remain P104-013 work.

The same AD reader handles a direct event and a bounded reassembled event.
It checks the admitted route, exact signed epoch and recipient, committed
time and custody fences, AEAD and sender proof before INAC. INAC alone
authorizes the domain effect; only its acceptance permits a peer artifact
cache write. A transport retry retains exact prepared bytes. A new sealing
attempt after a signed `recipient-key-retired` refusal is bounded by the
original work deadline and the
[admission history and retry rule](#mailbox-retirement-and-bounded-retry).
An unknown INAC effect cannot authorize another attempt.

**Guarantee and consequences.** The application stops opening at the
retirement fence even if key material survives. A later compromise stops
exposing a stored envelope only after the last usable epoch secret or
wrapping authority and every recoverable copy are gone. The `E + W + T`
application window is a cryptographic exposure bound only for a backend
that proves deadline-backed destruction during shutdown and across backup
and restore. The current software backend has no such bound; report its
observed deletion time and copy boundary as best effort. A production route
without an independently supported homeserver delivery minimum or bounded
clock must refuse live use. The [epoch model](#mailbox-epoch-model) proves
conditional ordering properties under these stated assumptions, while installed
two-daemon and carrier probes remain diagnostic evidence. The operational
clock, backend destruction, remaining refusal matrix and fresh isolated
campaign are gates of P104-005.

#### Mailbox v2 carrier baseline {#mailbox-v2-carrier-baseline}

The P104-018 design probe on 2026-12-01 read Synapse 1.162.0 from the
[pinned fixture](node:tools/matrix-fixture/synapse/profile.json) at upstream
revision `63dc0cbfe514f60743212566374ffeb5e9e295c2`. Its full canonical
PDU limit is 65,536 bytes. The current AD default of 262,144 bytes is a
limit on serialized event `content`. The v2 size budget must allow for
Matrix event metadata around that content. P104-005 measures the complete
signed PDUs for both event shapes with the same homeserver profile.

The pinned image's parser reported that event retention is disabled in
the configuration generated by the stock launcher. That configuration
supplies neither a default minimum nor a default maximum event lifetime.
An explicit control enabled a one-hour maximum and a 30-second purge
interval, which the same parser reported. AD's seven-day local retention
setting governs local and carrier-envelope handling.

A live diagnostic then used two disposable instances of the pinned image.
A second Matrix account read one synthetic single event and two synthetic
fragment events through both the event and timeline endpoints. A control
with a 20-second default maximum and a two-second purge interval stopped
serving all three and removed their rows from `event_json`. A later
timeline event remained readable. The stock configuration still served and
stored all three at the end of the observation. The stock instance's
verified signed PDUs measured 44,384 bytes for the single event and 33,493
bytes for each fragment. The probe used synthetic content on the legacy
Matrix mailbox v1 event type. P104-005 still owns exact v2 limits,
decryption, reassembly and INAC admission on that carrier.

The mailbox design uses an independent sender retry horizon and the
recipient's authenticated epoch schedule. Admission must check the
remaining sender horizon against the declared epoch duration, grace window
and one refusal-and-reseal cycle. Evidence of carrier availability is
specific to the deployed route. An event stored by Matrix can outlive the
key the recipient uses to open it. The homeserver's configuration supplies
no proof of destruction of that key or of copies of the event.

The scoped parser result is held in the local acceptance workspace at
`fed-crypto/p104-mailbox-m3-preflight/effective-synapse-retention.json`
(SHA-256 `b86d48d6acdf4e51be2672dfa93940138429986226c968e84bb3c4cbba8f41f4`).
The local diagnostic reports are relative to
`fed-crypto/p104-mailbox-m3-live-carrier/` in the acceptance workspace.
Both used identical carrier inputs across the intervening Lean-only commit.

| Report | SHA-256 | Timeline cut observed | Purge and subsequent GET refusal observed |
| --- | --- | ---: | ---: |
| `diagnostic-03/live-carrier.json` | `92c697114524e89f2b3601f68590201d69f24a0eacaccb67ea919c8b3dbcabc6` | 20.405 s | 21.340 s |
| `diagnostic-04/live-carrier.json` | `b02778d3014e53aec7e98b3705a4850a9a6d5ca83971046f8847207716594b9c` | 20.030 s | 22.205 s |

These are times of observation. Sequential reads made directly across the
expiry boundary can observe different outcomes for adjacent events. The
final point-read result comes from a distinct read after the purge check.
[Synapse retention documentation](https://element-hq.github.io/synapse/latest/message_retention_policies)

#### Two-hour stock Matrix carrier readback {#mailbox-v2-stock-carrier-readback}

On 2026-12-04 a fresh stock Synapse 1.162.0 fixture with PostgreSQL 16.13
reposted one direct mailbox v2 event and four fragments from the retained
isolated two-daemon run. The new homeserver assigned and signed its own
Matrix events in one non-federating v10 room with stock retention disabled.
A separate Matrix account read the same five IDs and exact bodies through
point GET and room history at all three checkpoints. Synapse alone restarted
on the same PostgreSQL instance and volume. The post-restart readback
completed 3,606.425 monotonic seconds after the last PUT acknowledgement.

The first final point read completed at 7,200.019 seconds and the final
history read at 7,200.047 seconds relative to that acknowledgement. The
complete canonical PDUs ranged from 10,185 to 16,629 bytes. The initial
and final exports passed content-hash and homeserver-signature checks,
and their signed projections and homeserver verification keys matched.
The fixture shut down and removed its own Compose resources.

The six-member private collection in the acceptance archive passed 6/6
checksum readback at
`fed-crypto/p104-m4-carrier-minimum-run-d0fe5d6a25ba/scoped-evidence/manifest.sha256`
(SHA-256 `88f13587599f8082fac465149b6024d826c879481a0882af64c3050090a28988`).
It preserves the checksummed observations, both signed exports and source
pins. This observed carrier lower bound covers the minimum pilot `E + W`
in the sampled room. The default window has a separate observation below.
Operational NTS and a retention commitment for a named deployed route
remain open under P104-005.

#### Stock carrier default window {#mailbox-v2-stock-default-window}

On 2026-12-15 UTC the [P104-005 observer](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-stock-default-window)
started a separate stock Synapse 1.162.0 run with one direct event
and four chunks. Point GET, paginated history and signed PDU replay
passed initially. The observer counts from the last PUT acknowledgement
to the start of the final read. It requires a Synapse restart after
86,400 monotonic seconds with the same PostgreSQL process and volume.
The restart began after 86,400.126 seconds. On 2026-12-17 UTC the final
read started after 172,800.101 seconds. All three observations returned
all five events with exact contents by both paths. The two signed
exports verified with the preflight keys. The [readback](node:docs/evidence/federation-cryptography/2026-12-15-stock-window.md)
covers the default `E + W` in this room. Availability between samples,
deployed retention, operational NTS and key erasure require separate
evidence.

#### Mailbox v2 time profile {#mailbox-v2-time-profile}

The accepted first S023 design profile uses the following integer seconds and
half-open UTC intervals. These bounds are inputs for the isolated pilot.
The live carrier probe above supplies neither a multiday availability
guarantee nor a measurement of secret destruction.

| Term | Proposed bound | Owner |
| --- | --- | --- |
| Epoch duration `E` | 3,600–86,400, default 86,400 | Recipient declares a value within the federation's bounds. |
| Receive grace `W` | 3,600–86,400, default 86,400 | Recipient declares a value within the federation's bounds. |
| Clock uncertainty `T` | 300 | Common maximum for an independently established clock interval. |
| Refusal and reseal allowance `R` | 3,600 | Sender reserves up to `T` for the latest key retirement and at least 3,300 seconds for one refusal and reseal cycle. |
| Prepublication lead | At least `T` | Recipient schedules successor publication before the authenticated boundary. |
| Remaining sender horizon | At least `E + W + R`, 176,400 at the defaults | AD checks the effective deadline from delivery, recovery and policy at submission. |

- A [signed epoch record](#signed-mailbox-epoch-record) binds the
  expected recipient, purpose `ad-mailbox`, exact signed binding digest,
  generation, epoch start and end and `W`. Adjacent epochs share a
  boundary. The recipient gives the
  associated agreement binding the same start and a hard `not-after` at
  the epoch end plus `2T`. This covers the latest possible selection
  under the bounded clock without extending the receive grace. A known
  effective revocation always prevents selecting the revoked key. A
  future-effective successor alone leaves the current selection unchanged.
- AD receives a local clock sample `x` with independently established
  uncertainty at most `T`. The start and end of sender selection use the
  same conservative time `x - T` clamped at zero. At that time the former
  interval ends and the latter begins. Before a new send AD commits the
  greatest known effective generation. Restart and clock rollback cannot
  reopen a previous write selection. AD computes remaining submission
  time against `x + T` and rechecks authorization and the work deadline
  before each effect. An absent clock bound, inconsistent timeline or
  missing durable state refuses live use.
- The receiver also requires `x - T` to have reached the epoch start
  before opening. It uses reported time `x` for the exclusive
  receive deadline `end + W`. If an event arrives during start uncertainty,
  the receiver may keep the bounded ciphertext pending until it can open
  it. At or after retirement the authenticated device-local fence commits
  before the worker can reach KEM or INAC. Losing the fence on restore is a
  refusal. With bounded clocks the old key can still be selected for
  up to `2T` after the signed transition. The earliest receive cutoff is
  `end + W - T`. The lower bound on `W` leaves at least 45 minutes
  between the last possible permitted send to the old key and the
  earliest receive cutoff, conditional on route and receiver availability.
- For a usable route, the deployed homeserver policy and operational
  evidence must support client-visible delivery through the declared
  epoch and grace. A known earlier cutoff rules the route out. A declared
  maximum is an upper bound. Missing retention settings supply no minimum.
  Retrying after the key retires requires a fresh authenticated refusal,
  current recipient state and time remaining in the original AD work.
  Neither this retry nor a repair of the Matrix room extends its deadline.
- The maximum application open window is `E + W + T` from the nominal
  epoch start, 48 hours and five minutes at the defaults. This becomes a
  cryptographic exposure bound only for a backend that independently
  meets the erasure deadline, including offline time and all recoverable
  copies. Record the observed destruction time for best-effort backends.
  Isolation may use smaller times through an explicitly admitted test
  profile. Production refuses that profile.

The original AD work lifetime and a single invocation have separate
deadlines. AD stores the absolute work expiry with the first submission
and returns that expiry in the P055 handle. A requested lifetime beyond
the ordinary 15-minute limit needs a durable ledger and an explicit
timing policy for every resolved target. The most restrictive target
limits the retained lifetime. A recovery-call limit only shortens the
invocation. If an emission budget applies, its retained expiry can
shorten the authority to emit. The S023 sender still checks the remaining
work against `E + W + R` before first preparation.

The sender's local SQLite floor belongs to the adopted directed route,
account, device and room. Missing state refuses. A bounded observation
moves the clock floor forward even when there is no eligible epoch.
The same generation must match the exact retained signed reference.
A higher generation must have a verified continuation from that
reference. An effective revocation of the selected epoch remains in
the floor across restart. The sender consumes verified inputs from
the scope owner. Matrix history carries no write authority. Prepared
attempt storage and live daemon use remain P104-005 work.

The AD timing check takes one independently bounded observation and an
absolute work deadline. The common interval stays in effect even if the
established error is smaller than `T`. The receiver accepts a saved fence
only for the exact signed epoch and agreement pair. Its decision proposes
an advance or a retirement of that fence. The custody owner serializes
and commits the decision before key access or erasure.

#### Bounded time on Linux {#mailbox-v2-bounded-linux-clock}

The Linux adapter consumes a short-lived root-owned observation from a
separate chrony observer. The operator admits an NTS source with an
independently established UTC error budget. The observer requires chrony's
`authdata -a` to report exactly the admitted numeric source in NTS mode with
usable cookies and no NTS negative acknowledgement (NAK). The authenticated
`ntpdata` measurement must report the same remote address. The observer also
checks the selected address, synchronization status, reference age and local
clock continuity. The bound includes the source's UTC error budget, chrony's root
distance and offset, and the time spent capturing them. Source authentication
and correct upstream time remain
separate requirements. [Chrony tracking](https://chrony-project.org/doc/4.7/chronyc.html)

The node needs read access to the observation. It checks the kernel boot
identity, ownership, age and the realtime reading against the Linux
suspend-aware boot clock. It charges the short observation age and
measured discrepancy to the error budget. A sample older than five
seconds, an observed discontinuity or an error above the common bound
refuses live use. The observer and daemon share a host and time namespace.
The local observation conveys neither portable authority nor a reason to
trust a peer timestamp. Deployment and acceptance procedures belong to
the [Node observer](node:tools/mailbox-clock/README.md).

#### Local receive fence {#mailbox-v2-local-receive-fence}

A device's custody owner prepares the fence while staging a fresh X-Wing
key before publishing the matching epoch. The local index separates
federation, recipient and generation. The authenticated record binds the
exact signed epoch and agreement digests. A second signed value in the
same slot cannot reuse the first value's fence. The state carries the
highest committed clock observation and terminal retirement. Its local
authentication key and the epoch secret have separate lifecycles.

The AD receiver holds one exclusive device-local lease through atomic
fence replacement, directory synchronization and local key use. It
checks a new time sample after the write. A clock regression, missing
bound or expired receive interval at that point prevents opening. On
restart a pending authenticated successor can advance the saved state
while preserving its time and retirement. A committed retirement allows
resuming erasure when the time service is unavailable. Initial staging
requires fresh local key material. The receive path requires an existing
fence and withholds authority when a portable restore omits it.

This store assumes a device directory that cooperating owners do not roll
back outside the application. Device-local archive exclusion applies to
portable profile cuts. Full-device rollback and physical erasure require
separate backend evidence. Qualification of the deployed clock source,
key backend and physical erasure remains part of M3.

#### Signed mailbox epoch record {#signed-mailbox-epoch-record}

The recipient publishes an [epoch record](../../../schemas/artifact-mailbox-epoch.v1.schema.json)
alongside the matching `key-agreement-binding.v1`. The P104 subject is
`node:did:obx` for the expected composite signer, and the binding purpose
is `ad-mailbox`. The binding authorizes a fresh X-Wing descriptor under
that single purpose. The epoch record adds the S023 route's `federation/id`
and `recipient/node-id`, the generation, `key/id`, `binding/sha256`,
`epoch/start`, `epoch/end` and `receive-grace/seconds`. The recipient
authority comes from the independently established route. In isolation,
the route can name a legacy address enrolled to the composite signer.

The epoch record is at most 12 KiB, and the binding is at most 16 KiB.
Both complete records use exact UTF-8 JCS, including their proofs.
`binding/sha256` addresses those complete binding bytes. Under the
`ad-mailbox-epoch.v1` domain, the recipient signs JCS of the epoch
record with only `proof` removed. Both records use
`mldsa87+ed448@v1` with the expected signing CID under P104 §7.2.
The epoch verifier uses the same canonical record and descriptor readers
as the agreement verifier. Its result exposes the agreement key and the
exact pair of signed digests carried by a retirement reference.

Both epoch times are whole UTC seconds on or after the Unix epoch.
`epoch/start` equals binding `not-before`. Binding `not-after` equals
`epoch/end + 2T`. Apply the federation's narrower bounds for duration
and receive grace when configured. An immediate successor uses fresh
ML-KEM and X25519 public components, identifies the previous key in
`supersedes`, increments generation by one, and begins at the precise
previous epoch end. The history owner
retains exact published bytes across retries and applies P104 §7.7
conflict, freshness and revocation rules before selection. The immutable
epoch pair supplies parameters for that decision.

Node `3e54db34c` checked the [reader](node:ad-host/src/matrix_mailbox_epoch.rs)
using the admitted route and independently altered signed inputs. The
five scoped cases passed twice. They cover exact bytes, scope and domain,
window limits, successor linkage and the rejection of a repeated ML-KEM
or X25519 component even with a different CID. In the same workstream,
420 library tests and both existing wire vectors passed. Three optional
library tests stayed ignored. Lean reran 22 epoch and 25 retry traces
under the existing model assumptions. The runtime clock and worker
checks remain separate from this record evidence.

#### Mailbox v2 wire profile {#mailbox-v2-wire-profile}

This profile specifies `S`, the exact bytes both event shapes carry. All
binary fields use RFC 4648 base64url without padding. A reader checks
decoded length and requires re-encoding to match. For `sha256:` references,
append the canonical encoding of the 32 digest bytes. Every named JSON
object below is closed. Their canonical serialization is UTF-8 JCS
(`orbiplex-canonical-json-jcs-v1`, RFC 8785). The standardized values
contain only ASCII. The original INAC frame is an opaque byte string
until admitted by INAC. [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785.html)

| Header `H` member | Value |
| --- | --- |
| `suite` | `x25519-mlkem768+a256gcm@v1` |
| `sender/node-id` | Node address in the selected federation and route profile. |
| `recipient/node-id` | Node address established by the admitted route. |
| `recipient/key/id` | The exact `orbiplex:key:u…` of the selected `ad-mailbox` epoch key. |
| `transfer/id` | Stable logical transfer identifier, fixed before sealing. |
| `kem/ciphertext` | The 1,120-byte draft-11 X-Wing ciphertext. |
| `nonce/base64url` | Twelve fresh random bytes per cryptographic attempt. |

Use the same node-id parsing as Orbiplex node identity. In the isolated
profile a root-authorized private enrollment binds a legacy address to
its expected composite signer and route scope before use. The enrollment
must match the isolated root and profile. A production profile rejects
such enrollments even after import or restore. Production composite
addresses and their continuity use the authority from P104-013. Claimed
addresses only select among independently authorized node bindings.
Matrix room membership, the Matrix event author and a public signature
descriptor supplied by a peer confer no Orbiplex identity or authority.

The producer forms `transfer/id` as `matrix-mailbox-transfer:` followed
by the base64url SHA-256 of
`JCS(["orbiplex/ad/mailbox/transfer/v2", deliveryId, stageId, recipientNodeId, artifactDigest])`.
AD supplies all four values from the admitted work item. The artifact digest
uses its existing descriptor representation. The same transfer retains
its original exact INAC bytes and idempotency key on retry.

Let `F` be the active federation ID from the independently established
route. It is an input to the byte profile at both endpoints. It is absent
from the carrier header. The closed P104 §3.2 context has exactly six
members. Use `suite` from the admitted profile, `domain` equal to
`orbiplex/ad/mailbox/envelope/v2`, `federation/id` equal to `F`,
`sender/node-id` equal to the route-authorized sender,
`recipient/node-id` equal to the local recipient on open, and
`recipient/key/id` equal to the verified local epoch binding on open.
Compare the header's claims with those values before KEM. A declared key
ID only selects a match among authorized local epochs. HKDF uses the §3.2 empty salt and the X-Wing
shared secret.

Both composite signing components use the same preimage and the same
P104 §7.2 context. The domain is `ad-mailbox-envelope.v2`, reserved to
the typed mailbox signing operation. The daemon supplies its authorized
node identity and the signer's expected descriptor CID. The message and
envelope inputs are as follows.

```text
frameDigest = "sha256:" || base64url(SHA256(exactInacFrame))
M = JCS({"federation/id": F, "frame/sha256": frameDigest, "header": H})
proof = P104-7.2 composite record for M, suite "mldsa87+ed448@v1"
B = JCS({"schema":"artifact-mailbox-body.v2",
         "frame/base64url":base64url(exactInacFrame), "proof":proof})
C = AES-256-GCM(aeadKey, decode(H["nonce/base64url"]), JCS(H), B)
S = JCS({"schema":"artifact-mailbox-sealed-payload.v2",
         "header":H, "ciphertext/base64url":base64url(C)})
attemptRef = "sha256:" || base64url(SHA256(S))
```

Here `C` consists of ciphertext followed immediately by the 16-byte tag.
The proof carries `suite`, `key/id`, `mldsa87` and `ed448`. The two
component signatures are 4,627 and 114 bytes. The proof and frame digest
remain out of the public header. Each fresh attempt needs a new X-Wing
encapsulation and nonce. A transport retry of the same attempt reuses
`S` exactly. Authenticated resealing to a new epoch changes `S` and
`attemptRef` while keeping the transfer and INAC idempotency key fixed.

The Matrix event type is `org.orbiplex.artifact-delivery.mailbox.v2`.
Both event shapes carry `schema`, `source/adapter` equal to
`daemon.matrix-mailbox`, `control/schema` equal to `inac-control.v1`,
`payload/security` equal to `sealed` and both node addresses. The direct
shape uses `artifact-mailbox-sealed.v2` and adds only `sealed/payload`,
a JSON string whose contents are the ASCII bytes of `S`. Matrix's
serialization of that string leaves those bytes recoverable. The
fragment shape uses `artifact-mailbox-chunk.v2` and adds only the
following members.

| Fragment member | Value |
| --- | --- |
| `transfer/id` | Logical transfer from `H`. |
| `sealed/sha256` | `attemptRef` of the full `S`. |
| `sealed/size-bytes` | Length of the full `S` in bytes. |
| `chunk/index`, `chunk/count` | Zero-based index and positive count as safe JSON integers. |
| `chunk/sha256` | SHA-256 reference of this decoded fragment. |
| `sealed/bytes` | Encoded nonempty slice of `S`. |
| `expires/at` | RFC 3339 sender expiry hint. It can only shorten the local buffering deadline. |

The storage key scopes fragments by the admitted route, sender, local
recipient, logical transfer and attempt reference. The buffer commits
fragment and manifest facts in one device-local transaction. An exact
retry can recover the same completed bytes until expiry. Conflicting
bytes or manifest values are refused. Before storing a fragment, the
receiver enforces a local byte budget, declared fragment slots and
concurrent-transfer budget. The sender expiry hint must fall after the
upper bound of the current time sample and within the local retention
horizon. An exact replay cannot renew the reservation. Completion
requires all indices, the exact declared length and the full digest.
The buffer checks its persisted clock before treating a sender-supplied
deadline as a terminal refusal. A clock regression remains pending for a
fresh sample; an elapsed deadline or one beyond local retention is terminal.
The buffer records transport observations. INAC owns idempotency for
effects.

The producer checks the complete serialized event content against the
smaller of the route's event body budget and its PDU content allowance.
The Matrix transaction identifier binds the attempt, the direct event
or fragment position, and the digest of the canonical event content.
The transport owner must persist the resulting events and identifiers
for exact retry. Complete signed PDU measurement remains the P104-005
transport qualification. [Matrix size limits](
https://spec.matrix.org/v1.16/client-server-api/#size-limits)

Both paths give the same immutable `S` to one reader. AD checks the outer
shape, agreement of addresses and, for fragments, the inner transfer ID.
Validate the raw event content and `S` without losing duplicate names.
Require `S` to equal the canonical serialization of its validated value.
The receiver uses admissible epoch state for the KEM handle, checks AEAD,
validates the closed, canonical `B`, recomputes `M` from the exact frame,
and verifies both signature components with the independently authorized
sender descriptor. A signing CID in the proof selects an independently
authorized key. The v2 mailbox accepts an INAC push with explicit
authorization and an idempotency key. It checks the closed INAC frame
schema, verifies inline byte identity and rechecks the route window
before calling the bridge with the verified sender. INAC verifies the
passport and decides admission. Only an ingested push may populate the
peer artifact cache. A retired epoch carries no sender proof on its own.
A Matrix event alone cannot trigger a signed retirement response or
authorize a retry.

The separate legacy Matrix event type and v1 reader follow the dated
cutover policy. A failure in a v2 path cannot fall back to v1.

The [legacy transition decision](node:ad-host/src/matrix_mailbox/legacy_transition.rs)
uses the upper bound of the admitted S023 clock. The route owner must
commit the exact prior and next fence before a legacy-dependent effect.
The [local store](node:ad-host/src/matrix_mailbox/legacy_transition/store.rs)
serializes the update and authenticates the route, cutoffs and publication
policy with a dedicated device-local key. Restore excludes that key and
record when the route adopts the store. A later emit, room repair or
admission needs a fresh decision. Unknown or confirmed legacy attempts
permit only observation. Ordinary v2 keeps its own gate.

AD's dated outbound composition reopens the fence for the exact
homeserver, Matrix account, room, event type and both peers. It checks
before sealing and before each carrier write. The carrier uses the
adopted room ID. Publication is an irreversible external effect. A
carrier error or an interrupted partially sent transfer withholds
another attempt from the adapter and calls for observation of the
original. The process-loss contract keeps the original admission
profile in AD and the ordered exact PUT batch with the dated sender.
Preparation is transactional-withheld and a durable reservation marks
the batch as possibly emitted before the first irreversible-external
PUT. An acknowledgement or complete no-effect proof covers the same
work, route and ordered batch. The observation path can settle
confirmed work. Missing proof or an older unclassified admission
leaves new publication withheld. Using an empty local journal as proof
requires AD to bind the exact enrolled journal to the original work.
Re-enrolling the same route creates new custody and cannot confer
absence for earlier work. A v1 admission without a recorded enrollment
can still settle by positive observation. The AD admission guard keeps
original transport provenance and checks the replacement before debit. The dated v2 adapter also withholds older
unclassified jobs. The dated v1 sender now freezes the exact PUT batch
in its device-local journal under an authenticated index. One committed
reservation authorizes the attempt. The original complete acknowledgement
can settle that work after reopen. An unresolved batch stays pending.
The observation port matches exact decoded content and transaction IDs
through the authenticated Matrix device and concrete room, under bounded
read limits. Only complete corroboration settles the batch. The dated v2
adapter can invoke the retained v1 observer without invoking either
send path. A two-daemon diagnostic on stock Synapse verified the exact
six acknowledged v1 PUT bodies and transaction echoes in both room-history
formats, legacy backlog after write closure, and refusal after read closure.
Two further installed trials killed the sender while it awaited the
original PUT result. After v2 startup a committed PUT settled by exact
observation and its original artifact was admitted by the v1 tail. A
PUT withheld before reaching the homeserver stayed pending across two
observations. That work created zero replacement events and receiver
effects, while independently admitted v2 work succeeded.

For direct work with the original enrollment, the sender durably
closes the old write fence before reading authenticated absence under
the journal's writer lock. Each legacy reserver checks that fence
inside its write transaction. AD then applies its ordinary remaining
budget and deadline and v2 applies current authority and horizon.
Dated v1 and v2 use the same maximum for explicitly requested work
lifetimes. Existing earlier deadlines remain authoritative. The
indirect object-store route cannot infer absence of its outer PUT
from the Matrix journal. An installed stock-Synapse trial continued
one ordinary deferred v1 admission on v2 with the same identity,
enrollment binding and expiry. The exact artifact and its single
signed v2 event survived another restart.

A successful legacy reservation now yields one permit for the initial
carrier invocation. The same executor can instead commit the exact
before-PUT stop against the reserved batch when a local gate refuses.
The original journal can prove this state after reopen and before new
v2 preparation. An invoked PUT, lost permit or incomplete commit leaves
recovery at observation. The [installed release retake](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-mailbox-installed-before-first-put)
checked continuation of the original admission after a stop, conservative
recovery after an unobserved invocation, and exact settlement after a
committed invocation lost its response. The operational time gate and
independent no-effect evidence after invocation remain open.
The [dated sender traces](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-legacy-sender-recovery)
exercise the journal and adapter with a simulated carrier. A partial
observation or a failed commit of the complete receipt leaves the attempt
pending. A later complete observation can settle the original batch once
its receipt is durable. In two [installed trials](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-legacy-prefix)
the receiver retained the first of five fragments after cutover.
The original job remained pending as an independent v2 job completed.

AD's dated inbound composition subscribes to the admitted room and
legacy event type. It checks the fence before retaining each fragment,
before opening the envelope and before calling INAC. Peer caching
still requires INAC acceptance. The current carrier subscription
supplies no independent pre-cutoff publication proof. A route that
requires it refuses reception.

The daemon's isolated profile requires explicit device-local enrollment
and the active signed roster for both peer directions. It authenticates
the Matrix account and device before starting either carrier. Startup
observes both fences even without incoming events. Selecting v2 requires
committed v1 write closure. Both event types require the dated selector
when enrolled legacy custody is present. Ordinary v2 on a profile
without legacy custody uses its own admission. The v1 receive tail has
its own subscription and chunk storage. The archive excludes the legacy pin, key, fences and
partial fragments. The 2026-12-10 installed diagnostic on two Linux
daemons and stock Synapse 1.162.0 crossed both cutoffs under the
fixture clock. The read-only tail recovered a direct and a fragmented
v1 envelope through INAC with exact peer-cache readback. A v2 delivery
also succeeded during the tail window. A late v1 send created no
events. Replaying the original direct event content after the read
cutoff and restart created no INAC or peer-cache entries. The
[P104 evidence](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-mailbox-legacy-transition-model)
indexes the eight signed PDUs. Durable reconciliation across process
loss, the supported carrier delivery minimum and the operational NTS
and runtime qualification gates remain open.

##### Durable mailbox reception {#durable-mailbox-reception}

The device-local inbox binds an independently selected homeserver and
account/device scope to an adopted concrete mailbox room. It retains
bounded carrier content and exact Matrix event identifiers, without any
credential, together with the account checkpoint. A sync transaction
compares the cursor used to request the response, retains pending
events, records any limited-timeline gap and advances the cursor
atomically. History backfill uses the mailbox event type. A history
page commits the corresponding gap revision and retained events in
one transaction. A missing predecessor or unusable history token
leaves an explicit blocked gap.

Count, byte and gap limits apply before the checkpoint advances. The
deployed account receiver must choose limits that admit a whole bounded
source response once the inbox is drained. An exact pending event
deduplicates across sync and history. Different carrier content for the
same pending event is a conflict. The worker reads retained ciphertext
without acknowledging it. Only a terminal observation permits removing
the exact pending row. Pending work survives a restart and an old row
acknowledgement cannot remove a new observation. This transaction
owns transport coverage. INAC and the mailbox effect owner supply the
durable decision for an effect whose response was lost.

The isolated daemon opts in with the exact v2 event type and requires
the verified non-default root, the private signer roster and exclusive
profile runtime ownership. Before polling Matrix, it reads the
device-local `receive.local.v1.json` in the mailbox epoch custody
directory. The closed record `artifact-mailbox-receive.local.v1` pins
the federation, directed peer and recipient, homeserver URL, Matrix
account, device and concrete room. It carries one to four adjacent
pairs of exact signed epoch and agreement bytes encoded as UTF-8
strings. The launcher checks them against the roster, a bounded Linux
clock and the corresponding retained key or retirement fence. Each
fixture has its own private wrapping and fence roots. The epoch custody
directory, transport inbox and fragment store stay outside portable
archives. An ordinary profile fails preflight for the v2 event type.

The configured token must identify the pinned account and device before
the worker starts sync. The inbox binds its checkpoint to the pinned
source and route. The worker removes an exact event after fragment
persistence, permanent refusal or a correlated durable outcome with
available cache material where required. It scans past unresolved rows
and keeps them across restart. A temporary fragment-quota refusal
preserves the pending row. A lost INAC result needs reconciliation
before another push. The worker checks due retirements even while the
queue is idle. The isolated receive pin supplies a bounded fixture
epoch list. Live revocation selection, signed retirement replies and
two-node qualification remain separate P104-005 checkpoints.

[The byte vector](../../../schemas/golden/p104-matrix-mailbox-wire.v2.json)
uses public test inputs and records the exact ciphertext, attempt
reference and intermediate byte digests. The [generator](
node:tools/acceptance/fed-crypto/generate-matrix-mailbox-vector.py) uses
OpenSSL 3.6.4 and Node.js 26.8.2. The independent Rust reader at Node
`7c6f9ff16` recovered the original frame and checked the composite proof,
the exact transfer ID and the AAD. Keeping the same KEM secret and
ciphertext while changing the expected recipient, agreement key or
federation prevented AEAD open. A frame re-encoding and a changed signing
domain invalidated the proof. Rust 1.88 passed 58 ordinary crypto tests.

The AD host uses one codec for the complete `S`. Before signing the first
attempt it checks the authorized route's time window, the remaining work
horizon and the exact encoded size. The reader matches sender address,
recipient address, epoch key and any outer fragment transfer before
requesting local custody. It checks the route's window again around the
durable receive decision. After AEAD and both signature checks, the
result carries the authorized sender, the exact frame, transfer ID and
reference to the exact attempt. The retirement outcome supplies no
sender proof. The component tests exercise the independent vector and a
fresh roundtrip through software key custody. The carrier component
(Node `7e0ea6900`, 2026-12-01) opens fresh sealed attempts from both Matrix
content shapes through the shared reader and software custody. It checks
the direct-content boundary, exact retry, adversarial manifest changes,
independent attempts with a common transfer, expiry and durable assembly
across database reopen. The scoped evidence is
`fed-crypto/p104-mailbox-m4-carrier/carrier-component-manifest.json` in the
acceptance workspace (SHA-256 `8a407936752dd895a0ca0caee51f2cfa3eadc833a9192f6d5b00f14c02e9f98d`).
Daemon transport wiring, INAC effects and full signed PDU measurement
remain P104-005 work.

Two existing optional peer tests were outside this run.

An independent account on the pinned Synapse recovered the vector's
11,684 bytes from the direct event and two fragments published in reverse
order. The complete signed PDUs were 12,772 bytes for the direct event
and 9,153 for each fragment. Two fresh carrier runs agreed.
The scoped result is `fed-crypto/p104-mailbox-m3-wire/carrier/vector-carrier.json`
in the acceptance workspace, SHA-256
`d65a0db924fde41ecb04adb628bcfe53ed54da3b508f8fa3792e0770b8fef401`.
The carrier trial used the Matrix API directly. Daemon enrollment,
durable account reception, signed retirement responses and the INAC
boundary still need their two-node runtime checks.

A 2026-12-01 compiler audit matched six macOS timing, receive-fence,
bounded-clock, software custody, envelope and carrier logs to artifacts
compiled by Homebrew rustc 1.98. Cargo was version 1.88 in those runs.
The original manifests retain their recorded labels. The audit is
`fed-crypto/p104-mailbox-m4-inbound/macos-compiler-audit.json` in the
acceptance workspace (SHA-256
`8c1f49df537c48905daf86e19478f4f12e23f2940f0eefce8f50217c48a2ab5f`).

#### Isolated mailbox signer admission {#isolated-mailbox-signer-admission}

The isolation ceremony selects one federation with a verified active
root pack and one sovereign subject authorized to issue this fixture.
The local operator adopts the exact roster digest in a protected,
device-local opt-in. The opt-in binds the federation, active root
version and digest, authorized subject and roster digest. Each daemon
uses its activated root snapshot and the subject's existing participant
signature or organization threshold. Fixture enrollment uses distinct
root keys held outside the participating daemons.

The [private roster](../../../schemas/artifact-mailbox-fixture-roster.local.v1.schema.json)
contains two to eight legacy node addresses and their P108 composite
signing descriptors. Every node and signing CID is unique. The reader
validates the legacy Ed25519 address and reproduces the signing CID
from its `mldsa87+ed448@v1` descriptor. Up to 32 directed routes connect
members. Both directions require separate entries when both are allowed.
A matching route supplies one signer for the envelope and the other for
the recipient's signed retirement response on that route. Transport
admission and INAC authorization retain their own checks. The roster
carries public keys; each node holds its own private key.

The import limit is 48 KiB of canonical UTF-8 JCS, including signatures.
Both times are whole-second RFC 3339 UTC. The validity window is
`[not-before, not-after)` and lasts at most 24 hours. An observed time
interval must fit entirely inside that window. Root custodians sign
raw Ed25519 over JCS of
`["orbiplex/ad/mailbox/fixture-roster/v1", rosterWithoutSignatures]`.
The operator pins SHA-256 of the complete canonical roster. The
import checks the pin and active root before resolving route signers.
The domain and custody rule are specific to this fixture enrollment.

`artifact_delivery_adapters.matrix_mailbox.isolated_signer_roster`
requests startup verification and defaults to `false`. An explicit
request requires a verified non-default root and enrollment of the
already provisioned local node. Identity lookup respects the existing
key-hold policy. The device-local directory is
`storage/artifact-delivery/matrix-mailbox-admission`. Place the signed
canonical bytes in `roster.local.v1.json` and the operator's pin in
`admission.local.v1.json`. The pin is a closed JSON object of at most
1 KiB with `schema = artifact-mailbox-fixture-admission.local.v1`,
`federation/id`, `root/version`, `root/sha256`, `issuer/subject` and
`roster/sha256`. Both digests use `sha256:` followed by canonical
unpadded base64url. Root pack version zero is valid under P076.

The daemon reads both inputs relative to the same owner-private directory
under its existing profile lease. Files must be regular, single-link and
readable by the owning OS user, with group and other permission bits
clear. Backup and restore exclude that directory. A regular profile
skips the import. After a restore, requesting the isolated check requires
independent local adoption of both inputs. A new roster takes effect
on startup. Stop workers before replacing the pin. A root pack change
also requires a restart. Route selection still evaluates current bounded
time. For live acceptance, run the same build with and without the
opt-in, after restart and after restore, and verify INAC and peer-storage
effects. The production composite assignment and continuity stay with
P104-013.

Node `d6285db5b` implements the [roster import and selector](
node:ad-host/src/matrix_mailbox_roster.rs). Rust 1.88 passed all 71 AD
host tests and 208 Schema Gate tests. The four focused cases passed
again. They cover absent admission, changed otherwise valid signed
bytes, root and issuer mismatch, organization threshold, descriptor
CID mismatch, federation and direction, and both validity edges.
This evidence is at the AD library boundary.

Node `ad948b2bd` exercises the
[daemon startup gate](node:daemon/src/ad_host_wiring/mailbox_fixture.rs)
using a verified non-default version-zero root. Startup accepted a
matching provisioned node, refused a missing or unprotected input and
refused absent enrollment. The missing-node control left the node
identity absent. The ordinary startup path skipped fixture import.
A real portable cut verified and restored without either fixture file.
With the source root context and the restored directory, the isolated
loader refused missing device-local consent. The archive verifier also
refused case aliases of both the epoch and admission directories.
This checkpoint verifies startup and the cut boundary. The v2 workers
and their INAC effects still need the composed run.

The [default-root controls](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-default-roster-restore)
also reintroduced the exact isolated inputs after Identity restore.
The daemon refused admission under `orbiplex-main` before and after an
ordinary reopen. A separate, locally pinned roster signed for the default
root passed AD verification and route selection. The same daemon still
refused admission. These checks cover startup only.

The [installed receiver comparison](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-installed-roster-restore)
repeated the check after full profile activation. The cut excluded the
pin, roster and their directory. After explicit reimport, the isolated
node verified the roster with the worker disabled. Under a synthetic
default root, both matching and foreign inputs stopped at the federation
check. Failed starts preserved AD and INAC history and left peer storage
empty. This establishes the startup boundary on macOS. Operational NTS
and the joined transport qualification remain open.

#### First send and transport repair {#mailbox-v2-first-send}

The isolated daemon may adopt `artifact-mailbox-send.local.v1` from the
device-local epoch custody directory. The private pin names the directed
route, Matrix homeserver, account, device and concrete recipient room.
It refers to the exact signed epoch and binding pairs and can supply
issuer-signed revocations. The independently enrolled roster authorizes
the local signing descriptor and the direction. The launcher checks
that the device-local envelope signer owns this descriptor and checks
the active Matrix account and device. An explicitly enrolled SQLite
journal supplies the write floor and work retention. Startup refuses
an absent or wrong-scope journal for an adopted sender. The profile
archive excludes the epoch custody directory and its send state.

The AD owner checks the candidate's effective absolute work deadline
before accepting a new submission. The ordinary timeout, the earliest
applicable emission budget, and any resume deadline can shorten it.
The adapter requires the full S023 horizon at that boundary and again
before a fresh seal. It builds the INAC correlation from the logical
transfer to keep its exact frame stable across recovery. The journal
commits the original deadline, frame digest, epoch reference and
attempt reference with the ordered JSON bodies and Matrix transaction
IDs. The sender verifies the retained identity and a checksum over
these fields and bodies before replay. A shorter remaining first-seal
horizon can still permit replay of the committed attempt until its
original deadline and current authority allow disclosure. Admission
of a successor never authorizes ordinary replay of a retired attempt.

Each PUT or repair rechecks execution authority, live epoch and work
deadline. The HTTP client transmits the retained JSON bytes with the
same transaction ID and applies the invocation's remaining limit. At
most one room repair is attempted per adapter invocation. The response
must identify the original concrete room. Matrix transport success
provides no INAC acknowledgement. Signed retirement replacement and
the issuer-state feed that supplies live epoch and revocation updates
remain separate P104-005 checkpoints.

#### Mailbox incident after device theft {#mailbox-incident-handoff}

The node's online signing key authorizes messages and new mailbox epochs.
An Agora delegation cut does not disable that key. Until P104-013 establishes
node succession, a stolen signer may impersonate the node or direct later
mail to a key the thief controls. Review protection of that signer separately
from the P059 root. Treat unknown exposure as theft.

In the isolated profile the [P059 review](../../40-proposals/059-participant-and-nym-key-role-derivation.md#provider-recovery-base-review)
takes an optional operator hint naming one federation, the affected recipient
and the exact epoch references known to each correspondent. The
[operator procedure](node:daemon/README.md#theft-review-and-isolated-mailbox-handoff)
keeps the following observations separate.

1. Prepare one warning and one revocation request per route. Each names the
   federation, both nodes, `ad-mailbox` and the exact epoch references. Hand
   each item to its intended party through a controlled private channel.
   The local export checks the entire advisory before releasing one item
   selected by correspondent and kind. It cannot authenticate the hint.
   Record actual delivery separately. Keep the provider review private.
2. The recipient authority checks the exact bindings independently. Without
   an authorized signature the request remains pending. The issuer feed
   accepts the existing signed facts. Neither an advisory nor a provider
   receipt changes the issuer history.
   On a stopped Linux recipient, `profile-recovery mailbox-request-status`
   reads the private request against the enrolled receive transport. Check
   the current roster, receive scope, committed revision and verified facts
   before projecting `artifact-mailbox-request-status.local.v1`. Every
   reference must match exactly once. The result preserves request order
   and reports each earliest signed restriction by body digest and effective
   time. A null restriction leaves revocation unconfirmed. A warning cannot
   replace the request. This inspection needs no epoch secret, ignores
   pending input and issues no signature. It cannot confirm sender adoption.
3. At the stopped Linux correspondent inspect the enrolled sender journal.
   The report binds the route, issuer revision and exact epoch references to
   the digest of each earliest retained signed restriction and its effective
   time. A future restriction can already be present. Its effect on selection
   still follows the bounded clock. A file awaiting admission proves nothing
   about adoption. A missing basis, foreign scope or conflict cannot confirm it.
   With `--warning-stdin`, require the enrolled federation and both node IDs.
   Match every requested generation, key ID, binding digest and epoch digest
   together. Refuse an absent or ambiguous match without partial output.
   The local `artifact-mailbox-warning-status.local.v1` projection reports
   only those matches in request order. A null restriction leaves adoption
   unconfirmed. The full route report remains available without the flag.

This is local readback. The operator must compare the exact target and body
with the issuer's record. Delivery to another correspondent, a portable
receipt and revocation of the node identity require separate evidence.

#### Discover an advertised mailbox epoch {#mailbox-v2-advertised-epoch}

For the isolated X-Wing profile, a recipient may project one verified
epoch into the `policy_annotations` of its federation-scoped
`node-advertisement.v1` before signing. The optional member
`ad-mailbox/epoch-ref.v1` uses the existing closed epoch reference.
It exposes the public key identifier and allows observers to correlate
advertisements for that epoch. Ordinary publication omits it by default.

| Member | Required value |
| --- | --- |
| `generation` | Signed binding generation, an integer from 1 through 2⁵³ − 1 |
| `key/id` | Canonical Orbiplex key identifier of the agreement key |
| `binding/sha256` | `sha256:` and the unpadded base64url SHA-256 of the entire signed binding |
| `epoch/sha256` | `sha256:` and the unpadded base64url SHA-256 of the entire signed epoch |

Other annotations keep their own semantics. The recipient supplies
the two records separately by controlled exchange. The reference
contains no endpoint, signing descriptor, secret or private P059 role.
A directory may carry the signed advertisement without interpreting the
hint or granting authority over the key.

On a stopped Linux recipient, `profile-recovery export-mailbox-advertisement`
takes `--data-dir PROFILE --key-id KEY_ID`. The operator selects the key
from the original signed binding. The installed owner lease excludes a
running daemon. The recipient checks its local node identity, roster,
Matrix route and receive history. With a private issuer feed, its existing
receive owner commits verified restrictions before projection. A later
export refusal leaves those facts in force. A conflicting history, missing
staged key or any retained revocation for the key precludes export.

The operator's node signer signs the configured public peer endpoints,
federation and this one annotation. Ordinary peer refresh is unchanged.
The window starts at the earliest possible current time and ends at the
earlier of the configured advertisement expiry and epoch start. Both the
initial and release samples must fit the roster and the signed window.
At release the latest possible time must still precede epoch start by at
least T. A backwards step past the window start also prevents release.
Output is one signed advertisement for controlled exchange. The command
neither contacts a directory nor publishes the paired records.

On a stopped Linux sender, `profile-recovery resolve-mailbox-epoch`
takes `--data-dir PROFILE` and reads one JSON object from standard input
(up to 64 KiB, depth limit 16, no duplicate members). Its only fields are
`advertisement` (the signed object), `epoch` and `binding` (exact signed
record strings). Digests cover the UTF-8 bytes after string decoding,
including proofs. The resolver performs these checks before returning data.

1. Apply the advertisement ingress schema, identity and signature checks.
   Require a closed reference. Check the recipient and federation against
   the independently configured private issuer route and roster. The whole
   bounded time interval must fit the roster and the advertisement window
   `[advertised-at, expires-at)`.
2. Verify the epoch and binding under the roster-selected composite
   recipient key. Enforce the S023 timing profile, scope and exact pairing.
   Require equality of all four reference fields.
3. Return only the exact `epoch` and `binding` strings as a single object.
   The operator can merge it into the private feed's `epochs` array,
   preserving pending restrictions. The command performs no fetch, feed
   update or journal admission. Refusal yields no pair.

A prepublished successor can resolve while the earlier key still governs
writes. Only [issuer adoption](#mailbox-v2-live-issuer-evidence) can
advance the local history. Replaying a matching advertisement cannot
remove an earlier revocation or restore a missing issuer basis.

#### Live issuer evidence {#mailbox-v2-live-issuer-evidence}

The planned live owner admits a successor or revocation in the independently
enrolled recipient's agreement stream. Epoch admission verifies the existing
signed epoch and binding as one pair. A verified revocation can arrive first.
The owner retains the earliest effective time for each key. The same signed
epoch body preserves the first exact published pair. A differing body at the
same generation fences the scope. A detached generation supplies no new
selection. Recovery from a conflict requires an independently adopted basis.
An ordinary successor alone leaves the conflict in force.

Each ordered change advances the device-local issuer revision. For each new
external release, the AD sender checks that revision at its effect admission
boundary and re-evaluates changed state under the same work deadline. An
already initiated effect can still have an ambiguous result. Prepublication
leaves the old eligible epoch available before the signed boundary. The
separate write floor prevents generation and clock rollback. Reopening retains
accepted narrowing facts. Loss of the durable issuer basis requires dedicated
adoption. Receiver startup and prepublication also require the existing local
key custody coverage. The Matrix carrier provides ciphertext delivery.

The [I3 trace](node:ad-host/lean/README.md#i3-through-two-consecutive-epoch-changes)
checks the issuer and the durable floor on one sender route. With
T = 300 seconds, epochs starting at seconds 3600 and 7200 first became
eligible at reported seconds 3900 and 7500. A return to a previous
reported second still had a valid signed candidate. The transaction
refused the regression, even within the same epoch. The
[observations](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-i3-two-switches)
cover a local journal with a controlled clock.

Node `aaa8b5852` checked 22 [issuer model traces](
node:ad-host/lean/mailbox-issuer-traces.txt) in Lean 4.19. The model covers
updates crossing a prepared send, future and effective revocation, restart,
conflict, and loss of the durable basis. A changed expected result for early
use was detected.

Node `88c7a7147` implements the isolated sender transition in the existing
SQLite route journal. A newly provisioned route can explicitly adopt the
private feed before the first write-floor observation. The source supplies
only exact epoch/binding pairs and signed revocations. The existing roster
and transport pin still own admission. The sender observes the source under
its execution lock and rechecks the committed view, exact prepared epoch,
clock and deadline at each external effect. Removing the source file retains
the authenticated facts. An established live route refuses a matching
static pin after restart. An absent issuer row in an enrolled journal cannot
mint another basis.

Rust tests verified restart with an earlier effective revocation, conflict
retention, no bootstrap after row loss, and retention of narrowing facts
within a conflict. Five native daemon sender tests passed on Rust 1.88.
Their loopback carrier published a signed revocation after accepting the
first fragment. The sender disclosed precisely one PUT, refused restart
after removal of the source and refused a static-pin downgrade. The Linux
suite passed 69 Matrix tests with two process clock cases ignored. The
ordinary installed daemon reopened both isolated profiles at the
prepublication control. Its SQLite readback contained revision one and the
exact enrolled epoch.

The installed sender diagnostic at Node harness `b927a2437` then denied
two ordinary submissions after an effective signed revocation was supplied
and after removal of its source. Its journal retained revision two, one
revocation and a revoked write floor. The restarted daemon refused earlier
at the private receive custody directory. A separate probe of the same
Docker bind filesystem observed UID 0 on immediate descriptor reopen of a
directory owned by the unprivileged user before and after the probe. The
diagnostic produced no completed signed PDU export. Its private scope
manifest in the acceptance workspace is
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/deployed-sender-restart-diagnostic-v1/manifest.sha256`
(SHA-256 `152a7216dfe6fe631ed2fe887898f2b62f355fc6640972b8ce5a129dc800524a`).
The next run uses native Linux profile storage and the same ownership gate.

Node `8bb19b114` adds a separately enrolled issuer journal for the
isolated receiver. The roster and inbox source bind the authority to the
same directed route, homeserver, account, device and concrete room. The
receiver verifies local custody before retaining each new exact epoch.
An unstaged successor does not postpone an authenticated revocation. An
admission cut orders source updates with a new receive or signed retirement
response. Exact receipt observation and due key erasure retain access when
an issuer conflict denies new admissions. A changed or removed static pin
cannot bypass an existing live journal.

On macOS Rust 1.88 passed 13 daemon mailbox tests and 128 AD host tests.
The live receiver case admitted one exact artifact, observed the signed
revocation in the running owner while successor custody was unavailable,
and refused before INAC and peer storage. It retained the successor after
staging and refused a separate old-epoch event after source removal and
restart. Linux Rust 1.94.1 checked the daemon and the provisioner and passed
69 selected Matrix tests with two process clock cases opt-in.

Node `e9beb4c0d` checks the issuer revision within the write-floor
transaction. A stale revision grants no selection and still records the
bounded clock observation. It is retryable under the same retained
deadline. A new send effect still requires the exact prepared epoch, the
independently authorized route and execution lease. The receive owner
returns history without a sender selection handle.

The same 22 issuer rows run through Lean and the Rust selection owner.
Rust constructs actual signed epochs, bindings and revocations under the
fixture roster. A randomized proof replay keeps the first wire reference.
Each effect uses a branch of the SQLite cut to keep its clock floor from
influencing other issuer cases. The cumulative floor and receive grace
have their own shared models. On Rust 1.88, 129 native AD host tests and 13
daemon mailbox tests passed. On Linux Rust 1.94.1, the daemon check and 70
Matrix tests passed with two process clock cases opt-in. The acceptance
workspace holds
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/issuer-revision-cut-v1/manifest.sha256`
(SHA-256 `c0d63f890e112859ba12c97599ae88a92ae870bc21bec7506f27b268f931da49`).
The installed replay at Node `8bb19b114` used Synapse 1.162.0 with two
ordinary daemon processes. It kept the private profiles on a native Linux
tmpfs across daemon restarts. The direct and four-fragment deliveries
completed with exact peer bytes. B refused one signed event after live
revocation and a second after feed removal and restart. Each produced
zero INAC admissions and zero peer-cache writes. A then refused two
ordinary submissions after adopting the same fact and reopened into the
intended sender denial. No new Matrix events appeared during those sender
controls. The read-only Synapse export verified seven complete PDU content
hashes and server signatures. The largest PDU was 16,644 bytes. The private
acceptance collection is
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/deployed-live-issuer-replay-v1/manifest.sha256`
(SHA-256 `345e6a9e5df971338f8537f4cd9a0675a32375510e20ea4c955ad3bb44f27858`).
This diagnostic uses the synthetic clock input and one homeserver.
The current revision gate, carrier boundary and full isolated campaign
have separate acceptance evidence. The first cutoff search on runtime
`e9beb4c0d` settled the 26,400-byte probe as fragmented. That probe
fell below the search's assumed lower bound for fragmentation, so the
diagnostic stopped before the revocation controls and signed PDU export.
The corrected harness starts from both observed carrier modes and logs
the size of each positive probe. See the acceptance workspace's
`fed-crypto/p104-mailbox-m4-two-daemon/diag-13/diagnostic.log`
(SHA-256 `099c2e9b942e53d53d45fefb0297b4ef3c2ce830ae26109ea7bc56176a07d133`).

The repeat used runtime `e9beb4c0d` and harness `8d96de806`. Seventeen
probes bracketed the direct-to-fragment transition on stock Synapse
1.162.0. At 20,661 artifact bytes, the canonical event content was
exactly 61,440 bytes and the full signed PDU was 62,090 bytes. At
20,662 artifact bytes, the same route used three events, each with at
most 33,408 content bytes. Both cases completed exact peer readback
and authenticated sender settlement. The raw cutoff describes these
envelopes and this route. The daemon still checks serialized event content.

The running and reopened receiver each refused one old-epoch event
before INAC or peer-cache writes. The sender refused two submissions
and startup after adopting the same revocation, with zero new Matrix
events. The stock exporter verified the complete content hashes and
server signatures of all 11 selected PDUs. The profiles ran on the
native Linux mount and the observer read synthetic clock input.
The acceptance workspace holds
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/deployed-live-issuer-boundary-v1/manifest.sha256`
(SHA-256 `c4c6e182bf01819408c24658d5e6143360ccb6d0302cd4c0ca838e2d9d990b68`).

#### Current-source live receiver retake {#mailbox-v2-current-source-receiver-retake}

A retake using daemon and provisioner binaries built from Node `43d8686fb`
and harness `9a3400b01` used two ordinary daemon processes and unmodified
Synapse 1.162.0. The direct 26-byte artifact used one event; the 12,288-byte
artifact used four fragments. Both reached exact peer-cache readback and
authenticated sender settlement. After the receiver adopted the signed
revocation in the running process, it refused one further sealed event before
INAC and peer caching. After both daemons restarted and the issuer feed was
removed, it refused a second event at the same boundary. Each refusal had
zero matching INAC admissions and zero peer-cache writes. The exporter
verified the content hashes and server signatures of all seven complete
signed PDUs; the largest was 16,644 bytes.

Two preceding current-source attempts reached the live refusal but stopped
while the diagnostic harness required a new peer session before testing the
post-restart refusal. That session did not reconnect within 60 seconds. The
harness now tests the cryptographic refusal independently of a peer session,
which is the intended pre-INAC boundary. A separate two-daemon WSS probe on
the same binaries connected before and after restart without mailbox traffic.
At this checkpoint the post-mailbox peer-reconnect observation remained open;
this retake made no claim that it passed. Failed daemon logs were retained for
that investigation.

The private collection is
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-live-receiver-v1/manifest.sha256`
(SHA-256 `6a95aaad1a810690f741aaf4806941bcf64c41f8516a22397578b605d0dda35f`,
5 members). This is a functional diagnostic on Linux Rust 1.94.1, with a
debug-info-free, unoptimized daemon and synthetic chrony input. Operational
clock, erasure, production admission, remaining refusal cases and fresh
qualification remain open.

A separate run on the same binaries and unmodified Synapse exercised all
installed controls together. Seventeen probes found the exact adjacent
carrier cases: a 20,661-byte artifact produced one event with 61,440 bytes
of encoded content and a 62,090-byte signed PDU; 20,662 bytes produced
three events. Both reached exact peer readback and sender settlement. The
running and reopened receiver each refused one old-epoch event with zero INAC
admissions and zero peer-cache writes. After adopting the same signed fact,
the sender refused two ordinary submissions and startup, with zero new Matrix
events during the sender controls. All eleven selected complete signed PDUs
passed the exporter checks. The five-member private collection is
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-all-controls-v1/manifest.sha256`
(SHA-256 `6ad776db2e65d54953e9c400bb3b5fb665cd938059cd7b3c6b035d124669b673`).
The same synthetic clock and unoptimized-build limits apply.

The independent no-mailbox WSS restart control is retained at
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-peer-reconnect-control-v1/manifest.sha256`
(SHA-256 `3c78e9181e93336179178c258fb2894ab72845e415fa959eb6a25104ab41a6e7`).
The two earlier post-mailbox reconnect timeouts and available daemon logs
are retained at
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-peer-reconnect-refusal-v1/manifest.sha256`
(SHA-256 `849fb89229fc0d183679843d8b678c4a0d38d0c4f6d7775f62c4bc7a8ac94d3d`).
The refused POST status was not captured in those attempts. At that checkpoint
its cause remained open; neither the ordinary WSS control nor the successful
mailbox refusal proved post-mailbox reconnection.

A focused follow-up captured `rejected-other` with `peer supervisor is not
running` immediately after the restart. The harness could accept the previous
process's persisted `/v1/status` snapshot as current readiness. The typed
refusal is consistent with that race. Its new live `/v1/node/subsystems` check (Node harness `213df3027`) waits for the current
peer supervisor. With the same installed daemon binaries, a fresh two-daemon
retake established a peer session after the mailbox revocation and restart:
`accepted`, then `connected`. The direct and four-fragment deliveries again
reached exact readback, both receiver refusals preceded INAC and peer caching,
and the exporter verified seven complete signed PDUs. The private refusal and
retake collections are respectively
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-peer-reconnect-stale-readiness-v1/manifest.sha256`
(SHA-256 `c86211a4675e55aa12ef3f01087361095b767554dbb999b665bb3393bec3262f`)
and
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-peer-reconnect-live-readiness-v1/manifest.sha256`
(SHA-256 `166494dbd6cc38c056d0bb183640cb469670f4703596da4c03f9dd77e4960d27`);
each has five verified members. This resolves the harness readiness defect in
this diagnostic. It does not qualify the operational clock, erasure, production
admission, remaining refusal matrix or fresh isolated campaign.

#### Installed wire refusal retake {#mailbox-v2-installed-wire-refusals}

A first stock-Synapse diagnostic on 2026-12-02 UTC accepted direct and
fragmented delivery and the unknown-suite refusal, but left a carrier
with a conflicting inner sender pending. That immutable event blocked the
next inbox item. Node `bd3df5e4c` distinguishes disagreement between a
carrier's outer and inner addresses from a route refusal that can depend
on current authority or time. Of these two cases, only the immutable
address disagreement is terminal. Rust 1.88 passed all 129 AD host library
tests, including the distinction between terminal and retryable carrier
failures.

A fresh run with the rebuilt daemon on two ordinary processes and stock
Synapse 1.162.0 delivered a 26-byte artifact directly and 12,288 bytes in
four fragments, with exact peer-cache readback. Three separate altered
events, carrying an unknown suite, a conflicting inner sender and a changed
ciphertext, each received one terminal refusal. Each caused zero additional
INAC admissions and zero new peer-cache indexes. The read-only exporter
verified content hashes and server signatures for all eight complete PDUs.
The private six-member collection is
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-wire-refusals-v1/manifest.sha256`
(SHA-256 `4d4ec87c7915393aad16675a7ebf314dc226c81f98bde950b539950c36b69a47`,
6/6 readback). It retains the exact source patch, launcher, result and PDU
export; the preceding failed candidate remains separate.

This is a scoped diagnostic with synthetic chrony input and a development
build whose dependencies were not optimized. Operational time, erasure,
production signer mapping, the remaining refusal cases and fresh isolated
qualification remain open. `CarrierError::Expired` still groups elapsed
deadlines, future deadlines and clock regression; its terminal disposition
needs a separate decision and test.

A subsequent installed retake on 2026-12-02 UTC distinguishes a carrier's
immutable outer recipient mismatch from a route refusal dependent on the
current time. The ingress returns terminal `OutsidePinnedRoute` for both a
direct event and a fragment addressed to another node. The fragment store
separately returns terminal `AddressMismatch` for an address that differs
from its supplied authorized route; time outside that route still returns
retryable `Route`. Rust 1.88 passed 129/129 AD host tests. The rebuilt Linux
daemon (SHA-256 `569883d2ea4c41f3b62708ede7d3e372ed180da15d8d3b1bbc6dccab03833139`)
and stock Synapse 1.162.0 delivered the same direct 26 bytes and four-fragment
12,288 bytes with exact peer readback. The three earlier wire refusals and
both new outer-recipient refusals were terminal, each with zero additional
INAC admissions and zero peer-cache indexes. All 10 complete signed PDUs
passed content-hash and server-signature verification. The private six-member
manifest `fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-route-refusals-v1/manifest.sha256`
passed 6/6 readback (SHA-256
`d87cf51b0996ce506725d9a03919ef8989f1debb73fc1c203e5bd23e8dfacdda`).
That run remained a synthetic-clock development diagnostic. Installed
unknown-sender routes, deadline disposition, operational time, erasure,
production mapping and fresh isolated qualification were open at that point.

At the AD component boundary, an outer sender absent from the admitted roster
now has a terminal `UnknownSender` result. The worker acknowledges that event;
it keeps a missing route for an enrolled sender pending for a new authority or
time decision. A unit probe used a syntactically valid unenrolled node ID and
observed no INAC or peer-cache effect. Rust 1.88 passed 130/130 `ad-host` unit
tests. This component result had not yet been repeated through an installed
Matrix account at this checkpoint.

#### Installed unknown roster sender refusal {#mailbox-v2-installed-unknown-sender}

On 2026-12-03 UTC, a fresh two-daemon run against stock Synapse 1.162.0
repeated exact direct 26-byte and four-fragment 12,288-byte readback. The
existing five wire and outer-address cases and a syntactically valid but
unenrolled `did:key` sender each received one terminal refusal. Each caused
zero additional INAC admissions and zero peer-cache indexes. A read-only
export verified content hashes and server signatures for all 11 complete
PDUs. The private six-member collection is
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-unknown-sender-v1/manifest.sha256`
(SHA-256 `349c271cd65c0d7cefd7a096e9ae22e210c884f7bc4405bc3b18e92bcfb1e0df`,
6/6 readback). It retains exact source, launcher, result and PDU export without
Synapse credentials or signing keys. The observer used synthetic chrony and
an unoptimized daemon package build; operational time, erasure, production
signer mapping, deadline disposition and
fresh qualification remain open.

#### Installed fragment deadline refusals {#mailbox-v2-installed-deadline-refusals}

On 2026-12-03 UTC, a fresh two-daemon run against stock Synapse 1.162.0
repeated exact direct 26-byte and four-fragment 12,288-byte readback. Eight
altered events, including an elapsed fragment deadline and one beyond local
retention, each received one terminal refusal with zero additional INAC
admissions and zero peer-cache indexes. The read-only exporter verified
content hashes and server signatures for all 13 complete PDUs. Rust 1.88
passed 130/130 `ad-host` unit tests, including the control that a persisted
clock regression takes precedence over a sender-supplied deadline and stays
retryable. The private six-member collection is
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-deadline-refusals-v1/manifest.sha256`
(SHA-256 `63d225e0e4673f645ed39fede8f0f970f68badfe60318c5c0611bf8343cbc3a2`,
6/6 readback). The launcher copy omits its disposable fixture password; its
exact source digest remains in the private scope record. This is a scoped
synthetic-clock diagnostic with an unoptimized daemon package build.
Operational-clock behavior, late receive after retirement, the signed
retirement query, erasure, production signer mapping and fresh isolated
qualification remain open.

#### Installed pinned-room repair {#mailbox-v2-installed-room-repair}

On 2026-12-03 UTC, a fresh run on Node `1f66584d6` rebuilt the ordinary
Linux daemon before provisioning two profiles against stock Synapse 1.162.0.
A left B's pinned receiving room. B invited A; a direct PUT under A's Matrix
account still received HTTP 403 because A had not rejoined. The normal AD
submission rejoined only that concrete room and delivered one 31-byte
artifact. B accepted it once through INAC and retained the exact peer bytes.
Direct 26-byte and four-fragment 12,288-byte controls passed in the same run.
The sender retries the frozen JSON body with its original transaction ID; the
exporter checked content hashes and server signatures of all six complete
PDUs. The private collection at
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-room-repair-v1/manifest.sha256`
passed 6/6 readback. Its SHA-256 is
`651baf41720e09555a23a45fb1989ff4f0be9b0b4229489bca24c86614a422fd`.
The collection excludes credentials and private profiles. The clock
observer used synthetic chrony and the dependencies were unoptimized. This closes only the installed pinned-room repair diagnostic;
operational time, late receive, erasure, production mapping and fresh M4
qualification remain open.

#### Installed retirement replacement {#mailbox-v2-installed-retirement-replacement}

On 2026-12-03 UTC, two ordinary daemons on stock Synapse 1.162.0 retained an
exact generation-one attempt after a retryable Matrix failure with no event.
They stopped until the predecessor's real receive window plus the S023 clock
tolerance elapsed. After restart, the normal recovery route used the
session-bound retirement query and retained one generation-two replacement
for the same transfer. One Matrix event reached the installed reader, which
found one INAC admission record; the peer cache returned the original 35
bytes. A retryable recovery response after the event reconciled to
`succeeded` on the next call without duplicate publication. The exported
complete PDU passed homeserver content-hash and signature checks. The
six-member private manifest at
`fed-crypto/p104-m4-rollover-20261203/scoped-evidence/manifest.sha256`
passed checksum readback (SHA-256
`a4cd9e264c352e05f1faac6fafb5e9050ceac6402c1902fe682530321c1fc036`).
The first harness did not retain the INAC record's exact status; its summary
hardcoded `accepted` after allowing `accepted` or `already-present`.
A separate strict retake asserted the actual INAC status `accepted` and
repeated one generation-two replacement, one Matrix event and exact 35-byte
peer readback. It again reconciled a retryable result after local confirmation
without a duplicate. The complete PDU passed content-hash and signature
checks. Its six-member private manifest at
`fed-crypto/p104-m4-rollover-admission-20261203/scoped-evidence/manifest.sha256`
passed 6/6 checksum readback (SHA-256
`6a5552610611b0fb66ee54d384ebc275ce612857ca74d4475a272d69ea07e64e`).
The signed peer reply bytes were not retained independently. Both runs used
synthetic chrony; operational NTS, erasure, production signer mapping and a
fresh isolated campaign remain open.

#### Independent verification of an installed retirement reply {#mailbox-v2-installed-peer-reply}

On 2026-12-03 UTC, a fresh diagnostic on stock Synapse 1.162.0 retained a
generation-one send that had produced no Matrix event. The installed
daemons stopped for the predecessor's full receive grace and the S023
clock tolerance. After restart A used the ordinary session-bound query.
An A-only instrument retained the exact query and B's actual signed
`recipient-key-retired` reply. B ran its ordinary uninstrumented binary.

Independent OpenSSL 3.6.4 checked ML-DSA-87 and Ed448 against B's signer
in the verified fixture roster. It bound the reply to the exact nonce,
transfer and prior attempt and checked it against the confirmed generation-two
successor. Changing the domain or either signature component was refused.
An independent live read matched the retained exchange byte for byte.
The normal recovery confirmed one replacement and produced one Matrix
event. The receiver recorded `accepted` in INAC and returned the exact
35 bytes. The complete Synapse PDU passed content-hash and signature checks.

The synthetic observer stopped after a query timeout during the wait. The
same fixture publisher resumed while both daemons were stopped. The elapsed
receive window remained in effect. The [P104-005 checkpoint](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-installed-verified-peer-reply)
records the scope and both manifests. On 2026-12-04 an offline OpenSSL
replay reproduced the verification report byte for byte, and a separate
readback matched the retained signed PDU to the accepted event. Operational
NTS, physical and backed-up erasure, production signer mapping and fresh
isolated qualification remain open.

#### Replacement confirmation and receiver visibility {#mailbox-v2-replacement-observations}

A sender can have one confirmed Matrix event while delivery still
reports `failed-retryable`. The [December 18 trials](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-mailbox-replay)
observed this in two separate rooms. At the first check the receiver
returned neither a matching INAC admission nor a peer file. A later
check returned `accepted` and the original 35 bytes in each room.
Both results survived restart without a second event. The two reads
are sequential. Only the INAC decision authorizes peer storage.
These trials used a fixture clock and checked both signed epochs.
The [retirement reply](#mailbox-v2-installed-peer-reply) has its own
capture.

#### Two-daemon startup diagnostic {#mailbox-v2-two-daemon-startup}

Node `fcb6ccb17` adds the [disposable diagnostic](
node:tools/acceptance/fed-crypto/matrix-mailbox-two-daemon.py). The example
prepared a signed disposable root. Two installed Linux daemons provisioned
distinct identities under that root, then the example enrolled their roster
and epoch evidence against stock Synapse. The same daemon refused startup
with the roster opt-in removed and with the exact pins
before the send epoch became eligible. A separate missing-carrier control
passed the authenticated middleware and Schema Gate checks with an explicitly
allowed `route/ref`. The test uses an explicit receiving peer allowlist.

These runs cover configuration, enrollment and startup refusals. The clock
observer consumed synthetic chrony input. The first complete send, receive,
INAC and signed PDU run remains an open diagnostic. The acceptance archive
holds `fed-crypto/p104-mailbox-m4-two-daemon/evidence/preflight-v1/manifest.sha256`
with SHA-256 `fc05ac04d7a86c8fdd01395565ac167ddfdd2b6f1ad26b3973b54ceb809df683`.

The first actual direct send passed the isolated Matrix carrier and reached
the receiving INAC and AD acceptor. The fixture selected a JSON-e role
executor contract and rejected the invocation at its missing `capability_id`.
The receiver produced zero matching peer cache entries. Node `8693b94a3`
uses the AD acceptor invocation contract. A separate local AD ingress probe
on the installed daemon accepted both payload sizes with this correction.
An independent stock Synapse exporter control verified a complete 738-byte
signed PDU and its content hash. The subsequent two-daemon result uses the
corrected acceptor and the actual mailbox carrier.
The acceptance archive holds
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/direct-refusal-v1/manifest.sha256`
with SHA-256 `8c7dc9aa4db91192838834fc370ab39bf0ce6235b67f83fd013502e485d6fc26`.

#### Two-daemon delivery diagnostic {#mailbox-v2-two-daemon-delivery}

The corrected harness at Node `8693b94a3` sent through the ordinary Linux
daemon and stock Synapse 1.162.0. The receiver accepted the direct 26-byte
artifact from one event and the 12,288-byte artifact from four fragments.
Both exact peer cache readbacks matched. The sending daemon settled both AD
records through the established authenticated peer session. A repeatable-read
export from Synapse produced complete v10 PDUs. It matched their event IDs
and verified the content hash and server signature for every event. The
canonical sizes were 13,171 bytes for the direct PDU and 10,200–16,644 bytes
for the four fragment PDUs. The acceptance archive holds
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/two-daemon-v1/manifest.sha256`
with SHA-256 `64f7b9698d1afaacf6e3fe6089d3143f10e239ccdff808f3ee5668c175ea8a51`.
The diagnostic used a synthetic chrony observation, an unoptimized daemon
and the explicitly enrolled receiving peer allowlist.

Node `8ec488d80` pairs a retained receive epoch with its authenticated
revocations. Sender and receiver use the same upper-bound effectiveness
rule. The receiver rechecks during custody access and before starting INAC.
An observed effective revocation advances the authenticated local clock floor
without using the key. Tests checked initial and in-flight denial, empty INAC
and peer cache effects, and clock rollback after reopening the exact custody.
Rust 1.88 passed all 126 AD host unit tests. Linux Rust 1.94.1 passed 67
Matrix tests and checked the ordinary daemon binary target. Two Linux clock
process tests were excluded from that command.

Node harness `dcd936071` repeated the two positive cases on the revised
receiver and exercised an additional signed revocation enrolled only at the
receiver. After the clock's upper bound reached the signed effective time,
Synapse accepted one further sealed event. The receiver recorded one terminal
refusal with zero matching INAC admissions and zero peer cache entries. The
read-only exporter verified all six full v10 PDUs, including the 13,171-byte
refused carrier. The acceptance archive holds
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/deployed-receiver-revocation-v1/manifest.sha256`
with SHA-256 `cb2171ad3e9995978c594d8d6fdc71583e104b4ccb712d54ae53c7ef994f1cf0`.
The run used a preloaded signed fact, diagnostic build and synthetic clock.
Live issuer updates, the remaining ingress refusals, carrier boundary,
optimized CPU and operational clock and erasure remain qualification work.

#### Optimized Matrix carrier retake (2026-12-10 UTC) {#mailbox-v2-optimized-carrier-retake}

Two ordinary Linux arm64 daemons from Node `7841578ca` and Orbidocs
`e3626949` ran on the pinned Rust 1.94.1 release build with stock Synapse
1.162.0. The installed port accepted and returned the exact 26-byte
direct artifact and 32,768-byte fragmented artifact. The sender left the
pinned room, got a send refusal while invited, and then used the normal
rejoin path and delivered the 31-byte repair control once.

Seventeen probes found the adjacent boundary. The 20,661-byte payload
produced 61,440 bytes of event content in one event. The 20,662-byte
payload required three fragments. A separate offline process using the
pinned Synapse image verified the event IDs, content hashes and
homeserver signatures of all 40 complete v10 PDUs. The largest PDU was
62,090 bytes. An effective signed receiver update produced one terminal
refusal with zero INAC admissions and zero peer writes. Removing the
update input and restarting the receiver repeated that result from the
durable state.

| Delivery | Events | Max full PDU (bytes) | Sender CPU (ms) | Receiver CPU (ms) | Wall (s) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 26-byte direct | 1 | 13,171 | 140 | 190 | 11.369 |
| 32,768-byte fragmented | 4 | 34,058 | 120 | 170 | 9.397 |
| Pinned-room repair | 1 | 13,184 | 150 | 170 | 10.428 |
| Last direct | 1 | 62,090 | 100 | 120 | 10.351 |
| First fragmented | 3 | 34,058 | 90 | 120 | 9.278 |

These are single observations from 20 delivery intervals, using process
user and system ticks at 100 Hz and wall time through authenticated
sender settlement. CPU includes concurrent work in the two daemons.
The separate homeserver, database and fixture processes are outside
the CPU measure. The initial candidate stopped at startup because the
separately mounted binaries could not locate the distribution assets.
The retake used the same binaries with the pinned asset directory
explicitly configured.

The 18-member report in
`fed-crypto/p104-m4-optimized-carrier-7841578ca.08uT7cK6/retained-carrier`
passed SHA-256 readback
`aa8a0ef0ea18b0d1f1fc5a177846f42a50796b11f59812a2b4b2238450a1ea66`.
The clock used a synthetic chrony observation. The operational NTS gate,
the admitted delivery minimum for a named deployed route and the
stronger host-off erasure claim remain open.

#### Mailbox retirement and bounded retry {#mailbox-retirement-and-bounded-retry}

The first v2 profile permits one cryptographic replacement after
`recipient-key-retired`. Ordinary Matrix transport retries keep the
already prepared bytes and do not spend this replacement. The original
AD record owns the deadline, route, frozen INAC bytes and idempotency
key. Room repair cannot reset any of them.

A retired epoch cannot authenticate a newly observed Matrix envelope.
Once the local custody store has durably retired the epoch and erased its
wrapping record, the AD inbox acknowledges that Matrix event as a terminal
local refusal. It does not call INAC or create a peer artifact. An unavailable
clock, missing route, or unavailable custody storage remains pending for retry.
The event refusal itself is not a signed `recipient-key-retired` response;
the sender obtains that response through the authenticated peer query below.
The recipient handles a
[body-free query](../../../schemas/artifact-mailbox-retirement-query.v1.schema.json)
over the existing authenticated WSS peer session with
`ad.mailbox.retirement.v1` and its correlated `.response`. The outer
peer envelope carries the exact inner JCS document as a UTF-8 JSON string.
This preserves duplicate-name detection and the signed bytes at the AD
boundary. A `null` payload means only that a signed refusal is unavailable.
The daemon supplies the negotiated route and peer identity. It checks
sender, local recipient, federation and current route permission before
any admission lookup. Messaging's exact admission-status operation stays
with INAC. AD reuses the established-session and bounded-deadline port.

The query carries both node addresses, the federation, logical
`transfer/id`, exact `attempt/ref`, the prior epoch reference and a fresh
32-byte `nonce`. An epoch reference includes the agreement key ID,
binding generation and digests of the complete canonical signed binding
and epoch records, including their proofs. Request and response limits
are 2 KiB and 12 KiB of canonical UTF-8 bytes, respectively. Check the
encoded input bound before parsing and the closed family after parsing
with duplicate-name rejection. The semantic reader also verifies exact
P108 identifiers and canonical decoded base64url values. Limit queries
to one in flight per exact
attempt and a bounded per-peer budget. The sender's challenge expires
at its original work deadline or 60 elapsed seconds, whichever comes
first. Session loss or a restart without the active challenge abandons
that challenge. Any new query uses fresh randomness for the same
persisted attempt. A query carries only the small scoped metadata in
its schema. Matrix alone never triggers this operation.

The receiver's AD worker maintains one durable admission fence for each
published mailbox epoch. Coverage starts before publication. In the
same durable authority, the worker and any retirement command serialize
the following decisions.

| Local evidence | Result |
| --- | --- |
| Epoch is retired, continuous coverage exists and the exact attempt has never called INAC | May attest to `not-attempted` for the authorized query. |
| Admission was recorded as possible before the INAC call, and the worker stopped or lost its result | Effect remains unknown. Preserve the marker across restart. |
| Positive outcome survives | Follow the authorized historical read path for that outcome. |
| Epoch remains usable, prior reference is unknown, or continuous history is missing | No signed retirement refusal. |

The journal records the possible-call marker before invoking INAC,
after successful envelope and sender verification. It binds the same
federation, sender, recipient, transfer, attempt and prior epoch.
When retirement commits first, a pending worker cannot cross the
admission barrier. When the marker commits first, retirement cannot
erase it. A mere missing row in an unverified, restored or compacted
journal is unknown. A process restart can use retained facts from the
same authenticated store. A profile restored without the coverage
fence cannot attest to absence. Cleanup must durably close the epoch's
ability to prove absence before dropping any marker that participated
in coverage. A v2 route retains completeness at least through
`end + W + T + R` while it continues serving this profile. These are
transport facts about effects at INAC, separate from the key-erasure
owner and from Matrix event retention.

The software custody record authenticates its high-water clock,
retirement bit and exact attempt facts together. The device lease
serializes retirement and the possible-call marker. Fresh staging
establishes coverage before first publication. A fence from the earlier
time-only layout can enforce key retirement and yields unknown for
admission coverage. Every marker binds the federation, sender,
recipient, transfer, envelope digest and exact signed epoch and
agreement. The receiver writes the possible-call marker durably before
calling the INAC bridge. An explicitly terminal, correlated result
can advance that marker to accepted or refused. An uncertain result
survives reopening and requires reconciliation. An accepted marker
can survive interruption before the peer cache is materialized.

The component retains up to 4,096 attempts in each epoch record. It
keeps all retained facts and refuses new effects at capacity. Exact
replays and terminal confirmations remain available at that limit.
The deployed campaign measures the cost of rewriting the bounded
record. The coverage claim assumes retention of the authenticated
device-local state. Whole-device rollback and physical erasure require
their separate backend evidence.

The signed
[retirement refusal](../../../schemas/artifact-mailbox-retirement-refusal.v1.schema.json)
echoes the entire query, carries `outcome = recipient-key-retired`,
`admission = not-attempted` and names the exact successor reference.
The recipient independently resolves that successor before signing.
It signs UTF-8 JCS of the entire refusal with only `proof` removed.
Use both components of `mldsa87+ed448@v1` in the P104 §7.2 context and
reserve the domain `ad-mailbox-retirement.v1` to this family. The sender
verifies the proof against the expected recipient's authorized signing
descriptor and checks the full request, active challenge and original
work horizon. The receipt attests to the recorded attempt. It supplies
neither general receive authority nor a new AD deadline.

The sender independently resolves the current effective `ad-mailbox`
epoch, rechecks present authorization and demands the exact successor
reference, a greater generation and a different key. Then it prepares
a fresh encapsulation and nonce for the unchanged frame. A single
local transaction checks the original attempt and challenge, consumes
the challenge and retains the exact replacement bytes before any
external write. Concurrent preparation can commit one winner. After
restart, an exact repeat can recover those bytes. The disclosure
boundary again checks the independently resolved epoch, authorization
and the original deadline. A changed binding or missing authority
halts the prepared work. Unknown evidence, expired work, unavailable
WSS or exhaustion of the one replacement leaves a typed operator
outcome without a new disclosure. The original INAC idempotency key and
AD reconciliation remain in force.

Node `84493173b` checked 25
[Lean traces](node:ad-host/lean/mailbox-retry-traces.txt). They cover both
orders of retirement and admission, loss of coverage, exact challenge and
successor matching, deadline edges, revocation, session loss, clock
rollback and retention of exact replacement bytes on replay. A control
with the wrong expected result after a possible effect failed. The
model assumes a verified proof, a current independently selected epoch
and authenticated durable facts. P104-005 replays these cases against the
ordinary worker and both stores.

The [signed vector](../../../schemas/golden/p104-matrix-mailbox-retirement.v1.json)
passed both closed schemas and the Rust proof check after generation in
OpenSSL 3.6.4. Changes to the attempt, nonce, federation, successor or
admission result invalidate the proof. Rust 1.88 passed 59 ordinary
crypto tests, two external-peer tests stayed opt-in, and all 69
signer-service tests passed. The signer now reserves both mailbox
domains and the wildcard test exercises both legacy signing modes.
The isolated responder shares the worker's device-local epoch owner.
The operator-pinned recipient signer uses the separate retirement domain.
Only the admitted peer can invoke the bounded query reader. A process
limit permits sixteen queries per peer in a rolling sixty-second window.
The sender-side reader checks the actual response kind, correlation,
fresh nonce, exact prior attempt, deadline and recipient proof. The
isolated adapter can use this proof when AD recovers an ambiguous
Matrix write. The WSS runtime assigns the response to the exact worker
that sent the challenge. Its session pin orders the SQLite commit with
worker removal and canonical replacement. The adapter reselects the
successor after the exchange, checks the original transfer, frame
and deadline, and persists the new batch and the single replacement
in the same transaction. Another invocation reads the retained bytes
and rechecks authority before each PUT. Admission of the first batch
requires the original full horizon. A replacement uses the remaining
original lifetime.

An acknowledged complete PUT batch records a carrier fact. The exact
reference joins that acknowledgement to the latest prepared batch in
the local sender journal. AD retains the pending stage, earlier target
outcomes and next observation time. After reopen, it reads admission
before reserving an emission. An unavailable or unknown result leaves
the work eligible for observation with bounded backoff in the original
lifetime. No confirmed batch is posted again to obtain an observation.

The body-free observation uses `ad.mailbox.observe.v1` and its correlated
`.response` on an established authenticated WSS session. The request uses
the same bounded canonical attempt query and fresh nonce as retirement.
The reply is a canonical JSON string of at most 192 UTF-8 bytes with only
`query/sha256` and `outcome`. The digest covers the exact canonical query
bytes. The outcome is one of `accepted`, `refused`, `unknown` and
`retired-not-attempted`. A `null` payload leaves the observation unavailable.
The recipient pins the direction and reads the exact durable epoch fact.
A covered possible-call marker can advance only from a terminal receipt
for the exact peer and attempt. For standard AD ingress, INAC supplies the
device-local attempt identity after validating and authorizing the push. AD
commits the binding with the admission result in one durable transaction.
An absent, foreign or nonterminal receipt leaves the attempt unknown. A
refusal before AD cannot supply this receipt. On another local profile
without the continuous epoch fence, the receipt cannot create coverage.

A live receiver may repair a missing peer-cache projection from the
original authenticated frame after an accepted fact. It publishes the
projection without replacing a different current index and without a
second INAC call. The WSS reader may settle an exact receipt after epoch
retirement. It reads no payload and the retired epoch stays closed.

`retired-not-attempted` permits the caller to consider the normal
replacement pipeline. That pipeline independently requires the signed
retirement refusal and the active-session commit. The read itself neither
spends an emission nor authorizes a replacement. Live issuer updates,
signed PDU measurements and the deployed two-node exchange remain
acceptance obligations.

#### Mailbox epoch model {#mailbox-epoch-model}

The [Lean model](node:ad-host/lean/MailboxEpoch.lean) checks I3 and I5
with authenticated effective times. Sending needs the entire epoch, its
receive grace and one retry cycle in the remaining horizon. Receiving
requires a device-local authenticated clock fence. The owner commits
retirement before attempting erasure. Restart and clock rollback preserve
the refusal after expiry. A restored profile with an old key and an
unavailable fence also refuses to open frames.

The [shared corpus](node:ad-host/lean/mailbox-epoch-traces.txt) passed 22
traces in Lean 4.19. These cover conservative cutover, missing clock
evidence, the one-second horizon and retire boundaries, interrupted erase
and surviving copies. The proofs rule out early writing and dual
selection at an adjacent boundary. They keep each selected write within
the associated binding's hard expiry and check the remaining receive
slack and the latest application open deadline under an independently
established clock bound. The positive erasure claim assumes destruction
of the only usable wrapping key and a complete copy inventory.

#### Mailbox epoch custody and restore {#mailbox-epoch-custody-and-restore}

Use a device-local owner for the epoch seed, wrapped seed, control journal,
retirement markers and clock fence. The daemon reserves the profile
subtree `storage/artifact-delivery/matrix-mailbox-epochs` for this custody.
The portable profile cut excludes the entire subtree and verifies that
a restored cut carries none of it. System backups and separate device
providers have their own scope. The operator must account for recoverable
copies at those boundaries. A restored profile without the device-local
fence cannot open old envelopes or attest to absence of admission.
It needs authorized fresh epoch provisioning. Node `23203e0cc` checked
the exclusion through an actual portable cut and restore. The verifier
also rejected a manifest that named the subtree with an uppercase
alias. All 54 ordinary profile recovery tests passed on Rust 1.88,
and the focused cut and restore test passed again on its own.

The order of effects is durable logical retirement, no new key leases,
completion of any admitted leases, and removal of the final wrapping
authority. The actual deletion result is separate from the point at
which the worker stops opening envelopes. An interruption leaves
retirement in force and removal pending. Check the original ciphertext
after restarting the owner. Apply the same check after materializing a
restored profile. A newly enrolled epoch generates an independent seed.

The existing [application keystore](node:nym-issuer-service/README.md)
supplies an owner lock, bounded cryptographic use, staged destruction and
recovery before access. Mailbox custody can reuse those lifecycle laws.
The nym issuer's specific purpose and publication policy remain with that
owner. A local software backend may support best-effort retirement by
closing access durably and removing its local secret inputs while running.
For this classification report the observed deletion time and the copy
boundary. A deadline-backed backend must demonstrate that its last usable
wrapping authority is gone by the bound even during host shutdown and
that restored copies cannot recreate it. Application shutdown, an expired
epoch, or an API-level deletion acknowledgement by itself supplies no
such evidence.

**Software custody.** The device stages a fresh X-Wing seed under an
independent random per-epoch wrapping key. A separate device-local root
protects the wrapping-key record. The capsule and wrapping record use
separate contexts that bind the exact signed epoch and agreement.
Publication requires both records and the durable fence. An exact
publication retry can verify existing custody after restart. Missing
keys or fence records withhold publication.

The software receive operation holds the fence lease through local
decapsulation and releases the temporary secrets when the callback
returns. Once retirement is durable, the same owner removes the
wrapping record and its pending file and synchronizes their directory.
An authenticated retirement resumes cleanup without a time sample.
A failure to remove a local record leaves retirement in force. The
backend reports when it observed local absence. This observation
covers the local directory and retained capsule in that test. Filesystem
snapshots, system backups and media can retain recoverable wrapping
records when they have access to the device wrapping root.

The [I5 receiver check](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-i5-retired-event)
opens one signed event before retirement and presents it again to a
fresh process at the earlier active time. The durable retirement blocks
it. A separate restore of both software records without the device
fence also blocks it before INAC, even with the original wrapping root
available. Such a copy still counts as recoverable key material when
assessing physical destruction.

**macOS development diagnostic (2026-12-01).** On macOS 27.2.1, two fresh
synthetic trials removed the live CryptoKit representation and started
a new process using only the archived copy. It reconstructed the same
enclave key and opened the original capsule. A different enclave key
failed to unwrap the same bytes. This agrees with Apple's documented
same-device restoration of the encrypted representation. Include any
retained `dataRepresentation` in the inventory of usable key copies.
[Apple CryptoKit key storage](https://developer.apple.com/documentation/cryptokit/storing-cryptokit-keys-in-the-keychain)

An independent test attempted to create a permanent, randomly tagged
Secure Enclave key with Security.framework and the data protection
keychain. The ad hoc helper had no team identifier. Creation returned
`errSecMissingEntitlement` (`-34018`) in both attempts, so persistent
creation, deletion and post-deletion access were unexercised.
The signed release-like service in its actual LaunchAgent context still
needs a test. It must end all private-key references before declaring
destruction. Apple does not specify whether a retained reference remains
usable immediately after keychain deletion. The host-off erasure check
remains open.
[Apple Keychain diagnosis](https://developer.apple.com/forums/thread/114456) · [Apple DTS on retained references](https://developer.apple.com/forums/thread/843527)

The diagnostic report is
`fed-crypto/p104-mailbox-m3-epoch-custody/hardware-custody-diagnostic.json`
in the acceptance workspace, SHA-256
`f7d0f2facc683308e4eb3d2105a3126538af404243a238deb14b31d3734da556`.
The report identifies the direct development helper and exact build.
No key representations are part of the retained observation.

#### macOS user launch domain (2026-12-18) {#mailbox-launch-access}

The [development comparison](node:docs/evidence/federation-cryptography/2026-12-18-mailbox-launch.md)
at Node `ae337108b` ran the same optimized helper directly and as a
per-user GUI LaunchAgent. Both paths opened the copied representation
in a fresh process after the original was removed. An unrelated key
failed authentication. Both paths reached permanent key creation and
returned `-34018` with an ad hoc signature. The launch context alone
did not change the result. The host had no valid code signing identity.

Count the copy as usable authority. No permanent key was created, so
the observation supplies no deletion time. The release service still
needs its own signed run and a check of restored copies. Neither this
control nor software retirement establishes destruction during downtime.

#### Isolated federation custody decision (2026-12-18) {#mailbox-isolated-custody}

**Decision.** For the isolated federation use ad hoc code signing on
macOS and best-effort software custody for mailbox epoch keys. The
[launch comparison](#mailbox-launch-access) showed that a copied key
representation remained usable and permanent key creation failed in
both launch contexts. This profile requires no permanent enclave key.
The signing choice concerns the executable. The sender and epoch
signature requirements in the [v2 design](#mailbox-v2-design-decision)
remain unchanged.

**What the receiver enforces.** At the receive deadline the software
store persists the retirement fence before removing local wrapping
authority. The [same-event test](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-i5-retired-event)
observed the record absent at `2026-12-15T18:07:48.313582Z` under a
synthetic epoch schedule. Restart returned `Retired`. Restoring the
capsule without the device fence returned `FenceUnavailable`, even with
a copy of the wrapping record. All three refusals left INAC and the
peer store untouched.

**Limits and review.** That timestamp records a local observation.
Copies may survive, and an offline host may miss the deletion deadline.
Keep the stronger exposure bound open until the target backend shows
loss of decryption authority across downtime and restored copies.
A release service using permanent keys needs its own signed launch
test. [M4 delivery](../../40-proposals/104-post-quantum-cryptographic-migration.md#p104-m4-isolated)
used fixture time. Operational NTS and a retention commitment for a
named homeserver remain separate deployment gates.

### Shared Exclusive Route Registry Primitive

Based on:

- `doc/project/60-solutions/019-middleware/019-middleware.md`

Responsibilities:

- extract a small generic registry only after Artifact Delivery proves that the
  same exclusive route-table primitive is needed elsewhere;
- preserve simple domain-specific data shapes until reuse is real.

Status:

- `optional`

### Minimal-Trace Delivery Profile

Based on:

- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
  (cooperative interest masking)
- `doc/project/60-solutions/028-temporal-storage-convention/028-temporal-storage-convention.md`

Planned (2026-10-27). Delivery leaves durable state: the sender's delivery
ledger, the receiver's admission and refusal ledger, the peer artifact cache,
object-store payloads and deferred-operation status. A request TTL does not
erase any of them. Some consumers, first the Whisper cover requests of
[P013 cooperative interest masking](../../40-proposals/013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking),
need a declared profile that minimizes these traces. The profile is a route
property chosen by the domain owner, not a per-call flag.

The private-case execution profile declares local `trace/profile`:
`minimal-trace-v1`; omission or explicit `standard` retains ordinary behavior.
Explicit null and unknown profile values refuse. The configured profile is carried
through expanded, resolved and dispatch plans and bound to plan identity; it is
not an envelope field. Standard serialization omits it, preserving ordinary plan
preimages. This configuration contract is validated by the local configuration
owner, not accepted as a sender's claim about receiver retention.

Its first bounded shape is one explicit Node target over `inac-direct`, one stage,
all-target success, no fallback/discovery and one inline complete sealed artifact
of at most 64 KiB. Content size and encoded length are bounded before base64
decoding, followed by exact content/digest validation. Receiver policy must be
independently locally admitted. Active encrypted retry material remains owned by
AD until decision; reduced terminal metadata must preserve exact idempotency
without exposing private domain correlation. S023-002 scheduled purge is not
implied by reduction.

Implementation checkpoint (2026-11-07): the outbound owner binds the exact
input under a component-scoped opaque transport handle before I/O. Active work
retains input, plan and the causal receipt chain needed by the existing retry
worker, without domain/provider diagnostics. The original classification is used
for current outbound authorization; a changed route/target or withdrawn allow
refuses. Terminal outcome and opaque idempotency hashes commit atomically with
removal of input, full plan and receipts. Missing bound state never permits a
replacement ciphertext. Multi-query SQLite reads keep one WAL snapshot across
concurrent compaction. An expired pending delivery can compact after its route
or outbound allow is withdrawn, without a transport effect. This is logical
compaction, not physical SQLite/WAL purge.

The typed readback distinguishes ordinary detailed state from minimal metadata,
including active list/recovery results. Minimal operator status uses the existing
`artifact-delivery-status.v1` discriminator with `trace/profile: minimal-trace-v1`;
that profile is closed to delivery id, artifact schema, outcome/failure class and
times. Its observation time is sampled for active readback and frozen in a terminal
result. It cannot export plans, payloads, peer lists, diagnostics or domain ids.
Schema/content-type input labels are limited to 128 UTF-8 bytes; exact input and
active record JSON each to 1 MiB; terminal outcome JSON to 2 KiB. Ordinary profile
bytes and prepared Messaging semantics remain unchanged. The initial complete
sealed-artifact ceiling remains 64 KiB.

The independently installed receive profile now reserves body-free identity/input/
result hashes in the same AD owner's migration v8. Exact schema/content type and
bridge policy are local, not sender assertions. A minimal schema excludes standard
and wildcard registrations; malformed MIME cannot choose detailed retention. The
same preflight/acceptor pipeline handles only bounded inline buffers. References,
streams and pointer wrappers targeting the family refuse before resolver/cache
custody or HTTP fetch. Final duplicates return the frozen transport outcome;
interrupted/retryable attempts require the domain acceptor's exact durable
reconciliation. Existing detailed bridge/peer/schema history without provable
transport binding refuses adoption rather than inventing missing identity.

A protocol owner may install a bounded refusal-only minimal-schema guard for
recognized private families, independently of an active recipient. The guard
never authorizes delivery or payload access. Missing current receive adoption
refuses before either detailed/minimal admission persistence or indirect material
resolution, including new opaque identities after restart/role withdrawal.
Ordinary acceptor registration cannot downgrade a guarded schema. AD owns this
mechanical boundary; the host supplies schema membership and independently admits
the exact minimal receiver/source.

Outbound preparation and adapter execution share the protocol's private ADC
schema discriminators. Recognized custody plaintext, including a root JSON
`schema` in resolved `artifact/ref` bytes, returns `private-custody-carrier-required`
with `OutboundDenied`. The two adopted opaque custody carriers use inline
Whisper PEX bytes on a configured `minimal-trace-v1` direct INAC route. These
constraints leave peer and domain authority with their existing owners.

Direct INAC negotiation uses a metadata-only `offer` before its inline `push`.
AD passes its frozen local trace profile to the adapter; no schema inference or
peer assertion selects it. A minimal offer never manufactures an `artifact/ref`
from a content digest. Its push preserves the original canonical opaque transport
handle, without prefixing it with delivery/stage identifiers. Standard offer and
push wire behavior, AD input/plan identity and author bytes remain unchanged. Minimal
receivers continue to refuse any ref/href or streamed transfer at the offer/push
boundary. Offer acceptance is not custody or domain admission.

The actual INAC bridge preserves detailed/minimal read variants and emits reduced
AD metadata without private domain references or acceptor diagnostics. The trusted
session supplies the authenticated peer; the bridge label grants no identity or
domain permission. The separately adopted native case inbox and Memarium
protected-signal custodian now pass the actual two-endpoint direct Gate A, with
independent source-pinned qualification, eight offer and three AD refusals,
ACK/body-return fault controls, exact restart/replay and selected logical/SSE
privacy checks. Loose, extracted and fresh both-store outcomes agree. See
`node:docs/evidence/private-case-continuity/2026-11-08-direct-gate-a/README.md`.

The reduced-field law belongs to AD. Authorized receiver-local INAC transport
rows may retain authenticated peer identity, opaque handle, ciphertext digest
and times; this is not a claim to erase session metadata or provide transport
anonymity. Constructor-created empty cache directories do not contain payload or
index entries. S023-001 is done for this bounded inline/direct profile; S023-002
scheduled/physical purge and ordinary-v1 case-continuity Gate B remain separate.


Responsibilities:

- accept only inline payloads within a small bound, with no object-store
  indirection and no peer artifact cache entry;
- keep payload bytes only until the acceptor's decision, and keep ledger rows
  reduced to delivery or admission id, schema id, outcome class and times;
- purge those rows on a scheduled, indexed cleanup after the retry horizon, so
  that cleanup never removes active work;
- restrict observers and logs to metadata without payload, sender lists or
  domain correlation;
- report the profile, its bounds and the time of the last purge in AD status.

Validity and retention stay distinct: a payload's expiry does not erase its
traces, and only the scheduled purge does.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| S023-001 | Define the minimal-trace route profile | done | S028 | Route configuration declares the profile; admission refuses non-inline or oversized payloads; no payload/index entries are written to peer cache or object store; AD ledger rows carry only the reduced fields; actual two-endpoint Gate A, refusal/restart and equivalent retained qualification are recorded above. |
| S023-002 | Scheduled purge of minimal-trace rows | todo | S023-001; S020 | An S020 job purges delivery and admission rows after the retry horizon using indexed cleanup that spares active work; restart is idempotent; status shows the last purge; a disk scan after purge finds no request payload in AD stores. |

Status:

- `partial` — the bounded route/admission profile is qualified; S023-002
  scheduled purge remains future work.

## Out of Scope

- Replacing INAC, Agora, Seed Directory, or Memarium.
- Becoming a general workflow engine.
- Running middleware-owned peer listeners or transport loops.
- Fan-out to multiple authoritative acceptors for one artifact kind.
- Treating valid schema as sufficient send authority.
- Silent opaque storage of unknown artifact kinds.
- Public enumeration of private/direct deliveries.
- Domain interpretation of accepted artifacts.

## Failure Modes and Mitigations

| Failure mode | Mitigation |
|---|---|
| Artifact Delivery becomes a second middleware chain | Enforce single authoritative acceptor per schema/content-type class. |
| Components bypass host policy by opening their own transports | Keep transports host-owned and grant components only a send capability. |
| Inbound support accidentally grants outbound authority | Maintain separate `inbound_acceptors` and `outbound_allows`. |
| A component smuggles a broad fan-out through a named route | Authorize route refs, selector classes, concrete target node ids, maximum targets, and maximum fallback stages per component. |
| Missing node target silently falls back to Agora | Treat missing transport-specific selector parameters as malformed or unresolved target errors; require an explicit `delivery/plan` stage for Agora fallback. |
| The same target is delivered twice because it appears both explicitly and through a default/group/capability result | Resolve all selectors to canonical target keys and deduplicate before fan-out limit enforcement and transport execution. |
| Group delivery semantics are ambiguous | Put `success/policy` on the stage after group expansion: `all`, `any`, or `quorum`. |
| Two modules claim the same artifact kind | Fail readiness and expose conflict diagnostics. |
| Agora is used as an accidental private delivery channel | Require explicit Agora-shaped recipient selectors and Agora publish policy. |
| Seed Directory lookup hides policy decisions | Keep Seed Directory as resolver input; local Artifact Delivery policy selects targets. |
| JSON-e Flow becomes an implicit generic artifact consumer | Allow JSON-e Flow only behind explicit acceptor declarations. |
| Early generic abstraction becomes too large | Start with Artifact Delivery-specific route tables; extract a generic primitive only after reuse is proven. |

## Resolved Implementation Decisions

1. The component-facing host capability is `artifact.delivery.send`.
2. Delivery may complete synchronously for fast plans, but the runtime has a
   ledger from the beginning and may return `202 accepted` for longer plans.
   The response carries a `delivery/id`, and the sender can query status by
   that id.
3. MVP group use is route-driven. Components should use `route/ref` for
   operator-owned group routes; inline groups can remain test-only or later
   surface area.
4. MVP user-defined groups are static local config groups only.
5. `agora-default` accepts already-formed `agora-record.v1` first. Host-side
   wrapping of arbitrary domain payloads is a later explicit adapter, not hidden
   behavior.
6. Concrete `target/node-ids` in outbound allows are optional. If present, they
   restrict the resolved concrete node targets.
7. Supervised middleware module reports may request outbound allows, but only
   effective host config can approve them.
8. JSON-e Flow can be an inbound acceptor only through explicit
   instance/template-bound acceptor configuration. The MVP in-process adapter is
   pure; flows with host capability calls are rejected at daemon startup.
9. Multiple adapters may support the same selector class, but adapter selection
   must be explicit in route config or deterministic by priority. The default
   direct `node` adapter is INAC/WSS; Matrix mailbox is an explicit
   store-and-forward fallback stage.
10. Route refs are stable names; route versions live inside route definitions,
    and the ledger stores the expanded normalized plan used by each delivery.
11. Capability routing entered after the initial AD MVP as a host-composed
    resolver layer. `capability-first` and `capability-many` are recipient
    selectors, not transport adapters: Seed Directory and local policy resolve
    candidates, then AD still performs outbound authorization, deduplication,
    stage planning, and adapter selection. Static `agora-default` remains valid
    when the operator wants a fixed local/federated Agora route.
12. The delivery ledger is required even for synchronous successes.
13. Missing transport-specific selector parameters, such as `node` without
    `node/id`, fail validation/resolution and never imply fallback to Agora.
14. In-process acceptors and supervised channel acceptors are declared in the same
    effective config/route table shape so operator visibility does not depend on
    runtime placement.

## Resolved Implementation Decisions

1. Observer hooks are allowed only as read-only, metadata-only observers outside
   the authoritative acceptor path. Observer failures are logged and counted but
   never change the delivery or admission result.
2. Lower-level WSS zero-copy is not implemented without profiling evidence. The
   runtime records materialization counts, materialized bytes, materialization
   time, source class (`inline` / `file-backed`), stream chunk counts and
   transport payload bytes so the next optimization decision is data-led.
3. Generic object-store indirect delivery is implemented for the hard-MVP path:
   HTTP fetch is token-bound, ref-bound, TTL-bound and digest/size verified;
   Matrix mailbox remains the sealed control carrier for the pointer and token
   metadata.

## Finite custody owner checkpoint (2026-11-04)

[P084-014/015](../../40-proposals/084-sensorium-web-observation-connector.md#web-original-custody)
adds a finite owner lifecycle alongside delivery. The pure state/release law lives
in Node `artifact-delivery-core::custody`; `artifact-delivery::custody` owns S028
facts in the existing ledger, reservations before payload staging, one-use host
transfer consumption with claim commit, monotonic owner time, atomic mixed-claim
holds and managed cleanup. Old objects retain monotonic legacy interest.
`artifact-custody-policy.v1` is complete, inactive by default and bound to a P091
resolution. See Node `artifact-delivery/src/custody/README.md` for the exact
implementation boundary. This owner checkpoint does not qualify fetch/handoff,
Harvester review, preview/sign or publication v3, and does not adopt production.
The composed milestone and broader P084/P015 remain open.

## Next Actions

1. Use profiling counters from operator/status snapshots to decide whether a
   lower-level zero-copy WebSocket frame split is worth adding beyond the
   authenticated application-frame carrier.
2. Keep Matrix media deferred; prefer the generic object-store path for payloads
   that outgrow the current Matrix mailbox sealed chunk carrier.

## Related Capability Data

- `023-artifact-delivery-caps.edn`

## Participant reply handoff (DOK-11 candidate)

For [P015-018 BM06–BM08](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#acceptance)
require S017 to check the current delegated invitation before each
admission. Resolve the original applicant partition from the authorized
reply. Keep the phase-specific ID, digest, caller and original deadline
through retry. A consumed invitation cannot stand in for an AD receipt.
After lost results distinguish retained, proven absent and unknown.
Order admission against withdrawal. In BM07 a stop after INAC
consumption and before the AD commit preserves the spent invitation
and prevents admission. A prior AD commit survives the stop.
No second queue, operator fallback or automatic replacement envelope.

## Whisper epoch handoff (DOK-01 r1) {#whisper-epoch-handoff-dok-01-candidate}

For [EC04–05](../../40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#use)
retry only the admitted bytes and delivery identity within their
original limits. Recheck the authorized route, actor and applicable
epoch at emission and resume. A missing reply allows recovery of
the earlier outcome. A new grant cannot revive a queued write.
Probe lost acknowledgement during the DOK-02 family migration.
Measure both directions separately under DOK-03/04.

The [DOK-04 timing candidate](../../40-proposals/015-nym-certificates-and-renewal-baseline/accountable-release-window.md#planning)
charges queueing, dispatch and actual retrieval to the protected
return deadline. Report delivery to the receiving boundary separately
from a sender acknowledgement. Repeat TW03 after a lost reply.

## Accountable Whisper route admission (DOK-03 candidate) {#whisper-routes}

Apply the proposed [S010-001 checks](../010-anon/whisper-accountable-routes.md#admission)
before accepting the expanded plan, at transmission and on resume.
Require current evidence for the intended purpose and the authorized
return. Keep AD delivery and receiver admission identities local.
The host must be able to enforce both replay and deletion limits
on each leg. If either is impossible, withhold that profile.
Neither a private-safe adapter nor a participant bootstrap mandate
alone establishes the required route. Test WR01–WR04 and WR07–WR08
with missing authority, equivalent retry and attempted fallback.
No new transport or change to existing plan bytes follows here.
Use current scheduled evidence for remote legs before enqueue.
Check the material distributed with the public cohort locally.
The distributor cannot grant a route. Do not contact a controller
to fill a gap. Test WR05 with missing route evidence and intact
status, then with those conditions reversed. In WR08 check
selective interruption at each private handoff even if public
distribution succeeds. Require both independent scheduled
public fetches. In WR07 reject a pair under shared control
including emergency or backup access. Loss on one admitted
path permits use of a timely, verified copy on the other
absent a verified conflict. The pair grants no extra
AD destination, duplicate private send or direct retry.
Recheck after restore. A missing return binding or stale intermediary
record permits no direct discovery probe. Account for the interval
from each activation to its exclusive end through pickup.

## Private exchange format changes (DOK-02 candidate) {#exchange-families}

For [P015-013 recovery](../../40-proposals/015-nym-certificates-and-renewal-baseline/private-exchange-families.md#transition)
look up the original submitting component and artifact identity.
Keep the phase reference independent of a successor format revision.
The caller cannot retry a lost response by switching components or
renaming a historical artifact. Keep receiver admission separate.
Exercise XF05–XF06 across restart, writer handover and retirement,
including settlement against the complete ADC history. A PEX key
offer alone reserves no transport identity. No change to historical
AD identifiers or live grant checks follows from reader deployment.

For successor private routes, keep the operation-specific name and
invitation within the authorized endpoints. Require independent
opaque names and adjacent authority per hop. Preserve each identity
through its retries. Compare A's visible names, classes, sizes and
grants in XF07 and WR01 before admitting the adapter. The receiver
still checks all applicable old and new slots under one order.

## Planned Whisper Embargo Execution Consumer

[P013-PEX-001](../../40-proposals/013-whisper-social-signal-exchange.md#private-exchange-tracker)
qualifies the private carrier; [P013-ADC-005](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#author-disclosure-conditions)
owns the immutable release intent, authority commit and executor journal. AD
receives the final receipt-bearing envelope as frozen bytes with one delivery id.
It neither counts sources nor re-evaluates the author's domain consent. Its own
recipient/transport authority, expiry and resource checks still apply: a commit
receipt is not a transport capability.

Reuse existing submission, status/readback and phase recovery. Unknown delivery
outcome never proves no submission. Abandonment requires authoritative absence;
it leaves the logical release slot consumed. The protected-holder union includes
a separately named counting authority, but transport budget never admits a new
holder. PEX-001 and ADC-005 acceptance cover recipient refusal, lost reply,
restart before submission and exact-byte/id replay, without a new AD retry owner.

### Case commitment reuse (LLR-006, 2026-11-02)

The detached Whisper manifest producer consumes the same typed case preparation as
ordinary SignalPreview. It does not invent a continuity-key digest. Commitment
exposure precedes signed bytes, and later P035 admission is a separate fact.
LLR-006 qualifies this producer composition with a disclosed synthetic v2
certificate; it does not qualify the ADC runtime or its transport. Detached
anchors retain the receipt's witness reliance and omit the private record id.


### Versioned capture composition (2026-11-04, in progress)

The host-local finite path now uses `http.fetch.bounded.v2`,
`http.fetch.bounded.capture.read` and `artifact.delivery.retain.v2`. Acquisition
creates an AD transfer intent before file publication. Extraction reads do not
consume retain authority. Retain accepts bounded inline representations or exact
host transfers, commits one claim-specific owner-time receipt, and preserves the
first result after response loss/session rotation. The P084 source journal
coordinates both claims before handoff; it does not duplicate payloads or start a
second journal. Independent-package admission and the explicit distribution
Sensorium launch pin share current channel witness resolution. The three new ports explicitly select `host-configured-live-session` and its
separate `CurrentCallerAdmission`; the old signed-package target is unchanged.
The current caller proof grants no launch or scheduler authority and does not
replace a failed package guard. This adds no ambient object-read, delivery,
signer or publication authority. Composed v3
qualification remains open.

### Inactive restart preserves custody

New timed grants remain opt-in. Once AD has recorded owner history, startup
reattaches that owner even with inactive policy, preserving old terms, read
fences, legacy interests and expiry. The read-only attachment probe creates
nothing for a fresh inactive store. An identity marker without source history
refuses as unknown/corrupt ownership rather than promoting managed files to
legacy. Node's controlled restart tests cover old reads, blocked aliases,
unchanged claims, refused new retain/extension/holds and missing history; these
are component regressions, not the composed milestone qualification.

### Reviewed material custody continuation (2026-11-05)

AD owns original bytes, durable write intents, exact per-claim idempotency,
one-use retain transfers, budgets, high-water observed time, finite tombstones
and atomic publication holds. The daemon only authenticates, resolves P091 policy
and wires existing owners. Explicit batch extension commits all exact claim
generations and its execution receipt together; immutable retry results grant
no new horizon. New holds retain the current policy resolution and expire with
the preview within 900 seconds. A first-publication read checks existing holds
without acquiring or extending them.

Sensorium capture uses host transfers for originals and the existing source
journal for its original/representation handoff. Harvester review records which
claim generations were approved. Extensions require a new review; expiry cannot
be repaired by restart, 304 or implicit reacquisition. Historical legacy interests
remain monotonic and do not satisfy this stronger profile. See the Node
`artifact-delivery/src/custody/README.md` and `daemon/docs/HARVESTER-REVIEW.md`
for current implementation boundaries. The composed quota, fault, privacy and
publication qualification remains open.


A separately qualified deterministic process run now binds both original and
representation claims, their immutable retain results and unchanged terms after
restart to the exact Harvester review. This supplies scoped custody/replay
evidence, without native ENOSPC, quota or publication-hold qualification. The
separate campaign gate reports the missing obligations explicitly. See
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-COMPOSED-REVIEW-20261105.md`.

### Native custody I/O prerequisite (2026-11-06)

The ordinary AD owner now has a scoped, fresh APFS qualification for payload-write
ENOSPC (numeric errno 28), observed process death after publication/before claim
commit and a distinct controlled SQLite abort (1811). Independent original and
exact-copy readers preserve baseline bytes, same-intent recovery and immutable
retry terms; no interrupted managed object becomes legacy. The collector uses a
bounded private filesystem and detaches its exact image.

This qualifies only that local I/O prerequisite. Quota/hold saturation, power
loss, composed signed publication/privacy and the complete two-backend campaign
remain separate. At that standalone checkpoint the three native cases had not
yet been credited by the P084 campaign reader. Earlier refusals and their
evidence remain unchanged. See
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-NATIVE-CUSTODY-20261106.md` for pins,
controls, custody review and the remaining qualification boundary.

### Native campaign composition and expiry checkpoint (2026-11-06)

The current P084 reader now explicitly credits the three original native
fault/recovery requirements. Fresh actual-clock expiry/reobservation acceptance
also checks unchanged old claim terms, no revival across restart and four exact
old/new original/representation claims. It grants no automatic extension or
publication hold. Together with fresh local review and component inputs, the
campaign verifies 18/131 requirements with 113 missing. Atomic holds, quota/load,
remaining faults and signed two-backend qualification remain open. See
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-NATIVE-EXPIRY-CAMPAIGN-20261106.md`.

### Issuer authority prerequisite checkpoint (2026-11-06)

The fresh ordinary encrypted-owner attempt reached full issuance request v2 but
refused before a terminal certificate. Separate bootstrap-v2 root authority now
preserves the original v1 signed scope. AD transport admission, local consent,
council certification and P082 recipient authorization remain independent; the
correction grants no publication or raw-original read. Component regressions
pass, while the new ordinary exchange and full signed two-backend qualification
remain open. The historical 18/131 campaign result is not relabelled for changed
runtime/schema bytes. See
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-ISSUER-AUTHORITY-20261106.md`.

### First ordinary v3 certificate checkpoint (2026-11-06)

A fresh ordinary encrypted-owner fixture has issued a v3 certificate over all
four exact TLS/AD phases using separately signed bootstrap-v2 authority.
Independent native inspection verifies `A/issue` and `A/reference-readback`.
Together with fresh same-source R/C/W7/native inputs, the campaign is now
20/131 verified with 111 missing; ordinary/optimized results agree. Original
reports/refusals remain preserved, with process inventory added only in a
separately bound derived view. No Whisper was signed or published.

A separate 128 MiB capacity observation stopped after 2479 retains with an
untyped host cause; a complete DB/WAL copy passes integrity checks. It grants
no load/recovery credit. Full signed SQLite/Synapse, all-producer window-end,
recipient/privacy and remaining load/fault qualification remains open. Existing
P084/P078 and dependent owner trackers stay in progress. This does not adopt
production or renew historical evidence. See
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-FIRST-ISSUANCE-20261106.md`.


### Scoped reviewed-v3 Matrix first pair (2026-11-07)

Fresh native AD qualification observes actual APFS ENOSPC, a published-file
crash and controlled database-abort recovery; original/copy ordinary/optimized
readers agree. Ordinary A/B publication also exercises custody at each producer's
own review owner. This does not award the unexecuted byte, capacity, mixed-hold,
clock, legacy or remaining controlled-fault matrix rows. The full milestone and
production policy adoption remain separate.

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

Ordinary public AD APIs own these policy facts and immutable old grant terms.
Atomic multi-claim holds, quota/clock/fault qualification remain open.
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

AD owns the observed transfer/claim/first-result transaction and immutable
retry result. Native holds, load, clock and legacy qualification remain open.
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

AD owns the distinct operator method; the native witness is not an HTTP
credential and no operator endpoint was added. Hold/clock/load/fault gates remain.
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

Actual host transfers and inline representations retain immutable first results and acquisition terms. Mixed authorship holds, saturation, native clock and remaining faults are still open.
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


### Ordinary cohort scope (2026-11-07)

R35 B transport delivers its key offer, but final owner admission records twelve busy refusals then expiry. Transport acceptance grants no certificate; retry preserves the original deadline. The two completed A/A2 producers remain separate facts.
The parent campaign, full Gates A/B and production adoption stay open.
See `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-ORDINARY-COHORT-20261107.md`.


### Receiver and closed-window checkpoint (2026-11-07)

Node runtime/capture `78911310` and Orbidocs `7a3a3b4f` independently re-execute
7/131 requirements (124 missing), identically with ordinary and optimized readers.
A issue, exact predecessor-bound A2 renew and B issue each publish reviewed v3
through the ordinary SQLite UI. C verifies one source across A/A2; actual A/B
reception produces a threshold and Room proposal after correcting the fixture's
effective exact consumer list. Operator status access is a separate authority
boundary from a supervised module's live channel.

The original R37 parent refuses during post-certificate-expiry S020 polling:
the selected D job is interrupted after 17231 ms against 9999 ms; its refresh
takes 14313 ms. This is not complete contribution-after-expiry qualification.
Separate 21 all-producer v2/v3 end-window refusals and a before-end-adopted,
after-end four-record C read pass native ordinary/optimized inspection. No failed
parent is relabelled, no historical runtime counts are added, and full Gates A/B
and production adoption remain open. A follow-up removes duplicate constructor
recovery in the existing single slot, preserving profile, capacity and media
guards; its native qualification remains open. Exact identities and limits:
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-RECEPTION-WINDOW-20261107.md`.


### Exact-renew readiness checkpoint (2026-11-08)

The runtime056 R38 parent remains refused: A publishes reviewed v3, while A2's
exact renew records busy admission followed by original-request expiry. No
complete C/D or post-certificate-expiry contribution follows. A Python fixture
prerequisite now binds A's actual predecessor and observes fresh S020 status
before preparing A2, without changing a prepared deadline or any owner lease.
All 566 regressions and six focused normal/optimized controls pass; native
qualification of this orchestration change is still open. The independent
runtime789 seven-of-131 subset is not transferred to a new source. Exact scope:
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-RENEW-READINESS-20261108.md`.


### Paused qualification checkpoint (2026-11-08)

R39 independently verifies 9/131 (122 missing) on retained runtime056 and
capture8b07, identically with ordinary/optimized readers. Exact A2 renew,
same-source and independent A/B reception, ordinary UI/receipts, all-producer
window refusals and historical C read pass. The complete post-certificate-expiry
proof correctly refuses: outer S020 success contains no-work and the retained
evaluation is stale. Unchanged public records do not establish that subclaim.
Work is paused at the owner's request; no new window or production adoption.
The original runtime and reader results remain unchanged. Resume basis:
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-RENEW-RECEPTION-20261108.md`.

### Fresh expiry checkpoint (2026-11-12)

The [P084 checkpoint](../../40-proposals/084-sensorium-web-observation-connector.md#fresh-expiry-checkpoint-2026-11-12) records the exact R47 source/window, independent expiry result and remaining qualification scope.
