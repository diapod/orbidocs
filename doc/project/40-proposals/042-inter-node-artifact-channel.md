# Proposal 042: Inter-Node Artifact Channel (F2F Memarium Exchange)

Based on:
- `doc/project/40-proposals/002-comm-protocol.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/40-proposals/027-middleware-peer-message-dispatch.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`
- `doc/project/40-proposals/036-memarium.md`
- `doc/project/40-proposals/039-crisis-space-seed-v1.md`
- `doc/project/40-proposals/040-custodial-redelivery-and-tombstones.md`
- `doc/project/40-proposals/041-agora-ingest-attestation.md`

## Status

Accepted

## Date

2026-04-17

## Executive Summary

Several existing proposals describe **direct node-to-node exchange** of
signed artefacts, each from its own angle:

- proposal 013 §Distribution names direct exchange as the second
  distribution surface for whispers,
- proposal 040 §3 defines a custody handshake whose final step is a
  `Transfer` addressed either to an Agora ingest surface **or to a
  memarium-to-memarium transfer endpoint**,
- proposal 036 Next Action #12 promises such an endpoint,
- proposal 039 (crisis seed) and proposal 025 (seed directory) both
  imply situations in which two nodes would benefit from passing an
  artifact without going through a public relay.

None of these individually defines the channel. This proposal
consolidates them into a single first-class, reusable surface: the
**Inter-Node Artifact Channel (INAC)** — a peer-to-peer,
capability-gated, three-operation protocol for exchanging byte-identical
artefacts between two Orbiplex nodes.

The channel is **orthogonal to Agora**: Agora is a topic-addressed
publication substrate with public observability; INAC is a direct
addressed exchange with no substrate and no public index. Both carry the
same byte-identical envelopes, so an artefact may move from one to the
other without re-signing.

The channel is **generic**. Its baseline carries two artefact shapes —
`agora-record.v1` (for records that already live, or could live, on
Agora) and `memarium-blob.v1` (for generic Memarium-native custody
payloads). Additional kinds are admitted through the host-owned
Artifact Delivery inbound acceptor table rather than through an INAC
middleware chain. See
`doc/project/60-solutions/023-artifact-delivery/023-artifact-delivery.md`.

## Context and Problem Statement

### What is scattered today

1. **Transport exists** (proposal 002: WSS over 443, Ed25519 identity,
   profiles `CORP_COMPLIANT`, `E2E_PREFERRED`, `E2E_REQUIRED`).
2. **Peer dispatch exists** (proposal 027: `PeerMessageChain` pipeline
   with in-process handlers and supervised sidecars, registration via
   `input_chains` in `middleware-module-report`).
3. **A canonical wire format exists** (proposal 035: `agora-record.v1`
   envelope, JCS-canonicalized, `record/id = sha256(canonical_bytes)`,
   signed in the `agora.record.v1` domain).
4. **Authorization primitives exist** (proposal 024: capability
   passports; proposal 041: attestation-gate as reusable ingress
   authorization primitive).
5. **Local authoritative storage exists** (proposal 036: Memarium, with
   default indefinite self-custody per proposal 040 §4).

What does **not** exist as a first-class artifact:

- a named contract for the wire operations that move artefacts between
  two nodes without a public relay,
- a unified position on which authorization source applies in which
  situation (passport vs invitation vs whitelist vs attestation),
- a single definition of how `memarium-blob.v1` relates to
  `agora-record.v1` on the wire,
- an extensibility model answering the question: *should the channel
  accept only a closed set of known artefact kinds, or any kind that
  both nodes understand?*

### Five motivating use cases

This proposal must serve all of the following without requiring a
separate transport for each:

1. **F2F distribution of opinions and whispers** — alternative to Agora
   when `disclosure/scope = "private-correlation"`, when no Agora relay
   satisfies the requested anonymity posture, or when the participants
   prefer a decentralized non-public path. A node that holds a private
   whisper may also offer it to a trusted peer by topic-class hint; the
   peer decides whether to request the artefact.
2. **Crisis notification** — rapid fan-out of
   `crisis-space-seed-v1` artefacts (proposal 039) to a pre-arranged
   neighbour set without waiting for a public relay round-trip.
3. **Custody assistance** — realizing the Transfer step of proposal
   040 §3 for memarium-native blobs (the endpoint that §3 step 3
   references).
4. **Instant participant-to-participant direct exchange** — low-latency
   carrying of signed artefacts between two participants who share a
   trust relationship (F2F), without placing a copy on any substrate.
5. **Passport exchange as an alternative to Seed Directory** — handing a
   `capability-passport.v1` directly, especially for narrow-scope
   passports or for passports not yet ready for catalog publication
   (proposal 025).

## Decision

### 1. Scope and position in the stack

INAC is a **peer-level artefact exchange protocol**, layered **above**
the peer transport (002) and **parallel** to the peer message dispatch
pipeline (027). It is **not** a new transport. It reuses:

- node-to-node WSS session and node identity from proposal 002,
- the `PeerMessageChain` / supervised-sidecar dispatch model from
  proposal 027 (INAC operations are peer messages with a dedicated
  `msg` kind),
- the attestation-gate reusable primitive from proposal 041 for
  ingress authorization decisions,
- the capability-passport format from proposal 024 as the baseline
  authorization artifact.

INAC is **not** a publication surface. There is no topic index, no
public enumeration, no per-topic digest; observability belongs to each
endpoint's Memarium, not to a shared substrate.

INAC MAY carry an offer/request/transfer flow for any signed artefact
that both peers are authorized to exchange, regardless of where the
artefact originated. The offer is a bounded discovery hint, not the
artefact itself. For private whispers, the offer should carry only coarse
topic and policy metadata needed for recipient-side decisioning; the
request and transfer proceed only if the receiver's default policy,
operator approval, or configured advisory automation accepts the offer.

### 2. Artefact shapes

Two baseline shapes are recognized. Both are signed, content-addressed,
and byte-identical across distribution surfaces.

#### 2.1 `agora-record.v1`

Defined in proposal 035. Carried **unchanged**. The receiver can:

- verify the envelope locally (JCS + `record/id` recompute + signature
  check in `agora.record.v1` domain),
- store it in Memarium byte-identically,
- later re-ship it to Agora under the redelivery flow (proposal 040),
  because the signature and `record/id` remain valid.

Use this shape whenever the artefact is one that lives, or could live,
on Agora (opinions, whispers, service offers, workflow templates, etc.).

#### 2.2 `memarium-blob.v1`

A new generic envelope for Memarium-native artefacts that are not
structured as Agora records — e.g. action-trace archives, raw
attachments, encrypted personal notes, backup bundles, signed passports
being handed over out-of-band, crisis seed payloads that are not yet
promoted to an Agora record kind.

Minimum required fields (draft; details deferred to the schema file):

- `schema`: constant `"memarium-blob.v1"`.
- `blob/id`: `sha256` of `canonical_bytes(envelope_without_signature)`
  (JCS canonicalization identical to `agora-record.v1`).
- `blob/content-type`: IANA-style media type or Orbiplex-registered
  kind label; receiver uses this to dispatch to a handler.
- `blob/payload`: either inline (base64, only for small payloads under
  a declared size ceiling) or a content-addressed reference
  `sha256:…` to a side-loaded **binary-frame stream** on the same WSS
  session (see §3.4). Inline is reserved for tiny control-plane
  payloads (e.g. a passport handoff); any payload above the ceiling
  MUST use the binary-frame path.
- `blob/encryption`: `none` | `{algorithm, key-ref}`. If not `none`,
  the custodian rule from proposal 040 §3 applies: byte custodian, not
  reader.
- `author/participant-id`: same grammar as `agora-record.v1`, accepting
  `participant:did:key:…` and `nym:did:key:…` (proposal 015).
- `authored-at`: RFC-3339.
- `signature`: Ed25519 over canonical bytes, signing domain
  `memarium.blob.v1`.
- optional `author/attestation-ref` (proposal 041),
  `author/nym-certificate-ref` (proposal 015),
  `author/passport-ref` (proposal 024).

Rationale for a separate schema rather than reusing
`agora-record.v1`:

- `agora-record.v1` couples the envelope to Agora's topic/subject
  model (`topic/key`, `subject/kind`, `subject/id`), which is
  meaningless for most Memarium-native blobs,
