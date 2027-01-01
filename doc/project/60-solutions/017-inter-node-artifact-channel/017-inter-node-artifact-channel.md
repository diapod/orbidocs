# Inter-Node Artifact Channel (INAC)

INAC is the planned peer-to-peer artifact exchange surface for moving
byte-identical Orbiplex artifacts between nodes without publishing them through
a public substrate.

It is layered above authenticated peer sessions and parallel to Agora, but the
component-facing delivery abstraction belongs to Artifact Delivery:

- Agora is topic-addressed public or semi-public relay.
- Artifact Delivery is the host-owned delivery and admission plane.
- INAC is the private/direct node-to-node transport adapter under that plane.
- Memarium remains the local custody store.

Implementation boundary: the `ad-host` in-process composer may ask for delivery
through INAC through its consumer-side `PeerSender` trait, and inbound INAC
frames enter AD through an `InacAdmissionBridge`. `ad-host` still does not own
WSS sockets, peer sessions, INAC authorization, invitation ledger state, or
offer/push semantics. Those remain the responsibility of the peer runtime /
INAC host side of the node.

The current solution status is **partial / MVP scaffold**. Proposal 042 defines
the semantic contract; the implementation guideline in this directory
decomposes the work into schemas, peer-message registration, authorization,
binary streaming, and storage integration.

Implemented now:

- `inac-control.v1` as the transport-neutral control frame for `offer`,
  `request`, `push`, and response/refusal operations.
- `memarium-blob.v1` synchronized into the node schema gate as a transferable
  signed artifact envelope.
- `node/inac-core` for pure DTOs, operation validation, refusal vocabulary,
  inline payload ceiling, and byte identity checks.
- `node/inac-runtime` for an explicit artifact handler registry and fail-closed
  dispatch semantics.
  Local outbound allows are deny-by-default: empty `operations` or `schemas`
  sets do not mean wildcard authority.
- `node/inac-handlers` as the daemon composition point for future concrete
  handlers (`agora-record.v1`, `memarium-blob.v1`, middleware-owned kinds).
- Daemon host/operator surface:
  `POST /v1/host/capabilities/inac.offer`,
  `POST /v1/host/capabilities/inac.request`,
  `POST /v1/host/capabilities/inac.push`, and `GET /v1/inac/status`.
- `msg = "inac.v1"` registered in the daemon peer-message chain for WSS
  sessions. Artifact Delivery remote `inac-direct` targets use this path, and
  received `push` frames feed the shared Artifact Delivery inbound admission
  registry instead of a parallel INAC-specific dispatch table.
- Node endpoint dials enforce endpoint certificate evidence when discovery has
  it. Seed Directory node resolution can fetch `node-address-attestation.v1`,
  copy the selected `endpoint/certificate` fingerprint into the daemon's peer
  endpoint evidence companion, and the peer supervisor then carries that
  fingerprint into the concrete dial candidate. Static seed pins remain a
  bootstrap shortcut; attested endpoint evidence wins when both are present.
  Stale or expired attestations are ignored before they can become dial pins.
- The daemon exposes peer supervisor endpoint-evidence diagnostics for operator
  inspection. Fresh evidence can feed direct INAC delivery; usable/stale/dead
  evidence remains a discovery or troubleshooting hint and does not become a
  direct delivery target without fresh verification.
- Story-005 private/direct Whisper is wired as the first concrete vertical
  consumer of `AD -> inac-direct`: the sender produces a signed private
  `agora-record.v1` artifact, Artifact Delivery routes it to the configured
  peer, and the receiver feeds the push into the shared AD admission path.

## Based On

- [Proposal 042: Inter-Node Artifact Channel](../../40-proposals/042-inter-node-artifact-channel.md)
- [INAC implementation guidelines](017-inter-node-artifact-channel-impl.md)
- [Agora relay implementation notes](../008-agora/008-agora-topic-addressed-relay-impl.md)
- [Whisper solution](../011-whisper/011-whisper.md)

