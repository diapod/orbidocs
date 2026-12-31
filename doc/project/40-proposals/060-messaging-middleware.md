# Proposal 060: Messaging Middleware and Personal Message Delivery

Based on:

- `doc/project/30-stories/story-010-message-to-a-friend.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel.md`
- `doc/project/40-proposals/047-classification-label-propagation.md`
- `doc/project/40-proposals/057-user-and-operator-notifications.md`
- `doc/project/40-proposals/058-contact-catalog.md`
- `doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`
- `doc/project/60-solutions/002-memarium/002-memarium.md`
- `doc/project/60-solutions/006-capability-binding/006-capability-binding.md`
- `doc/project/60-solutions/014-key-delegation-passports/014-key-delegation-passports.md`
- `doc/project/60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md`
- `doc/project/60-solutions/019-middleware/019-middleware.md`
- `doc/project/60-solutions/023-artifact-delivery/023-artifact-delivery.md`
- `doc/project/60-solutions/025-contact-catalog/025-contact-catalog.md`
- `doc/schemas/capability-passport.v1.schema.json`
- `doc/schemas/contact-request.v1.schema.json`

## Status

Draft

## Date

2026-05-17

## Executive Summary

Story-010 (Message to a Friend) walks through the end-to-end UX of sending a
private Orbiplex message by typing an external contact handle. Most of the
plumbing needed for that flow is already specified and partially landed:
Contact Catalog (Solution 025) handles discovery, admission, and contact
requests; Artifact Delivery (Solution 023) handles transport; Capability
Binding handles passport authority; INAC handles private/direct transport;
P057 handles notifications.

What is still missing is the **messaging middleware** — the
application-level domain module that owns:

- composing messages,
- the local outbound message queue with its state machine,
- inbound message storage stratified across Maildir bodies, a
  middleware-owned SQLite operational index, and bounded Memarium
  semantic / audit facts,
- the `messaging-receive@v1` passport profile freeze and the
  `message-envelope.v1` artifact contract,
- the inbound acceptor that performs the three messaging-specific scope
  checks plus the `contacts`-class policy gate before persisting any
  message body,
- the `contacts` relationship class model with default policy
  "may send messages to me",
- the mailbox view, inbox projection, and the "open in mailbox view"
  notification target,
- the bridge to participant-owned vault recovery for `contacts`
  membership and issued passports.

This proposal freezes those contracts, names the component, and stratifies
its responsibilities against the daemon and the existing supervised
middleware host. It deliberately reuses every piece of existing
infrastructure rather than reinventing transport, admission, or passport
verification.

The single biggest decision is that **messaging middleware is the
authoritative acceptor for `message-envelope.v1` registered through one
of the existing `artifact_delivery_acceptors.*` surfaces**, not a parallel
transport plane. AD does generic admission (signature, expiry, revocation,
TLS evidence, size, rate); the messaging acceptor does the three
messaging-specific scope checks and the `contacts`-class policy gate
before invoking persistence.

The first implementation slice should be deliberately narrow: one-to-one
text messages, `private-direct` delivery, Contact Catalog lookup by route
candidate, inline or `artifact-store:` body payloads, one local node UI
mailbox, and replayable read/unread flag state. That slice is already enough
to exercise the real seams without asking the messaging module to become
its own transport, identity system, contact catalog, or long-term archive.

## Context and Problem Statement

Orbiplex today has every primitive needed to deliver a private message
between two nodes, but no application-level domain module that ties them
together into a user-facing inbox + outbox experience:

- Artifact Delivery moves any signed artifact between authenticated peers
  with single-owner inbound admission and the existing privacy invariant
  (`privacy = private-direct` → `inac-direct`).
- INAC carries inline-passport-gated peer pushes over WSS.
- Capability Binding verifies passport signatures, expiry, revocation
  freshness, and audits authorization decisions.
- Key Delegation Passports supports proxy-signed artifacts with inline
  `DelegationProof`.
- Contact Catalog (Solution 025) admits contact claims, exposes
  invitation-only lookup, registers the `contact.request` acceptor,
  creates `contact-request.received` notifications with accept / reject
  actions, and issues `messaging-receive@v1` capability passports on
  acceptance.
- The Capability Registry already has `messaging-receive` as an
  application-consent capability id (`app/messaging-receive`).
- Solution 019 Middleware provides the supervised-HTTP / in-process /
  JSON-e-Flow extension-host plane.
- Memarium exposes a host capability surface for semantic facts with
  policy and classification.
- `core/messaging` is the protocol-native peer-session baseline; it is not
  an application middleware.

What no document yet specifies is *how* a node-attached domain module
turns those primitives into a personal mailbox: which acceptor it
registers, what schema it consumes, how its outbound queue interacts with
passport issuance, where message bodies live, how operational state is
kept separate from semantic facts, and what consent class governs
sender-side acceptance.

Story-010 §11 already sketched the stratified storage model (Maildir +
middleware-owned SQLite + bounded Memarium facts) and the
`contacts`-class membership idea. This proposal lifts those story-level
sketches into a proposal-level contract and freezes the artifact +
passport profile required to implement them.

## Goals

- Define the messaging middleware as a node-attached domain module with
  one named role and explicit responsibilities.
- Freeze the `message-envelope.v1` artifact schema.
- Freeze the `messaging-receive@v1` passport profile, including its
  `scope.*` field shapes.
- Define the local outbound message queue state machine.
- Define the inbound acceptor contract and enumerate the three
  messaging-specific scope checks + `contacts`-class policy gate.
- Define the storage stratification across Layer 1 (Maildir),
  Layer 2 (middleware-owned SQLite operational index), and
  Layer 3 (bounded Memarium semantic / audit facts).
- Define the `contacts` relationship class as a local set with default
  policy "may send messages to me" and a bi-directional projection
  against issued `messaging-receive@v1` passports.
- Specify the recovery story for `contacts` membership and issued
  passports against `pseudonym-vault.v1` (P059).
- Specify the `key-delegation.v1` grant label for delegated messaging
  signing, so Daniel's nym rotation does not break Marcin's acceptance.
- Stratify the role into a small daemon-side host/authority layer and a
  separate messaging service, following the precedent set by Contact
  Catalog (P058 §11 Catalog Provider Role and the daemon-vs-service split
  documented for Solution 025).

## Non-Goals

- This proposal does not specify a compose UI design beyond saying that
  compose is a Node UI surface that calls into the messaging service.
- This proposal does not bridge to standard email or to any external IM
  network. Messaging is Orbiplex-only.
- This proposal does not define a search query language. Layer 2 may
  expose FTS5 over message bodies, but the query surface is implementation
  detail.
- This proposal defines hard-MVP read/unread sync as replayable
  `messaging.flag.v1` Layer 3 facts. It does not define a live
  multi-device push bus for mailbox UI state.
- This proposal does not own the contact-request flow. That flow lives in
  Solution 025 Contact Request Admission; the messaging middleware
  consumes the resulting `messaging-receive@v1` passports.
- This proposal does not own the local contact store. That store is
  owned by the daemon under Solution 025 Local Contact Store; the
  messaging middleware reads / writes through host capability calls.
- This proposal does not own attestation acquisition for `phone-control`
  / `email-control`. That is a separate proposal slot (see story-010
  Cross-Cutting block).
- This proposal does not define end-to-end message-body encryption. It may
  be added as a later body profile without changing the transport,
  consent, or storage boundaries frozen here.

## Proposed Model

### 1. Component Boundary

The messaging middleware is a node-attached domain module with two
co-located but distinct subsystems, mirroring the Contact Catalog split:

- **Node daemon** owns the small host / authority layer:
  - supervisor lifecycle for the messaging service binary;
  - in-process or supervised-channel routing of the `message-envelope.v1`
    Artifact Delivery acceptor to the messaging service;
  - host capability bridge for `capability.passport.lookup`,
    `capability.passport.issue`, `memarium.write`, `notification.create`,
    `local-contacts.*`, and `local-recipient-mailbox.resolve`;
  - policy evaluation for which supervised service may call each host
    capability, using the existing Capability Binding and middleware
    caller-binding machinery;
  - the `/admin/messaging` operator UI surface;
  - the `/v1/messaging/status` proxy reading service state.

- **Messaging service** (Rust supervised `channel_json` middleware with a separate
  product HTTP API, recommended) owns
  the domain:
  - Layer 1 Maildir body store under
    `<node-data-dir>/storage/messaging/maildir/...`;
  - Layer 2 middleware-owned SQLite operational index at
    `<node-data-dir>/storage/messaging/index.sqlite`, with rows for
    mailbox id, message id, from, to, date, subject, threading id,
    flags, size, Maildir path, plus optional FTS5;
  - the inbound acceptor that runs the three messaging-specific scope
    checks plus the `contacts`-class policy gate and local recipient
    mailbox resolution;
  - the outbound message queue with its state machine, queue scanner,
    and passport attachment;
  - the inbox projection feeding the mailbox view;
  - construction of AD delivery envelopes using either
    `selector/kind = "contact-lookup"` (preferred) or a normal
    `routing-subject` / `node` selector after a middleware-side direct
    lookup;
  - writing the bounded Layer 3 messaging-fact stream through the
    Memarium host capability;
  - calling `notification.create` for arrival notifications with a
    `mailbox/open` action target.

Compose UI is a Node UI surface that calls into the messaging service.
The middleware does not embed its own browser stack.

The host boundary is intentionally thin. The daemon does not parse message
threads, flags, mailbox search, or contact relationship semantics beyond
the authority decisions it already owns. Conversely, the messaging service
does not fetch peer endpoints, verify TLS evidence, maintain revocation
freshness, or issue arbitrary passports on its own. It asks the host for
those things through explicit capabilities.

### 2. Stratified Storage

Inbound and outbound message state is stratified across three layers,
each holding a different class of data with its own write rate and
lifecycle. The layering was sketched in story-010 §11; this proposal
freezes it.

```text
incoming message envelope
  -> Maildir body file                          (Layer 1: immutable per-message bytes)
  -> messaging-service SQLite operational index (Layer 2: rebuildable hot state)
  -> Memarium messaging facts                   (Layer 3: bounded semantic / audit facts)
  -> inbox projection                           (read model fed by Layers 1+2)
```

**Layer 1 — Maildir bodies.** Immutable for the life of the message.
Owned by the messaging service. Outbound local bodies are native Orbiplex
EML profile v1 files under `maildir/outbox/body/`, carrying only bounded
RFC 5322 facade headers plus `X-Orbiplex-*` reconstruction fields; the
body digest still covers the bytes after the first empty line, not the full
container. Inbound accepted envelopes stay byte-identical signed
`message-envelope.v1` JSON; any EML Maildir view is a disposable sidecar
projection under `projections/maildir-eml/`, never the canonical artifact.
Layer 1 is not part of Memarium custody by default; the file system is the
right primitive for opaque per-message blobs.

