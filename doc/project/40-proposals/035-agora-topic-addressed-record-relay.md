# Proposal 035: Agora — Topic-Addressed Record Relay and Shared Record Substrate

Based on:
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/40-proposals/021-service-offers-orders-and-procurement-bridge.md`
- `doc/project/40-proposals/023-federated-offer-distribution-and-catalog-listener.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/40-proposals/026-resource-opinions-and-discussion-surfaces.md`
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/normative/20-vision/en/VISION.en.md` (Memarium, Swarm)
- `doc/project/60-solutions/SOLUTIONS.en.md`
- `orbidocs/AGENTS.md` (Node-attached roles)

Related configuration work (proposed):

[Proposal 091: File-backed Configuration and Explainable Composition](091-file-backed-configuration-and-explainable-composition.md).
P091 inventories Agora's standalone configuration reader and its legacy
file-selection/error behavior, then plans shared Rust consumption and explicit
migration. This affects operator configuration, not Agora record identity,
publication authority or relay semantics. See P091-001a/010a/011/015.

## Status

Accepted

## Date

2026-04-11

## Executive Summary

Orbiplex today has several subsystems that each maintain their own
append-only, signed, topic-shaped state:

- the seed directory replicates capability passports and service offers,
- the offer catalog holds federated offer listings,
- `resource-opinion.v1` from proposal 026 authors opinions about external
  resources with no shared substrate to store or retrieve them,
- and `whisper-signal.v1` from proposal 013 dispatches privacy-bounded social
  rumors without any durable query surface.

Every one of these subsystems invents its own *topic*, its own *relay*, its
own *replication rhythm*, and its own *query API*. The consequence is that
adding one more kind of shared record — a comment under a URL, a note under a
product, a public log entry under a workflow run — means designing one more
bespoke store.

This proposal introduces one neutral substrate:

- **Agora** — a topic-addressed, append-only, signed *record* relay, operated
  by umbrella operators and consumable by any Node.

And one neutral envelope:

- `agora-record.v1`

The key decisions are:

1. a record is a signed, timestamped, content-addressed artifact authored by
   a participant and placed under one *topic*,
2. a topic is addressed by an **opaque** `topic/key` string; the substrate
   does not interpret, type, or split it, and no single use case owns the
   shape of topic keys,
3. the record envelope is extensible by `record/kind` and `content/schema`,
   so that opinions, comments, public logs, offer snapshots, or swarm
   gossip can all live side by side under one transport contract,
4. when a record is meaningfully *about* an external subject (a URL, a
   product, a node, an org), it MAY carry an optional `record/about` list
   that references the resource identity model from proposal 026; this
   relation is orthogonal to topic placement and is *not* used as the
   primary key,
5. Agora relays are umbrella-operated and federated, following the same
   operational pattern as the seed directory (proposal 025) and the offer
   distribution layer (proposal 023),
6. Matrix (via a dedicated homeserver deployment) is the reference backend
   for the first implementation, but the `agora-record.v1` envelope is
   backend-neutral and a later native transport may replace or complement it.

Agora is **orthogonal** to Memarium. Memarium, as described in the vision
document, is the curated memory-and-knowledge layer that decides *what must
not disappear*. Agora is a lower primitive: a durable, citeable log of
public records indexed by topic. A community-scale Memarium space may *use*
Agora as one of its underlying substrates, but it is not the only one and
Agora does not depend on Memarium being present.

## Context and Problem Statement

Several existing proposals implicitly demand a public, topic-addressed,
append-only substrate:

- **Proposal 013** (Whisper) defines a privacy-bounded rumor flow. Rumors are
  ephemeral by design and therefore do not need Agora, but the interest
  semantics and the threshold-reached events can cleanly degrade into durable
  records once a threshold is crossed.
- **Proposal 023** (federated offer distribution) is a domain-specific
  append-only replication layer. It works, but it reinvents parts of what
  Agora would provide once, centrally.
- **Proposal 025** (seed directory as capability catalog) is a similar
  replication layer with a different payload shape and a different query
  model.
- **Proposal 026** (resource opinions) defines the opinion artifact and the
  generic resource identity model, but explicitly leaves the storage and
  discussion surface as a later attached layer.

Three separate systems, three separate relay mechanisms, three separate
caches, three separate federation rhythms, three separate retention rules.
The cost of adding the fourth one — comments on proposal pages, public notes
under workflow runs, shared annotations under a code artifact — is
disproportionately high.

The missing contract is not a schema. The missing contract is one neutral
substrate that any future topic-shaped record can sit on without rewriting
the transport.

### What is absent today