## Responsibilities

- Exchange artifact offers, requests, pushes, and refusals over authenticated
  peer sessions.
- Keep artifact envelopes byte-identical across transfer and storage.
- Reuse existing authority surfaces such as capability passports,
  invitation/custody passports, and attestation-gate style verification.
- Feed received artifacts into the host-owned Artifact Delivery inbound
  admission path, which dispatches to exactly one authoritative acceptor.
- Keep large payload bytes out of the main JSON control frame by using
  session-scoped, content-addressed stream chunks. The current stream path
  prefers `inac.stream.chunk.binary.v1` with per-chunk digest/offset/size
  validation, rejects a single decoded chunk above 8 MiB before file append,
  and retains the JSON/base64url chunk shape as compatibility
  fallback.

## Status

Partial / MVP scaffold.

The schema-gated control plane, local runtime skeleton, and WSS peer-message
transport are implemented. The runtime intentionally fails closed when no
authoritative handler is registered for an artifact kind. `push` requires
exactly one payload location (`bytes/base64url`, `artifact/ref`, or
`artifact/href`). The first remote path is inline-first over WSS peer messages;
referenced payloads can be resolved before admission through Artifact Delivery's
resolver registry, with `artifact-store:` as the first production resolver.
Direct component calls to `inac.*` host capabilities are governed by INAC
outbound allowlists; Artifact Delivery routes that happen to use `inac-direct`
are governed by Artifact Delivery outbound allowlists. Matrix mailbox transport
is now the first store-and-forward fallback: it carries the same authorization
proof as WSS, seals plaintext payloads as `artifact-mailbox-sealed.v1` before
posting to Matrix, chunks sealed payloads as `artifact-mailbox-chunk.v1` when a
single Matrix event would exceed the configured mailbox event byte limit, and
feeds the unsealed frame through the same receiver-side authorization and
Artifact Delivery admission path. Matrix remains a carrier, not an authority.
WSS stream chunks are implemented for payloads above the inline ceiling; senders
prefer `inac.stream.chunk.binary.v1` and receivers keep the JSON/base64url chunk
carrier as a fail-closed compatibility path.
Receiver-side WSS
`push` authorization now has a first production gate: without an explicit
profile allowlist the frame must carry an inline `capability-passport.v1` under
`authorization`. Invitation passports (`capability_id = "inac.invitation"`),
general INAC push passports (`inac-push@v1`), and Memarium custody passports
(`capability_id = "memarium.custody"`, profile `memarium-custody@v1`) all pass
through the shared capability-binding authorization path before Artifact Delivery
admission. Rejected transfers are written to a local INAC transfer ledger before
Artifact Delivery admission. Passport authorization fails closed when the
receiver has no current revocation view source; the WSS peer identity still
authenticates the transport session, while the passport only authorizes that
verified peer to present a specific artifact push.

P076 bounded grants add `capability-passport.v2` children: a single-use
`inac.invitation` consent for one peer, schema and artifact id, and a
request-specific `messaging-receive` consent. Both ride as
`invitation-passport` or `capability-passport` authorization; custody remains
V1. The receiving host verifies the complete proof, its parent status and the
actual signing participant at every admission. A delegated invitation never
becomes a standing transport contact: accepting it creates no INAC contact,
so later pushes need their own current consent and a parent or child
withdrawal cannot be bypassed by an earlier approval. If such an invitation
lapses unused, a re-offer returns to explicit approval as a new durable decision
generation. Notification identity and issuance idempotency bind that generation;
a stale notification cannot approve or reject a newer decision.
The 2026-10-18 clean-source P076-031 gate records both ordinary-participant
directions using these admission modes, independent consents, child withdrawal
and parent cascade. Signed public evidence is retained at
`node:docs/evidence/limited-messaging/2026-10-17-receive-inac/README.md`;
this HTML/API gate does not claim MSG-ONB-007/008 browser qualification.