- a separate signing domain (`memarium.blob.v1`) prevents
  cross-domain signature replay,
- the two can still live inside the same INAC control message by
  polymorphism on `schema`.

### 3. Three operations

INAC is a three-operation protocol. Each operation travels as a peer
message through the `PeerMessageChain` (proposal 027) with a new `msg`
kind `inac.v1`.

#### 3.1 `offer`

Unsolicited or negotiated advertisement: *"I have this artefact, do you
want it?"*

Request carries:

- `op`: `"offer"`,
- `artifact/schema` (e.g. `agora-record.v1`),
- `artifact/id` (`record/id` or `blob/id`),
- `artifact/content-type` (for blobs),
- `artifact/size-bytes`,
- optional `reason`: free-form tag from a small vocabulary
  (`custody`, `redelivery`, `crisis`, `whisper-direct`,
  `passport-handoff`, `gossip`, `other`),
- optional `invitation-ref`: opaque token received out-of-band from
  the recipient authorizing this offer.

Response is one of:

- `accept` — the receiver wants the artefact; a follow-up `push` or
  `request` is expected,
- `decline` — not now; optional structured `reason` from a shared
  vocabulary (`already-have`, `kind-not-supported`, `policy-refuse`,
  `quota-exceeded`, `rate-limited`, `unauthenticated`,
  `attestation-insufficient`, `content-type-blocked`,
  `encryption-mismatch`, `other`),
- `defer` — try again later with a `retry-after-secs` hint.

