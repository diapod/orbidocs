# P042-F2F-001: Direct-copy admission baseline

Based on:

- `doc/project/40-proposals/042-inter-node-artifact-channel.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`
- `doc/project/40-proposals/040-custodial-redelivery-and-tombstones.md`
- `doc/project/40-proposals/065-local-relationship-layer.md`
- `doc/project/60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md`
- `doc/project/60-solutions/023-artifact-delivery/023-artifact-delivery.md`

## Executive summary {#revision-1}

**Design frozen, revision 1, 2026-12-17.** This closes
[P042-F2F-001](../042-inter-node-artifact-channel.md#f2f-tracker) for the optional
[direct-copy profile](../042-inter-node-artifact-channel.md#f2f-publications).
F-01–F-07 fix the admission rules, plan selection, retry and evidence
boundaries, audience and expected results for
[F2F01–F2F10](../042-inter-node-artifact-channel.md#f2f-acceptance).
Changes to these decisions require a new revision.

The freeze leaves the current INAC protocol, executable schemas and
Alpha release gate unchanged. The examples specify test inputs.
P042-F2F-006 owns Schema Gate and P042-F2F-004 owns qualification
on four nodes.

One approval can cover a relay and several consenting contacts. Each gets
an independent attempt. The approval fixes who may learn even the offer
metadata. A peer can receive the same public author bytes without hosting
Agora. The recipient can opt into storage within operator limits
without enabling display.
A sealed deposit has a different transfer digest and reveals no inner ID.

## Context and problem

AD already routes a shared buffer. Today neither a successful stage nor
a generic INAC acceptance proves that the right participant admitted a
local copy under the intended grant. An unauthorized delivery cannot be
undone by deleting the receipt. Close that gap before transferring bytes.

## Frozen design decisions

### F-01. One authorization grammar {#grammar}

Inventory at Node `16e6cbe7e` and Orbidocs `70246cf4`. Compare
[`inac_authorization`](../../../schemas/artifact-delivery-envelope.v1.schema.json)
and [`authorization`](../../../schemas/inac-control.v1.schema.json) under
`$defs` with their copies in `node:protocol/contracts/schemas` and both
typed validators. Numbers are accepted `capability-passport.vN` shapes.
A dash means neither version passes. The last column is the required
common grammar for these fields, including existing non-F2F traffic.

| Mode | AD docs / Node | INAC docs | INAC Node | Rust AD / INAC | Gate |
| --- | --- | --- | --- | --- | --- |
| `invitation-passport` | 1, 2 | 1, 2 | 1, 2 | 1, 2 | 1, 2 |
| `capability-passport` | 1, 2 | 1, 2 | – | 1, 2 | 1, 2 |
| `custody-passport` | – | 1 | – | 1 | 1 |

**Minimal differential input.** In both example directories replace
`delivery/plan` of `private-whisper.artifact-delivery-envelope.json` with
the following object. Copy the target's `inac/authorization` unchanged
into `authorization` of `push-inline.inac-control.json`. Substitute each
mode and version above, keeping all other fields fixed.

```json
{
  "stages": [{
    "stage/id": "peers",
    "mode": "parallel",
    "success/policy": "all",
    "targets": [{
      "selector/kind": "node",
      "node/id": "node:B",
      "inac/authorization": {
        "mode": "custody-passport",
        "passport": {"schema": "capability-passport.v1"}
      }
    }]
  }]
}
```

This deliberately incomplete passport tests shape only. Never send these
bytes. Reject unknown modes, missing passport/schema and unknown versions.
At Schema Gate compare both schema trees, typed AD and INAC validation,
the daemon routes and actual WSS decoding. Record the rejecting layer.
Repeat with real scoped grants, swapped modes, another peer, expired and
withdrawn grants. A shape pass conveys no authority. In particular V2
Messaging consent confers no F2F scope. Keep custody V1 only.

**Offer control.** Start from the unmodified INAC example. Set
`operation` to `offer`, set `artifact.schema` to `f2f-agora-record.v1`
and remove `artifact["bytes/base64url"]`. Both schemas reject it without a
location. Adding `artifact/ref` equal to `digest` passes shape. The
typed offer validator already permits a descriptor alone. For the
reserved classes accept only the location-free offer and inline push
at all gates. Never invent a reference from a digest. Leave ordinary
carrier rules alone. Test both profiles on the same connection.

### F-02. Local admission before transfer {#admission}

An ordinary `agora-record.v1` can reach `agora.record.ingest` at a relay.
The current inbound AD request loses grant context. With an explicit
passport AD can skip the offer, and INAC can accept an allowlisted
peer before validating its V1 passport. A boolean in optional metadata
cannot separate local receipt from relay submission on that path.

Use two reserved values of the INAC artifact descriptor's `schema` on
the peer leg. They select a closed transfer contract over the exact
bytes below. Both use `application/json`. Leave the inner JSON, its
schema field, signature and the relay descriptor untouched. No wrapper,
additional grant mode or per-family send API is required.

| Transfer class | Bytes | Required authority |
| --- | --- | --- |
| `f2f-agora-record.v1` | Exact approved `agora-record.v1` | For readable best effort use `invitation-passport` with `inac-invitation@v1` or `capability-passport` with `inac-push@v1`. A promise requires the custody grant below and separate read authority. |
| `f2f-memarium-blob.v1` | Exact encrypted `memarium-blob.v1` | `custody-passport` with `memarium.custody` and `memarium-custody@v1`. No read authority. |

For a shared AD request, project the approved class **only** on the
bound INAC target. Check egress on both the original and the transfer
descriptor. A separate peer request may use the transfer descriptor
directly. Never infer the class from a node address. Require an exact
receiver registration for each pair of class and content type. Dispatch
both to one admission owner. Reserve these names against wildcard,
generic Flow and relay handlers even if that owner is disabled.

Use remote `inac-direct` only. Exclude local short-circuit delivery,
mailboxes, object pointers, streaming and file-backed handoffs from
this profile before scheduling or uploading anything. A node hosting
both B and Agora still accepts a remote copy for B. A target that
resolves to A itself is ineligible.

1. **Offer.** Reuse authenticated WSS `offer` even with a pre-issued
   grant. Send only the bound descriptor and control data. Use a fresh
   challenge per exchange. The first revision permits bounded inline
   push only. No stream prefix, fetchable reference, key or payload
   before support. Check the smaller inline ceiling of the two ends.
   If the offer itself would disclose too much, stop. A readable
   transfer needs permission to expose the plaintext to B's node
   before transmission, even if B will hide it in the UI. If the
   receiver needs prior proof of the family, a sender hint cannot
   supply it. Refuse when no independent proof is available.
2. **Select.** Bind the authenticated sender to one receiving participant
   through the recipient's existing local grant or contact decision.
   Use an opaque recipient binding agreed for that peer. Refuse an
   ambiguous binding. A prompt may issue a narrow invitation on a
   subsequent matching offer. For a standing grant use its reference
   to resolve the receiver's current authority. Verify the grant and
   the local permission for these terms before reporting readiness.
   If a reference is insufficient, require the scoped passport on
   the authenticated offer or refuse. Never rely on a caller-supplied
   owner ID. Count probes against offer budgets but never consume a
   use or reserve storage on a probe. An F2F prompt cannot create or
   reactivate a contact, even under `contact_creation_after_accept`.
3. **Prove support.** Require a typed answer on the authenticated session
   covering the challenge, both nodes, attempt, recipient binding,
   class, content type, artifact ID, digest, length, grant reference,
   requested and accepted terms, inline limit, fixed attempt deadline
   and reservation expiry. For sealed custody bind the outer `blob/id`
   separately and verify it after transfer.
   B pins that tuple and returns a short-lived reservation reference
   for one push. Expire it on session loss or at the earliest of its
   own deadline, grant expiry and attempt expiry. At equality refuse.
   Bound outstanding reservations per peer and in total. Release them
   on use or expiry.
   A checks B's response against its approval. A generic accept,
   an invitation alone, stripped fields or an old session reply
   cannot qualify. Refuse before payload. No downgrade or implicit offer
   bypass. Pin the authenticated session that returned readiness
   through the actual send. A fresh connection to the same node is
   insufficient. Before any payload leaves A, check that session,
   deadline and current authorization again. If the session changed,
   repeat negotiation on the new session for the same attempt. If
   emission is uncertain, use [readback](#evidence) first.
4. **Push.** Bind the reservation to the push and session. Verify mode,
   capability, signature, peer, operation, exact class in
   `artifact_schemas`, content type, any `artifact_ids`, freshness,
   revocation and transport budgets before general peer policy or
   cached results. Preserve independent rate limits.
   Match the descriptor's `artifact/id` to the artifact constraint.
   Reject wildcard-only peer or class authority. Validate the
   recipient binding independently of the remote node ID.
   Reject malformed authorization instead of dropping it. No allowlist
   or automatic admission shortcut. Recheck the digest and size over
   the actual bytes and validate the expected inner schema. Compare
   the verified family with the approved terms. Reconcile the
   [attempt](#attempt) before charging a use or allocating space.
5. **Commit.** Carry verified bindings to AD as trusted host context.
   Apply the [receiver disposition](../042-inter-node-artifact-channel.md#f2f-disposition)
   and [P040 limits](../040-custodial-redelivery-and-tombstones.md#f2f-limits).
   Pin prompt approval, policy, Flow and target revisions. Recheck at
   commit. Refuse a changed decision or a missed attempt deadline.
   Only the storage owner can commit a claim. Never invoke
   relay ingest, public replication or the public blob default.

For support and readback try the existing correlated INAC frames and
bounded flat `meta` first. Stay within 16 entries, 64 bytes per key
and 512 bytes per string value, including existing entries. Bind
each answer to a fresh challenge and the exact tuple, using a digest
of the agreed encoding if needed. Unknown, incomplete or merely echoed
sender hints prove nothing. Pin encoding, bounds and negative vectors
in P042-F2F-006. If the frame cannot carry this proof, document that
failure before extending it. Keep Messaging's `admission/status` closed.

Require an explicit operation on both reserved offer classes. Only
`prepare` may prompt or reserve. Only `readback` may query an outcome.
Reject missing, unknown or ambiguous selectors before generic offer
handling. Bind the operation to the challenge and verify both peer
and INAC correlations on every response. A stale or unbound response
after a push leaves its outcome unknown.

### F-03. Choose the smallest plan {#plans}

Use the [three existing plan fragments](../042-inter-node-artifact-channel.md#f2f-reuse).
Freeze the [audience](#audience) before exposing any selector to AD.
Apply the following table per compatible set. In every row keep the
same overall egress, storage and retry budgets. A split is decided
before the first send.

| Input | AD handoff | Reason |
| --- | --- | --- |
| Ordinary public bytes, independently releasable to D, B and C | One parallel stage, `all`, with three independently tracked targets if per-target class binding, grants and isolated recovery are proven | One buffer, same classification, content type, deadlines and compatible retries. No `fallback` stage. |
| One unresolved target, different release gate, no proven isolation, or no class projection | Retain D's original request and issue independent eligible peer requests | Hold a dependent offer until its prerequisite is verified. Record skipped recipients even when D succeeds. |
| P035 destination-bound publication | Unchanged singleton per selected SQLite destination or physical Matrix room, plus separately authorized peer delivery | Reuse exact retained author bytes. Keep destination proof, intent key and journal private. |
| B receives sealed custody | Separate request for each fresh encrypted deposit | Only the sender compares the recovered original. Never copy D's digest into this descriptor. |
| Private, embargoed, insufficient evidence, incompatible classification or unsafe disclosure | Refuse that leg before offer | Preserve an independently authorized relay path. No conversion to public or private fallback. |

Start from `FrozenAgoraPublication::public_author` for ordinary records.
A witnessed record needs the corresponding family verification material
and a permitted carrier. Refuse when either is missing. In Whisper,
adding INAC to the current unclassified relay request yields
`classification_missing`. Reuse the producer's public classification
only after successful release and anonymity checks. Never infer release
from `agora-default` or copy the classification of private PEX traffic.
A reserved `whisper-release` stays on its ADC submission path. Do not
relabel its carrier to make a positive rumor fixture.

### F-04. Attempt identity and retries {#attempt}

Keep three identities separate.

- The author owns `record/id`, the signature and the exact approved
  bytes. Compare the digest and length even when the IDs match.
- A keeps its approval and immutable bindings private. Bind its local
  intent to each recipient, target node or relay destination, purpose,
  release rule, representation, digest, size, grant and deadline.
  Keep a separate opaque attempt key per binding. Derive no wire key
  from an audience, shared stage, relay intent or participant ID.
- On the peer leg use a stable, opaque `idempotency/key` for that
  attempt. Use the SHA-256 digest of the transferred bytes as the
  descriptor's `artifact/id`. INAC checks an ID prefixed `sha256:`
  against the whole buffer. Neither `record/id` nor `blob/id` generally
  hashes those bytes. Bind the native ID separately. The two
  peers must not receive a common delivery key. Fresh offer challenges
  and transport correlations never change a retry's identity.

For a prompted invitation pin the exact offered terms first. Seal the
returned grant into the approved attempt before its first push. Never
replace a bound grant on retry. A change of terms needs fresh approval.
The native `inac_offer_key` covers the sender, class, content type,
artifact ID and digest. It omits the recipient, grant, size and attempt.
Never reuse a prompt on that key alone. Keep the opaque binding across
offer, push and recovery.

B scopes the attempt key to the authenticated sender and receiving
owner. Bind the approved descriptor, purpose, grant, terms and fixed
attempt deadline before consulting any generic cache. Bound that
deadline by local policy at first approval. Keep it across reconnects
and restarts. Session, challenge, correlations, operation selector
and short-lived reservation belong to one exchange only. Verify
them afresh without changing the durable binding.
Refuse changes without revealing whether another binding exists.
Serialize the first durable reservation before any debit, including a
single-use invitation. The offer reservation expires with the session.
It cannot erase a durable attempt or authorize its replay.

| Receiver evidence | Recovery under current authority |
| --- | --- |
| Proven no emission or authoritative no effect, no debit and no work in flight | Retry the same target under a fresh offer within the original deadline. |
| Pending or debited, final outcome missing | Reconcile with the storage owner under the original attempt. No second charge, replacement or concurrent write. If the fate remains uncertain, stop. |
| Committed or definitively refused | Return only the authorized historical outcome, even at capacity. No new push or write. A consumed grant alone grants no readback. |
| Missing evidence after restart or restore | Report unknown. Neither a missing row nor timeout proves absence. No automatic replay. |

Use the AD ledger per target. Never split and replay a stage after
possible emission. Require the exact attempt guarantees above or proof
of no effect, no debit and no work in flight. Every retry still needs
current authority. Keep minimal consumption evidence until the grant
can no longer be used, independently of the attempt deadline and claim
lifetime. Refuse an unsupported lifetime before readiness.

### F-05. Evidence and recovery {#evidence}

Use a correlated, authenticated receiver answer bound to the peer's
attempt and descriptor. Distinguish the following facts on both nodes.

| Fact | Minimum evidence | What it establishes |
| --- | --- | --- |
| Transfer | Target transport result | Carrier outcome only. An offer, rate debit, HTTP 2xx or stage success proves no domain effect. |
| Admission | Final owner outcome for the exact attempt and representation | Accepted or refused at that time. A prompt or staging write remains pending. |
| Retention | Owner commit, agreed mode, opaque claim and fixed deadline | A promise only for `committed`. Best effort may rotate earlier. A retry never extends either deadline. |
| Availability | Current authorized readback at that owner and observation time | Present, absent under that claim or unknown. A historical receipt cannot answer a current read. |

After a lost reply use a metadata-only `readback` offer with a fresh
challenge. Preserve the original attempt key, delivery purpose and
binding. Check current authority before lookup. Permit the original
peer to see only its own outcome while B's readback policy allows it.
For absent, mismatched, unsupported or unauthorized queries return
the same unavailable result. Charge only the query budget. Never
prompt, mint a grant, reserve, push or rotate on readback.

At the fixed deadline stop new writes and retries. Keep bounded
outcome evidence through that deadline. Reconcile unfinished work
locally before discarding its guard. A later availability check needs
independent authority over the live claim. Neither a past receipt nor
a missing claim authorizes resubmission. Keep local identities, store
locations, other holds and group membership private.

Use [P035 readback](../035-agora-topic-addressed-record-relay.md#publication-intent-and-destination-readback)
for D separately. Local copies, acknowledgements and direct-source
observations supply neither relay coverage nor a new Whisper source.

### F-06. Audience before resolution {#audience}

1. Use [P065](../065-local-relationship-layer.md#f2f-policy) for the
   selecting participant. Snapshot the approved route expansion,
   membership, subject-to-node evidence, target grants and their bounds.
   Distinguish absent, empty, partially resolved and unavailable groups.
   Never fall back to a configured namesake. Report omissions locally.
2. Before `resolve_targets` collapses equal node keys, compare the full
   bindings in both selector orders. Collapse exact matches only.
   Split distinct recipients or grants sharing a node into independent
   requests with distinct keys if the receiver can distinguish them.
   Otherwise refuse the conflicting legs. Never merge their permissions.
3. Attach each grant after expansion. Use explicit node targets when
   the route cannot retain them. Pin the resolved values through
   dispatch. If the interface resolves again against mutable state,
   submit the checked explicit snapshot. Recheck authority before
   every emission. Removal narrows the set. Addition, substitution and
   rerouting require new approval. B resolves its own consent and
   aggregate limits independently, including across sender devices.

## Trade-offs

An authenticated offer adds a round trip even for a known peer. The
reserved classes keep ordinary relay traffic separate at co-hosted
nodes. The inline limit excludes larger deposits until a stream can
prove the same ordering. A recipient can recognize a public digest
even without a push. If that disclosure is unacceptable, omit the leg.
An authenticated answer is evidence to the requesting node only. It
creates no portable witness, statement of authorship or recall guarantee.

## Failure modes and mitigations

### F-07. Reproducible review inputs {#fixtures}

Combine the three P042 selectors and its static and pure Flow fixtures
with the following **local test data**. This object stays at the harness.
Symbols refer to seeded participants, owner-issued grants and actual
signed buffers. Never use these strings as credentials.

```json
{
  "author": "A",
  "relay": {"agora-default": "D"},
  "groups": {"friends": ["B", "C"]},
  "bindings": [
    {"owner": "B", "node": "node:B", "grant": "gB", "attempt": "b1"},
    {"owner": "C", "node": "node:C", "grant": "gC", "attempt": "c1"}
  ],
  "disposition": "friend-copies",
  "max-seconds": 604800,
  "deadline-seconds": 300,
  "retry": "target-only"
}
```

Use a controlled clock. The send deadline is 300 seconds after approval.
The storage ceiling is independent. Enable scoped outcome readback
for A, then repeat with readback withdrawn. Issue receiver grants
valid through the agreed hold and limit them to A and the transfer class.
For display tests explicitly enable authorized views after admission.
For a forwarded rumor authorize C as a distinct sender at B.
Start with best effort, consent enabled, display off, sufficient capacity,
no relay at B and no rotation. Repeat from clean stores per plan.
For comments and opinions reuse the signed fixtures and sealed handoff
in `node:daemon/src/identity_host/agora_opinion_publication.rs`.
Include a threaded reply and a rating without text. For rumors use the
released output of `node:whisper-intake` with its actual proofs.
Capture the exact bytes once per run before AD. For sealed custody
switch B to a V1 custody passport and generate a fresh encrypted blob
with its own outer ID. Use the same blob for a retry.

For the first positive run set the readable grant's `peer_node_ids`
to A's authenticated node, `artifact_schemas` to the single readable
class and `content_types` to `application/json`. Bind `artifact_ids` to
the buffer digest. Use the existing `inac/push` grant for that class.
At B test the prompted invitation and the pre-issued capability in
separate runs. Bound actual retention by the grant expiry even when
the invitation TTL is shorter than the configured storage ceiling.
Repeat the sealed run with `max_records` set to one and
`max_bytes` equal to the exact blob length. A retry must work at
capacity by reading the original result. A fresh deposit needs
independent authority and room.

**Fixture interpretation, 2026-12-17.** Apply the
[P040 revision 1 permission matrix](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
to the runs above. `inac/push` names the operation. The first positive
run is prompted readable best effort with single-use `inac.invitation`.
The pre-issued readable best-effort run must refuse until `inac.direct-copy` is
registered and parity is proven. Its positive run requires explicit
repeatable consent. Keep a negative registry snapshot thereafter.
Never substitute host-local `inac.push` or fall back to a prompt.
For a positive standing control use committed readable
`memarium.custody` with its own terms, as in the
[P065 isolated probes](../065-local-relationship-layer/f2f-policy-probes.md#consent).
The [successor wire checks](../042-inter-node-artifact-channel.md#f2f-proof)
are separate from this V1 fixture.

**Clock control for F2F02, F2F03 and F2F09.** At second 0 approve a
300-second attempt. Negotiate at 5 with readiness expiring at 20.
At 20 refuse the stale reservation. In another run replace the session
at 6 before sending. Observe no payload on the replacement until a
fresh offer succeeds. In a third run enable rotation before admission,
limit the bucket to one record and use a single-use invitation. B
commits at 10 and loses its reply. Read back at 15 with the invitation
spent. At 30 admit another authorized record in that bucket. At 31
observe historical acceptance of the first copy with no current hold.
In a fresh run with no earlier push, negotiate again at 299. At 300
refuse the push even if the session and grant are still valid. No
probe, restart or retry moves the attempt or retention deadline.

| [P042 vector](../042-inter-node-artifact-channel.md#f2f-acceptance) | Change to the fixture | Oracle |
| --- | --- | --- |
| F2F01 | Group, explicit, named. Repeat with a P035 journal and with no classification on the INAC leg. | Equal authorized bindings. One shared call when compatible. Singleton publication plus peer calls for P035. Missing classification blocks peer egress. |
| F2F02 | Make D refuse, then time out. Separately let D succeed, lose B's reply after commit and restart A. Strip or change the readback selector. | Read back B without repeating D or C. Missing or invalid selectors cannot trigger prompts. A denied lookup or unresolved write stays unknown. |
| F2F03 | Compare both dispositions. Add Agora at B, then use a legacy peer with an allowlist, wildcard handler or plain accept. Try an unbound push, a local target, a small file-backed body and one byte over the inline limit. | One private effect only on a verified path. No legacy payload, local shortcut, stream prefix or fetch token. No relay effect. |
| F2F04 | Add B twice. Map C to B's node with a different grant. Reverse selectors. Change membership between approval and dispatch. Repeat a prompt with automatic contact creation enabled. | Collapse duplicates. Separate owner-bound attempts or symmetric refusal on conflict. No wider audience, contact creation or reactivation. |
| F2F05 | Deliver via B's direct path and D in either order. Alter the signature. Try the old digest, then a fresh authorized attempt with the recomputed digest. | Reject the first at transfer verification and the second at author verification. One verified entry with independent origins survives. |
| F2F06 | Replace B's grant with custody V1. Repeat with V2, a clear blob, swapped purpose and a second independent deposit. | Only authorized sealed bytes survive. Separate outer IDs. No public target, display or readable fallback. |
| F2F07 | Remove D's copy under policy, then return an unqualified 404. | Preserve scoped removal evidence and any authorized local hold. No automatic repost. |
| F2F08 | Forward one rumor via C as well. Withdraw its influence. | No weight from delivery. Count one authorized source until withdrawal. A retry cannot restore it. |
| F2F09 | Fill B's allowance, race senders, crash after debit and before storage, revoke before commit and replay a rotated claim. | No excess inventory, extra debit or resurrection. Reconcile pending work before retry. Old outcome and current availability remain distinct. |
| F2F10 | Substitute unreleased bytes, then a public record that forbids identifiable delivery. | Zero direct offers, including probes. Only independently authorized paths survive. |

## Checks after the design freeze

- **P042-F2F-006.** Measure support and readback frames with existing
  adapter metadata at maximum field lengths. Record the smallest
  failing input before extending the encoding.
- **P042-F2F-003.** Demonstrate that target bindings and the retry
  ledger isolate peer attempts through an interrupted shared stage.
  Until demonstrated, use independent calls. If even those cannot
  isolate attempts, refuse.

## Next actions and implementation checkpoints {#owners}

Keep each failing input with its observed layer and the smallest owner
that can supply the missing guarantee. These are source observations
and design gates. Run the four-node suite for qualification.

| Node source at the reviewed revision | Minimal probe and gap | Task |
| --- | --- | --- |
| `artifact-delivery-core/src/lib.rs`, `inac-core/src/lib.rs`, `daemon/src/endpoint_routes` | Run the [six shapes](#grammar). Passes differ by validation boundary. | P042-F2F-006 |
| `ad-host/src/transport.rs`, `inac-host/src/lib.rs` | Supply a passport, then malformed authorization and an allowlisted sender. The current path can skip the offer, drop an invalid field or return early. | P042-F2F-006, P042-F2F-002 |
| `ad-host/src/lib.rs`, `daemon/src/peer_runtime_host.rs` | Replace the session between offer and push. The current `PeerSender` selects a worker by node. Even `send_on_established_session` alone cannot pin the session generation. | P042-F2F-006, P042-F2F-003 |
| `inac-host/src/lib.rs` | Replay a spent invitation or custody debit across cleanup. Consumption rows can expire after 30 days. Prove coverage for the whole grant or bound the grant. Test the optional contact write on repeated acceptance. | P040-F2F-001, P042-F2F-002, P065-F2F-002 |
| `ad-host/src/acceptors.rs`, `artifact-delivery/src/lib.rs` | Submit native Agora bytes without a relay. Existing ingest needs a relay. A cached result can precede the acceptor. | P042-F2F-005, P042-F2F-002 |
| `artifact-delivery-core/src/lib.rs`, `daemon/src/artifact_delivery_bindings.rs` | Resolve two grants on one node or a partly unroutable group. Resolution can collapse or omit a recipient. | P065-F2F-001 design, P065-F2F-003 probes, P042-F2F-003 integration |
| `ad-host/src/agora`, `whisper-intake/src/lib.rs` | Add a peer to destination-bound publication or unclassified public output. Preserve the journal and classification checks. | P042-F2F-003 |
| `artifact-delivery/src/lib.rs`, `ad-host/src/transport.rs` | Interrupt a parallel stage after D succeeds. Stage retry and a shared delivery/stage key give no per-recipient proof. | P042-F2F-003, P042-F2F-004 |