**Whisper A, DOK-11 candidate.** Under [P015-018](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#selection)
each offered reply belongs to the enrolled participant. Recheck that
binding with the pending notification, generation, parent and child
inside the appropriate writer. A committed child alone cannot accept
an offer. Return only the exact authorized passport on a matching offer.
A stop before push denies admission. Exercise both orders and restart
in BM06 and BM07. The generic operator queue grants no such approval.
For a child issued before a lost INAC write, compare the exact pending
generation again under the writer. Require proven unused expiry.
For approval without a child require step expiry and a terminal
non-signing fence across all parents. In both cases check that no
acceptance or consumption occurred and require fresh approval.
Defer on uncertainty. Replacing the parent
alone gives no second signature. Check single-child withdrawal in both
orders and the BM08 retention bound on the offering side.

Baseline Artifact Delivery acceptors are now present for the two INAC baseline
artifact kinds. `agora-record.v1` is verified and re-ingested through the local
Agora service when available; absence of local Agora is an explicit handler
unavailable condition, not an implicit Memarium fallback. `memarium-blob.v1` is
verified as a Memarium blob envelope and stored through Memarium as an accepted
custody fact. The baseline acceptor requires an explicit
`signature.key/public`, rejects delegated blob signatures for now, and accepts
only encrypted/opaque custody envelopes. Plaintext/private blob custody remains
fail-closed unless a future explicit policy enables it. The daemon selects
a permitted space via `artifact_delivery_acceptors.memarium_blob_custody`
as described in [S023](../023-artifact-delivery/023-artifact-delivery.md).

For streamed payloads, the receiver writes chunks to
`<data-dir>/storage/artifact-delivery/streams/`, verifies declared size,
offsets, per-chunk digest where present, and final `sha256:*` artifact digest
before the final `push` enters Artifact Delivery admission, and removes
temporary state after completed admission, startup cleanup, or a bounded
stale-stream TTL. Malformed, interrupted, offset-mismatched, or
digest-mismatched streams do not invoke domain acceptors.

Inbound INAC budgets are receiver-side policy: they match remote node id,
operation, artifact schema, and optional content type, then refuse before
Artifact Delivery admission or notification creation. Refusals such as
`payload-too-large`, `rate-limited`, and `quota-exceeded` are local transfer
decisions, not public protocol judgments. A per-minute limit of zero is an
explicit `policy-denied` deny rule. Active pending offers are also bounded per
remote node before notification creation, so unsolicited `offer` cannot be used
as an unbounded local queue.

Invitation delivery and acceptance now uses the generic user/operator
notification queue. An unsolicited `offer` that passes schema, size, and budget
checks creates a local pending offer plus an operator notification with
host-owned `inac.invitation.accept` and `inac.invitation.reject` action refs.
Accepting issues a narrow `inac.invitation` passport and returns it on the next
matching `offer`; rejecting records the local decision without minting
authority. This notification flow is a local UX that issues a passport; it is
not a second INAC authority system and does not replace Artifact Delivery
admission. The receiver-issued invitation passport TTL is daemon policy
(`inac_peer_transport.invitation_passport_ttl_seconds`,
default 3600 seconds). Repeating `Accept` after the offer is already accepted
is idempotent and does not issue a replacement passport.

## Proposed direct publication copies {#f2f-copies}

[P042-F2F-002](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#scope)
keeps the existing WSS offer, push and AD admission path. Prove the
receiver supports the approved local-copy purpose before transfer.
Neither a session nor a general peer allowlist grants custody. Preserve
ordinary relay admission and reject ambiguous dispatch. F2F03 must show
local retention without a relay and no relay side effect with one.
F2F06 exercises encrypted custody independently.

Apply the [P065 peer checks](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#peer)
on the authenticated operation. An operator binding alone cannot
identify a sender on a shared node. In F2F04 change the sender while
keeping the caller node and offer descriptor fixed. Refuse before
returning readiness or an earlier result. Keep contact decisions
and class lists at the host.
Repeat the [P065-F2F-003 substitutions](../../40-proposals/065-local-relationship-layer/f2f-policy-probes.md#peer)
on real sessions at P042-F2F-002. A recorded AD handoff cannot prove
the adapter performed the offer. Even with a supplied authorization,
require a fresh bound challenge before payload. Leave ordinary
traffic unchanged.

For [P042 successor negotiation](../../40-proposals/042-inter-node-artifact-channel.md#f2f-proof)
verify the personal proof under P024-F2F-002 on the authenticated
session before prompting or consulting a previous outcome. Bind the
issued grant on the subsequent offer. Check the exact challenge and
purpose even on a reused connection. Expire proof references on session
loss. A verified peer node cannot stand in for its participant.

The [P042-F2F-006 wire probe plan, revision 1](../../40-proposals/042-inter-node-artifact-channel/f2f-wire-probes.md#revision-1)
is frozen. Node results for the authenticated exchange remain open.
At the [FW03 negotiation boundary](../../40-proposals/042-inter-node-artifact-channel/f2f-wire-probes.md#fw03)
check the prompt, grant-bound readiness and push separately. Repeat
[FW05](../../40-proposals/042-inter-node-artifact-channel/f2f-wire-probes.md#fw05)
on a replacement connection. Carry only the verified binding into AD.
For [FW07](../../40-proposals/042-inter-node-artifact-channel/f2f-wire-probes.md#fw07)
apply caller, operation and owner checks before any cached answer.
Returning a historical result must never invoke an ingest handler.

At the [P042-F2F-005 boundary](../../40-proposals/042-inter-node-artifact-channel/f2f-disposition-probes.md#binding)
compare the verified output of FW03, FW05 and FW07 with the local
inputs to FD03, FD04, FD07 and FD09. Keep session challenges out of
the durable attempt identity. A fresh challenge cannot renew a
deadline or approve a different recipient.

For [FI04 and FI05](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#fi04)
repeat on a live connection with real grants. Check the generation
at emission and validate the personal proof at each operation.
For [FI09](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#fi09)
drop a bound reply after commit. Require fresh proof for each
metadata query and no automatic second push.

At Node `16e6cbe7e`, `node:ad-host/src/transport.rs` can use an
opaque request key as the legacy artifact ID and derive standard
push keys from delivery and stage IDs. At P042-F2F-006 check the
[F2F identity rules](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#attempt)
on the frames themselves. Repeat at live integration. For identical
readable bytes sent to B and C expect the same transfer digest as
`artifact/id` and distinct opaque attempt keys, stable on retry.
Never infer this from a successful AD handoff.

Apply the [P042 class and support rules](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#admission)
to both prompted invitations and pre-issued grants. Reuse
`inac_peer_transport.inbound_budgets` for early size and rate checks.
A passport push without a verified offer is a negative F2F03 control.
Test stale replies, plain accepts and a missing reservation. No bytes
or fetch handle leave A on unsupported paths. Keep F2F prompts
independent of `contact_creation_after_accept`. Use committed readable
custody as the standing positive control. Refuse pre-issued readable
best effort until [registration and parity](../../40-proposals/072-capability-registry.md#f2f-consent).
Every admission requires the [receiver disposition](../../40-proposals/042-inter-node-artifact-channel.md#f2f-disposition)
and inventory check at admission. In F2F09 verify that two device
routes for one contact share the same local allowance. Preserve
passport consumption independently of storage release. A transfer
debit may precede domain refusal. It proves neither admission nor a
live hold. Bind a durable attempt before any debit. Check that ledger
cleanup cannot free a use under a still-valid grant. Check the hold
duration at the storage owner independently.

For F2F02 reconcile by [authorized readback](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#evidence)
without pushing again. Reject missing operation selectors before
invitation handling. Reuse correlation and ledger patterns below.
The Messaging status operation remains exclusive to Messaging.

For [P040 grant accounting](../../40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#debit)
reserve durably before invoking any consuming check for these classes.
One admission owner verifies the grant and the authenticated recipient
even on trusted connections. The [return path](../../40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return)
requires fresh reverse authority. The ordinary AD-backed INAC
`request` handler currently refuses lookup. For each recovery push
verify the signed invitation and private request binding before
generic admission. The retrieval payload alone proves no authority.
Test concurrent retries and loss of either reply. Never let a status
query fetch bytes.

## Planned Messaging Admission Reconciliation {#messaging-admission-reconciliation}

The [S027-009 tracker](../027-messaging-middleware/027-messaging-middleware.md#consent-loss-recovery-tracker)
owns the contract and implementation gates for this continuation. The INAC/AD
implementation extends the transfer ledger with required pre-effect reservations
and durable outcomes bound to authenticated peer, generation idempotency key
and attempt-envelope digest. A raw transfer ID is not globally unique authority.
Reservation failure precedes single-use consent consumption and acceptor effects;
failed finalization after domain admission remains reconcilable. Messaging, not
the ledger or carrier, determines whether the message was admitted.

The local continuity marker binds the enrolled SQLite ledger to its database
identity. Losing that database leaves protected admission and historical
readback unavailable, including across startup. Restoring the enrolled database
recovers the ledger, and independent mailbox reads remain available throughout.

INAC holds an opaque reservation token for each push. The local Messaging owner
checks it before admission and returns a durable fact for that exact push.
INAC retains a positive result through GC while owner acknowledgement is
outstanding. On restart, the Messaging worker replays committed facts over the
authenticated local settlement capability. It persists the acknowledged
finalization floor before releasing INAC's hold. A working historical read may
include a support declaration observed from the complete local Messaging
journal. This attributes continuity to the journal owner independently of
whether the query matches a retained attempt. WSS acceptance remains tracked in
S027.

`admission-status` / `admission-status-result` expose a bounded exact-attempt read
through the `artifact.delivery.reconcile` host port. Authenticate and
scope before disclosure; return known outcome, `unknown`, or read unavailability.
Absent, foreign-peer and mismatched-digest lookups share the same `unknown` shape
and code. No body, consent consumption or acceptor invocation occurs; current
receive consent is not needed to read one's own historical attempt. Replies are
at most 4 KiB under existing INAC budgets. Authenticated
`messaging-admission-identity.v1` support must cover the relevant deduplication
window before uncertain retry; an unsupported peer or a JSON label does not suffice.
This session-bound read adds no signing key or portable time receipt.
`support/only` uses the same authenticated operation with a separate budget
bucket. It checks the receiver's current support without looking up the queried
attempt. A usable response carries `unknown` and the current support declaration.

Preserve `RefusalCode`, `retryable` and `retry_after_ms` into AD status. Map private
Messaging consent reasons to `recipient-consent-required` before transmission,
without collapsing ledger/proof unavailability into refusal. Startup cleanup and
GC must obey the [Messaging retention profile](../027-messaging-middleware/027-messaging-middleware.md#retention-and-failure-boundaries),
including its 31-day floor and capacity refusal, without changing unrelated INAC
families' guarantees. Existing transport and completed acceptance scopes remain intact.

## Related Schemas

Planned additional consumers are indexed in
[S023's profile map](../023-artifact-delivery/023-artifact-delivery.md#planned-consumer-profiles-and-single-source-trackers).
Nym exchange, Memarium replication, descriptors/templates and alliance artifacts
reuse INAC through AD, with their own independently authorized domain acceptors;
they do not add INAC message families for each application or move domain policy
into the carrier. Their tracker gates establish future integration evidence, not
an extension of today's completion claim. Anon's privacy profile separately
determines whether INAC is suitable for any hop; authenticated private transfer
alone is not an anonymity guarantee.

- `agora-record.v1`
- `memarium-blob.v1`
- `inac-control.v1`
- `capability-passport.v1`
- `node-address-attestation.v1`

## Related Solutions

- [Artifact Delivery](../023-artifact-delivery/023-artifact-delivery.md)