`offer` carries metadata without the payload. Its identifier may reveal
which public record is involved. Apply the [copy disclosure checks](#f2f-views)
before sending it. It MAY be throttled but SHOULD NOT require
full authentication; the attestation-gate applies with an `offer` budget
distinct from the `push` budget. The proposed
[direct-copy profile](#f2f-publications) requires authenticated offers
and separate evidence of receiver support.

#### 3.2 `request`

Pull from the other side: *"please send me the artefact with this
id"* or *"please send me artefacts matching this filter from your
own archives"*.

Request carries:

- `op`: `"request"`,
- either `artifact/id` (exact pull) **or** `filter` (bounded
  selector: author-scoped, topic-scoped, kind-scoped, time-range;
  grammar reuses the selectors from proposal 035 §8 where they
  already exist),
- optional `max-artifacts`, `max-bytes`,
- optional `capability-passport-ref` authorizing the filter-scoped
  read (required for any filter that reaches beyond the requester's
  own authored set).

Response is one of:

- `push` with the payload (inline `memarium-blob.v1` or
  `agora-record.v1`),
- `decline` with a reason from the shared vocabulary,
- `partial` with a hint about why the response is truncated
  (`quota-exceeded`, `attestation-insufficient-for-some`, etc.).

`request` MUST be authorized. Default: only the artefact's own author
MAY `request` by `artifact/id` without further capability. Any other
requester MUST present a capability passport (proposal 024) whose
scope covers the requested artefact. Custody-passport-bearing
requesters MAY pull within their custody scope. For §9 the
[direct-copy return contract](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return)
requires independent authority even for the author. A custody push
passport cannot authorize a pull.

#### 3.3 `push`

Delivery: *"here is the artefact, as authorized"*.

Request carries:

- `op`: `"push"`,
- `artifact`: the full envelope (`agora-record.v1` or
  `memarium-blob.v1` or other registered kind),
- `authorization`: one of:
  - `custody-passport`: a `capability-passport.v1` with
    `capability_id = "memarium.custody"` whose scope authorizes this
    push (the proposal 040 §3 custody flow),
  - `invitation-token`: a short-lived token previously issued by
    the receiver (for crisis fan-out, whisper direct exchange,
    pre-arranged peer sets),
  - `own-artifact`: the pushing node is the author of the
    artefact; receiver policy decides whether own-artifact pushes
    are accepted (typically yes for known peers, no for
    strangers),
  - `attestation-only`: no passport; relies entirely on the
    receiver's attestation-gate (proposal 041) to decide.
- optional `correlation-ref` to a prior `offer` or `request` in the
  same session.

Response is one of:

- `ingested`: artefact is in receiver's Memarium (or their chosen
  storage target),
- `already-present`: content-addressed dedup (`record/id` or
  `blob/id`) shows the receiver already has it; treated as success
  for the pusher's bookkeeping,
- `refused`: with a reason from the shared vocabulary (the same set
  as proposal 041 §6 refusal codes, extended with
  `encryption-mismatch`, `content-type-blocked`, `storage-full`).

#### 3.4 Large payloads: binary-frame streaming

For any artefact whose serialized size exceeds the inline ceiling
(proposed default: 64 KiB; configurable per node, per peer, per kind),
the payload travels as a **separate binary-frame stream on the same
WSS session** rather than inline inside the control message.

Mechanism:

- the control message (`push` or `response-to-request`) carries the
  artefact envelope with `blob/payload = { ref: "sha256:…",
  size-bytes, stream-id }`,
- the `stream-id` is a short integer scoped to the WSS session;
  binary frames carrying chunks of the payload are tagged with this
  `stream-id` in their frame header,
- the receiver reassembles the stream, recomputes `sha256` over the
  concatenated bytes, and MUST refuse the artefact with
  `content-hash-mismatch` if the recomputed digest does not match
  the `ref`,
- the `agora-record.v1` envelope's own signature still covers the
  canonical bytes of the envelope; the binary-framed payload is
  content-addressed separately through the `blob/payload.ref`,
- an authorized peer MAY cancel a stream mid-flight with an abort
  control frame; this does not invalidate the authorizing passport
  or invitation.

Why binary frames rather than inline base64:

- avoids the ~33% base64 overhead on hot paths like custody transfer
  and crisis payload fan-out,
- avoids buffering the entire payload in a single JSON control
  message (memory pressure, head-of-line blocking on the control
  plane),
- keeps the control plane cheap to audit and log (control messages
  stay small even when payloads are large),
- reuses the WSS session that the peer has already authenticated,
  without opening a parallel HTTPS range-read endpoint.

Why not a separate HTTPS range-read endpoint: it would require its
own authentication surface, its own proxy-compatibility story
(proposal 002), and a separate connection; keeping streaming on the
established WSS session avoids all three.

#### 3.5 Advisory locations and embedded-carrier hints

[Proposal 088](088-pull-based-artifact-acquisition.md) defines a future versioned
`artifact-location-advice.v1` extension for bounded plural location advice. The
extension does not change the primary payload contract:

- an `offer` or `push` still carries at most one authoritative inline,
  `artifact/ref`, or `artifact/href` location;
- `fallback-exact` links may name other locations expected to yield the same
  digest when the primary route fails;
- an `artifact-not-present` or `artifact-temporarily-unavailable` response may
  carry `alternate-exact` links;
- `related-artifact` links name separately identified artifacts and cannot
  satisfy the current request;
- a location may describe an exact resource or a parseable carrier containing an
  artifact candidate, but parser and selector authority remain local to the
  receiver;
- advice is attributed to the authenticated peer session, remains bounded and
  non-authoritative, and cannot register a source or trigger an unapproved fetch.

The concrete `inac-control.v1` revision, logical `inac:` URI grammar, refusal-code
additions, and negative fixtures are tracked by P088-023. They are not implemented
by the current V1 schema.

### 4. Extensibility: open Artifact Delivery acceptor registry,
capability-gated per peer

This was an explicit open question when the proposal was commissioned.
The answer: **open registry, not a closed enumeration**.

Rationale (stratified design from CLAUDE.md):

- a closed set couples the channel to today's artefact vocabulary and
  forces every new kind into a core-proposal amendment,
- Orbiplex already has declarative component registration through
  middleware module reports and effective host config; Artifact Delivery
  reuses that idiom for operator-visible inbound acceptor declarations,
- INAC itself does not need to understand every kind — it only needs to
  transfer byte-identical artifacts and feed the host-owned inbound
  admission path.

Model:

1. **Baseline kinds** are defined normatively in this proposal:
   - `agora-record.v1` (handled by the daemon's Agora-relay subsystem
     when present; absence of local Agora is an explicit handler-unavailable
     condition rather than an implicit Memarium fallback),
   - `memarium-blob.v1` (handled by Memarium directly after blob-id and
     signature verification). The current baseline acceptor requires
     `signature.key/public` and does not infer the signing key from
     `author/participant-id`; delegated blob signatures remain future work.
2. **Additional kinds** are registered as Artifact Delivery inbound
   acceptors. A supervised middleware module may request an acceptor
   through its module report, while an in-process component may declare
   the same acceptor through host/effective config. The registration says:
   *"this component is the authoritative admission surface for this
   schema/content-type class."*
   Domains may also register weaker `ArtifactAdmissionPreflight` hooks for the
   same schema/content-type class. A preflight can deny cheaply or attach
   diagnostic hints before payload resolution, but it cannot accept an artifact
   and cannot create domain state; a configured acceptor remains the only
   positive admission surface.
3. **Kind discovery at the peer level** happens inside `offer` and
   the optional INAC session handshake: an `offer` with a
   `schema` the receiver does not handle yields
   `decline { reason: kind-not-supported }`. A session-level
   handshake MAY enumerate supported kinds up front as an optimization,
   but enumeration is advisory; authoritative admission always happens
   per-operation through Artifact Delivery.
4. **Safety floor for unknown kinds.** A receiver confronted with a
   registered kind that has no local acceptor MUST refuse with
   `kind-not-supported` rather than storing opaque content; silent opaque
   storage would let pushers exploit the channel as a generic dead-drop.
   (Opaque storage of `memarium-blob.v1` is explicitly **allowed**
   because the blob envelope is itself the contract. Plaintext/private
   custody still requires explicit policy and is fail-closed by the baseline
   handler, including `blob/encryption = "none"` and descriptors with
   `algorithm = "none"`. The daemon selects a permitted local space
   under [S023](../60-solutions/023-artifact-delivery/023-artifact-delivery.md).
   This blob policy grants no right to ingest or read an Agora record.)

This design makes Artifact Delivery the shared extensible surface for
component-facing artifact send/admit declarations. INAC remains one
transport adapter under that surface.

### 5. Authorization: one gate, four sources

Every inbound INAC operation passes through the
**attestation-gate** primitive (proposal 041 §9). The gate decides
accept/refuse based on which of four authorization sources applies.
All three passport-based sources share the `capability-passport.v1`
format (proposal 024); they differ only in the `capability_id` and
in the scope fields the gate is required to enforce:

| Source | `capability_id` | Who uses it | Gate behaviour |
|---|---|---|---|
| **General capability passport** (024) | domain-specific (e.g. `memarium.read`, `whisper.receive`) | `request` with filter, `push` where the receiver's policy accepts a matching general passport | Verify passport signature, check scope covers the operation, check revocation. |
| **Custody passport** (040 §3) | `memarium.custody` | `push` for custody transfer | Same as general passport plus: enforce `max_bytes`, `max_records`, `duration` from the scope. |
| **Invitation passport** (this proposal) | `inac.invitation` | `push` / `request` with `invitation-ref`, crisis fan-out, whisper direct exchange, passport handoff | Verify passport signature and issuer (the inviter is the receiver, who signs a short-lived narrow-scope passport directed at a specific peer node id); check expiry, single-use consumption, scope match (`artifact/id` or `artifact/schema`). |
| **Attestation alone** (041 modes `passport` / `passport_scoped` / `layered` / `allowlist` / `open`) | — | `offer`, or `push` where the receiver's local policy permits unsolicited accept | Apply the receiver's per-kind ingest policy; budgets and rate limits are per-peer, not per-channel. |

All three passport variants flow through the **same**
`PassportResolutionCache` described in proposal 041 §9; INAC is a
consumer, not a separate authority. Unifying the invitation token as
a passport variant means:

- one verification path for signature, expiry, revocation,
- one cache for resolution,
- one lifecycle vocabulary in refusal codes (`…_unknown`,
  `…_expired`, `…_revoked`, `…_scope_mismatch`),
- one operator mental model ("everything that authorizes inbound
  operations is a passport with a `capability_id`").

The invitation variant's distinctive traits — short expiry, optional
single-use consumption, directed at a specific peer — are expressed
through the passport's scope fields, not through a separate
credential class.

Invitation delivery and human acceptance are intentionally separate
from the INAC wire gate. A generic user/operator notification queue may
deliver an invitation to a participant, nym, or operator and render
`Accept` / `Reject` actions in `/operator/notifications` or
`/admin/notifications`. Accepting issues the narrow `inac.invitation`
passport and creates a local contact projection for operator visibility;
rejecting records a local decision without granting authority. The local
contact is not authority and is not published to Seed Directory, Agora, or a
future Contact Catalog. INAC verifies the resulting inline passport on arrival
through the shared capability-binding authorization path.

Receiver-issued invitation passports are short-lived by policy. The current
daemon default is one hour, configurable as
`inac_peer_transport.invitation_passport_ttl_seconds`.
Accepting the same pending offer is idempotent and MUST NOT issue a new
passport after the offer is already accepted. Receivers SHOULD cap active
pending offers per remote node before creating operator notifications, so
`offer` cannot become an unbounded notification/ledger allocation channel.

For AD-generated INAC frames, `artifact/id` MAY be content-addressed and equal
to the descriptor `digest`. This is valid when the carried artifact has no
stable domain-level identifier; the digest remains the byte-identity proof used
by the INAC verifier.

**Whisper participant exception under review (DOK-11).**
For the [P015-018 candidate](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#selection),
route each pending reply to its exact participant owner. The general
operator notification, contact projection and default invitation lifetime
do not apply. Use the existing delegated one-use invitation and its
shorter bounds. Repeat the authority check on retry before AD admission.
Apply the unused-expiry generation check to a pending offer with an
issued child even if INAC acceptance was interrupted. Without a
child require a terminal non-signing record after step expiry.
Check the fence and unused generation again under the INAC writer.
A lost response never supplies that proof. Require fresh approval.
A stop after consumption but before AD admission prevents admission
and preserves consumption. Exercise both orders in BM07. Enforce the
[P015 limit at the offering peer](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#privacy)
on retained passports.

### 6. Privacy and observability differences from Agora

INAC is **not** a publication surface. Consequently:

- no per-topic digest and no per-author digest on the channel (those
  are Agora concerns, proposals 035 and 040),
- direct-only `agora-record.v1` topics MUST use `private/` under
  [P046](046-agora-topic-key-namespace-conventions.md). Agora rejects
  that namespace. A [direct copy](#f2f-publications) of an authorized
  public record keeps its signed public topic unchanged,
- no public enumeration endpoints,
- the fact that an artefact passed between two nodes is only
  observable to those two nodes (plus any lawful intercept mandated
  on the transport, which is a property of proposal 002, not of
  INAC),
- tombstones (proposal 040) do **not** apply to INAC; the channel
  has no shared substrate to "forget on behalf of". A node that
  refuses a `push` simply refuses; a node that later deletes from
  Memarium just deletes.

What INAC **does** give for observability:

- every accepted `push` produces a Memarium fact on the receiver
  side (proposal 036 §Facts),
- every sent `push` produces a Memarium fact on the sender side,
- every refusal emits a structured reason code; operators see their
  own refusal history but not the counterparty's acceptance history,
- the channel carries **no public digest**; an operator who wants to
  prove they received a particular `artifact/id` from a particular
  peer can produce their own Memarium-level audit trail.

### 7. Retention: receiver's Memarium policy

Once an INAC `push` is accepted, the artefact is **the receiver's
Memarium content**, subject entirely to the receiver's retention
policy (proposal 036):

- for custody-tagged artefacts, the passport's `duration` applies,
- for own-artefact artefacts, the default indefinite self-custody
  rule from proposal 040 §4 applies,
- for invitation-tokened artefacts (whispers, crisis notifications,
  passport handovers), the receiver's default space policy applies
  unless the token itself bounds retention,
- there is no inter-node retention convergence; two receivers of the
  same `push` MAY legitimately diverge on when they delete,
- the sender retains no claim over the receiver's copy beyond what
  was encoded in the authorizing artefact (passport or invitation
  token); there is no "right to be forgotten" channel primitive in
  INAC (that belongs to higher layers and policy, not to the wire).

### 8. How the five use cases map

| Use case | Operation(s) | Authorization | Artefact shape |
|---|---|---|---|
| F2F opinion / whisper distribution | `offer` → `accept` → `push`, or direct `push` on invitation | `invitation-token` or attestation-only | `agora-record.v1` (opinions, whispers) |
| Crisis notification | `push` to each member of the pre-arranged neighbour set | `invitation-token` issued when the neighbour set was formed | `agora-record.v1` (if crisis-space-seed has an Agora kind) or `memarium-blob.v1` |
| Custody assistance | `push` (the Transfer step of proposal 040 §3) | `custody-passport` (040 §3) | `agora-record.v1` for Agora-native records, `memarium-blob.v1` for native blobs |
| Instant direct F2F exchange | `offer` → `push`, or `request` → `push` | `invitation-token` or `own-artifact` | both |
| Passport exchange (alternative to Seed Directory) | `offer` → `push`, or direct `push` on invitation | `invitation-token` or attestation-only; **the pushed artefact is itself the passport** | `memarium-blob.v1` wrapping the `capability-passport.v1` |

For use case 5 specifically: unlike Seed Directory (025), which is a
catalog with enumeration and listing semantics, INAC hands a passport
**to one recipient** without publishing it. This is appropriate when
the passport's scope is narrow, the relationship is pre-existing, or
the holder does not want the passport to appear in any public catalog
before it has been used.

### 9. Direct copies of public records {#f2f-publications}

**Design frozen, revision 1, 2026-12-17.** The optional profile allows
a person to send a signed comment, opinion or public rumor to consenting
peers alongside publication on Agora. A friend can receive an independently
releasable copy even when the relay is unreachable. The accepted INAC
baseline is unchanged. This work adds no Alpha release dependency.

The [P042-F2F-001 admission baseline](042-inter-node-artifact-channel/f2f-admission-baseline.md#revision-1)
defines the admission rules and records the AD and INAC validation gaps.
The [tracker](#f2f-tracker) separates Schema Gate, implementation
and four-node qualification.

For the two reserved classes the profile narrows the generic rules
in §§3–5. Use location-free offers, authenticated inline pushes, exact
admission and owner-bound replay. Refuse oversize transfers before
sending bytes. Neither `already-present` by native ID nor an attestation
alone satisfies this profile.

The [P040-F2F-001 revision 1 matrix](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
narrows the usable grant combinations under that grammar. Require
inline ciphertext inside an inline sealed envelope. A generic V2 shape
pass grants no reserved-class authority. Keep independently authorized
[returns](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return) outside deposit
admission, generic blob storage and Messaging status queries.

**One author record, independently authorized destinations.** The
producer retains the exact approved bytes, digest, signature and `record/id`.
Direct sharing defaults off. Show the audience, purpose, disclosure risk
and time limit before approval. An outage never enables sharing. Preserve
topic, subject, parent and revision edges. A peer can be a forwarder.
Never infer authorship from the transport or publish the relationship.
The attestation-only route in §8 cannot establish direct-copy consent.

#### Implementation recommendations {#f2f-reuse}

For each task try configuration, then an existing request shape, then
composition of existing requests. Retain the smallest working fixture.
If these fail, record the input, expected effect, observed refusal or
missing guarantee and the owner of the gap. Extend only that boundary.
A working configuration closes the corresponding implementation need.
Do not add per-kind routing, another grant format or a new send API.

1. **Multiplex in [Artifact Delivery](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#f2f-delivery)
   first.** For compatible targets change an authorized `route/ref` or the
   inline `delivery/plan` of `artifact.delivery.send`. Exercise both with
   the same author buffer. A parallel stage requests both deliveries.
   Fallback would send the second copy only on failure. Keep the approved
   audience fixed even when a named route or group changes.
2. **Check compatibility before sending.** A single request needs the
   same payload bytes, schema, content type and compatible classification,
   release conditions, deadlines and retry constraints. If release requires
   prior relay observation, wait for that evidence before offering the
   copy. Require independent target grants, explicit support for local
   copies and isolation of failures. Check the
   [recipient bindings](065-local-relationship-layer/f2f-policy-baseline.md#snapshot)
   before AD deduplicates targets. Run the [P065 dispatch comparison](065-local-relationship-layer/f2f-policy-probes.md#dispatch)
   for matching terms, then with a prompt at B and a custody commitment
   at C. If one unresolved peer would block publication or retries
   cannot be isolated, submit separately authorized AD requests from
   the outset. Preserve the overall limits across calls.
   Never strip a required grant or weaken an egress rule to fit one call.
3. **Preserve [P035 publication intent](035-agora-topic-addressed-record-relay.md#publication-intent-and-destination-readback).**
   A named relay submission or room carrier binds its own destination.
   Keep that handoff and send the same inner author bytes separately to
   peers. Never forward the submission proof, intent key, private journal
   or recipient list. Reuse `FrozenAgoraPublication::public_author` only
   for supported ordinary records. Require family evidence for witnessed
   records or refuse. Never reconstruct author bytes from a projection.
4. **Reuse AD outcomes and recovery.** Keep independent results per target
   and purpose. A stage result, including `any` or `quorum`, cannot prove
   relay admission. A peer never counts toward relay coverage. Split a
   failed plan only with proof that nothing was emitted. Otherwise use
   retained AD outcomes and destination readback. Never resubmit the
   whole plan on partial failure. Reconcile an uncertain target
   through [readback](042-inter-node-artifact-channel/f2f-admission-baseline.md#evidence).
   If a debit or write remains unresolved, report it as unknown.
   Bind retries to the original intent, digest, recipient, target and
   purpose. Recheck authority before emission. No second scheduler,
   transport or signing service.
5. **Use one admission owner.** Reuse
   [INAC](../60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md#f2f-copies)
   offers, invitations and scoped passports. Bind copy purpose, recipient,
   transfer digest and limits to verified authority. Require positive support
   at both ends before transfer. A sender hint, allowlist or content type
   alone cannot authorize storage. Keep one authoritative AD acceptor per
   schema and content type. The [reserved peer classes](042-inter-node-artifact-channel/f2f-admission-baseline.md#admission)
   separate local receipt from relay submission. Require a verified
   metadata-only offer even with a passport. A legacy accept, generic
   wildcard or missing class must stop the peer leg before payload.
   Require the same authenticated session through emission. A change
   before emission requires a new offer. Never fall back to a local
   shortcut, stream or indirect delivery.
6. **Keep the copy local.** Use [P065](065-local-relationship-layer.md#f2f-policy)
   for selection and consent, [P040](040-custodial-redelivery-and-tombstones.md#f2f-custody)
   for custody and [P036](036-memarium.md#f2f-storage) for storage. Never
   call relay ingest on this branch, even on a node running Agora. The
   ordinary ingest path still fails without a relay. Verify readable
   records locally. Custody-only transfers use sealed bytes and their own
   descriptor, so they require separate AD submission.

The following [plan fragment](../../schemas/artifact-delivery-envelope.v1.schema.json)
tests multiplexing with a compatible ordinary relay and authorized peers.
It supplies neither the outer classification nor authority. The group
selector alone cannot carry individual custody passports. Bind
`agora-default` to D in the fixture. The named variant loads the same
stages from approved configuration and passes only `route/ref` inside
`delivery/plan`. A caller cannot supply both forms. Only use the group
variant when its resolved set matches the approved recipients.

```json
{
  "delivery/plan": {
    "stages": [{
      "stage/id": "distribute",
      "mode": "parallel",
      "targets": [
        {"selector/kind": "agora-default"},
        {"selector/kind": "group", "group/id": "friends"}
      ],
      "success/policy": "all"
    }]
  }
}
```

Alternatively configure the same stages under the example route
`f2f-distribute` and replace only the plan in that request.

```json
{"delivery/plan": {"route/ref": "f2f-distribute"}}
```

The caller can also supply the recipient list directly. For a fixture
where `friends` resolves to B and C, replace the inline stage's targets
with the following selectors. Substitute real node IDs and attach any
required `inac/authorization` to each node selector before submission.

```json
{
  "targets": [
    {"selector/kind": "agora-default"},
    {"selector/kind": "node", "node/id": "node:B"},
    {"selector/kind": "node", "node/id": "node:C"}
  ]
}
```

Compare all three resolved plans before any send. Preserve the
[approved bindings](042-inter-node-artifact-channel/f2f-admission-baseline.md#audience)
through dispatch. Use explicit targets when a dynamic resolver cannot
pin a group or attach each grant. Host policy bounds both configured
and caller-supplied targets. A route or group change
cannot expand a previously approved audience. Reusing the same record
in a new delivery requires its own authority.

##### Personal proof at identifier cutover {#f2f-proof}

Under [wire probe plan revision 1](042-inter-node-artifact-channel/f2f-wire-probes.md#revision-1)
preserve the [revision 1 grammar](042-inter-node-artifact-channel/f2f-admission-baseline.md#grammar)
and refusal controls. P042-F2F-006 must check the
[P024-F2F-002 profile](024-capability-passports-and-network-ledger-delegation.md#f2f-cutover)
separately before enabling it. Check the AD target, grant discriminator,
INAC mode, peer and recipient bindings together. Include the
`agora-destination` selector on the independent relay leg. Reject
mixed live credentials and unrecognized combinations without fallback.
Check payload compatibility separately. The [V1 blob](../../schemas/memarium-blob.v1.schema.json)
uses a `did:key` signer. Return that exact historical buffer only on
the authorized recovery path. Never treat its signature as live consent.
Keep new sealed deposits off after cutover until P036 and P042-F2F-006
verify a compatible signed envelope. Check readable records against
their own current family profile, including P104-023 for Agora.

Reuse the correlated WSS exchange. The P104 participant signature alone
uses 4,627 + 114 raw bytes. A single 512-byte `meta` value cannot carry
it. Exercise a typed, bounded proof during negotiation. Reuse an existing
authenticated field if it fits. Otherwise record the failing frame and
review the smallest versioned extension. Never fragment a signature
across metadata entries. A digest or short-lived reference may select
an already verified proof for the exact challenge and signed inputs
on the same session. A reference alone proves nothing. Refuse a missing
or substituted proof before any protected effect. Never widen the
general metadata budget.

Run both schema trees, typed AD and INAC readers, daemon and WSS on
identical fixtures. Measure the complete encoded frame with the grant,
descriptors, proof and maximum adapter metadata. Test the negotiated
limit and one byte over. On one session swap the challenge, use a
prompt proof for readiness and reuse an outcome proof for availability.
Reject each substitution. Require a new proof on retry or reconnect.
No failure may release the payload. Repeat
F2F04 and both [F2F06 recovery legs](040-custodial-redelivery-and-tombstones.md#f2f-cutover)
through the real adapters at live integration. A recorded AD handoff
cannot prove these checks.

For P042-F2F-006 prepare [one corpus of wire probes](042-inter-node-artifact-channel/f2f-wire-probes.md#reuse).
Vary a single input against a known positive. Compare the AD target,
the actual INAC exchange and the receiving owner's verified input.
Record the first loss of a binding, including a change on the return
path. Reuse signed grants within their scope and lifetime. Obtain new
caller proofs on the actual session. Preserve the existing transport
where it carries all required evidence.
Require a measured counterexample before extending a control frame.

#### Receiver disposition {#f2f-disposition}

The [P042-F2F-005 probe plan, revision 1](042-inter-node-artifact-channel/f2f-disposition-probes.md#revision-1)
freezes the checks for this proposed local contract. A chooses destinations.
B chooses what happens to an admitted copy. Ship a declarative receiver
profile for all three families. After explicit opt-in it defaults to a private,
owner-scoped area of Personal Memarium for direct copies. Unattended
receipt, retention, display and rotation each start off. An operator can
map a local target name to another approved store with the same isolation,
exact readback, quota, recovery and release guarantees. A sender selects
neither the target nor a Flow. Refuse an unavailable target, including an
unsafe Personal space. Never substitute Public, a relay or another store.

Keep the private Memarium receipt fact (§6) and receiver retention
policy (§7) even when a different target holds the bytes. Bound the
fact separately and store only a local reference and minimal evidence.
Indefinite self-custody applies to the receiver's own publications.
A friend's authorship or `own-artifact` claim cannot activate it here.

**Decision data.** First try a constant disposition in effective local
configuration. When a decision depends on verified attributes, let a
bounded, pure [JSON-e Flow](../60-solutions/019-middleware/019-middleware.md#f2f-flow)
return the same value inside the selected acceptor. These are example
local data and an equivalent Flow fragment for a readable copy.
They illustrate the choice shape only. Standing readable best effort
must refuse while `inac.direct-copy` is unregistered. For a positive
comparison use [FD01](042-inter-node-artifact-channel/f2f-disposition-probes.md#fd01)
with committed custody. For a one-use invitation use `prompt` in
both choices under [FD04](042-inter-node-artifact-channel/f2f-disposition-probes.md#fd04).
These local choices are outside today's daemon and wire schemas.

```json
{
  "targets": {
    "friend-copies": {
      "store": "memarium",
      "space": "personal",
      "area": "direct-copies"
    }
  },
  "disposition": {
    "decision": "accept",
    "target/ref": "friend-copies",
    "retention": "best-effort",
    "max-seconds": 604800
  }
}
```

```json
{
  "allowed_calls": [],
  "steps": [
    {"kind": "render", "id": "choose", "as": "choice", "template": {
      "decision": "accept",
      "target/ref": "friend-copies",
      "retention": "best-effort",
      "max-seconds": 604800
    }},
    {"kind": "respond", "id": "return", "input": "$.choice"}
  ]
}
```

- Apply the [owner rule](065-local-relationship-layer/f2f-policy-baseline.md#rules)
  and [peer binding](065-local-relationship-layer/f2f-policy-baseline.md#peer)
  before choosing a storage disposition. A host denial stops the
  operation. A Flow cannot convert it to acceptance or a prompt.
- Select one source of the decision in receiver configuration. Prefer
  the constant for the example above. Give a Flow only the verified
  purpose, permitted outer kind, length and bounded local policy outcomes
  it needs. Keep bytes, credentials, peer lists and raw identifiers out of
  templates and traces. Reuse host validation, execution limits and the
  pure evaluator. No host calls or admission chains.
- `refuse` ends the attempt. `prompt` requests a decision on the bounded
  offer before transfer. At this point any unverified kind is a hint.
  A prompt proposes the same storage terms as `accept`. Only explicit
  approval permits one attempt without creating or reactivating a
  contact. The [approved question](042-inter-node-artifact-channel/f2f-disposition-probes.md#prompt)
  stays satisfied for that exact attempt on re-evaluation. A bare
  `accept` cannot skip approval. Bind the decision to terms, sender, recipient,
  purpose, digest, size and kind. Recheck the bytes
  and scope before storage. Refuse a push that bypasses a required
  prompt or changes the approved terms.
- `accept` requests one configured target, a positive lifetime ceiling and
  `best-effort` or `committed` retention under
  [P040](040-custodial-redelivery-and-tombstones.md#f2f-limits).
  Apply the shortest lifetime ceiling. If it cannot meet a required
  commitment, refuse. Invalid data, excess authority, unknown references,
  a missing configured Flow or timeout fail closed. No retry through a
  different rule. Display, forwarding and replies require separate
  decisions.
- **Host effect.** Use [prepare, verify and commit](042-inter-node-artifact-channel/f2f-disposition-probes.md#phases).
  Resolve safe terms before readiness. Recheck the actual family after
  transfer for readable records and only the outer kind for sealed
  deposits. Bind the choice to the verified operation, recipient,
  sender, grant, transfer digest, resolved target and policy revision.
  Enforce [P065 limits](065-local-relationship-layer.md#f2f-overrides)
  and reserve capacity. At commit recheck authority and configuration,
  including the Flow and target binding. A stale choice cannot redirect
  a pending write. Require fresh approval for changed terms. Only the
  storage owner commits the bytes, bounded claim and private provenance.
  Return success only after durable admission and its private receipt.
- **Retries.** Reserve the verified attempt durably before any debit.
  Check the [verified binding](042-inter-node-artifact-channel/f2f-disposition-probes.md#binding)
  and current readback permission before any protected outcome lookup,
  including shortcuts before preflight. The same key with changed scope or
  bytes must fail. Replay a final outcome without another allocation,
  even at capacity. For a retryable failure reconcile any pending or
  committed write before retrying. If its fate is unknown, stop.
  Never expose another owner's `already-present` result. Historical
  success cannot attest current custody. Require current authority
  and owner readback for that claim.

**Implementation boundary.** Today's AD Flow acceptor returns an
`InboundAdmissionResult` without storage effects. Preflight can refuse
but cannot admit. Reuse one domain acceptor and the same host effect
for both input forms. Add only the missing verified context, decision
validation and effect binding demonstrated by the fixtures. Keep them
outside the author record, AD send API and generic Flow capabilities.

#### Visibility and failure boundaries {#f2f-views}

Check the authorized length and digest of each transfer. Verify readable
records independently, including signature, `record/id` and family proofs.
The ID excludes the signature and relay fields. It cannot prove exact
author bytes or transfer a grant between observations. Compare approved
bytes at both handoffs, before relay stamps. Keep evidence separate.
Apply [P026](026-resource-opinions-and-discussion-surfaces.md#f2f-views) and
[P013](013-whisper-social-signal-exchange.md#f2f-whisper) per viewer and
observation before joining visible entries by verified record identity.
Show an optional [conversation card](060-messaging-middleware.md#f2f-card)
and [provenance](098-alpha-ui.md#f2f-views) only to permitted viewers.
Faster access costs extra bandwidth and can link a nym to the sending
peer. Suppress incompatible offers before disclosing even a topic hint.

A private exchange remains possible under its own audience and consent.
Changing signed disclosure requires a fresh author decision and record.
Never route private originals, embargoed material or protected reports
through this public-copy profile. Require release evidence for the intended
audience, including relay observation if the release rule requires it.
Apply [P112](112-nymosium.md#surfaces) and [P113](113-federation-accountability-policies-and-delegated-sanction-authority.md#powers)
across routes. Local possession alone confers no public influence.

#### Acceptance {#f2f-acceptance}

Use four independent nodes. A authors the record, B and C are candidate
recipients and D is the selected Agora. B runs no relay unless specified.
Use ordinary participant and operator surfaces, fixed grants and a controlled
clock. Retain redacted per-target outcomes, authorized readbacks and checks
for absent effects. Run common cases with a threaded comment, a textless
opinion and a public rumor. Use an ordinary, independently releasable
record for multiplexing. Where a family requires a different carrier or
release proof, verify the separate path or refusal instead.
Apply the [shared inputs and failure probes](042-inter-node-artifact-channel/f2f-admission-baseline.md#fixtures)
to the following cases. Pair each row with its
[P040 permission and accounting checks](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#acceptance)
and [P065 selection and policy cases](065-local-relationship-layer/f2f-policy-baseline.md#acceptance).
For F2F01 and F2F04 compare each binding before AD deduplication
and at dispatch. Include an empty `trusted` group shadowed by a
configured route group, and two senders on one authenticated node.
Record observations per attempt and owner. Include real issuance by
ordinary participants as well as deterministic pre-issued fixtures.

Use the [P065-F2F-003 observations](065-local-relationship-layer/f2f-policy-probes.md#evidence)
as controls when repeating these cases live. Compare each authorized
handoff with its actual session and owner outcome. An isolated AD
request proves neither offer verification nor storage. In F2F01
compare the [actual INAC frames](../60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md#f2f-copies)
with the approved per-peer attempts. For F2F02 repeat the lost-reply
case with actual readback. For F2F04 change the sender without
changing the authenticated caller node. Permit both senders on their
own attempts so a block cannot mask acceptance of the wrong proof.

**Additional acceptance, 2026-12-17.** Retain the V1-only F2F06 row
below for the original profile. Run [post-cutover recovery](040-custodial-redelivery-and-tombstones.md#f2f-cutover)
separately under current authority. For F2F09 pair the storage run with
the [local override warning](098-alpha-ui.md#f2f-limit-warning).
Report these results separately from revision 1.

At B, isolate [FD01–FD10](042-inter-node-artifact-channel/f2f-disposition-probes.md#acceptance)
from live trials. Compare authorized calls and absences at the recording
ports, including a lost receipt after the payload commit. Repeat with
the real owner in [FI01–FI10](042-inter-node-artifact-channel/f2f-admission-integration.md#acceptance)
for P042-F2F-002. In F2F03 compare claims by their binding and terms
across clean runs. Within a retry require the original claim identity
and deadline.

Run [FW01–FW08](042-inter-node-artifact-channel/f2f-wire-probes.md#acceptance)
at the contract boundary. FW01–FW05 cover permission, placement, proof,
size and session checks. FW06 compares destinations, FW07 checks lookup
and recovery, and FW08 protects ordinary traffic and relay independence.
Repeat the relevant observations in each live F2F run below.

| ID | Exercise | Required result |
| --- | --- | --- |
| F2F01 | A selects D, B and C. Compare inline group, explicit targets and named route in fresh runs. Reject a route with inline stages and a caller target outside host policy. Repeat with a destination-bound submission and an unclassified peer leg. | One AD call per compatible plan with the same resolved targets. Separate calls for distinct carriers. Missing classification stops peer egress. Identical author bytes, digest, signature and ID at each handoff. No relay proof or recipient list at peers. Direct sharing off sends no peer offer. |
| F2F02 | Make D unreachable, then have D refuse. Vary the release rule. Repeat with only B unavailable or unresolved. Lose B's acknowledgement after admission and restart A after D succeeded. Read back with the invitation spent. Strip the operation selector, withdraw readback authority and change the grant under the same attempt key in separate runs. | B receives an independently releasable copy without waiting for D. A relay prerequisite blocks even the offer until proven. D stays unknown or refused respectively. B's outage leaves publication intact. No second publication, charge or duplicate hold. No readback prompts or issues grants. A mismatched attempt discloses no cached result. Report unknown when B's outcome cannot be established or safely retried. |
| F2F03 | At B compare static and pure Flow [dispositions](#f2f-disposition) on fresh stores. Restart and read back. Remap the target, add a local relay, then try a legacy receiver. Try a wildcard, plain accept, stripped support, expired reservation, wrong session and a passport push without an offer. Replace the connection after readiness. Test a local target, a file-backed body, the inline ceiling and one byte over. Bypass a prompt, change its approved digest and remap a target during staging. Test invalid output, host call, timeout, sender override, unavailable store and a failed commit. | Same verified bytes, claim, deadline and hidden initial view in both successful runs. Only the configured target changes. A prompt alone stores no payload. Changed terms cannot redirect a write. Failures grant no acceptance or fallback. No relay ingest, public index or sync. No bytes or fetch token before verified support. Require fresh negotiation after reconnect. No streaming, indirect upload or local bypass. B refuses unsolicited pushes even from an allowlisted node. Ordinary ingest without a relay still fails. |
| F2F04 | Check receiver [overrides](065-local-relationship-layer.md#f2f-overrides) independently of A. C declines while B accepts and D publishes. Duplicate B, try empty, shadowed and partially resolvable groups, change group or route before first send and retry, then reverse two selectors sharing a node with different recipients or grants. Repeat invitation acceptance with automatic contact creation enabled. | No contact changes or new rights from a larger allowance. One logical delivery for equivalent selectors. No payload at C or a new destination. No configured namesake fallback. Conflicting bindings remain isolated or fail in both orders. Report skipped members to A without exposing the list to peers. |
| F2F05 | Receive directly and via D in both orders. Try changed bytes under the same ID and original transfer digest. Change just the signature and repeat with a recomputed digest and fresh transfer authority. Restart, hide the direct observation, then hide both. | Verify both the transfer and author proof before merging. Refuse the altered signature. One visible entry preserves thread and revision semantics. The optional card distinguishes sender and author. Hiding the direct path removes its badge and card while relay access survives. Hiding both leaves no preview or count. |
| F2F06 | B grants sealed custody only. Run the V1 custody path, then V2 custody, swapped modes, plaintext and a readable descriptor. Try to claim a cheaper kind or best-effort retention for a promised deposit. Try a nested payload reference and a changed envelope with the same native ID. Inspect offers, receipts, logs and local views, including another participant's. Retry with the record budget exhausted, make an independently authorized deposit and recover with separate return authority. | V1 only, no reclassification or downgrade. Only ciphertext and permitted outer metadata at B. Stable envelope on retry, distinct outer IDs across deposits. No inner identifier, digest, preview, notification content, listing, unauthorized export or automatic forwarding. A verifies the exact returned ciphertext and recovered original after the attempt cutoff. Recover after a lost deposit receipt under live authority. Concurrent retries yield one reverse attempt. No return to a substituted route. |
| F2F07 | D reports policy removal, retention expiry, storage loss, unknown record or timeout in separate runs. Follow removal with a 404 and a successful peer readback. Then issue an author correction. | Apply P040 per relay. The peer observation changes no relay result. Keep a permitted independent copy. Never automatically repost a policy removal or expired record. Neither unknown nor timeout establishes removal. Respect correction and current withdrawal. |
| F2F08 | Receive a rumor from two friends and D with distinct attempt keys. Start with peer receipts alone, supply all required source evidence, withdraw influence and replay an old copy. | Zero weight from transfer, admission or custody receipts alone, exactly one eligible source after admission in the same context, audience and epoch, zero by the withdrawal deadline and after replay. |
| F2F09 | Run the [storage and rotation vectors](040-custodial-redelivery-and-tombstones.md#f2f-rotation-tests). Exhaust per-contact, per-kind and aggregate limits concurrently, revoke between offer and push and before retry, crash between debit and storage, cross the retry cutoff, read back a rotated attempt, then expire one of two independent holds. | No cross-contact eviction or overrun, renewed lifetime or duplicate charge. Distinguish historical admission, commitment and current availability. Readback neither renews nor restores a claim. Deny new use after withdrawal. Release only the affected hold without resetting passport consumption. Erase the last unneeded copy on schedule. |
| F2F10 | Try a private signal and an unreleased original. Fail direct transport. Include a protected report and an offer-only support probe. Separately authorize D for a public record whose anonymity requirements forbid a peer offer. | No public fallback, traceable probe, offer or cross-audience copy. The authorized private path retains its own protections. In the public case only D receives the record. |

## Non-Goals

- INAC is **not** a replacement for Agora. Any artefact with a public
  audience and a persistent topic SHOULD prefer Agora (035); INAC is
  for directly-addressed exchange.
- INAC does **not** define NAT traversal, hole-punching, or
  discovery; those belong to proposals 002 and 014.
- INAC does **not** define a second authority system for invitation
  approval. Notification approval is a local UX that issues a normal
  `capability-passport.v1`; passport handoff may happen as a response
  to a repeated `offer` or through any other channel the inviter and
  invitee have already established.
- INAC does **not** define Memarium storage semantics; it defines
  wire operations that write into Memarium via its existing host
  capabilities (proposal 036).
- INAC does **not** run its own signing domain for the envelope; it
  reuses `agora.record.v1` and `memarium.blob.v1`. INAC's own
  control messages (offer / request / push / response codes) are
  peer messages under 027's dispatch rules and carry no extra
  signature beyond what the peer session provides.

## Consequences

### Positive

- One named first-class channel instead of scattered references in
  013, 036, 039, 040.
- Reuses all existing primitives (passports, attestation-gate,
  peer message chain, WSS transport).
- Enables F2F use cases that Agora cannot serve (hard anonymity,
  pre-publication passports, instant direct exchange).
- Natural carrier for the custody Transfer step that proposal 040
  left to a future endpoint.
- Open kind registry keeps the channel forward-compatible.

### Negative / watch items

- Two envelope schemas (`agora-record.v1`, `memarium-blob.v1`)
  increase the surface that the attestation-gate must recognize; the
  shared `schema` discriminator and identical JCS rules keep this
  cost bounded.
- Invitation passports (`capability_id = "inac.invitation"`) are
  short-lived narrow-scope instances of `capability-passport.v1`
  (proposal 024); they reuse the existing passport lifecycle
  (issuance, revocation, expiry, cache) but add a single-use
  consumption rule that the receiver's gate enforces. No new
  credential class is introduced.
- Because there is no shared substrate, redelivery semantics from
  proposal 040 do not apply on INAC; recovery from loss is the
  sender's problem and happens via re-`push`, not via tombstone-gated
  refusal.
- Open kind registry means a malicious middleware module could claim
  a legitimate kind label and mis-handle it; per-kind registration
  MUST be subject to the same trust review as any other middleware
  module (proposal 027).

## Resolved Open Questions

1. ~~**Invitation token format.**~~ **Resolved (§5):** invitation
   tokens are a `capability-passport.v1` variant with
   `capability_id = "inac.invitation"`, narrow scope, short expiry,
   and optional single-use consumption expressed through scope
   fields. No separate credential class.
2. ~~**Streaming large blobs.**~~ **Resolved (§3.4):** large payloads
   travel as binary frames on the same WSS session, tagged with a
   session-scoped `stream-id` and content-addressed through a
   `sha256:…` reference inside `blob/payload`. No parallel HTTPS
   range-read endpoint.
3. ~~**Offer-without-intent.**~~ **Resolved:** unsolicited `offer`
   from an unknown peer is refused by default. A receiver MAY enable
   open intake per artefact kind, but that mode MUST be explicit,
   rate-limited, and evaluated by the attestation-gate before any
   persistent local fact is written. The default allow conditions are:
   known peer, Seed Directory acquaintance, valid `inac.invitation`,
   response to a previous `request`, or an operator-enabled public
   intake profile.
4. ~~**Kind shadowing.**~~ **Resolved:** duplicate authoritative
   registrations for the same `(schema, content-type?)` MUST NOT be
   resolved by load order. Baseline kinds (`agora-record.v1` and
   `memarium-blob.v1`) are daemon-reserved. For middleware-owned kinds,
   the daemon MUST either use an explicit operator route override or
   mark the kind as conflicted and refuse it with `kind-conflict` /
   `kind-not-supported`. Multiple observer/audit modules MAY watch the
   same kind, but only one authoritative ingest/storage handler may own
   it.
5. ~~**Cross-surface migration of invitation-based artefacts.**~~
   **Resolved:** an `inac.invitation` authorizes direct transfer, not
   future publication. It is not part of the signed artefact, does not
   change `record/id`, and does not grant the receiver a right to
   republish to Agora. Later Agora publication is a separate author or
   relay decision evaluated by Agora ingest policy and the
   attestation-gate. A non-author receiver MUST NOT republish an
   invitation-delivered private/direct artefact unless the artefact or
   a separate passport explicitly grants republication.
6. ~~**Redundant distributed node-address attestation.**~~
   **Resolved:** keep the full contract out of INAC and define it in
   a separate proposal as `node-address-attestation.v1`. Seed Directory
   remains the trusted primary source, operated by network/organization
   operators; the new artefact is a fallback evidence packet for the
   case where Seed Directory is unavailable and a node asks already
   trusted peers for the last known address of another node. INAC may
   carry that artefact as an ordinary registered kind, but it does not
   own the schema, trust policy, or anti-reflection rules. See proposal
   043.

## Follow-Up / Next Actions

### Direct publication copies {#f2f-tracker}

The [P042-F2F-006 wire probe plan, revision 1](042-inter-node-artifact-channel/f2f-wire-probes.md#revision-1)
is frozen. It uses the [admission](042-inter-node-artifact-channel/f2f-admission-baseline.md#revision-1)
and [permission](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#revision-1)
designs, both at revision 1. P042-F2F-006 remains `todo` pending
[reproducible Node results](042-inter-node-artifact-channel/f2f-wire-probes.md#completion)
for both profiles. Schema Gate remains open.

[P065-F2F-001 revision 1](065-local-relationship-layer/f2f-policy-baseline.md#revision-1)
freezes the policy input to P042-F2F-005. Live admission at P042-F2F-002
requires [Node results](065-local-relationship-layer/f2f-policy-probes.md#completion)
from the [P065-F2F-003 probe plan, revision 1](065-local-relationship-layer/f2f-policy-probes.md#revision-1).

The [P042-F2F-005 disposition probe plan, revision 1](042-inter-node-artifact-channel/f2f-disposition-probes.md#revision-1)
is frozen. P042-F2F-005 remains `todo` pending [FD01–FD10 results in Node](042-inter-node-artifact-channel/f2f-disposition-probes.md#completion).
Use recorded inputs from P042-F2F-006 and P065-F2F-003 while their
trials are pending. P040-F2F-004 uses the resolved choices for real
inventory checks. P042-F2F-004 requires separate four-node evidence.

**Draft integration plan, 2026-12-20.** For P042-F2F-002 follow
[the two-node controls](042-inter-node-artifact-channel/f2f-admission-integration.md#controls)
and [F-01–F-07](042-inter-node-artifact-channel/f2f-admission-integration.md#reuse).
Use one explicit AD target first. Verify the approved attempt from
the authenticated offer to the private receipt. Separate session
replay from [durable accounting and startup recovery](042-inter-node-artifact-channel/f2f-admission-integration.md#fi08).
Prove [reply loss](042-inter-node-artifact-channel/f2f-admission-integration.md#fi09)
on the selected path. The isolated plans supply comparison data.
Their freezes alone cannot close a Node dependency.

**Separate post-Alpha proposal, 2026-12-29.** The [P112 pilot](112-nymosium/nym-personas-and-operation-proofs.md#acceptance)
needs [NP06](112-nymosium/persona-proof-feasibility.md#vectors)
for any proposed direct-copy path. With relay-only consent, send no
probe or offer. A copy route cannot carry a private reservation.
Check signed authorship and detached evidence independently of
sender and transfer consent.
No new pair or receive authority enters frozen F2F. If the original
evidence cannot travel intact, keep that route disabled pending a
separate carrier revision and acceptance.

**Additional checks, 2026-12-17.** Track [successor parity](#f2f-proof)
separately from the frozen V1 cases. P042-F2F-006 can run the original
fixtures independently. After cutover keep them as isolated controls.
Use the [P024-F2F-002 probe plan, revision 1](024-capability-passports-and-network-ledger-delegation.md#f2f-probes-r1)
for successor fixtures in P042-F2F-006. Prepare fixtures while the
issuer trials are pending. Before live successor admission require
P024-F2F-002 results, P042-F2F-006 carrier parity and P104-013.

| ID | Task | Status | Depends on | Completion gate |
| --- | --- | --- | --- | --- |
| P042-F2F-001 | Freeze direct-copy intent and admission | done | P035-001, S023, S017 | [Design frozen, revision 1, 2026-12-17](042-inter-node-artifact-channel/f2f-admission-baseline.md#revision-1). F-01–F-07 fix the six grammar pairs, dispatch, plan selection, attempt identity, evidence, audience and [F2F01–F2F10 expectations](042-inter-node-artifact-channel/f2f-admission-baseline.md#fixtures). Schema Gate and qualification remain open. |
| P042-F2F-002 | Admit a copy without a local relay | todo | P042-F2F-005, P042-F2F-006, P040-F2F-004, P024-F2F-001, P065-F2F-003 | Run [FI01–FI10](042-inter-node-artifact-channel/f2f-admission-integration.md#acceptance) with [reproducible Node evidence](042-inter-node-artifact-channel/f2f-admission-integration.md#completion). Compare FD01–FD10, FW03, FW05 and the deposit and query checks of FW07 with live authority, AD, WSS and storage. Check session and class before payload, prompt isolation, reservation before debit and reconciliation before replay. Prove F2F03 and the F2F06 deposit with and without a relay, including unsupported purpose and failed storage. After P104-013 also require P024-F2F-002 and [successor wire parity](#f2f-proof). P040-F2F-005 owns return. |
| P042-F2F-003 | Compose peer and relay delivery | todo | P042-F2F-002, P065-F2F-002 | Compare both correlation layers and attempt keys per destination in [FW06](042-inter-node-artifact-channel/f2f-wire-probes.md#fw06). Prove target isolation across an interrupted shared stage or use independent calls under the [frozen plan rules](042-inter-node-artifact-channel/f2f-admission-baseline.md#plans). Exercise F2F01, F2F02, F2F04, F2F09 and F2F10 through existing publishers and AD with the three approved plans, isolated target retries, session continuity, current grants and authorized readback after restart. |
| P042-F2F-004 | Qualify all three families | todo | P042-F2F-003, P040-F2F-003, P040-F2F-005, P036-013 | Run [F2F01–F2F10](#f2f-acceptance) with the [permission vectors](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#acceptance), [policy vectors](065-local-relationship-layer/f2f-policy-baseline.md#acceptance), live ordinary issuance, exact return, joined views, optional Messaging presentation and withdrawal. Include the [F2F06 transition](040-custodial-redelivery-and-tombstones.md#f2f-cutover) and [F2F09 owner warning](098-alpha-ui.md#f2f-limit-warning). Record evidence by family and identity profile. A carrier smoke alone cannot close this task. |
| P042-F2F-005 | Bind one receiver disposition to one host effect | todo | P042-F2F-001, P065-F2F-001 | [Probe plan frozen, revision 1, 2026-12-20](042-inter-node-artifact-channel/f2f-disposition-probes.md#revision-1). Run [FD01–FD10](042-inter-node-artifact-channel/f2f-disposition-probes.md#acceptance) in Node through one local admission owner with recorded peer and policy inputs. Compare static and pure Flow choices, pre-cache authorization, prompt scope, actual bytes, target revisions, deadlines and recovery across restart. Require [reproducible calls and omissions](042-inter-node-artifact-channel/f2f-disposition-probes.md#completion) at the recording ports. P042-F2F-002 tests real storage. |
| P042-F2F-006 | Align AD and INAC at Schema Gate | todo | P042-F2F-001, P040-F2F-001 | [Probe plan frozen, revision 1, 2026-12-17](042-inter-node-artifact-channel/f2f-wire-probes.md#revision-1). Collect [FW01–FW08 evidence](042-inter-node-artifact-channel/f2f-wire-probes.md#completion) in Node separately for each identity profile. Prove [grammar parity](042-inter-node-artifact-channel/f2f-admission-baseline.md#grammar) in both trees, Rust, daemon and WSS. Encode the frozen transfer classes, location-free offers, inline-only pushes, session binding, distinct prepare and readback operations, bounded frames, attempt keys and refusal vectors. Check the [P040 matrix](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions) separately from shape, including missing and overlapping profiles and nested references. Use recorded inputs for pending IDs until P024-F2F-001 proves live issuance. For the successor use P024-F2F-002 fixtures and the [personal proof checks](#f2f-proof). Measure control frames with maximum adapter metadata. Test F2F01–F2F04, F2F06 and F2F09 at the contract boundary. Keep ordinary paths and Messaging compatible. |

### Channel follow-up

1. Write the `memarium-blob.v1` JSON Schema under `doc/schemas/`
   following the content-addressed, signed pattern of
   `agora-record.v1`.
2. Register the `inac.v1` peer-message `msg` kind in the
   reference-implementation peer message registry (proposal 027).
3. Define Artifact Delivery inbound acceptor and outbound allow
   declarations. Supervised middleware module reports may request
   acceptors, but the effective host route table remains the authority
   that resolves conflicts and exposes operator-visible state.
4. Specify the INAC control-message schemas for `offer`, `request`,
   `push` and their response envelopes.
5. Document the `inac.invitation` `capability_id` in proposal 024
   (scope grammar, single-use consumption rule, recommended expiry
   bounds) so it lives alongside the other passport variants.
6. Document the WSS binary-frame stream discipline
   (`stream-id` scoping, chunk framing, abort control frame,
   digest-verify-then-commit rule) as a section in proposal 002, so
   the transport-level framing lives where the transport is
   defined.
7. Update proposal 013 Next Action #9 to reference this proposal as
   the direct-exchange contract.
8. Update proposal 036 Next Action #12 to reference this proposal as
   the memarium-to-memarium transfer endpoint.
9. Update proposal 040 §3 step 3 to name INAC `push` with
   `custody-passport` authorization as the canonical Transfer
   channel.
10. Update proposal 039 (crisis) to reference INAC as the low-latency
    fan-out channel for crisis seeds.
11. Update proposal 025 (seed directory) to note INAC passport
    handoff as the complementary path for narrow-scope or
    pre-publication passports, and proposal 043 as a fallback
    node-address evidence path when Seed Directory is temporarily
    unavailable.
12. Extend proposal 041 §6 refusal code table with INAC-specific
    codes (`kind-not-supported`, `encryption-mismatch`,
    `content-type-blocked`, `storage-full`, `invitation-unknown`,
    `invitation-expired`, `invitation-revoked`,
    `invitation-scope-mismatch`).
13. Add requirements mapping in `doc/project/50-requirements/` for
    the INAC contract (operations, authorization sources, Memarium
    write behaviour, refusal codes).
14. **Done:** `node-address-attestation.v1` is now a separate schema
    and proposal 043 owns its verification and anti-reflection policy.
    INAC only carries the artefact as a registered kind.
15. Preserve the one-primary-payload-location invariant when implementing any
    plural location-advice extension. Proposal 088 item `P088-023` owns the
    canonical advice shape, logical `inac:` URI profile, refusal additions, and
    positive and negative fixtures; P042 does not grow a second retrieval-policy
    surface.