**Layer 2 — Messaging-service-owned SQLite operational index.** Hot
operational state: per-message rows, `mailbox/id`, optional FTS5,
thread joins, read / unread, snooze, starring. Fully rebuildable from
Layer 1 bodies plus the Layer 3 fact stream. The service is allowed to
vacuum, shard, or fully rebuild Layer 2 without coordinating with any
other module.

**Layer 3 — Memarium messaging facts.** Bounded by user and policy
decisions, not by message traffic. Contact relationship membership is
owned by Proposal 065 / Solution 032 and is emitted as
`relationship-membership-fact.v1`, not as a messaging-owned fact. The
messaging-owned fact kinds are:

- `messaging.passport-issued.v1` and `messaging.passport-revoked.v1` —
  joined with the existing revocation feed;
- `messaging.classification-decided.v1` — per-conversation or
  per-message classification (`classification.v1` already lives in
  Memarium);
- `messaging.retention-decided.v1` — deletion reason, archival export
  pointer;
- `messaging.crisis-marked.v1` — explicit crisis-space mark the user
  applies to a thread or message.

Layer 3 uses separate fact schemas for these domain events. MVP MUST NOT
introduce a catch-all `messaging.fact.v1` wire artifact with a generic
`fact/kind` switch.

Per-message header rows and `read / unread` flags **must not** end up
in Layer 3.

The bounding rule, in one line:

> If the field is rewritten more often than once per message lifetime
> (read / unread flips, sort keys, thread membership), it stays in
> Layer 2. If it is a user-or-policy decision with non-zero audit
> weight, it goes to Layer 3. Bodies stay in Layer 1.

### 2.1 Mailbox and Conversation Read Models

The canonical mailbox store remains the messaging-service Maildir plus
SQLite index. User-facing conversation views, including the contact chat
modal in Node UI, are read models over the same substrate; they are not a
second message store and they do not alter transport or admission.

The contact conversation read model is intentionally UI-neutral:

- derive an identity-key set from the selected local contact record
  (public handle, routing subject, contact nym, participant id, node id
  when present);
- list bounded inbound mailbox rows and bounded outbound outbox rows;
- normalize both row shapes before filtering, because mailbox rows and
  outbox rows are not symmetric;
- match only exact canonical route keys. Labels, display names, and fuzzy
  comparisons are never identity evidence;
- merge, sort by `(sent/at, envelope/id)`, and window the result;
- hydrate text bodies through bounded body-read endpoints that verify
  `body/size` and `body/sha256` before rendering.

The body-read surfaces are local/operator HTTP views, not wire artifacts:

```text
GET /v1/messaging/mailboxes/{mailbox_id}/messages/{envelope_id}/body
GET /v1/messaging/outbox/{envelope_id}/body
```

They return bounded metadata plus text for `text/*` bodies and never leak a
filesystem path. Non-text, oversized, missing, or digest-mismatched bodies are
rendered as typed placeholders/errors by the UI.

Read state remains fact-based. Opening or refreshing a conversation is
effect-free. Marking messages as read is a separate command that recomputes the
conversation membership, intersects submitted message ids with unread inbound
rows actually visible in that conversation, and then writes `messaging.flag.v1`
facts idempotently. The contact rail unread count is derived from the existing
mailbox aggregation; there is no separate counter state.

Live refresh is an invalidation mechanism. The daemon publishes an id-only
`messaging-mailbox-changed` SSE event after successful mutating messaging
proxy calls, and Node UI re-fetches through authenticated HTTP. Message content
never appears in SSE frames, logs, or diagnostics.

Implemented hardening below this contract:

- route-key handling lives in `local-relationship-core::route_key` and is
  shared by send, add-contact, conversation filtering, and diagnostics, with
  regression tests proving that a sendable contact's keys intersect with the
  recipient shape produced by compose;
- a dedicated messaging-service conversation SQL query backs the chat read
  model and replaces UI-side global mailbox/outbox filtering;
- a redacted `trace-delivery --envelope-id` diagnostic correlates
  outbox state, body metadata, AD delivery ledger, INAC/passport decisions, and
  conversation route-key matching without printing message bodies;
- stored passports are validated on authority read paths such as
  `capability.passport.lookup`, so malformed pre-release or obsolete active
  passport rows fail closed with stable data-quality diagnostics.

### 3. `message-envelope.v1` Artifact

The wire envelope carrying a personal message between nodes:

```text
message-envelope.v1
  schema                    # "message-envelope.v1"
  schema/v                  # "1"
  envelope/id               # ULID-like stable id
  message/id                # opaque per-message id (= envelope/id in MVP)
  thread/id?                # optional threading group id
  sender/subject            # participant | nym | routing-subject (matches passport scope.sender)
  receiver/route            # node:did:key:..., routing:did:key:..., or contact-nym:... (matches passport scope.receiver)
  receiver/public-handle?   # external searchable handle used for discovery, e.g. marcin@example.org
  authorization
    passport-ref?           # canonical ref to a cached capability-passport.v1
    passport?               # inline capability-passport.v1 (preferred for first contact)
    delegation-proof?       # inline DelegationProof when sender uses a delegated nym
  body
    content-type            # text/plain | text/markdown | application/json (MVP set)
    encoding                # "utf-8" | "base64" (latter for opaque payloads)
    size/bytes
    sha256                  # required, byte-identity over body content
    inline?                 # body bytes for small messages
    ref?                    # artifact-store: or similar for larger bodies
  meta
    sent/at                 # ISO-8601
    content/digest          # canonical digest covering id + sender + receiver + body sha256
    classification?         # optional classification.v1 hint
  signature
    key/public              # sender subject signing key
    value                   # signature over the canonical payload
```

The MVP profile requires only `schema`, `schema/v`, `envelope/id`,
`sender/subject`, `receiver/route`, `authorization`, `body`,
`meta.sent/at`, `meta.content/digest`, and `signature`. All other fields
are optional.

The body MAY be inline for short messages or referenced via an existing
AD resolver scheme (`artifact-store:` for local pre-staged blobs) for
larger payloads. End-to-end encryption of the body is out of scope for
MVP; the private-direct INAC transport already provides
sender-authenticated transport confidentiality on the wire.

`receiver/public-handle` is deliberately receiver-side. It records the
external searchable handle the sender used to discover the route, such
as `marcin@example.org` or a phone number digest/presentation accepted
by the Contact Catalog profile. It is not Daniel's email address.
Daniel's own display or sender handle belongs to the contact-request /
local address book layer and should not be copied into every message
unless a later profile explicitly needs it.

`receiver/public-handle` is not a participant/nym correlation oracle. If
the receiver is addressed by a participant-bound route, the route remains
authoritative for mailbox delivery; the public handle can be mapped,
verified, or marked suspicious locally, but it must not be used to prove
or disprove the receiver route to the sender.

