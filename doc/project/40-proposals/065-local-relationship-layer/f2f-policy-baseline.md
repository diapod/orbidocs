# P065-F2F-001: Audience selection and direct-copy policy

Based on:

- `doc/project/40-proposals/065-local-relationship-layer.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md`
- `doc/project/40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md`

## Executive summary {#revision-1}

**Design frozen, revision 1, 2026-12-17.** This closes
[P065-F2F-001](../065-local-relationship-layer.md#f2f-tracker)
against the frozen [admission](../042-inter-node-artifact-channel/f2f-admission-baseline.md#revision-1)
and [permission](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#revision-1)
designs, both at revision 1. F-01–F-07 fix audience selection, peer
and owner evidence, attempt bindings, intake rules, limits and
[preference recovery](#restore). The [F2F01–F2F10 expectations](#acceptance)
form part of this design. Changing these decisions or expected
outcomes requires a new revision.

The optional profile leaves the Alpha release gate, ordinary AD routing,
registry and executable schemas unchanged. The examples illustrate
local data. Resolver, admission and restore checks still require
[execution evidence](#gates).

A selects recipients of a released publication. B independently decides
what A may leave in B's allocation. For example, A selects friends B
and C alongside Agora D. B accepts a comment privately and C declines.
Only A sees the omissions. B's storage decision gives A no right to
send a message. D's publication provides no evidence of either delivery.

## Context and problem

A class is local to the person making a choice. A node may represent
several people. A transport destination cannot stand in for any of
them. Resolving a group again after approval can change the audience.
Using the first positive membership to compute storage limits can
change the result when two classes trade places.

Use the existing relationship projection twice, once at each node.
Keep selection and admission as separate transformations of verified
inputs. The local records below illustrate their contracts. They add
no wire fields, public host capability or second relationship store.

## Frozen design decisions

### F-01. Who selects the audience {#selection}

Derive A from the [represented participant](../024-capability-passports-and-network-ledger-delegation.md#f2f-consent)
at approval. Require authority over the publication and the selected
operation. Reuse P024-009/010 for local representation. Reject a
missing, expired or ambiguous owner, including after restore. A caller
field, component ID or first configured operator cannot select A.

Expand an approved named route or an inline plan under host policy.
Keep the route revision and each selector's origin. In this profile a
relationship selector always resolves in A's space. A configured route
may name that selector. A configured list cannot replace its contents.
Check direct node selectors against the same approved recipients.
Apply A's blocks across verified aliases and the operator's egress
rules to every selector before any peer probe. An explicit node or
route cannot evade either check.
Require current release and classification even for an explicit list.
Disable peer selection by default. Leave D's own intent intact.

### F-02. Resolve with evidence {#groups}

Read class state and active memberships consistently for A. Reuse
`resolve_group_candidates(owner_ref, class_id)`, collect fact IDs and
transaction references, then resolve each candidate separately. If a
single snapshot is unavailable, verify the input revisions again before
approval and retry on drift. An unavailable membership set cannot be
treated as a complete list with a few missing routes.

| Relationship input | Local result for A | Permitted action |
| --- | --- | --- |
| Missing class or archived class | Distinguish the two reasons | Refuse that selector. |
| Active class with no eligible members | Empty audience | Zero peer attempts for that selector. |
| Unavailable or inconsistent evidence | Unresolved | Fail closed. Retry selection before approval. |
| Members known, no proven destinations | All omitted with reasons | No peer attempts for those members. |
| Some members lack routes or proof | Resolved subset and per-member omissions | Approve only the visible subset and use independent eligible requests. |
| All members resolved | Candidate bindings | Compare with the other selectors before scheduling. |

Apply this table to every class, including `trusted` and namespaced
classes. Never fall through to a namesake, even on a lookup error.
A missing route is not permission to substitute a different person.
Keep omissions in A's private review. A failed peer selector cannot
suppress independently authorized delivery to D.

### F-03. Who may receive from whom {#peer}

On B's node resolve one receiving owner from a verified local decision
and the agreed opaque recipient binding. Bind B's current allocation
through [P036-014](../036-memarium.md#f2f-storage). A standing rule
requires authenticated setup and current authority at use. B need not
keep a UI session open.

Resolve the forwarding participant in B's space using the approved
contact or invitation evidence. Require the
[P040 peer proof](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#issuer)
for personal consent. Verify the operation, peer, receiving owner,
attempt and fresh authenticated session challenge. Repeat for push,
outcome, live query and recovery under the respective authority.
An operator binding can support routing. It cannot identify which
participant on a shared node made this request. Use B's canonical
contact reference when one exists. A one-copy invitation may instead
bind a verified peer privately without creating a contact. Require a
stable accounting reference for that pair even then. A new invitation
or later contact creation must reconcile prior usage before admission.
Refuse ambiguous aliases or missing continuity before any lookup of
a prior result.

Check applicable blocks across the owner's current memberships,
independent local choices, blocklist and verified aliases before a
positive match. A current block wins even when another class is active.
Do not apply another owner's block. Operator-wide restrictions apply
separately. Retain the per-contact operator grant requirement for
each action involving an active `untrusted` member, even alongside
`friends`. Neither a class permit nor a prompt satisfies it. A revoked
membership cannot qualify the peer. Never infer consent from the
display projection, a nym, a route or the sender's class list.

### F-04. Pin each attempt before AD deduplication {#snapshot}

Illustrative private snapshot for one leg at A. Symbols stand for
verified local values. The enclosing approval pins the expanded route,
the complete approved set, any omissions and the shared budgets.

```json
{
  "owner/ref": "A",
  "contact/ref": "local-contact:b",
  "membership/fact-id": "mB",
  "binding/evidence-ref": "eB",
  "recipient/binding": "rB",
  "target/node-id": "node:B",
  "purpose": "direct copy",
  "transfer/class": "f2f-agora-record.v1",
  "transfer/digest": "d",
  "transfer/bytes": 1024,
  "terms/ref": "terms-B",
  "grant/id": "gB",
  "grant/digest": "dgB",
  "attempt/key": "b1",
  "valid/until": "2030-01-01T00:05:00Z"
}
```

1. Bind each leg to the approved release, representation, native ID,
   content type, size, digest, purpose, terms and deadline under
   [P042](../042-inter-node-artifact-channel/f2f-admission-baseline.md#attempt).
   Keep the evidence for each selection basis. A direct selection need
   not invent membership. Attach each pre-issued grant after expansion.
   For a prompt, bind the offered terms first and seal the returned
   invitation once before push. Never replace a pinned grant on retry.
2. Compare the complete delivery bindings **before** `resolve_targets`
   collapses node keys. Coalesce equivalent recipients, destinations,
   grants and terms within the same intent only. Retain each approved
   selection basis with its own prerequisites. Assign one opaque
   attempt key per resulting leg.
   Distinct owners or grants on one node require separate keys and
   requests with proven receiver isolation. Otherwise refuse the
   conflicting legs in either order. Selector priority cannot decide.
3. Apply the [P042 plan table](../042-inter-node-artifact-channel/f2f-admission-baseline.md#plans).
   Preserve outbound checks on the original plan and resolved targets.
   If a group could expand again, submit its checked explicit nodes
   with individual `inac/authorization` values. If a shared call cannot
   isolate classes, keys, grants and retries, split before sending.
   Preserve aggregate limits and P035's destination-bound handoff.
4. Before each emission recheck current owner, selection basis, binding,
   consent, release, grant, session and deadline as applicable to that
   step. Keep a merged leg only if at least one originally approved
   basis still suffices independently and no block applies. An explicit
   node produced by expanding a group has only that group's authority.
   Never add, reroute or substitute on retry.
   A changed route cannot replace approved targets. Require fresh
   approval for new terms or peers. After possible emission preserve
   the original binding for authorized readback. An unknown outcome
   never authorizes a replacement attempt.

### F-05. Receiver policy and precedence {#rules}

Use one effective rule per receiving owner, purpose, transfer class
and verified kind. Select by exact scope. Reject duplicate or ambiguous
rules. Resolve overlapping group allowances separately under F-06.
The following local example permits B to accept a short sealed deposit
from a friend. The operator permits this use of the class for B only.
B independently opts in. The predicate reference identifies an approved
active-membership check for `friends` and the stated action and scope.

```json
{
  "owner/ref": "B",
  "policy/revision": 7,
  "operator/class-permits": {"friends": ["memarium.custody-accept"]},
  "owner/rule": {
    "purpose": "sealed deposit",
    "transfer/class": "f2f-memarium-blob.v1",
    "kind": "sealed",
    "class/ids": ["friends"],
    "predicate/ref": "relationship-policy-predicate:f2f-short-custody",
    "action/kind": "artifact.custody.accept",
    "effect/scope": "artifact.custody:short-ttl",
    "intake": "automatic",
    "retain": "best-effort",
    "max-seconds": 3600,
    "overflow": "refuse"
  }
}
```

The host joins independently authorized inputs. B's participant
authority cannot write the operator part. Store the operator's explicit
class permissions in local F2F policy scoped to B and the action.
Leave seeded classes intact. The example requires a current custody
passport and available capacity. It confers no right to sign, read,
display, return or forward a copy. The predicate ID is illustrative.
Check the predicate's actual limits against the reserved class and
private target. The Node example for `memarium-blob.v1` in
`community` cannot authorize this transfer.

| Gate | Decision |
| --- | --- |
| Defaults and denials | Start with intake, retention, display and rotation off. Missing owner policy, a block, stale evidence or an operator denial stops the operation. |
| Operator scope | For standing intake require a permitted action for an active class under the seed allowlist or an explicit local class permit. Operator ceilings always apply. `ad.direct-target` only concerns selection. |
| Owner scope | Require B's explicit rule. For automatic intake the **same** active membership must satisfy class permission, owner rule and approved predicate. Never combine partial matches across classes. A failed, quarantined or indeterminate check gives no automatic admission or fallback prompt. |
| Prompt | Only a configured prompt may request B's decision on the exact offer. Bind approval to one attempt. Recheck terms before commit. Neither prompting nor repeating acceptance changes contacts. |
| Grant | Check one complete [P040 matrix row](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions) with exact issuer, caller, recipient, class, media type, usage and revocation evidence. A standing rule may use an existing grant. It cannot issue or renew one. |
| Disposition | Apply the [P042 disposition](../042-inter-node-artifact-channel.md#f2f-disposition) within the authorized bounds. A promise and every sealed transfer require custody. Without a permitted target and lifetime refuse the write. |

For automatic intake intersect active memberships with the permitted,
requested and predicate classes. Refuse an empty intersection. Evaluate
a qualifying membership within this intersection. Do not rely on which
class happens to appear first. Verify the predicate's owner against B.
If the evaluator cannot represent the verified pair, decline automatic
intake and record the missing input. Never relabel an operator as the
forwarding participant.

An independently configured prompt may admit a verified nonmember.
Check the peer, blocks, operator restrictions and the prompt's own
conditions first. For prompted readable best effort require explicit
approval before issuing a single-use invitation. The prompt alone
cannot reserve storage or report readiness.

Apply `memarium.custody-accept` to standing custody, including
committed readable transfers. A standing readable best-effort rule
requires an explicit local class permit for `inac.direct-copy`.
Refuse that row even with the permit until
[P024 and P072](../072-capability-registry.md#f2f-consent) register it
and verify parity. Neither Messaging consent, a service passport nor
the custody predicate replaces it. Check permission for plaintext
exposure to B's node before transmission. Treat human read, display,
forwarding, outcome, availability and return as separate decisions.

Pin B's decision and input revisions through offer, push and commit.
Revalidate on retry and after restore. A predicate TTL alone cannot
extend the earliest expiry of required evidence. At expiry refuse.
A policy change cannot redirect a pending write. Withdraw automatic
intake without silently cancelling a live storage promise.

### F-06. Effective limits {#limits}

Use the [P065 allowance fixture](../065-local-relationship-layer.md#f2f-overrides)
for each verified kind. Resolve all active group memberships of the
forwarding contact in B's space, including groups that only supply
limits. A predicate's first matching class is insufficient. Apply
the following independently to records, bytes and maximum seconds.

```text
requested(field) = first present of
    contact override
    minimum of the matching group overrides that specify field
    finite receiver default
```

Reject unknown references, nonpositive values and overflow. Separate
denial from numeric limits. Apply all applicable ceilings, including
the operator's and B's. Keep time, transfer bounds, use counters and
live inventory distinct. P065 returns the effective limits and stable
local accounting references. [P040](../040-custodial-redelivery-and-tombstones.md#f2f-limits)
checks node, owner, contact, kind and contact-within-kind budgets
together, including reservations across devices and stores. It owns
debits, [deadlines](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#lifetime)
and rotation. No group, route, grant or device creates another allowance.

A sender hint cannot choose a cheaper bucket. Bound provisional work.
At offer, require independent family evidence if any possible readable
kind would change the authorization, prompt, target or required terms.
Otherwise allow only terms safe for every still possible kind.
Verify the actual family and encoded length before admission. Charge
a sealed deposit solely to its outer kind. Never inspect the inner one.

Recompute on admission, commit and retry. A lower cap suspends new
allocations that no longer fit. Honor existing terms and reconcile old
charges before admitting under a verified rebind. A replacement contact
with the same label inherits nothing. Exact authorized outcome readback
does not allocate again. Default to refusal on overflow. Only B's
separate opt-in permits P040 to consider eligible oldest copies.

#### Recovering the receiver's preferences {#restore}

Store the numeric defaults and overrides with B's private contact
settings in [S032](../../60-solutions/032-local-relationship-layer/032-local-relationship-layer.md).
Key them by owner, kind and local class or contact reference. Replay
revisions and removals from the sealed `local-relationship` snapshot
and events. Cover these preferences in both the [S026 recovery bundle](../../60-solutions/026-pseudonym-vault-and-key-roles/026-pseudonym-vault-and-key-roles.md)
and the stopped profile backup. Prove export and restoration separately.
The existing archive inventory alone does not establish either for
these preferences.

Restore values only for the verified owner. Keep recovered settings
inactive until their revision and subjects reconcile with current
state. Preserve newer edits and removals. Distinguish an intentional
absence of an override from missing recovery data. A valid archive
alone cannot prove it is current. Without a trusted current revision,
require a fresh owner decision on the recovered limits. For missing
or unresolved entries suspend affected intake until repaired or
explicitly replaced. No review can waive usage reconciliation.
Never silently substitute a more generous default. Recheck current
membership, operator ceilings and P040 usage including reservations.
Recovery of a preference conveys no grant, automatic intake, rotation
or display consent. Keep payloads, claims and counters out of the
preferences. P040 governs their disposition separately.

### F-07. Implementation recommendations and evidence {#reuse}

**Source review, Node `16e6cbe7e`.** These are code observations.
The following probes still need execution. Try configuration, then
existing calls, then composition. Record the smallest failing input,
expected and observed results and owner before extending any port.

| Reuse first | Probe and missing guarantee |
| --- | --- |
| `local-relationship-core/src/lib.rs` and `daemon/src/local_relationship_store.rs` | Read current classes alongside owner-scoped candidates. Empty results alone collapse missing, archived and empty. The class upsert edits metadata without a grant allowlist input. Test the separate owner-scoped permit. |
| `daemon/src/artifact_delivery_bindings.rs` | The group adapter takes the first operator. An empty `trusted` or custom group can yield `None`, permitting configured fallback. A partly routable group can omit members silently. Exercise the host snapshot before that conversion. |
| `artifact-delivery-core/src/lib.rs` and `artifact-delivery/src/lib.rs` | Reuse plan expansion, concrete resolution and outbound checks. Deduplication compares node keys and provenance. The runtime can copy a plan key into each request. Capture the actual grants and distinct attempt keys at dispatch. |
| `daemon/src/endpoint_routes/relationship.rs` and `local-relationship-core/src/lib.rs` | Reuse current binding verification and `evaluate_predicate` for their supported inputs. A newest operator binding cannot prove a particular sender. A first class match proves neither a class permit nor all applicable limits. Filter by owner before checking blocks. |
| `ad-host/src/transport.rs` and `inac-host/src/lib.rs` | A supplied authorization can bypass the offer. Peer allowlists and automatic admission can precede V1 checks. Test the reserved classes at P042-F2F-006 and P042-F2F-002. Keep ordinary traffic unchanged. |

Keep both decisions local. Give a pure JSON-e Flow only the verified
purpose, permitted outer kind, length and bounded policy result needed
to select a disposition. Validate static and Flow results identically.
Keep credentials, contact and group references, unresolved members,
policy reasons and raw inventories out of Flow, peer replies and
ordinary logs. Return denials without revealing whose rule failed.

## Trade-offs

Explicit snapshots cost a local read per approval and fresh checks
before emission. Independent calls can cost more than a shared stage.
They preserve the audience when node deduplication would lose a grant.
A standing rule reduces prompts but cannot hide the V1 issuer from the
sender or prevent a recipient from recognizing a public digest.
Withhold the offer if that disclosure is unacceptable.

## Failure modes and acceptance {#acceptance}

Extend [P042's controlled fixture](../042-inter-node-artifact-channel/f2f-admission-baseline.md#fixtures)
and [P040's permission cases](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#acceptance).
Run each selector plan from clean local state. Compare normalized
bindings before deduplication and capture each intended emission at a
recording transport. Compare by recipient and terms, allowing fresh
opaque keys between runs. Record refusals and absent effects as well
as successes. Keep the fixture local and use synthetic identifiers.

Use ordinary participants A and B. Add A2 on A's node and B2 on B's.
Give A and A2 different `friends` groups. B accepts A and blocks A2.
B2 accepts A2 and blocks A. Give each positive pair independent valid
proofs and grants. Reverse operator and selector order. Run each
negative variation separately against an otherwise valid control.

| ID | Policy input and required result |
| --- | --- |
| F2F01 | Compare inline group, explicit nodes and named route to D, B and C. Use prompted B and independently authorized C. Verify identical approved bindings, distinct grants and peer keys at dispatch. Repeat with sharing off and with a forged owner. Neither emits a peer offer. Change the named route before dispatch and retry. No substituted destination receives an offer. |
| F2F02 | Give missing, archived, empty, unavailable and partly routable groups configured namesakes. Use a custom class for archival. Test empty `trusted` too. Check every [group result](#groups). D stays independent. Lose B's reply. A2 cannot recover A's outcome. At 300 s refuse attempt readback and require separate live-query authority. |
| F2F03 | With intake off, a peer allowlist alone never admits. Compare static and pure Flow outputs under B's opt-in. Change the owner, target or rule before commit. No redirected write, fallback, relay or implicit contact change. |
| F2F04 | Exercise all four owner pairs. Swap the sender proof, recipient, grant or challenge. Block an alias while a different membership is active. Refuse before cached results. Reverse duplicate and conflicting selectors on one node. Collapse exact matches only. Split safely or refuse conflicts in both orders. Apply the selection and prompt cases below. |
| F2F05 | B permits storage with display off. Enable one view, then withdraw it. An independent D observation survives. B2 sees no preview, count, conversation clue or private provenance from B's copy. |
| F2F06 | With the [sealed rule](#rules), remove the operator permit, B's opt-in or the custody grant in turn. Refuse each. Split permit and predicate across classes and refuse. On success use only the sealed bucket. No read, display, readable fallback or return without separate authority. |
| F2F07 | Withdraw automatic intake, a grant and a view separately. Revoke before push and before commit. Expire required evidence while a predicate result is cached. Refuse the new effect at expiry. Preserve independent promises. Never repost after removal at D. |
| F2F08 | Receive a released rumor from A and C and through D. Charge each authorized forwarder independently. Count no extra source. Replaying a receipt after influence withdrawal cannot restore it. |
| F2F09 | Reverse the two groups in the [limit example](../065-local-relationship-layer.md#f2f-overrides). Expect 4 records, 2 MiB and 86400 s, then 8 records for Ola, capped at 5. Remove the override at 5 live copies. Preserve all five and stop new allocations. Repeat across restart and rebind. A forged cheaper kind never buys room. |
| F2F10 | Withhold release or prohibit identifiable direct delivery. No peer probe or sealed substitution. Inspect both success and refusal traces. No group, private limit, other recipient, secret or hidden content reaches an unauthorized observer. |

**F2F04 selection.** Expand the group to explicit AD nodes. Remove B
and add a friend after approval. Neither receives a new offer. Repeat
with B also selected independently by A. Send to B once on that
surviving basis. In a separate run block B before dispatch and refuse
both bases in either order.

**F2F04 prompt.** Give a verified nonmember an independently authorized
prompt with automatic contact creation enabled. Set a one-record cap.
Accept once and read back the outcome. No contact changes. A second
invitation cannot create another slot while the first claim is live.
With both `untrusted` and `friends` active, remove the required individual
operator grant. Refuse both prompted and automatic paths before any
prompt or debit. An automatic refusal never opens a prompt.

**F2F09 recovery.** In a separate run set Ola's comment limit to one
and retain both group overrides. Round-trip each [backup](#restore)
into an isolated profile. Recover one for Ola, four for another member
of both groups and three for an unrelated contact. Check the byte and
time limits too. With one outstanding claim for Ola, refuse a second
slot even with fresh authorization. Try B2 as owner, an unresolved class, a
reused label, a missing preference set and an older cut preceding a
removal. None may silently widen access or revive a deleted override.
On a new device present a valid older backup allowing eight before
the change to one, with no current revision available. Require owner
review and usage reconciliation before intake. Reapply a lower
operator cap. Verify no consent revival or usage reset.

## Checks after the design freeze

- **P065-F2F-003.** Check that existing host calls preserve one
  owner-scoped selection and distinct grants up to dispatch. Compare
  explicit requests with group and named plans before changing AD.
  Exercise verified personal evidence at the predicate boundary.
  If a required binding is unavailable, refuse and record the missing
  input. Do not satisfy a personal rule with the node operator's identity.
- **P065-F2F-002.** Repeat with live admission and run [F2F09](#acceptance)
  through both backup paths. Verify owner isolation, fresh consent
  and reconciliation of outstanding claims after restore.

## Next actions {#gates}

1. Use the frozen policy decisions as recorded inputs to P042-F2F-005
   for static and Flow parity. This check can run independently of
   the resolver probes.
2. P065-F2F-003 exercises the resolver and host policy with recorded
   verified inputs and recording ports. Reuse the group and owner
   scenarios in `node:tools/acceptance/story-010-operator/`. Check every
   P040 row at the policy boundary. While `inac.direct-copy` is
   unavailable, exercise C's standing consent with a committed readable
   custody grant. Apply the P042 split rule for incompatible plans.
   Compare compatible plans separately with matching terms.
   Test the pending ID as a refusal.
   A prepared grant cannot qualify issuance.
3. [P024-F2F-001](../024-capability-passports-and-network-ledger-delegation.md#f2f-tracker)
   proves real issuance. Repeat the pre-issued readable best-effort
   case positively at live integration after registration and parity.
   [P042-F2F-002](../042-inter-node-artifact-channel.md#f2f-tracker)
   requires both the resolver probes and disposition parity. Recheck
   the live policy at P065-F2F-002 before P042-F2F-003 composes routes.
   P042-F2F-004 owns four-node qualification of all ten cases.
