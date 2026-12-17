# Capability Advertisement

`Capability Advertisement` is the Node-facing solution contract for communicating
what a peer can do right now, together with the passport-form evidence needed to
evaluate those claims without a Seed Directory lookup.

It is not a component. It is a protocol artifact and read-side presentation
boundary used by Nodes, Seed Directories, and future discovery or routing
surfaces.

## Purpose

The artifact answers:

> What capabilities does this Node present now, under which capability ids,
> wire-visible names, assertion kinds, and credentials?

It deliberately separates two layers:

- `capabilities/presented` — the passport-form assertions and credentials,
- `capabilities/core` — the compatibility and routing projection derived from
  presented capabilities.

The projection is useful for fast matching. The presented passport assertions
are the verification input.

## Scope

This solution document covers:

- direct Node-to-Node capability exchange after handshake,
- datagram-style or broadcast capability publication where a transport permits it,
- responses to explicit capability queries,
- Seed Directory registration payloads that include the Node's capability
  advertisement,
- and custom or sovereign capabilities using the passport capability-id
  namespace.

It does not define:

- capability-specific wire protocols,
- federation recommendation policy,
- revocation transport beyond using passport and revocation artifacts,
- implementation-local host capabilities such as `recovery.sign` or
  `catalog.local.query`.

## Contract

Based on:

- `doc/project/40-proposals/014-node-transport-and-discovery-mvp.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/50-requirements/requirements-006-node-networking-mvp.md`
- `doc/project/60-solutions/CAPABILITY-REGISTRY.en.md`

Related schemas:

- `capability-advertisement.v1`
- `capability-schema.v1`
- `capability-schema-present.v1`
- `capability-passport.v1`
- `capability-passport-revocation.v1`
- `node-advertisement.v1`
- `peer-handshake.v1`

## Implementation Stratification

The implementation should keep the same layered boundary as the protocol model:

| Layer | Responsibility |
|---|---|
| Protocol | wire structs, validation, deterministic signing input, and message-kind constants |
| Capability | presented-capability assembly, core projection, sovereign capability-id parsing, and `capability_id -> wire/name` mapping |
| Signer | node-self signing through `HostSigner` under `node.capability-advertisement.v1` |
| Network | encode/decode, schema-gated ingress/egress, Ed25519 sign/verify, and freshness checks |
| Schema store | resolving `schema/ref` to `capability-schema.v1` artifacts |
| Daemon | orchestration, local advertisement build, schema-present request handling, cache replacement, and lifecycle triggers |

Layer direction is strict. The protocol layer treats passport bodies as opaque
JSON; typed parsing, passport semantics, revocation, and local authority policy
belong above the wire-contract layer.

## Required Semantics

### Passport-Form Presentation

Every capability advertisement must carry `capabilities/presented`.

Each presented capability carries at least:

- `capability/id`
- `wire/name`
- `assertion/kind`
- `passport`

The `passport` field is the credential to verify. It may be a full
`capability-passport.v1` or a profile-compatible passport assertion accepted by
the relevant capability profile.

Receivers must verify the presented credential under:

- the capability profile,
- issuer or self-issued assertion rules,
- revocation state,
- and local policy.