The existing inline passport/delegation choices follow
[P032's bounded verification-material guidance](032-key-delegation-passports.md#bounded-verification-material-across-artifact-families).
Prefer the necessary public proof inline for small standalone envelopes when
disclosure and size budgets permit. A `passport-ref`-only variant explicitly
depends on locally available exact evidence or separately admitted acquisition;
it is not automatically an offline-verifiable package. Keep receiver consent,
sender-signature validity, issuer trust and revocation freshness separate. No
offline inspection result relaxes the receive profile's freshness requirements,
and no convenience proof may expose a private contact-nym binding. Reuse existing
envelope, capability-binding and replay tests for network-disabled verification.

The first concrete follow-up is
[P076-036](076-limited-messaging-grants-decision.md#p076-036-bounded-status-presentation-and-offline-acceptance):
attach an existing signed issuance-status snapshot to the V2 receive-consent
passport handoff, not to every `message-envelope.v1`. Reuse the existing
notification builder, peer presentation consumer and durable observation owner.
The offline gate covers cold-cache consumption without a status fetch, explicit
missing/stale-proof refusals and restart/withdrawal monotonicity. The normal
online path remains; disclosure/size limits may prohibit attaching the complete
signed status. This planned task does not relax per-message receive admission,
extend the status lease or claim offline delivery. P076 owns its tracker.

### 4. `messaging-receive@v1` Passport Profile

The passport profile minted by Solution 025 Contact Request Admission on
acceptance, and the same profile consumed by the messaging acceptor on
inbound. Frozen here:

```text
capability_id     = "messaging-receive"
profile/v         = "1"
scope
  receiver        # node:did:key:..., routing:did:key:..., or contact-nym:... (MVP excludes participant:did:key)
  sender          # participant | nym | routing-subject of the accepted sender
  public_handle?  # the contact handle Daniel used to reach Marcin, when known
  contact-request # contact-request.v1/id that motivated this passport
  purpose         # "messaging" (MVP fixed value)
expires/at        # required
revocation/ref    # required; canonical ref into the daemon revocation feed
limits?
  rate/per-day?   # per-class messaging rate limit (default: unbounded for MVP)
  body/max-bytes? # per-class body size limit (default: 1 MiB for MVP)
issuer
  participant     # Marcin's participant id (issuer of the receive consent)
  delegation?     # optional issuer DelegationProof when minted via a proxy key
signature
  key/public      # matches issuer.participant (or issuer.delegation proxy)
  value
```

Three properties of this profile matter:

1. MVP `scope.receiver` is never the raw `participant:did:key`. It is a
   `node:did:key:...` for node-level direct delivery, a
   `routing:did:key:...` (per `routing-subject-binding.v1`), or a
   pairwise `contact-nym` (per P058). Participant-specific delivery
   should prefer routing subjects or contact nyms; node-id delivery is
   treated as node-level unless local recipient mailbox resolution below
   can bind it to a participant-controlled public handle. If a later
   participant-direct profile admits `participant:did:key` as a receiver,
   it follows the same participant-bound mailbox rule as `contact-nym`.
   A profile may be route-only: `contact_nym_id` is optional and, when
   present, is a narrowing constraint that must be a `contact-nym:*` id.
   A wizard-created `routing:did:key:...` receive route does not become a
   contact nym merely because it is used for messaging. In this proposal a
   routing subject is a routable pseudonymous subject: it may behave like a
   routing nym at the transport/application boundary, but it is not
   automatically a participant nym or pairwise contact nym. It gains fuller
   nym semantics only through an explicit profile, binding, or Local
   Relationship mapping that says so. When a pairwise `contact-nym` exists for
   an accepted messaging contact, it is the preferred per-contact receiver
   subject. Its transport reachability is provided by a private binding or
   projection to a concrete node/routing-subject target; it must not require
   returning a root participant id. A dedicated per-contact `routing:did:key:...`
   receiver route is therefore a fallback profile for deployments where
   `contact-nym` routing is not available, not a parallel requirement.
2. `scope.sender` may be a participant (most stable) or a nym
   (privacy-preserving). Nym rotation is supported through the
   `key-delegation.v1` grant label defined below.
3. `contact-request` ties the consent to the specific request, so revoking
   the contact request also unambiguously revokes the messaging consent.

### 5. `key-delegation.v1` Grant Label for Delegated Messaging Signing

Daniel's nym-rotation continuity uses the existing inline
`DelegationProof` path. This proposal adds one grant label to the Key
Delegation Passports grant vocabulary:

```text
signing/messaging-send
```

Semantics: a participant authorizes a proxy key to sign
`message-envelope.v1` artifacts on its behalf. When Daniel rotates a
messaging nym, the new nym presents an inline `DelegationProof` rooted in
the participant that Marcin accepted. The messaging acceptor verifies
the proof and treats the message as sent by the accepted participant.
No re-approval ceremony is needed.

### 6. Inbound Acceptor and the Messaging-Specific Checks

The messaging acceptor registers exactly one acceptor target for the
`message-envelope.v1` artifact kind through one of the existing
`artifact_delivery_acceptors.*` surfaces:

- `artifact_delivery_acceptors.supervised_channel` (recommended for the
  Rust messaging service);
- `artifact_delivery_acceptors.in_process` (for the MVP fallback that
  runs entirely inside the daemon);
- `artifact_delivery_acceptors.json_e_flow` (for compositional
  experimentation, not the production path).

Generic AD admission already enforces:

- the passport signature is valid (Capability Binding);
- the passport has not expired or been revoked (Capability Binding +
  Seed Directory revocation feed);
- the transport session is authenticated and pinned to attested endpoint
  certificate evidence (TLS Trust Policy);
- size, rate, and idempotency limits hold (AD route policy + INAC
  receiver-side budgets).

The messaging acceptor adds **three messaging-specific scope checks plus
one policy gate**:

1. `sender ↔ scope.sender`: the `sender/subject` field in the envelope
   matches the `scope.sender` field in the presented passport. When the
   sender presents a delegated nym, the inline `DelegationProof` must
   resolve to a subject equal to `scope.sender`.
2. `receiver ↔ scope.receiver`: the `receiver/route` field matches the
   `scope.receiver` field in the passport.
3. `receiver/public-handle ↔ scope.public_handle`: when the envelope
   carries `receiver/public-handle`, it matches `scope.public_handle`.
   When absent on either side, the check is skipped.
4. **`contacts`-class policy gate**: the resolved `sender/subject`
   must still be a member of the local `contacts` set (no revocation
   on Marcin's side) and the per-class limits (`limits.*` in the
   passport) must not be exhausted.

If any check fails, the acceptor refuses admission before invoking
persistence. Refusal classes are first-class operator-visible audit
events.

[P112](112-nymosium.md#surfaces) preserves this consent boundary.
Ordinary consented Messaging requires no Nymosium certificate. A future
recipient policy for unsolicited contact could add a scoped check before
the prompt. It could never supply consent or block protected appeals.

#### Optional persona introduction after Alpha {#persona-introduction}

[P112-023](112-nymosium/nym-personas-and-operation-proofs.md#messaging)
proposes a separate presentation inside an already authorized exchange.
Bind it to the accepted parties and a fresh challenge. Verify the
sender and mailbox grant independently. A public nym may be the
sender only if the existing passport and relationship authorize it.
Review what the inline delegation in §5 reveals before introducing
a public persona. Refuse an incompatible disclosure choice.

[P115 pilot D](115-scoped-subjects-and-identity-presentation.md#pilot-d)
proposes a consumer test for P060-040 and P112-023. Check disclosure
in the intended contact and isolation from a second contact. Ordinary
delivery must still work without an introduction when independently
authorized. Retiring the introduction changes no mailbox grant.

#### Recipient Mailbox Resolution

After the acceptor has passed AD, passport, scope, and `contacts`
policy checks, the messaging service resolves the local mailbox that
will receive the message. This is a local projection decision; it does
not grant authority and it must not weaken the admission checks above.

For an inbound message addressed to a node-level or non-participant-bound
receiver (`node:did:key:...` or a routing subject that does not locally
resolve to exactly one participant mailbox):

- if the envelope does not carry `receiver/public-handle`, the message
  goes to the node operator mailbox;
- if the envelope carries `receiver/public-handle`, the service asks the
  host to resolve that handle against local, attested, participant-owned
  public identity mappings;
- if the host returns exactly one local participant mailbox whose
  mapping is still backed by a valid `email-control@v1` /
  `phone-control@v1` passport or equivalent Contact Catalog admission
  evidence, the message goes to that participant mailbox;
- if the host cannot resolve the handle, the evidence is stale or
  revoked, or the mapping is ambiguous, the message goes to the node
  operator mailbox with an operator-visible reason.

The service MUST NOT infer a participant mailbox merely because the
receiver route is locally known. A bare node id or routing subject is a
network delivery target, not a mailbox owner. `receiver/public-handle`
is the intentional user-facing selector for participant mailbox routing
for these routes.

For an inbound message addressed to a participant-bound route, such as a
pairwise `contact-nym` or a future explicit `participant:did:key`
direct-addressing profile, the resolved participant is authoritative for
mailbox delivery. If the envelope also carries `receiver/public-handle`,
the host may verify whether that handle is locally attested for the same
participant and return a local `public-handle/status`, but the messaging
service MUST NOT reject with a sender-visible `user unknown` solely
because the public handle is absent, stale, unknown, or not attested for
that participant. Otherwise a sender could probe whether a nym belongs
to a known email address or phone number.

Pairwise `contact-nym` receivers resolve through the Local Relationship
`contacts` projection. If that projection is absent or ambiguous, the same
operator-mailbox fallback applies.

The local mapping is owned by the daemon / Contact Catalog authority
layer, not by the messaging service. It may be backed by canonical route-set
`contact-claim.v1` records, the local contact store, `PassportCache`,
and participant vault records, but the messaging service sees only the
bounded host-capability response.

The acceptor MUST treat `envelope/id` as the idempotency key for
receiver-side persistence. Replaying the same accepted envelope may repair
Layer 2 / Layer 3 side effects, but it must not create a second Maildir
message. If a replay presents the same `envelope/id` with different body
digest, sender, receiver, or authorization material, the acceptor refuses it
as an identity conflict.

### 7. Outbound Queue State Machine

The outbound message queue is owned by the messaging service. The
canonical state machine:

```text
composed
  -> waiting-for-route       # recipient is an external contact handle, no route yet
  -> waiting-for-contact-permission
  -> ready-for-delivery
  -> in-flight
  -> delivered
  -> failed-terminal
```

`draft` is not part of this protocol state machine. Draft editing may live
in Node UI local state or in a future draft store. The queue begins at
`composed`, after the user has asked the service to send.

State transitions:

- `composed → waiting-for-route` when the recipient is an external
  contact handle that does not yet resolve to a local known contact.
- `waiting-for-route → waiting-for-contact-permission` after the
  Contact Catalog lookup returns a route candidate but no
  `messaging-receive@v1` passport for that sender↔receiver pair is yet
  cached.
- `waiting-for-route → ready-for-delivery` shortcut when the recipient
  is a known local contact and a usable passport is already cached.
- `waiting-for-contact-permission → ready-for-delivery` when a usable
  passport arrives via `capability.passport.lookup` (queue scanner
  attaches it).
- `ready-for-delivery → in-flight` when the AD delivery envelope is
  accepted by the host (typically returns a `delivery/id` for tracking).
- `in-flight → delivered` on authenticated evidence that the recipient's
  Messaging service admitted this exact attempt (including `AlreadyPresent`).
  A transport receipt alone leaves domain delivery unconfirmed.
- On exhaustion, use the [delivery recovery contract](#consent-loss-recovery).
  A possible remote effect with no conclusive result remains unknown.

The queue scanner runs whenever a new passport is added to
`PassportCache`. It looks up messages in `waiting-for-contact-permission`
that match the freshly arrived passport's `scope.sender ↔ scope.receiver`
pair and promotes them to `ready-for-delivery`.

The first implementation may support only a single recipient per envelope.
Group messaging, CC/BCC-like fan-out, and shared conversation state are
post-MVP because they require different consent and key-management rules.

#### Recipient-Consent Loss Continuation {#consent-loss-recovery}

**Planned, 2026-10-28:** [S027-009](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#consent-loss-recovery)
owns the follow-up contracts and its five implementation gates. Keep the original
waiting-for-permission intent distinct from a send paused after consent refusal;
passport arrival must not resume the latter. A pure Messaging transition table
owns state/effects/allowed actions, while AD alone owns transient retries within a
durable generation. Local AD `404` means unknown delivery, not permission to resend.

Freeze a message commitment over the validated original JSON except top-level
authorization/signature, including extensions, separately from the full attempt
envelope digest. Changed content requires a new ID; changed transmitted proof
requires a new prepared generation with unchanged message identity. Receiver
admission becomes insert-once: exact identity returns `AlreadyPresent`, conflicting
identity refuses, and neither retry nor reindex replaces the first envelope or its
mailbox/recording/read state. Historical admission is not current receive consent;
every new body push retains P032/P076/P097 authority checks.

S027-009-03 owns body-free historical reconciliation through INAC/AD; S027-009-04
owns explicit single/bulk recovery and UI evidence. Those gates extend this
baseline without reopening P060-013/026 or claiming that the new recovery contract
is implemented. The [S027 tracker](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#consent-loss-recovery-tracker)
is the single source of task status and retention/acceptance requirements.

#### Delivery while the recipient node is offline {#offline-mailbox-failover}

**Decision, 2026-11-23 (planned).** For an established contact, the sender
keeps the message in its durable outbox. When an operator has enabled a
sealed Matrix mailbox route for the same recipient node, try direct INAC/WSS
first. After **three** distinct, conclusively unsuccessful direct transport
attempts in the same generation (operator-configurable), use that mailbox.
A fresh, authoritative indication that the exact node is offline permits an
immediate switch. A missing session, silence or timeout alone leaves presence
unknown. Either trigger requires that earlier attempts have no unresolved
effects and that the existing authority, consent, time and emission budgets
permit a new push. A refusal of consent never triggers a change of carrier.

The sender can show **deposited in the recipient's encrypted mailbox** once
the carrier confirms the complete deposit. Only the recipient's authenticated
Messaging admission establishes **delivered**. The recipient checks consent
again at pickup, including withdrawals since deposit. The homeserver can see
routing metadata. A recorded-message copy in Agora Vault serves a separate
archival purpose.

[S023 owns the mailbox transport](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#matrix-mailbox-transport-adapter).
[S027-013](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#offline-mailbox-failover)
owns implementation, the single tracker entry and acceptance for this profile.

### 8. `contacts` Relationship Class

> **Updated by Proposal 065 / Solution 032:** the canonical
> `contacts` relationship class now belongs to the daemon-owned Local
> Relationship Layer. This section records the messaging semantics that
> originally shaped the class. Because Orbiplex is still pre-release,
> the legacy messaging-owned cache was removed instead of bridged:
> messaging consumes and appends `relationship-membership-fact.v1`
> through the Local Relationship host capability surface.

The local `contacts` relationship-class set has the following
messaging-facing invariants:

- Membership is keyed by the accepted sender subject (participant, nym,
  or routing subject), not by handle.
- Default policy is "may send messages to me". No other capability is
  implicitly granted.
- Membership is bi-directionally projected with issued
  `messaging-receive@v1` passports: issuing a passport adds (or
  refreshes) membership; revoking the passport updates membership
  through the Local Relationship Layer and emits
  `relationship-membership-fact.v1`.
- Per-class limits (`rate/per-day`, `body/max-bytes`, sender allow /
  deny overrides) are local policy that the messaging acceptor enforces
  alongside the passport's own `limits.*`.
- Membership state is mirrored into `pseudonym-vault.v1` (P059) so it
  survives node reinstall from the participant mnemonic.

`contacts` is intentionally narrower than `friends`. Adding a sender to
`contacts` never silently grants friend-class capabilities. The class
distinction is documented for INAC middleware configuration generally,
not only for messaging.

`contacts` membership is not the same row as a human address-book entry.
The Local Relationship Layer owns the canonical relationship for receive
consent. Messaging consumes that state for admission and keeps no local
compatibility cache in the pre-release target state. The daemon-owned
local contact store may hold labels,
raw handles, pairwise nym mappings, and UX metadata, but it is not the
source of truth for messaging consent.

### 9. Recovery and Vault Integration

Recoverable V2 recordings use the
[S008 private Vault entry and effect contract](../60-solutions/008-agora/008-agora.md#vault-entry-v2).
P104-006 owns the daemon capability that selects authorized recipients and
prepares exact encrypted entry bytes. Messaging persists those bytes and the
recipient decision before a provider PUT. After an uncertain result it
reconciles the original artifact, version and digest under current authority.
The [V2 custody codec](../60-solutions/008-agora/008-agora.md#vault-recording-wrap-v2)
returns ciphertext and private recipient slots for the daemon to retain
with the authorization decision.
Delivery remains governed by the ordinary outbox and mailbox state.
The provider retains hidden recording versions through the owner recovery
window. Only the pinned offline Vault owner can restore visibility or
change that window under the [S008 retention contract](../60-solutions/008-agora/008-agora.md#private-vault-retention).

**Current implementation boundary (2026-12-03).** The historical V1
`dev-key-commitment` writer discarded the content key and cannot establish a
recoverable recording. New and queued V1 jobs now end as
`vault.failed-terminal` without a Vault PUT; ordinary Agora PUT refuses that
profile. The strict Story-010 recorded-storage phase needs the P104-006 V2
daemon preparation path before it can pass again. A historical recoverable V1
reader remains unqualified without authentic archived wrap bytes and its exact
KDF/AAD contract.

Three classes of state need recovery treatment:

- **Maildir bodies (Layer 1)** are backed up like any file storage. Loss
  causes user data loss but does not break the protocol. A future
  archivist handoff (P012) MAY package Maildir bodies as
  `memarium-blob.v1` bundles; this is optional.
- **SQLite operational index (Layer 2)** is **not** backed up. It is
  fully rebuildable from Layer 1 plus the Layer 3 fact stream. This is
  the point of stratification.
- **Layer 3 Memarium facts** are backed up through the existing Memarium
  archival path.
- **`contacts` membership + issued `messaging-receive@v1` passports**
  live inside `pseudonym-vault.v1` (P059), so mnemonic-based restore
  brings back both signing material and policy state. The messaging
  service queries the vault on startup to reconstruct its `contacts`
  set and reissue / re-validate passports.

The recovery story for the SQLite operational index is: on first
startup after restore, replay Layer 3 messaging facts to recreate
`contacts` membership and known passports; rebuild outbox rows from native
EML files in `maildir/outbox/body/`; walk the canonical inbound Maildir JSON
tree to populate per-message rows and regenerate the disposable EML sidecar;
rebuild the FTS5 index; surface a "reindexing" status through
`/v1/messaging/status` until done.

This reindex procedure applies to the operational index of the active
profile. A managed restore from an older whole-profile cut follows the
[S027 archive and readmission contract](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#restored-conversation-archive).
The participant opens historical content through the isolated archive in
the local UI or CLI. The active owner builds its delivery and search views
from the new period's admitted data.

MVP retention default is keep-local / no automatic purge:

- Layer 1 Maildir bodies stay until an explicit user or operator delete /
  archive action.
- Layer 2 rows live while the corresponding Maildir body exists; they are
  derived state and may be removed, vacuumed, or rebuilt at any time.
- Layer 3 facts follow Memarium retention and classification policy. A
  concrete removal / archival choice is recorded as
  `messaging.retention-decided.v1`.

## Daemon vs Service Boundary

This proposal explicitly stratifies the messaging middleware between
two co-located subsystems, following the precedent established for
Contact Catalog (P058 §11 Catalog Provider Role).

**Node daemon** owns the small host / authority layer:

- supervisor lifecycle for the messaging-service binary;
- `message-envelope.v1` Artifact Delivery acceptor routing (either
  in-process to the service or supervised-HTTP proxy);
- host capability bridge: `capability.passport.lookup`,
  `capability.passport.issue`, `memarium.write`, `notification.create`,
  `local-contacts.read`, `local-recipient-mailbox.resolve` (per
  Solution 025 daemon-owned contact and claim state);
- `/admin/messaging` operator UI surface;
- `/v1/messaging/status` proxy.

**messaging-service** (separate process / supervised middleware) owns
the domain:

- Layer 1 Maildir body store under
  `<node-data-dir>/storage/messaging/maildir/...`;
- Layer 2 middleware-owned SQLite operational index;
- the inbound acceptor running the three scope checks +
  `contacts`-class policy gate and recipient mailbox resolution;
- the outbound queue + state machine + scanner + passport attachment;
- the inbox projection feeding the mailbox view;
- AD delivery envelope construction;
- writing Layer 3 messaging facts through Memarium host capability;
- arrival notifications via `notification.create` with a `mailbox/open`
  action target.

This split is what the user pays for in stratification: daemon stays a
small host / authority that does not learn messaging-domain semantics;
the service owns the domain and may be evolved independently. Compose
UI is a Node UI surface that calls into the service through host
capability and operator HTTP routes.

## Host Capability Contracts Needed by Messaging

The messaging service should use existing host capability patterns wherever
possible. The MVP host bridge needs these calls:

| Capability | Owner | Used for |
| :--- | :--- | :--- |
| `artifact.delivery.send` | daemon / Artifact Delivery | Submit `message-envelope.v1` for `private-direct` delivery. |
| `capability.passport.lookup` | daemon / Capability Binding | Find a usable `messaging-receive` passport for an outbound queue item. |
| `capability.passport.issue` | daemon / Capability Binding | Issue or refresh local passports only through already authorized action paths; ordinary outbound sending should not call this. |
| `memarium.write` | daemon / Memarium | Append Layer 3 messaging facts. |
| `notification.create` | daemon / Notifications | Create inbound-message and delivery-status notifications. |
| `local-contacts.read` | daemon / Contact Catalog local store | Resolve local contact labels and route hints. |
| `local-contacts.write` | daemon / Contact Catalog local store | Optional MVP write path for adding a newly accepted contact projection. |
| `local-recipient-mailbox.resolve` | daemon / Contact Catalog local claim store + Capability Binding | Resolve an accepted inbound receiver route to the node operator mailbox or a participant mailbox without turning public handles into sender-visible correlation tests. |
| `pseudonym-vault.read` / `pseudonym-vault.write` | daemon / Solution 026 | Restore and persist `contacts` membership and issued passport references. |

`capability.passport.lookup` is the only new host capability that blocks the
outbound queue from being clean. Its MVP request shape can be small:

```text
capability.passport.lookup
  capability_id = "messaging-receive"
  required_scope
    sender
    receiver
    public_handle?
    purpose = "messaging"
  freshness
    require_revocation_fresh = true
  now
```

The response is either:

```text
usable-passport
  passport-ref
  passport?
  expires/at
  revocation/ref
```

or a refusal such as `not-found`, `expired`, `revoked`,
`revocation-view-stale`, or `scope-mismatch`. The lookup capability does not
mint authority; it only selects an already valid passport under the host's
current revocation view.

`local-recipient-mailbox.resolve` is the inbound counterpart for mailbox
routing, not for admission:

```text
local-recipient-mailbox.resolve
  receiver_route            # node:did:key:..., routing:did:key:..., contact-nym:..., or future participant-direct receiver
  public_handle?            # from receiver/public-handle
  purpose = "messaging"
  freshness
    require_control_passport_fresh = true
    require_revocation_fresh = true
```

The response is either:

```text
participant-mailbox
  participant
  mailbox/id
  resolution/source          # contact-nym | participant-direct | public-handle-mapping
  public-handle/status?      # absent | mapped | verified | unverified | mismatch | stale | revoked
  public-handle/ref?
  contact-claim/ref?
  control-passport/ref?
```

or:

```text
operator-mailbox
  mailbox/id = "operator"
  reason = no-public-handle | unknown-public-handle | stale-evidence | revoked | ambiguous | no-recipient-owner
```

The messaging service stores the returned `mailbox/id` in Layer 2. Raw
public handles remain daemon-local except for the optional
`receiver/public-handle` already present in the sender-provided envelope.
`mapped` means a daemon-local contact row selected a mailbox, but the host
has not asserted fresh public-handle control evidence for that row.
For participant-bound routes, `public-handle/status` is local diagnostic
context; it must not become a sender-visible delivery oracle.

## Relationship to Existing Mechanisms

### Artifact Delivery (Solution 023)

The messaging service registers exactly one inbound acceptor for
`message-envelope.v1` through `artifact_delivery_acceptors.*`. Outbound
messages use either the `contact-lookup` recipient selector kind
(P058-019, `done`) or a normal `routing-subject` / `node` selector after
a middleware-side direct catalog lookup. The `privacy = private-direct`
invariant applies. Ordinary Messaging currently prepares one direct stage.
The [offline mailbox profile](#offline-mailbox-failover) selects two private
carriers through the same AD submission.

### Optional conversation card for a direct copy {#f2f-card}

In [P042-F2F-004](042-inter-node-artifact-channel.md#f2f-acceptance),
F2F05 may project a local reference into an existing authorized conversation
with the verified sender. Require an opted-in viewer and current display
permission. Label the sender separately from the signed author. Open the
domain's authorized view. Store no duplicate body in chat history. Receipt
creates no conversation, message grant, unread message or read receipt.
Apply [P065's owner and sender checks](065-local-relationship-layer/f2f-policy-baseline.md#peer)
to the local observation. In F2F04 repeat the copy prompt with contact
creation enabled. Neither acceptance nor replay may add a contact.
Suppress even previews and links for custody-only or hidden material.
Reuse the local view boundary without a new Messaging attachment format.

### Proposed referral attachments

[P109-002](109-social-referral-chains-and-conditional-rewards.md#carrier-and-consent)
would present a signed referral request as a passive attachment. First test
a small typed JSON body through the existing compose, outbox, delivery and
inbox path. Keep the signed request distinct from each sender's private note.
Forwarding requires a fresh authorized delivery. A mailbox deposit or message
receipt cannot establish referral priority, acceptance of work or payment.
A general attachment manifest remains a separate decision.

### INAC (Solution 017)

INAC is the private/direct transport adapter under AD. The messaging
service does not speak INAC directly; AD routes the
`message-envelope.v1` push.

### Capability Binding (Solution 006) and Key Delegation Passports (Solution 014)

Capability Binding verifies passport signature, expiry, and revocation
freshness before the acceptor is invoked. Key Delegation Passports
provides the inline `DelegationProof` path for nym-rotation continuity.
This proposal adds one grant label, `signing/messaging-send`.

### Contact Catalog (Solution 025) and Proposal 058

Contact Catalog owns: contact discovery (Invitation-Only Lookup),
contact-claim admission, the schema-scoped `contact-request.v1` INAC/AD
preflight, the `contact.request` acceptor, durable
`contact-request.received` notifications, and `messaging-receive@v1`
passport issuance. The preflight may admit the request artifact so the local
participant can decide; it does not create a relationship or authorize
`message-envelope.v1` delivery. The messaging middleware *consumes* the issued
passports and does not duplicate any of those responsibilities.

The contact-lookup recipient selector kind (P058-019) is the preferred
outbound integration; middleware-side direct HTTP is the alternative.
The same daemon-owned Contact Catalog state is the natural source for
local public-identity mappings used by inbound mailbox resolution. That
projection is local authority state, not a network lookup performed by
the messaging service.

#### Contact invitations and receive consent {#contact-invitations-and-receive-consent}

The planned [federation alias](058-contact-catalog.md#federation-contact-alias)
is a recipient search handle alongside email and phone. Resolve it through
Contact Catalog for `contact-request/messaging`. The [per-identifier visibility
policy](058-contact-catalog.md#per-identifier-discovery) applies separately to
each alias, email and phone. While the recipient is offline, a Catalog
may verify the lookup credential and return a purpose-limited route with the
[P058-024 current binding proof](../60-solutions/025-contact-catalog/025-contact-catalog.md#alias-allocation-authority).
Before receiver presentation, verify the holder-signed route, authenticated
endpoint, expected allocation generation, policy and witnessed current state.
Keep an existing conversation pinned to its verified peer. On fresh open
lookup show the verified "held since" month of the current reallocation.
During lease recovery or membership suspension, withhold discovery. After
restoration verify current route, generation and visibility before using a
saved slip. Existing receive grants continue under their own lifecycle.

Import [P058 contact slips](058-contact-catalog.md#shareable-contact-text)
locally. Reject broken slips and existing pairwise nyms before any lookup.
A generated request slip can provision separate lookup and receiver proofs.
Accept only generated credentials in slips. When independent codes are in
use, accept a manual request code only in the dedicated receiver input.
A cached route or Catalog proof cannot admit a request. Redeem a `once`
token only at the verified receiver. For hidden aliases, use an independently
authenticated invitation route; protected discovery can alternatively take
a separate lookup code. Warn at issue if a card alone will not suffice.
S027-019/020 qualify the boundary through the participant UI.

**Planned.** Both [P058 invitation modes](058-contact-catalog.md#recipient-issued-contact-invitations)
enter through the existing signed contact request. A reusable code admits a
request for the recipient to decide. A single-use invitation records the
recipient's decision in advance and binds it to one verified request at
[redemption](076-limited-messaging-grants-decision.md#advance-contact-consent).
In both cases the outbox waits for a usable `messaging-receive@v1` passport
before sending a message. It uses the ordinary handoff and per-message checks.
The single use is for establishing one contact. The issued passport controls
subsequent messages in the sender-to-recipient direction until expiry or withdrawal.

Revoking an invitation closes that entry point. Revoking the specific contact
request or its receive passport ends the derived consent. The resulting
`contacts` projection retains its passport basis and cannot restore permission.
An independently authorized reverse direction and previously accepted history
keep their own semantics. Notify the issuer once after redemption, with an
action to withdraw the exact sender consent. Offer **Block sender** separately
if future requests should also stop. The invitee can explicitly enable
**Allow the inviter to message me** as a separate reverse grant, initially off.
Offer that control at redemption and when composing the first message. If the
inviter has no reverse consent, show "You can reply once this contact allows
messages from you" at compose time and leave the outbox untouched.
An unavailable or stale consent check shows its own pending/unknown state.
Preview affected outstanding invitations before routine parent renewal and
offer explicit reissue under [P076-039](076-limited-messaging-grants-decision.md#advance-contact-consent).
When a locked delegate missed expiry, show ordinary acceptance only for a
separately admissible, still-pending signed request. Otherwise the issuer can
share a fresh sender-bound invitation privately. Without reverse consent
Messaging cannot deliver that token. Show the required sharing step and keep
the outbox empty.
[S027-017/018](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#contact-invitation-acceptance)
own the end-to-end evidence for these distinctions.

### User and Operator Notifications (P057)

The messaging service uses `notification.create` for:

- inbound message arrival, with a `mailbox/open` action that opens the
  mailbox view focused on the new message;
- delivery confirmations or failures, when the user opted into them.

The contact-request notification flow is owned by Solution 025; this
proposal does not duplicate it.

For MVP, Node UI owns mailbox rendering and handles `mailbox.open`.
The messaging service exposes structured read APIs or supervised HTML
fragments only as an implementation convenience; the durable notification
action target remains a stable action ref, not an embedded UI contract.

### Memarium (Solution 002, Proposal 036) and Classification (Proposal 047)

The messaging service writes the bounded Layer 3 fact stream through
the Memarium host capability. `classification.v1` decisions reuse the
existing Memarium classification path. Memarium does not learn
per-message header semantics; only the enumerated semantic facts cross
the boundary.

### Solution 019 Middleware

The messaging service attaches through the supervised-HTTP / in-process
host capability bridge already provided by Solution 019. No new
extension-host primitive is introduced.

### Proposal 059 (Nym key-role derivation) and Solution 026

`contacts` membership and issued `messaging-receive@v1` passports live
inside `pseudonym-vault.v1`. Proposal 059 is Accepted with Node MVP
runtime implemented; Solution 026 (Pseudonym Vault and Key Roles)
realises the runtime — sealed vault snapshots, role-aware recovery
bundles, single-writer latest with rollback and conflict rejection. The
messaging service writes membership and passport records as private
plaintext entries inside vault snapshots, and replays them on startup.
No degraded-mode fallback is needed.

### `core/messaging` Capability

`core/messaging` is the protocol-native baseline peer messaging /
session capability. It is mandatory for every node, used by the peer
handshake. It is **not** an application messaging middleware. This
proposal adds a separate application capability id.

### New Capability Ids Introduced

- `messaging-send` (`app/messaging-send`) — application capability id
  for sending personal messages. Used by `key-delegation.v1` grant
  `signing/messaging-send`. The capability id and signing grant are
  registered; concrete passport issuance/use is part of the sender-side
  messaging path.
- `messaging.contact-request` `notification/kind` — already registered
  implicitly by Solution 025; this proposal restates the dependency.
- `mailbox.open` `notification/action` — new action target wired by the
  messaging service and dispatched into the Node UI mailbox view.

## MVP Decisions

These decisions answer the open questions for the first implementation
slice. They can be revisited later without changing the stratified
boundary.

| Area | MVP decision | Later extension |
| :--- | :--- | :--- |
| Compose UI ownership | Node UI owns compose and mailbox screens; it calls the messaging service through daemon-proxied HTTP or host capabilities. | Service-rendered fragments may be added later if Node UI wants to delegate rendering. |
| Threading | `thread/id` is optional and opaque. Replies may set it to the root `message/id`; no RFC-style reply graph in MVP. | Rich conversation containers and reply DAGs. |
| Content types | `text/plain` and `text/markdown` are admitted. `application/json` is allowed only for explicitly typed system/test messages. `text/html` is deferred. | Sanitized HTML profile. |
| Body at rest | Maildir bodies are stored as ordinary files under the node data directory. At-rest encryption is delegated to OS/user-disk policy in MVP. | Per-message sealed body profile using participant/vault wrapping. |
| Recorded messages | `message-envelope.v1.recording` marks a message as recorded. Replies/forwards to a locally known recorded parent must keep the flag or the inbound acceptor refuses with `recording-lineage-required` before Maildir write. Vault persistence is best-effort and does not roll back delivery. | Rich per-recipient key wrapping and UI policy prompts beyond the current encrypted Agora Vault entry profile. |
| Limits | Messaging acceptor enforces `limits.*`; AD route policy enforces coarse body-size and route budgets before the acceptor. | Shared policy registry if duplication becomes costly. |
| Cross-device sync | Read/unread is synchronized by replayable `messaging.flag.v1` facts and a rebuildable Layer 2 flag projection. | Richer live device-state transport and additional flags. |
| Mailbox view | Node UI renders mailbox views from `/v1/messaging/*`. | Service-owned fragments if useful. |
| Receiver public handle | `receiver/public-handle` is optional for admission. If absent on node-id / non-participant-bound routing-subject delivery, the accepted message is routed to the operator mailbox. Participant-bound routes deliver to the participant resolved from the route; a supplied public handle is mapped, verified, or marked suspicious locally, never used as a sender-visible `nym -> email/phone` test. | Later profiles may require the public handle for selected mailbox policies or derive mailbox ownership from stronger private presentations, but must preserve the anti-oracle property. |
| Layer 3 fact schemas | Messaging-owned Layer 3 events use separate schemas per fact kind: `messaging.passport-issued.v1`, `messaging.passport-revoked.v1`, `messaging.retention-decided.v1`, `messaging.crisis-marked.v1`, and `messaging.flag.v1`. Shared envelope conventions are allowed, but MVP does not introduce `messaging.fact.v1` as a catch-all wire artifact. `classification.v1` remains the reusable classification artifact. Contact membership is represented by Solution 032 `relationship-membership-fact.v1`. | A future aggregation/read-model envelope may summarize these facts without replacing the canonical schemas. |
| Contacts storage boundary | Solution 032 Local Relationship Layer owns canonical `contacts` class membership for receive consent. Messaging reads/writes that layer through point host capabilities and keeps no `contacts_membership` compatibility table. The daemon-owned local contact store may hold labels, raw handles, and pairwise mappings; `pseudonym-vault.v1` mirrors private recovery state. | A future UX may merge address-book and relationship views while preserving Local Relationship as the consent source of truth. |
| Retention defaults | MVP uses keep-local / no automatic purge. Maildir bodies stay until explicit delete or archive; Layer 2 rows live while bodies exist and are rebuildable; Layer 3 facts follow Memarium retention plus explicit `messaging.retention-decided.v1`. | User/operator retention profiles, auto-expiry, and archival handoff policy. |
| Inline body threshold | Inline body is allowed up to 64 KiB in MVP; larger bodies use `artifact-store:`. Receiver policy may set a lower limit. | Streaming / attachment-specific profile. |
| Failed-terminal recovery | User may retry, which creates a new delivery attempt for the same `envelope/id` if the content is unchanged; editing creates a new envelope. | Rich retry scheduling and per-recipient partial success. |

## Failure Modes and Mitigations

| Failure mode | Mitigation |
| :--- | :--- |
| Sender forges `sender/subject` | The messaging acceptor enforces sender ↔ `scope.sender` match against the presented passport; Capability Binding already verified passport signature and revocation. |
| Sender uses a rotated nym | Inline `DelegationProof` rooted in the accepted participant; the messaging acceptor verifies the proof and treats the message as sent by the accepted subject. |
| Receiver route does not match accepted route | The messaging acceptor enforces receiver ↔ `scope.receiver` match and refuses before persistence. |
| Public handle drift (handle reassigned externally) | The messaging acceptor enforces `receiver/public-handle` ↔ `scope.public_handle` when the envelope carries the receiver handle; absent handles skip the check. Handle reassignment is mitigated upstream by Contact Catalog claim revocation (P058-011). |
| Direct node/routing-subject message cannot be bound to a local participant mailbox | The accepted message goes to the node operator mailbox with a structured reason; the service does not guess mailbox ownership from route familiarity. |
| Public handle used as a nym correlation probe | Participant-bound receiver routes ignore the public handle for sender-visible admission and mailbox ownership. The host may return a local `public-handle/status`, but mismatch or unknown status does not produce a sender-visible `user unknown`. |
| Reply drops required recorded lineage | The messaging acceptor checks locally known parents before persistence. A reply/forward to a recorded parent without `recording.required = true` is refused as `recording-lineage-required`. |
| Agora Vault unavailable for recorded message | Delivery stays accepted/delivered. The message records `vault.failed-retryable`, and the outbox worker retries due vault jobs without duplicating the message. |
| Operational index (Layer 2) corruption | Layer 2 is rebuildable from Layer 1 bodies plus Layer 3 fact stream; the service surfaces a "reindexing" status while it rebuilds. |
| Memarium fact volume bloats with traffic | Layer 3 is bounded to user / policy decisions, not per-message rows. The bounding rule is enforced at write time; rows that fail the rule are refused at the messaging service before reaching the Memarium host capability. |
| Mailbox view opens before reindex completes | `/v1/messaging/status` exposes a `reindexing` flag; Node UI surfaces a banner and may render partial mailbox views from whatever Layer 2 is already populated. |
| Daniel sends before consent | The message remains in the outbound queue at `waiting-for-contact-permission` until a usable passport arrives; AD is never invoked. |
| Daniel sends with a passport but Marcin revoked it mid-flight | The receiver-side Capability Binding revocation check fails closed; the message is refused at AD admission before the messaging acceptor sees it. |
| `messaging-receive@v1` passport scope and envelope disagree | The messaging acceptor refuses; the refusal is operator-visible as an audit event. |
| Service crashes mid-write | Layer 1 Maildir write is the durable commit point; Layer 2 / Layer 3 updates are idempotent on retry, keyed by `envelope/id`. |
| Vault unavailable during startup | Vault runtime is owned by Solution 026 and is `done`; the messaging service treats vault unavailability as a transient daemon condition and waits, surfacing the wait state through `/v1/messaging/status`. New memberships are queued until the vault accepts a snapshot. |
| `contact-request` revoked after acceptance | Revoking the `messaging-receive@v1` passport on Marcin's side propagates through Capability Binding revocation and a Local Relationship membership fact; messaging does not emit a separate contact-membership fact. |

## Trade-offs

### Benefits

- One named domain module ties together every existing primitive
  (passports, INAC, AD, Memarium, notifications, Contact Catalog) into a
  story-shaped flow without inventing new transport or admission
  semantics.
- Stratified storage (Layer 1 / Layer 2 / Layer 3) keeps high-volume
  operational state out of Memarium and out of any backup that doesn't
  need it.
- The `contacts` relationship class is local-first and explicitly
  narrower than `friends`, preserving the "scoped acceptance" property
  Marcin wants in story-010.
- Nym-rotation continuity reuses the existing inline `DelegationProof`
  path; no bespoke renewal flow.
- Daemon stays a small host / authority that does not learn
  messaging-domain semantics; the service owns the domain.

### Costs

- New state to maintain: outbound queue, `contacts` set, Layer 2 index,
  Layer 3 fact stream, mailbox projection.
- More moving parts at startup: the service must coordinate with the
  vault, Memarium, the daemon's host capability bridge, AD acceptor
  registration, and Node UI.
- Recovery scenarios multiply: lose-bodies, lose-index, lose-vault each
  produce a different recovery posture.

## Open Questions

No MVP-blocking open questions remain after the decisions above.

## Recommended Implementation Slices

Implementation should proceed in thin vertical slices that preserve the
daemon/service boundary and reuse existing primitives.

### Slice 1: Inbound Local Accept and Store

Goal: prove that `message-envelope.v1` can be admitted and stored without
building compose UI or contact lookup.

Deliverables:

- `message-envelope.v1` schema and positive/negative examples;
- in-process or supervised-HTTP AD acceptor registration for
  `message-envelope.v1`;
- acceptor validation for body digest, signature shape, idempotency, and
  the three scope checks against a supplied `messaging-receive` passport;
- Layer 1 Maildir write;
- minimal Layer 2 SQLite row insert;
- `/v1/messaging/status` exposing ready / degraded / reindexing state.

This slice may use a fixture passport and a direct `node` or
`routing-subject` selector. It should not depend on compose UI, Contact
Catalog lookup, or outbound queue scanning.

### Slice 2: Contacts and Passport Lookup

Goal: make consent local and queryable.

Deliverables:

- point `contacts` membership read/write through the Local Relationship
  host capability surface;
- `capability.passport.lookup` host capability with the MVP request /
  response shape from this proposal;
- `local-recipient-mailbox.resolve` host capability with the MVP request /
  response shape from this proposal;
- `contacts` gate in the inbound acceptor;
- recipient mailbox resolution for operator vs participant mailboxes;
- Layer 3 fact writes for membership changes and passport issuance /
  revocation, using either the final fact schemas or a temporary internal
  event shape clearly marked as non-wire.

This slice turns acceptance from "passport shape matches" into "passport
and current local relationship policy both match".

### Slice 3: Outbound Queue and AD Send

Goal: send a message to an already known route.

Deliverables:

- outbound queue table and state machine;
- queue scanner triggered by passport arrival or explicit retry;
- AD delivery envelope construction with `privacy = private-direct`;
- transition handling for `ready-for-delivery`, `in-flight`,
  `delivered`, and `failed-terminal`;
- arrival notification using `notification.create` and `mailbox.open`.

This slice still does not require external handle lookup. The recipient can
be a known `routing-subject` or `node` target with a cached passport.

### Slice 4: Contact Catalog Integration

Goal: support story-010's "type `marcin@example.org`" path.

Deliverables:

- recipient parser that distinguishes known local contacts from external
  contact handles;
- `waiting-for-route` and `waiting-for-contact-permission` transitions;
- preferred AD `selector/kind = "contact-lookup"` integration, or the
  middleware-side direct `POST /v1/contact-catalog/lookups` fallback;
- contact-request handoff reuse from Solution 025;
- queue promotion when the resulting `messaging-receive` passport appears.

This slice should not duplicate Contact Catalog admission or contact-request
accept/reject semantics. It only consumes the result.

### Slice 5: Mailbox UX and Recovery

Goal: make the feature usable and repairable.

Deliverables:

- Node UI compose, inbox, message detail, and notification target;
- Layer 2 rebuild command / startup path;
- vault integration for `contacts` membership and issued passport refs;
- Memarium-backed Layer 3 facts promoted from temporary event shapes to
  stable schemas if Slice 2 used a temporary shape.

This is the first slice where operator polish matters. Earlier slices should
prefer contract tests and daemon/service boundaries over UI completeness.

## Next Actions

1. Keep `message-envelope.v1` schema examples and Node `schema-gate`
   validators synchronized while service-side admission evolves.
2. Keep the `messaging-send` Capability Registry row synchronized with
   node-side capability constants.
3. Keep the `signing/messaging-send` grant label synchronized with
   Solution 014 Key Delegation Passports and node-side delegation constants.
4. Harden outbound contact-request/message signing fixtures with a fuller
   mock-host integration matrix for signer failures, Artifact Delivery failures,
   notification creation failures, and receiver refusal classes.
5. Extend sealed `pseudonym-vault.v1` recovery beyond the current
   local-contact import/root-only/passphrase replay into broader
   receive-passport membership restoration matrices.
6. Keep MVP decision rows and tracker evidence in sync while hardening the
   remaining runtime and recovery paths.
7. Implement the [S027-009 continuation](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#consent-loss-recovery-tracker),
   starting with contract/reuse inventory, then admission, reconciliation and
   explicit retry. Preserve existing qualified evidence and synchronize new
   schema/API and Node ledger changes only with their measured implementation scope.

## Tracking

Status legend: `todo` (no implementation work started), `planned` (design
defined, awaiting implementation), `partial` (partially implemented), `done`
(fully implemented and integrated), `open` (a design decision is still
required before implementation can proceed), `deferred` (explicitly post-MVP
for this proposal). Status values are kept consistent with other tracker
tables in this project (see Proposal 057 §Tracking and Proposal 058
§Tracking for precedent).

The [contact invitation continuation](#contact-invitations-and-receive-consent)
is tracked at P058-022/023 for admission, P076-039 for advance issuance and
S027-017/018 for the consent journeys, including ordinary acceptance versus
private reissue after expiry. P058-024–026 and S027-019/020
cover alias verification, local slip import and per-identifier lookup.
P058-027/028 separately track PSI completeness and caller–entry retention.
Earlier completed rows describe the
original explicit-acceptance path.

| ID | Feature | Status | Evidence |
|---|---|---|---|
| P060-001 | `message-envelope.v1` artifact schema (fields per §3) | done | `doc/schemas/message-envelope.v1.schema.json`, examples, Node protocol mirror, and `schema-gate` validators exist, including the optional `recording` object for recorded-message lineage and Agora Vault storage. |
| P060-002 | `messaging-receive@v1` passport profile freeze (scope shape per §4) | done | Solution 027 documents `messaging-receive@v1` as the canonical `MessagingReceiveProfileV1` shape with `request/id`, `sender_subjects`, `recipient_routes`, optional `contact_nym_id` for pairwise `contact-nym:*` receiver constraints, `purposes`, revocation freshness default 300 seconds, optional limits, and no second profile shape. Node `capability` rejects alternate `messaging-receive` profile shapes at passport validation time and defaults omitted freshness to 300 seconds. |
| P060-003 | `messaging-send` capability id registration in the Capability Registry | done | Registered in `doc/project/60-solutions/CAPABILITY-REGISTRY.en.md` / `.pl.md` and node `capability` constants as `app/messaging-send`. |
| P060-004 | `signing/messaging-send` grant label added to `key-delegation.v1` grant vocabulary | done | Added to Solution 014 implementation notes/capability sidecar and node `capability` delegation constants. |
| P060-005 | Messaging middleware solution document and capability sidecar | done | `doc/project/60-solutions/027-messaging-middleware/` contains the solution document, implementation notes, and `027-messaging-middleware-caps.edn`; generated capability matrices include the component. |
| P060-006 | Daemon vs service boundary documented (small host/authority layer vs domain service) | done | §1 Component Boundary + Daemon vs Service Boundary section. Mirrors P058 §11 Catalog Provider Role pattern. |
| P060-007 | Stratified storage contract (Layer 1 Maildir, Layer 2 service SQLite, Layer 3 Memarium facts) frozen | done | §2 Stratified Storage with bounding rule; promoted from story-010 §11 sketch. |
| P060-008 | `contacts` relationship class model frozen (local set, default "may send messages to me" policy, bi-directional projection with `messaging-receive@v1` passports) | done | §8 `contacts` Relationship Class, updated by Proposal 065 / Solution 032: Local Relationship Layer is canonical owner; the pre-release messaging-owned cache/bridge was removed. Implementation tracked separately by P060-013 and Solution 032 M5. |
| P060-009 | Inbound acceptor: three messaging-specific scope checks + `contacts`-policy gate + recipient mailbox resolution | done | `messaging-service` exposes `POST /v1/artifact-delivery/accept`, schema/domain validation, digest idempotency, Maildir + SQLite writes, passport scope matching, point Local Relationship `contacts` membership lookup, generic `contacts-policy-denied` refusal, host `local-recipient-mailbox.resolve`, and inbound notifications. Passport-ref admission uses `capability.passport.lookup`; inline `messaging-receive@v1` passports fail closed against the receiver-side revocation snapshot before Maildir/SQLite writes and record `messaging.passport-revoked.v1` on revocation. Missing host capability access refuses passport-based first contact rather than trusting local-only verification. Story 010 strict smoke exercises this inbound acceptor path over cross-node private-direct delivery. |
| P060-010 | Outbound queue state machine | done | §7 Outbound Queue State Machine; implementation tracked separately by P060-013. |
| P060-011 | Layer 3 messaging-fact kind schemas (`messaging.passport-issued.v1`, `messaging.passport-revoked.v1`, `messaging.retention-decided.v1`, `messaging.crisis-marked.v1`, `messaging.flag.v1`) | done | Schema files, examples where useful, Node protocol mirror, and `schema-gate` export validators exist. Contact membership moved to Solution 032 `relationship-membership-fact.v1`. Runtime Memarium writes remain tracked by P060-013. |
| P060-012 | `capability.passport.lookup` host capability surface (symmetric counterpart of the existing issue path) | done | Daemon host capability endpoint validates `capability-passport-lookup.v1`, rejects stale revocation views, scans the shared multi-passport `PassportCache`, filters revoked passports, scope-matches typed profiles, and returns usable/refused lookup states. Solution 019 documents it as a stable host capability bridge rather than a messaging-private helper. |
| P060-013 | Messaging service implementation (compose + outbound queue + Layer 1 Maildir + Layer 2 SQLite + inbox projection + acceptor + Layer 3 fact writes) | done | Node has `messaging-core` and `messaging-service` crates with host capability client, status, inbound accept, outbound enqueue/outbox/retry/process, contact-lookup-result promotion, mailbox/message read endpoints, native EML outbox body storage, canonical inbound JSON Maildir storage with disposable EML sidecar projection, SQLite `PRAGMA user_version` migrations, temporal outbox transaction/event/attempt tables with `outbox` as the public projection, indexed conversation read model using shared `local-relationship-core::route_key`, redacted outbox event snapshots that omit raw recipient handles and subjects, replay-equivalence tests for outbox state, operator temporal diagnostics endpoints for status/redacted events/correlation/replay-check via daemon proxy, signer-derived contact-request/message sender identity, Pseudonym Vault reply-route creation, contact-request dispatch through AD, sender-side lookup against a shared remote Contact Catalog provider, route-key matched reciprocal contact-request auto-accept for already active local contacts, passport lookup promotion, `capability.passport.present` receive-passport handoff, signed message-envelope private-direct delivery, recorded-message lineage refusal, best-effort `agora.vault.put` for recorded messages, kind-specific Layer 3 fact artifacts through `memarium.write`, pending fact replay, retention/crisis/read-flag fact endpoints, revocation-triggered `messaging.passport-revoked.v1`, read/unread projection replay through `messaging.flag.v1`, reindex, and strict Story-010 two-node delivery smoke coverage. Mock-host coverage exercises receiver-side revocation snapshot checks, outbound passport lookup, signer, `artifact.delivery.send`, Agora Vault put, remote Memarium replay, and redacted failure classes. |
| P060-014 | `mailbox.open` notification action target wired into Node UI mailbox view | done | Messaging inbound notifications include `mailbox.open`; daemon marks the action handled through a host-owned no-domain-mutation target, and Node UI exposes message detail at `/admin/messaging/messages/{message_id}`. |
| P060-015 | `/admin/messaging` operator UI surface and `/v1/messaging/status` daemon proxy | done | Daemon proxies `/v1/messaging/status`, contactability draft/options/attest/challenge/redeem/publish, outbound, outbox, outbox process, pending-facts replay, reindex, retry, mailbox, message read/write, and message flag surfaces; Node UI exposes `/admin/messaging` contactability draft/provider controls, compose, status, inbox, read/unread actions, outbox, diagnostics, unknown-recipient warning, and message detail. |
| P060-016 | Recovery: `contacts` membership + issued `messaging-receive@v1` passports persisted in `pseudonym-vault.v1` | done | `messaging-service` mirrors contacts membership records through the daemon host capability `identity.messaging-recovery.mirror`; the daemon validates accepted record kinds and persists them in a durable local recovery mirror table. The local contact store exports/replays a recovery bundle covering local contacts, pairwise mappings, and messaging recovery mirror records, and replay refuses to reactivate `revoked` / `archived` pairwise mappings. The daemon can seal that bundle into `pseudonym-vault.v1`, import/replay it explicitly, and replay the latest root-only sealed local-contact recovery snapshot at startup. Broader receive-passport restoration matrices remain hardening, not missing MVP persistence. |
| P060-017 | Recovery: Layer 2 SQLite index rebuild procedure (replay Layer 3 → walk Maildir → repopulate rows → rebuild FTS5) | done | `messaging-service` exposes `POST /v1/messaging/reindex` and daemon/UI proxies; the implementation attempts remote Memarium fact replay first via `memarium.read`, records remote replay diagnostics (`stage`, `remote/cursor`, `last/error`), degrades to local sources if Memarium is unavailable, replays locally durable Layer 3 fact projections from `pending_facts`, rebuilds outbox rows from native EML files in `maildir/outbox/body/`, walks canonical inbound Maildir JSON, regenerates disposable inbound EML sidecars, repopulates message rows, rebuilds FTS5, and exposes `reindexing`. |
| P060-018 | Compose UI ownership decision (service-embedded HTTP UI vs Node UI surface calling service) | done | MVP Decisions: Node UI owns compose and mailbox screens. |
| P060-019 | Threading model decision (opaque id vs In-Reply-To chain vs richer conversation container) | done | MVP Decisions: optional opaque `thread/id`; replies may use root `message/id`. |
| P060-020 | Body content-type set decision (text/plain + text/markdown + application/json vs adding text/html with sanitization) | done | MVP Decisions: `text/plain`, `text/markdown`, and restricted `application/json`; `text/html` deferred. |
| P060-021 | Body at-rest encryption decision (Maildir bodies plaintext vs sealed by `participant/vault-wrap`) | done | MVP Decisions: ordinary files under node data dir; sealed body profile deferred. |
| P060-022 | Per-class limits enforcement placement (messaging acceptor only vs AD route policy aware) | done | MVP Decisions: coarse AD budgets plus messaging acceptor `limits.*`. |
| P060-023 | Cross-device sync of `read/unread` and other Layer 2 flags | done | Hard-MVP implements read/unread sync through `messaging.flag.v1`, a durable SQLite flag projection, `POST /v1/messaging/messages/{message_id}/flags`, Memarium pending/replay, reindex replay, Node UI controls, and Story-010 strict smoke coverage. Additional flag kinds and live device-state push are post-MVP. |
| P060-024 | Mailbox view rendering ownership (service-rendered fragments vs Node UI server-side render against `/v1/messaging/*`) | done | MVP Decisions: Node UI renders from `/v1/messaging/*`. |
| P060-025 | Attachment handling threshold (inline vs `artifact-store:` ref) | done | MVP Decisions: inline up to 64 KiB; larger bodies use `artifact-store:`. |
| P060-026 | Failed-terminal outbound recovery UX (manual retry vs re-compose) | done | MVP Decisions: unchanged retry keeps `envelope/id`; edits create a new envelope. |
| P060-027 | `receiver/public-handle` policy when passport has `scope.public_handle` or receiver is participant-bound | done | MVP Decisions: optional for admission; absent handle on node-id / non-participant-bound routing-subject delivery routes to the operator mailbox, while participant-bound routes deliver by route ownership and treat public-handle verification as local diagnostic context, not a sender-visible correlation oracle. |
| P060-028 | Layer 3 fact schema shape (generic envelope vs separate schemas) | done | MVP Decisions: separate messaging-owned fact schemas per fact kind; no `messaging.fact.v1` catch-all wire artifact in MVP. |
| P060-029 | `contacts` membership storage boundary vs local-contact row projection | done | MVP Decisions + §8 `contacts` Relationship Class: Solution 032 Local Relationship Layer owns canonical receive-consent membership. Messaging consumes/updates that layer through point host capabilities and no longer keeps `contacts_membership`; local contacts may project it for UX. |
| P060-030 | Retention defaults for Maildir, Layer 2, and Layer 3 | done | MVP Decisions + §9 Recovery and Vault Integration: keep-local / no automatic purge; Layer 2 remains rebuildable; Layer 3 follows Memarium retention plus `messaging.retention-decided.v1`. |
| P060-031 | Recommended implementation slices | done | **Recommended Implementation Slices** defines five thin slices: inbound local accept/store, contacts + passport lookup, outbound queue + AD send, Contact Catalog integration, mailbox UX + recovery. |
| P060-032 | `local-recipient-mailbox.resolve` host capability and inbound mailbox routing contract | done | Daemon endpoint validates `local-recipient-mailbox-resolve.v1`, uses daemon-owned local participant handle ownership records for public-handle → participant mailbox, reports `verified` only for explicit evidence status, keeps address-book contacts as mapped fallback, and falls back to the operator mailbox without a sender-visible oracle. |
| P060-033 | Local contact and contactability bridge for Story-010 | done | Node adds `local-contact.v1` schema-gate import/export validation, local contact labels and metadata, `/v1/local-contacts/resolve`, daemon contactability draft/options/attest/publish endpoints, a Node UI contactability panel, contact-control passport binding at publish time, owner participant binding from the draft route or passport subject, signed `contact-claim.v1` construction, and supervised Contact Catalog admission. |
| P060-034 | Contact attestation acquisition dependency for email/phone control | done | Proposal 061 defines the separate attestation role. Node worktree adds `attestation-core`, `attestation-service`, bundled opt-in `attestation-service` middleware config, `contact-attestation-request.v1` / `contact-attestation-result.v1` schemas and examples, schema-gate validators, `email-attestation` / `phone-attestation` capability ids, local/dev delivery, production SMTP email delivery, SMS webhook delivery, challenge attempt limits, TTL, quotas, and delivery audit. Daemon contactability options now discover trusted/fresh `email-attestation` / `phone-attestation` providers through Seed Directory, expose provider status to Node UI, start challenge/redeem through daemon contactability endpoints, and Story-010 uses that runtime path instead of directly selecting the attestation endpoint. |
| P060-035 | Story-010 two-node acceptance scaffold | done | `node/tools/acceptance/story-010-operator/` contains profile generation, Node A/B daemon launchers, UI launch/stop helpers, a runbook, `story-smoke`, and self-contained `ad-smoke` for the two-node Seed Directory + Attestation Service + Contact Catalog + Messaging topology. Strict `ad-smoke` is also the top-level Contact Catalog E2E gate: it reports provider publish/trust, admission, projection, lookup, provider sync, private lookup mode, and route-set v1 phases while still exercising attestation challenge/redeem, contactability publish with passport-bound signed contact claims and supervised Contact Catalog admission, shared Contact Catalog lookup, contact request delivery, operator accept, route-only or pairwise-nym-constrained `messaging-receive@v1` passport handoff, private-direct `message-envelope.v1` delivery, delivered inbox/outbox state, `messaging.flag.v1` read/unread replay, a second recorded message, Node B Agora Vault storage, public ciphertext lookup by opaque artifact id, and authorized list/get/delete by opaque vault subject. **Current boundary (2026-12-03).** The historical strict pass remains evidence for its pinned source. The current script is set to stop on the explicit V1 terminal result; its recorded-storage phase needs a fresh V2 pass under P104-006 and is not a current green end-to-end gate. |
| P060-036 | `messaging.accept` capability advertisement for messaging-capable nodes | done | Registered in `doc/project/60-solutions/CAPABILITY-REGISTRY.en.md` / `.pl.md` and node `capability` mapping as `app/messaging.accept`. Solution 007 documents it as an application advertisement tied to the canonical `messaging-receive@v1` profile and `privacy = private-direct`; lookup consumers may filter candidates by it, while admission still requires a concrete `messaging-receive` passport and local `contacts` policy. |
| P060-037 | Recorded messaging over generic Agora Vault | done | `message-envelope.v1` has optional `recording`; `agora-vault-entry.v1` and `agora-vault-ref.v1` are schema-gated and mirrored into Node protocol contracts; `messaging-core` validates recorded envelope invariants and lineage policy; `messaging-service` persists recording/vault status in SQLite, refuses replies to known recorded parents when the flag is missing, best-effort stores encrypted message-envelope artifacts through `agora.vault.put`, and retries due `vault.failed-retryable` jobs from the outbox worker; `agora-service` stores encrypted generic vault artifacts, exposes filtered public lookup by opaque `artifact/id`, scoped list/get/delete by opaque `vault/subject`, and rejects plaintext vault entries. P104-006 adds the signed V2 profile and the [S027 retry contract](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#vault-recording-retry). V2 retains an exact prepared ciphertext and separately tracks a possible Vault effect across retries and restore. **Current boundary (2026-12-03).** The generic V1 scaffold is retained for historical verification, but new and queued `dev-key-commitment` jobs end as `vault.failed-terminal` without a PUT. The current recoverable writer and a fresh Story-010 recorded-storage pass belong to P104-006. No authentic historical V1 wrap plus exact KDF/AAD contract has been found, so recoverable V1 reading remains unqualified. |

## Independent local participant tracker — 2026-11-06

[P098's Message someone category](098-alpha-ui.md#9-integration-boundaries-and-delivery-scope)
requires more than the existing operator readiness flow. At the inspected Node
revision, `node:daemon/src/identity_host.rs` resolves `messaging_route_binding`
through `operator_participant_required()` and returns no binding for another
participant. P060-032's legacy operator mailbox fallback is not an independent
participant routing contract. These new tasks do not change earlier `done` claims.

| ID | Item | Status | Dependencies | Deliverable and gate | Consumers (not prerequisites) |
|---|---|---|---|---|---|
| P060-038 | Freeze participant-owned Messaging routes and operations | todo | P007-LP-001; P024-009 | Bind preparation, send, receive, mailbox lookup, route/nym selection, contacts and retained results to the admitted participant and their Vault/keys. Preserve P076 grant/consent and transport rules. Freeze independent-participant API/ownership and migration semantics; a missing participant-owned route has a typed result, never operator fallback. Any historical fallback remains explicitly confined to its legacy profile and cannot cross into an addressed participant mailbox. Freeze bounded participant conversation/operation activity references, retained result status and permitted return links, with owner-local continuation and explicit unknown/expired states. No claim that a compose draft is durable unless the owner retains it. Freeze UI-facing owner facts separately for contact readiness, consent, outbox admission, attempt and receiver confirmation. Permitted action hints bind the exact owner revision/attempt and never grant later execution. Unknown delivery cannot become failed/empty or authorize retry; reuse S027 delivery identity and retained-byte recovery semantics rather than a UI-wide retry state machine. | P060-039; P098-012 |
| P060-039 | Deliver Messaging for an independent local participant | todo | P060-038; P007-LP-002; P024-010; P060-013 | Implement host/service adapters accepting `AdmittedParticipant`, owner-specific route/Vault selection and mailbox/action/result admission. Qualify actual O/P/Q identities through preparation, send/receive, restart, locked/expired/revoked keys and wrong actor/route/recipient references. Prove P can message through P's route without becoming operator; route failure cannot select O's mailbox/key. Retain per-profile evidence and existing operator regressions; P098 owns screen integration. Deliver that activity/status projection from existing owner state; bind continuation/readback to the admitted participant and test pending/lost-reply/expired references. Provide conformance vectors for consent loss, stale action hints, unknown outcome, correlated older success and changed actor/session; retain owner confirmation versus transport success and no automatic resend on UI restoration. | P098-012; P098-014 |
| P060-040 | Review [persona introductions](#persona-introduction) after Alpha | deferred | P112-019, P060-039 | With P058 and S027 test NP12 on two accepted relationships. Reject a transferred introduction and preserve revocation, block and routing rules. No Nymosium dependency for ordinary sends. | P112-023 |

## P076-036 receive-consent handoff

Delegated receive consent uses the strict V2 presentation carrier with an optional
full signed issuance status. Disclosure defaults to omit and requires operator
opt-in per locally owned grant, including empty withdrawal lists. The builder
reads one owner snapshot, neither fetches nor signs, and requires at least 60
seconds of useful validity plus the 65,536-byte canonical carrier budget. Missing,
unusable or oversized attachments are omitted whole. Contact acceptance stays
committed. The host-only authenticated peer handoff preserves the full carrier;
transport delivery is separate from accepted/deferred/refused observation.
Generic AD/reference/batch and ledger paths do not gain support for V2 carriers.
The attachment creates no relationship, consent, delegate, root trust or retry.

P076-037 adds a local three-mode P091 status acquisition decision. When a
receive consent becomes stale, the pending send may request one bounded V2
presentation from the original authenticated contact, then reevaluate current
authority. `scheduled-only` permits scheduled observed-grant queries but asks the
contact only for cached evidence; `no-observed-grant-query` forbids holder queries
and permits at most one presenter query for its own local delegate. S020 owns
status refresh, while signed withdrawal publication retries independently.
Contact connectivity and `full-status` disclosure remain prerequisites; this
does not establish offline delivery. See
[P076-037](076-limited-messaging-grants-decision.md#p076-037-status-acquisition-policy-and-contact-renewal).

### P076-038 qualification checkpoint — 2026-10-28

P076-038 passed five physical policy/role windows, including reversed roles,
with exact recipient envelope/body observations. Queue insertion alone was not
treated as receipt. Child/parent withdrawal and eight role/signal restarts
preserved refusal knowledge. Exact pins and limits are in P076-038 and
`node:docs/audits/ACCEPTANCE-P076-038-2026-10-28.md`; offline delivery and release
readiness remain separate claims.