| Need | Current state |
|---|---|
| One portable record envelope usable for many record kinds | Not present |
| A generic, backend-neutral topic addressing model shared across subsystems | Not present; each subsystem invents its own (proposal 026's resource identity addresses *subjects*, not topics, and is orthogonal to this question) |
| One umbrella-operated relay role for topic replication | Per-subsystem ad hoc |
| Subscription and replay under one topic | Per-subsystem ad hoc |
| A stable place for comments, public annotations, long-lived notes | Missing |
| A substrate for the community layer of Memarium | Missing |

## Goals

- Define one neutral, signed, content-addressed record envelope
  (`agora-record.v1`) suitable for many record kinds.
- Address topics by an **opaque** `topic/key` string, so that the substrate
  never has to interpret, type, parse, or split topic identifiers, and no
  single use case dictates their shape.
- Keep resource identity (proposal 026) as an *orthogonal* axis, reachable
  through an optional `record/about` field, so that the two questions
  *where is this record?* and *what is this record about?* remain cleanly
  separated.
- Define the role of an *Agora topic relay* and its federation responsibilities.
- Define one minimal query and subscription API that any Node can call.
- Pick a reference backend (Matrix homeserver) but keep the envelope backend-
  neutral.
- Leave room for migrating existing subsystems (offer catalog, opinion
  storage) onto Agora without breaking them.

## Non-Goals

- This proposal does not define how Memarium curates, indexes, or retrieves
  records semantically. Memarium remains a separate primitive.
- This proposal does not define E2E-encrypted private topics. Agora records
  are public-by-default at the relay level; private channels are a later
  proposal.
- This proposal does not define moderation, sanctions, or content policy.
  Those attach to record kinds, not to the substrate.
- This proposal does not mandate Matrix. Matrix is picked as the reference
  backend to avoid inventing a new transport before the envelope is proven.
- This proposal does not migrate existing offer catalog or seed directory
  storage onto Agora. That migration is a later decision, discussed under
  Consequences.

## Decision

### 1. Record Identity and Addressing

Every Agora record MUST be addressable by the pair:

- `topic/key` — an opaque string identifying the topic under which the
  record lives,
- `record/id` — a content-addressed identifier of the record itself.

#### 1.1. Topic Key

`topic/key` is an **opaque** UTF-8 string. The substrate MUST NOT:

- parse `topic/key` for internal structure,
- split it on any delimiter,
- attach type semantics to any prefix or suffix,
- assume URI, URN, hierarchical, or resource-identity semantics.

The substrate MUST enforce only the following canonicalization rules:

- Unicode NFC normalization,
- printable characters only; control characters (C0, C1, DEL) are rejected,
- leading and trailing whitespace is rejected (not trimmed),
- maximum length of 512 bytes after UTF-8 encoding,
- empty `topic/key` is rejected.

Applications choose their own topic-key conventions. Common patterns
include:

- namespace-prefixed path-like strings, for example
  `ai.orbiplex.proposals/035`, `mycompany/build-log`,
- random or content-derived identifiers, for example
  `01JRCY0Y7T4Y9JQK8K7R6K4M3M` or `sha256:4b7c...`,
- human-readable channel names scoped by operator, for example
  `example-coop/announcements`.

Applications that want topics derived from resource identity (proposal 026)
MAY construct topic keys that embed the resource identity as a substring
(for example `ai.orbiplex.opinions/url/sha256:4b7c...`), but this is a convention of
the *record kind contract*, not a rule of the substrate.

Two applications that pick the same `topic/key` will share a topic. The
substrate does not enforce global namespacing; applications SHOULD use
operator- or project-scoped prefixes to avoid collisions. Kind contracts
MAY require stricter prefixes.

The recommended namespace scheme — six named prefix classes
(`ai.orbiplex.<subsystem>/<name>`, `participant:<pid>/…`,
`node:<node-id>/…`, `federation:<fid>/…`, `local/…`, `private/…`)
plus the rules that turn those prefixes into cryptographic ownership
at the relay ingress — is defined in **proposal 046 (Agora Topic-Key
Namespace Conventions)**. That proposal is non-normative for the
substrate: `topic/key` remains opaque here; all enforcement lives in
relay policy and author-side hygiene. Deployments that adopt 046
run the one-compare core discriminator (`starts_with("ai.orbiplex.")`)
and the five-check ingest policy before any 041 attestation tiering.

#### 1.2. Record Identifier

`record/id` is a content-addressed identifier computed as:

- `record/id = "sha256:" + base64url-no-pad(sha256(canonical-json(record-without-id-signature-and-relay-fields)))`

The relay fields excluded from this payload are `relay/received-at`,
`relay/id`, and `relay/hops`.

This matches the Orbiplex canonical hash convention already used by
`node/capability/src/lib.rs::sha256_base64url` for signed artifacts and
passport hashes, so that a single content-address prefix covers both the
capability layer and the record layer.

Content addressing is necessary so that citations across relays, mirrors,
and cached views reliably resolve to the same record regardless of which
relay served it.

#### 1.3. Optional Subject Reference

A record MAY carry an optional `record/about` field that links the record
to one or more external subjects using the resource identity model from
proposal 026:

```json
"record/about": [
  { "resource/kind": "url", "resource/id": "https://example.org/article" },
  { "resource/kind": "ean", "resource/id": "5901234123457" }
]
```

Rules:

- `record/about` is OPTIONAL and MAY be empty or absent.
- When present, each entry MUST follow the resource identity rules from
  proposal 026.
- `record/about` is **not** a topic key and MUST NOT be used as the primary
  index by the substrate. It is a secondary, optional index that enables
  cross-topic queries of the form *show me every record about this
  subject, regardless of where it was posted*.
- A kind contract MAY require `record/about` to be present for records of
  a given `record/kind` (for example `opinion` records MAY be required to
  carry exactly one `record/about` entry). The substrate itself does not
  enforce such rules.

### 2. `agora-record.v1` Envelope

The MVP envelope is:

- `schema = "agora-record.v1"`

Required fields:

- `schema`
- `record/id`
- `record/kind`
- `topic/key`
- `author/participant-id`
- `authored/at`
- `content/schema`
- `content`
- `signature`

Optional fields:

- `record/about` — list of `{ resource/kind, resource/id }` entries naming
  external subjects this record refers to (see section 1.3)
- `record/parent` — one parent `record/id` when the record is a reply,
  annotation, or successor
- `record/supersedes` — one prior `record/id` replaced by this revision
- `record/policy` — one policy record reference. For comment threads this
  points to a `thread-policy` record whose `content/schema` is
  `comment-thread-policy.v1`.
- `record/tags` — short free-form tags (application use)
- `record/lang` — BCP 47 language tag
- `author/nym-proof` — when `author/participant-id` carries a
  `nym:did:key:...` pseudonymous identity (see invariant 9 below), this
  optional field carries a `nym-authorship-proof.v1`; in the M4 baseline
  the proof inlines enough `nym-certificate.v1` material to verify the current
  nym without remote lookup, while optional refs may point to longer lineage,
  audit, or reputation history. The proof is part of the signed canonical bytes
  so the binding cannot be stripped in transit.
- `relay/received-at` — stamped by the relay on ingest; never part of the
  signed payload
- `relay/id` — identifier of the relay that first ingested the record
- `relay/hops` — relay-local hop count stamped by relay implementations;
  never part of the signed payload

Ingest invariants:

1. `topic/key` MUST satisfy the canonicalization rules from section 1.1.
2. `record/id` MUST equal the content hash of the canonical payload with
   `record/id`, `signature`, `relay/received-at`, `relay/id`, and
   `relay/hops` omitted.
3. `signature` MUST be a valid Ed25519 signature by the envelope author subject
   key named by `author/participant-id`. For ordinary records this is the
   participant key and is verifiable against the participant's current capability
   passport chain (proposals 024 and 032). For records whose kind permits
   pseudonymous authorship, invariant 10 defines the nym-key path.
4. `content/schema` MUST be present and MUST name a known content schema
   identifier; relays MUST accept unknown schemas but MAY mark them as
   non-indexable until a schema contract is registered.
5. `authored/at` MUST be within the relay's configured clock skew window
   (default: ±10 minutes) relative to relay wall clock, or the record is
   flagged `clock_skew` and still stored but excluded from live query
   results until the window passes.
6. `record/parent` and `record/supersedes`, when present, MUST resolve to
   known records under the same `topic/key` or be flagged `dangling` until
   the parent appears.
7. `author/participant-id` MUST carry a currently valid author subject:
   normally `participant:did:key:...`, or `nym:did:key:...` only when the record
   kind explicitly permits pseudonymous authorship. Sanctioned or revoked author
   subjects are still stored but excluded from default query output.
8. `record/about`, when present, MUST follow the resource identity rules of
   proposal 026. The substrate MUST NOT derive `topic/key` from
   `record/about` and MUST NOT require `record/about` to match the topic.
9. `record/policy`, when present, MUST resolve to a known policy record under
   the same `topic/key` or be flagged `dangling` until the policy appears.
   The substrate validates only the reference shape. Kind-specific policy
   evaluators decide whether a missing or stale policy blocks publication.
10. **Pseudonymous authorship.** `author/participant-id` MAY carry a
   `nym:did:key:...` identity in addition to a
   `participant:did:key:...` identity, when the record kind permits
   pseudonymous authorship (currently: `whisper`, see §3). In that case:
   - the envelope signature MUST be Ed25519 by the private key of the
     nym, not of any underlying participant;
   - the envelope MUST carry `author/nym-proof` containing a currently
     valid `nym-authorship-proof.v1`; in the M4 baseline this proof inlines a
     `nym-certificate.v1` (proposal 015) that binds the nym to its issuing
     council's authorization scope and can be verified without a network lookup;
   - the ingest-attestation gate (proposal 041) MUST accept the nym
     certificate in place of a participant capability passport for
     ingest admission, under the consumer-local ingest mode configured
     for the topic;
   - subject sanctions and revocations attach to the nym identity for
     the nym's bounded validity window; no attempt is made to
     retroactively correlate nym records with the underlying
     participant on the substrate layer.

For portable verification, reuse the envelope's existing `signature.key/public`
and applicable `key/delegation` under
[P032's bounded verification-material guidance](032-key-delegation-passports.md#bounded-verification-material-across-artifact-families).
Opinion and public Whisper bodies do not need duplicate keys. Inline proof does
not replace S021's locally admitted namespace/custody authority or fresh
revocation checks. Preserve signed bytes through relay/replay, enforce envelope
and transport budgets, and never reveal a private nym-to-principal binding merely
to complete a public proof. Qualify offline verification per admitted record
profile; do not infer it from generic relay availability.

### 3. Record Kinds and Content Schema Extension

`record/kind` names the *what* of the record. `content/schema` names the
*shape* of the payload inside `content`.

The envelope is generic: it does not prescribe the list of kinds, only the
registration rule. Each record kind is defined by a separate, small schema
contract that lives next to the subsystem that owns it. Examples for MVP:

| `record/kind` | `content/schema` | Owner |
|---|---|---|
| `opinion` | `resource-opinion.v1` | proposal 026 |
| `comment` | `plain-comment.v1` | Agora base kind |
| `thread-policy` | `comment-thread-policy.v1` | Agora base kind |
| `gossip` | `public-gossip.v1` | Agora base kind |
| `annotation` | `plain-annotation.v1` | Agora base kind |
| `whisper` | `whisper-signal.v1` | proposal 013 |
| `whisper-durable` | `whisper-threshold-record.v1` | proposal 013 follow-up |
| `public-log` | `public-log-entry.v1` | application use |

Rules:

- An unknown `record/kind` MUST be stored and served, but MUST be treated as
  *opaque* by the relay query layer until a schema contract is registered.
- Public Agora record carriers refuse schemas reserved for private
  [Whisper custody](013-whisper-social-signal-exchange/author-disclosure-conditions.md#custody-obligations).
  This restriction applies to both the declared content schema and the root
  payload schema, including under open-world extension handling.
- A schema contract MUST be a separate proposal or schema file; it MUST NOT
  be merged into this proposal.
- Applications MUST NOT assume that all relays understand all kinds.

#### Optional fields in public gossip (planned) {#public-gossip-extensions}

The public half of [P013-EXT-001](013-whisper-social-signal-exchange.md#p013-ext-001)
opts a successor to `public-gossip.v2` into
[P085-047](085-operator-sovereign-extensibility-and-experiment-packages.md#p085-047).
Acceptance uses the normal relay admission and readback path. It preserves
the exact reviewed public entries in the signed record. A reader lacking a
field definition can read the base gossip without indexing or attributing
the opaque value. A private entry withheld by the author must leave no field
name or value in the public record or its indexes.

A federation Agora accepts valid fields under both federation-issued and
federation-endorsed definitions on the same terms as participant nodes. Its
operator may also admit a publisher's exact definition for this relay alone.
Replication carries the original signed record. Relay B applies its own
admission policy to the copy received from A. Exercise this distinction
through [the P085-047 two-relay acceptance](085-operator-sovereign-extensibility-and-experiment-packages.md#p085-047),
using the same record before and after federation endorsement.

### 4. Topic Relay Role

An **Agora topic relay** is an umbrella-operated Node-attached service whose
responsibilities are:

1. **Ingest** — accept signed `agora-record.v1` records from authorized
   participants, verify them, content-address them, and write them to
   durable storage under their `topic/key`.
2. **Federate** — replicate records across peer relays according to a
   configured federation policy; relays do not have to replicate every
   topic, only the topics they carry.
3. **Serve** — expose query and subscription APIs for Nodes.
4. **Retain** — enforce per-topic retention rules (time, count, size).
5. **Exclude** — honor participant sanctions and record-level flags by
   excluding records from default query output without deleting them.

Three operational modes are defined:

- **Canonical relay** — operated by an umbrella operator, publishes a stable
  base URL, holds the durable source of truth for a set of topics.
- **Cache relay** — operated by a Node, mirrors a subset of topics for local
  availability and offline operation. A cache relay does not have to be
  reachable by other relays.
- **Origin relay** — operated by the author's Node, used to sign and first-
  ingest the record before it reaches a canonical relay. An origin relay is
  ephemeral and MAY be the same process as a cache relay.

The deployment pattern is analogous to the seed directory (proposal 025) and
the federated offer catalog (proposal 023): each umbrella operator runs one
or more canonical relays, Nodes run cache relays, and federation happens
between canonicals.

### 5. Query and Subscription API

Minimum Node-visible API contract. Every path parameter that carries a
`topic/key` MUST be percent-encoded by the caller; the substrate MUST NOT
interpret the decoded value beyond the canonicalization rules from
section 1.1.

#### 5.1. List records under a topic

```
GET /v1/agora/topics/{topic-key}/records
  ?since={cursor}
  &limit={n}
  &kind={record-kind}
  &include_flagged={bool}
```

Response:

```json
{
  "records": [ { ...agora-record.v1... }, ... ],
  "next_cursor": "opaque-next-cursor",
  "cursor_pruned": {
    "requested_from": 5,
    "first_available": 10
  },
  "query_attestation": { "...agora-query-attestation.v1...": "..." }
}
```

Cursors MUST be opaque. Relays MAY reorder within a given time slice but
MUST be stable for a given cursor.

#### 5.1a. Query attestations

Historical query responses SHOULD include an `agora-query-attestation.v1`
object under `query_attestation`.

The attestation binds:

- query mode (`topic-records` or `subject-records`),
- topic key or subject resource,
- normalized filter after URL decoding and limit defaults,
- returned `record/id` values in page order,
- `next_cursor`,
- cursor-pruning notice, if any,
- deterministic response digest.

The digest is `sha256:` over canonical JSON using the Agora NFC profile
(`jcs-nfc-sha256-base64url`). It covers the query scope, normalized filter,
returned record ids, and pagination/pruning metadata. It intentionally does
not cover local HTTP headers or transport details.

An attestation MAY be unsigned in early local relays. In that case it is still
useful as a deterministic page proof for local audit and replay comparison,
but it does not prove relay accountability. Signed deployments SHOULD sign the
canonical JSON of `agora-query-attestation.v1` with `signature` omitted.

Topic and subject queries MUST compute the attestation after local visibility
and applicable subscribe-policy filtering. Preserve the scan cursor across an
empty filtered page. A fully pruned topic can have no oldest retained sequence.
The absence of a pruning notice does not establish window completeness.
See [revision 2](#bounded-public-snapshots) for the separate snapshot family.

#### 5.2. Fetch one record by content id

```
GET /v1/agora/records/{record-id}
```

Returns the stored record or `404`. This endpoint MUST return the same
record regardless of which relay serves it, for a given `record/id`.

#### 5.3. Subscribe to live updates

```
POST /v1/agora/topics/{topic-key}/subscribe
```

Opens a streaming connection (long-poll or server-sent events in MVP;
WebSocket post-MVP) that delivers new records under the topic. The
subscription is advisory and MAY be dropped by the relay under load.

For the SSE adapter, `GET` opens the same authenticated stream. Each event's `id`
is the content-addressed `record/id`, not a sequence or a new authority token.
A nonempty `Last-Event-ID` requests retained records strictly after that record in
this topic, followed by live delivery. The relay MUST establish the retained
position, freeze its replay frontier and register live delivery atomically. The
Node SQLite relay and the Matrix relay backed by it implement this boundary.
Unsupported, unknown, foreign-topic or pruned positions return
`409 subscription-resume-unavailable`; there is no silent fallback to now.
An absent or empty header starts from now. UI proxies preserve the header across
authentication refresh. Clients must explicitly refresh retained history after a
409; automatic reconnection is not evidence of completeness across retention or
Matrix history gaps. This remains advisory delivery, not a durable consumer ACK.
Capacity refusal returns HTTP 503 with `Retry-After`. Slow subscribers can still
be closed; resumed replay re-verifies records and preserves the same admission
and topic access policy. Resumption requires both `live` and `history` scope;
a record id cannot upgrade a live-only grant. These rules do not renew grants or
widen visibility.

#### 5.4. Submit a record

```
POST /v1/agora/topics/{topic-key}/records
```

Body: `agora-record.v1` signed by the author. Relay verifies invariants and
returns the canonical stored record (with `relay/received-at`, `relay/id`,
and `relay/hops`) or an error.

#### 5.5. Cross-topic query by subject

```
GET /v1/agora/about/{resource-kind}/{resource-id}/records
  ?since={cursor}
  &limit={n}
  &kind={record-kind}
  &include_flagged={bool}
```

Returns records whose `record/about` list contains an entry matching the
given resource identity, regardless of `topic/key`. This endpoint answers
questions like *what records across all topics refer to this URL / this
product / this node?*. It is a secondary index and MAY be served more
slowly than topic-keyed queries; relays MAY limit its result window.

This endpoint MUST NOT be used as a substitute for topic-keyed queries.
Authors who want their records to be findable under a subject SHOULD
populate `record/about` explicitly; the substrate does not synthesize
`record/about` from topic keys.

### 5.6. Local deployment channels and authentication

When Agora is attached to a Node as a supervised local service, it SHOULD expose
the Agora HTTP API on its own port rather than through the daemon's
request-response middleware proxy. SSE subscriptions are long-lived streams, and
a dedicated port lets the operator decide whether the relay API remains on
loopback or is exposed on a public interface.

The Node-attached deployment has three distinct communication relationships:

| Channel | Direction | Purpose | Token boundary |
|---|---|---|---|
| Lifecycle | daemon -> Agora | readiness, initialization, shutdown | daemon-generated middleware authtok, validated by Agora |
| Host capability API | Agora -> daemon | node identity, capability passport lookup/publication, future policy checks | daemon-generated host-capability authtok, validated by daemon |
| Agora API | UI/CLI/client -> Agora | ingest, query, fetch, subscribe | open in MVP; a separate client authtok MAY be enabled post-MVP |

The Agora middleware SHOULD declare its own operator-facing UI surface through
the middleware module report. The host UI may mount that surface under its local
middleware namespace, but the Agora component owns the Agora-specific views and
operator vocabulary. A Node-attached Agora service SHOULD expose a local
`operator_visibility` status read model covering relay endpoint, namespace
policy, topic ACL, authority-root summary, strict gates, Matrix posture,
HTTP/SSE limits, rate-limit persistence, retention summary, passport state, and
client-auth posture. Full authority-root lists should be shown only on a
client-authenticated local operator surface; unauthenticated status responses
should expose counts and redaction markers instead. This read model is
diagnostic only; it is not a federation protocol and does not authorize publish
or subscribe operations.

The host capability API is a local, authenticated, module-initiated channel.
Agora MUST NOT implement node identity, Seed Directory publication, or
capability-passport issuance itself. It asks the daemon for those host-owned
capabilities, and the daemon remains the broker for identity and passport
policy. In concrete Node deployments this is represented by environment
variables equivalent to:

```text
ORBIPLEX_HOST_CAPABILITY_BASE_URL
ORBIPLEX_HOST_CAPABILITY_AUTH_HEADER
ORBIPLEX_HOST_CAPABILITY_AUTHTOK_FILE
```

If client authentication is enabled for the Agora API, it MUST use a token
separate from both lifecycle and host-capability tokens. Absence of such a token
means open access for development and local-only MVP operation.

### 5.6.1. Agora CLI TLS trust configuration

Local CLI clients MAY connect to Agora over either `http://` or `https://`
base URLs. The CLI TLS trust contract is deliberately small:

- the default HTTPS mode uses the built-in WebPKI root set and rejects
  self-signed or otherwise untrusted certificates;
- `--tls-ca-file PATH` adds one or more PEM-encoded CA certificates to
  the trust store; `ORBIPLEX_AGORA_TLS_CA_FILE` provides the same value
  from the environment, and the explicit CLI flag takes precedence;
- `--tls-insecure-skip-verify` is a diagnostic-only bypass for local
  debugging. It MUST print an operator-visible warning and MUST NOT be
  used in production.

The custom CA mode is for local labs, private CA deployments, and small
operator-controlled federations. It is not a substitute for explicit
relay identity policy. Certificate or SPKI pinning remains a future
extension for public relay deployments that need tighter endpoint
continuity than CA trust alone.

### 5.7. Capability passport semantics for `agora.relay`

The middleware capability report and the capability passport are separate
facts:

- the module report declares capability: "this supervised process can serve
  `agora.relay`";
- the capability passport declares authorization: "the operator officially
  offers `agora.relay` from this node under this issuer, scope, and metadata".

Passport issuance MUST NOT be automatic merely because Agora reports
`agora.relay`. The operator issues the passport through the same host-owned
identity and capability flow used by other passport-backed capabilities. This
allows the passport to be signed by a high-assurance participant or delegated
operator key rather than by an ephemeral module identity.

Operationally:

- Agora without an `agora.relay` passport remains a valid local relay: UI, CLI,
  and local Python clients may still ingest and query records.
- Agora with an `agora.relay` passport becomes discoverable through the Seed
  Directory and eligible for federation according to local policy.
- At startup, a Node-attached Agora service SHOULD query the daemon for its
  current `agora.relay` passport through the host capability API and expose the
  result in its status surface.

The `agora.relay` passport metadata schema is defined in
`doc/project/60-solutions/008-agora/agora-relay-capability.v1.md`. It includes at least the relay API
endpoint, relay role, relay domain, supported transport set, API version, and
advertised canonical topic set.

For the proposed [P110 DNS-free read](110-dns-independent-federation-bootstrap.md#dns-independent-bootstrap),
[P025-012](025-seed-directory-as-capability-catalog.md#service-route-hints)
supplies signed socket addresses for the verified `scope.endpoint`.
The relay needs no OpenDHT registration. Use the existing topic read
(§5.1) with ordinary authorization. Read an explicitly published
`gossip` record from the [Whisper](013-whisper-social-signal-exchange.md)
publication path. Verify the record ID, signature and author authority.
Discovery cannot promote a private signal or grant topic access.

### 6. Reference Backend: Matrix

The first reference implementation of the topic relay role MUST use a
Matrix homeserver (Dendrite or Conduit are preferred for footprint reasons)
as the underlying durable substrate. Rationale:

- Matrix rooms map cleanly to Agora topics (one room per `topic/key`).
- Matrix events are already signed, content-addressed, and ordered in a DAG,
  which matches the `agora-record.v1` invariants.
- Matrix federation provides cross-relay replication without Orbiplex having
  to invent transport.
- Matrix is already cited as prior inspiration for Orbiplex's messaging
  strata.

Mapping rules:

1. A topic MUST be represented as a Matrix room. The room alias MUST be
   derived deterministically from the opaque `topic/key` using a fixed
   transformation, so that the same topic resolves to joinable rooms on
   every relay that carries it. The MVP derivation is:

   ```
   alias = "#agora." + lowercase-hex(sha256(topic/key)) + ":" + relay-domain
   ```

   The hash is computed over the UTF-8 bytes of the already-canonicalized
   `topic/key`. Lowercase hex is used here — rather than the canonical
   Orbiplex `sha256_base64url` convention used for `record/id` — because
   the Matrix room-alias localpart is case-insensitive and restricted to
   `[a-z0-9._=/+-]`; base64url would introduce uppercase letters that
   Matrix would silently fold, breaking deterministic resolution. The
   choice is a Matrix-compatibility concession, not a second content
   address: the authoritative record identifier remains `record/id`.
   Relays MUST NOT derive the alias from parsed or typed parts of the
   topic key; the key is treated as an opaque byte string by the
   derivation function.
2. The relay MUST maintain a separate mapping from `topic/key` to
   human-readable Matrix room names for operator tooling. This mapping is
   advisory; it MUST NOT be used as the canonical identifier of the topic.
3. The default writer MUST carry an `agora-record.v1` in a Matrix event of type
   `org.orbiplex.agora.record.v2`, using the opaque carrier defined below. Its
   base64url author bytes retain the signed envelope, including `topic/key` and,
   when present, `record/about`, without local relay stamps. The initial default
   publication profile uses room v10. Explicit legacy configuration MAY instead
   write `org.orbiplex.agora.record.v1` with the envelope as a JSON object in
   `content`, under its integer-only number restrictions. Readers support both.
4. `record/id` is computed from the Agora canonical payload, not from the
   Matrix `event_id`. Consumers MUST index by `record/id` for citation.
5. The Matrix homeserver's own event signature provides relay-level
   authority; the Orbiplex `signature` field provides author-level
   authority. Both MUST be verified.
6. Matrix E2E encryption MUST be disabled on Agora rooms in MVP; Agora
   records are public by default.
7. The cross-topic `record/about` index from section 5.5 is maintained by
   the relay *outside* the Matrix room model, as a secondary index over
   ingested events. Matrix itself is not asked to answer subject-based
   queries.

### Matrix carrier compatibility correction (2026-10-12)

The legacy v1 object mapping in rule 3 is narrower than Agora's payload contract.
[Matrix canonical JSON](https://spec.matrix.org/latest/appendices/#canonical-json)
allows only integer JSON numbers in `[-(2^53)+1, (2^53)-1]`, without decimal or
exponent syntax. Modern room versions enforce this restriction. A conforming
homeserver cannot carry the ordinary `public-gossip.v1` confidence value `0.5`
in the v1 event object. The observed Conduit `IntConvert` / HTTP 500 is
retained evidence of this mismatch, not a Conduit-specific protocol restriction.
The same boundary affects future accepted payloads with fractional numbers,
including applicable P096 sample content. P026-003's Matrix evidence is scoped
to integer JSON numbers (`confidence=1`).

The replacement direction is an explicitly versioned opaque Agora carrier:
Matrix stores a string containing JSON or base64url of the exact serialized
Agora envelope bytes. Decode once under a byte bound, preserve the envelope,
then apply the existing Agora signature, schema, topic and admission gates.
A Matrix room/event signature remains transport provenance, not Agora authority.
P035-004 below freezes the event type, discriminator, base64url encoding and
legacy-object read policy, and qualifies v2 with fractional confidence. The
write-default decision below adopts v2 as the normal writer and v1 as an explicit
integer-only legacy mode. JSON text remains a future encoding option.

The authoring budget must include carrier expansion and the rest of the PDU.
Base64url of 48 KiB occupies 64 KiB before wrapper or PDU metadata; escaped JSON
strings have content-dependent expansion. The old 48 KiB raw-envelope budget
therefore cannot be transferred unchanged. Derive bounded encoding and metadata
headroom and verify actual events against the [65,536-byte full-event limit](https://spec.matrix.org/latest/client-server-api/#size-limits),
including homeserver signatures. Refuse before signing/publication, without
truncation, when the selected backend budget cannot be met.

### P035-004 opaque carrier decision (2026-10-12)

**Status:** accepted design; implementation and runtime qualification are separate gates.
The transport preserves Agora author authority and auditability without imposing
Matrix's integer-only JSON model on Agora content. `agora-matrix` owns encoding;
Whisper is a consumer. The gossip and signature contracts remain unchanged.

The v2 event type is `org.orbiplex.agora.record.v2`. Its content is:

```json
{"schema":"agora-matrix-carrier.v1","envelope/encoding":"base64url","envelope/bytes":"<unpadded canonical base64url>","relay/id":"<forwarding relay>","relay/hops":1}
```

The immutable buffer contains the signed author envelope without top-level
`relay/received-at`, `relay/id` or `relay/hops`. Hop provenance is unsigned
carrier context; each relay records its own receipt time. Forwarding and replay
reuse this buffer. Typed adapters freeze `JcsV1` once, matching the host
signed-document commitment, and cannot recover discarded JSON spelling. They
never rewrite already frozen incoming, prepared or retained buffers. The host UI
also freezes this representation before HTTP publication, reuses identical bytes
on definite authentication refresh, and binds a local receipt to their digest.
This egress rule does not normalize received author buffers. Decode rejects
padding, invalid alphabet/noncanonical trailing
bits, BOM, invalid UTF-8, trailing non-whitespace data, duplicate decoded keys
at every object level and nesting beyond 128. Verification, content schema,
topic, delegated/nym proof, admission and Whisper disclosure gates still apply.
Malformed v2 never falls back to v1. Read v1 as legacy object content without an
original-byte claim. `json-text` remains a considered future encoding only.

The original pre-release rollout decision defaulted writers to v1 and required
explicit `matrix_carrier_write_version=v2`. The write-default decision below
supersedes that policy: v2 is the adopted default and v1 is explicit legacy.
All participating readers must support v2. There is no room-state negotiation
or automatic downgrade. V1 refuses unsupported numbers before signing.
V2 transaction IDs include both version and
room: `agora.v2.<record-digest>.<room-digest>`. Device/endpoint transaction
idempotency and domain `record/id` idempotency are distinct. Publishing v2 after
v1 must create a new event; retries reuse the prepared carrier bytes.

The first profile is room v10 with the explicitly patched pinned Conduit fixture: 36 KiB author
bytes, 48 KiB base64url, 4 KiB carrier metadata and 12 KiB remaining PDU metadata,
within 64 KiB for the complete Matrix canonical JSON including signatures.
The analytical profile assumes at most 10 auth references, 20 predecessor
references, 44-byte event references, 255-byte Matrix identifiers, one origin
server, two Ed25519 signatures, 128-byte signing-key identifiers and 1 KiB of
other metadata. Count JSON escaping. These are profile assumptions, not universal
homeserver bounds. Keep the historical ingress bound of 48 KiB separate from
creation's 36 KiB; SQLite creation retains its 48 KiB limit. Pre-sign estimates
and final-byte checks precede local publication admission. Actual full PDU
exports must independently confirm the profile.

**Fixture correction (2026-10-12):** the replacement profile is
`conduit-v0.10.15-full-pdu-1`, upstream
`db3776328839604e2a1b0b0bf6cd0e8e98cf5cc5` plus the disclosed
`node:tools/matrix-fixture/opaque/full-pdu.patch`. The initial inspection found
Ruma's content-hash check, which excludes hashes, signatures and unsigned fields.
Runtime boundary testing corrected that incomplete inference: the pinned Ruma
also checks the full signed PDU, with a conservative 65,535-byte maximum;
Conduit maps this refusal to HTTP 400 `M_INVALID_PARAM`. Preserve that response
and the pinned format-check source alongside actual HTTP 413 `M_TOO_LARGE`.
The patch independently checks complete Matrix
canonical JSON after signing and unsigned assembly before persistence and returns
`M_TOO_LARGE`. Pin the source archive, builder and patch digests; retain them with
new reports. Qualification applies to this corrected fixture profile and does
not assert conformance of unmodified upstream Conduit. The historical failed
run remains evidence. See `node:tools/matrix-fixture/opaque/README.md`.

Sources are additive facts keyed by `(room,event_id)`, with author bytes,
record ID, transport context and local admission sequence. Alternative valid
bytes for one ID (including `0.50`/`0.5`) record `alternate-envelope-bytes` and
retain the first admitted source. Legacy provenance never fabricates original
bytes. Replay chooses that first retained source deterministically and reports
missing/pruned sources as incomplete. Sources and relay retention are coordinated.

One receiver owns an account checkpoint. Network, decoding and verification
happen outside the write transaction. Sources, admission decisions, diagnostics
and `next_batch` commit together under S028; index notifications follow commit.
Limited timelines trigger `/messages` backfill to the retained continuity
anchor: 64 events per page, at most eight pages per room per cycle, including
the initial current-end page. Each page commits admitted source facts, rejected
decisions and its pagination token together; verification remains outside the
transaction. Recovery retains constant-size progress, not accumulated events.
The existing 8 MiB bound limits each HTTP response, not total history. Never advance beyond an
unresolved gap; unavailable history records `matrix-history-gap` and incomplete
status. Operator replay supports `source=matrix-carriers` without forwarding.

Local HTTP 201 proves local persistence. The publication read model separately
reports `not-requested`, `pending`, `blocked`, `forwarded` or `rejected-permanent` through
record HATEOAS and `/v1/agora/records/{id}/publication`, under record-read ACLs.
Prepared publications and attempt outcomes are durable S028 facts. Size refusals
and `M_TOO_LARGE` stop retry; transient failures retain bounded retry and bytes.
`M_FORBIDDEN` is transient: three attempts use durable exponential backoff and
respect `retry_after_ms`; exhaustion becomes `blocked`. A HATEOAS POST retry
requires client authentication and topic write access and reuses the same prepared
bytes and transaction. Permanent content/size refusals cannot be requeued.
New room registration preserves the account checkpoint and triggers no-anchor
history backfill, including a non-limited timeline or absence from incremental
sync. Admission uses the same room snapshot as recovery, so registration racing
network I/O cannot establish an unrecovered anchor. Completed bootstrap stores
its start token even for an empty room; first-page facts and completion are atomic.
Preserve Matrix `sender` independently of self-declared relay identity. Optional
sender expectations produce diagnostics rather than author admission authority;
untrusted hops saturate and remain loop hints. Typed v1/v2 bridge reasons and
strict-parser reasons must not depend on diagnostic message wording.


Acceptance extends Story-008's existing report with `matrix-opaque-envelope`:
gossip confidence 0.5, proof-bearing permitted Whisper signals, trace and signed
threshold regression, exact byte variants, two clients, new-client history,
restart, crash boundaries, limited sync/backfill, carrier replay, mixed v1/v2,
malformed/proof/disclosure refusals and creation/full-PDU size boundaries.
Runtime evidence owns process observations and actual requests; conformance and
controlled `M_TOO_LARGE` fault injection are distinct classes. A consistent
fixture SQLite export supplies full PDU hashes/signatures/auth/prev references.
The export retains Conduit's original stored row separately. For room v10 the
protocol PDU omits only its local `event_id` lookup field, since the identifier
is derived from the reference hash; every remaining field is counted.
Matrix canonicalization does not apply Agora NFC. Missing Node PDU evidence,
unresolved gaps, or a Node-publication PDU above the protocol bound prevent
carrier qualification. Cross-check every Node PDU against observed `/send`
acknowledgements. Direct Client-Server boundary sends separately determine
`fixture/full-pdu-enforced`; an accepted oversized direct event is an environment
interoperability risk, not a Node publication failure or success. Preserve this
result independently and never substitute it for the Node gate. The disclosed
corrected fixture supplies a separate positive environment measurement. One
homeserver proves distribution only; it does not qualify federation, production
readiness, all Whisper surfaces or broaden historical P026 confidence=1 evidence.

**Initial measured result (2026-10-12): refused, retained unchanged.** The
implementation is present with
default-v1/optional-v2 writes. Frozen Node `31daa07c` and Orbidocs `5624bcb`
runtime evidence passes four SQLite cases and 17 of 18 Matrix cases, including
confidence 0.5, permitted Whisper signal/trace/threshold paths, exact byte variants,
restart/crash recovery, limited backfill and deterministic carrier replay.
The original combined full-PDU gate failed: pinned Conduit v0.7.0 admitted a
**65,798-byte**
complete canonical PDU above 65,536. Node's 36-KiB author boundary publications
measured 50,042/50,043 bytes; the oversized event used the separate direct
Client-Server protocol path. The qualifier refused closure, including negative
controls against falsified success markers and corrupted artifacts. Retained
reports, full PDU exports and the refusal are at
`node:docs/evidence/matrix-opaque-envelope/README.md`.
The reviewed decision separates Node publication proof from homeserver enforcement;
this initial refused run is never relabelled as qualified.

**Reviewed measured result (2026-10-12): qualified.** Frozen clean Node
`20c4c16c52021582f5536b34b9c04c514f43b323` and Orbidocs
`862586f9547d438b6b76a759505b112e214e755b` reports pass all four SQLite and
21 Matrix cases. The qualifier returns exit 0 at
`node:docs/evidence/matrix-opaque-envelope/2026-10-12-review/qualification.json`.
Host-signed/UI gossip confidence 0.5, permitted inline-proof Whisper signals
from two independent nodes, trace and host-signed threshold, exact author bytes,
restart/crash recovery, limited backfill and deterministic source replay qualify.
Review cases additionally prove durable transient backoff, blocked membership
refusal with explicit retry, late room binding recovery, and authenticated Matrix
sender provenance independent of relay declarations. Record-bound nonce receipts
already share bounded parent retention; expiry/reopen conformance preserves the
same-fact retry rule and rejects reuse for another record.

All **41 Node-created PDUs** are measured completely and matched against observed
`/send` acknowledgements; maximum **50,043 bytes**, within 65,536. Six separate
direct Client-Server boundary events reach **65,534 bytes**.
`fixture/full-pdu-enforced=true` is an independent environment finding for the
pinned, disclosed `conduit-v0.10.15-full-pdu-1` profile. Actual `M_TOO_LARGE` and
Ruma's conservative 65,535-byte `M_INVALID_PARAM` refusals retain their codes and
source provenance. Seven qualifier controls prevent replacing old failures with
success markers, missing Node PDU proof, artifact tampering and path escape.
Both backends retain 59 separate conformance tests without invented HTTP results.

This closes the carrier slice, not unmodified homeserver conformance, all Whisper,
nym issuance, Anon, federation or production readiness. The frozen run used
default-v1/explicit-v2 configuration; it does not prove the subsequently adopted
v2 default. Historical P026 confidence=1 evidence and the global Agora `partial`
assessment remain unchanged. P035-005 separately
owns positive interoperability qualification on an unmodified reference server.

### Matrix write-default decision (2026-10-12)

**Status:** accepted; implemented and qualified separately by P035-006 on 2026-10-14.
This supersedes the pre-release default-v1/optional-v2 rollout policy, without
changing P035-004's qualified transport contract or its frozen reports.

**Context:** no release or deployed infrastructure exists. Maintaining a default
object carrier that cannot carry ordinary fractional Agora content has no deployed
compatibility benefit. The opaque carrier already qualifies author-byte identity,
fractional gossip and the named Whisper families.

**Decision:** omitted `matrix_carrier_write_version` and explicit `v2` select v2.
Explicit `matrix_carrier_write_version=v1` selects legacy object writing, retaining
its pre-sign number refusals and lack of an original-byte guarantee. Readers keep
v1/v2 support for mixed histories, fixtures and retained evidence. No room-state
negotiation, silent downgrade or history rewrite is introduced. Existing prepared
publications retain their recorded carrier version, bytes and transaction ID.

**Consequences:** the initial default publication profile is still room v10 with
36 KiB author creation, 48 KiB historical Matrix ingress and the complete-PDU
budget; SQLite creation remains 48 KiB. Require v2-capable readers for new rooms.
Unsupported room profiles use the typed blocked-publication path. Other room
versions need their own profile; changing the default does not qualify them,
unmodified reference homeservers, federation or production readiness.

**Implementation gate:** satisfied by P035-006 on 2026-10-14. Node selects v2 in
configuration when absent; `CarrierVersion` has no domain-wide default. Clean
Node `42fde666` / Orbidocs `4ecec76` pass five SQLite and 27 Matrix cases on the
unmodified Synapse room-v10 profile. A/B omit the config key; protected confidence-0.5
host/UI signing, forwarding, B sync/read, exact bytes, restart and carrier replay
pass. Explicit-v1 controls preserve frozen intents and typed fractional refusal.
Existing Story-008 report conventions and bounded archive integrity/equivalence
are retained. Old reports keep their actual default-v1/explicit-v2 selection.
Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-14-default-v2/qualification.json`.

### Unmodified reference homeserver qualification (P035-005)

**Status:** qualified reference profile; independent Node and homeserver gates passed.
**Date:** 2026-10-13.

The reference profile selects official, unmodified Synapse v1.162.0 at upstream
`63dc0cbfe514f60743212566374ffeb5e9e295c2`, pinned image digest, PostgreSQL 16.13
and room v10. That frozen Node run explicitly selects v2; P035-006 separately
qualifies the omitted-config path. No homeserver patch, custom validation module or silent downgrade is allowed.
The existing 36 KiB creation and 48 KiB historical ingress profiles remain scoped.

The Story-008 `matrix-opaque-envelope` report retains two independent gates:
every acknowledged Node publication must have a complete canonical PDU within
65,536 bytes; the reference homeserver must separately refuse oversized direct
Client-Server sends while retaining accepted signed PDUs near the boundary.
Direct protocol tests do not qualify Node authoring. Actual request/response and
process observations, the pinned upstream size-check source and complete PDU
exports establish the environment result, rather than proxy or body-size limits.

A consistent read-only PostgreSQL snapshot preserves selected public storage
rows; the same stock Synapse version's room-v10 serializer exports protocol PDUs
with hashes, server signatures, auth/prev references and all protocol fields.
Matrix canonical JSON sizing does not normalize strings through Agora's NFC profile.
The runtime matrix repeats protected host signing of gossip confidence 0.5,
permitted Whisper signal/trace/threshold carriage, exact author bytes and byte
variants, A/B and homeserver/database restart, limited-sync backfill, source-based
replay without forwarding, compatibility and typed refusal/recovery controls.

P035-005 qualified at clean Node `dcc8133c` and Orbidocs `c84df99`: four SQLite
and 22 Matrix cases. Every one of the 42 acknowledged Node PDUs fits 65,536 bytes
(maximum 49,927). Seven separately attributed direct Client-Server PDUs reach
65,535; actual HTTP 413 `M_TOO_LARGE` refusals include 64,901-byte requests, proving
the gate is not merely a request-body ceiling. Content hashes, server signatures
and event IDs are verified through the stock serializer and public server keys.
Retained qualification: `node:docs/evidence/matrix-opaque-envelope/2026-10-13-synapse/qualification.json`.

The initial stock-Synapse attempt failed honestly: resetting the account cursor on
room registration could return a cached initial sync older than the durable anchor.
Node now preserves the checkpoint and bootstraps a room without an anchor through
bounded `/messages`, including rooms absent from incremental sync. Restart/offline
limited recovery and late binding both pass in the fresh qualified run. The failed
report and qualifier refusal remain retained; no Synapse validation code was changed.

P035-005 requires both gates and the runtime cases at clean frozen sibling revisions. A failed environment gate does not erase a passed
Node budget gate. Preserve original Conduit findings and patched-fixture evidence;
one unmodified server does not qualify cross-homeserver federation, all Whisper
or production readiness. Runnable fixture and exporter ownership stays in Node:
`node:tools/matrix-fixture/synapse/README.md`.

### History recovery and evidence retention decision (2026-10-13)

**Status:** accepted; Node implementation and focused conformance completed after
P035-005 qualification. This is not a new homeserver runtime qualification.

**Context and options:** collecting all recovered events imposed a deterministic
8 MiB bootstrap ceiling. An explicit operator limit would preserve that failure
for long-lived rooms. Choose incremental page admission instead: persist each
page's sources, admission decisions and progress in one S028 transaction. The
account cursor and continuity anchor advance only when its pending batch finishes.
Old buffered progress is admitted once; where it omitted the reached-anchor fact,
continuity is rechecked from the retained batch boundary. Empty completion retains
the `/messages` start token without fabricating an event ID.

**Consequences:** total history is no longer bounded by the HTTP response cap.
Crash recovery repeats at most an uncommitted page. Pages arrive backwards, with
events within a page admitted oldest first; retained source sequence expresses
local admission order, not global room chronology. First-source selection and
replay remain deterministic. Exhausting one room's page budget does not skip
the others' recovery work in that round, but one unfinished room still holds the account checkpoint, current timeline
delivery and subsequent sync batches. Eight pages per room per round plus the
five-second retry delay and request/verification time bound each round's work;
unavailable continuity has no finite account-latency bound. A failed current-end
bootstrap request can still stop batch preparation. Per-room independent
sync is a separate architectural change, not implied by this correction.

The direct regression is: skip events before a room binding, bind during prepared
I/O, receive a new event in a non-limited timeline, then backfill the old events
before establishing its anchor. Conformance also covers more than 8 MiB, resume,
empty rooms, atomic rollback, common admission and legacy progress. P035-006
separately qualifies long-history, empty-bootstrap and late-binding runtime below;
P035-005's original source revisions and results remain frozen.

New public evidence larger than 256 KiB uses reviewable reports, qualification and
a complete member/hash index alongside a deterministic archive. Actual bytes stay
retained; hashes alone cannot substitute for runtime observations or PDUs. Initial
retention is in the repository, with no unowned external blob dependency. Bounded
extraction, member integrity and loose/archive qualifier equivalence are integrated
and qualified by P035-006 before archived output is adopted. The existing report
format remains unchanged. Node owns the operational convention:
`node:docs/evidence/RETENTION.md`. Do not rewrite dated loose evidence.

### Config policy, immutable publication intent and retention (2026-10-13)

**Status:** accepted; implemented and qualified by P035-006 on 2026-10-14.

The carrier enum denotes v1/v2 values and has no `Default`. The deployment config
owns `default_matrix_write_version`: absence selects v2, explicit v1 selects legacy,
and `null`/unknown versions/wrong types are errors. Relay constructors require an
explicit account and writer. The first intent per `(account, topic_key, record_id)`
freezes its version. Re-ingest under another config cannot create another version;
operator retry resumes that intent. Legacy multi-version requests are preserved,
with the earliest request selected for scheduling/status. Their prepared frames,
transaction IDs and attempt evidence are not rewritten. The former Node v1-to-v2
republishing case stays frozen historical evidence; new multi-carrier checks use
the direct transport boundary instead. A last claimed attempt without its result
becomes `blocked` with `publication-outcome-unknown` at worker startup, requiring
operator retry; this must not become an invisible, exhausted `pending` request.

History `/messages` filters v1/v2 Agora types. An empty chunk with `end` does not
prove exhaustion: pagination continues to the anchor or absent `end`; token cycles
are diagnosed. A legacy non-Agora anchor is reached once without the filter before
transactional retirement. Empty bootstrap retains a start token without a fabricated
event ID. P035-007 owns future isolation of room recovery from account delivery.

Archive content identity is canonical PAX tar bytes and member hashes; gzip hash
identifies the stored representation, with compression level and zlib versions.
Packing sets fixed tar metadata and a filename-free zero-time gzip header. Bounded
extraction counts actual compressed/decompressed bytes, metadata, files and ratio,
independently of the index. New runs qualify loose files, pack/verify/extract,
qualify again, compare results and only then remove loose payload copies. Retain
both qualification outcomes, including refusal. Historical evidence is unchanged.

### Default-path qualification (P035-006, 2026-10-14)

Clean Node `42fde666799951e00b88c28072ddb59736b32920` and Orbidocs
`4ecec760749730afaffb8e7948ef30c235ca0d40` qualify five SQLite and 27 Matrix
cases. Both independent gates pass: every one of 692 Node-created complete PDUs
fits 65,536 bytes (maximum 49,927); direct Client-Server events reach 65,535 and
unmodified Synapse returns actual `M_TOO_LARGE`. Stock serialization checks event
IDs, content hashes and server signatures. Protected gossip confidence 0.5 and
permitted Whisper signal/trace/threshold families retain exact bytes through
restart, homeserver/database recovery and deterministic source replay.

A/B omit the writer setting; explicit v1 remains legacy. The first publication
intent preserves version/bytes/transaction across configuration changes, including
larger legacy envelopes. Unknown third outcomes restart as blocked for operator
retry. Long history includes 640 fixture-signed records and three separate UI/host
samples, 11,008,420 author bytes, 12 filtered pages and 512 durable records before
crash; all 643 resume, restore in the projection and receive representative
pair/signature checks after replay. Empty bootstrap and non-limited late binding
pass. Refused history holds the observed gap token; a complete prefix may commit
before that gap. One recovering room still delays account delivery (10.32 seconds
measured here, no bound); P035-007 owns isolation.

The existing reports and 1516 payload members have bounded PAX/gzip retention,
with identical loose/extracted qualifications and retained initial refusals.
Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-14-default-v2/README.md`.
Global Agora remains partial. This does not qualify federation, all Whisper, nym
issuance, other room versions or production readiness; P026/P035-004/005 dated
reports remain unchanged.

### Evidence storage review and recovery baseline (2026-10-14)

**Status:** accepted repository cost policy; budget guards implemented in Node.
The proposed reconstruction recipes below are superseded by the measured xz
decision; P035-008a owns compression and P035-008b owns cause capsules.

The P035-006 positive gzip is 38,121,914 bytes and its incomplete-attempt archives
add 62,261,130 bytes across eleven archives. Archiving reduced file count, but
repeated full carriers in
page observations and PDU/source dumps still dominate bytes. Existing evidence is
frozen, with explicit historical storage exceptions; do not rewrite Git history.
Before another long-history evidence commit, deduplicate exact author buffers by
content hash and retain event/source references with lossless reconstruction.
Preserve distinct alternate bytes and complete PDU metadata, including hashes and
server signatures. Require artifact integrity and equal normal qualification
before/after reconstruction; digest-only evidence is insufficient.

New Git retention is limited to 16 MiB per qualified run, 1 MiB per refused
attempt/probe and 4 MiB for all refusals in one profile campaign, including controls
and review files. These are repository cost limits, independent of protocol and
decoder limits. Failed attempts may retain reports, the actual original refusal
and cause-related artifact dependencies instead of unrelated full passing-case
payloads. Declare omissions; a cause capsule is incomplete evidence, not a full
qualification archive. Oversize output stays private until reduced or retained
under an accountable immutable external-storage contract; no automatic budget
increase. Node owns exact checks and procedures in `node:docs/evidence/RETENTION.md`.

P035-007 compares against 64 events per filtered page, eight pages per room per
round (at most 512 events, including current-end bootstrap), five seconds between
unfinished rounds, `/sync` timeline limit three and an 8 MiB per-response HTTP cap.
The frozen run restored 643 records over twelve pages; 640 fixture-signed buffers
totaled 11,008,420 author bytes, plus three UI/host-sign samples. Its 10.32 seconds
starts at B startup and includes the deliberate crash/restart after 512 durable
records, polling and source checks. It does not measure isolated steady-state
throughput. Retain scale, actual pages/events per round, restart overhead and
other-room delivery timing for comparable available/unavailable-history workloads.

The unfiltered non-Agora-anchor branch preserves only earlier development state;
it is not required by the v1/v2 wire-reader contract. There is no released/deployed
infrastructure to migrate. P035-007 should retire it during the recovery redesign,
specify developer-state reset/refusal and keep the direct non-limited late-binding
regression. P097 provides a pre-release precedent in Messaging, not a blanket
norm for transport migrations. This review does not change qualified runtime code.

### Measured xz retention and separate cause capsules (2026-10-14)

**Status:** accepted; 008a qualified on historical data; 008b qualified on new runtime.
The earlier recipe/pool decision is superseded, with the historical evidence frozen.

A private conversion of the 115,261,440-byte P035-006 tar using actual liblzma
5.8.3, LZMA2 preset 6, 128 MiB dictionary and CRC64 produces 12,212,980 bytes.
Existing controls bring the total to 13,011,948 bytes, within 16 MiB. The original
tar hash, 1516 members, two reports and ordinary qualification are identical.
This measures storage on historical data, not new Matrix runtime behavior.

P035-008a uses a v2 tar+xz wrapper with actual compressor parameters/version,
a 256 MiB decoder memory limit independent of metadata, all existing streaming
ceilings, one stream and no trailing bytes. v1 remains readable. No recipes,
JSON rewriting or harness changes are required. Qualify the committed tool on
private historical copies; retain a small reproducible proof and source refs,
not another 12 MB copy in Git. Tar/member hashes identify the preserved content.

P035-008b is independent: per-case witness indices bound by original report
hashes, dependency closure, explicit cause selection and cause-only capsule
verification and actual runtime/qualification/retention refusals within 1 MiB per
capsule and 4 MiB per campaign. Success at one stage must not be relabelled when a
later stage refuses. It requires a new full Synapse/SQLite run because the harness
changes, plus boundary-PDU and long-history refusal tests. Oversize necessary
material remains private; no automatic trimming or budget increase. Parent 008
closes only when both children close; 008b does not block 008a or the next
qualified positive evidence after 008a. Global Agora remains partial.

P035-008b is qualified on 2026-10-14 at clean Node `bc83d310` / Orbidocs
`a515a5d`: 27 Matrix and five SQLite cases on stock Synapse 1.162.0 room v10,
with independent Node/homeserver gates, confidence 0.5, permitted Whisper
families, immutable bytes, restart/replay, empty bootstrap and 643-record
long-history recovery. Ordinary qualification is identical before/after bounded
extraction. The full retained set is 13,245,341 bytes. Three cause-only capsules
retain actual history HTTP refusal, two changed near-boundary PDU integrity
refusals and a separate retention refusal after qualifier success; each fits
1 MiB, and their collection is 1,508,971 bytes within 4 MiB. Necessary missing
dependencies and substituted witnesses refuse. Evidence:
`node:docs/evidence/matrix-opaque-envelope/2026-10-14-capsules/README.md`.
Both children and parent 008 are done. P035-007 remains open; this does not
qualify federation, all Whisper or production readiness.

### Matrix Carrier Tracker

Post-qualification review (2026-10-14): the profile owns typed cause predicates,
dependency declarations and witness selection. Shared storage tools execute only
closed data checks. New cause manifests declare `observed`, `fault-injected` or
`synthetic-input`; integrity qualification binds the exact paths from a typed
ordinary-qualifier refusal. Retention proves an attested measurement receipt,
not reconstruction of omitted private input. Frozen 008b v1 capsules preserve
their original limits and require their pinned verifier; corrective subsets are
storage/diagnostic conformance, not new runtime. The main-tree gate formerly
blocked by membership edits now passes.

Review conformance passed at clean Node `8d46afc0` / Orbidocs `0b758ee`:
all 32 witness indices are byte-identical and ordinary qualification is unchanged.
Corrected v2 cause subsets occupy 1,516,502 bytes, with exact typed refusal-path
binding and actual diagnostic qualifier source. Original plus corrected refusal
collections total 3,025,473 bytes within 4 MiB per campaign/profile. Ten completed
sets are frozen. Evidence:
`node:docs/evidence/matrix-opaque-envelope/2026-10-14-capsule-review/README.md`.
This review qualifies storage and diagnostics; the original runtime pins remain.

Accepted cost boundary: 136 MiB aggregate Matrix-area bytes, separately for
retained/staged files and distinct historical/current Git blobs. Registered
tracker/campaign IDs bind one profile; refusals also share 4 MiB per profile.
The three completed 008a/008b evidence sets are frozen. P035-009 must decide
accountable external retention before another full runtime campaign and no
later than 2026-11-14; pending it, no new full qualified set above 256 KiB may
enter Git. The existing 16/1/4 MiB local limits remain unchanged.

This transport continuation is independent of AD publisher migration and keeps
its status here; S008 Agora P18 links to this row.

### Independent recovery implementation contract (2026-10-16)

**Status on 2026-10-16:** implemented with focused runtime qualification; then
P035-007 **partial**. The full 2026-10-19 closure is recorded below.
P035-007 introduces accepted /
rejected / deferred admission, local attempt-time claim evaluation and persisted
admission evidence for replay without current-time admission or nonce reservation.
First carrier and topic sequence denote local finalization order, not a common
room chronology. Public UI labels records recovered later.

One account cursor records durable reception, including deferred inbox material;
room checkpoints and unresolved history intervals are independent. Two workers,
one request per room and fair one-page scheduling use a 35-second history timeout
and no built-in HTTP retry. History 429 imposes an account-history cooldown only.
Binding revisions are checked at commit. Local operator-only P072 capabilities
provide CAS-bound inspect/retry/accept-gap; acknowledged gaps stay incomplete.
Old nonempty recovery state requires explicit control reset, preserving sources.
The Node-owned exact contract is `node:agora-relay-matrix/docs/ROOM-RECOVERY.md`.

The per-room-recovery-v1 qualifier rejects old account-blocking expectations in
long-history, sync-gap, sync-gap-refusal and late-room-binding. A shared content
pool supplies deterministic fixture payloads; topic-bound author envelopes and
signatures remain distinct. A synthetic-input xz sizing forecast measured
14,278,751 bytes; it is not an upper bound or runtime qualification.

Four focused cases qualify on unmodified pinned Synapse v1.162.0 at clean Node
`5d5392b2` / Orbidocs `b3813122`: blocked history with continuing confidence-0.5
host-signed delivery, operator CAS/acknowledgement/restart/retry and source replay,
two hung workers with continuing sync/publication, and observed 429 backoff.
The strict retry observation is 5.863827 seconds after a 5000-ms response; the
third room starts at 35.004141 seconds after two held requests. These are single
observations, not latency bounds. Durable whole-second deadlines add conservative
rounding; queue delay remains explicit. The 181979-byte focused archive preserves
identical loose/extracted qualification; three observed setup refusals and the
earlier strict timing refusal occupy a separate 335456-byte collection in the
same campaign. Original results remain unchanged.
Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-16-room-recovery-focused/README.md`.

This qualifies focused room isolation only. Full PDU, Whisper, SQLite, the complete
admission matrix and large fairness workloads were not rerun. P035-009 still
blocks the full 31-Matrix/five-SQLite campaign, so P035-007 remains **partial**.
The retention decision remains due 2026-11-14; global Agora stays partial and
federation/production readiness is not raised.

Restart review (2026-10-16) found that publication-bound topics outside
`canonical_topics` were absent from memory after restart: sync could advance while
silently skipping their events. The fix restores every active stored binding
before first sync and removes the receiver's second topic registry. Three new
conformance regressions pass (344 selected Agora tests). The older `5d5392b2`
focused proof remains frozen and does not qualify this changed receiver. Fresh
focused-v2 qualification passes five cases at clean Node `b0a44ade` / Orbidocs
`aee179e`, including that exact publication/restart path: non-limited sync, unchanged
binding, B API/index, signature and source replay. The complete retained set is
192528 bytes with identical loose/extracted qualification. The new cadence repeats
hung-worker and 429 isolation; observed retry is 6.042543 seconds after 5000 ms.
Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-16-room-recovery-restart/README.md`.
The future full campaign has 31 Matrix/five SQLite cases and waits for P035-009;
P035-007 stays partial.
Idle workers poll once per second, with up to one second of discovery delay and
no sleep under the relay lock. A binding revision race still retries the account
transaction without advancing its checkpoint. P035-010 owns excessive Retry-After
policy; this fix does not silently shorten the homeserver's lower bound.

### Retention and excessive-delay closure contract (2026-10-19)

The operator selected a dedicated retained-evidence subtree of the DEV acceptance
volume as the first external-to-Git filesystem store. Owner: Node public-evidence
retention maintainer. No automatic deletion; keep bundles until explicit reviewed
retirement or verified migration. Store immutable inventory-addressed complete
sets, reject replacement, and prove fresh empty-directory retrieval plus ordinary
qualification. Committed metadata uses a store id/digest rather than private
paths. This local profile does not claim an independent backup or public hosting.
P035-009 is complete for this local filesystem profile: committed tool revisions
published the unchanged historical focused proof under its inventory identity,
freshly retrieved it, checked all bytes and re-ran ordinary qualification with
an identical result. Unavailable/corrupt-store controls refuse. The small receipt
is `node:docs/evidence/matrix-opaque-envelope/2026-10-19-external-store/README.md`.
This is retention conformance, not new runtime qualification. Original
Git/retained-set budgets and frozen history remain unchanged.

The first full 34-Matrix/five-SQLite recovery campaign now qualifies runtime at
Node `1bc523a6` / Orbidocs `5993f7d0`, but its original 128 MiB dictionary archive
refuses retention at 19,058,130 bytes. The successful runtime outcome stays
unchanged. A measured explicit 192 MiB writer profile compresses the same
343,388,160-byte deterministic tar to 14,233,148 bytes and preserves its exact
hash under the existing 256 MiB decoder bound. Node may expose this as an explicit
bounded writer choice; default 128 MiB, format v2, tar/member identity and all
retention/decoder budgets stay unchanged. Full closure still requires the actual
complete-set measurement and fresh retrieval/ordinary qualification.

P035-010 uses deployment `matrix_history_max_retry_after_ms` (default300000,
range1000..3600000). Larger server delays create an explicit durable history
block with original delay/not-before metadata. Sync/publication and deferred
admission continue. No new account history request starts before the server
lower bound. Existing local-operator retry requires task CAS and refuses before
not-before; later retry is audited. Gap acknowledgement never clears the bound.
The exact Node contracts are `node:docs/evidence/EXTERNAL-RETENTION.md` and
`node:agora-relay-matrix/docs/ROOM-RECOVERY.md`. The full closure result below discharges that runtime gate; design decisions alone
do not qualify a campaign.

### Full independent room recovery qualification (2026-10-19)

P035-007 and P035-010 are **done for `per-room-recovery-v2`**. Clean Node
`1bc523a63130d8b4707c84d90b0278cad63f843d` / Orbidocs
`5993f7d0644e65d1d29921b9a56182023cb58e2d` qualify 34 Matrix and five SQLite
cases. Both independent gates pass on unmodified Synapse 1.162.0/PostgreSQL 16.13,
room v10: all 2041 Node-created complete PDUs fit 65536 bytes (maximum 49927),
with direct protocol boundary/refusal measured separately. Confidence-0.5 gossip
and permitted Whisper signal/trace/threshold families preserve exact author bytes
through restart and replay. The complete final snapshot retains 2048 full PDUs
and distinct homeserver source rows with verified hashes and signatures.

Long history restores 643 records (640 fixture-signed and three UI/host signed)
over 12 pages after a crash at 512 durable records. Other-room delivery precedes
completion (6.215358 s observed). Two 640-record held-worker histories preserve
sync/publication; the third history starts after 35.004563 s. Ordinary 429 retry
is 6.025411 s after its response. These observations are not latency bounds.
The deferred real scoped-claim suite preserves its durable inbox, later accepts
exactly once and replays retained admission without current verifier availability.
Late history evaluates the local clock and preserves its expiry-specific rejection.
A 15000-ms server Retry-After against a 5000-ms fixture policy persists an explicit
block across restart, refuses early CAS retry with HTTP 409 and later recovers.

All 4315 logical members, two reports and ordinary qualifications match after
extraction. Explicit 192 MiB XZ compression retains the identical 343388160-byte
tar in a complete 16511847-byte set; publication including external controls is
16515590 bytes, within the unchanged 16 MiB cap. Default writer remains 128 MiB;
reader ceiling remains 256 MiB. The earlier 19058130-byte retention refusal stays
preserved as an attested measurement receipt with its successful runtime result.
Fresh retrieval from the adopted local store requalifies identically. Git controls
occupy 2282442 bytes and contain no duplicate payload. Retention tooling was tested
separately at Node `384c7324` / Orbidocs `0a0fffa9`; it does not change runtime.

Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-19-room-recovery-full/README.md`.
Earlier incomplete campaigns/development probes remain private with original
outcomes. The debug fixture pins a 60000-ms attachment budget for over 2000 records;
production defaults and the 35-second history timeout are unchanged. UI samples
unlock before preview; P095 inline-unlock acknowledgement remains separate.
The retained store is one local volume with reviewed retirement, not independent
backup/public hosting. Agora stays partial; no federation, all-Whisper/issuance,
production or automatic release-readiness claim follows.

### Review correction: credible delays and retained refusals (2026-10-19)

History Retry-After has a fixed local credibility ceiling of 86400000 ms (24 h),
separate from the deployment automatic-wait threshold. A value at or below that
ceiling keeps its conservative checked not-before deadline. A larger value or an
unrepresentable deadline is `matrix-history-retry-after-implausible`, with no
trusted not-before. Preserve the exact original delay as a decimal string.
The account's history remains explicitly blocked until operator action; live
sync, publication and local deferred admission remain independent.

`agora.matrix.recovery.ignore-implausible-retry-after` is a new host-local,
LocalControlOnly P072 operation. It requires active local operator authority,
task id, inspected revision and a nonempty bounded reason. In one transaction it
revalidates the active binding and implausible state, records actor/reason/original
delay, clears only that task's limit and rearms it. It cannot clear a credible
server floor or any other task's block. Ordinary retry cannot bypass implausible
state. Previously retained oversized development limits must expose the same
escape without editing carrier/source bytes. A detached room cannot clear a limit;
a parked task exposes the escape after an active rebind and fresh inspected CAS.
Public views hide room ids/tokens.

Observed incomplete attempts must be retained as cause-only capsules in the
adopted append-only store, with small Git references and fresh cause verification.
The generic store supports full qualifications and cause-only capsules without
Story-008 predicates. Preserve original reports, actual qualifier refusal and
minimal bound observations. Predicates describe what the original evidence
proves (authoring HTTP 423, admission nonconvergence, receiver exit during restart),
not an unretained root-cause analysis. Origin and evidence strength remain explicit;
cause verification never means full qualification. Complete capsule bytes,
including external controls, count toward 1 MiB/capsule and 4 MiB/campaign/profile.
Historical successful/failing evidence is immutable.

Next large or expanded campaign is gated by P035-011, not a larger dictionary or
budget. P035-012 owns an independently qualified second copy; until then one-volume
scope stays explicit. Fresh verification of every release-relevant bundle is a
mandatory manual pre-release step under S020; missing/corrupt material blocks that
step. P035-013 owns proactive S039 notification and bounded batch CAS, using the
existing local operator boundary rather than granting authority through a button.

Fairness comparison baseline (single run, not an SLO):

| Parameter / observation | Qualified 2026-10-19 value |
|---|---:|
| History workers per account | 2 |
| Records in each of two large held-worker rooms | 640 fixture-signed |
| Separate long-history room | 640 fixture-signed + 3 UI/host signed |
| Filtered page / room round | 64 events / 8 pages, then 5 s room pause |
| History HTTP timeout / internal retry | 35 s / 0 |
| Sync timeout / timeline limit | 1000 ms / 3 |
| Debug fixture attachment budget | 60000 ms |
| Other-room delivery before 643-record recovery completed | 6.215358 s |
| Third history start after both workers were held | 35.004563 s |

The five-second room pause is a retry lower bound, conservatively rounded to a
whole-second deadline; queueing and polling may add delay. It is not an exact
five-second scheduling period.

Baseline source: clean Node `1bc523a6` / Orbidocs `5993f7d0`, unmodified Synapse
1.162.0/PostgreSQL 16.13, room v10, retained full recovery report. Later scheduler
changes must record the same scale parameters and distinguish startup/polling from
request latency; these observations do not establish a bound.

Review closure: the separate `history-delay-credibility-focused-v1` proof at
clean Node `ac386090` / Orbidocs `fbba8e73` qualifies four cases on unmodified
Synapse 1.162.0 / PostgreSQL 16.13. Both u64 maximum and ten-year delays persist
as implausible across restart, refuse ordinary/public/stale/unreasoned control,
and resume history plus exact-source replay only after the audited operator CAS.
Exactly 24 h stays credible and cannot be overridden. Live host-signed confidence
0.5 gossip and UI continue. Reviewed qualifier `121c19fb` checks actual restart,
inspect, audit, replay and source-row observations; it is later than runtime and
does not alter its source snapshots. Complete retained proof with external
controls is 142758 bytes, default 128 MiB XZ, within the 256 KiB focused boundary.
Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-19-delay-credibility-focused/README.md`.

Three original incomplete attempts now have complete externally retrieved
cause-only capsules (437246 bytes including their references/receipts, plus the
collection README), with exact reports inside the compressed logical archive.
The first new probe's incorrect public-body status expectation also has its
original refusal capsule, rather than a renamed success. Complete profile refusals
remain below 4 MiB and every capsule below 1 MiB. Readable references:
`node:docs/evidence/matrix-opaque-envelope/2026-10-19-review-refusals/README.md` and
`node:docs/evidence/matrix-opaque-envelope/2026-10-19-delay-probe-refusals/README.md`.
Two fresh reads verify each original cause; current-store availability must still
be freshly verified before release. No frozen history, full-PDU/runtime scope,
retention budget, dictionary default or global Agora assessment changes.

### P035-011 source-observation decision (2026-10-19)

Accepted design, implemented and qualified on 2026-10-20 for the source-evidence
profile below. This closes P035-011 without changing global Agora partial status.
The Node-local contract is `node:docs/evidence/SOURCE-OBSERVATIONS.md`. It preserves
traceability and evidence boundaries while reducing repeated capture buffers,
without changing signed bytes, transport or recovery scheduling. Reports select
`public-evidence-observations.v2` only through `evidence_observation_format`;
unknown or mismatched versions refuse without shape inference or fallback.

Each run owns self-contained SHA-256 raw-object packs up to 32 MiB and an index
bounded to 8 MiB. Each observation retains its ordinal, process/time, case, source
and fault-injection context. A/B/source/replay first observe their own bytes. Full
PDUs and homeserver source-row artifacts stay indivisible with distinct provenance.
Only a structurally valid v2 carrier with strict relay-free author JSON, whose
decoded bytes re-encode to the exact observed canonical base64url string, may use
that transform; all other representations remain literal. Storage eligibility
does not establish signature, proof or admission validity. No recipes, hex or JSON
rewrite is introduced.
Readers are lazy and bounded; cross-run lookup and incomplete capsule dependencies
refuse. Archive safety limits and all retention budgets stay unchanged.

Before runtime harness edits, convert a private copy of the frozen 343388160-byte,
4315-member full proof and require identical retained values, author/PDU bytes and
ordinary qualification. Measure XZ categories, whole and leave-one-out variants
(non-additive), member counts, memory, 16 MiB full-set fit at 128 MiB dictionary
and new Git evidence controls <=256 KiB. Compact external references pin manifest,
member-index and object-index digests; fresh retrieval validates actual material.
A failed historical gate leaves partial status without a larger dictionary,
budget, campaign alias or automatic PDU sampling.

Only then integrate source capture and qualify fresh 34 Matrix/five SQLite cases
on pinned unmodified Synapse, including full PDU, confidence 0.5, existing Whisper
families, history, restart and replay. Dual inline/reference views prove coding
and reference equivalence, not independent capture; timings disclose dual-write
I/O. Closure requires identical loose/extracted/fresh-retrieved qualification and
all budgets. Agora remains partial; P035-012 and P035-013 remain todo.

Historical conformance passed at clean Node `3b06e1b4` / Orbidocs `51de82e9`:
the existing 34-Matrix/five-SQLite ordinary qualification is identical for
original/source views, after extraction and fresh retrieval. The private converted
candidate measured 15201407 complete bytes at the default 128 MiB dictionary and
5878 bytes of prospective compact controls. A later supplemental private candidate
at tools Node `ee64042f` / Orbidocs `a2addea1` measured 15209692 complete bytes and
6126 bytes of prospective controls. It distinguishes standalone category needs
from zero marginal cost when PDU/stored-row bytes coincide; category sizes are
not additive. Git keeps a small historical measurement report pointing to the
original frozen input, not another converted full archive or an adopted runtime
bundle. The supplemental measurement does not replace the first result or renew
runtime qualification.

Fresh runtime qualification on 2026-10-20 at clean Node `ee64042f` / Orbidocs
`a2addea1` passes all 34 Matrix and five SQLite cases on unmodified Synapse
1.162.0, room v10. The same-capture legacy/source values, non-representation facts,
exact author bytes (including distinct `0.50`/`0.5` encodings) and ordinary results
match, also after archive extraction and fresh external retrieval. Full evidence
retains 2048 indivisible PDUs and 2048 independently observed stored-row artifacts;
all 2041 Node PDUs fit 65536 bytes, maximum 49927. Node and homeserver gates remain
separate. Qualified Whisper scope is signal, trace and threshold only.

Complete retained evidence is 15220597 bytes within 16777216, with a 15161024-byte
XZ payload, 164802560-byte tar and 289 members. Writer dictionary is the default
128 MiB; the reader remains bounded to 256 MiB. Compact Git controls are 5878 bytes,
compared with 2282442 bytes for the earlier full recovery proof. All new public
proof metadata totals 49484 bytes in Git, including those runtime compact controls;
this aggregate is distinct from the per-reference cost. Conservatively charging
all new collection metadata, including the small historical reports and README,
counts the 5878 runtime controls once and totals 15264203 bytes within 16 MiB,
leaving 1513013 bytes. Member/object indexes remain in the complete store with
explicit Git digest pins. No budget,
PDU coverage or historical archive was weakened. Same-capture dual-write timings
(7.211888 s other-room delivery; 35.0048 s third-history start) include extra I/O
and do not replace the 6.2 s / 35 s baseline or establish bounds. Evidence:
`node:docs/evidence/matrix-opaque-envelope/2026-10-20-source-observations/README.md`.
At that P035-011 checkpoint, P035-012/013 remained todo and Agora partial. This one
homeserver/local-volume profile does not qualify federation, independent backup,
nym issuance, all Whisper or release/production readiness.

### P035-012: adopted mirrored evidence protection (2026-10-20)

The operator selected a secondary mirror whose first physical member overlaps
the primary store and whose second online member is a separate device. This
explicitly adopts `primary-media-loss-with-overlapping-mirror` protection instead
of disjoint media. Both owner/retirement profiles remain unchanged, and original
per-location `independent_backup: false` facts are preserved. Host, power,
administration, site, the shared member and mirror-management risks remain.

Clean Node `dc996b24` / Orbidocs `83c77609` qualifies actual secondary-only
recovery of eight exact bundle identities and 32517795 original file bytes per
logical store. Four full/focused sets and four cause capsules return their exact
original qualification or cause-verification results. A real OS sandbox denies
the primary and previous capture/temporary roots before and after fresh bounded
extraction. Full-PDU and author-byte predicates remain those of the original
profiles; no new Matrix runtime is claimed. Mounted mirror reads and online
member observations do not prove an actual detached-member recovery exercise.

A separate clean Node `70d507cb` / Orbidocs `83c77609` release rehearsal performs
sixteen fresh retrievals, covering both locations and every selected bundle.
The v2 release attestation binds the attempt, candidate, ledger/profile hashes,
trusted tools, policy and evidence inventory. The actual outer gate accepts this
retention check and rejects another attempt id; other release checks are
explicitly unqualified. Historical receipts cannot authorize a new candidate.
Small custody/procedure archives qualify identically before and after extraction.
Additional original results from temporary locations are deduplicated and held
without changing their old outcomes or deleting sources. A private oversized
retention-refused original is not admitted as a public qualified bundle.

Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-20-replica-recovery/README.md`.
This closes P035-012 for the operator-adopted protection level and manual
procedure. Automatic maintenance, independent-host recovery, federation, all
Whisper and release/production readiness remain outside this result. P035-013
stays todo and global Agora stays partial. Existing retention budgets remain.

### P035-013 recovery attention contract (2026-10-23)

The accepted implementation slice keeps Agora recovery facts, daemon-owned S039
attention and current local operator authority separate. Indexed redacted attention
facts commit with recovery; the host reads at most 64 per page through
`agora.matrix.recovery.attention.read`. S020 runs a nonoverlapping five-second
source adapter with one page per launch. Durable S039 acceptance precedes cursor
advancement; idempotency covers lost replies/restart. Existing blocks, deadline
eligibility, resolution and reblocking remain recoverable without raw Matrix
tokens or automatic retries.

Only ordinary retry is batchable: `agora.matrix.recovery.retry-batch` accepts
1..32 unique task/revision pairs and a request ID within 4096 input bytes. Each
item has its own authority/CAS checks, transaction and durable outcome. Exact
request replay returns prior outcomes; changed content refuses. Remaining work
needs fresh authority and the original CAS. Accept-gap and implausible-delay
exceptions remain reasoned single actions. Notifications never grant authority.

Focused qualification passed on 2026-10-23 at clean Node `885a78fd` / Orbidocs
`b16312f6`: 12 stock Synapse v1.162.0 room-10 cases and five SQLite cases (four
runtime, one separate conformance). Actual S039 queue/API/private UI, no-JS
redacted controls, current authority/original CAS, mixed-batch receipts, credible
floors, labelled crash/reply-loss, restart and carrier/S039 replay pass. The 35
complete PDUs retain separate Node and homeserver gates; 28 Node-created PDUs
have maximum 1,880 bytes. Exact author bytes and ordinary source/legacy,
loose/extracted and fresh dual-store qualification agree.

The complete proof is 357,068 bytes at XZ 128 MiB. An actual journal-lineage defect
was fixed and its original observed refusal remains a 22,098-byte cause-only
capsule. The nine-set replica inventory was separately qualified under primary
and previous-scratch read denial. Historical full campaigns retain their scope;
Agora stays partial, and P035-014, OS notifications, federation and release
readiness remain outside this result. Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-23-recovery-attention/README.md`.
Node contract: `node:agora-relay-matrix/docs/RECOVERY-ATTENTION.md`.

### P035-014 optional supervision contract (2026-10-23)

Accepted scope: an opt-in `evidence-supervision` middleware package owns developer
retention supervision. It is absent from normal profiles. The daemon supplies only
a generic, currently authorized S020 module-job adapter with host-approved per-job
budgets. S039 is consumed through `notification.create`; status belongs to the
module, not a new domain-specific host capability.

This is session-bound supervision: it observes only while the daemon, S020 and
package run. Off-session degradation is noticed on resumption, not by an external
watchdog. Calendar age continues during downtime. A full fresh candidate-bound
manual release verification remains mandatory.

Topology is inspected every 15 minutes and expires after 30. Parse structural
AppleRAID plist and check the adopted separate member as well as aggregate status
and rebuilding. OS access denial is distinct from absence; TCC attribution needs
additional evidence. Online is not a physical-member scrub.

Sample at least min(N, max(2, ceil(N/7))) identities per store/day with rolling deadlines,
six-day refresh eligibility and seven-day coverage, conditional on availability
and a feasible budget. Admission reserves one failed attempt plus one success
per pair and a finite six-hour backoff within the one-day margin; repeated or
permanent denial is an explicit overdue result. Preserve
per-store progress and backoff without starvation. One sample lease and OS lock
cover scheduled/run-once/restart paths; expiry is interruption, never proof of
reaping. A stale worker cannot commit after replacement.

Before selecting budgets measure every selected set three times at each location.
Class timeout is twice the observed maximum rounded up to 30 seconds, at most
30 minutes, plus 30 seconds for S020 teardown. Scratch capacity is twice measured
peak plus 64 MiB. Workers have OS-enforced read-only store/tool access, scratch-only
writes and no network. Qualifiers requiring Git use explicitly declared
`integrity-only:release-context-required`; periodic sampling never creates a Git
checkout and never silently weakens an ordinary qualification.

Keep topology/freshness incidents separate from each store/bundle integrity
incident. Freeze semantic events and notification outbox atomically; duplicate
requests retain the same payload/key. Recovery requires the separate member back
in the adopted online/not-rebuilding state, current observations, no overdue
coverage and successful rechecks of failed samples. Acknowledgment grants no
repair authority. A monthly operator maintenance record describes method/scope;
filesystem verification is not called a mirror-member scrub.

Known preparation failures after an attempt is acquired, OS failures and malformed
worker results become durable `unknown` observations, release completed sample
leases and preserve finite backoff. They cannot reuse an earlier healthy result.
Native probes reserve cleanup/output time inside their outer worker deadline.
Measured class budgets and the existing 16/1/4 MiB and cumulative limits stay unchanged.

Focused qualification completed on 2026-10-23 at clean Node `62bea078` and
Orbidocs `c43352b6`: eleven launchd/daemon/S020/S039/Node-UI cases and all eighteen
store/identity pairs (ten ordinary qualifications, eight cause-only checks).
Actual 15-minute topology, stale heartbeat, injected raw-plist/media access and
byte failures, worker/daemon interruption, idempotent S039 redelivery and both
projection replays pass. All thirty-six package and nine harness controls pass.
The 84137-byte original retained set and 96361-byte public archive/review directory
stay within unchanged budgets; new Git metadata is 23709 bytes. Loose/extracted
and fresh primary/mirrored-store qualifications are identical. The proof uses
an allowed small self-contained archive, preserving the existing nine-identity
adoption without a supervisor-proof self-reference. Earlier failures keep their
original reports and refusals, not a new passing classification.

Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-23-replica-supervision/README.md`.
Review: `node:docs/audits/P035-014-REVIEW-2026-10-23.md`.
P035-014 is done for this optional session-bound profile. No permanent watchdog,
off-session coverage, physical-member scrub, transport/federation renewal or
release readiness follows; full manual candidate-bound verification remains
mandatory and global Agora/S039 remain partial.

### P035-014 post-qualification identity correction (2026-10-23)

Keep the completed session-bound proof immutable. New supervision provisioning
uses an explicitly adopted `public-evidence-media.v2` binding: IORegistry hardware
serial/product identity for physical distinctness, and AppleRAID set/member UUIDs
for mirror membership. Attachment path, port/hub and BSD names are observation
locators, not identity. Missing/ambiguous serials refuse; replacement requires
reviewed adoption. The original path-based adoption is retained as history.

The exact daemon executable is a separate OS-access qualification baseline.
Compare the actual launching parent at startup and topology refresh; a changed
binary produces `os-access-qualified-binary-changed`, with unknown protection and
instructions to repeat background qualification. A pre-launch check remains
available when OS denial prevents loading the module. Ad-hoc signatures may need
a renewed OS grant after rebuild; no EPERM-to-TCC inference or automatic grant
is permitted. Stable signing can preserve a requirement but is not provisioned by
this developer package.

Calendar overdue pairs after downtime share one freshness incident, including the
count. Per-pair integrity incidents require an actual failed verification. Manual
maintenance age becomes informational at 35 days and does not alter protection.
The generic module-job deadline/failure contract is owned by S020 and referenced
by P072. See `node:docs/audits/P035-014-IDENTITY-REVIEW-2026-10-23.md` for distinct
conformance, fresh retrieval and runtime-delta evidence.

The review delta passes at clean Node `3a4be8ee` / Orbidocs `c93d5261` using the
unchanged previously granted daemon: actual parent/native topology, explicitly
injected digest mismatch with S039 and restored observation after restart. Its
ordinary qualifier declares only `identity-review-delta-only`; original failed
fixture diagnostics remain preserved. The 16489-byte original retained delta
qualifies identically loose/extracted and after fresh reads at both stores. The
new active media-v2 adoption separately verifies all nine release identities at
both locations, including actual primary/previous-scratch read denial on secondary.
Forty-four package, fourteen harness/qualifier, twenty-four replica and twenty-six
storage controls pass. See
`node:docs/evidence/matrix-opaque-envelope/2026-10-23-replica-identity-review/README.md`.
No rebuilt-daemon TCC refusal or full eleven-case renewal is inferred.

### P035-014 deadline containment follow-up (2026-10-24)

The integration review preserves the already adopted stable-media/OS-access,
overdue-coverage and informational-maintenance corrections above. It additionally
charges one monotonic deadline across the optional Python SDK ingress, worker
queue, validation, controller preparation and child cleanup. A second topology
worker cannot restart the spent budget; missing time records unknown. The generic
host refuses submillisecond budget exhaustion before dispatch. Bounded channel
response saturation retires the session without blocking teardown or replaying
an effect. S020 owns these generic deadline/failure boundaries.

Conformance and merged-tree regression are recorded in
`node:docs/audits/RESPONSIBILITY-PRIMARY-INTEGRATION-2026-10-24.md`; they do not
renew the original eleven-case supervision proof or its separate identity delta.
P035-014 keeps its completed optional session-bound scope; actual cable moves,
rebuilt-daemon OS permission, full fresh release verification and continuous
supervision remain separate.

### P035-012 review boundaries and P035-014 follow-up (2026-10-20)

The adopted mirror protection is a point-in-time observation. There is no
installed periodic health, sample-verification or notification job, so P035-012
does not establish continuing health between manual checks. OS `Online` status
is not a sector scrub or an independently exercised read from each mirror member.
Host and volume pseudonyms use the OS platform UUID and filesystem volume UUID,
not hostnames or mount labels; lower-entropy physical attachment/model/size hashes
are identity bindings without a general anonymization claim.

Auxiliary originals left in temporary storage do not count as durable replicas.
The three temporary cause capsules and focused temporary run preserved during
P035-012 have their durable retained copy at the secondary, separately from the
eight adopted release bundles held at both stores. A 358762740-byte private
original includes loose inputs; its actual retained-set refusal receipt measures
19058130 bytes against 16777216. Cause-only retention verification attests that
measurement, not reconstruction of omitted bytes or a new runtime qualification.

P035-014 owns continuing supervision, through the existing S020 execution and
S039 notification owners rather than a new storage-owned scheduler:

- Check current adopted topology at a proposed 15-minute cadence, including every
  member's presence, online/rebuilding state and protection relation. Unavailable,
  unsupported or stale observations mean `unknown` or `degraded`, not healthy.
- Rotate a bounded daily sample of two bundle identities through both locations,
  covering the selected inventory at least every seven days. Run existing fresh
  ordinary or cause-only verification; a cache cannot substitute. Final limits
  and timeouts belong to the reviewed job policy, with explicit catch-up on wake.
- Publish idempotent operator lifecycle notifications for degraded, unavailable,
  overdue and recovered states. Delivery failure remains visible; logging a line
  is not notification acceptance. Preserve private locators and keep notifications
  informational rather than authority to mutate evidence.
- Record observation age and per-store sample progress. Stopping/removing the job
  makes supervision stale. Fault-inject member loss, rebuild, stale job, corrupt
  sampled bytes, unavailable location and notification failure; retain real process
  and operator-notification observations before marking done.
- Keep full manual candidate-bound pre-release verification mandatory. Do not
  retire evidence or repair storage automatically, and do not block emergency
  retrieval of intact bytes on healthy-topology checks.

### Predictable evidence retirement contract (2026-10-26)

**Status:** accepted design; Node local operator implementation is qualified under P035-015. This
extends P035-009's reviewed-retirement rule without changing any historical
evidence identity, qualification result, release claim or active hold.

**Scope clarification (2026-10-29):** historical preservation requires explicit
designation of the material and its owner/purpose, using an existing task/run
record or evidence inventory. Existing frozen roots, adopted inventories, holds
and retained qualification references already designate their members and required
authority assets; their protection is not withdrawn by this clarification. A
producer may clean its own unmarked temporary local test/implementation output
after recording the reason and exact scope and establishing exclusive ownership,
inactivity and absence of preservation or consumer dependencies. It may also run
initial `retain`, including removal of indexed loose copies only after archive
integrity, extracted qualification equivalence and storage-budget checks pass.
This is representation-preserving admission, not retirement of an adopted replica
or evidence claim. Node owns the operational conditions in
`node:docs/evidence/RETENTION.md#evidence-designation-and-producer-authority`.
Current automatic `protected` producer metadata remains a designation for the
resulting bundle; no existing schema, executor authority or historical proof is
changed. Within the managed retained scope, unknown ownership/dependencies still
refuse cleanup. Neither a temporary-use label nor missing metadata grants rights
over other producers' material or permits downgrading designated history.

**Development profile (2026-10-30):** the current project phase uses retention
for technical purposes only: report comparison, regression tests, active defect
diagnosis and named near-term acceptance reuse. Do not presume legal holds or
preserve reports "just in case". Existing explicit preservation instructions still
apply. Producers may clean their own expendable logs, binaries, VM images,
third-party distribution packages and model files, including copies acquired for
their work, after recording scope/reason and checking inactivity and remaining
consumers. Disk pressure justifies prioritizing this review, not deleting another
workstream's artifacts or silently withdrawing designated evidence. Record a
technical purpose and review trigger for preserved material, and review its release
when that purpose ends. Node owns the operational profile in
`node:docs/evidence/RETENTION.md#development-phase-retention-profile`; existing
retirement machinery, historical bytes and qualifiers are unchanged. The profile
lasts until an explicit owner decision changes phase or retention policy; it is
not an automatic production or public-custody policy.

Retirement uses three distinct operations:

- `purge-derived` removes reconstructible runtime views or cache bytes
  that are not members of an immutable evidence inventory;
- `retire-replica` removes one retained location while the remaining verified
  locations still satisfy the adopted protection policy;
- `retire-evidence` removes the last retrievable representation of a bundle and
  therefore also retires, rebinds or makes unavailable every dependent claim.

Every managed object has exactly one closed retention class: `evidence-member`,
`authority-asset`, `reproducible-derivative`, `cache` or `unknown`. Replica count
and failure-domain topology are separate state, not classes. Inventory membership,
content identity and the object's role determine the class; directory placement,
age, size, a `failed`/`refused` result or an operator's informal usefulness
judgement do not. Classification follows the closed precedence below; `unknown`
is protected and fails closed.

The class/action matrix is closed: `purge-derived` accepts only
`reproducible-derivative` or `cache`; `retire-replica` and `retire-evidence`
accept only `evidence-member` or `authority-asset`; `unknown` accepts no action.
Incomplete or contradictory coverage yields `unknown`. Otherwise evidence
inventory membership takes precedence, then a proven interpretation/retrieval/
qualification dependency yields `authority-asset`; only material excluded from
both sets may be classified as a derivative or cache.

The retention catalogue records the exact bundle or object identity, owner,
class, locations, dependent cases/claims/releases, active holds, earliest review
time, replacement relation and policy revision. An earliest review time queues a
review; it is never deletion authority. A candidate is eligible only when all
operation-specific predicates hold:

1. `purge-derived` requires proof that the object is absent from every evidence
   inventory, has an exact reconstruction source and recipe, has no active hold,
   and is covered by an explicit cleanup policy.
2. `retire-replica` requires a fresh read and integrity check of the remaining
   locations plus proof that their current topology still meets the adopted
   protection policy.
3. `retire-evidence` requires every dependency to be closed or rebound to a
   freshly retrieved and ordinarily qualified replacement. Without a replacement,
   the owning claim/release surface must first record that its acceptance is
   unavailable. An open case, current release, unresolved incident, legal/policy
   hold or explicit manual hold refuses retirement.
4. Execution rechecks exact inventory, policy, dependency snapshot, store/media
   identity and active-use/lease state. Missing, stale, changed or contradictory
   facts refuse the operation; absence is not inferred as successful deletion.

The lifecycle is represented by append-only facts whose current projection is:

```text
protected -> proposed -> reviewed-eligible -> authorized -> executed -> verified

protected -> proposed -> reviewed-eligible -> authorized
          -> quarantined -> quarantine-verified

quarantine-verified -> proposed (new final-delete plan)
                    -> reviewed-eligible -> authorized -> executed -> verified
```

`Refused`, `expired` and `cancelled` terminate the corresponding plan or
decision. `Partial` or executed-without-verification is an incident requiring a
fresh reconciliation; it is never a successful retirement.
`Quarantine-verified` proves only the reversible move and recovery path. It does
not retire the logical identity or authorize final deletion.

The candidate plan binds the operation, exact identities, dependency snapshot,
policy and tool revisions, estimated bytes and a finite approval expiry. Private
locators remain outside public metadata. A separate reviewed decision identifies
the accountable owner/reviewer, reason, holds discharged, replacement or explicit
claim-unavailability action, and approved plan digest. Approval expires on any
identity, policy, dependency, topology or lease change. The execution receipt
records the immutable decision/plan digests, before/after inventories, checks
performed, partial or complete outcome and exact logical bytes/files affected.
Any physical-space measurement remains best-effort because clones, reflinks,
snapshots, compression and filesystem accounting may share storage. Quarantine
is reversible staging, not proof of retirement or reclaimed capacity; final
deletion requires a fresh plan after its policy-bound `final-delete-not-before`.

The public-evidence retention maintainer may catalogue objects and propose exact
plans. Claim/release owners control their dependencies and holds. A reviewed local
operator decision authorizes one exact plan; the executor has no wider selection
authority. S020 or another scheduler may launch bounded catalogue and dry-run work,
but may not classify evidence, release a hold, approve a plan or infer deletion.
A recurring policy may automatically propose explicitly classified `cache` or
`reproducible-derivative` material, and a scheduler may invoke an already approved
exact plan within its validity window. Policy match and elapsed time never become
standing deletion authority. Generic cleanup must exclude evidence, authority
assets and `unknown` objects.

### Current-primary integration checkpoint (2026-10-23)

The next operator-authorized integration joins Node primary `606800b7` and
Orbidocs primary `9bd95e6e` with the reviewed recovery/supervision branches.
P091 configuration ownership, planned P026 assessment-exposure bindings and
P076's current readiness/refusal state are preserved alongside P035-013/014.
The dispatcher retains current local-operator authority for recovery mutations;
notifications grant no authority. All frozen evidence identities, adopted stable
media and retention budgets remain unchanged. See
`node:docs/audits/WHISPER-INTEGRATION-2026-10-23.md` for conflict resolutions,
baseline comparison and focused merged-tree verification.

The complete workspace attempt retains the primary's reproduced Story-009 Arca
completion-order refusal. Setup-specific fixture failures are separated, and the
pre-existing HostObservation enum-inventory omission is corrected after explicit
review. The original failed gate is not relabelled as passed. Focused owner,
corrective and light gates plus fresh selected-evidence reads are recorded in the
integration audit; full workspace/release readiness is not promoted.

Follow-up Arca repair (2026-10-23): Node `4852af43` / Orbidocs `4f370aef`
derives step order from the dependency graph, without changing the original
Story-009 assertions. A separate full workspace command passes: 8309 passing test
executions, zero failures and 108 existing ignored entries. All six Story-009
scenarios pass without ignored cases. The prior failed command remains unchanged historical
evidence. See `node:docs/audits/ARCA-COMPLETION-ORDER-2026-10-23.md`. This does not
renew P035 runtime profiles, release qualification or overall Agora readiness.

Current-primary Arca integration (2026-10-23): clean Node `4b36264a` /
Orbidocs `c173bdb1` passes the full workspace command with 8324 passing test
executions, zero failures and 108 existing ignored entries, including all six
unchanged Story-009 cases. The first combined gate's three fixture failures
remain recorded separately; reviewed test-only setup corrections preserve
assertions and production policy. Both primary branches advance by fast-forward;
primary Node light and Orbidocs checks pass. This supersedes no historical
P035 runtime result and adds no release authorization.

P035-013/014 remain done for their recorded focused and optional session-bound
profiles. This integration does not renew their historical runtime evidence,
transport/federation scope or release readiness. Agora and S039 remain partial;
source worktrees are retained and push remains a separate action.

### Historical integration checkpoint (2026-10-20)

The operator-authorized local integration prerequisite for P035-013 is validated
on 2026-10-20. The review reconciles ledger/MVP, all frozen evidence and policy
budgets, P095 and S039 against the actual primary baselines. The full workspace,
affected fixture follow-up, documentation gates and fresh pre-closure reads pass;
the exact candidates and original baseline failures are recorded in
`node:docs/audits/WHISPER-INTEGRATION-2026-10-20.md`. Retained worktrees support
future isolated changes under `node:docs/development/WHISPER-BRANCH-INTEGRATION.md`.
At that checkpoint P035-013/014 remained todo and Agora remained partial; no
historical Matrix/runtime or release qualification was renewed by that integration. Git push is a separate action.

The review now retains a fresh-checkout manual rehearsal at clean Node `16f20d0e`
/ Orbidocs `c02653b2`: sixteen new per-location retrievals, actual outer retention
acceptance for the exact attempt, and validation refusal for another. It is a
same-agent clean-checkout exercise, not independent-person review; the other three
checks remain unqualified. Clean `8a27e826` / `8c4514de` separately produces the
336181-byte observed retention capsule, freshly verified at both stores. Initial
capsule publication refused the 4 MiB profile cap and remains recorded; no budget
or required dependency was relaxed. Evidence:
`node:docs/evidence/matrix-opaque-envelope/2026-10-20-replica-review/README.md`.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P035-004 | Opaque Agora envelope carrier over Matrix | done | Existing Matrix mapping and Agora verification; S028 | Qualified 2026-10-12 at clean Node 20c4c16c and Orbidocs 862586f: 4 SQLite and 21 Matrix cases, confidence 0.5, permitted Whisper families, exact bytes, B `/sync` index, crash/restart/replay and review corrections. All 41 Node PDUs fit 65,536 (maximum 50,043); direct-protocol maximum 65,534 and fixture enforcement are separate observations. Retained qualification: `node:docs/evidence/matrix-opaque-envelope/2026-10-12-review/qualification.json`. That frozen run selected v2 explicitly; the adopted default-v2 policy is implemented/qualified separately in P035-006. One disclosed patched fixture does not qualify federation or production readiness. |
| P035-005 | Unmodified reference homeserver PDU interoperability | done | P035-004; room-version budget profile | Qualified 2026-10-13 at clean Node dcc8133c / Orbidocs c84df99 on official unmodified Synapse v1.162.0, PostgreSQL 16.13 and room v10: 4 SQLite and 22 Matrix cases. Separate gates pass: all 42 Node complete PDUs fit 65,536 (maximum 49,927); direct protocol maximum 65,535 and actual HTTP 413 M_TOO_LARGE, including requests below the PDU ceiling. Confidence 0.5, permitted Whisper families, exact bytes, A/B and server/database restart, limited recovery, late binding and source replay pass. Stock serializer verifies hashes, signatures and event IDs. Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-13-synapse/qualification.json`. Initial Synapse failure, v0.7.0 finding and patched proof stay frozen; explicit v2 only, no federation or production claim. |
| P035-006 | Default v2 writer and explicit legacy v1 | done | P035-004; accepted write-default and history-recovery decisions | Qualified 2026-10-14 at clean Node 42fde666 / Orbidocs 4ecec76: five SQLite and 27 Matrix cases with omitted A/B config, confidence 0.5, immutable bytes, legacy intent controls, third-claim crash/retry, restart and source replay. All 692 Node PDUs fit 65536 (maximum 49927); independent unmodified Synapse gate and direct 65535 boundary pass. Filtered history resumes 643 records over 12 pages after 512 durable before crash; empty bootstrap and non-limited late binding pass. Bounded archives qualify identically before/after extraction. Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-14-default-v2/qualification.json`. P035-007, global Agora partial and federation/production exclusions remain open. |
| P035-007 | Isolate room history recovery from account delivery | done | P035-006; S028; P035-008a; P035-009 | Qualified full per-room-recovery-v2 on 2026-10-19 at clean Node 1bc523a6 / Orbidocs 5993f7d0: 34 Matrix/five SQLite, two-by-640 fairness, continuing live delivery, reversed gap/late-binding cases, durable deferred and local-expiry admission, bound-room restart, operator CAS, exact bytes and replay. Independent Node/stock Synapse gates: 2041 Node full PDUs, maximum 49927 within 65536. Complete 16511847-byte retained set, identical tar/member and loose/extracted/fresh-retrieved qualifications; payload external, controls 2282442 bytes in Git. Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-19-room-recovery-full/README.md`. Historical refusals/scope, global Agora partial and broader exclusions remain. |
| P035-008 | Public evidence retention within byte budgets | done | P035-006; measured xz decision | Both 008a and 008b qualified: bounded xz with historical-byte equivalence, new full runtime within 16 MiB, and independent verified cause capsules within 1/4 MiB. No recipe language. Frozen evidence and global partial scope remain unchanged. |
| P035-008a | Bounded xz archive and historical-data qualification | done | P035-006; accepted measured compression profile | Qualified at clean Node 7df7949a: identical historical tar, 1516 members, 2 reports and ordinary qualifier; temporary full set 13006802 bytes within 16 MiB. Twenty-four retention controls pass, including memory/stream faults. Small proof: `node:docs/evidence/matrix-opaque-envelope/2026-10-14-xz-conformance/proof.json`; no duplicate payload or new runtime claim. |
| P035-008b | Self-contained cause capsules | done | P035-008a; S028 | Qualified clean Node bc83d310 / Orbidocs a515a5d: all 27 Matrix and 5 SQLite cases; independent stock Synapse and Node gates; full 13245341-byte set and identical loose/extracted results. Runtime history HTTP 403 after 512 durable of 640 fixture plus 3 UI records, changed 65535/65534-byte PDU integrity refusal, and actual 31062930-byte storage refusal retain original results. Verified cause-only capsules total 1508971 bytes including collection index; each fits 1 MiB. Missing dependencies/substituted witnesses refuse. `node:docs/evidence/matrix-opaque-envelope/2026-10-14-capsules/retention-result.json`. |
| P035-009 | Decide accountable external evidence retention | done | P035-008; repository retention owner | Adopted local profile `orbiplex-dev-whisper-v1`, owner Node public-evidence retention maintainer, no automatic deletion until explicit reviewed retirement or verified migration. Inventory-addressed append-only sets, bounded fresh copy/extraction and identical ordinary qualification pass at `node:docs/evidence/matrix-opaque-envelope/2026-10-19-external-store/README.md`; unavailable/corrupt stores refuse. Policy binds the proof and profile; original budgets/history remain. Local single-volume scope is external to Git, without independent-backup or public-hosting claims. |
| P035-010 | Bound excessive history Retry-After through explicit operator policy | done | P035-007; Matrix rate-limit semantics; P072 local operator authority | Historical 15000-ms out-of-policy floor remains qualified in the frozen full profile. Reviewed focused proof at clean Node ac386090 / Orbidocs fbba8e73 qualifies four cases on stock Synapse: checked 24 h credibility, exact u64/ten-year delay, durable implausible account block and reasoned per-task CAS escape, with unchanged credible floor, continuing live confidence-0.5 publication, restart and source replay. Active binding/current revision required, including after rebind; other tasks remain held. Qualified/retrieved 142758-byte proof at `node:docs/evidence/matrix-opaque-envelope/2026-10-19-delay-credibility-focused/README.md`; full PDU gates not rerun. |
| P035-011 | Deduplicate observations at the evidence source before larger campaigns | done | P035-008; P035-009 | Qualified 2026-10-20 at clean Node ee64042f / Orbidocs a2addea1: 34 Matrix/five SQLite, same-capture legacy/source facts and exact author/PDU bytes, identical ordinary loose/extracted/fresh-retrieved results. Retains all 2048 PDUs plus 2048 stored-row artifacts; 2041 Node PDUs, maximum 49927 within 65536. Runtime tool total 15220597 bytes at the default 128 MiB dictionary; conservative whole collection 15264203 within 16 MiB. Tar 164802560 bytes/289 members, compact Git controls 5878 bytes versus prior 2282442. Historical gate and supplemental category facts remain separate. Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-20-source-observations/README.md`. Existing budgets, one-homeserver/volume scope, Agora partial and P035-012/013 remain unchanged. |
| P035-012 | Qualify a retained-evidence replica and verification procedure | done | P035-009; P035-011; operator-adopted protection profile | Qualified 2026-10-20: clean Node dc996b24 / Orbidocs 83c77609, eight exact bundles and 32517795 original file bytes per logical store, OS-enforced primary/previous-capture denial and identical fresh secondary qualifications. Operator explicitly adopted an overlapping mirror with a separate second member; no disjoint-media/host claim. Clean 70d507cb release rehearsal freshly verifies both locations, binds the exact candidate/attempt/policy/inventory and is accepted by the v2 outer gate; another attempt refuses and other release checks stay unqualified. Small custody/procedure proofs qualify equally after extraction. Auxiliary originals deduplicate without deletion or outcome changes; oversized refused input stays private. Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-10-20-replica-recovery/README.md`. Global partial scope, shared risks and existing budgets remain. |
| P035-013 | Notify the operator of durable history blocks and support bounded batch CAS | done | P035-010; S039; S020; P072 | Qualified 2026-10-23 at 885a78fd/b16312f6: 12 focused Synapse cases, four SQLite runtime and one conformance; real S039/API/private UI, no-JS redacted controls, original CAS/current authority, durable receipts, crash/restart/replay and dual-store retention. Full historical transport, OS notifications and global readiness are unchanged; see the focused qualification above. |
| P035-014 | Supervise adopted evidence-replica health and bounded fresh samples | done | P035-012; S020; S039; reviewed operator job policy | Qualified 2026-10-23 at clean Node 62bea078 / Orbidocs c43352b6: eleven real background/S020/S039/UI cases, eighteen fresh pairs, periodic topology, stale checks, failures, restart/replay and exact dual-store retained qualification. See node:docs/evidence/matrix-opaque-envelope/2026-10-23-replica-supervision/README.md. Opt-in session-bound scope; mandatory manual release verification, private locators and accepted overlapping-mirror limits remain unchanged.  Portable identity/OS-access review adds a separately qualified three-case delta and fresh stable-media dual reads; the original eleven-case proof remains historical. |
| P035-015 | Implement predictable public-evidence retirement | done | P035-009; P035-012; retention and claim/release owners | Qualified 2026-10-26 for the explicitly adopted local operator profile: complete reviewed fixture sources, deterministic catalogue/dry-run/exact plans, inventory-derived classification, real owner/reviewer signatures, OS-bound executor authority and a pinned append-only single-use journal. Real derivative, replica and last-copy retirement, exclusive quarantine/restore, ordinary replacement retrieval/qualification and independent post-action reads pass. Authority renewal preserves consumption and rejects superseded trust; expiry, holds, inventory/replica drift, partial unlink, destination races, deadline exhaustion and process death refuse or require reconciliation. The dated report pins exact working sources rather than claiming a clean checkout: `node:docs/evidence/evidence-retirement/README.md`. Final-delete policy time is controlled; filesystem effects, signatures and crash/restart inspection are real on the recorded macOS host. Legacy production stores still require their own complete source, trust adoption and exact signed decisions. The result grants no standing cleanup authority and does not qualify hostile root/same-uid writers, hardware power loss, unmeasured platforms, global Agora or release readiness. The pre-production review fixes false completion after a failed final replacement check and adds automatic protected producer metadata to shared archive/capsule/store helpers; see `node:docs/audits/EVIDENCE-RETIREMENT-REVIEW-2026-10-26.md`.  Scoped 2026-11-14 readback extension adds exact dual-signed directory appends with separate signature/result contracts; Node owns current-source regressions and measured R8/ROLE checkpoint. No new effect authority or global qualification. |
| P035-020 | Compose qualification isolation in the host/harness | todo | P035-012; P035-014; Host-Owned Runtime Primitives | Before runtime, identify measured budget for additive adoption controls through permitted compaction/retirement or an explicit owner limit decision; the 2026-11-17 Matrix current-tree baseline left only 158 bytes, not enough for closure controls. No implicit budget increase. Qualifiers declare isolation requirements as data; a pinned host/harness combines primary/scratch read denial and network denial into one OS policy. Actual network and primary-sentinel probes must establish inherited enforcement without trusting a flag. Qualify restart/refusal and a fresh complete secondary-only run for the exact P015-011 bundle, then record additive adoption closing its typed exception and primary-retirement hold. Preserve original failures, existing budgets and all domain predicates; no in-place rewrite of frozen qualifiers. |

The envelope is backend-neutral. A later native Orbiplex transport may
replace Matrix for topics that must not leave the Orbiplex federation, but
such a transport is out of scope for this proposal.

#### 6.1. Federation trust boundary

Matrix federation is a transport and replay channel, not an admission oracle.
A receiving Agora relay MUST NOT trust a donor relay merely because the record
arrived through Matrix or because the Matrix event itself is valid. The receiving
relay MUST treat the Matrix event as a carrier for an `agora-record.v1` envelope
and run the same local admission pipeline it would run for any other inbound
record.

The receiver therefore verifies, at minimum:

1. the `agora-record.v1` envelope shape and canonical `record/id`,
2. the envelope signature, author key, nym certificate, or delegated/proxy proof,
   as applicable,
3. content-schema conformance for `content/schema`,
4. topic ACL and relay-role policy,
5. authority, capability, revocation, and custody policy required by the topic
   or record kind,
6. idempotent deduplication by `record/id`.

The Matrix homeserver signature and Matrix event id are transport provenance and
diagnostics. They may support relay health, abuse analysis, or federation trust
scoring, but they are not sufficient proof that the embedded Agora record is
valid or locally admissible.

Operationally:

```text
relay is transport
envelope is evidence
local policy is admission
```

This allows two Agora servers to synchronize accepted records without requiring
full mutual trust between relay operators. A malicious or buggy donor may deliver
bytes, but the receiver admits only records whose envelope and local policy pass.

### 7. Retention

Retention is configured per topic and per record kind, with relay-level
defaults. Minimum retention policy dimensions:

- `max_age` — oldest allowed record age,
- `max_count` — maximum number of records kept per topic,
- `max_bytes` — maximum total size per topic,
- `pin_by_kind` — kinds that MUST NOT be evicted regardless of age or count.

The relay MUST expose the active retention policy for every topic via
`GET /v1/agora/topics/{topic-key}/retention`. Authors MAY submit records
that exceed policy; the relay MAY reject, truncate, or accept-and-evict
depending on configuration, but MUST return a clear error in the reject
case.

Retention does not imply deletion from origin relays. Content-addressed
records may persist in cache relays or in participant-local archives even
after a canonical relay evicts them.

### 8. Sanctions and Exclusion

Agora is a substrate, not a moderation engine. It honors two exclusion
signals without defining policy:

1. **Participant revocation** — records authored by a participant whose
   current capability passport chain is revoked MUST be excluded from
   default query output. The records are retained so that audit queries
   (`include_flagged=true`) can still reach them.
2. **Record-level flags** — a separate artifact (out of scope for this
   proposal) may flag a record as `hidden`, `under-review`, or `withdrawn`.
   Relays MUST honor these flags in default query output. Flag artifacts
   MUST be content-addressed and verifiable themselves.

No substrate-level moderation is defined. Kind-specific moderation rules
belong in the schema contract for that kind.

## Record Envelope Examples

An opinion about a URL. The topic is a named channel dedicated to URL
opinions; the subject relation is carried in `record/about`:

```json
{
  "schema": "agora-record.v1",
  "record/id": "sha256:4Q7x3kCDfm2yVwrbn8Hj5tlsOe9zApiU6Gq3wXYAbCd",
  "record/kind": "opinion",
  "topic/key": "ai.orbiplex.opinions/url",
  "record/about": [
    { "resource/kind": "url", "resource/id": "https://example.org/article" }
  ],
  "author/participant-id": "participant:did:key:z6MkExample",
  "authored/at": "2026-04-11T08:15:00Z",
  "content/schema": "resource-opinion.v1",
  "content": {
    "schema": "resource-opinion.v1",
    "opinion/text": "Useful overview, but the sourcing is thin in the final section.",
    "opinion/lang": "en",
    "opinion/rating": 1
  },
  "signature": { "alg": "ed25519", "value": "BASE64URL..." }
}
```

The same opinion, placed instead under a per-URL topic (an alternative
convention some applications may prefer). The substrate accepts both
shapes; which one to use is a decision of the kind contract for
`record/kind = "opinion"`:

```json
{
  "schema": "agora-record.v1",
  "record/id": "sha256:4Q7x3kCDfm2yVwrbn8Hj5tlsOe9zApiU6Gq3wXYAbCd",
  "record/kind": "opinion",
  "topic/key": "ai.orbiplex.opinions/url/sha256:4b7c9fzkMyAL8GBfQExamplePerUrlTopic01",
  "record/about": [
    { "resource/kind": "url", "resource/id": "https://example.org/article" }
  ],
  "author/participant-id": "participant:did:key:z6MkExample",
  "authored/at": "2026-04-11T08:15:00Z",
  "content/schema": "resource-opinion.v1",
  "content": {
    "schema": "resource-opinion.v1",
    "opinion/text": "Useful overview, but the sourcing is thin in the final section.",
    "opinion/lang": "en"
  },
  "signature": { "alg": "ed25519", "value": "BASE64URL..." }
}
```

A plain comment in a general channel. No external subject, no
`record/about`:

```json
{
  "schema": "agora-record.v1",
  "record/id": "sha256:Zp2m9ThKqgX4r7v8C5n1Yb6jD3WlFsTaephQkU2mov8",
  "record/kind": "comment",
  "topic/key": "ai.orbiplex.announcements/default",
  "author/participant-id": "participant:did:key:z6MkExample",
  "authored/at": "2026-04-11T09:00:00Z",
  "content/schema": "plain-comment.v1",
  "content": {
    "body": "Agora MVP landed on canary relay.",
    "lang": "en"
  },
  "signature": { "alg": "ed25519", "value": "BASE64URL..." }
}
```

A comment thread under a proposal. The topic is freely named by the
publishing application; the parent link points to the first record in the
same topic:

```json
{
  "schema": "agora-record.v1",
  "record/id": "sha256:TH7q1WknMyAL8GBfQC5XrExampleThreadStart01",
  "record/kind": "comment",
  "topic/key": "ai.orbiplex.proposals/035/discussion",
  "author/participant-id": "participant:did:key:z6MkExample",
  "authored/at": "2026-04-11T10:30:00Z",
  "content/schema": "plain-comment.v1",
  "content": {
    "body": "Retention rules should be configurable per record kind, not only per topic.",
    "lang": "en"
  },
  "record/parent": "sha256:PR0p05kFtQYABcD1eFgH2iJKlMnOpExampleParent9",
  "signature": { "alg": "ed25519", "value": "BASE64URL..." }
}
```

A thread policy record can be published in the same topic before the root
comment. The root comment then references it through `record/policy`. The
policy is not embedded in `plain-comment.v1`; comments carry speech, while a
`thread-policy` record carries the access rule for joining the thread.

```json
{
  "schema": "agora-record.v1",
  "record/id": "sha256:PolicyPhoneConfirmedExample001",
  "record/kind": "thread-policy",
  "topic/key": "ai.orbiplex.proposals/035/discussion",
  "author/participant-id": "participant:did:key:z6MkExample",
  "authored/at": "2026-04-11T10:29:00Z",
  "content/schema": "comment-thread-policy.v1",
  "content": {
    "schema": "comment-thread-policy.v1",
    "policy/thread-topic-key": "ai.orbiplex.proposals/035/discussion",
    "policy/min-attestation": "phone-confirmed",
    "policy/inheritance": "descendants",
    "policy/may-tighten": true,
    "policy/may-loosen": false
  },
  "signature": { "alg": "ed25519", "value": "BASE64URL..." }
}
```

The effective policy for a comment is inherited from the nearest applicable
ancestor policy:

```text
root or ancestor policy
  -> child comment
  -> child may attach stricter policy for its own subtree
  -> child MUST NOT loosen inherited policy
```

Domain policy, not the Agora substrate, defines the ordering among attestation
levels such as `phone-confirmed`, `national-id`, or `community-trusted`.

A public log entry produced by a workflow run. The topic is derived from
the run identifier, and there is no external subject to reference:

```json
{
  "schema": "agora-record.v1",
  "record/id": "sha256:WF001rk5d8m2hxQP4N7bT6vLYcFj3gsOwueazR9ikmt",
  "record/kind": "public-log",
  "topic/key": "ai.orbiplex.workflow-runs/01JRCY0Y7T4Y9JQK8K7R6K4M3M",
  "author/participant-id": "participant:did:key:z6MkWorkflow",
  "authored/at": "2026-04-11T11:00:00Z",
  "content/schema": "public-log-entry.v1",
  "content": {
    "step": "fan-out",
    "outcome": "any_one_satisfied",
    "dispatch_count": 3
  },
  "signature": { "alg": "ed25519", "value": "BASE64URL..." }
}
```

## Hard MVP Scope

| Feature | MVP |
|---|---|
| `agora-record.v1` envelope | Yes |
| Content-addressed `record/id` | Yes |
| Opaque `topic/key` with canonicalization rules | Yes |
| Optional `record/about` linking to proposal 026 resource identity | Yes |
| Cross-topic query by `record/about` (secondary index) | Yes |
| Matrix backend (Dendrite or Conduit) | Yes |
| Three relay roles (canonical, cache, origin) | Yes |
| Query by topic with cursor | Yes |
| Fetch by `record/id` | Yes |
| Subscribe via long-poll or SSE | Yes |
| Retention: age + count | Yes |
| Retention: size + pin-by-kind | Deferred |
| Record-level flags and hidden/withdrawn handling | Deferred |
| `agora-vault-entry.v1` encrypted opaque artifact vault | Yes |
| E2E-encrypted private topics | Deferred |
| Kind-specific schema registry | Deferred |
| Native Orbiplex transport (non-Matrix) | Deferred |
| WebSocket subscription | Deferred |

Deferred items are post-MVP and MUST NOT be implemented before the MVP
scope is clean and tested.

Hard-MVP closure note: the implemented Node runtime covers every `Yes` row in
the table above for the reference deployment, including local signing/ingest,
query, SSE subscription, Matrix-backed federation, retention, subject indexing,
and Agora Vault. The later "deferred or limited" ingest invariants remain
explicit post-MVP hardening or deployment-policy choices; they MUST NOT keep the
P035 hard-MVP tracker below completion.

## Agora Vault

Agora Vault is a separate encrypted-artifact surface, not a topic record
profile. It exists for cases where the system needs durable,
admission-controlled opaque storage but must not expose the author,
participant, nym, topic, or domain metadata that ordinary `agora-record.v1`
would reveal.

The canonical entry schema is `agora-vault-entry.v1`. Its public shape exposes
only:

- `vault-entry/id`;
- opaque `artifact/id`;
- `artifact/kind`;
- the cryptographic envelope;
- ciphertext.

The artifact payload and all domain metadata live inside ciphertext. A vault
entry that contains plaintext payload fields, lacks ciphertext, or lacks at
least one key envelope is invalid. Public lookup is `GET
/v1/agora/vault-artifacts/{artifact_id}` and returns ciphertext-bearing entries
only. Scoped list/get/delete use `GET|DELETE
/v1/agora/vaults/{vault_subject}/artifacts...`. In the supervised local Node
runtime those routes are gated by the Agora service client token and daemon host
capability dispatch. Federated or remote-provider deployments bind the same
operations to the frozen `agora-vault@v1` capability/passport profile scoped to
the opaque `vault_subject`.

The MVP writer used by recorded messaging may emit `key-wrap =
"dev-key-commitment"`. This is a development custody commitment to the
discarded symmetric key; it proves that ciphertext was produced but does not
make the entry decryptable by itself. Production recovery uses recipient key
wrapping under `x25519-hkdf-sha256+xchacha20-poly1305`.

The implemented MVP runtime exposes these concrete operations:

| Operation | Runtime path | Authorization boundary | Notes |
|---|---|---|---|
| Put encrypted artifact | `POST /v1/agora/vaults/{vault_subject}/artifacts` | Agora client token locally; `agora-vault@v1` remotely | Request body is an `agora-vault-entry.v1`; invalid plaintext or missing key envelopes are refused. |
| List scoped artifacts | `GET /v1/agora/vaults/{vault_subject}/artifacts` | Same scoped vault authority | Response includes list items with `artifact/id`, `artifact/kind`, `vault-entry/id`, `stored/at`, and optional ciphertext digest. |
| Get scoped artifact | `GET /v1/agora/vaults/{vault_subject}/artifacts/{artifact_id}` | Same scoped vault authority | Returns the full encrypted entry after export schema validation. |
| Delete scoped artifact | `DELETE /v1/agora/vaults/{vault_subject}/artifacts/{artifact_id}` | Same scoped vault authority | Performs a soft delete; scoped and public reads ignore deleted entries. |
| Public encrypted lookup | `GET /v1/agora/vault-artifacts/{artifact_id}` | Public lookup by opaque artifact id | Returns filtered ciphertext-bearing entries only and does not reveal `vault_subject`, participant, nym, author, topic, or plaintext domain metadata. |

The supervised `agora-service` stores MVP vault entries in
`agora-vault.v1.sqlite`. The scoped uniqueness boundary is
`(vault_subject, artifact_id)`, so the same opaque `artifact/id` may exist in
multiple vault subjects. Public lookup by artifact id may return more than one
ciphertext entry, but each entry remains subject-opaque.

The [S008 public v1 lookup](../60-solutions/008-agora/008-agora.md)
returns at most ten entries per page, subject to the configured query
ceiling. When `next_cursor` is present the caller can continue with
`cursor` at the same artifact address. Each page observes the current
live set. This public route reads only the legacy store.

The supervised `agora-service` also registers daemon host capability handlers:

- `agora.vault.put`;
- `agora.vault.list`;
- `agora.vault.get`;
- `agora.vault.delete`.

Recovery is deliberately separated from the public Agora record surface.
`agora-vault-ref.v1` is a plaintext record shape intended to be sealed inside
`pseudonym-vault.v1`; it maps recovered participant or nym material to the
provider, opaque `vault/subject`, capability references, and allowed artifact
kinds. A bare public participant id is not enough to list, get, or delete vault
contents.

Recorded messaging is the first profile that uses Agora Vault: it stores a
signed `message-envelope.v1` as a generic encrypted artifact rather than as an
Agora topic record. Vault writes are best-effort: temporary failure does not
roll back message delivery, and the messaging outbox worker retries due
`failed-retryable` vault jobs.

## Interaction With Existing Proposals

| Proposal | Relation |
|---|---|
| 013 — Whisper social signal exchange | `whisper-signal.v1` is a first-class Agora `content/schema` under `record/kind = "whisper"`, using pseudonymous `nym:did:key:...` authorship (§2 invariant 9) anchored by `author/nym-proof` with inline-first `nym-certificate.v1` material. Bounded provenance statements use the separate `record/kind = "whisper-trace"` with `content/schema = "whisper-trace.v1"`, so they cannot enter social-signal projections accidentally. Agora is one of two distribution mechanisms (the other is direct node-to-node exchange, see proposal 013 §Distribution), and Memarium is the local storage surface for both. Threshold-reached events remain a separate `whisper-durable` kind for when a whisper crosses bootstrap thresholds and needs a different durability posture. |
| 023 — federated offer distribution | The offer catalog today maintains its own storage; a future migration may express offer snapshots as Agora records under an operator-chosen topic key (for example `orbiplex/offer-catalog`) with `record/kind = "offer-snapshot"`, retiring the bespoke replication layer |
| 024 — capability passports | Author signatures on Agora records are verified via the same passport chain |
| 025 — seed directory as capability catalog | Seed directory remains a separate primitive for capability discovery; it MAY later publish its listings as records on an Agora topic for uniform federation |
| 026 — resource opinions and discussion surfaces | Proposal 026 remains the single source of truth for resource identity (`resource/kind` + `resource/id`). Agora does not embed resource identity in its primary key; it reaches proposal 026 only through the optional `record/about` field. `resource-opinion.v1` becomes the first `content/schema` on Agora, with `record/kind = "opinion"`, and opinion records carry the referenced resource in `record/about` |
| 032 — key delegation passports | Delegated signing keys used for authoring Agora records follow the passport verification rules |
| 034 — node operator binding | Orthogonal. Agora does not participate in operator assurance gating |

## Relationship to Memarium

Memarium, as defined in the vision document, is the **memory-and-knowledge
layer**: curated archives, community resources, cultural artifacts, with
federation, replication, versioning, durability rules, and semantic
retrieval. Memarium answers the question *what must not disappear*.

Agora is a narrower primitive. It answers the question *where do topic-
addressed public records live and how are they federated*. It is a
substrate, not a curator, and it makes no decisions about what is worth
preserving.

The relationship:

- A community-scale Memarium space MAY use Agora as one of its underlying
  substrates for the ingestion of public records into the community layer.
- Memarium's private and personal spaces are out of scope for Agora.
  Personal notes, idiolectal archives, and private working spaces belong in
  a Node-local store.
- Memarium curation (indexing, semantic search, summarization) happens *on
  top of* Agora records or Node-local stores, not inside the substrate.
- A Node may run a cache relay for Agora without running any Memarium
  component, and vice versa.

When a separate Memarium proposal lands, it will describe how curation
attaches to Agora records and Node-local stores, and will not redefine
Agora.

## Implementation Notes

The suggested first implementation path is:

1. **Relay shell** — a Rust service that wraps a Dendrite or Conduit
   homeserver, exposes the Agora HTTP API, and translates calls into Matrix
   room operations.
2. **Record verification library** — a standalone Rust crate that encodes
   the canonical JSON rules, computes `record/id`, verifies signatures, and
   enforces ingest invariants. Reusable across relay, Node, and any future
   native transport.
3. **Node client** — a thin client in `node/agora-client` that lets the
   daemon submit, query, subscribe, and cache.
4. **Middleware seam** — Agora relay may run as a middleware-attached
   service on an umbrella operator's Node, following the same supervision
   pattern as proposal 019 (supervised local HTTP-JSON middleware).

The first concrete migration target is proposal 026: serve resource
opinions through Agora as `record/kind = "opinion"` with
`content/schema = "resource-opinion.v1"`.

### Implemented crate architecture

The implementation follows a stratified layering, where each crate has a
single responsibility and communicates through thin trait or data
contracts:

```
L4.b  agora-http             REST/SSE surface (framework-neutral)
L4.a  agora-relay-matrix     composition: SQLite store + Matrix transport
L3    agora-matrix-client    MatrixRelayTransport<S: MatrixEventSink>
      agora-matrix           pure data bridge (alias, content translation)
L2    HttpMatrixEventSink    thin Matrix CS API sink (reqwest + ruma types)
L1    MatrixCsClient         typed join/send/sync over Matrix CS API
L0    AuthenticatedHttpClient bearer-auth HTTP + rate-limit retry
      agora-relay-sqlite     persistent local relay (SQLite WAL)
      agora-relay-mem        in-memory reference relay
      agora-relay-trait      AgoraRelayTransport / AgoraRelay / SequencedRecord
      agora-core             envelope verification, canonical JSON, signatures
```

#### Matrix transport: thin HTTP sink

The Matrix transport uses `reqwest::blocking` and `ruma 0.14.1` (types
and endpoint definitions only, feature `client-api-c`) plus a small
hand-written Client-Server HTTP wrapper. This keeps the transport
auditable, avoids a full client state machine, and keeps Agora relay
semantics in the relay crates rather than in a Matrix runtime. The
`MatrixEventSink` trait decouples `MatrixRelayTransport` from the
concrete HTTP implementation while preserving a single production path
for the MVP.

Three Matrix CS API endpoints are used:

- `POST /_matrix/client/v3/join/{roomIdOrAlias}` — idempotent room join
- `PUT /_matrix/client/v3/rooms/{roomId}/send/{eventType}/{txnId}` —
  send event with Agora `record/id` as deterministic `txnId` for
  server-side idempotency
- `GET /_matrix/client/v3/sync` — one global long-poll loop per sink,
  events demultiplexed to per-(room, event_type) subscribers

#### Federated relay composition (L4.a)

`MatrixBackedRelay<S: MatrixEventSink>` composes `SqliteRelay` (local
persistent store) with `MatrixRelayTransport<S>` (federation channel)
and implements the full `AgoraRelay` trait (ingest + subscribe + query +
fetch). Key properties:

- **Local-first ingest**: records are persisted in SQLite before being
  forwarded to Matrix. Matrix failure does not block local persistence.
- **Forward-only-fresh**: duplicate records (by `record/id`) are not
  forwarded to Matrix, preventing redundant federation traffic.
- **Relay metadata stamping**: `relay/received-at` (RFC 3339 UTC),
  `relay/id`, and `relay/hops` are stamped by the relay on every ingest,
  as specified in section 2. These fields are excluded from content
  address and signature (via `VerifiedRecord` relay metadata helpers), so
  stamping does not break the envelope invariant.
- **Inbound bridge**: a background thread per topic subscribes to the
  Matrix transport, verifies inbound events, and ingests them into the
  local store. The bridge starts lazily (Cache mode) or eagerly
  (Canonical mode) and includes a cooldown to prevent tight respawn
  loops on transport failure.
- **Retention sweep**: `sweep_retention()` enforces `max_age` and
  `max_count` per topic, then rebuilds the subject index to prune
  evicted entries.
- **Three relay roles** are configuration, not separate implementations:
  `Canonical` (eager inbound bridges for configured topics), `Cache`
  (lazy bridges on first subscribe/query), `Origin` (outbound only).

#### Subject index (L4.a internal)

The cross-topic `record/about` index from section 5.5 is implemented as
a backend-neutral `SubjectIndex` trait in `agora-relay-trait`. It is populated
as a side-effect of ingest and queried by the HTTP API for subject-based
lookups. The MVP implementation is in-memory (`InMemorySubjectIndex`)
and rebuildable from the local SQLite store via
`rebuild_subject_index()`. The index is idempotent: re-indexing the same
record is a no-op. The trait supports `clear()` for rebuild cycles
triggered by retention sweeps or process restarts.

#### HTTP API surface (L4.b)

`agora-http` is a framework-neutral adapter that maps proposal 035 §5
endpoints to `AgoraRelay` + `SubjectIndex` calls. It depends on no HTTP
framework (`axum`, `hyper`, `actix-web`); a daemon or middleware layer
wraps it in actual HTTP routing. Key design choices:

- **Opaque cursors**: pagination uses base64url-encoded sequence numbers.
  Clients must treat cursors as opaque strings. The `Cursor` type
  encodes/decodes on the HTTP boundary; relay internals use bare `u64`
  sequences via `SequencedRecord`.
- **SSE for subscriptions**: `SseRecordStream` formats verified records
  as standard Server-Sent Events (`event: agora.record`, `id:
  {record/id}`, `data: {json}`).
- **Topic mismatch validation**: `POST /topics/{topic-key}/records`
  rejects records whose `topic/key` does not match the URL path.
- **Partial about-filter rejection**: when exactly one of `about_kind`
  or `about_id` is present, the API returns an explicit error instead of
  silently ignoring the filter.
- **`include_flagged` wire compatibility**: the parameter is accepted
  but has no effect in MVP; flag semantics are deferred per section 8.
- **Query attestations**: historical query pages include
  `agora-query-attestation.v1`. The reference adapter emits unsigned
  attestations that bind query scope, normalized filter, record ids, cursor
  metadata, and a deterministic digest. Relay signatures over attestations are
  a later signer/authority integration, not an `agora-core` concern.

#### Local runtime data-dir ownership

An Agora service instance has exclusive ownership of its local runtime
data directory. This is the Agora middleware data directory, not the
Node profile root. Under daemon supervision the default path is:

```
<node-data-dir>/middleware/agora-service/data
```

The Agora middleware data directory is a single-writer local state root,
not a multi-process database contract. At most one live Agora service
instance MUST use a given Agora middleware data directory at a time.

This ownership invariant covers the SQLite relay store, the subject
index rebuild cycle, retention sweeps, rate-limiter snapshots, and any
other process-local caches or timers derived from the same root. Adding
file locks around individual snapshot reads and writes would protect
only those I/O operations; it would not make two Agora runtimes share one
coherent timeline, one cache state, or one retention policy execution.

Implementations SHOULD enforce the invariant with an exclusive
startup-time lock file inside the Agora middleware data directory and
fail fast with an operator-readable error when the lock is already held.
Snapshot writes SHOULD remain crash-safe through the usual temp-file,
fsync, and atomic rename discipline.

Per-file shared/exclusive locks MAY be added later as a compatibility
mechanism for external diagnostic, backup, or migration tools that need
to read snapshot files while Agora is running. Such locks MUST NOT be
interpreted as permission to run multiple Agora service instances against
the same Agora middleware data directory.

### Explicit local service backend (`2026-10-05`)

The operator accepted an explicit `local-sqlite` backend for `agora-service`
during P094 qualification. This uses the existing SQLite store and shared
relay contracts, not a fake Matrix sink. Signature/delegation verification,
namespace and topic policy, duplicate admission, queries, subscriptions,
subject indexing and retention remain unchanged. The receipt proves durable
local admission; remote discovery and order/result delivery require their own
network evidence. The status surface must name the selected backend and must
not claim Matrix forwarding in this mode. The default remains Matrix, and
missing Matrix credentials must not cause an implicit local fallback.

| ID | Task | Status | Closure gate |
| :--- | :--- | :--- | :--- |
| `P035-local-sqlite-service` | Expose an explicit local SQLite service backend | `done` | 2026-10-05: backend-neutral subject index/retention/stamping reuse the existing core/relay/store contracts; signed local ingest/query/subscription and restart tests pass, and ambiguous Matrix/local configuration refuses. The service reports local durable admission, never Matrix distribution. Deployed Dator ordinary publication/replay/withdrawal passes in P094's clean-source local MLX/vfkit run `s13-1791156863-88b339`. P094-016 independently qualifies network discovery/order/AD-result; this item does not claim it. |

### MVP implementation status vs this proposal

#### Implemented

- **Envelope verification** (`agora-core`): content address, Ed25519
  signature, schema version, topic key syntax (empty, length,
  whitespace, control chars). Cross-language fidelity verified against
  a Python verifier (`agora-verifier` middleware module).
- **Local relays** (`agora-relay-mem`, `agora-relay-sqlite`): ingest
  with idempotent duplicate detection, per-topic append log, monotonic
  sequence assignment, `QueryFilter`-based query with `SequencedRecord`
  results, replay-capable subscriptions, fetch by `record/id`.
- **Relay metadata stamping**: `relay/received-at`, `relay/id`, and
  `relay/hops` stamped by the federated relay (`agora-relay-matrix`) on
  ingest, via `VerifiedRecord` relay metadata helpers which preserve the
  envelope invariant (relay fields are excluded from content address and
  signature).
- **Matrix transport** (`agora-matrix-client`): thin HTTP sink using
  `reqwest::blocking` + `ruma 0.14.1` types. Three CS API endpoints
  (join, send with deterministic `txnId`, global sync with demux).
- **Matrix data bridge** (`agora-matrix`): deterministic room alias
  derivation (`#agora.<hex-sha256-nfc>:<domain>`), event type
  `org.orbiplex.agora.record.v1`, bidirectional record ↔ event content
  translation with full envelope verification on inbound.
- **Federated relay** (`agora-relay-matrix`): `MatrixBackedRelay<S>`
  composing SQLite + Matrix transport. Local-first ingest,
  forward-only-fresh, lazy/eager inbound bridges with cooldown,
  three relay roles (Canonical/Cache/Origin), retention sweep
  (`max_age`, `max_count`).
- **Subject index** (`agora-relay-trait`): in-memory `SubjectIndex`
  for cross-topic `record/about` queries, idempotent, rebuildable from
  local store.
- **HTTP API surface** (`agora-http`): framework-neutral adapter for
  proposal 035 §5 endpoints. Opaque cursors, SSE subscriptions, topic
  mismatch validation, partial about-filter rejection.
- **Service and daemon integration** (`agora-service` + supervised
  middleware): the relay runs as a daemon-managed local HTTP middleware
  service. The daemon supervises the process, provisions module/client
  auth tokens, and exposes capability-provider discovery while the
  service owns its REST/SSE surface.
- **Retention** (age + count + scheduling): `sweep_retention()` with
  automatic subject index rebuild after purge, driven by the
  `agora-service` retention sweep thread when topic policies are
  configured.

#### Ingest invariants still deferred or limited

The following invariants from section 2 use "flag, not reject" semantics
in this proposal and are not blocking for the first deployment:

- **Invariant 5** (`authored/at` clock skew window) — not checked; the
  field is validated as non-empty only.
- **Invariant 6** (`record/parent` / `record/supersedes` dangling
  detection) — implemented at the publisher edge in `agora-service`.
  The default is warn-and-accept to preserve eventual consistency;
  `strict_parent_refs = true` turns unresolved references into HTTP 422.
  Federation ingress remains warn-only.
- **Invariant 7** (passport chain verification via proposals 024 and
  032) — the Rust `AgoraSignature` struct now carries a stratified
  shape with `key/public` (the actual signing key bytes) and an
  optional `key/delegation` block (delegation proof chain per
  proposal 032). Direct-key signatures are fully verified end-to-end
  (key match against the author's participant id is a hard block
  via `SignAdapterError::PublicKeyMismatch`). Delegated signatures
  are accepted structurally and verified through the
  `CapabilityDelegationVerifier` trait wired in L4.b of the
  035-impl doc; the default deployment installs a permissive
  verifier, and hardened deployments plug in the
  `agora-capability-bridge` proof checker. The legacy
  `signature.key/ref` shape is retired and no longer appears in the
  schema or the code.
- **Invariant 8** (`record/about` resource identity structural
  validation per proposal 026) — the array is accepted structurally;
  individual entries are not validated against `resource-ref.v1`.
- **Schema-level patterns** (`record/kind`, `content/schema`,
  `record/id` length bounds) — not enforced by the verification
  library; the library checks non-empty semantics only. Schema-level
  validation is a relay-side concern.
- **Topic key NFC normalization** — the verification library checks
  syntax only (empty, length, whitespace, control chars). NFC
  normalization is applied by the canonical JSON layer before hashing
  and signing, so content addresses are stable regardless of input NFC
  form, but the relay does not currently reject or normalize non-NFC
  topic keys at the ingest boundary.

#### Still deferred / intentionally limited

- **Subject index persistence**: for MVP, the `record/about`
  `SubjectIndex` is intentionally a derived, rebuildable view over the
  local relay store. It is not a source of truth and does not need its own
  persisted projector to satisfy the v1 contract. `rebuild_subject_index()`
  reconstructs it from the local SQLite store on startup; a SQLite-backed
  subject index should be added later only when listing volume, restart
  latency, or retention churn makes rebuild cost material.
- **Room-to-topic name mapping** (section 6, rule 2): the relay does
  not yet maintain a human-readable room-name mapping for operator
  tooling.

#### Post-MVP hardening queue

The hard-MVP relay is complete without these items, but production hardening
SHOULD track them explicitly rather than rediscovering them from prose:

- `authored/at` skew policy: decide the local/federated skew budget and reject
  records outside it at the relay boundary.
- Delegated-signature proof enforcement: replace the permissive default
  `CapabilityDelegationVerifier` with the `agora-capability-bridge` checker in
  hardened deployments.
- `record/about` structural validation: validate each resource reference
  against `resource-ref.v1` before subject-index admission.
- Schema-pattern parity: ensure relay-side schema-gate rejects malformed
  `record/kind`, `content/schema`, and `record/id` values before verification
  library calls.
- Topic-key NFC admission: decide whether the relay rejects non-NFC topic keys
  or normalizes them before ingest diagnostics.
- Federation ingress parent/supersedes policy: decide whether Matrix/federated
  ingress stays warn-only or gains a stricter reference-resolution mode.
- Operator status product: expose federation lane diagnostics, ingest rejection
  counters, retention sweeps, and relay role health in the Node UI.

## Consequences

Positive:

- one portable record envelope replaces several bespoke storage contracts
  across future subsystems,
- proposal 026 gains a concrete storage and federation substrate without
  having to invent one,
- the offer catalog and seed directory gain a future migration target if
  umbrella operators want to consolidate replication on one substrate,
- Matrix reuse avoids inventing a federation transport,
- topic addressing is unified with resource addressing across Orbiplex.

Tradeoffs:

- introducing Matrix as a backend adds an operational dependency for
  umbrella operators running canonical relays; Nodes running cache relays
  can avoid it via HTTP-only cache mode,
- Agora records are public by default in MVP, which forces applications
  that need private channels to wait for a later proposal,
- content addressing forces strict canonical-JSON discipline on authors;
  any post-signature mutation invalidates the record,
- the offer catalog currently maintains its own storage; migration is a
  future decision, not a hard requirement of this proposal.

## Alternatives Considered

- **NATS JetStream as backend.** Rejected because NATS is optimized for
  low-latency messaging, not citeable archive state, and because its
  cluster model assumes trusted operators rather than cross-umbrella
  federation. A later proposal may add JetStream as an optional backend for
  latency-sensitive record kinds that do not require long-term archival.
- **Invent a native transport from the start.** Rejected because the
  envelope value is independent of the transport, and shipping the envelope
  on a proven transport first lets the schema mature before the transport
  is locked in.
- **Extend proposal 025 (seed directory) into a generic substrate.**
  Rejected because the seed directory has a specific payload contract
  (capability passports and offers) that would blur if generalized.
- **Extend proposal 023 (offer distribution) into a generic substrate.**
  Rejected for the same reason.

## Known Limitations

- MVP has no private topics. Any record submitted to Agora is considered
  public and visible to every participant that can reach the relay.
- MVP has no substrate-level moderation. Record-kind contracts must carry
  their own moderation rules.
- MVP has no formal schema registry for `record/kind`; registration happens
  through proposals and schema files.
- Matrix homeservers have their own operational footprint; small Nodes
  running cache relays only SHOULD NOT be required to run a full Matrix
  homeserver.

## P081 Scoped-Claim Ingest Path

Agora now has an optional P081 path for nym-authored records. A
`nym-authorship-proof.v1` may carry both `scoped-claim/request` and
`scoped-claim/presentation`; either both are present or neither is. The service first
verifies the complete signed Agora envelope, then binds the scoped request to a
canonical digest of the exact ingest candidate with the nested scoped values removed
to avoid a self-referential digest. Only after that check may the durable replay cache
consume the nonce.

The shared verifier returns evidence only. Agora still applies topic ACL, namespace,
content-schema, disclosure, certificate-scope, and publish authority policy through
its existing gates. Valid scoped evidence can therefore be denied, and a malformed or
badly signed outer envelope cannot consume a valid presentation nonce. The path is
disabled by default and fails closed unless trusted council issuers and fresh local
revocation snapshot metadata are configured.

**Field provenance, 2026-12-31.** The nonce, validity bounds and
`linkability/max` arrive in the author's scoped request. Verification
against those values alone cannot demonstrate a fresh Agora challenge
or a receiver-selected disclosure limit. Agora independently sets the
expected audience, derives the candidate context and supplies local
trust and time. [P115 pilot A](115-scoped-subjects-and-identity-presentation.md#pilot-a)
compares Room with this path, including reverification for the identical
record ID after a downstream failure. This comparison adds no authority.

**Receiver policy revision, 2026-12-31.** For the scoped request pair
require [P081-026](081-horizontal-protocol-primitives.md#claim-window)
before reservation. Pin the maximum lifetime independently of the
author and the clock skew. Demonstrate refusal without reservation
even when the presentation itself is short. Preserve exact-record
reverification and all publication checks. Earlier ingest evidence
does not qualify this limit.

**Required Alpha integration.** [P112-006](112-nymosium.md#admission)
adds a mandatory current eligibility check on covered publications.
Keep the P081 candidate projection above, including the outer signature
check before nonce consumption. Cover direct participant comments and
opinions as well as nym-authored Whisper. Recheck on delayed ingest and
before new influence. Historical storage and replay grant no new right
to publish. Agora never resolves the underlying participant of a nym.

### Context and epoch admission (DOK-01 r1) {#epoch-admission}

Apply [P015-012](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#use)
to each new effect. Verify the selected grant and use against the
authenticated time and profile family. Check the current grant
cut for new intake. A later stop on submissions alone leaves the
admission of earlier contributions intact. Keep an earlier receipt
replayable on its own evidence. Reject a proven cross-epoch join
even with the same grouping key. Repeat EC03–06 after live grant
adoption, restart and delayed intake. Exclude an invalid record.
Defer fresh weight for the affected view if inventory or status
coverage cannot be proved. Neither case erases accepted history.

For the [DOK-04 timing candidate](015-nym-certificates-and-renewal-baseline/accountable-release-window.md#planning)
report the actual receiving boundary for each admitted path.
Separate time to durable intake T0 from final decision and commit
at T1 where the witnessed profile applies. A local enqueue alone
cannot establish either time.

Under [DOK-05](015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#standing)
test SC04 on local, delayed, remote and restored intake. A bad
slot cannot add a statement or retract another. An already
admitted record whose binding is lost makes the dependent view
incomplete. Keep the receipt and suspend new weight until repair.

### Opinion and comment admission {#discussion-admission}

**Post-Alpha proposal, 2026-12-29.** Under §2 rule 10 on pseudonymous
authorship, [P112-014](112-nymosium.md#authorship-continuity) requires explicit
per-kind admission. Preserve the participant path and N05. A generic
envelope accepting a nym ID is insufficient. Verify the
[P015 proof profile](015-nym-certificates-and-renewal-baseline.md#discussion-credentials)
against the locally trusted federation, exact use and signed record
before admitting it. Unknown or mismatched profiles confer no rights.

For `opinion`, use the exact primary pair in `record/about[0]`. Pass
verified scope and succession evidence to [P026](026-resource-opinions-and-discussion-surfaces.md#authorship-continuity).
In a mixed profile check the [detached advance proof](112-nymosium/authorship-continuity.md#opinions)
against the final signed ID and the pair's rating epoch for both direct
and nym authors. Check the authenticated phase and cutoff on every
delivery route and on readback. Expired ratings are history only.
Apply [P026](026-resource-opinions-and-discussion-surfaces.md#rating-results)
to mixed admission and aggregate exposure. Incomplete or unproved
advances cannot enter the combined count.
The relay cannot infer a unique reviewer from a key or enforce a generic
one-record-per-topic policy.

Keep the [private reservation](112-nymosium/authorship-continuity.md#scope-retention-review)
upstream of publication. A failed slot or line check produces no
relay event, receipt or readback change. The final-ID verifier
cannot inspect private reservation keys or their digests. A relay
cannot infer a fresh slot from a missing record or an expired lease.

For `comment`, the thread is the verified root comment and its topic.
The root has no `record/parent`. Follow signed parent links within the
topic under the admitted depth and work limits. Check inherited
`record/policy`, any pinned root and topic, and stricter subtree rules.
A title, an unverified root hint or an earlier policy cannot authorize
a reply. Reject cycles and inconsistent chains. Keep dangling or
budget-incomplete chains out of active views pending revalidation.

**Opening a thread.** A certificate cannot depend on the ID of a record
whose ID in turn depends on that certificate. Reserve one opening
privately before the P015 issuer preauthorizes it for this author,
topic and policy. After signing, bind the opening to the final root
ID once across counters. The independent final-ID verifier checks
that the author's private line has committed for that exact root
before releasing detached evidence. Keep the line hidden from both
verifier and issuer. Verify the detached proof against the opening
and signed root before accepting either as a thread anchor. In the
new profile bind the opening round and common reply deadline to
that proof for direct and nym roots alike. Recheck the deadline at
reply admission and readback. A late copy cannot reopen a closed
thread. An ordinary relay receipt proves no such grant. Reuse
prepared intent and retry handling. Recover the same binding for
the same bytes within the authorized retry window. Otherwise defer.
Refuse a competing root for that opening. Replies use the actual
root ID even when a participant signed the root directly. Never
require old roots to acquire an opening retroactively.

Keep detached evidence outside the bytes it binds. Require a versioned
delivery and readback contract that preserves this evidence across
relay, direct copy, export and restart before enabling either profile.
Reuse the P081 candidate projection and replay order above. Verify
the signed envelope, live grants, scope and applicable policy before
consuming proof nonces. Test producer, independent intake and readback
over [S023 delivery](#publication-intent-and-destination-readback) and
authorized direct copies. Merge verified observations by `record/id`.
Keep per-attempt receipts private. Historical replay proves neither
current authority nor permission to expose hidden replies.

#### Standing author admission after Alpha {#persona-admission}

[P112-020](112-nymosium/nym-personas-and-operation-proofs.md#counting)
would add an optional public author across kinds. Recompute the exact
target and [both linkage checks](081-horizontal-protocol-primitives.md#persona-proofs)
for every signed candidate. Keep one author field. Never copy a
participant, controller record or credential inventory into the relay.
A signal cannot open a discussion or advance a rating. A grant for
replies cannot authorize a root. Require the same detached evidence
and readback as for narrow modes. Require detached evidence of
the committed author line for the final root before opening a mixed
thread. Never expose private permits to the relay. In NP05 try a
second line for that author in the first reply. Keep scope tags
outside relay records. Refuse an unsupported route before influence.

Use the [P112-018 review](112-nymosium/persona-proof-feasibility.md#commit)
before enabling any such path. The producer withholds publication
until all required decisions cover the same act. For a reply, race
two devices for the last allowance and introduce a concurrent mute.
Partial preparation or uncertain commit must produce no handoff.
Resolve privately. In NP10 lose one owner's decision token. A round
closing without further decisions proves no individual outcome.
Neither a relay nor a reader may reconstruct the missing permit.
For a rating or root, verify the detached evidence
against the exact signed ID at admission and readback. A transport
receipt cannot settle a private reservation.

In [all four trials](112-nymosium/persona-privacy-hidden-use.md#profiles)
verify the exact target at Agora. For `H` and `H+hold` use the same
current status round for fresh and cached grants. Require no contact
with eligibility after qualification. Only `r2+hold` and `H+hold`
test a [local hold](112-nymosium/persona-privacy-hidden-use.md#local-resolution)
at Q. A hold proves no commit. In NP04 keep the last admitted rating
visible under its original policy. In NP05 an unresolved opening
creates no thread and a lost allowance creates no reply. Keep
unrelated submissions available. No relay lookup, decision log
or moderation event follows from the hold.

Separately cancel handoff after committing a new author line.
It remains occupied until thread close. In NP05 try a successor
without a verifiable edge to the unpublished line. Defer through
close. No second line, private lookup or inferred succession.

Apply [P112-017 Q](112-nymosium/persona-privacy-baseline.md#clocks)
to private preparation and intent links even in the publication
journal and delivery queue. In NP10 restart after Q with an uncertain
handoff. Defer if readback cannot establish the outcome. Never
recreate the private association from an admitted public copy.

The new profile needs explicit successor rules for invariants 7
and 10. Evaluate each effect at its authorized scope. Never flag the
whole standing author as sanctioned because one grant or topic is
restricted. Apply independent key retirement to new acts. Preserve
historical verification and apply the viewer's visibility policy
separately. Do not infer access to every kind from a nym certificate.
The existing M4 and Alpha rules keep their original scope.

#### Independent bulletin release in H {#h-release-review}

**P035-023, [review plan r1 frozen for design](035-agora-topic-addressed-record-relay/independent-release-verification.md#decision), 2027-01-01.**
Post-Alpha review for [P013-ADC-014](013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release).
For the [P112-027 E reference](112-nymosium/hidden-use-finite-experiment.md#references),
P035 and [P015-017](015-nym-certificates-and-renewal-baseline.md#h-release-authority)
review the scheduled issue, exact payload, authorized
audience and evidence at proposal and ordered publication. Distinguish
prior authorization of the terms from the executor's later binding
of the verified evidence revision. Apply the
[evidence checks](035-agora-topic-addressed-record-relay/independent-release-verification.md#evidence)
and [offline trust boundary](035-agora-topic-addressed-record-relay/independent-release-verification.md#readers).
Check the two readers, withdrawal
on either side of commit, substituted evidence and an offline author
in both modes. A relay receipt alone grants no release authority.
Review the design before E runs. Reassess the concrete path
after nomination for [P104-033 preflight](104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#preflight).
Bind the separate finding to the [sealed P112-029 manifest](112-nymosium/hidden-use-protected-experiment.md#manifest)
and the exact scope under review.
At both readers distinguish the execution intent, ordered
commit and delivery acknowledgement. Require offline evidence
of the same issue and revision. A retry preserves the bytes
even after a lost receipt. No change to existing admission or
signing uses.

#### Discussion admission tracker

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P035-021 | Verify opinion and thread scopes after Alpha | deferred | P112-014, P015-015, P035-001, P035-003 | Replay [AU01–AU07](112-nymosium/authorship-continuity.md#acceptance) at both boundaries. Reject substituted advance proofs, forged openings, parent swaps, omitted or weakened policy requirements, wrong pairs, stale authority and unauthorized delivery. Check AU02 with both author modes and no private uniqueness key at the relay. Check a late first author at each cutoff and compare refused and abandoned drafts in AU03–AU04. Prove valid nested replies and idempotent root recovery. |
| P035-022 | Verify [standing public authors](#persona-admission) after Alpha | deferred | P112-019, P015-016, P081-023, P035-021 | Exercise [NP01–NP07, NP09 and NP10](112-nymosium/persona-proof-feasibility.md#vectors) at producer, independent intake and readback. Test unknown profiles, direct copies and detached evidence loss. Replay applicable [profile cases](112-nymosium/persona-privacy-hidden-use.md#vectors) separately. Check an unpublished committed line across restart. No outward trace of the losing NP04 attempt. No publication after partial preparation, cancellation before handoff or unresolved commit. No extra source, rating or line. |
| P035-023 | Review [independent publication in H](#h-release-review) after Alpha | todo | [ADC-014 design](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order), P112-025 r2 HA05, P035-001 and P035-003 | [Frozen plan r1, EP01–EP08](035-agora-topic-addressed-record-relay/independent-release-verification.md#acceptance). Before E runs supply independent relay and two-reader histories for HF01–HF02. Check scheduled issue, evidence through the scheduled commitment cut, exact audience, offline trust, replay and privacy. Separately assess the nominated publication and reader paths against the sealed P112-029 manifest before P104 preflight. Track [both returns](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews) by scope. Keep HP04, HP07 and HR06 evidence separate. |

## Open Questions

1. Should Agora topics have a lightweight per-topic policy document (for
   example `agora-topic-policy.v1`) that constrains authorized record
   kinds, retention, and writer set, or should those constraints remain
   relay-wide?
2. Should `record/supersedes` be enforced as one-author-one-current-record
   per topic for specific kinds (for example `opinion`), or is that a
   kind-specific rule? Proposed: kind-specific, not substrate-level.
3. Should the offer catalog and seed directory migrate onto Agora?
   Proposed: not in this proposal. Evaluate after the MVP is in production
   for at least one umbrella operator.
4. Should Agora records be signable by delegated keys issued under a
   capability passport, or only by the participant root key? Proposed:
   delegated keys are allowed via proposal 032 passport chains.
5. Should the substrate offer any supported topic-key conventions (for
   example a recommended hierarchy grammar) even though it does not parse
   them, or should convention be left entirely to kind contracts?
   Proposed: publish a non-normative conventions note alongside the schema
   file, not a substrate rule.
6. Should the `record/about` cross-topic index be rate-limited or quota-
   bounded by relays to prevent abuse of subject-driven fan-out? Proposed:
   relays MAY impose result windows and rate limits, with defaults chosen
   during MVP deployment.
7. Should the relay expose a canonical federation tick rate and a
   federation lag metric, and if so, where should it be surfaced?
   Proposed: reuse the observability pattern from proposal 023.


### Full closure qualification profile (2026-10-19)

`per-room-recovery-v2` keeps the 31 Matrix/five SQLite cases of the previous
full profile and adds three observed process paths: excessive history Retry-After,
deferred scoped admission across restart, and a claim published while valid but
expired at local historical admission. The first two use labelled fault injection;
the third uses a fixture-signed claim and the actual receiver clock. The full
profile therefore requires 34 Matrix and five SQLite cases. Existing reports keep
their original variant and meaning.

Scoped-claim context binding uses JCS over the author candidate, excluding
`record/id`, `signature`, all three unsigned relay fields, and the two circular
scoped-claim request/presentation fields inside the nym proof. Nested author
content remains bound. A transport's local stamping cannot change claim context
or grant admission. Node's shared Agora core derivation is used by the API,
Matrix receiver and fixture; actual admission still uses each receiver's local
time and retained decisions. The development deferred-admission probe exposed
and corrected the earlier stamp-dependent context.

Full canonical PDU export occurs after all publication/recovery probes, so its
Node gate covers every acknowledged Node-created event in the campaign. The
homeserver gate remains separate. Qualification rejects early retry, a final
source created while admission is deferred, current-time re-admission during
replay, and historical expiry hidden under a generic rejection. Fixture signing
and host/UI authoring remain separately labelled. This accepted test contract
alone does not mark P035-007 or P035-010 done.


## Producer Delivery Through Artifact Delivery

Originally planned as a post-MVP continuation on 2026-10-11. On 2026-11-04 the
operator promoted **P035-001, P035-002 and P035-003** to mandatory Node hard-MVP
completion conditions and therefore blockers for `alpha-node`. This promotion
does not reopen the completed relay baseline or include other P035 continuations.
Node-owned producers should submit already signed `agora-record.v1` artifacts
through [S023 Artifact Delivery](../60-solutions/023-artifact-delivery/023-artifact-delivery.md)
and its existing `agora-default` adapter. This includes P026 authoring, P067
offer publication and accepted Seed Directory facts. It does not replace the
Agora ingest API, historical queries, SSE or Matrix relay replication; those
remain independently usable protocol surfaces. Public publication does not
require INAC, and private artifacts must never acquire a public fallback.

### Implementation Recommendations

- Keep `authorize -> sign -> AD submission -> Agora admission` explicit. AD
  outbound permission does not substitute for Agora topic, author, capability,
  attestation or fresh revocation checks, including on delayed attempts.
  Preserve the original caller and publication authority across the host bridge;
  the adapter must not become an ambient privileged publisher.
- Reuse `ad-host`, the AD delivery ledger, object retention and deferred-operation
  status. Producers retain domain intent and exact signed bytes before submission;
  restart retries the same artifact and destination, not a newly signed record.
  Journal the intent-to-delivery-id association so a crash between domain commit
  and AD submission is reconcilable without a second transport retry queue.
- Project `record/id`, target relay, AD delivery id and domain publication outcome
  into the existing UI/status surfaces. Queued, relay-accepted and failed are
  different observations; relay acceptance is not proof of all-peer replication
  or permanent retention. A timeout after remote acceptance remains uncertain
  until idempotent retry/readback reconciles it. Do not report it as unpublished.
- Feed bounded publication outcome facts into Memarium through existing
  observation ports and S028 temporal storage conventions. Retaining a local
  artifact is not permission to republish after expiry, withdrawal or deletion.
  Inventory existing publisher outboxes first; preserve domain jobs but give AD
  sole ownership of transport retries after successful submission.
- Keep adapters thin under `node:DEV-GUIDELINES.md`: pure mapping below host I/O,
  schema-gated boundaries, bounded retention and redacted diagnostics. Migrate
  producers incrementally with one selected path per publication, never dual-send.
- Apply the public custody guard to ordinary P026 Compose before opening the
  named publication journal. A public comment schema grants no authority to
  carry a recognizable private custody document as serialized JSON in its
  body. The signing, AD and receiving boundaries independently enforce their
  existing public custody checks. A refusal creates no public handoff or
  fallback. Negative acceptance checks the owner and both receiving relays
  with synthetic private material, and verifies that a public control still
  reaches both destinations.

### Publication intent and destination readback

**DOK-09 candidate.** On the new [participant path](015-nym-certificates-and-renewal-baseline/participant-publication.md#handoff)
seal the exact private execution origin per unit before adoption.
Keep the operator path below separate. Reject a missing or changed
owner even on replay. Preserve per-relay facts after partial loss.
Exercise PP05–07 across AD and restart. For admission keep the
[scoped-claim order](#p081-scoped-claim-ingest-path).
In [PP07](015-nym-certificates-and-renewal-baseline/participant-publication.md#admission)
preserve P035-019-DEFER's original receipt clock at SQLite.
Verify the proof and certificate at authenticated T0. Recheck
current authority and status at decision and through T1, including
a status cut between them. A lost T0 cannot be recreated on retry.

Design for P035-001. A producer persists the authorized caller, exact signed
bytes and their digest, record identity, selected destinations and consent
before AD handoff. The local journal binds the immutable intent to the delivery
identity and to individually observed destination facts. The destination is an
admitted relay authority, independent of its address. SQLite uses one transport
unit per destination. Matrix uses one unit per approved physical room, bound to
its account, device and transport. One room event can supply the transport
fact for several independently observed relays. Its acknowledgement attests
only to transport to the room.

The local operator can list adopted direct relay authorities via
[`agora-publication-destinations.local.v1`](../../schemas/agora-publication-destinations.local.v1.schema.json).
The local read exposes only the configured authority IDs. Publication requires
the operator to approve the exact record, destinations, route and consent
deadline separately.

For a named case publication, a retained observation can outlive explicit loss
of the author's full-record material. The owner seals the observation,
verified contextual scope and signed submission in the existing journal.
SQLite retains one signed submission per destination. Matrix retains one
signed room submission and the approved relay set. This history carries no
author document, private intent key or delivery authority. It is readable only
by the current local authoring owner before the original signed read cutoff
and the recorded journal horizon. Replay rechecks each relay's proof at its
original verification time. An unobserved relay stays unknown. A stored
Matrix waiting observation also projects as unknown after material loss,
since there is no current queue observation. Replay makes no new transport
query and cannot recreate a submission. The authoring tombstone bounds journal
cleanup. Ordinary time retirement removes the journal with the operation.
A journal without the retained coordinates still requires its original material.

Named Matrix emission uses the non-state event type
`org.orbiplex.agora.record.v3` and the closed
[opaque carrier v2](../../schemas/agora-matrix-carrier.v2.schema.json).
The host freezes the exact author buffer and signs the JCS submission statement
with the ephemeral Ed25519 intent key under `orbiplex.agora-matrix-submission.v1`
followed by a zero byte. The statement covers the physical room ID, Matrix
sender account, topic, record ID, digest of the author buffer, public intent key,
opening time, exclusive delivery cutoff and exclusive read cutoff. It contains
no destination list, account credential or device identifier. The device and
origin are pinned in the private emission plan. Distinct intent keys select
different room attempts for identical author bytes. The domain-separated
statement digest is the stable room attempt identity.

The named Matrix handoff uses the existing AD `route/ref` for one configured
room. The outbound grant must explicitly allow that route and the named-room
selector. The retained target carries a digest of its origin, physical room,
sender account and device. An exact AD handoff key binds the intent public key
and physical room, while the saved submission binds the carrier bytes and
configured route. Altering the bytes or route under that key conflicts. Before
a first handoff the producer freezes the verified carrier, transaction, AD
route binding and version in its private checkpoint. First submission checks
the current route against those pins and requires exact consent inside the
signed delivery window. A retained matching handoff remains readable after
the cutoff or a route change. Before
a physical retry, AD checks that its retained room binding and route version
still match configuration. The producer's current authority checks audience,
history and route consent at the transport boundary. The first adopted room
profile uses version 10, invite-only joins and joined-only history. The sender
must be joined. Encryption, pending invitations, guest access and incomplete
room state prevent emission. The homeserver supplies a bounded
current state observation for every attempt. Immediately before the PUT, the
producer compares the observed joined accounts with the audience authorized
for this exact intent. All observed accounts must belong to the approved set.
Approval is retained with the exact handoff and a finite deadline. Divergent
approval under the same frozen handoff conflicts. Withdrawal closes the
effect across replay and restart. A SQLite publication grant carries no
room authority. The state read and PUT are separate Matrix operations.
The room's governing operators and the adopted homeserver remain responsible
for the exposure of events across state changes. An acknowledged Matrix
event ID belongs to AD's transport result and can be shared by the independent
destination readbacks.

The receiver compares the signed room and sender to independently verified PDU
coordinates. It checks the complete PDU and exact author buffer without rewriting
either. A signature made under the intent key authenticates the binding only.
The relay independently adopts the Matrix source, sender and publication clock,
then applies local admission. Delivery uses the bound publication time in the
signed window. Affected places retain their own read authorization and local
decisions. `org.orbiplex.agora.record.v2` continues to use the historical opaque
carrier v1. The event type selects its carrier; cross-family substitution
fails without trying another decoder.

For a named SQLite handoff, the ephemeral intent key and relay authority
select one AD identity within the producer's scope. Different carrier bytes
at that identity conflict. Restoring a saved intent can recover the same
delivery ID after the send cutoff, without another handoff. A first handoff
requires current consent and an open window. AD must prove exact absence
under its retained history before the producer can submit for the first time.
Incomplete history requires reconciliation.

For a signed Whisper author operation, the local operator submits
[`nym-authorship-publication.local.v1`](../../schemas/nym-authorship-publication.local.v1.schema.json).
The command binds the exact author digest, relay authorities, direct-fallback
consent and delivery cutoff. The author owner seals the frozen material and
the ephemeral key in the bounded author checkpoint before AD submission.
The response reports [local handoff facts](../../schemas/nym-authorship-publication-handoff.local.v1.schema.json)
for each selected place. The relay observation protocol establishes
admission independently.

For an adopted Matrix room the operator submits
[`nym-authorship-room-publication.local.v1`](../../schemas/nym-authorship-room-publication.local.v1.schema.json)
to `POST /v1/identity/nym-issuance/authoring-room-publication`. The command
selects one room binding and requests handoff, transport readback, admission
readback or withdrawal. Handoff binds the exact author digest, configured route,
approved accounts, selected relay authorities and one explicit transport
consent. `direct-fallback` applies to the direct room type. `https-egress`
applies to the frozen single-hop HTTPS route and its configured relay origins.
A mismatch refuses before a handoff. The signed Whisper posture must also
admit the requested route.
The host intersects the consent deadline with the existing authoring and
delivery limits and seals the intent before handing off. Readback and
withdrawal name the saved room approval. A changed approval conflicts with
the saved intent. A second binding for the same physical room requires
reconciliation before the operator can replace its device or route. Withdrawal
closes further emission and leaves prior AD
history readable.
[`nym-authorship-room-publication-result.local.v1`](../../schemas/nym-authorship-room-publication-result.local.v1.schema.json)
describes the room's transport state and locally retained relay observations.
Individual relays establish their own admission decisions.

The `read-admission` action names the saved room approval. With no
`destination/id`, it reads the author's retained observations. Selecting
one relay from the approved `destination/ids` permits a fresh challenge
through its adopted read route. Each relay's outcome stands on its own.
The common transport handoff remains a room fact. The read uses the frozen
intent and can proceed after the send cutoff, within the signed read horizon.
The approved relay list and private intent key stay in the author checkpoint.

The author verifies a response before recording it under the exact room
attempt and selected destination. A waiting observation may advance to a
confirmed local commit. A later waiting, unavailable or unresolved read
preserves any confirmed result. Repeated equivalent observations do not use
new journal capacity. A room journal retains at most one waiting proof and
one commit proof per approved place. Retention and the per-operation byte
budget bound the room journals, and retirement deletes them with the author
operation. The author rechecks consent at both network requests
and at the commit that records an observation. Withdrawal closes fresh reads
while retained authorized history remains readable within its existing
retention horizon. A failed read leaves the room handoff and every other
relay outcome unchanged.

The local operator uses [nym-authorship-publication-readback.local.v1](../../schemas/nym-authorship-publication-readback.local.v1.schema.json)
to read retained outcomes. Explicitly selecting one previously approved relay
allows a challenged read. A request without a selected relay reads local
facts. The author owner keeps the verified terminal statement and challenge
for each place in a sealed journal with the author operation's retention and
rollback protection. Existing terminal observations are replayed locally.
[`agora-publication-outcome.local.v1`](../../schemas/agora-publication-outcome.local.v1.schema.json)
keeps its transport status and authenticated admission separate per place.
A failed observation can leave admission unknown. A transport ACK leaves
admission unknown until the relay proves its commit.

An operator can explicitly request the more detailed
[`agora-publication-outcome.local.v2`](../../schemas/agora-publication-outcome.local.v2.schema.json)
from `POST /v1/identity/nym-issuance/authoring-publication-readback-v2`.
The route uses the same command, operator access and destination read grants.
It adds the relay's `certificate-expired`, `epoch-ended`,
`publication-delivery-window-closed` and `revoked` refusals to the transport
view. Each is a terminal observation of that delivery attempt and carries
`retry: never`. It cannot establish admission or absence of an effect.
The typed `relation-target-unresolved` refusal retains `retry: evidence-change`.
The v1 author and opinion routes retain their original response schemas.

The local operator submits [`nym-authorship-publication-withdraw.local.v1`](../../schemas/nym-authorship-publication-withdraw.local.v1.schema.json)
to withdraw selected previously approved places. The author owner durably
closes those authorizations. Exact replay cannot reopen a closed place.
Every named HTTP POST rechecks the approval under the author's current
operator identity, exact transport coordinates, and signed delivery window.
Withdrawal also stops new observation requests to the selected places.
Prior observations remain locally readable. Recording a terminal authenticated
observation closes further emission for that place in the same commit.
The [withdrawal readback](../../schemas/nym-authorship-publication-withdrawn.local.v1.schema.json)
confirms the local decision. An effect already authorized and in flight can
still finish. A recognized evidence-change refusal is an attempt fact in the
transport readback. The retained deadline, retry budget and current consent
continue to govern later POSTs.

Publish to the approved set. Resolve endpoints under the pinned authority and
check the current permission and route immediately before every effect,
including retry and readback. Expansion needs fresh consent. Narrowing stops
future uncovered effects. Check the room audience and history policy before
emission. A room with an incompatible audience is ineligible. An already
published event can continue propagating under the room's rules. AD owns
transport retries after handoff. Agora owns admission and the author's
projection of its facts. A transport status supplies no admission decision.

The A1a SQLite exercise uses a public `relayed / soft-fail` signal.
The delivery and both readback requests may use direct HTTP to the admitted
relay when current consent and the P013/S010 route policy permit that
non-anonymous route. The signed `routing/profile: direct` remains ineligible
for public Whisper publication. A missing route for `hard-fail` or missing
fallback permission stops the effect before I/O.

A1b also requires [S010-002-AGORA](../60-solutions/010-anon/010-anon.md#single-hop-https-egress-for-named-agora-publication).
A single approved Matrix room emission retains one adopted egress route.
Live observations from its separately approved relays use that egress with
each relay's own upstream and admission authority. Reuse today's exact room
transaction, signed challenge and proof format without changing the public
carrier. The local approval binds the provider, upstream coordinates and
credential scope before handoff. Retried requests use the same physical
route and current authorization, including requests made to reconcile a lost
response. Admission proofs and historical observations keep their original
meaning.

The SQLite AD selector is `agora-destination` with `destination/id`.
The outbound rule explicitly grants both the selector and the authority.
One such delivery contains one bound admission request for one destination.
It uses AD's exact frozen-plan identity and durable emission budget. The
host resolves that authority to a local origin and credentials. The client
does not follow redirects or perform its own request retry. The signed
delivery cutoff also bounds adapter I/O.

For each destination, fold observed facts into transport state, admission
state, last availability and the permitted next action. Durable admission
survives later loss of availability or consent. An observation for one relay
cannot confirm another. A displayed aggregate can say that some destination
confirmed admission when at least one authority supplied its evidence.
Preserve the per-destination result.

#### Operation stop and observation

This extension applies to retained author operations. Selective withdrawal
above still closes both emission and further external observations for the
selected place. The independent [P015 operation stop](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#revision-and-stop)
closes future sending across the operation. It is irreversible. A new
sending intention needs a new operation. Local presentation of already
authorized history remains possible without contacting a relay.

| Boundary | Required decision and recovery |
|---|---|
| Persist or reopen intent | Resolve the same operation under its owner fence. A stopped operation cannot adopt effects, even if none existed when stopped. |
| Begin handoff | Reserve the exact effect durably before crossing the boundary. Only an explicit true start permits subsequent remote observation after stop. A start proves neither delivery nor admission. |
| Handoff to AD | Recover by looking up the exact intent. Only AD retries transport after acceptance. |
| Begin an emission | Serialize the last authorization for this attempt with stop. Check the live owner, binding, route, time and consent again, including probes, retries, room sends and shared opinion paths. A prior handoff grants no exception. An already authorized attempt may finish. |
| Stop the operation | Preserve all effect rows, individual consents, handoff witnesses and previous facts. Do not mark the places withdrawn. Repeat safely after a lost response. |
| Observe after stop | Require explicit selection, started handoff, current read authority, binding, authorized route and no selective withdrawal. Missing rows, false and unknown starts fail. Check every selector, including Any and Registered. Never adopt, resubmit or send a publication on this path. |
| Withdraw one approval | Preserve terminal facts and refuse new sends and remote reads for that approval. Still available after stop. |
| Confirm admission | Require evidence of the matching committed bytes at this place. Preserve that observation across stop or withdrawal. |

A shared room transport does not merge relay decisions. Check the room
approval and the selected observation authority independently. Test an
operation stopped before adoption, a second operation unaffected by it,
and a succeeded transport with unknown admission that can still be checked
after stop. Count publication requests separately from observation requests.

After the delivery cutoff, report **not sent** for a named AD destination
only with a durable false handoff witness and proven absence of the exact
delivery in complete local AD history. Missing history after cleanup, unknown
start, conflict or error leaves the result unknown. This conclusion covers
that delivery alone. Closed time alone proves neither absence nor admission.

The author owner reconciles on authorized detail access and in bounded
per-owner batches after unlock, including startup already unlocked. Use one
local lookup rule, budget both time and count, resume by cursor and revisit
unresolved items fairly. A locked maintenance job cannot open the intent.
Recheck authority, intent and effect at commit. Save the resolution once in
the existing journal and its minimal list projection. A later AD sweep cannot
invalidate a saved resolution. Neither trigger contacts a relay or emits a
publication. Remote observation is always a separate explicit action.

#### Guarded local SQLite publication

P013-PA-003 selects one local SQLite authority for a participant publishing
`whisper-signal.v2` under profile v4. This separate direct ingest path has
no AD delivery. Named publication keeps AD retry ownership. The UI issues a
command to the [author owner](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#local-publication-intent).
Only that owner can authorize each physical POST. All participant entry
points use this port, including the HTTP authentication refresh.

Send the unmodified author buffer to
`POST /v2/agora/topics/{key}/publication/local` on the same authenticated
loopback connection class as [observation](#local-participant-observation).
Use one percent-encoded topic segment and no query. In exactly one
`X-Orbiplex-Agora-Local-Submission` header carry unpadded base64url of the
canonical `agora-publication-submission.v1` (at most 8192 decoded bytes).
Keep the binding and both access credentials out of diagnostics and
forwarded records. Require a separate local owner credential, ordinary
client authentication, topic write access and the ordinary publisher
checks. Only an HTTP 401 with the exact body
`{"status":"refused","reason":"local-client-authentication-required"}`
from this pinned service identifies a failed ordinary client authentication
before ingress. Match the closed JSON fields, independently of object key
order. A refused owner or topic cannot authorize refresh, even on a 401.
Apply the admission rate and concurrency limits. Refuse a missing or
misrouted binding, an incompatible document, a different destination or
a Matrix backend. Never retry through the ordinary publication route.

A successful effect is one commit of the frozen bytes with the original
`agora-publication-receipt.local.v1`. Count physical attempts separately.
Expose a protected local read across the service boundary. The owner
authorizes the operation and checks the [observation rule](#operation-stop-and-observation).
Read `publication_receipt(record_id)` and the corresponding admission in a
single consistent view. Check the signature against the pinned relay clock,
record ID, exact author bytes, digest and attribution to this started intent.
Use the retained `accepted/at` for the first admission. Neither HTTP success
nor a forwarding status proves this event. A pre-existing unrelated commit
cannot establish a new handoff.

After process restart or loss of the response, check the result first.
The following decisions apply while the same place and bytes remain bound.

| Evidence | Decision |
|---|---|
| Matching commit and receipt (`exact`) | Show the original result. No emission. |
| Coherent absence of both with continuous coverage | Offer an explicit `retry-local-publication` command, even after a crash between handoff and send. Repeat the check at execution. |
| Unavailable read or uncertain outcome | Keep `unknown` and offer `observe-admission` within its own authority. |
| Record or receipt alone, `alternate`, attribution conflict, wrong authority or invalid proof | Refuse reconciliation with a typed reason and withhold retry. |
| Discontinuous history or possible retirement | An empty lookup cannot authorize another send. |
| First unambiguous pre-admission 401 from the pinned service for this command | Allow one refresh and guarded resubmission of the original buffer. A second 401 ends automatic attempts. |

A read can overtake a request already in flight. Preserve duplicate
recognition across the emission window. In either completion order SQLite
must return the same retained receipt and acceptance time. Test loss before
send, loss after commit, concurrent arrival, stale command, stop during
refresh and both 401 outcomes against the owner and the real service.

Show signing, handoff start, local acceptance and uncertainty separately.
Before consent, explain that the relay controls onward forwarding after
local acceptance. Stopping author sends cannot undo it. Local acceptance
alone says nothing about reach to other recipients.

##### Local participant observation

Use an authenticated host-only connection to the configured SQLite service.
Require explicit access to this local route, current topic history access
and proof of possession of the frozen intent key. Fail closed when client
authentication is disabled. Share the publication challenge store, quotas,
single-use consumption and expiry checks with named observations. Check
authority again immediately before returning the result. Do not follow
redirects, log proof headers or place the submission in a URL.

* Open with the existing signed submission at
  `POST /v2/agora/records/{id}/publication/local/challenge`.
  Verify the destination against the local contextual clock authority.
  Return an `agora-publication-read-challenge.v1` for this intent only.
* Use the existing nonce and proof headers on
  `GET /v2/agora/records/{id}/publication/local`. Sign the canonical challenge
  under `orbiplex.agora-publication-local-proof.v1` followed by a zero byte.
  An ordinary outcome, case material or projection proof cannot substitute.
* Return a signed `agora-publication-observation.local.v1` statement using
  the existing publication readback signing domain and prefix. Bind the
  distinct schema, destination, submission digest, challenge nonce, observation
  time and outcome. Require an explicit readback grant for the configured
  clock key. No implicit grant follows from the receipt signing permission.
  Loss of that dependency leaves the remote observation unavailable.
  Previously verified local results remain readable within retention.

The two successful outcomes are `committed` carrying the original
`agora-publication-receipt.local.v1`, and `absent-as-of` carrying the
positive coverage revision at the coherent read. Keep this global revision
inside the host adapter. It must not reach the participant view, the work
revision or the cursor. Use the snapshot time
for absence. Verify the outer signature, live challenge and original
receipt with the same pinned authority. Require acceptance inside the
delivery window and no later than observation. An absence can authorize
a human retry only during that execution, under the same command guard.
It cannot seal a negative result, survive restart as a permission or
prove that no request is in flight. Any uncertainty withholds retry.
These local implementation schemas stay with Node. They carry neither
a participant identifier nor an archive membership.

#### Covered local admission feed

Design dependency of [P013-ARCHIVE-001](013-whisper-social-signal-exchange.md#shared-public-archive).
A local consumer can prove coverage only for a stated source generation
and interval. SQLite must supply a bounded, ordered topic inventory at the
start of every pass. The Alpha contract admits up to 1,024 topics per
inventory. Stop the query at 1,025 keys and refuse the whole pass with
`topic-inventory-limit` before advancing any cursor. Unbounded
`topic_keys()` followed by truncation cannot implement this contract.
An unavailable inventory or a changed source generation requires a new
consistent inventory. A deleted topic with outstanding obligations
must remain discoverable as a coverage gap.

A newly observed topic starts at its declared coverage origin, including
earlier retained admissions. Capture a stable through-sequence and read
at most 64 entries per page. A cursor binds source generation, topic and
last continuously accounted sequence. Convert inclusive `from_sequence`
to an exclusive resume position with checked arithmetic or verify and
skip the exact checkpoint. A visible filtered page alone cannot attest
to gaps. Account for policy exclusions without handing excluded content
to the consumer. Separate the progress key from the data supplied for
record binding. The feed carries exact signed author bytes, public
record identity, relevant policies and verified admission evidence,
including retained contextual admission where required. Omit local
author attribution, peer, principal, delivery path and transport metadata.

Persist a cursor only after durable acknowledgement of each eligible
record and its membership. Retain the required bytes through that point
within the configured owner quota. Reserve capacity before accepting a
coverage obligation. A full queue must report backpressure. If retention
policy forces earlier loss, preserve a gap and refuse completeness. Never
extend disclosure authority through a hold. On loss of evidence, unknown
sequence, generation change, conflicting bytes or quota failure, preserve
the last justified cursor and report `admission-coverage-incomplete` with
the affected scope. No claim may extend across the missing interval.
Only revalidated coverage permits progress beyond it.

The installation owner enrolls a single consumer for the adopted SQLite
source generation before enabling archival duties. For first enrollment,
inspect the stopped registered database under its writer lease using a
read-only transaction. Check complete coverage and capacity and return
only the candidate generation. The manager compares this value with its
independent source inventory before approving enrollment. Inspection
confers no authority to enroll or start. On restart, compare with the
originally approved generation. Require a separate decision for a
replacement source.

Stopped enrollment holds the existing writer lease through verification.
Open only the registered database at its current schema, without
creation, migration or repair. Require a contiguous retained prefix
from position zero on each topic and capacity for the entire backlog
before first enrollment.
Reject orphan release positions. Recheck live authority before commit.
Replaying the exact enrollment preserves all releases and cannot rebind
the consumer or resize its reservation.

The SQLite attachment reserves up to 1024 positions across all topics.
A lost key, an expired grant or a mandatory deletion before acknowledgement
can eventually block every new admission. Warn the installation owner at
80 percent and at exhaustion, including on reopen. Recover the original
consumer first when continuity is still provable.

If that is impossible, stop both the consumer and the relay. The local
installation owner may explicitly abandon the entire attachment under
the original exclusive writer lease. Review a digest binding the source,
generation, consumer, quota and each half-open interval from the released
prefix to the topic end. Recheck that exact cut under the writer. Record
the gap and free the reservation atomically. Preserve previous releases.
A lost reply permits inspection and replay of the same cut. Refuse drift
and in-place reenrollment. The installation remains incomplete across
restart even with no backlog. Restart serving without the archive job.
Future coverage requires a separately approved fresh installation.
This local operator action grants no consumer authority or repair rights.

Enrollment and capacity changes are outside the release operation.
Resolve the admitted Agora
component and use only its authenticated host channel. The internal POST
`/internal/agora/admission/release` carries
[`agora-admission-release.local.v1`](../../schemas/agora-admission-release.local.v1.schema.json).
No product listener, participant, author, UI proxy or remote relay receives
this authority.

The consumer may release only a fenced contiguous prefix after durable
storage and membership or verified exclusion of every slot. Scope the
request to the source instance, generation, consumer digest, topic and
positive exclusive end. Preserve the integer exactly as canonical decimal
within SQLite's signed 64-bit range. Cap each decoded body at 4 KiB.
The request has phase `release`. Recheck installation, live invocation and
deadline at the writer boundary. A successful reply has phase `released`
and repeats every other field exactly. This means the release covers at
least the requested prefix. A replay grants no additional capacity.

A missing, late or mismatched reply cannot confirm release. Reconcile
against the next covered inventory before another attempt. The consumer
may retry an unreleased durable prefix without appending again. If the
relay has released beyond the consumer checkpoint, stop and report
incomplete coverage. The service never infers progress from a timeout.

#### Delivery deadline and bounded exact retries

For Whisper the hard transport deadline D is the earliest of the signed proof
expiry, certificate expiry, epoch end and any earlier transport or consent
cutoff. AD carries D across handoff and restart. It starts no POST or room send
at or after D. Each SQLite retry preserves delivery identity, exact bytes and
submission binding. Lost responses use the ordinary exact retry budget. A
bound, recognized `relation-target-unresolved` response permits evidence-change
retry in that same budget. Other refusals retain their own disposition.
The named adapter retains `commit-budget-exceeded` from the exact 422 refusal
as a permanent attempt diagnostic. It does not replace signed evidence about
admission or closed absence.

For a new bound SQLite decision, the carried snapshot identifies the stream
and its submitted head. If the relay has already observed a newer authenticated
head of that stream, it uses that head for eligibility and binds it in the
receipt. The issuer, scope, revision, timestamps and cumulative revocations
must agree with the stream's advance law. A conflicting head refuses. Current
freshness and revocation checks still apply at admission. AD resends the
original POST under the original author proof and delivery cutoff.
Exact replay of a committed binding uses the snapshot named in the receipt,
including after the relay learns a later revocation.

The AD owner caps all physical POSTs per intent and destination, including
the first request and transport retries. It preserves the remaining budget and
next due time across restart. Use bounded backoff with a minimum interval and
reserve the final feasible retry before D minus the execution margin while
evidence-change remains unresolved. Skip missed slots after restart. Reserve
each attempt before I/O, then apply permission, route and deadline at the
effect boundary. Confirmed admission stops further publication attempts to
that destination. Measure the cap, minimum spacing and execution margin in
the SQLite gate.

The named SQLite transport verifies the signed cutoff at handoff. AD
freezes it and the retry parameters in the first exact plan and carries
the earlier of this cutoff and its transport TTL as run expiry. The local
transport owner may set a shorter TTL for a named relay. Freeze the effective
expiry when creating a run and keep it across restart and configuration
changes. A transport expiry before the signed cutoff leaves admission
unresolved until the relay attests a commit or attests closure at or after the
signed cutoff with complete coverage. The separate read horizon still applies.
The SQLite reservation publishes the next due time together with the debit. Recovery
selects due work before applying its batch limit. Each due pass owns one
attempt with an exclusive launch bound, distinct from its completion
deadline. The adapter rechecks both immediately before the POST.

The operator's local outcome reports the signed delivery cutoff and whether
the author store's durable clock reached it. New author checkpoints retain
all bounds that set that cutoff. Earlier checkpoints can report the signed
cutoff with an empty list of recorded bounds. When the clock is fenced at
or after D, `closed-before-handoff` requires both a fenced author fact that
the handoff never started and an exact absent result from the selected AD
ledger. The author records a possible handoff before allowing the initial
AD submission. A newly initialized ledger may lack an earlier submission.
After a possible handoff, the exact retained AD identity supports replay.
When that identity is unavailable, the author requires reconciliation before
any further effect. Older approvals with unknown handoff history follow the
same rule. A relay's `closed-absent` is a distinct, signed admission
observation with its own coverage revision.

#### Confirming an outcome at the relay

Use the same post-commit readback after an acknowledged POST or a lost
response. The author holds an ephemeral Ed25519 key per intent. A submission
binds the key, destination, record ID and digest, attempt and deadline under a
dedicated submission domain. Matrix carries the corresponding binding in a
versioned carrier outside the signed author bytes. The event, room and sender
must match the receive-side binding. The carrier contains no list of relays.
A relay challenges the holder with a bounded, single-use nonce. The signed
response binds the separate read purpose, destination, record and digest,
intent key and expiry, plus the room attempt for Matrix. Check authorization
and the publication route for both the challenge and the read. Keep the
key alive only through the last authorized readback.

The [submission binding](../../schemas/agora-publication-submission.v1.schema.json)
signs the JCS `statement` under the domain prefix
`orbiplex.agora-publication-submission.v1` followed by a zero byte. The digest
of that preimage is the attempt identity. It covers the intent`s start,
delivery cutoff and read cutoff, so a change to any of them selects a different
attempt. A [read challenge](../../schemas/agora-publication-read-challenge.v1.schema.json)
covers this digest, the `GET` method, a relay-generated nonce and a read cutoff
within the signed read horizon. The author signs the whole JCS challenge under
`orbiplex.agora-publication-readback-proof.v1` followed by a zero byte. The
relay checks its own saved challenge and consumes it atomically under its
current read authorization.

The SQLite POST on `/v2/agora/topics/{key}/records` accepts
[`agora-publication-admission-request.v1`](../../schemas/agora-publication-admission-request.v1.schema.json)
for a bound full-record attempt. Its closed carrier embeds the existing
admission request and signed submission. The receiver checks the destination
against the host's public node identity, then binds it to the witness and
exact author bytes in SQLite. An unsupported carrier must be refused as a
whole. The original unbound admission request remains available to its
existing callers. A successful POST is still distinct from a commit
observation through the readback protocol.

The same POST accepts
[`agora-publication-record-request.v1`](../../schemas/agora-publication-record-request.v1.schema.json)
for ordinary public records in these admitted envelope families:

| Record kind | Content schema | Producer owns |
|---|---|---|
| `opinion` | `resource-opinion.v1` | Reviewed P026 opinion and permitted revision. |
| `comment` | `plain-comment.v1` | Reviewed P026 comment and its authorized references. |
| `offer-snapshot` | `service-offer.v1` | Authorized P067 offer snapshot. |
| `seed.node-advertisement.accepted` | `node-advertisement.v1` | Accepted P025 advertisement. |
| `seed.capability-registration.accepted` | `seed-capability-registration.v1` | Accepted P025 registration and its sequence. |
| `seed.capability-revocation.accepted` | `capability-passport-revocation.v1` | Accepted P025 revocation. |

The carrier contains the signed submission and exact base64url author bytes.
An unsupported pair, witnessed author proof, detached manifest or declared
routing policy refuses at this boundary. The relay applies the ordinary
author, topic, content, custody and reference gates. It uses an independently
authorized local clock receipt whose authority equals the destination node.
The same SQLite transaction commits the record, author bytes, receipt and
intent binding before D. Exact replay recovers that binding. A separate
intent for the same exact public bytes needs its own binding within its window.

Each producer authorizes its own facts and named routes. In Seed Directory,
this input is a bounded read of the owner's committed local ingress facts.
It preserves the exact accepted registration sequence and signed artifact.
The draft uses the Seed transaction's commit time for `authored/at`. The
publishing authority supplies its own identity and outer signature. Each
page records the transaction cursor covered by its snapshot. A full page
with more local facts covers only the returned prefix. A page that exhausts
the local facts covers the snapshot head, including any trailing projection
or replay transactions, which create no local publication work. The
publisher persists that cursor only after recording the disposition of
each returned fact and its selected delivery units. Recovery consults the
frozen submission and AD ledger before any further handoff.

For the embedded Node publisher, configuring the Seed HTTP server enables
local acceptance. Publication additionally requires S020 and an explicit
AD allow for `seed-directory-publication` and
`agora-publication-record-request.v1`. The allow names the exact
`agora-destination` relay authorities. The owner checks the original
committed fact and current destination grant before each POST. It checks
the same authority before challenging a relay for a signed result. A
transport acknowledgement alone does not establish admission.

For an ordinary P026 opinion, the local operator can submit
[`agora-opinion-publication.local.v1`](../../schemas/agora-opinion-publication.local.v1.schema.json)
to `POST /v1/agora/opinion-publication`. This requires an authenticated
operator session and current local participant authority. The host verifies
the signed author bytes and their digest. Consent names the exact relay
authorities, the direct route and separate delivery and readback cutoffs.
The delivery cutoff precedes the readback cutoff. The signed window lasts
at most 24 hours. An exact operation replay recovers the original intent.
A changed digest, destination set, route or cutoff requires a new operation.
The owner commits the sealed intent and exact place grants before AD
can take ownership. Expiry retires the sealed material and grants, keeping
the operation tombstone for seven days. The result
[`agora-publication-handoff.local.v1`](../../schemas/agora-publication-handoff.local.v1.schema.json)
reports local handoff for each place. Confirmed admission requires the
separate observation below.

For a P026 record from Compose, the operator submits
[`agora-composed-publication.local.v1`](../../schemas/agora-composed-publication.local.v1.schema.json)
to `POST /v1/agora/composed-publication`. The command accepts signed
`resource-opinion.v1` opinions and `plain-comment.v1` comments. The host
checks the same live operator and participant authority and commits the same
kind of named handoff. The local review binds the unsigned document,
including its references, to the exact destination set and both cutoffs.
Named publication uses AD for every effect. If handoff is uncertain, the
operator reads the existing operation. Composed operations use the existing
owner's readback and withdrawal commands below. The opinion approval command
continues to require an opinion.

The operator can read the retained
[`agora-publication-outcome.local.v1`](../../schemas/agora-publication-outcome.local.v1.schema.json)
using [the opinion readback command](../../schemas/agora-opinion-publication-readback.local.v1.schema.json)
on `POST /v1/agora/opinion-publication/readback`. An explicit observation
selects one approved place with a possible handoff and uses the same named
route authorization as publication. Verified local receipts project as
`confirmed-local-receipt`, with revision and evidence digest. Contextual
admissions retain their profile, context and epoch scope. A terminal opinion
observation and the end of retries for that place commit together. The
operator can withdraw selected places via
[`POST /v1/agora/opinion-publication/withdraw`](../../schemas/agora-opinion-publication-withdraw.local.v1.schema.json).
Withdrawal closes future posts and observations. It preserves any retained
outcome, and a response still in flight cannot add a new observation after
the withdrawal commits.

Expose a minimal authenticated result bound to the exact commit, destination
and bytes. Whisper's contextual portion supplies its scope and evidence digest.
The relay keeps status, inventory and witness internals private. Validate the
underlying receipt or Matrix event and local decision before projection. A
prepared proof, POST response or room acknowledgement alone cannot confirm
admission. Different intent keys for identical public bytes have separate
authorization and observations.

The challenge endpoint is
`POST /v2/agora/records/{id}/publication/challenge`. Its body is the signed
SQLite submission or the signed `submission` from the named Matrix carrier.
It returns the same challenge shape for either backend. The subsequent
`GET /v2/agora/records/{id}/publication` presents the challenge nonce and
proof in the `X-Orbiplex-Agora-Publication-Nonce` and
`X-Orbiplex-Agora-Publication-Proof` headers. The relay checks its current
client and topic history access on both requests. Challenges are volatile.
A restart requires a fresh challenge. Responses carry `Cache-Control: no-store`.

For Matrix, the challenge's `submission/digest` is SHA-256 over
`orbiplex.agora-matrix-readback-binding.v1`, a zero byte, and the JCS array
`[destination/id, room-submission/digest]`. This ties the shared room intent
to one relay's node key for this read. The relay checks its adopted room,
sender and topic at both requests. The read can locate the exact signed
attempt before the author knows the event ID. A verified retained PDU and
local commit yield `committed-matrix-event` with the local source revision,
PDU digest and scope when contextual. A live, independently verified inbox
entry for that attempt yields `waiting-for-evidence`. Missing or pruned
material yields `unresolved`. An unknown attempt makes no claim about
another intent with the same author bytes.

[`agora-publication-readback.v1`](../../schemas/agora-publication-readback.v1.schema.json)
signs the JCS statement under the `orbiplex.agora-publication-readback.v1`
prefix followed by a zero byte, using the destination node key under the
explicit `agora.publication-readback.v1` host signer grant. The observation
binds the signed submission and challenge nonce. The holder checks both,
the pinned destination, the observation time and the signature. A committed
outcome carries the exact store revision, contextual scope and receipt digest.
An ordinary public record uses `committed-local-receipt` with its store revision
and the digest of `agora-publication-receipt.local.v1`. Its signed observation
uses the same challenge and signature domain. Consumers require the proof
class that matches their submitted carrier. The closed cutoff observation
attests coverage of the shared SQLite binding index. An unresolved outcome
supplies no negative admission claim.

The contextual SQLite client recovers the exact signed submission from the
author's frozen intent. It uses the retained delivery plan when available.
Otherwise it can resolve the current read route for that exact intent without
creating an AD delivery or reserving a POST. It checks possession of the
intent key before contacting the relay and rechecks the adopted outbound route
and author permission for both requests. Reconciliation remains available
within the signed read horizon after the delivery cutoff. The client also
checks that a confirmed scope matches the retained author record. A validated
observation can enter the author's journal with its challenge and verification
time. An unsigned response or a failure to observe leaves the result unproven.

Under the existing SQLite policy in A1a, a refusal leaves no durable attempt,
reservation or key binding on the relay. The relay may advance its scoped
status cursor using authenticated issuer material and retain the cursor's
status and profile as source-scope authority state. The author may retain its
observed typed response. A lost refusal can be recovered by re-evaluating the
exact POST within D. The relay binds the key atomically with a successful commit.
Before witness signing, the named relay commits a private preparation that
binds the exact submission, the witness decision, and the status and
certificate digests. It keeps the author material in the active request.
The preparation is unavailable through historical and destination readback.
Only the final transaction publishes the record, receipt, nonce and binding.
It preserves authenticated status observations and rechecks the target and
revocation before the commit. A refusal discards the private preparation.
Exclusive reopen discards interrupted preparations. Scheduled retention
also clears them after their existing commit window. The same native receipt
policy and commit budget apply.

After D the holder can present the signed submission binding and prove
possession even when the relay has no prior binding. A confirmed absence for
that intent must bind the full request and a relay revision that covers all
eligible writes. The relay enforces D on later entries and orders the read
with admission transactions so no eligible earlier write can commit after
that negative observation. Retention gaps, uncertain authority and an open
write window yield an unknown outcome. A public record admitted under another
intent remains a separate observation. Unknown and previously rejected
bindings of the same access class have the same negative readback.

The installed challenge owner holds at most 1,024 concurrent challenges
across read purposes. Each one expires after at most 30 seconds and by the
signed read cutoff. Exhaustion returns HTTP 429 with `admission-capacity`.
Before returning an outcome, private material or projection, the relay
checks both the challenge lifetime and current read authority again.
The installed SQLite binding journal retains at most 16,384 committed
bindings through their individual read cutoffs, bounded by the signed
24-hour horizon. Exhaustion refuses a new binding with HTTP 503
`admission-unavailable`. It preserves existing commitments and readback.

These limits are shared on the installed profile. Partitioning challenges
by signed submission requires proving possession of the intent key before
charging that submission's quota. The submitted carrier can be public.
A partition of durable commitments requires an authenticated producer or
admitted topic as the resource key. Qualification of such quotas must show
that a full partition still leaves room for an independent authorized one.

The native SQLite readback may return `closed-absent` only with
`time/policy = witnessed-admission-receipt-v1`, a positive coverage
revision, its coverage start and the already closed time boundary. The start
must be no later than the submission's signed opening time. The closed
boundary is at or after D and no later than the signed observation time.
The revision identifies this local coverage snapshot; a committed result's
revision identifies its binding row.

The owner seals its bounded binding journal and coverage clock against a
separate durable file. It prepares the next fence before committing SQLite.
A restart reconciles a pending fence with the exact database head. Lost
coverage, restored older SQL or mismatched journal contents leave the result
unresolved. Completing a negative read advances the durable time floor in
the same writer lane as admissions. Clock rollback cannot reopen that
window. An existing binding remains a known possible commit even if its
receipt or payload is unavailable. Migration begins coverage at activation
and preserves older positive readback while that evidence is retained.

#### Operator recovery of destination coverage

On `publication-coverage-unavailable`, stop the SQLite relay and retain its
database, WAL and coverage markers together before recovery. Run the installed
relay executable on the original, stopped installation. The local scope binds
the file identity and installation. A copied database has a different identity.

```sh
(
  umask 077
  attempt=$(mktemp -d "${INCIDENT:?}/coverage.XXXXXXXX") || exit 1
  orbiplex-node-agora-service --inspect-destination-coverage "${RELAY_DB:?}" > "$attempt/report.tmp" &&
    mv "$attempt/report.tmp" "$attempt/coverage.json" &&
    printf '%s\n' "$attempt/coverage.json"
)
```

Each invocation creates a private directory under the incident. Only a
successful inspection publishes the final report. Failed attempts can leave a
temporary file in their own directory. Keep the executable in place during
inspection. Compare `inspector/executable-sha256` directly with the release
artifact's lowercase hexadecimal SHA-256. Use
`sha256sum "$(command -v orbiplex-node-agora-service)"` on Linux or
`shasum -a 256 "$(command -v orbiplex-node-agora-service)"` on macOS.
If the executable digest cannot be read, the inspector reports
`coverage-inspector-digest-unavailable`. Sign the report
according to local incident policy where required. The observation grants no
authority to advance or discard a fence.

| Observed state | Action |
|---|---|
| `pending-matched` | Restart the original relay. Its normal reconciliation promotes exactly this SQL successor. Inspect again after a clean stop for `committed-matched`. |
| `committed-matched` | Resume the original installation. The ordinary readback still checks the signed window and the installed coverage start. |
| `ambiguous-pending` | Compare the reported SQL head with the committed head in the marker. Equality is consistent with both an interrupted transaction and a later restore. An unrelated or missing SQL head gives no continuity evidence. Check independent backup, restore and transaction history. Recover the exact pending SQL head, including its WAL, on the original backing if available. Only a verified head match enables promotion. If the exact pending head cannot be recovered, start fresh coverage on a separately admitted installation. Earlier windows remain unresolved. |
| `coverage-unavailable` or inspection refusal | Preserve the incident. For a live writer stop it cleanly. Let the original owner perform normal staged-file recovery before inspection. If the matching backing cannot be recovered, start fresh coverage on a separately admitted installation. Earlier windows remain unresolved. |

An operator assertion alone cannot distinguish rollback from restore. Deleting a
pending marker or copying a committed marker from a snapshot can produce a false
negative readback and is prohibited.

Deferred intake confirms its SQL change after fence promotion. The contextual
inventory companion opens an independent connection and can read a committed
snapshot without consulting the destination fence. The marker also shares
the installation's storage failure domain. Restoring SQL and the marker
together can erase local evidence of a newer head. Equality with the previous
committed head therefore does not establish that the successor was never
observed. Changing reconciliation would require an observation-order proof
covering every external reader and a marker that survives the supported restore.

Before the next campaign, run the following check on the reference host with
`TMPDIR` set to the acceptance volume:

```sh
cargo test --locked -p orbiplex-node-agora-relay-sqlite --test publication_receipts full_binding_journal_publication_and_readback -- --ignored --nocapture
```

The budgets are **100 ms for a fresh bound publication** and **50 ms for a
positive binding read**. Both apply to the maximum of 21 warm samples on the
reference host. Each publication starts and ends with 16,384 bindings. One
old binding expires and one new binding is committed. Time the entire
`ingest_bound_record` call through reconciliation, binding insertion, pending
mark, SQL commit and final promotion. Separately time
`local_receipt_destination_commit` through receipt lookup, verification and
reconciliation. Check that the read returns the newly committed binding.
Keep signing, fixture setup and assertions outside the timers. The reference
fixture uses an ordinary SQLite receipt, one caller, and empty deferred and
projection tables. Investigate any breach before campaign entry. The Node
implementation ledger records both distributions.

Matrix A1b and the v6 SQLite deferred path may retain private attempt facts
only for the holder, with explicit admission budgets and retention. Bindings
and one-time challenges expire, and an unavailable or incomplete read never
authorizes republishing different bytes automatically.

### Optional direct distribution {#f2f-delivery}

[P042-F2F-001 revision 1](042-inter-node-artifact-channel/f2f-admission-baseline.md#revision-1)
defines the optional producer handoff without changing P035-001–003.
[P042-F2F-003](042-inter-node-artifact-channel.md#f2f-tracker) owns its implementation.
Prefer a configured AD route or inline parallel targets for an ordinary
shared buffer when all admission constraints match. For destination-bound
publication, reuse the retained author bytes and keep each relay or room
submission intact.
A peer receives no submission authority. Its receipt never counts as a
relay observation. Reuse the readback evidence per selected relay for
[F2F01, F2F02 and F2F07](042-inter-node-artifact-channel.md#f2f-acceptance).
Report absence or removal only to the extent that relay attests it.
Use the [P042 decision table](042-inter-node-artifact-channel/f2f-admission-baseline.md#plans).
Keep one destination-bound submission per SQLite destination or
physical Matrix room. A lost peer reply must never replay it. In
F2F02 compare the journal before and after peer recovery. For F2F06
and F2F07 an [authorized return](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return)
restores only the depositor's bytes. Recheck author authority and the
intended destination independently before any later relay submission.

Supply [FI02](042-inter-node-artifact-channel/f2f-admission-integration.md#fi02)
with an ordinary ingest control on a working relay. In the direct
run use the same released author buffer before any relay stamp.
Check for zero new submissions or relay observations. Composition
with an actual publication remains in P042-F2F-003.

### Delivery Integration Tracker

All three rows are mandatory hard-MVP and `alpha-node` blockers until `done`.
Hard MVP requires all three gates, including the local and
remote runtime acceptance in P035-003. Completion requires retained Node runtime
evidence and reconciliation of `docs/MVP.md`, the
`agora-producer-delivery-integration` ledger row and the release profile. Existing
S023 adapter or relay baseline completion does not satisfy this gate. S008 links
here rather than maintaining duplicate task status.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P035-001 | Freeze producer-to-AD publication binding | done | Existing S023 `agora-default`; S010-002-AGORA for A1b | Inventory UI, Dator, Seed Directory and other direct publishers; classify local-only/test clients separately; pin caller/authority propagation, exact signed bytes, intent/delivery correlation, timeout semantics and ownership of every existing outbox. Contract fixtures cover policy refusal before effects and recovery after submission ambiguity. Qualify per-destination outcomes with the SQLite and Matrix consumers, including a shared room event with independent relay observations and the qualified single-hop egress path. A1a qualified the SQLite subset under P013-DFR-004-RELAY. `node:docs/evidence/agora-publication-delivery/2026-12-02-named-sqlite/README.md`. The A1b single-hop egress witness satisfies S010-002-AGORA. The producer/outbox inventory below records the scoped owners. `node:docs/evidence/agora-publication-delivery/2026-12-03-named-room-egress/README.md`. |
| P035-002 | Migrate Node-owned publishers | done | P035-001 | P026 compose/opinion/comment authoring, P067 Dator offer snapshots and accepted Seed facts use the same host delivery seam with explicit route configuration. UI reports pending versus confirmed publication. No duplicate sends or component-private transport retries. Raw and unaccepted Seed requests are kept out of publication. Domain state survives delivery failure. The A2 run qualified the installed producers. P035-001 now satisfies the delivery-binding dependency. |
| P035-003 | Retain local and remote relay acceptance | done | P035-002 | Exercise actual producer -> signer -> AD -> local/remote Agora -> query with unchanged record id/signature/about fields. Outage, remote-accepted/lost-response, restart, duplicate retry, expired/revoked authority and denied topic fixtures pass. Private fallback is refused. Preserve Matrix federation and direct relay API compatibility. The A2 run qualified ten runtime cases. The named publishers and compatibility case use the topology described below. |
| P035-003-PERF | Qualify destination coverage cost before alpha-node | todo | P035-003; P035-019-DEFER | The reference-host full-journal baseline is recorded in the Node implementation ledger under `agora-producer-delivery-integration`. Relay owner measures fresh writes, repeated positive reads and deferred intake on the weakest supported hardware class under contention, including time queued on the writer and impact on ordinary ingest. Evaluate a verified head cached under the owner lock. Document all SQL writers, advisory-lock assumptions, restore detection and invalidation on errors. Require full reconciliation on open and after failure, independent inspection, and crash/restore tests before adopting a cache. |

The 2026-12-03 A2 evidence covers the named SQLite producers and ordinary
Matrix publication on one stock Synapse homeserver with two relays.
`node:docs/evidence/agora-publication-delivery/2026-12-03-named-publishers/README.md`.

The 2026-12-10 requalification repeated ten A2 cases after reviewing
the publisher authorization window. The ordinary Matrix compatibility
case used one stock Synapse homeserver. The native Story 013 case
used the newly verified VFKit image. Fresh reads from the adopted
stores reproduced the qualified result.
`node:docs/evidence/agora-publication-delivery/2026-12-10-named-publishers-regression/README.md`.

The A1b named-room run qualified one shared AD handoff, independent
waiting and committed relay readbacks, replay across restarts, and a
refusal after room audience expansion under the adopted HTTPS egress.
The qualified S010-002-AGORA witness measures the one-hop path to the
homeserver and both relays, with zero direct requests after egress loss.
Inter-homeserver federation has separate acceptance criteria.
`node:docs/evidence/agora-publication-delivery/2026-12-03-named-room-egress/README.md`.

#### Publication producers and outbox ownership

Source inventory for P035-001, 2026-12-03. Named publications use the
common frozen-intent seam. Compatibility and relay ingress stay explicit
so their transport result cannot appear as a named destination decision.

| Producer or boundary | Authority and exact bytes | Durable owner and replay |
|---|---|---|
| Whisper authoring, selected SQLite relays or Matrix rooms | The operator owns the reviewed authoring operation and approves the destination set and route. The host freezes the signed author buffer and independently signs and binds each SQLite submission or shared Matrix room submission. | The host authoring journal owns the intent, route consent and observation references. AD owns a handoff's transport and exact retry. Each relay owns admission. The UI reads the host result after an ambiguous response. |
| Agora UI Compose, Opinion and Comment with named publication | The UI reviews the document and consent together, then hands exact JCS signed bytes and the reviewed-operation ID to the host. The host verifies the participant and author binding. | The sealed host publication journal records approval and AD correlation. The UI reads this operation after timeout. It has no additional transport outbox. |
| Dator selected or standing offer publication | The host's Dator owner signs an eligible offer snapshot under the current grant and freezes the exact publication intent. Standing publication rechecks authority under S020. | Dator retains the domain operation and material. Its scheduled work recovers the handoff and observations, while AD retries the existing transport. |
| Accepted Seed Directory facts | The Seed Directory owner freezes only signed accepted facts under the publication grant. Raw intake and unaccepted facts stay private. | The Seed owner retains the domain fact and bounded publication intent. S020 recovers the handoff and observes its outcomes. AD is the transport owner. |
| ADC release | The case authority and executor bind the exact release and its admitted carrier to the reserved AD identity. It has a separate versioned custody and authorization contract. | The case and executor retain the committed release and reservation. AD owns transport. This inventory does not qualify the v6 release path. |
| Configured-relay UI and explicit `agora records post` | Historical direct relay clients use the configured Agora endpoint and its existing ingress permissions. The CLI parses and serializes its JSON input. This interface cannot attest to the original input byte framing. | SQLite owns its local admission. Matrix compatibility may stage forwarding in the relay's publication journal. These routes have no named author-side intent, per-place readback or recovery guarantee. |
| AD local inbox, relay-native projections and Matrix sync/history | These are relay ingress or relay-owned derived records. Their caller, signer and publication policy are scoped to that role. | Agora owns its admission, forwarding, and receiver journals. An inbound AD call to the local Agora channel is an admission boundary. It creates no producer-side retry owner. |

The initial inventory references the Node owners in
`daemon/src/nym_applicant_host/publication.rs`,
`daemon/src/identity_host/agora_opinion_publication.rs`,
`daemon/src/dator_publication.rs` and
`daemon/src/seed_directory_host/publication.rs`. Configured-relay callers are in
`agora-ui/src/agora.rs`, `agora-ui/src/authorship.rs` and
`agora-cli/src/main.rs`. Inbound AD composition is in
`middleware-supervisor/src/lib.rs`; relay-owned forwarding and receiver
replay are in `agora-relay-matrix` and `agora-service`.

## Decorrelated Bucket Pull (2026-10-27)

Implementation contract for
[P013 dormant-fact resonance](013-whisper-social-signal-exchange.md#dormant-fact-resonance-2026-10-27),
exercised by [Story 014](../30-stories/story-014-dormant-contest-entry.md).
The relay stays semantics-blind (section 1.1). Whisper owns the decorrelation
vocabulary that selects topic keys.

A reader that wants to discover rumors without revealing private interests
pulls whole topic buckets: every record under one topic key within one time
window. Section 5.1 already lists records by topic with an opaque cursor, but a
cursor alone does not tell the reader that a time slice is complete, and the
reader has no cheap way to decide whether pulling a whole prefix fits its
budget.

**Historical design.** The following allocation of window commitments to
v1 and allowance for coarse filters are superseded for the first snapshot
profile by [revision 2](#bounded-public-snapshots).

- **Windowed complete slices.** The topic listing accepts a half-open window
  over relay receipt time (`relay/received-at`). Authored time is not trusted
  and is not used. Pagination within a window is complete and stable, and
  `agora-query-attestation.v1` binds the window and states completeness or
  pruning.
- **No fine filters required.** A relay MUST NOT require content filters for a
  bucket pull and SHOULD NOT offer facet filtering for Whisper topics; `kind`
  remains an admissible coarse filter.
- **Volume summaries and prefix enumeration.** The relay reports record counts
  and byte totals per topic key and window, and enumerates topic keys under a
  prefix, so a reader can choose pull-all mode in a small federation. A summary
  reveals the same bucket as the pull it precedes.
- **Mirrors.** A reader may pull the same slice from several relays; record ids
  deduplicate the results.
- **Deferred.** Compact per-slice facet filters published by the relay and
  tested locally, in the manner of BIP157/158 client-side filtering, may reduce
  bandwidth later. They need a separate privacy review.

### Revision 2. Bounded public snapshots (2026-12-26) {#bounded-public-snapshots}

#### Local authority for portable cuts

The v1 statement binds one node and one cut. Its signature establishes
neither federation membership nor the right to enumerate or export. Each
direct local decision binds the operation, authenticated owner, route,
scope, issuer descriptor and policy window to a local admission epoch.
An explicitly local context and an independently admitted federation lineage
are distinct. Missing required lineage refuses. An official federation service
request is unsupported even with an Agora topic-records passport. P024 and
P076 must admit that exact operation separately. No downgrade or discovery
is available here.

Exactly one eligible export grant may reach the dedicated signer. Bind the
choice before signing, check the exact response and recheck the basis after
commit, including on replay and each page. A stored result remains a choice
when the signer is offline. It grants no right to release under a changed
decision. The release model treats identity comparison, permission, durability
and withdrawal as independent premises.

Report verified bytes, reliance on the operator's historical role window
and current use separately. Signed time is a node assertion. Host observations
are independent local inputs with their own finite budget. A known withdrawal,
conflicting head, rollback, expired required input or exhausted local budget
blocks dependent use. A new endpoint, key or admission never inherits a cursor.
Each manual operation folds the supplied local observations once, including
when execution resumes as replay. A conflict between two retained cuts blocks
release while the status owner continues to record withdrawals. Expiring the
cuts cannot cancel a withdrawal. The host must allocate a fresh epoch for a
new policy window. Check the deadline and status again after the last host
permission decision. At the release barrier persist observed lease expiry
before returning a refusal, so a clock rewind cannot revive that ticket.

The inspection input digest commits to the framed export and the operator
trust policy. It excludes the mutable status, permission and evaluation time.
It cannot serve as a cache key for the current-use verdict by itself.
No personal or federation decision material is added to the signed manifest.
The fixture lane exercises these laws only. Production still requires P104-013.


**Accepted design.** This revision supersedes the page and filter choices
in the [October contract](#decorrelated-bucket-pull-2026-10-27). Its gates
are independent of the hard MVP. A page attestation can match every returned
row while failing to establish even the difference between an empty and a
fully pruned topic. A reader needs one observation of all eligible positions
and their cost before selecting a pull.

**Decisions and alternatives.**

| Decision | Consequence |
|---|---|
| R1. Separate the local core from its portable signature. | Reject a temporary Ed25519 writer. Only P104-013 can activate the production composite node signer. The local reader can qualify first. |
| R2. Accept a complete cut marked `may-grow`. | Waiting for final settlement can delay discovery through an entire epoch. A completion marker names this snapshot only. |
| R3. Record the first effective loss of live history, including loss of indispensable evidence. | Silently filtering expired proof would hide a gap. A payload and its proof expiring together cause one loss. |
| R4. Move local visibility to the history owner. | An independently written JSON overlay cannot provide a transactional revision. Import the whole marker once before enabling snapshots. |

#### Authority and visibility

The authenticated local Agora listener owns two POST operations under
`/v1/agora/topic-slices`, `/start` and `/page`. Each takes the corresponding
[request](../../schemas/agora-topic-slice-request.v1.schema.json) in a JSON body.
No query parameters, mixed variants, unknown or duplicate members, redirects
or content coding. Use `Cache-Control: no-store`. Keep access handles out of
URLs, public digests, traces and diagnostics. Authenticate before looking up
a scope. Require explicit public enumeration and separate export permission,
both off by default. Check effective ACL over the **entire** requested set,
including overriding descendants even if absent. Require history access for
each topic and family, again on resume and before each release. An unresolved
or denied check refuses the entire operation without disclosing membership.

Use literal bytewise equality for topic requests and literal byte prefixes
for prefix requests. Require nonempty canonical NFC UTF-8 keys of at most
512 bytes passing the Agora topic law. No normalization on lookup, aliases,
wildcards, `kind`, subject, search or private facets. P046's current Whisper
prefix is `ai.orbiplex.whispers/`. The `public-local-hide-v1` projection
omits locally hidden positions. A flag alone keeps the row. This profile
makes no claim to enforce future chain-revocation or flag policies. It does
not relax any effective access check. The policy label is constant, even
when no record was hidden. No hidden counts, raw sequences or global activity
marks appear in the response.

A start binds caller, 32 random request bytes and digest of the normalized
request. The same bytes replay the same authorized result without extending
its deadline. Different bytes under that identity conflict. On success
return JSON `{result, handle}`. The result is a local
[core](../../schemas/agora-topic-slice-core.v1.schema.json) or a portable
[manifest](../../schemas/agora-topic-slice-manifest.v1.schema.json) according
to the explicit representation. A random 32-byte handle authorizes lookup
only with the same principal, live view, permission and an in-plan ordinal.
A page POST returns one [page](../../schemas/agora-topic-slice-page.v1.schema.json).
All opaque bytes use unpadded canonical base64url. Retries reproduce exact
page bytes. Both endpoints require local authentication even for public data.

| HTTP outcome | Meaning and retry |
|---|---|
| 200 | Inspect coverage and settlement before using the response. |
| 400 / 413 | Malformed request or size limit. Correct the request. |
| 401 / 403 | Authentication required or scope refused. Change credentials or policy. |
| 409 | Request ID conflict, view changed or integrity failure. Resolve the cause and start a fresh snapshot. |
| 410 | Expired or unavailable resume. Start again. |
| 422 | Window, scope or work exceeds the profile. Submit a smaller independent request. |
| 429 | Capacity unavailable. Retry within the original deadline. |
| 503 | Required owner, signer or verification dependency unavailable. `slice-signing-unavailable` is mandatory before production cutover. No automatic fallback. |

#### One observation of history

Use a nonempty half-open interval of at most 24 hours ending no later than
observation. Compare instants at nanosecond precision. Wire timestamps use
UTC, nine fractional digits and Z. The local observation belongs to the
receiving history owner. An authored time, a remote hop label, a Matrix event
timestamp and an unverified ingress field are insufficient.

| Write or effect | Time evidence and visibility | Coverage consequence |
|---|---|---|
| Ordinary local, Matrix v1 | Local stamp before insertion. Resample a stale unbound stamp at the writer barrier. | A regressed clock that still permits publication ends the affected guarantee and invalidates dependent resumes. Coverage stays unknown for windows starting at or before the floor it missed. |
| Matrix v2 and bound room | Preserve the owner's original decision time through recovery. | Import can arrive late. Room completeness is outside this claim. |
| Witnessed and deferred publication | Preserve the bound reception T0 when publication becomes visible in T1. | Pending and refused attempts contribute no positions. A later cut can grow. |
| Duplicate, P041, detached | Preserve an existing live position once. Historical-only and private records supply none. | Neither a retry nor a gap in sequence numbers proves loss. |
| Prune or required proof lost | Record the original time and first loss per generation, topic and position atomically. | Include hidden positions. Repeated sweeps, a proof hold alone and loss of redundant evidence contribute no extra loss. |

Capture visibility revision, generation, observation floor, bounds and
eligible positions in one consistent read under the owner. Establish coverage
at adoption. Never infer earlier completeness from the oldest surviving row.
The adoption instant bounds that doubt. Later windows can be complete even
for topics with earlier records. An earlier row can claim a receipt at or
after adoption. Extend the uncertainty to the latest such claim in the topic.
An unreadable claim has no bound.
Track losses for empty topics too. Known intersection gives `pruned`.
An uncertainty interval, missing provenance, incomplete backfill or a gap
gives `coverage-unknown`. A row without required read evidence before a
loss was recorded gives `withheld`. Apply that precedence across a prefix.
Only the remaining case can claim `complete`. Refuse inconsistent present
evidence. Incomplete responses expose no partial catalogue. Their empty
lists convey no absence claim.

Advance the durable time floor at least to the exclusive end at the cut.
For `settled` require every admitted writer and recovery path in the same
generation and unchanged policy to guarantee future receipt times at least
that end. For bounded delay, subtract its maximum from the enforced writer
floor. An unknown bound yields `may-grow`. Use public path guarantees only,
never the presence of private pending work. A later loss can still reduce
availability. Later ingest beyond the cut cannot invalidate the frozen list.
Invalidate on changes to necessary authorization, evidence, content or view.
Check them after expensive work, at the final owner barrier before disclosure.
Keep signing, cryptographic verification and network I/O out of writer SQL.
A missing or indeterminate legacy visibility store requires reconciliation.

#### Bytes, trust and bounds

The local core is unsigned and nonportable. Bind the independent random
snapshot ID, opaque view generation, window, policy, observation, deadline,
coverage and settlement to an ordered directory. Sort topics by UTF-8 bytes
and positions by local sequence. A complete exact topic has one directory
entry even at zero. A complete prefix lists exactly its nonempty topics.
Pages have global zero-based ordinals, topic-relative zero-based positions
and exclusive ends. Fill groups of eight within each topic except its final
group. No empty page. The ordered entry index binds each record's unchanged
v1 ID, local time, byte length and digest. Hash raw record bytes before
parsing. Verify actual IDs using the original v1 contract, byte counts, times,
scope, order, presence and uniqueness. Recompute all aggregates.

For role X in `record`, `page`, `core` or `request`, hash ASCII
`orbiplex.agora-topic-slice-X.v1`, one zero byte and, respectively, the
exact raw record, JcsV1 of the page index, JcsV1 of the core or JcsV1 of the
request. Render as `sha512:` plus unpadded base64url of the full digest.
New JSON commitments use P104 JcsV1 with strict duplicate detection and
safe integers. Pages never commit back to their manifest. Transport handles
do not enter these objects.

P104 §7.2 signs JcsV1 of the declaration with only its top-level `proof`
omitted. Use the context builder with ASCII domain
`orbiplex.agora-topic-slice-manifest.v1` and the issuer descriptor CID.
Require both components of `mldsa87+ed448@v1`. The reader independently
admits the expected node, descriptor, role, time and scope. Require the
same CID in the node ID and proof key ID. A configured relay label cannot
grant authority. Test keys qualify no production writer. Keep P104-022's
unsigned query page and P104-023's record migration separate.

Export one manifest followed by exactly the committed pages and EOF.
Each frame has a four-byte unsigned big-endian JSON byte length followed by
that many UTF-8 bytes. No compression, external resolution or duplicate
members. Check length before allocation. Reject excess depth, wrong scope,
missing or reordered pages, extra bytes and duplicate IDs. Separate integrity,
signature, local trust, declared coverage, delivery and current authorization.
The unresolved refusal identifies the missing role (trust grant,
descriptor, manifest or page). A conflicting
pair requires two authenticated inconsistent cores for the same issuer,
generation and snapshot. An independently observed snapshot can differ.
A relay's statement cannot establish honest selection, a trustworthy clock,
authorship, global absence or completeness of a remote source.

| Per snapshot | Upper bound including framing where applicable |
|---|---|
| Topics, records, pages | 32, 128, 44 |
| Raw record, page, total | 256 KiB, 2 MiB, 32 MiB |
| Encoded record | 349,526 bytes, one base64url layer |
| Page cost | Sum of encoded lengths plus 65,536 bytes, at most 2,861,744 bytes |
| Core, framed manifest, export | 120 KiB, 128 KiB, 47,753,984 bytes |
| Envelope depth, request body | 16, 4 KiB |
| Portable verification | One composite proof (two components), one core digest, 44 index digests, 128 raw digests and 128 v1 ID checks |
| Active plans | Two per principal, 16 per relay, 256 KiB metadata each, maximum 300 seconds |

Use checked arithmetic and the strictest applicable lower limits. Reserve
work separately for owner revalidation, local knowledge, transport and
retries. Do not truncate results. Protect the original retention horizons
even before sweeps. Never copy payload into snapshot state. Reserve space
for invalidation before opening, sweep with existing retention, expire
delivery rights at the earliest applicable deadline and keep bounded
tombstones for replay. A failed preparation releases its active plan at once
and keeps its tombstone. Changing the relay generation releases all
superseded leases in that transaction, including plans being prepared.
On upgrade, reconcile obsolete leases before serving cuts. Neither action
reopens a spent request. One principal may hold at most 32 of 64 rows
including tombstones. Keep the concurrency and request rate of readers separate from
publication admission. A maximum snapshot must fit the default rate within
its lease. Restoring uncertain state requires reconciliation
or a fresh coverage start. Copies already disclosed remain outside recall.

#### Operator recovery before production

P035-016c gates production use of both local and portable cuts. A lost
revision mark, an unresolved pending write or a clock far ahead of real
time must never trigger automatic re-adoption. A matching mark and a
clock that has caught up permit ordinary operation again if the history
is otherwise healthy. Legacy unbounded uncertainty is sticky. The old
flag alone cannot distinguish adoption from an untrusted write.

Provide an explicit offline operator action under the exclusive owner
lock. Preview the installation, old generation, observed marker state,
cause and consequences. Require confirmation bound to that exact state.
A changed input refuses. A new generation starts at a newly trusted
observation. It cannot certify earlier history or silently discard known
uncertainty about later stamps. Reconcile or quarantine future claims.
Revoke old resumes and retain request tombstones through their original
horizon. Preserve publications, visibility, admission evidence, holds and
independent fences. A crash at any boundary must recover the same decision
or keep cuts disabled. Retrying the same confirmation cannot reset twice.
Ordinary reads, publication and erasure remain available independently.

The local preview binds the installation and file identity, marker, coverage
head and uncertainty, publication inputs, visibility revision, outstanding
leases and request tombstones. Confirmation requires the same stopped
installation, an unchanged observation and a trusted clock within 300 seconds
of the preview. The operator must first reconcile any database restoration
against the independent owners. The action cannot reconstruct absent request
IDs or evidence from a discarded copy. Foreign, malformed or partially
written markers require separate repair. Never overwrite them by guessing.

Only explicit confirmation can reclassify old unbounded adoption flags.
Adopt existing publications as pre-start rows. Keep exact losses, uncertainty
through later stamps and compacted loss horizons. An unreadable stamp remains
unbounded. Replace only the cut fence before committing the new generation.
A failed SQL commit then leaves a contradictory fence and cuts unavailable.
A fresh preview can authorize a new attempt. A committed generation spends
the original confirmation even if the operator never saw the response.

### Decorrelated Pull Tracker

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P035-016 | Stable public topic cut | done | P013-DFR-001 | Revision 2 local unsigned core. Prove selection and coverage laws, atomic visibility, empty and pruned windows, delayed writes, bounded resume and agreement of reference adapters. Gates A/B/D and applicable E/G. |
| P035-017 | Prefix catalogue and cost | done | P035-016 | One cut for all eligible topics, exact byte totals and page bounds, empty and denied descendants, budget refusal and F1 threshold choice. Applicable A/B/D/E/G. |
| P035-016a | Portable signed slice export | todo | P035-016, P104-013 | Qualify the dedicated P037 operation and production node descriptor, scoped disclosure, replay and bounded export. Signed A/B/D/E and P037 regressions in G. |
| P035-016b | Disconnected slice verification | todo | P035-016a | Gates C/E/G. Recompute the signed directory, exact ordered pages and totals with independent reader trust, zero lookups and denied network. |
| P035-016c | Explicit coverage recovery on an existing store | done | P035-016 | Required before production activation of public cuts. Exercise lost and contradictory marks, legacy uncertainty, forward clock jumps, stale confirmation, crashes and repeat recovery. Prove conservative adoption, invalidation of prior handles and preservation of unrelated owner state. |
| P035-018 | Compact slice facet filters | deferred | P035-016; privacy review | Relay-published per-slice filters matched locally. Reopen only after a measured bandwidth need. |

### Local qualification (2026-12-26)

Node `3093923bc7d3aa26c109b02c2997a2dcfc8c1816` and Orbidocs
`50a62b8d80ab3e7d6bc6739a62060f9dacbb4b61` passed the local scope.
See Node evidence commit `e5c73db678a20b9031c127cb882f7ecce21b4cd5`, file
`docs/evidence/agora-publication-delivery/2026-12-26-public-cuts/README.md`.
The formal gates A/B/D/E/G cover the unsigned local cut and prefix catalogue.
F1 covers the authenticated local Whisper threshold. The live Synapse test
observes only the local projection, including the interval before backfill.
The delayed-publication experiment showed why a complete, empty cut can
later gain a record. The production paths still report `may-grow`.

A separate rehearsal exercised composite signing, delivery verification in
an isolated process and the manual reader with fixture credentials. The
production mapping in P104-013 remains a prerequisite for a fresh rehearsal
and formal qualification of P035-016a/b and P013-DFR-002a. Export stays
disabled without that mapping. No change to P104-022, the hard MVP or
federation completeness follows.

### Release barrier review (2026-12-27)

A grant checked inside a write transaction may expire while the owner
commits. Withhold the opening, its replay and each page until the owner
checks time again after durable commit. Persist expiry even when the grant
ends at the same instant. Rewinding the clock cannot revive the lease.

The fresh local A/B/D/E/F1/G run passed 67 named witnesses on Node
`31ad42acffdfaccddc816dfeb2c9cba7444f1ce4` and Orbidocs
`d6b11b29c49dd3c48e51e6e0e01ff6f01bbe87f9`. The admitted report and
replay controls are in Node commit `64ee3012516dbb690ecd77851d32c635bc04ffc4` at
`docs/evidence/agora-publication-delivery/2026-12-27-public-cuts-review/README.md`.
The original archive remains pinned to the original reader.
The composite rehearsal remains outside both local claims.

### Coverage and capacity review (2026-12-27)

The first two runs adopted empty databases and raised the request rate in
their fixture. They did not show that adoption left every earlier topic
unknown forever, or that a 44-page cut could not finish within its lease at
the default rate. Failed preparations also kept their plans, flags ended
leases and readers shared slots with publication admission. The rules above
now bound each case.

The fresh local A/B/D/E/F1/G run passed 73 named witnesses on Node
`e969483bcf0b69768598687058b486b8ad53d665` and Orbidocs
`7b62ef45f6f48a94c33eca67c5de70d7b2da0d0c`. The report and replay controls
are in Node commit `d5c133040cf19843a4798d59a000f70f3d5506b4` at
`docs/evidence/agora-publication-delivery/2026-12-27-public-cuts-coverage/README.md`.
That revision lacked explicit coverage recovery on an existing database.
The later P035-016c qualification covers it. Isolated proof expiry still uses an
injected deadline. R3 stands as a defensive rule. Live registration
currently aligns proof and payload deadlines. The injection tests the
effect of losing indispensable evidence and does not qualify a natural
early-expiry schedule. A hold on the proof alone causes no loss.

### Lease recovery and local observation review (2026-12-27)

A clock regression previously invalidated both plans of a reader while
still charging both leases. The new local run qualified P035-016/017
with 74 named witnesses and 126 assertions on Node
`90737258f7a1697d832f26e38a4060cc498cf897` and Orbidocs
`b231be19525218c454137dc9963f9dcb6ea85736`. See Node commit
`86ac4f434dcf1b3dec099efab4409b0dc84f4bfb` at
`docs/evidence/agora-publication-delivery/2026-12-27-public-cuts-generation/README.md`.
Recovery of obsolete leases on reopen does not reset coverage. The separate
94-witness test-key rehearsal also checked DFR novelty
at the prior observation deadline during download. It grants no formal
standing to P035-016a/b or P013-DFR-002a.

### Stopped-owner coverage recovery (2026-12-27)

P035-016c passed the local B and G gates alongside the P035-016/017
regressions on Node `2928659fca833af01de84bd42896fe0640df113b` and Orbidocs
`ee6c4e8608210afeecb7cd501e5afd4792a77436`. The 83 named witnesses covered
150 assertions. See Node commit `d962bb49ef8c483e953b966d41987a06cc150a27` at
`docs/evidence/agora-publication-delivery/2026-12-27-public-cuts-readoption/README.md`.

Explicit confirmation started a fresh observation while preserving known
losses, later uncertainty, spent IDs and the independent proof hold. An
injected SQL abort after replacing the marker required a fresh preview.
This exercises a commit failure without claiming power-loss recovery or
protection against restoration of the whole machine. The 103-witness
composite rehearsal used test keys. P104-013 still gates the portable
exporter, disconnected reader and manual Whisper qualification.

## Portable Admission Receipts (2026-10-27)

Planned continuation for
[P013 long-lived rumors](013-whisper-social-signal-exchange/long-lived-rumors.md#long-lived-rumors-and-historical-authorship).
`relay/received-at` is relay metadata outside the author's signature, so it
cannot by itself show when a record was admitted, or that its nym proof was
valid then. The phase-1 `agora-publication-receipt.local.v1` records an
admitted relay's signed clock fact over exact author bytes. It remains the input
of the independently qualified signal-only v1 profile; it cannot satisfy
portable historical admission. The v2 profile explicitly selects
`witnessed-admission-receipt-v1` and its consumer rejects the old time policy
rather than reinterpreting its signed meaning.

Integration reconciliation (2026-11-04): the parallel P035-019 implementation
has already qualified `agora-admission-receipt.v1`. Preserve that canonical name,
its exact schemas and historical evidence. The earlier suggested rename to
`agora-publication-receipt.v1` is superseded by this integration decision.
These are distinct time-only and admission assertions, not two aliases for
one fact. The local receipt is not exported as a portable admission proof.

`agora-admission-receipt.v1`, signed by the admitting relay, binds:

- `receipt/profile` (`full-record` or `detached-manifest`), and the digest of
  exact signed author bytes; `record/id` appears only in the full profile;
- the digest of the nym certificate or passport used, and its issuer;
- the exact profile and admission-policy digests;
- the admission status snapshot digest and `status/revision`;
- the witness identity, embedded operational-key delegation and its digest;
- `accepted/at` (decision time T_d), `committed/at` (T_c) and `accepted` outcome.

The relay acts as an explicitly admitted time authority for the profiles that
accept its receipts; no verifier infers that authority from a relay label. The
receipt never enters the signed record. It travels beside the byte-identical
envelope: in readback metadata, in custodial redelivery requests and in local
Memarium storage when LLR-003 qualifies that consumer. A verified Matrix PDU or
the existing authenticated homeserver observation proves a time binding only;
neither attests the P015 admission checks required by LLR-002.

The v1 producer signs only a strict live `accepted` result. Historical
re-admission is outside this profile. `accepted-historical` with a source-proof
digest is reserved, unsupported and rejected by the closed v1 contract.

### Witness source adapters for ordinary case anchors (2026-11-12)

Accepted design, pending implementation and independent qualification. P035 owns
this evidence bridge; LLR-002 and LLR-008 consume it. It neither changes a source
profile nor upgrades a certificate. P015-005 remains independent.

One witness family composes source-specific evidence through explicit adapters:

- `witnessed-admission-receipt-v1`: the existing native v2 SQLite contract;
- `v1-relay-receipt-witness-v1`: a full-record bridge for ordinary v1 SQLite;
- `matrix-homeserver-observation-v1`: a full-record Matrix observation witness.

Each adapter has a distinct exact policy digest, independently admitted by the
verifier through P091, and a separate explicit witness-use grant. Neither source
profile admission nor a generic CaseAnchor grant implies either new grant. The
policy digest binds the named adapter, source profile, receipt kind, key window,
commit budget and source-specific parameters. V1 has no witness-window fields:
read them from the independently admitted policy, never from defaults or a guessed
v2 profile. Unknown policy, absent material or missing grant refuses without
trying another adapter. Keep existing v2 policy hashes and historical bytes.

The SQLite bridge requires the original valid phase-1
`agora-publication-receipt.local.v1`. It binds that receipt's exact digest and
copies its accepted time, without a new time observation. Mismatched time or
missing receipt refuses. Only actual SQLite full-record admission is supported;
Matrix and detached material cannot take this route. Certificate-v1 case fields
in a signed signal remain valid input. The bridge does not authorize v2 issuance.

When the original clock is a named proxy, P037's explicit host-local
`signer.sqlite_source_witnesses` binding delegates from that same clock key.
Transport-key ownership does not confer clock authority. Exact caller, profile,
policy, root pin and live session unlock are required; revocation or unlock loss
blocks the operational key too. Agora independently admits this root's source-use
grant. This composition does not change the retained decision or its timestamps.

Source API carriage is explicit: `agora-source-attestation-request.local.v1`
carries only immutable profile and exact policy bytes; the record is selected by
the route. The result is `agora-admission-write-result.local.v2`, with
`agora-admission-readback.v3` for material v3. Old schemas remain frozen and
refuse source material. Authentication, topic ACLs and bounded admission work
still apply; request data cannot enroll the carried policy or supply past clocks.
These local API contracts do not prove ordinary-v1 case registration.

The Matrix adapter preserves trust in the independently admitted homeserver's
clock, but requires stronger material for its portable claim: a full federation
PDU, exact author bytes, event, room, sender, homeserver and contemporaneous server
key/admission material. The receipt binds the PDU and homeserver-admission digests.
A Client-Server timestamp without that material refuses. `accepted/at` is the PDU
publication time; `committed/at` is the durable observation/admission time. Late
observation after certificate expiry remains possible before epoch end when the
certificate was valid at publication with the existing five-second tolerance.
Witness-key validity and the local prepare-to-commit budget do not limit network
age or reinterpret accepted time. Freeze their separate clocks in the adapter
laws before enabling production. A receipt adds auditability and portability, not
an honest-clock guarantee or room-auth-chain verification.

The current runtime's Client-Server observation policy is local, as documented
by P015; it does not already implement this portable path. The planned explicit
federation-format receive/retention path must supply the actual PDU. The
room-v10 verifier belongs to the pure `agora-matrix::pdu` boundary; runtime and
LLR-002 reuse its cryptographic checks rather than implementing another verifier.
The old example path is now a historical locator, not the implementation owner.
Missing/invalid full PDU never falls back to the local timestamp policy.

The new wire contract is
[agora-admission-receipt.v2](../../schemas/agora-admission-receipt.v2.schema.json). The frozen v1 schema,
signature domain, historical bytes and evidence pins remain unchanged. V1 is
read-only historical `witnessed-admission`; version dispatch is explicit and
unknown schema versions refuse as unsupported. One typed decoder and source enum
feed the same verifier, without parallel crypto implementations or fallback.
After the producer switch, all new receipts, including native ones, use v2.

V2 binds `receipt/source` to the exact source named by the independently admitted
policy digest. Its closed values are `witnessed-admission`,
`sqlite-local-receipt-bridge` and `matrix-homeserver-observation`. Use closed
`oneOf` branches with shared fields in `$defs`, without `unevaluatedProperties`.
The SQLite bridge requires `source/receipt-digest`. The Matrix branch requires
PDU digest, event, room, homeserver, homeserver-admission digest and exact server
key-material digest. Native receipts have no additional source fields. Missing
required source fields, cross-branch fields and policy/source mismatch refuse.
The signature domain is `orbiplex.agora-admission-receipt.v2`; neither version's
signature can verify under the other version's domain.

Every v2 branch requires `attested/at`, the witness signing observation. For a
SQLite bridge, `accepted/at` remains the signed publication time and
`committed/at` is the original admission-decision time. The bridge additionally
requires `source/admission-facts-digest`, binding the exact JCS bytes returned by
`retained_contextual_admission`, not reconstructed facts. The material contains
both those bytes and the original local receipt. Record, author, profile,
certificate and status bindings must agree; publication evidence names the local
receipt. Preserve reception and admission times and the signed epoch end.
Require publication no later than reception plus skew, reception no later than
admission, admission before epoch end and admission no later than attestation.

The witness root must be the original local clock authority; its admitted
operational delegation may sign the receipt. Another node cannot attest those
local facts. Produce at most one bridge for `(record, facts digest, policy
digest)`, under a deterministic identity. Retry returns the same receipt without
consuming a nonce, fetching a status or executing admission again.

Time basis is a verifier result, not a self-declared receipt field. A v2
attestation within the policy commit budget after `committed/at` is contemporary;
a larger delay is retroactive. Native issuance must stay within that budget.
For retroactive LLR-002 evaluation the admission-time bound is the interval
`[accepted/at, attested/at]`. Revocation entering that interval leaves admission
unresolved. Certificate validity remains a publication-time check. New Gate B
anchors require contemporary bridge issuance; a separate backfill vector proves
the weaker basis and its unresolved-revocation rule. Frozen v1 has no attestation
field and keeps its historical interpretation.

For the selected federation-format Client-Server receive profile, validate the
outer `event_id` against the derived reference hash before removing that sole
Client-Server decoration. Preserve every other field, including all `unsigned`
observation metadata. The receipt binds this exact canonical observed PDU, not a
reconstructed server database row. Do not strip `unsigned` to meet a size limit.
A stock storage export may have different unsigned metadata; retain both in
acceptance and bind them through event ID, content hash and server signatures,
without claiming byte identity or server authentication of unsigned fields.
The complete observed and exported PDUs have separately measured byte sizes.
The initial verifier profile bounds each full PDU to 64 KiB, the exact server
key-material input to 16 KiB and strict JSON depth to 128. These parsing limits
do not confer server/key adoption; the exact independent admission and its
validity interval remain mandatory.

Full PDU verification precedes the Matrix observation commit. A legacy retained
Client-Server-only observation cannot retroactively become a verified-at-observation
PDU fact. Retain the original local admission/material and explicitly distinguish
any later evidence work; never manufacture a historical verification time.

The v2 canonical schema freezes four closed branches: native full and detached,
SQLite bridge full, and Matrix observation full. It keeps the 4096-byte canonical
receipt ceiling, including the embedded delegation; source proof buffers travel
as separately bounded evidence, not hidden fields in the receipt. Structural
fixtures do not attest valid signatures or admitted policies. Source/digest and
time correspondence remain semantic-verifier obligations.

Source-policy documents use
[`agora-admission-source-policy.v1`](../../schemas/agora-admission-source-policy.v1.schema.json).
Their exact digest is adopted locally, not inferred from the receipt or source
profile. Admission windows reuse the project time owner’s canonical UTC with
nine nanosecond digits, are half-open and cannot
repeat one clock authority or server key ID under conflicting entries. The closed bridge branches bind profile, full-record mode, witness key
window, five-second local commit budget and skew. SQLite additionally pins clock
authorities with half-open admission windows. Matrix pins exact
[`agora-matrix-homeserver-admission.v1`](../../schemas/agora-matrix-homeserver-admission.v1.schema.json)
documents: server, room v10, half-open time window and at most two exact Ed25519
key IDs/public keys. A self-signed key response alone grants no admission. Its signing keys as well
as the PDU signing keys must match the independently pinned key set; the server
window must cover publication and observed admission. Policy
and source kind must agree; native witnessed admission retains its existing
policy-digest definition rather than borrowing a bridge document.

Source proof buffers travel in
[`agora-admission-material.v3`](../../schemas/agora-admission-material.v3.schema.json),
not in frozen v1/v2 material or disguised as status/profile entries. V3 has one
receipt for one identity and up to eight exact JSON source objects: at most
64 KiB each and 256 KiB together, counting every occurrence before deduplication.
The existing 2/4 MiB decoded/wire, 32-signature-work and 32 KiB metadata ceilings
remain. All objects and policy dependencies must be in this set; resolution does
not discover keys or fetch another campaign. Old material versions reject the
new field. This carrier is proof transport, never policy adoption.

The SQLite bridge copies the signed `accepted/at` spelling without
reformatting and binds the exact original local receipt bytes. That publication
clock does not replace the original reception or admission-decision clocks.
A valid late admission can use a status issued after publication; checking that
status at publication would incorrectly reject the recorded decision. Verify the
bound original facts without calling the live admission path with an old clock.
Later witness issuance neither creates another original admission nor requires
the old certificate to remain valid.

The Matrix adapter checks publication eligibility at the PDU time and
collection/admission at the durable observed decision time, including the epoch
end. Missing original admitted facts or status material leaves the anchor
unresolved. Neither adapter substitutes today's wall clock for historical law.
For bridges the witness key authenticates the new durable statement at
`committed/at`, not the possibly much earlier `accepted/at`. Its protected local
preparation-to-commit budget remains five seconds; it never bounds network age.

Freeze schema mirrors and refusal vectors before enabling producers.
Detached-manifest requires P015-005 and stays outside both bridges. Stop new
bridge production separately from verification: retain required policies, keys
and proof at least through the latest affected case horizon. Ending issuance does
not end proof availability. Include cross-domain signature refusals, unknown
versions, historical v1 with forbidden new fields and unchanged historical pins.

Both adapters need positive actual LLR-002 registration and cross-policy refusal
vectors. Include absent/unadmitted policy, absent witness use, wrong source digest,
wrong accepted time, missing material and unsupported detached input. Matrix also
covers wrong event/room, unadmitted or out-of-window server, certificate valid only
at observation, and missing raw PDU. These are new gates; P035-019's historical
completed scope is unchanged. The ordinary-v1 Gate B still requires both SQLite
and Synapse positives and cannot close on either adapter alone.

### Detached Embargo Manifest Binding

Consumer profile (frozen 2026-10-29), qualified by P035-019 independently of
[P013-ADC-001](013-whisper-social-signal-exchange/author-disclosure-conditions.md#author-disclosure-conditions).
For a private Whisper anchor, the counting authority verifies the complete
signal and its separately nym-signed embargo manifest, then signs a receipt
binding only the exact signed author-byte commitment **and** the
manifest digest and verified signing-use profile. The manifest precedes the
signal and never hashes the signal back. No generic Agora signature is checked
against a body with omitted fields.

The profile's verified outcome includes equality of the continuity-key digest,
case status authority and `case/not-after` in the manifest and private signal.
This check allows the same receipt and manifest to establish the original
binding for [P013-LLR-009's portable succession profile](013-whisper-social-signal-exchange/long-lived-rumors.md#portable-case-succession-verification).
Both digests being present is insufficient without this declared, checked
admission outcome. The receipt establishes historical admission; fresh case
authority and the successor certificate remain separate LLR/P015 inputs.

A recipient given only the public manifest and this receipt can verify the
manifest and the authority's private-admission claim. It explicitly trusts the
admitted receipt signer for the hidden publication; it does not independently
verify the hidden body's signature. The receipt profile's closed public fields
must not expose correlation text, source lists, contact routes or unapproved
private facets. Wrong manifest binding or absent profile authorization refuses.
This reuses the portable receipt carrier, not another timestamp service.

### Admission Receipt Implementation Recommendations

Use the pure admission evaluator in `node:whisper-authorship/src/admission.rs`
over explicit bounded `EvidenceBundle` values. Its full and detached verified
tokens have different types and cannot be deserialized. The existing
`nym-core::PublicationTimeVerifier` remains the narrower time projection of a
verified full receipt. A time-only Matrix adapter returns `insufficient-claim`
for historical admission. Share scope, activation, epoch and interval predicates
with live P015 verification, while keeping live and historical compositions
separate. Do not simulate history by calling the live gate with an old clock.

The existing `AdmissionEvidence` in `node:agora-matrix/src/recovery.rs` is a local
policy/evaluation fact. Neither that struct nor a row retained by
`retain_local_admission` is automatically a portable signed time proof. The
adapter must verify an admitted signer, exact byte bindings and the profile's
time claim before producing the port's result. Keep immutable evidence beside
the envelope; projection rebuild does not turn today's evaluation into the
original admission time.

The detached-manifest adapter additionally returns a verified manifest/admission
binding after checking its closed profile. It shares the receipt verifier but
does not synthesize `SignalBinding` for unseen private text. Bounded offline
resolution reports missing evidence explicitly and performs no private-body
fetch. See the [P013 reuse contract](013-whisper-social-signal-exchange.md#implementation-reuse)
and [ADC proof paths](013-whisper-social-signal-exchange/author-disclosure-conditions.md#implementation-recommendations).
P035-019's gate includes these adapter-law and local-fact-is-not-proof cases.

Attached evidence is checked before local exact-digest resolution. It is never
replaced by cache material after a failed check. The SQLite resolver charges its
integrity pass and the following inspection against the same 32-signature
budget, refusing excess work. Complete carriers can be inspected directly;
store enrichment does not enlarge the work allowance. No resolver performs I/O
over the network or admits a witness from carrier data.

### Boundary review addendum (2026-10-29)

The first qualification did not establish authorization parity, bounded payload
retention or atomic publication at receipt issuance. These service and store boundaries passed a new clean-source A–E qualification
at Node `9c914451` / Orbidocs `c9ad549b`: 645 tests, one existing ignored case,
OS-isolated ordinary consumers and 15 mutation refusals. Bundle
`2adcd931dc1fd56ec479c4ad5159b3e698a6307c75bb191d9dcbf400860b433d`
requalified after extraction and fresh retrieval from both admitted stores. See
`node:docs/audits/ACCEPTANCE-P035-019-REVIEW-2026-10-29.md`. The earlier pinned
evidence remains historical and is not rewritten.

All ingest versions share operator authorization. Public disclosure gates apply
to full records; detached admission still checks authorization and its private
manifest contract. A full record becomes visible to queries, indexes and live
subscribers only in the transaction recording `issued`. `committed/at` bounds
payload durability, not public visibility. Interrupted or refused staging is not
publication. A derived index uses the authoritative sequence assigned at publication.

Payload and proof have separate retention horizons:

| Material | Horizon | Expiry |
| --- | --- | --- |
| Full author bytes | Ordinary topic retention | Erase bytes; never reconstruct a pruned payload from an evidence sidecar |
| Detached private author bytes | Signed `case/not-after`, bounded by identifying retention | Erasure fact and commitment tombstone for the profile tombstone interval |
| Receipts and immutable dependencies | Record retention or detached case expiry; longer only under an explicit hold | Release references and collect unreferenced blobs |
| Cursor status history | Epoch end plus collection age and a declared buffer | Collect unpinned blobs; preserve receipt-bound boundary snapshots |

Readback distinguishes retained evidence from a live record. Missing author bytes
produce `unknown: author-bytes-missing`. Long-term payload custody belongs to the
holder, including the separately qualified Memarium consumer. On first observed
revocation, pin the last unrevoked and first revoked snapshots alongside the
admission snapshot. Ordering is relative to the complete admission interval:
`before` uses `accepted/at - skew`; `after` uses `committed/at + skew`.

A conflicting delegation sequence is `WitnessEquivocation`, supported by both
digests, with compromise boundary at the earlier delegation start. Conflicting
receipts are invalid; other receipts follow the compromise and prior-observation
law. This does not mutate operator trust anchors. Different admission times for
one record are `AdmissionConflict`: unknown for that record only, never a blanket
revocation of the witness. Missing chain links remain incomplete knowledge.
Signed conflicting delegations carry an explicit security hold pending operator
resolution; record-only conflict metadata follows its record tombstone. Neither
kind of hold preserves identifying author bytes. At tombstone expiry the owner
rechecks active proof holds and admission attempts before retiring metadata.
Unknown legacy retention inputs refuse migration rather than guessing a horizon.

Admission writes have a separate configured rate class and bounded concurrent
work, refusing overload without a queue. Inspection charges bounded signature
work; material readback performs no cryptography and needs no witness trust.
Operational defaults are limits, not throughput calibration claims. The initial
Admission bucket is 2/minute with burst 2; global in-flight writes default to 4
and are bounded at 64. Zero concurrency disables writes. Window guards return
503 with the owner's `retry/at`. Signature-cost query charging is separate from
ordinary readback; failed inspection charges the bounded maximum.

Foreign-receipt retention and exact-digest store enrichment remain library ports
without service ingress. The complete-carrier offline consumer does not qualify
those unconnected entry points. The draft schemas' added `admission-conflict`
and readback `payload/state` are explicit pre-release corrections, mirrored with
Schema Gate; Matrix publication status keeps its existing meaning.

### Frozen implementation boundary (2026-10-29)

P035-019 and the first P013-LLR-002 consumer passed scoped qualification on
2026-10-29. The first historical consumer is
read-only Agora admission inspection; Memarium LLR-003 and P041 historical ingest
retain independent gates. The new closed receipt binds both `accepted/at` and
`committed/at`, the admission status snapshot digest/revision and the exact P015
profile. Signature follows the durable record commit. Explicit issuance facts
are `pending`, `issued` or `refused`; interrupted work cannot invent commit time.

`witness-key-delegation.v1` is P037's node-signed operational key statement,
not a reinterpretation of participant P032 v1. Its signed interval, role, profile,
sequence and predecessor are checked against an independently admitted local
anchor with explicit `receipt/profiles`. Production keys last at most one hour;
the fixture uses sixty seconds. A commit-budget-plus-skew guard band precedes
sampling the admission decision. Secrets stay volatile and are not recoverable
from the node root. Neither rotation nor a claimed old timestamp defeats complete
host/authority compromise; local prior observations remain separate evidence.

The provider's public fence is outside Agora's domain database. P015 custody
and P037 share the lower `custody-fence` time/revision primitives, not key
storage. A one-use caller-bound preparation binds the owner-sampled decision
time, delegation and profile. Generic signing rejects the witness domain and
prefix even under another domain. Expiry is checked at use, also after sleep;
secret erasure is not an operating-system scheduling or power-loss guarantee.

The verifier checks T_d <= T_c, the profile's commit budget and validity over
the entire interval. Skew is read from that bound profile; it cannot extend
an epoch or a key window. The producer refuses decision times in the final
`commit-budget + skew` seconds, returning `pending` and `retry/at` without an
open transaction. Key K2 never signs a decision from K1's closed window.

Local witness admission is a key/role/profile/window decision, including
`receipt/profiles`; full-record permission does not imply detached permission.
A compromise at C rejects T_d >= C. Earlier claims from a delegation whose
window intersects C remain unknown unless the exact receipt was independently
retained locally before C, accounting for profile skew. Prior observation of
that delegation alone is insufficient. Rotation retains old admitted windows.
First-seen observations are write-path facts; inspection never creates them.

Historical assessment uses `basis: admission-snapshot`. A later ordinary
revocation does not retroactively invalidate admission. Snapshot chronology uses
validated monotonic status history and the interval between a snapshot without
the revocation and one with it; signed issuance is not factual publication.
Retroactive nym compromise remains `not-assessable`.

A bound snapshot already containing the revocation makes historical admission
invalid. A missing bound snapshot is unknown for that receipt. For authenticated
snapshots without an entry at t_a and with it at t_b, ordering is `before` if
t_b <= T_d - skew, `after` if t_a >= T_d + skew, and otherwise `unknown`.
The admission snapshot alone cannot establish `after`. `StatusCursor` enforces
scope, rollback, equivocation and cumulative sets; gaps in revisions are legal.
Current high-water knowledge never substitutes for the original historical basis.

Detached receipts never expose the private content-derived record ID, including
anchors, routes, logs, metrics or traces. They attest checked manifest/key/
authority/lifetime equality and use a distinct verified result type. A recipient
of the detached claim does not independently verify invisible author bytes.

Detached addresses commit to the signature-bearing author bytes, not the
unsigned content address. Case authority is a canonical public principal
(`node`, `participant`, `org` or `council` did:key), never a contact URL.
The profile and certificate both authorize the exact manifest-use tuple.
The manifest precedes the private signal and commits no hash back to it.
P015-005 issuer exchange, LLR-006 Vault custody, ADC condition execution and
LLR-009 succession remain separate runtime gates; the old issuer explicitly
rejects the v2 profile before effects rather than widening decision-v1 in place.

The bounded profile admits three 512 KiB statuses, eight 4 KiB receipts including
delegations, eight 16 KiB certificates, eight 16 KiB profiles, a 64 KiB record,
a 32 KiB manifest and 64 KiB metadata: 1984 KiB total. The 2 MiB decoded and
4 MiB transport ceilings are defensive bounds, with 32 signatures and depth 16.
Missing status material is per-receipt `snapshot-missing`, not packet success or
whole-packet refusal. P035-019 requires separately qualified gates A through E,
including a real producer/readback/OS-isolated consumer and detached privacy.

SQLite stores many receipts under `(record/id, receipt-digest)` and one blob per
dependency digest. Receipt references hold evidence and author bytes against
generic pruning. Each receipt is reported separately; conflicting statements
by one witness are equivocation, not a choice of the earliest time. Local
issuance is an independent append-only `pending | issued | refused(reason)`
projection. A crash with no certain T_c refuses the attempt on restart; retry
deduplicates the record. Commit duration has bounded histogram buckets and a
typed `commit-budget-exceeded` counter, without record identifiers in labels.
Upgrade drops the old table only when empty; nonempty rows remain inactive and
raise a health warning. Matrix `/publication` remains unchanged.

The first consumer exposes authenticated read-only full-record inspection at
`GET /v1/agora/records/{id}/admission`; detached uses
`GET /v1/agora/admissions/detached/{commitment}`. New admission and readback
carriers are versioned; old readers are not sent unknown proof fields. Four
independent tri-state axes report record authenticity, receipt authenticity,
historical admission and current status, with no authority result. Stable
`inputs/digest` excludes `evaluated_at`; the result digest includes evaluation.

The opt-in Agora trust configuration currently uses the existing startup-only
loader (P091 inventory records its legacy ownership). A malformed, duplicate,
unreadable or symlinked source disables this new trust scope; it cannot turn a
partial source set into default authority. This deliberately makes unrelated
configuration corruption an availability failure for new admission. It does
not migrate all Agora configuration to P091 or add a product write API.

Acceptance is owned by `node:tools/acceptance/portable-admission/`: A contracts;
B ordinary producer -> SQLite -> readback -> cold OS-isolated inspection;
C historical revocations; D real detached production/privacy; E durability and
volatile-key lifecycle. The receiver's controlled evaluation clock and no-egress
probe are mandatory. Source and evidence commits are separate.

The clean-source A–E run at Node
`0d44e554b87031719938f371c80637c5f20f865c` and Orbidocs
`d837d8e593520e27e3337f4aa586d9fee54acd81` passed 632 Rust tests, one
pre-existing ignored case, scoped all-target Clippy, ordinary OS-isolated cold
full/detached consumers and twelve qualifier mutations. Extracted replay and
fresh retrieval from both accepted local stores agreed. Neutral bundle identity:
`37a92f568fde09f5217e47c98eca0a7026a821551932f659abbed39adb2681cf`;
reference: `node:docs/evidence/portable-admission/2026-10-29-qualified/README.md`;
review: `node:docs/audits/ACCEPTANCE-P035-019-2026-10-29.md`. Ownership remains
unknown; dependency/hold coverage is incomplete and protected. Two local reads
do not establish independent backup protection. These results close the stated
receipt and first historical-inspection gates; P015-005 issuer exchange,
LLR-003, ADC runtime, P041 historical ingest and release readiness stay separate.

### Durable SQLite intake for dependency deferral

P035-019-DEFER adds a bounded intake to the separately admitted
[P015 two-clock profile](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#two-clock-sqlite-deferred-admission).
Only fully verified exact submissions missing admissible dependency material
can enter the queue. Persist the bytes or their durable hold, the authenticated
receive-time evidence, the submission and dependency bindings, and the nonce
and capacity reservations atomically before reporting custody. Pending supplies
no public admission or source weight. An exact duplicate shares the existing
reservation and outcome. A nonce conflict refuses. Final admission releases the
reservation and commits the exact record, inventory effects and final outcome
together. The versioned evidence binds both clocks and policy identity.

When all dependencies are available at T0, the same writer records the
intake with an empty set of missing targets and assigns its first work
lease in the transaction that confirms T0. The relay can evaluate it
immediately. A retry or restart keeps the original observation. The
owner can recover an expired lease without charging another attempt or
assigning a new T0. This disposition reserves local capacity and remains
private until the receipt, record and inventory effect commit together.

The bound SQLite POST verifies the exact destination and author bytes under
the relay's authenticated ingress grant. The relay obtains its own scoped
status and adopts the exact profile independently of the carrier. Its
configured ingress principal retains one quota across credential rotation.
A `202` response reports durable intake for that submission. A `200`
response reports a committed admission, including exact replay. The response
uses the local v2 write-result envelope. The challenged publication read
supplies the signed outcome and checks the retained receipt and commit.

The takeover observation follows durable storage of the intake. If restart
finds a reservation without that observation, its outcome is unresolved.
Replay preserves this result and the reservation cannot authorize final
admission or establish absence. Expiration releases the material and capacity.
Keep the covered attempt binding for the remaining authorized read window so
pruning cannot turn the reservation into an assertion of no effect.

[Admission receipt v3](../../schemas/agora-admission-receipt.v3.schema.json)
is the full-record SQLite deferral claim. The witness signs JCS canonical JSON
under `orbiplex.agora-admission-receipt.v3` followed by a zero byte, with
`signature` omitted from the preimage. `intake.received/at` is T0. The
`intake.committed/at` observation bounds
durable takeover from above and must precede `intake.deadline`. At final
admission `accepted/at` is the decision clock, `committed/at` is T1 and
`attested/at` is the witness signing observation. Require T0 through
takeover within the delivery and intake commit limits. Require takeover
no later than the final decision. Both the final decision and the witness
use the independently admitted profile and deferred receipt policy. The
host signer requires a separate v3 purpose grant and a one-use preparation
bound to the caller, profile and policy. Receipt inspection also requires
the corresponding witness source grant.

For a live decision, the relay checks its current work lease, target
material, status and admitted authority under the writer. The protected
signer prepares the one-use ticket before that transaction. The writer
binds the decision to the exact ticket time and independently samples its
local clock and budget. It persists the decision before observing the
commit clock. The observation follows durable commit and conservatively
bounds it from above. Only a timely observation authorizes signing with
that ticket. A restart cannot assign a
commit time to a decision whose observation was lost. A late observation
advances the clock fence while leaving the decision withheld.

The private decision and clock observation create no public record or
inventory contribution. Publish the exact record, committed inventory
effect and receipt together after checking the decision and its live
lease, current authority and target material. Retain the original T1 for
receipt and replay. Expiry or a conflicting observation before this
publication leaves the record withheld.

The authorized destination read uses the retained writer binding and the
private intake basis to reconstruct the exact intake digest. It verifies
the author proof and the two signed statuses at their original clocks,
under the relay's locally admitted inspection policy. The signed response
discloses the existing committed scope and evidence digest. A missing
intake basis leaves the publication outcome unresolved.

Finalization and authorized readback both reconstruct the original intake
commitment from the exact submitted envelope, destination binding, profile,
intake status, nonce reservation digest and ordered missing targets. The
receipt must match those bytes even when its signature and both reported
clocks agree. These inputs remain private to the authorized owner path.

For private case verification, the compact intake basis carries the exact
signed SQLite submission and ordered missing targets. The full record,
profile and two signed status snapshots travel in their existing evidence
roles. Together they reconstruct the original commitment without a second
copy of the author envelope and T0 status. If the record opens a case, the
receipt also binds the exact continuity-key digest, status authority and
case deadline. The three fields occur together. The receiver checks the exact
profile and receipt policy under its locally adopted `CaseAnchor` grant.
The signed attestation bounds the decision budget and must precede or equal
the receiver's evaluation time. Independent clock observation remains a
local writer requirement.

Use exactly one private `anchor-source` occurrence in the v2 full-record
case carrier. Carry the exact T0 and final decision statuses in
`anchor-status` roles, using one occurrence when the digests coincide.
Receiver-local knowledge may supplement revocation history under its own
budget. Both historical status inputs must be present in the carrier.
Evaluate revocation completeness over the final decision and T1. T0
establishes eligibility for takeover. Retention of the verified anchor's
metadata tracks the compact source only by digest. The exact compact
basis is available only within the authorized private proof path.
Existing case scope and current authorization checks still apply.

The SQLite relay offers an explicit private material read at
`GET /v2/agora/records/{id}/publication/case-material`. Request a fresh
challenge by posting the exact signed SQLite submission to the same URL
with `/challenge` appended. Both requests require the relay's client
authentication and current topic read access. The relay binds each
challenge to its purpose and consumes it before reading material. The
intent key signs the existing canonical challenge in domain
`orbiplex.agora-publication-case-material-proof.v1` followed by a zero
byte. The challenge and proof headers are the ones used by publication
readback. Ordinary observation and private material proofs cannot be
exchanged between routes.

The producer selects the frozen submission using a verified committed
observation for that relay. Its signed evidence digest fixes the exact
receipt expected from the private read. The producer checks the receipt
signature and its binding to the same relay, record, profile, exact
author bytes and complete case tuple. It rechecks current local and route
authority after validating the bounded response, within the original read
window and the new challenge deadline. This read creates no AD delivery
or retry. The custody owner independently admits the material under its
own inspection grant and lifecycle policy.

The relay releases an `agora-admission-material.v3` bundle under
`Cache-Control: no-store` only for the exact committed submission with a
v3 full-record case receipt. It takes the author bytes, receipt, profile,
certificate and status snapshots from the retained commit. It verifies
the same two-clock claim as in ordinary committed readback before
releasing the compact intake basis. Pending intake, an unrelated intent
for duplicate public bytes, or a record without the required case proof
cannot supply material. Recipients independently verify the carrier and
revocation completeness. The ordinary outcome and general material
routes keep their existing disclosure scopes.

Ordinary SQLite fetch, topic listing and subscription replay expose the
exact author envelope under the local committed admission. They verify the
author and receipt signatures and bind the local receipt to the retained
admission fact. Missing payload or proof withholds the record. A retained,
inconsistent receipt or projection is a read error. Live subscriptions
receive the record only after the commit and its owner fence complete.
Ordinary reads follow topic access policy. They create no destination
proof or admission.

The deferred policy pin is the SHA-256 digest of the JCS object with
`policy` equal to `witnessed-deferred-admission-receipt-v1`,
`profile/digest` equal to the exact adopted profile digest, and
`receipt/profile` equal to `full-record`. The pin is encoded as unpadded
base64url with the `sha256:` prefix. The profile binds both clock
budgets and the witness key window. A relay requires an exact local policy
pin and a deferred source grant at intake, decision and commit.

The receipt binds the exact author bytes, including the author proof. The
intake evidence digest binds the durable intake for those same bytes. It
does not disclose the submitter binding, private attempt keys, quotas or
the relay's dependency index. The nested status fields identify the
verified intake snapshot. The top-level status fields identify the
snapshot used at the final decision and commit. Consumers verify both
roles explicitly. The established v1 and v2 readers retain their original
clock and source semantics.

Apply record and byte limits before durable takeover, globally, per verified
source and scope, and per authenticated submitter. Apply the same quota laws
at first use in the Matrix receiver, with the authenticated sender binding
owned by the receive adapter. Bound unauthenticated ingress separately.
Privacy-preserving routing must not require disclosure of the participant
behind a nym. A fresh key, connection or room cannot renew an exhausted
submitter budget. Refusals identify the class without exposing other
principals' utilization. Release reservations on settlement or expiration.
Restart preserves occupancy, expiry and deduplication.

The relay wakes the pending decision when a dependency commits, with bounded
clock retries and restart reconciliation. A parked request keeps its
dependencies until settlement or epoch end. The SQLite owner's S020 launch
leases bounded work and acquires fresh collection status through the host
before it opens a witness ticket. The ordinary retention sweep handles expiry
even after the scheduled job is withdrawn. Persist the Matrix checkpoint
together with handling of the original event, so discovery of the target on
an older page can proceed after durable takeover. A checkpoint cannot discard
an unresolved event without a durable disposition. Distinct scopes and rooms
get bounded, independent opportunities to make progress. Readback observes
the saved decision, while the relay owns dependency reevaluation. A live,
fenced SQLite takeover yields a signed `waiting-for-evidence` observation
only under its exact challenged submission binding. Observation cannot
repair an unconfirmed takeover. The operator's v2 readback can return
`observe/state: observed` for this live reply. The author rechecks the
binding and retains final observations in the SQLite journal. A delayed
waiting observation preserves any already retained final decision.
An exact POST replay can recover an admitted result after the delivery
cutoff and before the signed read horizon. This lookup creates no admission
or coverage fact. A new attempt still requires an open delivery window.

### Detached projection for a committed v6 source

P035-019-DETACHED-V6 defines a separate, signed projection of verified
full-record admission for a public single-audience proof. Its source is
either a committed SQLite two-clock admission or a committed, authenticated
Matrix homeserver observation. Each adapter has an independently adopted
projection policy digest and a distinct witness-use grant. Production also
requires the original admission policy, the retained exact source proof
and explicit author consent for this proof use. The full-record receipt and
the author's public signal retain their existing formats.

The projection policy pin is the SHA-256 digest of the JCS object with
`policy` equal to `adopted-detached-projection-v1`, `profile/digest` equal
to the exact adopted profile digest, `receipt/profile` equal to
`detached-manifest` and `receipt/source` equal to the selected source
class. The pin uses unpadded base64url with the `sha256:` prefix. The
profile pins the witness key window and clock skew. The witness grant
requires `receipt/uses: detached-projection` and the corresponding
`receipt/source-uses` entry `sqlite-detached-projection` or
`matrix-detached-projection`.

The named relay verifies the retained commit and its private evidence. It
verifies `whisper-embargo-manifest.v1` under the exact source certificate
and adopted auxiliary tuple at the source's certificate-validity clock.
It checks equality of the signed original commitment, nym, profile,
certificate, context, epoch, continuity key, case authority and case
horizon. The source must have been admitted as `publish`. The manifest is
supplied privately through a distinct challenged read, bound to the exact
committed submission or Matrix event and the manifest digest. The read
requires current route and topic authorization and the frozen intent key.
The Matrix event carries the existing intent binding, with the manifest
transferred only to the authorized witness.

Use two bounded POST exchanges on the approved route. The
`agora-publication-projection-open.v1` request carries the existing
signed SQLite or room submission and the manifest digest. It carries no
manifest bytes. The relay binds its own identity, the relay-bound
submission digest, the manifest digest and a fresh single-use nonce in
`agora-publication-projection-challenge.v1`. Reuse the short challenge
lifetime and signed read horizon. The author's proof signs the challenge
under domain `orbiplex.agora-publication-projection-proof.v1` followed
by a zero byte and the challenge's JCS bytes. Only the second request,
`agora-publication-projection-request.v1`, carries the exact manifest
as unpadded base64url in its private body under that proof. It uses the
existing nonce and proof transport headers. The relay checks current authority and consumes the exact
challenge before processing the manifest. Digest mismatch, read-purpose
substitution and cross-relay replay refuse. SQLite keeps its own submission
binding. Matrix resolves the locally committed event from the exact room
submission and checks that event's own carrier and observed PDU.

The closed `agora-detached-admission.v1` statement binds the source class,
exact adopted profile and projection policy digests, the signature-bearing
author-bytes commitment, exact manifest digest, and the original clocks
needed to order a public release. Use the existing `author/bytes-digest`,
`manifest/digest`, `accepted/at` and `committed/at` meanings for those
claims. SQLite preserves the accepted decision and its committed
observation T1. Matrix preserves the authenticated PDU publication time
and the relay's committed observation. The Matrix writer checks its clock
during final admission and persists that instant in the same transaction
as the exact PDU observation and event decision. Replay keeps the original
clock. A retained observation without a writer clock cannot produce a
projection. The source policy still owns the relation between the two
times. Require both to precede or equal the projection's `attested/at`.
The admitted relay and its delegated witness use the
projection signing time for key validity and domain
`orbiplex.agora-detached-admission.v1` followed by a zero byte for the
canonical signature. This signing window is independent of the original
admission witness's window and requires the same relay identity.
The verifier trusts the adopted relay to have checked the omitted source
proof. That trust supplies a detached audience proof for ADC. Independent
case registration still uses the full private evidence above.

The projection carries no record ID, private receipt or status digest,
certificate bytes, source reference, submitter identity, intake basis, PDU,
room or dependency index. The signature-bearing commitment has the same
correlation boundary as the existing detached profile. Manifest fields and
the published time remain visible. Projection signing creates no admission,
inventory, nonce or transport effect. A fence release follows durable
storage of the private source proof identity and exact signed result. Exact
retry uses the saved result. A new proof cannot repair a missing commit,
advance its time, extend its retained life or reuse a revoked grant. One
projection per source, manifest and approved policy is charged to finite
owner limits. Retain the verification material through any explicit live
proof hold and compact it under the owner's retention policy.

Qualification uses both source adapters, a fresh recipient with no network,
independent trust, and refusals for pending or unavailable source evidence,
wrong manifest, witness grant, role, time or policy, plus replay after
restart and concurrent projection. Privacy scanning includes outputs,
logs, traces, AD, and full Matrix carrier events. The qualified P035-019
profiles keep their original evidence and closure.

### Admission Receipt Tracker

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P035-019 | Portable admission receipts | done | P015 publication-time evidence contract | Historical native v1 scope is complete; the current v2 contract/producer switch and source adapters are tracked separately by P035-019a/019b. `agora-admission-receipt.v1` schema and relay signing at admission; carriage beside the envelope in readback and redelivery; verification against admitted time authorities; negative fixtures for altered bytes, unknown authorities and skew. The independent phase-1 SQLite clock receipt remains `agora-publication-receipt.local.v1`; this portable admission contract binds additional v2 evidence and never silently reinterprets the v1 time policy. The detached-manifest profile binds the verified signal and manifest without a hash cycle and attests checked equality of their case key, authority and lifetime; positive offline and wrong-manifest/scope/case-binding refusal vectors qualify that profile. Implement the shared publication-evidence port and adapter-law fixtures described above; local unsigned admission metadata cannot satisfy it. |
| P035-019a | Ordinary-v1 SQLite receipt witness bridge | done | P035-019; P091; P013-LLR-002 | The closed receipt v2/source domain and independently admitted bridge now qualify on actual ordinary-v1 full-record SQLite anchors through LLR-002 and case registration. Original local receipt and exact retained decision facts stay bound, with distinct publication/commit/attestation clocks, one protected signer/journal/CAS and identical retry/reopen. Wrong policy/source/time/grant and detached/Matrix inputs refuse without fallback. Material outlives production through the affected case horizon. Current independent evidence: `node:docs/evidence/private-case-continuity/2026-11-15-independent-gate-b/README.md`; the original 2026-11-14 receipt subset remains historical. |
| P035-019b | Matrix full-PDU observation witness | done | P035-019; P091; P013-LLR-002 | Actual ordinary-v1 stock Synapse full-record admission, source-bound receipt v2, portable LLR-002 and case registration qualify. The shared room-v10 verifier, original full-PDU/key/admission capture, atomic checkpoint/deferred material and protected issuance CAS are reused. Source and export buffers remain exact and separately verified; only unsigned metadata differs. Exact author bytes, restart/replay and separate Node/homeserver checks pass. Wrong digest/event/room/server/time/grant/certificate and timestamp-only material refuse without fallback. Independent LLR-012 adds the otherwise-valid missing-receipt refusal and same-anchor/new-ID positive control plus closure/cold negatives on both backends; receipt production itself remains the P035-owned claim. Single homeserver, no federation or detached ordinary claim. Current independent evidence: `node:docs/evidence/private-case-continuity/2026-11-15-independent-gate-b/README.md`; the original 2026-11-14 receipt subset remains historical. |
| P035-019-DEFER | Durable SQLite intake and two-clock admission | done | P035-019; [P015 two-clock profile](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#two-clock-sqlite-deferred-admission) | Qualify timely durable takeover, restart, exact replay, finalization after proof expiry, revocation between clocks, epoch end, and quota recovery. Use separately admitted versioned evidence. The qualified P035-019 scope stays done. The two-clock contract qualified on two named SQLite relays with 30 component tests. `node:docs/evidence/whisper-publication-revisions/2026-12-03-deferred-sqlite/README.md`. |
| P035-019-DETACHED-V6 | Detached projection of committed v6 admission | done | P035-019; P035-019b; P035-019-DEFER; P015-005-ADC-V6 | [Detached projection](#detached-projection-for-a-committed-v6-source). Verify exact manifest and source commit, separate projection grants, exact replay and a cold recipient on both backends. Refuse missing authorization or retained source evidence. Check the public field allowlist and egress canaries. Qualified for the committed full-record source on SQLite and one Synapse homeserver. Both approved replicas reproduced the same offline outcome. `node:docs/evidence/whisper-publication-revisions/2026-12-04-adc-v6/README.md`. |

## Follow-Up

If adopted, the next artifacts should be:

1. one schema file for `agora-record.v1`,
2. one schema file for `plain-comment.v1` as the first general-purpose
   base kind,
3. one schema file registering `resource-opinion.v1` as an Agora
   `record/kind = "opinion"`,
4. one implementation note describing the Matrix mapping and the Dendrite
   or Conduit deployment footprint,
5. one separate proposal for private (encrypted) Agora topics,
6. one separate proposal for Memarium, describing how curation attaches to
   Agora records and Node-local stores,
7. proposal 040 (custodial redelivery and tombstones) defines the readback
   tombstone vocabulary (`410 Gone` with `retention_expired`,
   `removed_by_policy`, `storage_lost`, `superseded`), operator sovereignty
   over re-acceptance, custodian negotiation via `capability-passport.v1`,
   and the author-scoped sondage endpoints (count, listing, digest) gated
   by `agora-author-proof.v1`. Agora implementations SHOULD implement the
   tombstone surface as soon as the relay serves more than one node; pure
   local-only MVP relays MAY keep `404` as the sole absence signal,
8. proposal 041 (Agora ingest attestation and tiered access) defines the
   `author/attestation_ref` optional signed envelope field, the
   `agora-attestation-proof.v1` short-lived proof token, the ingest mode
   matrix (`open`, `allowlist`, `passport`, `passport_scoped`, `layered`),
   a predicate grammar for tiered gates, and a stable refusal reason-code
   vocabulary symmetric with proposal 040's tombstone matrix. The
   verification primitive is placed as a reusable `attestation-gate`
   alongside signer and sealer in the daemon's trust-boundary zone and
   is consumable by every component that needs to ask "is this author
   attested under a passport I currently accept", not only Agora.

### Historical qualifier lookup repair — 2026-10-24

Node's global retention checker again validates the unchanged Story-008 replica
adoption after current tool headers changed. Historical qualifier pins are read
from regular Git blobs at the adoption proof's exact source commit, bounded and
hashed without executing archived code or automatically fetching missing history.
Current policy, reference and inventory bindings remain enforced. Fresh retrieval
still requires its exact current executable; this repair renews neither runtime
evidence nor storage custody. Header maintenance refuses changes to qualifiers
named in public evidence/release JSON pin metadata. See
[the Node review](https://github.com/diapod/node/blob/master/docs/audits/REVIEW-P076-036-RETENTION-2026-10-24.md).

## Portable custody and historical-ingest continuation (2026-10-30)

Accepted design for LLR-003/P041-001, not additional completion evidence for
P035-019. Existing receipt signatures and v1 material semantics remain unchanged.
`agora-admission-material.v2` uses one certificate (detached: none), one profile,
three status snapshots, eight receipts and at most two epoch closures; the second
closure is allowed only as conflict evidence. Every receipt binds the same
certificate/profile identities; mixed identities refuse the whole v2 carrier.
Missing material remains distinguishable from invalid supplied material.

| Component | V2 maximum |
|---|---:|
| Status snapshots | 3 x 512 KiB |
| Receipts including delegations | 8 x 4 KiB |
| Certificate | 1 x 16 KiB |
| Profile | 1 x 16 KiB |
| Exact author bytes | 64 KiB |
| Manifest | 32 KiB |
| Epoch closures | 2 x 4 KiB |
| Other metadata | 32 KiB |
| Sum | 1736 KiB |

Version-indexed limit data drives a shared validator; v1 keeps its 1984 KiB
component maximum and 64 KiB metadata allowance. Both retain 2 MiB decoded,
4 MiB wire, depth 16 and 32 signature operations across resolution and evaluation.
Do not independently reset signature budgets between phases. Compile-time sum
assertions and max/max-plus-one vectors are per version. Witness delegation is
one step; presenter passport-chain work is a separate authorization budget.

A versioned inspection adds `none-observed`; old inspection projects it to
`unknown`. V1 material remains readable through the v2 consumer, but without
closure its absence of revocation cannot establish post-epoch ingest eligibility.
Export exact bundle bytes plus thin metadata or referenced binary frames; never
base64 an already base64-bearing bundle again. Refuse undersized carriers before
sending. No truncation, silent stripping or implicit proof URL fetch.

Gates are independent: A issuer/contracts; B real offline custody consumer;
C real historical-ingest owner plus HTTP parity; D key destruction/retention;
E detached privacy; F carrier budgets and live/history projections. OS-denied
network plus adapter counters are required, with the actual mechanism and its
negative probe recorded (including deprecated sandbox-exec when used). V2
certificate generation remains synthetic pending P015-005, even when status and
closure producers are real. Preserve independent source pins and gate outcomes.

### Reviewed Harvester v3 publication continuation (2026-11-05)

The Sensorium Web milestone adds protected host preview/sign v2 and fresh
producer custody checks immediately before first local v3 publication. SQLite
rechecks its document deadline inside the owner transaction; Matrix checks the
exact retained review and holds before staging and again before sending, then
rechecks the original deadline. Existing retry, unknown outcome and historical
read rules remain effective. No prepared custody token crosses the channel.

Receivers implement all current author classes for v3 independently of the
milestone producer restriction to derived-local. The public-gossip projection
uses the P013 `whisper-origin-lineage.v1` preservation law and versioned v2
content, retaining legacy absence separately from declared unknown. This adds no
origin input to source thresholds. Full fixture A/B on SQLite and the unmodified
pinned Synapse profile, including the aligned window end, remains a separate
qualification gate. Production adoption and federation readiness are not implied.


## Opt-in linked-cache retirement profile (2026-11-13)

Status: accepted profile boundary; implementation and actual execution remain
separate gates. The existing ordinary retirement profile keeps its link refusal.

A new, explicitly versioned cache-only profile may admit an exact complete graph
of owned directories, regular files, internal hardlink groups and relative
internal symlinks. It must prove that every hardlink name is contained, validate
symbolic targets against the inventory graph without following filesystem links,
and bind names, modes, owner, sizes, content hashes and topology to the exact plan.
Unknown membership, external links, changed topology, extra/special files and
unavailable custody refuse. A private root is the access boundary; admitting
package descendant modes must not relax root isolation or the v1 contract.

The profile must retain permanent single-use identities, exact actor signatures,
no-follow descriptor effects, explicit expiry/authority checks and independent
post-action verification. It cannot turn a partial result into success or replay
a consumed plan. An interrupted isolated remainder needs fresh reconciliation.
Logical evidence withdrawal still requires distinct owner/reviewer identities
and distinct admitted keys. An explicitly appointed AI reviewer must be labelled
as such; its signature is not independent human review. Actor labels alone confer
no authority and an operator must adopt the concrete key binding.
A delegated AI actor may be restricted to only the reviewer role, the exact
retirement profile and a bounded set of artifact identifiers. Its assertion and
every new plan must preserve those restrictions; delegation adds no owner or
executor privilege. Historical known-profile records preserve their exact prior
implementation binding; current admission still requires the current qualified
binding. Reading a prior fact never renews its signature or admission.

The P094 owner accepts loss of the exact old cache only after this qualification
and separate final authorization. Preserve its original reports, receipts and
byte/link inventories. This does not authorize model-source removal, alter earlier
qualifications, change generic retirement budgets or assert an independent backup.

| Follow-up | Status | Boundary |
|---|---|---|
| `evidence-linked-cache-retirement` | partial | Node fixture-qualifies the contained-graph profile and constrained reviewer. One adopted namespace completed exact R8/ROLE cache effects. The 2026-11-14 read-only closeout verifies those completed facts across an exact dual-signed 21-root append review; original receipts, journal and producer authority remain unchanged. A final post-campaign read at clean Node `5d89b2b3d` uses identical code and fresh exact terminal-state reviews. Other stores/hosts and broader qualification remain separate gates. |

Node execution plan: `node:docs/development/P094-MODEL-RETIREMENT-PLAN.md`.

Scoped Node implementation and qualification: `node:docs/audits/P094-LINKED-CACHE-RETIREMENT-2026-11-13.md`. This is not a renewal of historical transport/model qualifications or permission to delete original caches.


## Completed retirement readback after control appends (2026-11-14)

**Status:** accepted additive read-only boundary. Exact effect authorization,
permanent consumption and historical execution-time verification stay unchanged.

A later complete, signed, consumed operation may explain a new immutable control
record absent from an earlier operation's scope listing. The reader must name a
bounded explicit witness set in the same current adopted namespace, validate its
original plan/catalog/source, signatures, begin and consumption bindings, and
check the current exact record bytes and private regular-file custody. Only new
top-level control records outside witness target scopes are eligible. An arbitrary
listing, age, prefix or operator assertion is insufficient. Every original and
witness snapshot still receives current post-action and replacement checks;
unknown additions, removals, type/identity drift or changed controls refuse.

A reviewed read-only reader may have its own explicit tool manifest/digest while
retaining the producer's original authority binding and current namespace head.
This separation does not adopt new executor tools, renew approvals, rewrite
receipts or allow another effect. Mutation admission keeps its current tooling
and exact authorization requirements. The scoped Node implementation does not
broaden verification to superseded authority chains or changed policy/generator
bytes. Aggregate read bounds and the original time limits remain enforced.

The additive verification result has a new local version. If a record inclusion
is authenticated but another scope has drifted, a structured nonzero refusal may
report that inclusion separately; it must not label the entire verification as
successful. Diagnostics and source-pinned regression evidence belong in Node,
not in a second proposal campaign log.

Alternatives rejected: ignoring record-scope listings, approving name prefixes,
resetting historical snapshots or readopting executor authority merely to read a
receipt. They either hide unknown changes or mix observation and mutation trust.
This decision preserves accountable custody and auditability while making one
later authenticated fact distinguishable from unexplained drift.

Node procedure: `node:docs/operations/EVIDENCE-RETIREMENT-READBACK.md`.
Scoped outcome and remaining drift: `node:docs/audits/P094-VERIFY-CONTROL-APPEND-2026-11-14.md`.
No broader P035/P094 or release qualification follows.


## Exact reviewed post-completion directory appends (2026-11-14)

**Status:** accepted read-only scope-reconciliation boundary. Original effect
admission, producer authority, namespace consumption and historical facts stay
unchanged. This extends the completed-fact readback boundary above; it is not a
new evidence-retirement profile or a relaxation of execution checks.

A changed coordination-scope listing requires investigation. An exact bounded
post-completion directory set may be explained only by a separate short-lived
review signed by the original plans' same distinct owner/reviewer actors and
adopted keys. Original role, profile and artifact restrictions still apply. The
review binds every referenced completed plan, receipt/source/authority identity,
namespace, full no-follow byte inventory, private root/member custody and producer
provenance. The directories must be absent from all referenced baselines. A hash
inventory alone or an operator's free-text assertion is not an independence proof;
producer provenance and the bounded impact review remain accountable assertions.

Scopes containing original target/unselected entries, supporting records,
quarantine destinations or qualified replacements cannot use this extension.
Every original post-action check remains mandatory. Unknown additions, removed or
changed old members, substituted roots, links, special files, altered byte/custody
inventories and unavailable controls refuse. The exact review is recomputed from
current observations and checked through completion within its finite validity.
General dependency/hold incompleteness of unrelated material is not cleared; no
right to retire that material follows from a readback result.

The signature domain and result contracts are separate from file-effect decisions
and prior control-file witnesses. No readback signature or reader-tool pin may
admit a mutation, renew an original decision or replace producer adoption. A fresh
observation does not rewrite an old snapshot. Default strict readback remains
available, and a future unexplained change must still refuse.

Alternatives rejected: ignoring the coordination scope, deleting/moving new
material, replacing historical catalogs, or accepting all directories by prefix.
Node owns exact local limits, procedures and source-bound campaign evidence:
`node:docs/operations/EVIDENCE-RETIREMENT-READBACK.md` and
`node:docs/audits/P094-VERIFY-DIRECTORY-APPENDS-2026-11-14.md`.
No broader P035/P094 or release qualification is asserted.