The planned [P076-036 presentation slice](../../40-proposals/076-limited-messaging-grants-decision.md#p076-036-bounded-status-presentation-and-offline-acceptance)
reuses this verification boundary for V2 Messaging consent handoff, attaching the
existing signed issuance status when size and disclosure budgets permit. It does
not add status to every `capabilities/presented` assertion or broadcast private
proofs. Independently admitted roots, durable revocation knowledge and freshness
remain required. Its zero-status-fetch acceptance and sole tracker live in P076;
current advertisement implementation status does not qualify that planned path.

### Routing Projection

`capabilities/core` is retained as a projection for compatibility and routing.

It should be derivable from:

- `capabilities/presented[*].wire/name`

It must not be treated as the authoritative trust proof.

### Messaging Accept Advertisement

Nodes that accept inbound messaging publish `messaging.accept` with wire name
`app/messaging.accept` only while the supervised messaging service is enabled
and the inbound `message-envelope.v1` acceptor is ready. The advertisement is a
read-side routing signal, not the receive consent itself.

The advertised profile is tied to the canonical `messaging-receive@v1` receive
passport profile. It declares the route kinds that may receive messages and the
default delivery privacy of `private-direct`. Contact Catalog lookup consumers
may use `messaging.accept` to filter candidate nodes before sending a
`contact-request.v1`, but receivers still verify the presented
`messaging-receive` passport and local `contacts` policy at admission time.

### Assertion Kinds

The first assertion kinds are:

- `self-issued-passport`
- `issuer-passport`
- `federation-endorsed-passport`

`self-issued-passport` is sufficient for baseline protocol capabilities such as
`core/messaging` when local policy accepts self-issued claims.

`issuer-passport` is used when a capability profile requires another signer,
for example a sovereign operator or other accepted authority.

`federation-endorsed-passport` is used when the presented passport also carries
or references federation policy or endorsement material. The endorsement is a
policy input, not a replacement for the passport signature.

**Planned cutover.** With P014 and P104-013 verify the composite node
descriptor and signature on the fresh advertisement. Match the exact
[P024-014 scope](../../40-proposals/024-capability-passports-and-network-ledger-delegation.md#service-wire)
and supply it to [P025-013](../../40-proposals/025-seed-directory-as-capability-catalog.md#service-feed).
Use S006 for the separate official claim. Refuse mismatched node,
lineage, capability, passport digest and stale replays. A signed
advertisement alone cannot confer official status.
Preserve the complete signed passport on retry. Check
[SI01](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-implementation.md#acceptance)
with a renewed passport and a route-only change. Only the former
requires a new endorsement.
Supply [SJ01](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#acceptance)
with the original signed input, replacement and mismatched or stale
variants. In [SJ05](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#offers)
keep the original signed offers available across the mid-query
withdrawal. S031 rechecks use independently of advertisement
freshness. Exercise registration without making live P104-013
exchange a prerequisite of the offline run.

### Custom Capabilities

Custom capabilities should not invent unscoped global names.

They should use the same namespace as `capability-passport.v1`, including
identity-anchored forms such as:

- `audio-transcription@participant:did:key:z...` for an anchored compatibility
  claim that carries `capability/profile.compatible_with`,
- `~audio-transcription@participant:did:key:z...` for an anchored custom
  protocol that does not claim a global formal meaning for `audio-transcription`.

Their wire-visible projection uses:

- `sovereign/...`

with anchor reconstruction rules defined by the capability registry and Seed
Directory proposal.

The leading `~` remains in the canonical `capability/id`; it is not projected
into a separate wire prefix. A sovereign id without `~` is a compatibility
claim and should carry `capability/profile.compatible_with`. A sovereign id with
`~` is a custom protocol/scheme and should carry its own `schema/ref`.

### UI Presentation

Human-facing UI should display a capability by a short readable name, not by the
full `capability/id` string.

For identity-anchored custom capabilities, the UI should visibly mark that the
shown name is scoped or sovereign and make the full identifier available through
a link, copy action, pop-up hint, or detail drawer. The long identifier remains
the protocol identity of the capability; the short name is only the display
label.

### Capability Profile Metadata

A presented capability may include profile metadata for human display and
machine negotiation:

```json
{
  "capability/profile": {
    "display/name": "Audio transcription",
    "description": "Transcribes audio input into timestamped text segments.",
    "lang": "en",
    "doc/ref": "orbiplex:blob:sha256:...",
    "doc/url": "https://example.org/capabilities/audio-transcription",
    "schema/id": "urn:orbiplex:capability-profile:audio-transcription:v1",
    "schema/ref": "orbiplex:blob:sha256:...",
    "schema/media-type": "application/schema+json"
  }
}
```

`capability/profile` is metadata. It helps UI, negotiation, validation, and
operator inspection, but it does not replace `capability/id`, passport
verification, revocation checks, or local policy.

The same metadata may also appear inside `capability-passport.v1` as
`capability_profile`. When present in the passport, it is part of the signed
passport payload. When copied into `capability-advertisement.v1`, it is a
presentation summary.

`doc/url` is only a convenience mirror for humans. It must not be required for
protocol operation.

### Capability Schema Artifacts

Machine-readable capability schemas are represented as `capability-schema.v1`
artifacts.

The stable identity of the contract is:

- `schema/id`

The fetchable content-addressed reference is:

- `schema/ref`

The `schema/ref` should use an Orbiplex content address such as:

```text
orbiplex:blob:sha256:...
```

Receivers must treat `schema/ref` as the integrity anchor. A schema payload
fetched from any peer, cache, Seed Directory, or archivist surface is usable only
after its canonical content hashes to the advertised reference.

The first shape is:

```json
{
  "schema": "capability-schema.v1",
  "schema/id": "urn:orbiplex:capability-profile:audio-transcription:v1",
  "schema/ref": "orbiplex:blob:sha256:...",
  "schema/media-type": "application/schema+json",
  "capability/id": "~audio-transcription@participant:did:key:z...",
  "wire/name": "sovereign/audio-transcription",
  "display/name": "Audio transcription",
  "description": "Transcribes audio input into timestamped text segments.",
  "lang": "en",
  "doc/ref": "orbiplex:blob:sha256:...",
  "content": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "$id": "urn:orbiplex:capability-profile:audio-transcription:v1"
  },
  "published-at": "2026-04-12T10:00:00Z",
  "author/node-id": "node:did:key:z...",
  "author/participant-id": "participant:did:key:z...",
  "signature": {
    "alg": "ed25519",
    "value": "..."
  }
}
```

The schema artifact may describe:

- `scope` shape,
- request input shape,
- response output shape,
- expected error classes,
- retry and idempotency semantics,
- resource or artifact references used by the capability.

### Peer Message Kinds

Capability schema retrieval uses the existing authenticated Node-to-Node peer
message envelope. It does not require an HTTP URL.

Well-known message kinds:

| Message kind | Direction | Payload |
|---|---|---|
| `capability.schema.present.request` | requester -> provider | asks for one capability schema by `schema/ref` and optionally `schema/id` |
| `capability.schema.present.response` | provider -> requester | returns one `capability-schema-present.v1` payload containing a `capability-schema.v1` artifact or an error object |

Request payload:

```json
{
  "schema/ref": "orbiplex:blob:sha256:...",
  "schema/id": "urn:orbiplex:capability-profile:audio-transcription:v1",
  "accepted/media-types": [
    "application/schema+json"
  ]
}
```

Response payload:

```json
{
  "schema": "capability-schema-present.v1",
  "status": "ok",
  "artifact": {
    "schema": "capability-schema.v1"
  }
}
```

Error payload:

```json
{
  "schema": "capability-schema-present.v1",
  "status": "error",
  "error": {
    "kind": "schema-unavailable",
    "detail": "local node cannot present requested capability schema"
  }
}
```

Receivers should verify:

1. the peer session identity,
2. the response correlation id at the peer-message envelope layer,
3. the `capability-schema.v1` signature when present,
4. the content hash implied by `schema/ref`,
5. and local policy for the capability profile.

## Signing and Wire Invariants

Capability advertisements are node-self artifacts. They are signed by the Node
identity through the generic host signer, using the domain tag:

```text
node.capability-advertisement.v1
```

The signed bytes are the deterministic signing input for
`capability-advertisement.v1`: the signature-stripped payload encoded in the
canonical form used by the protocol crate, prefixed with the
`capability-advertisement.v1` domain separator. Nested passports are included in
that signed payload.

The following invariants are mandatory:

1. `capabilities/core` is derivable from
   `capabilities/presented[*].wire/name`; it is never an independent authority
   source.
2. `core/messaging` is present in both `capabilities/core` and
   `capabilities/presented`.
3. `node/id` in the advertisement matches the node-self signer identity.
4. `published-at` is checked against the ingress freshness window defined by
   the networking requirements.
5. Formal non-sovereign `capability/id` values must be registered and eligible
   in `capability-registry.v1`; unregistered or ineligible formal ids are rejected
   fail-closed. Sovereign/custom ids remain locally policy-gated.
6. `schema/ref` is an integrity anchor; fetched schema content is hash-verified
   before use.
7. The `capability_id -> wire/name` mapping mirrors the capability registry.

## Node Responsibilities

A Node that emits `capability-advertisement.v1` should:

- sign the advertisement with its Node identity,
- include a current `published-at`,
- include transport profiles currently exposed,
- include `core/messaging` as the minimal baseline wire projection,
- include a matching `capabilities/presented` entry for `core/messaging`,
- avoid advertising capabilities not currently routable or usable,
- keep `capabilities/core` synchronized with `capabilities/presented`,
- include enough passport material for the receiver to evaluate the claim
  without a Seed Directory lookup,
- serve any advertised `schema/ref` it can resolve through
  `capability.schema.present.request`, unless local policy intentionally
  withholds that schema.

## Receiver Responsibilities

A receiver should:

- validate the advertisement signature and freshness,
- treat `capabilities/core` as routing projection only,
- verify each relevant presented passport assertion before trusting it,
- apply local policy to decide whether self-issued, issuer-issued, or
  federation-endorsed assertions are acceptable,
- check revocation state for passport-backed capabilities when the profile
  requires revocation awareness,
- and tolerate unknown capability ids by ignoring or quarantining them rather
  than failing the entire peer relationship.

## Seed Directory Relationship

Seed Directory publication is optional for communicating capabilities.
The solution-level Seed Directory responsibilities are defined in
`doc/project/60-solutions/031-seed-directory/031-seed-directory.md`.

The same capability advertisement may be:

- exchanged directly after handshake,
- returned in response to a peer capability query,
- broadcast where the transport profile permits it,
- or embedded in `PUT /cap` registration payloads.

The Seed Directory indexes capabilities it accepts under its own policy. It is a
discovery and caching surface, not the only authority that makes a capability
claim visible.

## Hard-MVP Implementation Status

The Node implementation covers the hard-MVP baseline exchange:

- local advertisement assembly from passport-backed presented capabilities,
- routing projection derivation,
- HostSigner-backed node-self signing,
- schema-gated ingress and egress,
- outer signature verification,
- ingress freshness checks,
- schema-present request handling,
- monotonic cache replacement for peer advertisements,
- and Capability Registry-backed fail-closed admission for unregistered or
  ineligible advertised capability ids.

This is the `done` boundary for the hard-MVP `Capability Advertisement` solution:
receivers no longer treat loose capability labels as authority, advertisement
ingress and egress stay schema-gated, and Proposal 072 / Solution 037 supplies
the registry-backed fail-closed behavior for unregistered or ineligible formal
capability ids.

## Post-MVP Hardening Edges

The following edges are intentionally deferred hardening, not blockers for the
hard-MVP `done` status:

1. **Per-passport ingress verification.** The outer advertisement signature
   verifies the transport artifact. Each embedded passport still needs typed
   verification, delegated issuer proof handling when present, revocation
   checks, capability-profile authority checks, and receiver-local policy.
   The hard-MVP registry gate rejects unregistered or ineligible formal ids;
   richer passport quarantine and authority policy remain the next trust-policy
   layer.
2. **Pluggable schema store.** The current daemon-local schema lookup is a
   minimum store. A future store should key by `schema/ref`, optionally index by
   `schema/id`, and leave hash verification to the consumer so the store remains
   a dumb cache.
3. **Lifecycle-driven rebuilds.** Rebuild and re-sign on startup, relevant
   transport/config changes, newly accepted or removed passports, revocations
   invalidating presented passports, and delegated signer rotation that changes
   inline issuer-delegation proofs. Startup and local advertisement refresh are
   covered by the current runtime; passport/revocation/signer-rotation-triggered
   rebuilds are post-MVP lifecycle hardening.
4. **Reusable outbound schema retrieval.** The inbound
   `capability.schema.present.request` path exists; reusable client-side
   request/correlation/hash-verification helpers should be factored when a
   second caller needs them.
5. **Seed Directory reconciliation.** Direct peer advertisements remain the live
   presentation. Seed Directory `PUT /cap` and `GET /cap` flows are indexing and
   discovery surfaces, not trust anchors. The current registry-backed admission
   rule comes from Proposal 072 / Solution 037; later Seed Directory
   reconciliation must preserve the same local verification model rather than
   treating directory presence as trust.

## Consumes

- `capability-passport.v1`
- `capability-schema.v1`
- `capability-schema-present.v1`
- `capability-passport-revocation.v1`
- `peer-handshake.v1`
- `node-advertisement.v1`

## Produces

- `capability-advertisement.v1`
- `capability-schema.v1`
- `capability-schema-present.v1`

## Local Guidance Is Not Federated Discovery

[P072's planned local catalog](../../40-proposals/072-capability-registry.md#planned-local-capability-guidance-and-controller-discovery)
reuses this solution's `description`, `lang`, `doc/ref` and schema-reference
vocabulary, not its federation acquisition path. Effective guidance needs its
own digest: `schema/ref` binds schema content, not every changing profile field.

The first slice is local list/describe and one controller continuation.
It neither advertises capabilities nor fetches remote schemas/documents,
publishes Passports or queries Seed Directory. `doc/url` is not an automatic
fetch instruction. P072-GUIDE-003 owns the no-network-fallback proof.
Federated extension remains separately designed and qualified under P024/P025;
this note does not promote their unfinished schema-acquisition work.

## Notes

This solution keeps the core small:

- capability identifiers live in the passport namespace,
- advertisements provide the live presentation,
- Seed Directory provides optional indexing,
- and consumers retain local policy authority over trust.

### Bounded Messaging presentation

P076-036 extends only the direct authenticated Messaging receive-consent handoff
with `capability-passport-present.v2` and optional signed status. It does not widen
advertisement, settlement or generic dispatch authority. V1 request responses
remain unchanged. A verified observation is an input to later current
authorization, not a durable authorization result.

[P076-037](../../40-proposals/076-limited-messaging-grants-decision.md#p076-037-status-acquisition-policy-and-contact-renewal)
adds a separate exact-passport V2 renewal request on the established peer
request/response pair. It is bound to the original handoff peer and local
disclosure decision; it does not extend advertisements or V1 requests.

The pre-release direct-handoff contract requires a receiver supporting V2 even
when the status is omitted. Older V1-only receivers refuse the carrier; mixed
version negotiation is outside this gate. A focused compatibility-contract test
models that V1 Schema Gate refusal without claiming an old-binary runtime run.
Observed/deferred/refused outcomes are inspectable separately from transport
handling, including typed warnings and local metadata-only observation receipts.

### P076-038 qualification checkpoint — 2026-10-28

P076-038 qualified the bounded V2 Messaging presentation and peer-renewal path
across two physical hosts. Presented material supplies verification inputs;
independent expected subject/route context and local root admission remain
consumer responsibilities. No generic advertisement carrier or trust admission
was added. See P076-038 and
`node:docs/audits/ACCEPTANCE-P076-038-2026-10-28.md` for source pins and evidence.
