# Proposal 040: Custodial Redelivery and Tombstones for Agora Records

Based on:
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/026-resource-opinions-and-discussion-surfaces.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`
- `doc/project/40-proposals/036-memarium.md`
- `doc/project/50-requirements/requirements-014-resource-opinions.md`

## Status

Draft

## Date

2026-04-17

## Executive Summary

Agora records are byte-identical, content-addressed, and self-verifying
(proposal 035, requirements-014 FR-009/FR-010/NFR-004). Memarium (proposal
036) is the local organ that preserves what should not disappear, including
the participant's own published artifacts in their original envelope form.
Together they make a simple redelivery pattern possible: if a remote Agora
loses a record, a custodian with current redistribution authority can
re-ship the identical envelope without re-signing. Content-addressed
deduplication preserves the same `record/id`.

What is missing is the **contract** around that pattern:

1. the sovereign right of a remote relay operator to refuse old artifacts
   under current policy, independent of the fact that they were once
   accepted,
2. a protocol-level distinction between "lost" and "removed by policy" on
   readback, so custodians do not hammer a relay that has deliberately
   forgotten,
3. an explicit custody request/response flow so that participants can place
   copies of their own artifacts with other nodes under mutually agreed
   limits, backed by a capability passport,
4. sensible defaults (indefinite self-custody of one's own opinions by the
   local memarium) that do not require operator configuration for the MVP
   path,
5. anti-storm protections on the sondage side: backoff, authenticated batch
   listings, and cheap digests for "do you still hold my stuff" probes,
6. a clear statement that republication is publicly observable via
   `relay/received-at` divergence and that this is a feature, not a leak.

This proposal freezes those six pieces as one contract family so that the
Agora substrate and Memarium organ compose into a resilient, sovereign,
and non-abusive redelivery fabric.

## Context and Problem Statement

Proposal 035 already gives Agora records the cryptographic properties that
make redelivery safe:

- the envelope is signed in the `agora.record.v1` domain over canonical JCS
  bytes that include `content`; no relay can silently rewrite a stored
  record without breaking verification,
- `record/id = sha256(canonical-bytes)` is globally stable, so the same
  artifact arriving at the same relay twice is idempotent (requirements-014
  FR-010),
- `relay/received-at` and `relay/id` are explicitly pruned from the signed
  bytes so that hop-local metadata does not invalidate the author's
  signature.

Proposal 036 gives Memarium the role of the participant's local authoritative
archive, including a first-class relationship to Agora ("an Agora client may
record outbound submissions and their synchronization status as local
Memarium facts").

What the current contracts do not say:

- what a remote relay returns on `GET /v1/agora/records/{id}` when it once
  had the record and no longer does, beyond a generic `404`,
- under what authority a participant's node may push old artifacts to a
  third-party relay,
- how custodian relationships are negotiated and proven,
- how a custodian checks liveness at scale without flooding,
- how much of this is automatic and how much is operator-configured.

The absence of those answers invites two failure modes:

- **custody by accident**: nodes silently reshipping forever, with no
  consent from the receiving operator,
- **opportunistic cenzura laundering**: nodes unable to distinguish "I lost
  your data, please resend" from "I removed it by policy, stop pushing",
  and therefore unable to react correctly to either.

This proposal closes both by making the contract explicit.

## Goals

- Affirm operator sovereignty over acceptance decisions, including over
  artifacts previously accepted.
- Freeze a tombstone vocabulary on the Agora readback surface.
- Define a custody negotiation flow anchored in `capability-passport.v1`.
- State sensible defaults for self-custody of the participant's own
  artifacts in their local Memarium.
- Freeze anti-storm primitives (backoff, authenticated listing, count,
  checksum) to bound the load of redelivery sondage.
- State explicitly that hop-local `relay/received-at` divergence is an
  observable, intentional feature.

## Non-Goals

- This proposal does not define cross-relay gossip or automatic
  anti-entropy between relays. Custody is a participant-driven pattern;
  relay-to-relay replication is out of scope.
- This proposal does not define new content schemas for opinions or other
  record kinds. It operates at the Agora substrate layer only.
- This proposal does not freeze quotas, billing, or economic settlement for
  custody. It only freezes the *consent* surface; economic terms are the
  operator's business.
- This proposal does not define search, ranking, or discovery over
  custodied archives.

## Decision

### 1. Operator Sovereignty over Acceptance

A remote Agora MUST treat every ingest — including an ingest of an
envelope it once held and lost — as a fresh policy decision against its
**current** configuration. Past acceptance does not bind future acceptance.

Concretely:

- an operator MAY refuse redelivery because the relay is at capacity,
  because retention for the topic has been shortened, because the author
  is no longer in scope, or for any other reason consistent with its
  public policy,
- refusal MUST surface through the already-defined ingest error channel
  with a machine-readable reason (see §2 for the readback-side
  counterpart),
- a refusing relay MUST NOT be considered "faulty" by custodians; refusal
  is a first-class valid outcome. A custodian that refuses to accept
  refusal is the abuser in this relationship, not the refusing relay.

This is the substrate counterpart of the node sovereignty principle:
a node cannot be compelled to hold what its operator no longer wishes to
hold, even if it once did.

### 2. Tombstones on Readback

On `GET /v1/agora/records/{record/id}` a relay MUST distinguish four
cases:

| Case | HTTP | Body |
|---|---|---|
| record is present and unchanged | `200 OK` | byte-identical envelope |
| relay has no knowledge of this `record/id` (never held it) | `404 Not Found` | `{"error":"record_unknown"}` |
| relay held this `record/id` and no longer does | `410 Gone` | tombstone JSON (below) |
| relay cannot answer right now (transient) | `5xx` | operator-defined |

Tombstone body (on `410 Gone`):

```json
{
  "error": "record_gone",
  "record/id": "sha256:...",
  "reason": "retention_expired",
  "policy_ref": "...optional..."
}
```

The `reason` field MUST be one of the following stable values:

- `retention_expired` — the record aged out under the topic's retention
  policy,
- `removed_by_policy` — the operator removed it under a moderation,
  legal, or compliance rule,
- `storage_lost` — the relay suffered data loss and acknowledges the gap,
- `superseded` — the record was withdrawn by a higher-layer semantic
  (reserved for future use; not required by MVP).

Custodian reaction matrix:

| Reason | Custodian SHOULD |
|---|---|
| `storage_lost` | re-ship (unless refused under §1) |
| `retention_expired` | do not re-ship; the operator declared the artifact out of scope |
| `removed_by_policy` | do not re-ship; treat as operator decision |
| `superseded` | do not re-ship raw; higher-layer semantics apply |
| `record_unknown` (404) | re-ship if this relay is still an intended destination |
| transient 5xx | retry with backoff; do not treat as gone |

A relay MAY choose not to distinguish `storage_lost` from
`retention_expired` if it considers that privacy-sensitive; in that case it
MUST return `removed_by_policy` as the catch-all, which correctly suppresses
redelivery. The absence of `storage_lost` is always safe for the operator.

### 3. Custody Protocol

A participant's node MAY request that another node hold a copy of some
subset of its memarium artifacts. The flow is:

1. **CustodyRequest** — the requesting node sends, on behalf of its
   participant, a signed request containing:
   - `participant_id` (the author / subject of custody),
   - `scope` (e.g. `"own-agora-records"`, or a topic/author filter),
   - optional `max_bytes` the requester is asking for,
   - optional `max_records`,
   - optional `duration` (ask-for-how-long).
2. **CustodyResponse** — the receiving node answers with `accept` or
   `decline`. An `accept` MUST include a `capability-passport.v1` (proposal
   024) bearing a dedicated `capability_id = "memarium.custody"` whose
   scope encodes the **actually granted** limits (which MAY be lower than
   asked), the counterparty node id, and expiry. The passport is the
   receiver's signed, verifiable consent — the receiver cannot later claim
   "I never agreed" without repudiating their own key.
   The current INAC/Artifact Delivery implementation recognizes this as
   profile `memarium-custody@v1`, enforces peer/schema/content-type scope plus
   transport limits (`max_bytes`, `max_records`) before domain admission, and
   records durable `max_records` consumption in the receiver's INAC ledger.
3. **Transfer** — the requester ships envelopes addressed by their
   `record/id`, either directly to the custodian's ingest surface (for
   Agora-native records) or via a memarium-to-memarium transfer endpoint
   (for memarium-native blobs). Transfers beyond the granted limits MUST
   be refused by the custodian.
4. **Renewal / Revocation** — either side MAY terminate: the custodian
   by letting the passport expire or revoking it through the passport
   revocation channel, the requester by simply stopping to rely on the
   custodian (no artifact push is required to "leave").

Encryption rule:

- content that was encrypted in memarium MUST be transferred in its
  encrypted form and stored as such; the custodian is a byte custodian,
  not a reader,
- content that was plaintext in memarium MAY be transferred in plaintext
  and stored as such,
- the current baseline INAC `memarium-blob.v1` acceptor is stricter than the
  general protocol permission: plaintext/private custody is fail-closed unless
  a future explicit policy enables it,
- the custody passport does not grant read access to encrypted payloads;
  read rights are a separate capability on a separate key path.

Multiple-custody is explicit:

- a participant MAY hold many custody passports from many custodians over
  overlapping scopes,
- each custodian acts independently; there is no coordination requirement
  between them,
- `record/id` identifies the logical record. For byte-exact custody
  verify the transfer digest and signature too. Independent sealed
  deposits of the same record can have different outer bytes.

#### Direct copies under a receiver's policy {#f2f-custody}

**[Permission design frozen, revision 1](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#revision-1), 2026-12-17.**
For these transfers apply the [class and grant matrix](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
and [return rules](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return) in place of
the general author request, ingest and lookup defaults above.
An authorized forwarder need not be the author. Keep the receiver's
decision private. The descriptor's `artifact/id` covers the entire
transferred buffer.

For [P042 direct copies](042-inter-node-artifact-channel.md#f2f-publications)
the participant decides what to accept and the operator bounds node resources.
A readable local copy and a sealed deposit serve different purposes. Keep
the following decisions independent. Refuse any use without its own basis.

| Decision | Required evidence | Permitted effect |
| --- | --- | --- |
| Receive | Current peer and operation authority plus receiver admission | Verify the offered transfer within budget. |
| Retain | Explicit owner disposition within limits, plus a custody grant for every promise or sealed deposit | Keep an authorized disposable copy or commit until the agreed deadline. |
| Read | Current participant view, disclosure, retention and family authorization | Read that observation. A deposit supplies no key. |
| Display | Read plus independent presentation permission | Show only authorized surfaces, including indirect clues. |
| Check outcome or availability | Scoped outcome policy or separate current authority over the claim | Return authorized metadata for the selected purpose only. |
| Return | Current recovery authority, live sealed claim and authorized reverse delivery | Return the exact ciphertext to the proven depositor. |
| Redistribute | Author permission, holder policy, fresh destination consent and admission | Offer the exact record to that destination. A read grants no forwarding. |

**Implementation recommendations.** Start with [P065 local policy](065-local-relationship-layer/f2f-policy-baseline.md#rules),
the existing `memarium.custody` capability and `memarium-custody@v1` scope.
Reuse peer, schema, content type, artifact bounds, `max_bytes`, `max_records`,
expiry and revocation checks. Apply any `duration_seconds` at the storage
owner. Keep target space, aggregate budgets and viewer preferences in
local policy. Test existing scope data and exact artifact grants before
proposing any wire change. The [P042 admission contract](042-inter-node-artifact-channel/f2f-admission-baseline.md#admission)
binds the scoped grant to a reserved transfer class. An invitation
can lead to best-effort local retention under B's own policy. A
commitment or a sealed deposit always needs a scoped custody grant.
The admission owner checks it even on a trusted connection.
A transport limit alone cannot establish durable retention or authorize
inspection of an encrypted inner kind. For sealed custody limit the outer
class or require verifiable evidence of the allowed class. Never trust a
sender label or decrypt to classify.

For this profile, realize the Transfer step through AD and INAC
metadata-only `offer` followed by a bound `push` under the scoped grant.
No additional listener is needed.
Use [Memarium](036-memarium.md#f2f-storage) by default or an equivalent
receiver-configured target. Reuse the encrypted `memarium-blob.v1` path
for opaque custody where supported. The daemon defaults to `public`
while the standalone AD host defaults to `personal`. Require owner
isolation and exclusion from public views and replication in the
selected space before acceptance. Never fall back to the blob
default on failure.
A receiver that should not read the record receives **only** the sealed
representation, with no readable fallback, shared public index or key.
For a sealed deposit bind the offer, grant, receipt and retry to the
outer `blob/id` and transfer digest. Require [inline ciphertext](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#sealed)
inside the inline transfer. Use fresh encryption per independent
deposit and reuse the exact envelope on retry. Keep the inner ID, digest,
topic and author proofs inside the ciphertext. Never use them as lookup
keys, tags or diagnostics at the custodian. Check that the visible blob
signer, size, timing and required metadata fit the disclosure policy.
Refuse an incompatible carrier. The original holder retains the means to
decrypt and verifies recovered bytes, ID and signature before use.

Report a durable hold only on receiver evidence of committed storage
and its deadline. A successful push or the sender's own indefinite
self-custody supplies no such evidence. Use the
[P042 readback contract](042-inter-node-artifact-channel/f2f-admission-baseline.md#evidence)
after a lost reply. Verify the current reader before replay. A
consumed grant alone confers no readback right. Preserve a minimal
outcome through the attempt deadline even if the bytes rotate sooner.

- Admit within the intersection of sender terms, current passport and
  local policy. Bound bytes, records and lifetime per peer and in total.
  Reserve capacity atomically against concurrent arrivals. Commit a hold
  only with durable storage. Reconcile interrupted writes on restart.
  Freeing storage does not refund the passport's consumed `max_records`.
- Anchor the hold at the first durable acceptance, bounded by the
  signed expiry, stated duration and local ceiling. Neither an offer
  nor a debit starts a hold. On retry distinguish the original
  outcome from current availability.
  Renew only through fresh consent. Revocation stops new use immediately
  on observation and ends the affected grant. Release its claim without
  erasing independently authorized holds. Remove unneeded bytes, indexes
  and derived previews under the applicable erasure policy. Recheck on
  restore before use. Do not promise recall from an offline peer.
- Apply [relay readback](#2-tombstones-on-readback) independently per
  destination. Local custody can survive relay removal while its own basis
  remains valid. Never automatically repost policy removals or expired
  records. Loss or an unknown record permits a bounded retry only for a
  still-intended destination with current authority. A timeout is unknown.
  A later 404 cannot undo an observed policy removal or expiry.
  Respect supersession, author withdrawal and restrictions on current use
  even if historical bytes remain lawfully held.

##### F2F06 across identifier cutover {#f2f-cutover}

**Additional transition case, 2026-12-17.** Preserve the frozen
[V1 recovery control](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return).
P040-F2F-005 owns this separate run with [P024-F2F-002](024-capability-passports-and-network-ledger-delegation.md#f2f-cutover)
and the actual AD and INAC handoffs. Before promising a return across
a known cutoff, verify support for the successor or decline that promise.

1. In a controlled pre-cutover run use the [sealed fixture](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions).
   A saves the original tuple and decryption material before sending.
   Lose the reply after B commits at 10 s. A has no claim reference.
   Let the 300 s attempt expire.
   Switch both nodes at 600 s and restart. With a 3600 s hold and no
   tighter bound, the deadline stays at 3610 s. Preserve the private
   receipt, exact ciphertext, original digest, owner, accounting
   reference, debit and withdrawal state. Migration alone neither
   renews nor revokes a hold.
2. Verify both participants' continuity independently of node succession.
   Each owner approves the replacement binding and route. Retire the
   old routes. B renews only the live-query permission for the verified
   depositor under the recovery agreement. This requires neither the
   claim reference nor a successful lookup. Keep the deposit immutable.
3. At 900 s B verifies the current query permission and personal proof
   before lookup. Use A's original tuple solely to select the live claim.
   Before disclosure and each later use check the continuing issuer's
   current status against the original ID, digest and withdrawal history.
   Only successful availability returns the opaque claim reference.
   The unavailable result must not distinguish missing from denied.
4. Run the request and return with separate new single-use invitations,
   distinct attempt keys and fresh session proofs. B authorizes the
   request bytes and A the exact original ciphertext. Reuse the recovery
   handler. Authenticate each leg under the current profile. Verify the
   outer signature as historical evidence. A decrypts locally, verifies
   the original author's historical proof and matches the original bytes.
   Concurrent retries produce one reverse attempt and no new deposit.
5. Starting from the successful run, vary one input at a time. Refuse
   live V1 authority, a substituted owner or route, missing continuity
   and an unavailable successor. Try the old snapshot alone and a
   conflicting status. At 902 s compare successor proofs observed at
   901 s and 601 s. Only the former meets the 300 s freshness bound.
   Disclose no claim in any of these query failures.
   Separately revoke return authority after a successful query and
   before dispatch. Send no bytes. Preserve the independently valid hold.
   Withdraw the underlying grant or reach 3610 s in separate runs.
   Release only that claim under the usual erasure rules. Reconcile
   uncertain old attempts before creating any new effect.

##### Storage limits and rotation {#f2f-limits}

**Proposed, 2026-12-17.** Resolve one local
[disposition](042-inter-node-artifact-channel.md#f2f-disposition).
`committed` reserves space through the promised deadline, subject to the
grant's release rules. `best-effort` permits a disposable copy until a
maximum age. Report the latter as a local copy with no guarantee of future
availability. Never count it toward a promised replica set. If terms
require custody, refuse when only disposable storage is available.

Use the [recording ports](042-inter-node-artifact-channel/f2f-disposition-probes.md#effects)
to distinguish a requested effect from the owner's commit. Keep
the receipt independently repairable. A missing receipt withholds
acknowledgement even if storage succeeded. Reconcile under the
original attempt before any retry.

**Reuse the following controls at their existing boundaries.**

| Existing control | What it bounds | Remaining check |
| --- | --- | --- |
| [INAC](../60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md#f2f-copies) inbound budgets | First matching transfer size and request rate rule | Also cap pending offers and concurrent reservations. A node ID is not a contact budget. |
| Custody passport | Expiry, optional `max_bytes` per transfer and `max_records` consumed before domain admission | Enforce the retention deadline separately. A failed store can still consume a transfer. Removing an item never refunds one. |
| [AD custody](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#f2f-intake) | Local claims, holds, bytes, lifetimes and parallel writes | Reuse prepare, hold, release and recovery where applicable. A local AD claim alone proves no peer promise. |
| [Memarium](../60-solutions/002-memarium/002-memarium.md#f2f-inventory) | Transient cache expiry and oldest-entry eviction | Verify durable reclamation separately. Hiding an entry cannot free a journal allocation. |

**Admission and accounting.** Use finite record and byte ceilings for
the node, receiving owner, contact across all kinds, kind across contacts
and contact within kind. Enforce all simultaneously. Separate comments,
opinions, public rumors and sealed deposits. Charge the authenticated
forwarding contact using [P065](065-local-relationship-layer.md#f2f-overrides).
Resolve [all matching groups](065-local-relationship-layer/f2f-policy-baseline.md#limits)
before computing the limits. Check a current withdrawal or block
before a new reservation. Verify owner and operation before returning
a cached result. Classify from verified family evidence.
Charge opaque deposits to the outer class only. Refuse an unverified
class. Bound provisional work before parsing and check actual encoded
length before admission.

1. Charge each independent claim one record and the full admitted
   representation size, even if bytes are shared. Deduplicate only exact
   retries in the same scope before checking free space. Include pending
   allocations across all targets. Separately bound physical storage
   including staging, indexes, logs and pending reclamation. Leave
   headroom for recovery and unrelated local data.
2. Release expired claims first. Default overflow is `refuse`. An explicit
   `rotate-oldest` rule for best-effort intake must still be active at
   commit. Replace only disposable claims admitted as rotatable for
   this owner, contact, kind and purpose on the same target.
   Order by first local acceptance then durable local sequence. Ignore
   author time, reads and retries. Skip pinned, protected and promised
   material. Never displace self-custody, evidence, another owner's data
   or a different contact's copies.
3. Plan the smallest prefix of eligible claims that covers both the
   count and byte deficits. Refuse an oversized item, insufficient
   candidates or inadequate physical staging space without eviction.
   Serialize reservations across targets sharing a limit. Reserve
   replacement claims exclusively and charge only the positive net
   increase per logical limit. No competing write may spend a pending
   release. Reserve the full physical staging cost until commit or
   rollback. Bound abandoned reservations and release them on recovery.
4. Recheck authority, limits and each selected claim at commit. A new
   pin or expired reservation invalidates the plan. Commit replacement
   and releases as one recoverable decision. On failure before commit
   preserve all prior live claims. After commit recover exactly once.
   Credit physical bytes only after proven reclamation.
5. Remove the released claim's views and conversation preview. Preserve
   independent holds and authorized relay views. Bind a finite retry
   deadline to each approved attempt. Retain minimal replay evidence
   through that deadline. Afterwards require a fresh authorized attempt.
   A retry cannot recreate a rotated copy, refresh its age or claim it
   is still held. Refuse unverifiable retries after recovery.
   A transfer debit has its own lifetime. Retain the minimal consumption
   record through the grant's last permitted use. Reject terms that
   outlive proven accounting coverage. Expiring attempt evidence cannot
   reset the passport budget.

##### F2F09 storage vectors {#f2f-rotation-tests}

Run with a controlled clock, receiver B and two distinct sending contacts.
Each row starts fresh. Use synthetic lengths at the accounting port.
For end-to-end runs use real encoded sizes and adjust the byte caps
to reproduce the same fit and eviction boundaries. Keep unrelated
limits loose except where the vector changes them.

| Case | Input | Required result |
| --- | --- | --- |
| Limits | In one contact's comment bucket allow 3 records and 10 KiB. Admit 3, 4 and 2 KiB in order. Offer 6 KiB. | Default refusal preserves all three. With rotation enabled throughout, release 3 then 4. Retain 2 and 6 KiB. Reverse author times and tie local timestamps to exercise the sequence. |
| Isolation | Repeat with only the 2 KiB claim disposable, then with an 11 KiB arrival. Fill the owner limit using another contact's opinions. | Each infeasible request leaves all live claims intact. A sealed deposit cannot claim the opinion allowance. |
| Race | Race two targets for the last owner slot with rotation off. Then race two replacements for the same oldest claim. Pin it or revoke one grant before commit. Crash before and after commit in separate runs. | At most one allocation uses the slot or the selected claim. No eviction under a stale plan. Restart yields the old set or the committed replacement, without double debit or leaked reservation. |
| Retry | Retry at full capacity and after rotation. Reuse an attempt key with a different recipient, grant, purpose or digest. Fail storage after passport consumption. | No eviction on exact retry. No current hold after rotation. Reject changed bindings before cached success. A pre-admission debit survives a failed write without creating a hold. |
| Debit lifetime | With `max_records = 1`, interrupt after debit. Restart and cross the attempt deadline and the ledger cleanup boundary while the grant would still be valid. | Refuse an unsupported lifetime before readiness or preserve the debit across cleanup. No new use, repeated rotation or claim from a debit alone. |
| Lifetime | With seven days allowed locally, use a one-hour passport duration and a later signed expiry. Retry at 59 minutes. Restart at one hour. | No extension. The claim is unavailable at the original deadline. Refuse a two-hour promise under the same limits. |
| Reclamation | Retain a second independent claim on shared bytes. Retry a rotated transfer. Simulate an append-only target with no staging space. | No false physical credit, renewed term, resurrection or collateral deletion. Refuse before displacing anything on the full target. |
| Overrides | Run [contact and group cases](065-local-relationship-layer.md#f2f-overrides) with both static and Flow decisions. Reverse class order, change a device and try a cheaper kind hint. | The same claims fit in both runs. No extra quota through multiple memberships, devices, passports, restarts or target changes. No bucket selection by hint. |

### 4. Default: Indefinite Self-Custody

A node's default Memarium policy for its own participant's own
Agora-published artifacts MUST be: **keep indefinitely**. The operator
MAY shorten this, but the MVP default is "forever".

Rationale:

- the node is the natural authoritative custodian of its participant's
  own published facts,
- disk is cheaper than re-publishing lost identity over federated trust,
- if the node operator later disagrees, that is a conscious configuration
  change, not a silent default.

This default MUST NOT extend to:

- artifacts authored by other participants (those follow normal Memarium
  space policies),
- artifacts the participant explicitly chose to expire (via a higher-layer
  right-to-forget flow),
- crisis-space artifacts whose retention is governed by separate
  constitutional rules.

### 5. Anti-Storm Protections

Custodians performing liveness sondage ("is my stuff still there?") MUST
follow these rules; target relays MAY enforce them.

**Backoff.** Per-endpoint exponential backoff on transient errors and on
any `Retry-After` header. A custodian MUST NOT hammer a 5xx relay faster
than the relay's advertised cadence. If no `Retry-After` is sent,
default to a capped exponential (e.g. 1s → 2s → 4s → … → 1h ceiling).

**Proof of authorship for bulk queries.** To read back anything
author-scoped (count, listing, digest), the requester MUST present a
short-lived, signed proof-of-authorship token:

```json
{
  "schema": "agora-author-proof.v1",
  "author/participant-id": "participant:did:key:...",
  "relay/id": "relay.example.org",
  "issued_at": "2026-04-17T10:00:00Z",
  "expires_at": "2026-04-17T10:05:00Z",
  "nonce": "..."
}
```

signed in a dedicated `agora.author.proof.v1` domain by the participant's
key. The relay MUST verify that the signer matches the claimed
`author/participant-id` and that `relay/id` matches its own identity
(preventing cross-relay replay), before returning any author-scoped
aggregate data.

**Batch listing endpoint.** `GET /v1/agora/authors/{author-id}/records`
with the proof token as a header MUST return:

- an array of `record/id` values held for that author,
- ordered by `authored/at` ascending (stable),
- paginated by an opaque cursor,
- with no envelope bodies (identifier-only).

**Count endpoint.** `GET /v1/agora/authors/{author-id}/count` with the
proof token returns `{"count": N}`. This is a cheap liveness check
against expected totals.

**Digest endpoint.** `GET /v1/agora/authors/{author-id}/digest` with the
proof token returns:

```json
{
  "algo": "sha256",
  "value": "sha256:...",
  "record_count": N,
  "as_of": "..."
}
```

The digest is defined as `sha256(concat(record_id_i for i in records
sorted by (authored_at, record_id)))`. Two custodians computing this over
the same set get the same value; divergence is detectable in one byte
comparison. The ordering key is fixed to make the digest deterministic
across relays.

Together these three endpoints let a custodian detect most redelivery
needs with one HTTP call (digest mismatch → fall back to listing → diff
against local memarium → reship only the missing `record/id`s).

**Topic-scoped digests.** Beside the author-scoped trio above, the relay
MUST also expose topic-scoped reconciliation endpoints:

- `GET /v1/agora/topics/{key}/records` — ordered listing of `record/id`
  values under the topic, paginated by opaque cursor, identifier-only
  (this overlaps with the existing topic-records surface from
  proposal 035 and MAY reuse it with an `ids_only=true` query
  parameter),
- `GET /v1/agora/topics/{key}/count` — `{"count": N}` for the topic,
- `GET /v1/agora/topics/{key}/digest` — the same digest construction as
  above, applied to the set of `record/id` values present under the
  topic:
  `sha256(concat(record_id_i for i in records sorted by (authored_at, record_id)))`.

Topic-scoped endpoints do NOT require `agora-author-proof.v1`: topic
contents are already publicly enumerable under the existing readback
surface (requirements-014 FR-011), so adding a digest over the same
set does not expose any additional information. A relay MAY still
apply rate limits and `Retry-After` to these endpoints.

Topic-scoped digests serve two distinct consumers:

- **custodians** performing reconciliation across a topic where they
  hold an expected subset (e.g. all records their participant has
  authored under `ai.orbiplex.opinions/url`),
- **future cross-relay mesh replication** (signaled in proposal 035
  Follow-Up): two relays carrying the same topic can detect divergence
  with one digest comparison before falling back to listing + diff.
  Bringing the digest primitive into the substrate now keeps the
  future mesh protocol content-addressed and zero-trust across relays
  rather than inventing a bespoke gossip channel.

The digest ordering key (`(authored_at, record_id)`) MUST be identical
across author-scoped and topic-scoped variants, so that a record
contributes the same byte to every digest it appears in — this makes
cross-scope reasoning (e.g. "is the author-digest subset of the
topic-digest consistent with what I see?") mechanical rather than
schema-dependent.

Optional range-digest (`?from=…&to=…` on `authored_at`) is deferred to
a follow-up; the unbounded digest above is the MVP contract.

### 6. Public Observability of Redelivery

Redelivery is publicly observable through `relay/received-at` divergence:
a reader pulling the same `record/id` from two relays will see two
different reception timestamps, even though the signed `authored/at` is
identical. This is a feature:

- `authored/at` is the participant's signed claim about when the fact was
  made,
- `relay/received-at` is each relay's own claim about when it accepted
  the fact,
- divergence between relays is expected and meaningful; it is the visible
  record of federation topology over time.

Readers MUST NOT conflate `relay/received-at` with authorship time.
Aggregators MAY use the minimum observed `relay/received-at` across
relays as an "earliest known public appearance" metric, but that is a
read-model convention, not a contract.

Relays MUST NOT rewrite `relay/received-at` on a later reship to pretend
the record arrived earlier; the field is "when did *this* acceptance
happen", and redelivery is a new acceptance.

## Consequences

Positive:

- redelivery becomes a well-defined protocol instead of an accidental
  behavior,
- operators can refuse without being perceived as broken,
- custodians can detect the difference between "please resend" and "stop
  asking" and behave accordingly,
- multi-custody gives participants natural redundancy without
  cross-relay replication machinery,
- sondage at scale stays cheap through count/digest primitives backed by
  proof-of-authorship,
- the default "forever" self-custody policy removes the most common
  footgun (author loses their own publication history because nobody
  configured retention).

Tradeoffs:

- relays must implement `410 Gone` with reason codes and a minimal
  author-scoped query surface; this is new ingest-side work,
- proof-of-authorship tokens add a signing operation to author-scoped
  queries, though the cost is negligible versus the federation it
  protects,
- `storage_lost` is socially uncomfortable — operators may prefer the
  catch-all `removed_by_policy`, which is explicitly allowed but
  suppresses useful redelivery,
- indefinite self-custody assumes the operator accepts the disk cost; for
  pathological volumes the operator must opt out consciously.

## Open Questions

- For custody outside F2F, which uses require additional scope axes?
  The [frozen F2F permission matrix](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
  reuses typed P024 profiles with stricter local checks.
- Should `agora-author-proof.v1` be generalized to a reusable
  "short-lived self-proof" artifact family, since the same pattern
  appears in several probes (sondage, recovery, attestation)?
- Should `digest` cover `authored/at`-range windows by default, for
  efficient incremental reconciliation, or should range-digest be a
  later addition?
- Outside the F2F profile, should custody acceptance allow a passport
  bearing only a custodian pseudonym, or must the custodian's node
  identity always be resolvable?
- How should custodian-held copies be evicted on author-initiated
  right-to-forget without violating the author-sovereign intent when
  the custodian is itself offline?

## Follow-Up

### Direct-copy custody tracker {#f2f-tracker}

Use [P042-F2F-001 revision 1](042-inter-node-artifact-channel/f2f-admission-baseline.md#revision-1)
and the shared [F2F acceptance fixtures](042-inter-node-artifact-channel.md#f2f-acceptance).
Apply the [frozen permission vectors](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#acceptance)
to all ten cases. For P040-F2F-004 take effective limits from
[P065-F2F-001 revision 1](065-local-relationship-layer/f2f-policy-baseline.md#limits).
Share the [permission](065-local-relationship-layer/f2f-policy-probes.md#consent)
and [allowance inputs](065-local-relationship-layer/f2f-policy-probes.md#limits)
with the [P065-F2F-003 probe plan, revision 1](065-local-relationship-layer/f2f-policy-probes.md#revision-1).
The isolated probes supply usage as data. Here exercise real
reservations and debits with the same limits. In F2F09 remove
Ola's override at five live copies and test a second device. Preserve
all five claims and refuse another allocation above the reduced cap.
All three designs are frozen. Implementation, Schema Gate and
four-node qualification remain open.

For P040-F2F-002 compare actual deadlines and crash recovery with
the [FD07–FD09 scenarios](042-inter-node-artifact-channel/f2f-disposition-probes.md#fd07)
in the frozen [P042-F2F-005 probe plan, revision 1](042-inter-node-artifact-channel/f2f-disposition-probes.md#revision-1).
These inputs are usable before the disposition runs finish. For
P040-F2F-004 compare the recorded calls with actual reservations,
debits and replacement. A replay at capacity must leave inventory
unchanged.

Supply the owner observations to
[FI08 and FI09](042-inter-node-artifact-channel/f2f-admission-integration.md#fi08).
There, compare them with actual peer attempts, restart and authorized
queries. Use [FI07](042-inter-node-artifact-channel/f2f-admission-integration.md#fi07)
for the sealed deposit. Keep the two recovery legs in P040-F2F-005.

For P040-F2F-005 reuse the [P024-F2F-002 probe plan, revision 1](024-capability-passports-and-network-ledger-delegation.md#f2f-probes-r1).
Its Node results are pending. Repeat the authority checks with real AD
and INAC handoffs in the [F2F06 transition](#f2f-cutover). An isolated
authorization result cannot prove delivery of the original bytes.

For P040-F2F-005 use [FW07](042-inter-node-artifact-channel/f2f-wire-probes.md#fw07)
from the frozen [P042-F2F-006 wire probe plan, revision 1](042-inter-node-artifact-channel/f2f-wire-probes.md#revision-1).
Compare the historical outcome, current availability and the two
recovery exchanges independently.
Replace the recording port with the real storage owner. Verify the
exact returned buffer after restart and check the debit count even
when a reply was lost.

| ID | Task | Status | Depends on | Completion gate |
| --- | --- | --- | --- | --- |
| P040-F2F-001 | Freeze independent permissions | done | P042-F2F-001 | [Design frozen, revision 1, 2026-12-17](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#revision-1). F-01–F-07 fix local issuer authority, the class and grant matrix, independent use and return rights, debit coverage, exact bytes, deadlines and owner isolation. [F2F01–F2F10](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#acceptance) define the expected results. P040-F2F-002–005 own the storage and recovery checks. |
| P040-F2F-002 | Exercise bounded local holds | todo | P040-F2F-001, P036-014 | With rotation off run F2F03/06/09 on exact buffers. Use a recording return boundary. Check sealed storage without a key, host and owner limits, crashes after debit and after commit before the receipt, cleanup, competing writes, exact retry, expiry and restart. Compare AD and Memarium owner guarantees before adding storage. |
| P040-F2F-003 | Reconcile custody and relay observations | todo | P040-F2F-002, P042-F2F-002 | Replay F2F02, F2F07 and F2F09 evidence at the custody boundary. Separate historical admission, promised hold and current readback after expiry and rotation. Check correction, grant withdrawal, last-hold erasure and no unintended republication. |
| P040-F2F-004 | Bound inventory and exercise opt-in rotation | todo | P040-F2F-002, P042-F2F-005 | Run [F2F09 storage vectors](#f2f-rotation-tests) against the owner port with resolved dispositions and [P065 limits](065-local-relationship-layer/f2f-policy-baseline.md#limits). [P042-F2F-002](042-inter-node-artifact-channel/f2f-admission-integration.md#accounting) joins a single peer to storage. P042-F2F-003 covers multiplexing. Prove concurrent reservations, stable ordering, physical headroom and restart. Compare [FD08](042-inter-node-artifact-channel/f2f-disposition-probes.md#fd08) and [FD09](042-inter-node-artifact-channel/f2f-disposition-probes.md#fd09) with actual inventory before and after rotation. Preserve promises and refuse unsafe replacement. |
| P040-F2F-005 | Recover a deposit through AD | todo | P040-F2F-002, P042-F2F-002, P024-F2F-002 | Run the [F2F06 return sequence](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return) with two ordinary participants. Repeat [FW07](042-inter-node-artifact-channel/f2f-wire-probes.md#fw07) with real storage. Check authority after the attempt cutoff, refusal on expiry and route substitution, rebind, exact recovery and uncertain replies. Record any missing carrier binding before extending it. Include a lost deposit receipt and concurrent retries of one request. Repeat [across cutover](#f2f-cutover) with a V1 hold and fresh successor authority. A submitted request cannot close this task. |

### Other follow-up

If adopted, the next artifacts should be:

1. a schema file for `agora-author-proof.v1`,
2. extend the current `memarium-custody@v1` scope definition only when
   custody semantics need more than peer/schema/content-type/artifact and
   transport-limit axes,
3. a requirements note tying §2 (tombstones) into the Agora readback
   surface alongside requirements-014,
4. a requirements note tying §4 (default self-custody) into Memarium
   space policies alongside proposal 036,
5. an operational playbook for custodians on sondage cadence, digest
   usage, and behavior across the tombstone reason matrix,
6. proposal 041 (Agora ingest attestation) defines the ingest-side gate
   that reshipment traverses; its reason-code vocabulary is symmetric
   with the tombstone matrix here, and custody acceptance (§3) is
   itself one of the consumers of the shared `attestation-gate`
   primitive (a custodian verifies that the requesting participant is
   attested under a passport the custodian's operator currently
   accepts, before admitting the custody relationship).
