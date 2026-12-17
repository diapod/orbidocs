# P040-F2F-001: Permissions for direct copies and custody

Based on:

- `doc/project/40-proposals/040-custodial-redelivery-and-tombstones.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/036-memarium.md`
- `doc/project/40-proposals/065-local-relationship-layer.md`

## Executive summary {#revision-1}

**Design frozen, revision 1, 2026-12-17.** This closes
[P040-F2F-001](../040-custodial-redelivery-and-tombstones.md#f2f-tracker)
for the optional [P042-F2F-001 revision 1](../042-inter-node-artifact-channel/f2f-admission-baseline.md#revision-1)
profile. F-01–F-07 fix the [permission matrix](#permissions), grant
accounting, custody, recovery and owner isolation. The
[F2F01–F2F10 expectations](#acceptance) form part of this design.
Changes to these decisions require a new revision.

The freeze leaves the Alpha release gate, active registry, executable
schemas and ordinary INAC traffic unchanged. Issuance, storage and
return still require implementation and qualification.

A may send B a public comment, opinion or released rumor. B may keep it
privately without displaying it. Alternatively A may entrust an opaque
copy to B and recover it later. The same receiver can allow one use and
decline the others. Neither party needs federation-wide authority.

## Context and problem

P040 §3 describes author custody. For these peer legs a sender can also
be an authorized forwarder. Use the authenticated depositor and B's
private recipient binding in place of a claim to be the original author.
Use P042's approved offer and scoped grant for negotiation. Never require
the inner author, topic or record ID on a sealed request. A peer consent
is private even when the underlying publication is public.

**Source review at Node `16e6cbe7e`.** The following inputs discriminate
between existing mechanisms and the requirements of revision 1.

| Probe | Existing boundary | Consequence |
| --- | --- | --- |
| B is an ordinary participant | `daemon/src/lib.rs` and `daemon/src/notifications_host.rs` require sovereign status for the general V1 signing paths. `capability/src/issuance.rs` limits delegated invitations to specific families. | A prepared test passport cannot prove B can issue one. |
| Two matching profiles with different limits | `capability-binding/src/lib.rs` selects the first match. `inac-host/src/lib.rs` selects the first matching custody limits. | Require one complete profile for this use. |
| Request bytes after a successful push | The INAC host refuses `request`. `daemon/src/memarium_archival.rs` submits archival requests. | Test the return leg through completion. |
| Lose the reply after a debit | The INAC ledger keys custody consumption by transfer ID and cleans consumption rows after 30 days. | Bind attempts before debit and check coverage independently. |
| Deposit a blob | `ad-host/src/acceptors.rs` defaults to Personal in isolation. `daemon/src/config.rs` defaults to Public. `memarium-host/src/lib.rs` writes a parsed envelope keyed via the blob ID. | Require explicit private allocation and exact bytes. |

## Frozen design decisions

### F-01. Who may give consent {#issuer}

Use the [P024 local consent rule](../024-capability-passports-and-network-ledger-delegation.md#f2f-consent).
B acts for B's own allocation. The host verifies the participant, the
operation and the local resource mandate before soliciting a signature.
The operator may reduce capacity or refuse the operation. Neither an
operator session nor another participant's signature expresses B's will.

Start with a directly signed `capability-passport.v1`. Its target
`node_id` and issuing node are B's receiving node. Its participant
issuer is B. The allowed caller is A's authenticated sending node.
Use the same roles with sides reversed for a reverse transfer.
Bind the signed grant by ID and full digest to one private consent
decision at B, including its owner, peer, permitted purpose, class,
retention terms, validity and withdrawal state. Verify issuer authority
and the current owner binding in addition to signature and scope.
A checks the issuer against the approved recipient evidence and the
authenticated offer. Refuse an unproven association on either side.
Authenticate the sending participant behind a shared node when consent
is personal. Use a peer-specific binding from the approved contact or
invitation. A node ID alone cannot distinguish two local senders.
Bind that proof to the operation, peer, receiving owner, attempt and
fresh session challenge. A local login at A or a shared transport
session cannot prove the caller to B. Refuse ambiguous bindings.
A new node needs a separate grant.

A standing rule may authorize unattended **use** of a pre-issued grant.
It grants no unattended signing power. Renew with fresh approval
and a new passport ID. Never revive a withdrawn ID. Keep grants
out of discovery. V1 exposes the issuer to the peer. Where that
disclosure or the V1 signature suite is unacceptable, refuse before
disclosing the grant or sending bytes.
Keep the P104 cutover independent. No conversion to a service passport,
Messaging delegation, sovereign status or a signing proxy.

**Applicability, 2026-12-17.** Revision 1 covers pre-cutover V1.
After P104-013 refuse live F2F without the [P024-F2F-002 successor](../024-capability-passports-and-network-ledger-delegation.md#f2f-cutover).
Keep existing holds under their original terms. See the separate
[transition case](../040-custodial-redelivery-and-tombstones.md#f2f-cutover).

Keep the issuer's private decision authoritative for withdrawals.
Reuse P024's append-only revocation fact. Apply the tighter of the
local and profile freshness bounds through S006. Bind the decision
revision locally to the negotiated terms and recheck it at commit.
A fresh general snapshot cannot override a local withdrawal. After
restore, refuse until current decision and revocation evidence agree.
Do not publish contact or deposit data to refresh a private decision.

### F-02. Historical outcome, live claim and return {#return}

| Purpose | Current basis checked by B before lookup | Result |
| --- | --- | --- |
| Attempt outcome | Original authenticated peer, exact owner-bound attempt and enabled outcome policy before the retry cutoff | Minimal historical result. A spent invitation can coexist with this permission. |
| Availability | Separate live-query permission for this depositor, original owner-bound attempt and transfer digest | Scoped observation at the check time. Never expose another hold. |
| Return | Explicit recovery consent covering this depositor, live sealed claim, exact buffer, receiving owner and destination | A separately authorized delivery of the original ciphertext. |

Use the [P042 evidence rules](../042-inter-node-artifact-channel/f2f-admission-baseline.md#evidence).
The `readback` selector returns metadata only. After the attempt cutoff
only an independently authorized live query may succeed. Bind the
query purpose to the challenge. Never substitute one result for the
other. Answer missing, foreign, mismatched and denied queries
uniformly as unavailable. A missing copy under a known,
authorized claim may be reported absent. No listing or lookup by author.
The general P042 §3.2 pull allowances do not apply here.

**Recovery sequence for F2F06.** Require the live-query permission
as part of any recovery agreement. A query alone never permits return.

1. Before sending, A saves the opaque deposit attempt key, owner
   binding, descriptor, verification material and decryption means
   under local protection. B verifies support for exclusive recovery
   before promising it. At commit B binds the live claim to the
   original key and descriptor, owner, approved depositor and route.
   Even if the reply is lost, A can select that claim by the original
   tuple under fresh live-query authority. Only the live claim keeps
   this mapping past the attempt cutoff. Return its opaque reference
   only to the authorized depositor. Neither identifier grants access.
   Never reuse the short-lived session reservation as a claim key.
2. First exercise [retrieval-request.v1](../../../schemas/retrieval-request.v1.schema.json)
   via private AD. Use `private-retained`, `local-owner` and
   `local-recovery`, the transfer digest as `artifact/id` and a bounded
   opaque `proof/context-ref` resolving to B's authorization. Treat
   these values as requests. Require authenticated proof from A for
   this request ID, claim, digest, destination and finite deadline.
   Bind the request invitation to the digest of the request bytes.
   The inner `artifact/id` identifies the deposit. These digests differ.
   Keep the exact request bytes, including `requested-at`, on retry.
   Resolve the proof outside this unsigned payload. Never treat a
   requester field, rationale or proof reference as authentication.
   Reject a substituted destination, conflicting retry or stale proof.
3. B checks its active terms and A's current recovery authority before
   reading bytes and again before emission. A separately approves the
   inbound return from B. Try single-use V1 `inac.invitation` grants
   and existing private AD handoffs. B issues the request invitation.
   A issues the return invitation for the original transfer digest.
   Verify each grant and its exclusive handler before disclosing the
   corresponding payload. Pin direction, owner, purpose, class, size
   and digest. Apply [F-04](#debit) separately in each direction.
   Each leg needs a fresh session-bound offer and its own fixed
   cutoff no later than the request, grant and live claim deadlines.
   Deliver the exact original `memarium-blob.v1` to A's verified
   recovery operation. Require authenticated negotiation, inline bounds,
   independent attempt keys and replay checks on both legs.
4. Before emission bind one reverse attempt durably to the authorized
   request. Recheck the route, claim and grant at dispatch. If the
   return ends in doubt, reconcile that same attempt. An expired
   request cannot restart it. A verifies the outer bytes, blob ID
   and signer, decrypts locally and checks the original digest,
   record ID, signature and family proofs before use. No new deposit,
   grant of custody, automatic display, forwarding or republication.

A replacement node needs independently verified participant continuity,
a fresh private binding approved by B and new route authority. Until
then refuse. Retire the old route on replacement. Never retarget an
old attempt or recover a lost decryption key through the custodian.

The request and return are separate operations outside the two deposit
classes. At each receiver resolve the invitation against the private
request binding before generic dispatch, allowlists and cache hits.
Reject a stripped or mismatched binding. Never dispatch a return to
the ordinary blob fact sink. A carrier unable to distinguish these
invitations from ordinary traffic cannot serve this profile.
A [retrieval response](../../../schemas/retrieval-response.v1.schema.json)
with `found` requires a real package ID and payload reference. Do not
invent an archive, use a fetch pointer or equate that answer with bytes.
If existing carriers cannot select the exclusive owner or bind authority,
stop before transfer. P040-F2F-005 must document the smallest missing
binding and obtain review before extending any carrier.

### F-03. Permission and grant matrix {#permissions}

Use exactly these positive combinations for initial delivery. All use
`application/json` and V1 passports. P042's general grammar still
admits other shapes for other traffic.

| Transfer class | Retention | Mode | Capability ID | Sole scope profile |
| --- | --- | --- | --- | --- |
| `f2f-agora-record.v1` | `best-effort`, prompted | `invitation-passport` | `inac.invitation` | `inac-invitation@v1`, single use |
| `f2f-agora-record.v1` | `best-effort`, pre-issued | `capability-passport` | `inac.direct-copy` (unregistered) | `inac-push@v1` |
| `f2f-agora-record.v1` | `committed` | `custody-passport` | `memarium.custody` | `memarium-custody@v1` |
| `f2f-memarium-blob.v1` | `best-effort` or `committed` as approved | `custody-passport` | `memarium.custody` | `memarium-custody@v1` |

`inac.direct-copy` is a [P072 registration candidate](../072-capability-registry.md#f2f-consent).
The generic profile lacks a dedicated ID for this consent at the reviewed
revision. Reject that row until registered. `inac.push` is host-local.
A test using `messaging-send` supplies no mandate here. No new mode,
transport, passport version or change to the meaning of existing IDs.

Require exactly one caller in `allowed_callers` and one profile in
`profiles`. Match the authenticated node exactly. Reject even an
additional caller or profile that does not match this attempt.
Bind `grants["inac/push"]` and `artifact_schemas` to the same single
reserved class, `peer_node_ids` to A and `content_types` to the exact
media type. Require finite expiry and current revocation evidence.
Reject missing, stale or unverifiable status. Recheck before readiness,
emission and owner commit. Reject wildcards, extra operations,
ambiguous issuers and mode swaps before allowlists and cache hits.

A digest selects bytes. For one copy require singleton `artifact_ids`
matching the transfer digest and either explicit `single_use = true`
for an invitation or `max_records = 1` for custody. A generic push
has no use counter. Admit it only for explicitly repeatable consent.
Only a standing rule may allow omission of the digest axis or
multiple custody uses. Bind each accepted attempt to one digest
under current policy and charge each new use.
The [P042 support tuple](../042-inter-node-artifact-channel/f2f-admission-baseline.md#admission)
pins the agreed terms. A passport alone never promises storage.

| Decision | Additional authority and limit |
| --- | --- |
| Receive | P065 peer and owner decision, purpose, support and current admission. A readable leg needs prior permission to expose plaintext to B's node even with display off. |
| Retain | Explicit owner disposition and capacity. Require custody scope for every promise and every sealed deposit. Keep the agreed mode unchanged. |
| Read | Current participant view grant and family disclosure for that observation. Machine verification of readable bytes grants no human access. No inner read on the sealed leg. |
| Display | Read plus current viewer and domain policy for the surface, including counts, previews, links and optional Messaging cards. Default off. |
| Forward | Verifiable author release for this new audience and route, current holder permission, fresh destination admission and its own attempt. Absent release evidence stops even the offer. No forwarding from sealed custody. |

Apply [F-02](#return) separately. Neither possession nor publication on
Agora grants a return, forwarding or Messaging right. Denial on one
route cannot suppress a separately authorized observation on another.

**Scope fixture for F2F06 and F2F09.** Use this V1 `scope` fragment
with the [P042 harness](../042-inter-node-artifact-channel/f2f-admission-baseline.md#fixtures).
Before signing, replace the node symbol with A's authenticated ID,
the digest symbol with the actual `sha256:` transfer ID and 4096 with
the exact encoded envelope length. Express seconds 0 and 7200 as
RFC 3339 issue and expiry times in the controlled clock.
B privately selects a committed hold for 3600 seconds, sealed recovery
only and no display. Keep the decision outside the passport. The
fixture itself grants no authority.

```json
{
  "allowed_callers": [
    {"kind": "node", "label": "node:A", "subject_key": "node:A"}
  ],
  "profiles": [{
    "profile": "memarium-custody@v1",
    "grants": {"inac/push": ["f2f-memarium-blob.v1"]},
    "peer_node_ids": ["node:A"],
    "artifact_schemas": ["f2f-memarium-blob.v1"],
    "artifact_ids": ["<transfer-digest>"],
    "content_types": ["application/json"],
    "max_revocation_staleness_seconds": 300,
    "max_records": 1,
    "max_bytes": 4096,
    "duration_seconds": 3600
  }]
}
```

### F-04. What consumes a grant {#debit}

Apply [P042 attempt identity](../042-inter-node-artifact-channel/f2f-admission-baseline.md#attempt)
before entering generic INAC consumption or AD replay. Serialize the first
durable binding for the sender, receiving owner and opaque attempt key.
Bind the full immutable terms, grant digest and actual representation.
Use a scoped local transfer ID for the ledger. Preserve one budget per
issued grant across reconnects, workers, devices and restarts. A grant
ID collision with different signed bytes is a refusal.

| Event | Debit | Storage effect |
| --- | --- | --- |
| Offer, rejected authority, size failure or readback | Only applicable rate and work budgets | No durable claim |
| First authorized push after transport checks and durable reservation | Spend a single-use invitation once or charge one custody record where capped. General push uses its own rate and work limits. | Pending until owner commit |
| Domain refusal, failed write or expired reservation after debit | Preserve debit | Release provisional capacity once the outcome is known |
| Retry, crash or uncertain reply | Reconcile existing attempt before acting. Never charge twice. | No parallel write or new term |
| Release, rotation or expiry | No refund | Release only that claim |

Apply the single-use rule to both recovery invitations without
creating a deposit or extending the source claim. For custody check
`max_bytes` per encoded transfer and `max_records` across the
passport's uses. Neither is free storage capacity. Serialize the limit
check with consumption. If ledgers differ, recover by the same durable
binding and reconcile pending work. Unknown state blocks a second use.
Do not extend the deadline on retry.

Before readiness require finite `issued_at <= now < expires_at` and
proof that every single-use or metered grant stays accounted for
until expiry. Require `expires_at - issued_at` to fit the guaranteed
consumption history. A late first presentation cannot bring an
overlong grant into scope. Recheck on restore and policy change.
If no horizon is proven, refuse. The current 30-day cleanup is an
upper bound on what to assume with that policy, even for an attempt
lasting five minutes. Protect unexpired debits against early cleanup,
clock rollback and stale restore, or suspend affected grants. Retain
only minimal consumption evidence after the attempt record retires.

### F-05. What is held {#sealed}

For readable copies verify the exact released buffer and required
family evidence. For deposits require inline bytes at **both** layers.
A complete [blob envelope](../../../schemas/memarium-blob.v1.schema.json)
with `blob/payload.mode = ref` still lacks its ciphertext. Reject it
without fetching. Check nonempty base64url-decoded bytes, declared
decoded length if present, encoded envelope length and both peers'
inline limits. Charge the full transferred envelope.

Verify the outer signature and native blob ID separately from the
whole-buffer digest. Require an approved encryption descriptor and
an opaque per-deposit key reference unusable by B. Keep the key and
inner verification material at A. Reject plaintext, unapproved fields,
unsupported algorithms or metadata revealing the inner subject. The
outer signer represents the deposit. Never infer inner authorship.
B cannot attest plaintext correctness. A checks its own sealing and
recovery. B can reject a declared plaintext payload or malformed
envelope. A descriptor alone cannot prove that arbitrary opaque bytes
actually contain the promised encrypted record. Reuse the exact
envelope on retry and fresh encryption for a new deposit. Never
reconstruct transfer bytes by serializing a fact.

### F-06. One owner and one deadline {#lifetime}

B's configured storage owner commits the exact bytes and independent
claims. Record a bounded private receipt in Memarium even when another
owner holds the bytes. Bind it idempotently to the owner commit.
If the receipt write fails, reconcile from that commit before
acknowledging acceptance. Never repeat the payload write to repair
a missing receipt. Keep identifiers for physical content, logical
claims and attempted transfers distinct. Only the authoritative owner
can assert current availability. An AD stage, prepared claim, invitation
or receipt fact alone cannot do so.

For the first durable acceptance at `t`, compute in one time unit:

```text
hold-until = min(grant.expires_at,
                 t + grant.duration_seconds,
                 t + effective-local-max-seconds,
                 sender-retention-deadline)
```

Include any shorter negotiated end. Omit only absent optional grant
duration and sender deadline. Require a positive finite local cap and
checked arithmetic. Reject a nonpositive interval. A required minimum
duration must fit at offer and commit. At equality with the end deny use.
Shorter terms require new approval. Retries preserve `t` and the end.
The attempt cutoff stops writes independently. Rotation applies only
to explicitly disposable claims.

Try the existing AD custody owner for exact bytes and independent
claims. Verify its authority, physical limits and actual deadline.
In `artifact-delivery/src/custody/mod.rs` a transfer can start at
capture and inline retention starts at reservation. Check the effective
end returned by the owner at commit. Refuse an insufficient promise or
excess retention. A preview hold cannot extend the claim. Alternatively
reuse the erasable payload and journal boundary of Memarium's
`admission_custody` where the evidence contract fits. Do not fabricate
an admission proof or duplicate the body across both stores.

On observed grant withdrawal stop dependent use and release the affected
claim. Disabling unattended intake alone affects future admission.
Hiding content removes its projections. A relay tombstone controls that
destination. None of these events refunds a debit. Apply
[P040 reclamation](../040-custodial-redelivery-and-tombstones.md#f2f-limits)
after the last independent basis ends, including on restore.

### F-07. Owner isolation {#isolation}

Resolve the receiving participant using [P024-009/010](../024-capability-passports-and-network-ledger-delegation.md#f2f-consent)
and [P036 bindings](../036-memarium.md#f2f-storage).
For unattended intake use a current owner-approved rule from authenticated
setup and trusted producer evidence at use. No interactive session needs
to remain open. Bind the verified owner, contact, target, purpose, policy
revision and attempt before any cache result or effect. A device, contact
label, supplied participant ID or operator token cannot select a reader.

Default to the private `friend-copies` allocation in Personal. Require
isolation for every configured alternative. Neither a space name nor
`memarium-space-access@v1` identifies an authorized participant view.
Require P036-012/013 and P024-011–013 for human reads. Use P036-014
for producer bindings and withdrawals. Keep sealed material outside
ordinary views, search, backup, export, replication and previews.
Refuse ambiguous ownership, missing current checks, public defaults
and target changes. Never try another store on refusal.

## Trade-offs

A direct signature avoids a federation ceremony for a private allocation
but reveals the issuer to the sender. A closed V1 subset defers general
delegation and cross-suite use. Inline-only recovery excludes large
deposits. A live claim retains its scoped selector for recovery even
after the historical outcome expires. This costs bounded metadata
per claim.

## Failure modes and acceptance {#acceptance}

Extend [P042 F2F01–F2F10](../042-inter-node-artifact-channel.md#f2f-acceptance)
with its [clock and fixture](../042-inter-node-artifact-channel/f2f-admission-baseline.md#fixtures).
Use all three publication families where release permits. Keep D's
relay path independent. Compare both static and pure Flow dispositions.
Record decisions, debits, claims, byte comparisons and absent effects
without disclosing peer lists, inner metadata or storage locations.
For the live query at 300 s let the initial invitation and local hold
expire at 600 s. Disable rotation for that run. Refresh revocation
evidence before each positive check. Repeat with stale evidence.

| Case | Additional input | Required observation |
| --- | --- | --- |
| F2F01 | A selects B and C by all three plans. B consents once, C has standing consent. | Same authorized bindings per plan. Distinct grants, attempts and limits. No common peer token or authority from D. |
| F2F02 | Commit at 10 s, lose the reply, query at 15 with a spent invitation. Withdraw outcome permission and retry. At 300 try a write and an independently allowed live query. Try a second sender on A's node. | One charge. Authorized historical result first, then unavailable. A stale view cannot authorize a query. No new write at cutoff. Live evidence alone gives no bytes. The other sender learns nothing. Repeat with an agreed live query but no reply or readback before cutoff. A can still address the live claim without the lost receipt. |
| F2F03 | A and B have no sovereign status. Issue real owner consent, restart B and repeat with another local participant, a public target and an unbound Personal space. | One private effect for B with display off. No operator fallback or cross-owner evidence. A prepared grant alone cannot pass issuance. |
| F2F04 | Exercise every positive row and swap mode, class, ID, version, issuer, peer, recipient, digest or type one at a time. Reverse two matching profiles with conflicting limits. Add an unrelated caller or profile. Try missing axes, wildcards, generic push for one use and a single digest with two custody uses against one-copy consent. | One complete authorized match or refusal before debit in both orders. Reject the unregistered ID until registration. No implicit grant from a group, V2 Messaging consent or allowlist. |
| F2F05 | Allow verification and retention, then read, then display, then withhold forwarding. Repeat with a separately admitted D observation. | Only authorized surfaces change. No preview, count, conversation clue or outgoing offer from the hidden route. |
| F2F06 | Try a nested reference, wrong length, plaintext, unsafe key reference, downgrade and reserialized JSON. Return a valid deposit after 300 s with independent authority. Strip the recovery binding, replay the same request concurrently and lose the reverse reply. Repeat after changing A's node. | Refuse incomplete or unsafe deposits. Reject changed bytes on exact retry. One reverse attempt per request. No generic ingest. Original ciphertext returns only on a live authorized route. Rebind before replacement. A verifies the original. B never receives an inner key or repeats a completed return on replay. |
| F2F07 | Disable automatic intake, hide B's view, remove D's copy under policy, then revoke one of two independent grants sharing the bytes. Withdraw between readiness and commit while the general snapshot is still fresh. | Distinct effects. No commit on withdrawn consent, repost or collateral release. Last release triggers reclamation. |
| F2F08 | C forwards a released rumor to B with and without author authority for that route. Revoke source influence. | Charge C only on its authorized transfer. No offer without release, additional source, pooling or revival. |
| F2F09 | Run the [P040 storage vectors](../040-custodial-redelivery-and-tombstones.md#f2f-rotation-tests). Set one record, exact byte cap, 3600 s duration, later expiry and commit at 10 s. Try a two-hour promise, plus one byte and a 31-day metered grant under 30-day coverage. | Refuse incompatible terms. Available at 3609 s and unavailable at 3610 s. After a crash between owner commit and receipt, repair only the receipt. Cleanup, concurrency and rotation cannot refresh the term or restore a spent use. |
| F2F10 | Select a restricted family, an unreleased rumor or a public act forbidding direct identification. Try sealed relabeling and automatic recovery to a different audience. | No peer probe, payload, grant issuance for that attempt or fallback. Preserve independent lawful routes. |

## Checks after the design freeze

- **P040-F2F-002 and P040-F2F-004.** Verify which storage owner meets
  the deadline, isolation and physical reclamation requirements under
  the configured limits.
- **P040-F2F-005.** Check whether the existing private retrieval
  carriers and handler selection can prove the full return binding.
  If they cannot, keep recovery disabled pending contract review.

## Next actions {#owners}

1. P024-F2F-001 owns local issuance and the [P072 registration gate](../072-capability-registry.md#f2f-consent).
   P042-F2F-006 owns encoding and parity against both frozen designs.
   Keep the unregistered grant disabled until registration and parity
   checks pass.
2. Run P040-F2F-002 with a recording return boundary. P040-F2F-004
   covers inventory and P040-F2F-003 covers release. P040-F2F-005
   must prove the live return before P042-F2F-004 qualification.
3. Try configuration, existing calls and composition in that order.
   Record the smallest failing input, owner and required guarantee
   before extending a port. Keep one receiver decision and one effect.
