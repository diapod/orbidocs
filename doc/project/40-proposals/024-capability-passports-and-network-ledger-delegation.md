# Proposal 024: Capability Passports and Network Ledger Delegation

Based on:
- `doc/project/40-proposals/014-node-transport-and-discovery-mvp.md`
- `doc/project/40-proposals/017-organization-subjects-and-org-did-key.md`
- `doc/project/40-proposals/021-service-offers-orders-and-procurement-bridge.md`
- `doc/project/40-proposals/023-federated-offer-distribution-and-catalog-listener.md`
- `doc/project/20-memos/participant-assurance-levels.md`
- `doc/project/60-solutions/000-node/000-node.md`

## Status

Accepted

## Date

2026-03-31

## Executive Summary

The current Node runtime can trust local sovereign operators and can project
participant assurance levels, but it cannot yet delegate infrastructure
capabilities from one trusted Node to another through one portable,
verifiable artifact.

This proposal introduces `capability-passport.v1` as that general delegation
artifact.

The decisions of this proposal are:

1. infrastructure capabilities delegated to other Nodes must be expressed as a
   signed `capability-passport.v1` artifact rather than as ad-hoc config,
2. passport signing proves issuer consent, while authority is interpreted by the
   concrete capability profile; infrastructure profiles such as
   `network-ledger` require a local participant whose derived assurance level is
   `sovereign-operator`,
3. the signing format is deterministic canonical JSON with the `signature`
   field omitted from the signed payload,
4. `network-ledger` is the first concrete delegated infrastructure capability,
5. network settlement must use a dedicated async adapter layer rather than
   extending the synchronous local `SettlementLedger` trait,
6. hard-MVP discovery for delegated infrastructure capabilities is static
   config pinned by a trusted sovereign issuer, not gossip or dynamic
   marketplace discovery.
7. publisher-signed capability templates for built-in modules are signed
   recommendations, not executable authorization grants,
8. capability identifiers must distinguish formal global names from
   identity-anchored sovereign names so private or deployment-local capability
   namespaces do not collide.

This keeps the stratification clean:

- local settlement remains a small synchronous write/read core,
- network settlement becomes a separate async adapter boundary,
- trust delegation is modeled once and can later be reused for `escrow`,
  `oracle`, or other attached infrastructure roles.

## Context and Problem Statement

The current settlement rail is deployment-local. Each Node rebuilds ORC account
balances from its own append-only `LedgerFact` stream and treats that local
ledger as the source of truth.

That is sufficient for hard-MVP single-deployment operation, but not for a
multi-Node shape where one Node should act as a trusted infrastructure service
for others, such as:

- a shared network ledger,
- a settlement escrow,
- a dispute oracle,
- or any future bounded infrastructure role.

Without one explicit delegation artifact:

- Node-to-Node trust for infrastructure roles lives in configuration folklore,
- remote capabilities cannot be audited as signed facts,
- the same trust problem will be re-solved separately for every role.

The current transport and identity proposals already define:

- canonical `node:did:key:...`,
- canonical `participant:did:key:...`,
- sovereign operators as a special trust class orthogonal to ordinary
  identity assurance.

What is missing is one general artifact that says:

> this sovereign operator, on this issuing Node, delegates this infrastructure
> capability to that target Node, under this scope, until this expiry.

## Goals

- Define `capability-passport.v1` as the general signed delegation artifact for
  infrastructure capabilities.
- Freeze the canonical signing rules for the passport.
- Freeze the minimum verification algorithm used by receiving Nodes.
- Define `network-ledger` as the first concrete capability delegated through a
  passport.
- Freeze `NetworkLedgerAdapter` as an async boundary distinct from the
  synchronous local settlement trait.
- Freeze static-config bootstrap for the first hard-MVP network-ledger
  deployment profile.
- Freeze the sovereign capability-id syntax and the corresponding wire-
  advertisement projection.

## Non-Goals

- This proposal does not define dynamic capability discovery, gossip, or
  marketplace-based routing for infrastructure roles.
- This proposal does not define the message format or request/response
  framing for remote settlement operations. It only freezes the delegation
  artifact, the adapter boundary, and the transport choice (peer channel).
  The ledger wire protocol — typed message pairs, correlation IDs, and
  serialization contract — is a separate future specification.
- This proposal does not redefine `node-identity.v1` or participant/org
  identity contracts.
- This proposal does not define organization-level multisig issuance of
  passports. Future multi-sig issuance is modeled as a separate endorsement or
  custody bundle attached to the passport, not as multiple unrelated signatures
  pasted onto one passport.
- This proposal does not define passport transparency logs or revocation
  gossip. Revocation's durable source of truth is an append-only revocation
  fact; short-lived denylists are allowed only as projections/caches.

## Decision

### 1. `capability-passport.v1` as the General Delegation Artifact

Infrastructure capabilities delegated to another Node MUST be expressed as one
portable signed artifact:

- `schema = "capability-passport.v1"`
- `passport_id = "passport:capability:..."`
- `node_id = "node:did:key:..."` of the target Node receiving the capability
- `capability_id = "network-ledger"` or another stable capability name
- optional `capability_profile = { ... }` carrying human-readable display
  metadata and content-addressed machine schema references
- `scope = { ... }` capability-specific parameters
- `issued_at` RFC 3339
- `expires_at` RFC 3339 or `null`
- `issuer/participant_id = "participant:did:key:..."`
- `issuer/node_id = "node:did:key:..."`
- `revocation_ref = null | "node:did:key:..."`
- optional `issuer_delegation = { ... }` when the passport is signed by a
  scoped proxy key (see Proposal 032)
- `signature = { "alg": "ed25519", "value": "..." }`

The passport is an auditable delegated or consent fact. It does not itself
create trust out of nothing. Trust derives from profile-specific local policy:
for infrastructure delegation, policy recognizes the issuing participant as a
sovereign operator and accepts its delegation authority; for consent profiles,
policy may require additional counter-signatures or attestations.

`capability_profile`, when present, is part of the signed passport payload. It
may include:

- `display/name`,
- `description`,
- `lang`,
- `doc/ref`,
- optional `doc/url` as a human convenience mirror,
- `schema/id`,
- `schema/ref`,
- `schema/media-type`.

`schema/ref` is a content-addressed Orbiplex reference to a
`capability-schema.v1` artifact. Receivers use it to fetch a machine-readable
contract through the planned P028 AD/INAC acquisition profile or another local
cache, not as a trust shortcut. Admitted external pull uses P088 and converges
on AD inbound admission. This delivery binding is planned under P024-008;
trust still comes from passport verification and local policy.

### 2. Signing Authority Is Profile-Scoped

**Whisper dependency.** For [DOK-01 r1](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#use)
an epoch grant permits a class of uses. Require the current
participant's authority for each owner action as well. Bind the
selected use, module delegation and session generation to review.
On transfer, logout or a changed epoch refuse a new effect from
the old handle. For the [DOK-09 candidate](015-nym-certificates-and-renewal-baseline/participant-publication.md#ownership)
verify a sealed local binding in each port without an explicit
recipient. Apply the represented participant checks independently
of module authority. Repeat EC04 and PP02 after replacing either
incarnation and after activation loss. No public owner field.

Every capability passport is signed by a participant issuer, but not every
passport profile has the same authority rule.

For v1 high-impact infrastructure profiles such as `network-ledger`,
`seed-directory`, `escrow`, or `oracle`, only a participant whose derived
assurance level is `sovereign-operator` may issue a valid capability passport.
This does not mean that `IAL5` replaces ordinary identity proofing. It means
that infrastructure delegation is governed by software-pinned sovereign trust,
not by phone or government-ID attestation.

Other profiles may define narrower consent semantics. For example,
`node-primary-operator` is a virtual operator-binding capability: the participant
passport means "I consent to be the primary operator of this Node", and the
binding becomes effective only when the target Node also signs an acceptance
artifact.

Issuer verification therefore proceeds in two stages:

1. parse `issuer/participant_id` from the passport,
2. apply the authority rule for the specific `capability_id`.

If the issuer does not satisfy the profile-specific policy, the passport MUST be
rejected even if the signature is cryptographically valid. For `network-ledger`
and the other critical infrastructure profiles listed above, that policy is
still sovereign-operator issuance.

#### Private consent for direct copies {#f2f-consent}

Under [P040-F2F-001 revision 1](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#issuer)
an authenticated participant may issue a direct V1 consent solely for
that participant's allocation at the receiving node. Check the trusted
owner binding, explicit decision, signing purpose and operator ceilings
before signing. Require the exact target node, issuer, authorized caller,
profile, class and finite validity from the [permission matrix](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions).
Resolve the signed grant against the current private decision at use.
Reject ambiguous recipients, other allocations, stale bindings and
withdrawn grants. A node signature or successful signature check alone
cannot establish the participant's mandate.

For [P065 personal consent](065-local-relationship-layer/f2f-policy-baseline.md#peer)
keep local representation and remote caller proof distinct. Verify
the sender against the approved contact or invitation, operation,
receiving owner, attempt and fresh session challenge. A second sender
on the same node must fail even when the caller node ID matches.
Exercise both directions with two owners sharing each node.

Reuse the ordinary signing and revocation primitives behind a constrained
issuer. Never expose a general signing operation, relax the existing
sovereign issuer check or publish private consent as a service.
Keep [limited Messaging grants](076-limited-messaging-grants-decision.md#decision)
and P024-014 separate. For recovery, restrict each single-use invitation
to its bound request or exact return under [F-02](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return).
For one copy bind the digest and enforce a single use independently.
A profile without a use counter requires explicit repeatable consent.
Refuse unsupported suites or carriers. Do not silently downgrade.

##### Private consent after identifier cutover {#f2f-cutover}

[P024-F2F-002](#f2f-tracker) owns the successor to the private V1
profile. At [P104-013](104-post-quantum-cryptographic-migration.md#73-keys-and-identifiers)
disable live F2F on any path without a qualified current profile.
Preserve independent Agora publication. Keep the frozen V1 combinations
as pre-cutover controls. Never rewrite signed IDs or infer consent
from succession, a V3 service grant or a Messaging delegation.

**Reuse and boundaries.** Use P024-010 for the local participant mandate,
P024-F2F-001 for constrained issuance and [S006](../60-solutions/006-capability-binding/006-capability-binding.md#f2f-consent)
for verification. Preserve the [four permission rows](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions),
including single use, explicit repeatability, limits and withdrawal.
Reuse the [P072 registration check](072-capability-registry.md#f2f-consent)
from P024-F2F-001. At Schema Gate compare existing scope readers and
freeze a distinct version discriminator and exact projections. No version
is allocated here.

###### Probe plan revision 1 {#f2f-probes-r1}

**Probe plan frozen, revision 1, 2026-12-17.** P024-F2F-002 remains
`todo` until Node reproduces the issuer and verifier results below.
The freeze covers the three checks, their controls, expected outcomes
and completion evidence. Changing them requires a new plan revision.
Schema Gate, carrier checks and live recovery remain separate.

1. **Grant.** B directly signs a fresh grant for B's current allocation.
   Bind the federation, issuer and issuing node, target node, sole
   caller node, capability, exact profile and terms, fresh ID and finite
   validity. Verify the `participant:did:obx` and `node:did:obx` bindings
   against P104-016 descriptors and the approved local and peer evidence.
   Pin ID and full signed digest in the private decision. Recheck status
   before readiness, emission and commit. Bind a signed withdrawal to
   the exact grant and issuer. Refuse stale, conflicting or unknown status.
   For a surviving V1 hold, reconcile the original private decision
   and withdrawal history first. Only the proven continuing issuer
   may attest current status or withdraw that hold under a new key.
   Sign the original ID and digest, decision revision, status and
   observation time. Refuse future observations, revision rollback
   and disagreement with the current private decision. Enforce the
   original freshness limit or a shorter one. A positive proof cannot
   clear a withdrawal or authorize another transfer. Test a new key
   without continuity and a still-fresh positive replayed after
   withdrawal and restart.
2. **Personal caller.** When consent is personal, A proves possession
   of the signing key independently bound to B's approved contact or
   invitation. Cover the federation, both nodes, the opaque recipient
   binding, direction, operation, attempt, descriptor and terms digests,
   deadline and a fresh challenge from the verifier on the pinned
   session. Bind the grant ID and full signed digest when present.
   A pre-grant proof can request a prompt only. Repeat with the issued
   grant before readiness. Challenge push, outcome, availability,
   request and return independently. For a live query bind the original
   deposit tuple and current query permission. Never require the lost
   receipt or let a spent grant authorize the query.
   Never disclose a global participant ID where the approved binding
   requires a pairwise key.
3. **Verification.** Reuse P104-020 composite records and
   `mldsa87+ed448@v1` for grant, status, withdrawal and caller proofs.
   Pin distinct signing domains, exact `JcsV1` preimages and expected
   keys per role. Require both components. Compare preimages and key
   IDs across Rust and Python, then cross-verify both sets of signatures.
   Independent signatures may differ. Retry with the original signed
   grant bytes. A valid session proves only its node.
   Fail closed on missing personal evidence, including after reconnect.

**Acceptance.** Exercise prompted, standing, committed and sealed cases
with two ordinary participants per node. Swap participants while keeping
the node fixed and both controls allowed. Substitute a service passport,
old ID, mixed suite, wrong domain, grant, session or expired challenge.
Reject before prompt, lookup, debit or payload as applicable. Test
withdrawal through restart. Keep the unregistered-ID refusal in both
profiles. Run the pre-issued readable best-effort positive only after
registration and registry parity. Record both outcomes separately.

**Completion evidence.** Run the ordinary issuer and S006 in Node with
controlled successor identities. Pair each refusal with an allowed
control and vary one input at a time. Invalidate each signature
component separately and require refusal in both cases. For F2F04
record which caller and recipient passed. For F2F06 distinguish
availability, request and return decisions, including the lost-receipt
case. Observe which protected operations the verifier prevented.

For each variation retain the plan, Node, registry and fixture revisions,
reproducible command, clock, expected and observed decisions, refusal
point and calls made or omitted. Keep comparisons local and redact
exported evidence. Missing positive or negative results leave the task
open. Supply verified fixtures to [P042-F2F-006](042-inter-node-artifact-channel.md#f2f-proof)
and repeat the authority checks during the [F2F06 transition](040-custodial-redelivery-and-tombstones.md#f2f-cutover).
A fixture pass alone cannot authorize live traffic.

#### Service scope at the P104 identity cutover {#service-scope}

**P024-014, implementation pending.** The [P076-049 r3 service profile](076-federation-identity-and-network-selector/service-evidence-baseline.md#scope)
needs a passport for a composite node. Keep v1 authority rules and
the v2 limited-grant reader separate. Use `capability-passport.v3`
only for the registered service capabilities admitted by this profile.
The initial profile admits exactly `seed-directory` and `agora.relay`.
Adding another ID requires the same profile revision at all readers.
A local capability registration cannot widen the set. Require a direct
participant operator signature and the named node's acceptance.
Neither can substitute for the other. The pair grants only the stated
service scope. Apply local operator policy independently. Keep ledger,
grant and privileged infrastructure delegation on their own profiles.

- Bind the schema, federation ID and verified Genesis digest, fresh
  passport ID, participant and node IDs, their P104-016 signing
  descriptors, exact capability, allowed operations and callers,
  `issued-at` and finite `expires-at`. Check each derived ID,
  role and key. Require `issued-at <= now < expires-at` at use.
- Both sign the same closed ASCII JcsV1 object omitting only
  `issuer-proof` and `node-proof`. Use one bare P104 §7.2 record per
  role with domains `capability-passport.v3/issuer` and
  `capability-passport.v3/node`. No proxy or v1 framing. Compute
  `passport-digest` over the complete canonical object using the
  [service digest encoding](076-federation-identity-and-network-selector/service-evidence-baseline.md#bytes).
  A retry must reuse those bytes. Refuse different digests for the
  same lineage, operator and passport ID. Renew under a new ID.
- Either original signer may withdraw this scope. For
  `capability-passport-revocation.v3` sign the JcsV1 object omitting
  only `proof`, using that schema literal as domain. Bind the lineage,
  exact passport ID and digest, role and withdrawal time. Verify
  against the original signed passport. Withhold reliance while target
  evidence is unresolved. A service endorsement cannot revive scope.

##### Service passport fields (P024-014) {#service-wire}

**Implementation candidate, 2026-12-17.** Supply these inputs to
[P076-050 F-01](076-federation-identity-and-network-selector/service-evidence-implementation.md#passport).
Use closed ASCII objects and the strict raw input, UTC, JcsV1 and
digest rules of [P076-049](076-federation-identity-and-network-selector/service-evidence-baseline.md#bytes).
Every listed member is required. Reject duplicates before map
construction, nulls and additional members.

| Object | Members |
| --- | --- |
| Passport | `schema` = `capability-passport.v3`, `federation-id`, `genesis-digest`, `passport-id`, `issuer-id`, `issuer-key`, `node-id`, `node-key`, `capability-id`, `scope`, `issued-at`, `expires-at`, `issuer-proof`, `node-proof` |
| Scope row | `operation`, `callers` |
| Withdrawal | `schema` = `capability-passport-revocation.v3`, `federation-id`, `genesis-digest`, `passport-id`, `passport-digest`, `role`, `revoked-at`, `proof` |

- Bind the selector and raw Genesis pin of the same verified lineage.
  Append the canonical unpadded base64url encoding of 32 fresh random
  bytes to `passport:capability:` for the ID. Require a positive
  interval. Recompute the `participant:did:obx` issuer and `node:did:obx`
  recipient from their respective P104-016 signing descriptors
  (`suite`, `public-key`). Use `mldsa87+ed448@v1` for both. Select the
  expected signer by role before checking either bare P104-020 proof.
- Use a nonempty `scope` array in strictly increasing ASCII operation
  order. Each row has its own nonempty `callers` array of strictly
  increasing exact `node:did:obx` IDs or exactly `["public"]`.
  Never combine callers across operations. `public` adds no caller
  restriction at this layer. It cannot grant anonymous access, relax
  topic policy or override any service admission check. Resolve a named
  caller from the authenticated peer, never from request text.
  A public passport exposes any named callers. Show that list before
  signing and keep private access lists out of public evidence.
- For `seed-directory` use the [query modes](../../schemas/seed-directory-query-attestation.v1.schema.json)
  `adv-get`, `adv-list`, `cap-node`, `cap-query` and `revocations`.
  For `agora.relay` use the [query modes](../../schemas/agora-query-attestation.v1.schema.json)
  `topic-records` and `subject-records`, plus `ingest` for a submission
  subject to [P035 admission](035-agora-topic-addressed-record-relay.md).
  These are operation names only. A v1 response proof does not qualify
  on the revised path. Reject unknown operations, wrong capabilities,
  prefixes and wildcard matching. P025 discovery reads stay open.
  A caller outside the scope can still discover the offer. That caller
  cannot rely on its official status for the excluded operation.
- For withdrawal resolve `role` (`issuer` or `node`) to the corresponding
  original descriptor. Match the exact lineage, ID and complete digest.
  Reject a withdrawal predating issuance. A future withdrawal cannot
  count as current proof. A valid withdrawal removes the whole scope.
  It cannot be reversed by a fresh endorsement of the same passport.
  Use the issuer from the verified original even when the node signs
  the withdrawal. Another issuer can choose the same passport ID.
  Apply the [target and conflict rules](076-federation-identity-and-network-selector/service-evidence-implementation.md#cache)
  before projecting an ID into a local view.

**Acceptance.** Exchange both v3 records between Rust and Python.
Use one passport with `cap-node` limited to a specified node followed
by `cap-query` open to both nodes. A different node may use only the
latter under that scope. Reject a mixed public and named caller list.
Test both authorized withdrawal roles, a swapped role, an
unknown operation, an absent second proof, a changed offer with one
old proof, repeated identical bytes, a second digest at the same ID
and a renewal. Run [SI01, SI05 and SI09–SI10](076-federation-identity-and-network-selector/service-evidence-implementation.md#acceptance)
with P076-050. Supply the positive and negative passport fixtures
independently so P024-014 can finish before that joint run.
Supply two issuers using the same ID and a conflicting pair from
one issuer for [SJ05](076-federation-identity-and-network-selector/service-evidence-integration.md#offers).
Only matching verified offers can accumulate directory weight.

### 2a. Publisher-Signed Capability Templates for Built-In Modules

Built-in modules MAY be distributed with publisher-signed capability templates.
A template is a signed statement of software intent, not an executable
authorization grant.

The template answers:

- which built-in module or package asks for a host capability,
- which `capability_id` and profile it expects,
- which minimal scope it requests,
- which package or component digest the request belongs to,
- who published that recommendation.

The local Node MUST NOT treat a publisher template as authority to use a host
capability. Host capability use still requires either:

- a local capability passport issued or accepted by local operator policy, or
- an externally fetched executable passport whose issuer is explicitly trusted
  by local policy for that exact capability and scope.

Resolution order is:

1. local deny or local disable wins and stops resolution,
2. local executable passport wins over any publisher template,
3. configured external passport sources MAY be queried only when local policy
   names the source and trusts the issuer for the requested capability/scope,
4. publisher templates MAY be used to recommend or auto-issue a local passport
   only when local policy enables that behavior,
5. otherwise the request is denied as missing authorization.

This lets a packaged built-in module declare "I normally need
`memarium.write` for the community space" without giving the software publisher
standing authority over a local Node's Memarium. Local configuration remains the
point where authority enters the system.

If auto-issuance is enabled for built-ins, the Node signs or accepts a local
passport derived from the template and records the template id and digest in
audit metadata. Revoking or replacing the local passport immediately shadows the
template. A local deny also shadows the template, even if the package is still
installed.

Externally fetched executable passports are acceptable only through
operator-configured sources such as an organization policy server, a static
deployment bundle, or a community governance issuer. A module MUST NOT fetch its
own host-capability passport from the network and present it as a bootstrap
authority path. That would collapse the separation between software identity and
local authority.

### 3. Canonical Signing Format

The signed bytes are the deterministic UTF-8 bytes of the passport encoded as
canonical JSON with:

- object keys sorted lexicographically,
- arrays left in original order,
- no insignificant whitespace,
- the top-level `signature` field omitted entirely from the canonical payload,
- the top-level `issuer_delegation` field omitted when present. It carries a
  separate principal signature and is verified as a separate proof.

The signature algorithm is Ed25519.

The signing and verification algorithm is:

1. clone the passport payload without `signature`,
2. serialize it into canonical JSON,
3. sign those bytes with the issuer participant's Ed25519 key, or with the
   delegated proxy key named by an inline `issuer_delegation` proof,
4. encode the signature as base64url without padding,
5. store it under `signature.value`,
6. set `signature.alg = "ed25519"`.

The verifier repeats the same canonicalization. Direct passports verify the
Ed25519 signature against the public key recoverable from
`issuer/participant_id`. Delegated passports first verify `issuer_delegation`
against that participant identity, then verify the passport signature against
`issuer_delegation.proxy_key`.

### 4. `network-ledger` as the First Delegated Infrastructure Capability

The first concrete use of `capability-passport.v1` is the `network-ledger`
capability.

Semantics:

- the target Node named in `node_id` is authorized to act as a settlement
  ledger authority for the receiving deployment profile,
- that Node's local `LocalOrcLedger` remains the actual source of truth for
  balances and holds,
- remote Nodes interact with it through a network adapter boundary rather than
  through their own local ledger state.

The capability-specific `scope` for `network-ledger` MUST include minimal
account namespace constraints in hard-MVP. A settlement-capable node is a
high-impact infrastructure role; a passport that delegates "all ledger
authority everywhere" by using `{}` is too broad for the default profile.

The minimum hard-MVP scope shape is:

```json
{
  "account_namespaces": ["orc:orbiplex-main:*"]
}
```

Future phases MAY add richer fields such as:

- top-up policy refs,
- maximum hold lifetime,
- accepted receipt classes.

Receivers MUST tolerate unknown `scope` keys, but they MUST validate the minimal
`account_namespaces[]` constraint and reject a `network-ledger` passport that
omits it. A full ledger scope model — richer account selectors, per-operation
limits, hold lifetime, receipt classes, and policy refs — is post-MVP work.

`scope.account_namespaces[]` is reserved to the `network-ledger` profile. A
passport for any other `capability_id` MUST NOT carry it, even though scope
objects otherwise remain open for capability-specific extension keys. This keeps
account grants from being smuggled into unrelated passports where a future
consumer might misread them as ledger authority.

### 4a. Sovereign Capability Identifiers

Capability ids now distinguish two classes:

- formal global ids without `@`, such as `network-ledger`,
- sovereign ids anchored in an identity, such as
  `audio-transcription@participant:did:key:z...`.

A sovereign id may also be informal, indicated by a leading `~` on the
capability name:

- `~audio-transcription@participant:did:key:z...`

This gives three stable identity-level intentions:

| Form | Meaning |
| :--- | :--- |
| `network-ledger` | formal global capability id |
| `audio-transcription@participant:did:key:...` | sovereign capability that claims compatibility with the formal `audio-transcription` contract through `capability_profile.compatible_with` |
| `~audio-transcription@participant:did:key:...` | sovereign custom capability that does not claim the formal/global meaning of `audio-transcription` |

Rules:

- formal capability ids MUST NOT contain `@`,
- sovereign capability ids MUST contain exactly one `@`,
- the identity suffix after `@` is the anchor and may currently be
  `participant:did:key:...`, `node:did:key:...`, or `org:did:key:...`,
- the `~` marker applies only to sovereign capability names and means
  "do not interpret this short name as a claim to any future or current formal
  global capability of the same name",
- a sovereign capability id without `~` SHOULD include
  `capability_profile.compatible_with = "<formal-capability-id>"`,
- a `~...@...` capability SHOULD provide its own `schema/ref` when it is
  publicly advertised, and SHOULD omit `compatible_with` unless it deliberately
  implements a documented subset of a formal profile.

This preserves backward compatibility for all existing formal ids while
letting operators or organizations anchor private capability families in their
own identity instead of the global bare-name namespace.

The preferred anchor for custom capability families is `participant` or `org`:

- use `participant:did:key:...` when one operator or author carries the
  semantic/reputational continuity across multiple Nodes,
- use `org:did:key:...` when an organization, project, or federation owns the
  capability family,
- use `node:did:key:...` only when the capability is intentionally bound to one
  concrete Node instance; this is valid but self-limiting because reputation and
  continuity do not naturally move with future Nodes.

### 4b. Wire Advertisement Projection for Sovereign Capabilities

Capability passports keep the full sovereign id, but capability advertisements
use a shorter wire name:

- `audio-transcription@participant:did:key:z...`
  advertises as `sovereign/audio-transcription`,
- `~audio-transcription@participant:did:key:z...`
  also advertises as `sovereign/audio-transcription`.

Because the wire name alone is not enough to reconstruct the full sovereign
capability id, `CapabilityAdvertisementV1` must also carry:

- `anchor_identities = { "audio-transcription": "participant:did:key:z..." }`

Receivers therefore interpret sovereign wire advertisements from the pair:

- short wire name in `capabilities/core`,
- matching anchor entry in `anchor_identities`.

Formal well-known capabilities still use their stable mapped wire names such as
`core/network-ledger` or `role/offer-catalog`. Unknown formal capabilities may
be advertised as bare formal names without `@` only on local, experimental, or
explicitly scoped private surfaces.

For **publicly broadcast** capability passports, unknown custom bare names are
not acceptable as a stable naming strategy. A public custom service capability
MUST either:

- use a registered formal `capability_id` whose wire projection is assigned by
  the shared registry (`core/...`, `role/...`, or `plugin/...`), or
- use a sovereign capability id anchored in a participant, node, or
  organization identity, for example
  `~article-review@participant:did:key:z...`, which advertises as
  `sovereign/article-review`.

This keeps public Seed Directory and federation discovery from becoming a
global collision-prone string registry, while still allowing operators and
communities to publish arbitrary custom services under their own identity
anchor.

### 4c. Public Passport Tiers

Publicly broadcast capability passports have two governance tiers:

| Tier | Passport `capability_id` | Typical issuer | Public meaning |
| :--- | :--- | :--- | :--- |
| Official / community-recognized | registered formal id, e.g. `network-ledger`, `seed-directory`, `offer-catalog` | participant, council, organization, or federation key with the highest required attestation for that community | "this node is officially accepted for a stable community-visible capability profile" |
| Compatible sovereign implementation | sovereign id without `~`, e.g. `offer-catalog@participant:did:key:z...`, plus `capability_profile.compatible_with` | the anchoring participant, organization, or an explicitly delegated signer | "this node offers an anchored implementation of the named formal contract; consumers still verify schema/profile evidence and local policy" |
| Custom / operator-authored | sovereign id with `~`, e.g. `~article-review@participant:did:key:z...` or `~article-review@org:did:key:z...` | the anchoring participant, node, organization, or an explicitly delegated signer | "this node offers this anchored custom service without claiming a global formal meaning for the short name; consumers apply local policy and any attached endorsements" |

The first tier is intentionally conservative. It is for capabilities whose name
and semantics are shared by the community or federation. The sovereign tiers are
the open extension path: anyone can define or claim compatibility for a service,
but the public name carries an anchor so consumers can reason about provenance,
reputation, revocation, and local trust without treating the custom name as a
global standard.

### 5. Async `NetworkLedgerAdapter` Boundary

The synchronous local settlement trait is intentionally not extended for remote
operations.

Instead, network settlement is modeled as a separate async adapter boundary:

```rust
#[async_trait]
pub trait NetworkLedgerAdapter: Send + Sync {
    async fn balance(&self, account_id: &AccountId) -> Result<OrcBalance, LedgerError>;
    async fn submit_hold(&self, spec: HoldSpec) -> Result<HoldId, LedgerError>;
    async fn release_hold(&self, hold_id: &HoldId) -> Result<(), LedgerError>;
    async fn apply_top_up(
        &self,
        receipt: GatewayReceiptRecord,
    ) -> Result<TopUpApplyOutcome, LedgerError>;
}
```

Hard-MVP includes two implementations:

- `LocalNetworkLedgerAdapter` — delegates to the local `LocalOrcLedger`,
- `RemoteNetworkLedgerAdapter` — talks to a trusted ledger Node over the
  existing inter-node WebSocket peer channel, not a separate HTTP service.

Ledger operations are expressed as typed message pairs (request + response)
on an established peer session. The peer channel is the only transport surface
for network ledger operations. This avoids a second port, reuses existing peer
authentication, and keeps capability routing within the capability model:
the `network-ledger` capability is announced in `CapabilityAdvertisementV1`,
the passport is verified post-handshake via `capability-passport-present.v1`,
and ledger messages flow on the same connection.

The local settlement write path remains append-only and synchronous inside one
Node. The network adapter is the layer that absorbs latency, retries, and
partial failure.

### 6. Static Config Discovery for Hard-MVP

The initial network-ledger deployment profile uses static configuration:

```toml
[settlement]
mode = "network"

[settlement.network_ledger]
node_id   = "node:did:key:z..."
endpoint  = "wss://ledger.example/peer"
passport  = "path/to/capability-passport.v1.json"
```

The `endpoint` field is the WebSocket peer listener address of the target
ledger Node — the same address type carried in `node-advertisement.v1`
endpoint entries. It is not an HTTP API address. Ledger operations are sent
as typed messages on the peer session established to that address.

At daemon startup the Node MUST:

1. load the passport,
2. verify the signature,
3. verify the issuer participant is sovereign under local policy,
4. verify `capability_id == "network-ledger"`,
5. verify that the target `node_id` matches the configured remote ledger node,
6. verify that `scope.account_namespaces[]` grants the selected federation's
   ORC namespace, e.g. `orc:<federation_id>:*`,
7. verify the local revocation view does not revoke the passport id,
   `revocation_ref`, or inline issuer-delegation id,
8. reject startup if verification fails.

This keeps failure explicit and early. If the remote ledger passport cannot be
trusted, the Node must not start in `settlement.mode = "network"`.

## Proposed Artifact Shape

### `capability-passport.v1`

Minimum fields:

- `schema`
- `passport_id`
- `node_id`
- `capability_id`
- `scope`
- `issued_at`
- `expires_at`
- `issuer/participant_id`
- `issuer/node_id`
- `revocation_ref`
- `signature`

Example:

```json
{
  "schema": "capability-passport.v1",
  "passport_id": "passport:capability:network-ledger:01hznx...",
  "node_id": "node:did:key:z6MkTargetLedgerNode",
  "capability_id": "network-ledger",
  "scope": {
    "account_namespaces": ["orc:orbiplex-main:*"]
  },
  "issued_at": "2026-03-31T19:20:00Z",
  "expires_at": null,
  "issuer/participant_id": "participant:did:key:z6MkSovereignOperator",
  "issuer/node_id": "node:did:key:z6MkIssuerNode",
  "revocation_ref": null,
  "signature": {
    "alg": "ed25519",
    "value": "kYcC7xR8..."
  }
}
```

## Verification Rules

A receiver MUST reject the passport if any of the following holds:

- the payload does not parse,
- required fields are empty,
- `schema != "capability-passport.v1"`,
- `passport_id` does not use the `passport:capability:` prefix,
- `signature.alg != "ed25519"`,
- the signature does not verify against `issuer/participant_id`,
- the issuer does not satisfy the policy for that `capability_id` (for
  `network-ledger`, this means sovereign under local policy),
- `expires_at` is present and already elapsed,
- the passport's `capability_id` does not match the role being configured,
- the passport is explicitly revoked by `passport_id`, `revocation_ref`, or
  issuer-delegation id in the local revocation view,
- the passport is for `network-ledger` and omits a non-empty
  `scope.account_namespaces[]`,
- the passport is for `network-ledger` and does not grant the selected
  federation's ORC namespace, e.g. `orc:<federation_id>:*`.

Receivers MAY additionally reject passports by local policy, such as:

- disallowed `issuer/node_id`,
- disallowed `scope`,
- mismatched endpoint-to-node mapping.

## Implementation Notes

- **Planned V2 Messaging presentation follow-up:**
  [P076-036](076-limited-messaging-grants-decision.md#p076-036-bounded-status-presentation-and-offline-acceptance)
  owns the bounded optional attachment of `issuance-revocation-status.v1` to the
  existing passport presentation. Reuse the V2 grant/status verifier and durable
  observation owner; do not change the V1 verification rules above, the child's
  signed preimage or local root admission. The offline gate requires an
  independently admitted root, usable fresh evidence and zero status fetches,
  including refusal and restart cases. This is not a new credential format or
  a completion claim for P024's already qualified foundation.
- A host capability such as `capability.passport.sign` is a suitable operator
  interface for passport issuance.
- A host capability such as `capability.passport.verify` is a suitable
  diagnostic surface for operators before startup or deployment.
- The canonical JSON encoder should live in a small auditable crate rather than
  inside the daemon.
- Use the participant signing key for the issuer's delegation.
  For [service v3](#service-wire) require the node's separate acceptance
  over the same offer. Reuse P104 record checks and reserve both role
  domains and the withdrawal domain for typed signing.
- `RemoteNetworkLedgerAdapter` connects to the target Node's peer listener
  over WSS and exchanges typed ledger message pairs on the established session.
  The `RemoteLedgerClient` trait MUST be async to support the correlation-ID
  request/response pattern over a message-oriented connection.
- Loopback operation (one Node acting as both ledger server and client) is a
  valid and recommended development configuration. The daemon dials its own
  peer endpoint; Tokio handles server and client tasks independently, so no
  deadlock occurs.

## Consequences

### Positive

- One auditable mechanism can later serve `network-ledger`, `escrow`, `oracle`,
  and similar roles.
- Trust in remote infrastructure roles becomes explicit and exportable.
- The local settlement core remains small and synchronous.
- Remote settlement enters the system through a narrow async adapter boundary.

### Negative

- Passport issuance introduces another operator-visible artifact to manage.
- Static config is operationally manual until dynamic discovery arrives.
- Revocation remains local-policy driven in hard-MVP.

## Alternatives Considered

### Extend `SettlementLedger` for remote calls

Rejected. Remote settlement has different failure modes and latency than the
local append-only ledger core. Mixing both into one synchronous trait would
smear network concerns across the local settlement write path.

### Reuse generic peer capability advertisement

Rejected for this phase. Advertisements are discovery-oriented and ephemeral,
while capability passports are governance-oriented and signed for durable
trust. The two artifacts serve different roles.

### Trust remote infrastructure only by endpoint URL

Rejected. Endpoint-only trust is operationally weak and not portable. A signed
passport ties capability delegation to canonical participant and Node identity.

## Open Questions

Open as of 2026-07-01:

1. Which additional capability-specific scope requirements should be frozen for
   other infrastructure capabilities after `network-ledger`? Proposal 082 has
   already frozen and implemented the separate `sensorium-interface@v1` profile;
   this question now concerns the remaining profiles.
2. What maximum staleness/TTL must a local revocation view satisfy before startup
   may trust it for `network-ledger` passport admission?
3. If the revocation source is unavailable at startup, should `network-ledger`
   mode fail closed immediately, or may it start from a cached revocation view
   that is still within the accepted maximum staleness window?

Resolved 2026-07-01:

1. Revocation uses an append-only `capability-passport-revocation` fact as the
   durable source of truth. A short-lived denylist cache is allowed only as a
   projection of those facts, not as the authority itself.
2. `network-ledger` scope includes minimal explicit account namespace constraints
   in hard-MVP. The full ledger scope model remains post-MVP work.
3. Future multi-sig issuance is modeled as a separate endorsement or custody
   bundle attached to the passport, not as multiple unrelated signatures on the
   passport payload itself.
4. `scope.account_namespaces[]` is reserved to `capability_id = "network-ledger"`.
   The schema requires it for `network-ledger` and rejects it for all other
   capability ids to avoid scope confusion.

## Local Catalog Boundary

[P072's planned local list/describe](072-capability-registry.md#planned-local-capability-guidance-and-controller-discovery)
is a caller-scoped projection, not federated discovery or delegation. Its first
slice must not issue or publish Passports, query Seed Directory, advertise
capabilities, or fetch remote documentation/schemas on a miss. A local guidance
artifact conveys no remote authority. Existing federation work remains separate;
P072-GUIDE-003 owns the no-network-fallback proof, with no new federation task here.

## Implementation Tracker

Status values: `todo`, `in-progress`, `partial`, `done`, `deferred`.

| ID | Item | Status | Notes |
|---|---|---|---|
| P024-001 | Freeze `capability-passport.v1` and revocation schemas | done | `capability-passport.v1`, `capability-passport-present.v1`, and `capability-passport-revocation.v1` exist in `doc/schemas/` and are mirrored into `node/protocol/contracts`. |
| P024-002 | Implement passport signing, verification, presentation, and revocation foundation | done | Node `capability` and daemon surfaces verify signed passports, present passports through capability advertisements, and consume revocation artifacts through local revocation views. |
| P024-003 | Enforce `network-ledger.scope.account_namespaces[]` in hard-MVP | done | `capability-passport.v1` schema and Node runtime reject `network-ledger` passports without non-empty `scope.account_namespaces[]`; the schema also rejects `scope.account_namespaces[]` on passports for any other `capability_id`; daemon settlement bootstrap additionally requires the selected federation namespace `orc:<federation_id>:*`. |
| P024-004 | Check network-ledger passport revocation at startup | done | `settlement.mode = network` now rejects a configured ledger passport when the local revocation view revokes its `passport_id`, `revocation_ref`, or inline issuer-delegation id. |
| P024-005 | Define the full ledger scope model | todo | Post-MVP: richer account selectors, per-operation limits, maximum hold lifetime, accepted receipt classes, and settlement policy refs. |
| P024-006 | Define multi-sig/custody issuance bundle for infrastructure passports | deferred | Resolved direction: separate endorsement/custody bundle attached to the passport, not multiple unrelated signatures on the passport payload itself. |
| P024-007 | Reuse Capability Passport for exact-resource Sensorium Interface peer admission | done | P082 defines and Node implements `sensorium-interface@v1` scope over exact interface ids, remote node ids, read/subscribe operation, classification ceiling, batch/lease caps, and revocation freshness. |
| P024-008 | Bind capability-schema consumers to shared acquisition | todo | Depends on P028-001/002. Peer AD/INAC and admitted pull resolve an exact schema ref through one verifier/cache path; wrong digest/family, oversized/transitive fetch and unknown publisher policy fixtures refuse. A hostile schema cannot grant capabilities or alter active validators; offline and restart/replay fixtures pass. |
| P024-014 | Implement the [v3 service passport and withdrawal](#service-wire) | todo | P076-049 r3 and P104-016/020. Deliver closed passport and withdrawal schemas, mirrors and signed Rust/Python fixtures to P076-050 and P025-013. Supply standalone inputs for P076-050 SI01, SI05 and SI09–SI10 with swapped roles, changed scope, issuer and node withdrawals, mismatched CIDs and expiry. No proxy, implied official status or live transport dependency. Supply the SJ05 collision inputs independently of the directory run. |

## Represented participant admission v1

P024-009 owns this local contract. It extends the existing S006 verifier
with a subject resolved under [P007 ownership](007-pod-identity-and-tenancy-model.md#local-ownership-and-role-selection).
P095 owns the verified session. P080 transports a bounded child context.
The destination owner decides membership, visibility, retention, private
key use and the actual operation. A session establishes identity only.

### Private session port

Admit a dedicated, authenticated, confidential session-owner channel for
the supervised Node UI instance. Bind both ends to the current host and UI
incarnations at launch through a private, host-provisioned connection.
In-process adapters must provide the same provenance through a restricted
handle. Other clients, including ordinary control-token clients, have no
access to this port. Keep it off HTTP routing, module calls and the public
capability catalogue. Provide three typed interactions on this boundary.

1. **Bind or invalidate a session.** The host resolves a fresh, verified
   proof of control of the enrolled credential to exactly one active subject
   and activation witness. Bind it to the authenticated session owner and
   the particular verified session. Require one-time login evidence
   bound to this installation, session establishment and source. Only the host issues the random session
   reference and its generation. Never accept a participant identifier as
   this proof. The UI associates the pair with that session server-side.
   Logout, switch or invalidation revokes the generation at the host before
   reporting success. Disconnection invalidates every binding of the source.
2. **Prepare one call.** The session owner verifies the live session, route
   and required interaction protection. The host resolves the registered
   route and validates the exact owner input before reserving a single-use
   challenge against the session pair, channel, operation digest and deadline.
   Return the operation, digest, deadline and challenge on that channel. Refuse before
   work if either the global or per-session reservation budget is exhausted.
   Permit at most 8 outstanding challenges per session and 1024 per host.
   Remove consumed, expired or invalidated reservations. No eviction of
   another live call and no refresh on replay.
3. **Present once.** The UI verifies the same session and intended operation
   then returns a [session assertion](../../schemas/participant-session-assertion.local.v1.schema.json)
   only on that channel. Authenticate the source independently of the fields.
   Match the complete reservation, consume it atomically at admission and
   resolve current authority. Reject substituted, unsolicited or repeated
   calls. Losing a reply does not authorize another effect. Recover by the
   domain's normal lookup and idempotence law under fresh admission.

All opaque references, incarnations, generations and challenges in these
two documents use fresh host-generated 32-byte random values encoded as unpadded
base64url. Verify canonical decoding. Never give these handles to the
browser. They are volatile. A reconnect, restart, reinstall, re-admission
or restore must replace the relevant incarnation and invalidate its
descendants. Fail closed if a fresh binding cannot be established.

Starting daemon shutdown or losing P007 installation supervision ends the
interactive channel. Invalidate admission without waiting for a busy
session owner. Every subsequent authority check must refuse, including
an unused login, a new grant and the release of a prepared result to
either the UI or a module. Retaining a handle cannot preserve admission.
Resource cleanup can follow cancellation. This leaves committed effects
intact. Durable delivery and time-based cleanup remain subject to their
own authority and deadlines.

Times are safe positive Unix milliseconds. Require host issue time of
the reservation ≤ `issued/at-ms` ≤ current host time < `valid/until-ms`
≤ reservation deadline. The deadline is at most 30 seconds from reservation
and never exceeds session, lease (where required), grant, receiver or
operation validity. A regressing clock or unknown bound refuses use.
A fresh assertion cannot lengthen a bound. Session validity and owner
permission must be current even in that window. These Alpha ceilings are
design choices for the local port and require measurement under P024-010.

The Alpha in-process owner reserves eight session slots per active
participant, counting pending logins. A login has at most 30 seconds to
complete. Bind it to one freshly generated session pair on the current
installation and source. Reserve exclusive use before verifying control. A failed proof consumes
the login. Only owner contention before consumption may return the same
unused approval, with the original absolute deadline and no retained
proof. Recheck the live slot, actor generation, enrollment and time
after verification and before establishing a session.
An enrollment handle selects the protected credential. Possession of that
handle alone proves nothing. An existing unlock cannot establish a session.
Session validity ends at the earlier of the verified P095 deadline and
one hour from establishment start. A shorter local lifetime is allowed.

Cancel abandoned logins. Invalidate before switching. Clock or custody loss
must not prevent local cancellation or logout. Neither the session limit nor
login verification grants an unlock lease or replaces P095's interactive
[attempt controls](095-node-ui-interaction-layer.md#limited-participant-login).
A queued return may compare session identity but cannot prolong the session.
Test one owner at capacity alongside a successful second
owner, credential failure, time regression, deactivation and reconnection.
Measure these local limits separately from the per-call challenge budget.

### Exact operation and authority

The host constructs [participant-operation.local.v1](../../schemas/participant-operation.local.v1.schema.json)
from its own dispatch and validated input. The UI checks the returned
binding against its intended destination, action, request digest and
reservation before presentation. Do not select a route by an asserted name.
Validate both documents at ingress and egress. Reject duplicate keys,
unexpected fields, unresolved versions and noncanonical binary encodings.
For each digest use `sha256:` followed by unpadded base64url of SHA-256
over JCS of the indicated array, with its domain as the first string.

| Field | Verified input |
| --- | --- |
| `receiver/kind`, `receiver/id`, `receiver/incarnation` | Host owner or admitted module and its current dispatch incarnation. Use the registered local receiver name. Bind the full package identity separately in the admission digest. Derive these from the active route and channel. |
| `admission/digest` | `["orbiplex.receiver-admission.v1", hostIncarnation, kind, id, receiverIncarnation, binding]`. For a host, binding is the active route generation. For a module use the exact P080 package, admission, instance and channel identity. |
| `contract/digest` | `["orbiplex.participant-contract.v1", contract]` over the admitted route descriptor including exact request and response schemas, authority mapping and version. |
| `operation/id`, `purpose` | Exact owner operation and declared use from that descriptor. A host call requires the P072 operation and the corresponding permission. No prefix, wildcard, unknown purpose or implicit conversion to operator. |
| `request/digest` | `["orbiplex.participant-request.v1", operationId, purpose, input]` over the exact validated typed operation, including resource, representation, parameters and effect preconditions. Bind binary bytes by canonical base64url. Exclude only the outer assertion and transport framing. |
| `operation/digest` in the assertion | `["orbiplex.participant-operation.v1", operation]` over the complete operation document. |

A route without a closed descriptor or explicit binding of all inputs
is ineligible. This contract installs no routes. P080-048 owns the child
call mapping. Never forward the source assertion to a module. A child
must narrow the parent's scope and bind a fresh exact operation.

Use existing S006 issuer, signature, delegation scope, holder, validity
and revocation checks for the represented participant wherever applicable.
Intersect the current participant permission, receiver admission, module
execution ceiling for a module caller, exact resource membership, purpose
and owner policy. No check can substitute for another. Do not issue a
passport, bind a primary operator, unlock custody or sign on lookup.
Existing explicit operator and module callers retain their old contracts.

P024-010 constructs the internal `AdmittedParticipant` exclusively after
verification. Keep its fields private with no unchecked conversion or
deserialization. Bind the subject, activation and session witnesses, both
incarnations, receiver, operation, purpose, digest and deadline. Check
at entry, after expensive preparation, before each effect, at owner commit,
before releasing bytes and before presenting a result. Serialize revocation
with commit. Revocation first prevents the effect. Commit first preserves
the fact but requires current authorization to return it. For the limited
Whisper card, locking allows only codes, deadlines and stop-all. It does
not revoke an otherwise current stop form. Never reuse that form to read
private details.

### Refusal fixtures

Start with an admitted P session, one live challenge and an allowed read
on P's resource. Each row changes only the stated condition. Reject before
the affected owner action or disclosure. Use a single public refusal for
invalid or unauthorized context, without revealing another actor's existence.
The private audit vocabulary below carries a coarse class and a locally
resolved operation (omit the operation if unresolved),
never a credential, reference, subject, challenge, content or digest.

| Mutation | Private class |
| --- | --- |
| Missing field, invalid encoding or an added participant, caller or operator field | `malformed` |
| Ordinary control client, forwarded browser headers or a different UI channel | `source` |
| Session Q, missing subject, changed activation, logout or replaced session | `session` |
| Wrong receiver, package, contract, instance, admission or channel after restore | `receiver` |
| Changed purpose, resource, action, input or representation | `operation` |
| Future assertion, lifetime over bound, clock regression or equality at deadline | `time` |
| Consumed challenge or late reply after disconnect | `stale` |
| Insufficient issuer, subject, delegation, membership or module permission | `authority` |
| Locked private action, lost custody or unavailable current owner | `dependency` |
| No reservation capacity | `capacity` |

Retry only under a current session and a new challenge after resolving the
cause. Check prior outcomes before any possible repeat effect. Run the
shape negatives through Schema Gate. Run valid-shaped substitutions against
the live verifier under P024-010. Schema conformance alone proves no authority.

### Participant access tracker — 2026-11-06

These proposed tasks supply the missing access primitives identified by
[P098 §8](098-alpha-ui.md#8-participant-access-contract-memarium-and-whisper).
They extend S006 caller/capability binding, not P034's primary-operator binding:
an ordinary participant need not become a node operator. A trusted session
assertion identifies a subject and source; it is not a passport or a grant.
Contract tasks precede runtime tasks. Consumer links are traceability only;
none of these tasks waits for P098 completion. P024-009 closes the [admission contract](#represented-participant-admission-v1) only. P024-010 owns live verification and remains open.

**DOK-11 candidate.** P015-010 would consume P024-010 for
[four additional private operations](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#operations)
under P015-018. Bind each to its own route, purpose, input, receiver,
lease and result. Bind withdrawal to the selected request, parent or
single child. For an issued target preserve the full parent digest
through [P076-053](076-limited-messaging-grants-decision.md#mandate-withdrawal).
P024-014 service withdrawal cannot address a bootstrap delegation.
Split request from import across the offline ceremony.
Refuse on stale enrollment, grant, session or selection. Apply BM01–BM04
and BM07 in the consumer. P024-009 and the verifier gate remain unchanged.

| ID | Item | Status | Dependencies | Deliverable and gate | Consumers (not prerequisites) |
|---|---|---|---|---|---|
| P024-009 | Freeze represented-participant admission | done | P024-001; P024-002; P007-LP-001 | Freeze the authenticated session-owner/host port, source and subject binding, intended receiver/operation, session/instance generation, bounded validity, invalidation and audit vocabulary. Reuse issuer/delegation rules; module execution authority remains an additional ceiling. Ordinary body/header participant IDs and the UI control token cannot assert a human actor. Freeze canonical carrier/operation schemas and negative fixtures; preserve existing operator/module callers. | P095-012; P080-048; P036-012; P013-PA-001; P026-014; P098-010a |
| P024-010 | Enforce represented-participant admission | partial | P024-009; P007-LP-002 | Implement the shared verifier and host admission adapter, resolving the actual participant's authority on every read/effect. Prove operator O and distinct participants P/Q, wrong source/audience/purpose, spoofing, expired/revoked generation and module-ceiling refusal. No operator fallback or general signing authority. Evidence uses host fixtures without requiring finished UI or domain workflows. Return a non-forgeable internal `AdmittedParticipant` with verifier-only construction, no unchecked deserialization and bounded purpose/lifetime; current policy is still checked at use. Participant owner methods take this value; operator selection stays in explicit adapters. Add a syntax-aware production call-site allowlist for `operator_participant_required()` and equivalent implicit selectors; a text count alone is insufficient. Completion requires real identities provisioned by P007-LP-002; fixture-only verifier evidence is partial. The validated value has private fields, no Deserialize or Default implementation and no unchecked conversion; construction is confined to the verifier module. Use compile_fail doctests for external construction/decoding/default attempts plus positive compilation controls in a rustdoc-testable owner library, or the existing compiler harness where a binary-only target cannot run doctests. Do not expose authority constructors solely for testing. Node `31d5d9185` and `47ae5379c` exercise the private host verifier with two P015 actions on independent enrollments. Node `64f06e379` binds those sessions to daemon startup with a test installation manager. The direct supervisor path covers locked stop, separation of two enrolled owners, revocation before release and restart. A draining job cannot extend module admission across shutdown. Node `a3c220710` checks each command against the installed daemon and bound session. The test refuses a different participant, a replaced permission, a lost lease and a channel from the previous daemon. Node `b6074a906` refused an unused login and a queued page after supervisor loss. With the daemon still allocated, shutdown withheld a rendered response from P and invalidated Q on focus in Chromium. A local module writer refused disclosure after supervision ended while the session lock was busy. These are development checks. The general owner, protected UI and deployed module gates remain open. | P095-012; P080-049; P024-012; P015-010; P026-015; P013-PA-002; P098-004b |
| P024-011 | Freeze the participant-view Memarium profile | todo | P024-009; P036-012 | Define a versioned successor to `memarium-space-access@v1` and its matching operation request: subject-bound view reference, definition revision, read operations and current membership/policy checks. Freeze schema/registry mappings under P072, recording a no-delta registry decision if existing IDs suffice. Preserve v1 bytes/meaning and forbid fallback to an unscoped v1 read. Profile scope selects a view; it does not itself assign record ownership. Also freeze how the exact view grant is requested, issued, delivered, selected, renewed and revoked: name the existing admitted issuer/delegation policy, consent and custody owners, with bounded validity and typed missing-grant/setup states. A session, membership fact or operator UI signature cannot mint authority. No grant is issued by a list/home GET. | P024-012; P098-010b; P024-013 |
| P024-012 | Enforce the participant-view Memarium profile | todo | P024-010; P024-011 | Implement profile parsing and authorization through S006, including issuer/subject/scope/expiry/revocation and exact owner-view request matching. Negative fixtures cover substituted views/revisions, widened selection, cross-participant requests and v1 fallback; retain existing v1 caller regressions. Use owner-contract fixtures; actual storage/projection acceptance belongs to P036-013. | P036-013; P098-009; P024-013 |
| P024-013 | Provision participant memory-view grants | todo | P024-011; P024-012; P036-014 | Deliver the explicit request/issuance/delivery/lookup/renewal/revocation path frozen in 011 through the existing admitted issuer and custody owners. S006 only verifies supplied authority; it is not the issuer. Record the concrete owner ports and issuer-policy profile before closure; no UI self-issuance, new authority root or automatic broad Personal grant. Prove real P/Q can obtain and use distinct scoped grants, wrong issuer/subject/view refusal, unavailable issuer, expiry, renewal and revocation, without shared UI credentials. Use owner view fixtures; filtered storage/read acceptance remains P036-013. | P036-013; P098-009 |

### Direct-copy consent tracker {#f2f-tracker}

The [permission design](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#revision-1)
is frozen at revision 1. P024-F2F-001 still requires P024-010,
registration and evidence of issuance by ordinary participants.
Reuse [P065's crossed owner pairs](065-local-relationship-layer/f2f-policy-probes.md#peer)
and [four permission cases](065-local-relationship-layer/f2f-policy-probes.md#consent).
The [P065-F2F-003 probe plan, revision 1](065-local-relationship-layer/f2f-policy-probes.md#revision-1)
uses recorded verified inputs. Repeat with real issuers here. Run the
standing readable best-effort positive case only after registration
and parity. Keep the unregistered-ID refusal as a control.

In [FD04](042-inter-node-artifact-channel/f2f-disposition-probes.md#fd04)
of the frozen [P042-F2F-005 probe plan, revision 1](042-inter-node-artifact-channel/f2f-disposition-probes.md#revision-1),
provide the pre-grant decision and the subsequently issued invitation
as separate inputs. In P024-F2F-001 verify one issuance for one
approval, including repeated preparation. Keep the personal proof
for the issued grant distinct from the proof permitting a question.
The isolated disposition probe records the issuance request only.

Supply the issuer observations to
[FI04](042-inter-node-artifact-channel/f2f-admission-integration.md#fi04).
There, compare B's decision with the exact grant that A presents
on a fresh challenge after reconnect and issuer restart. Require
one issuance and no implicit contact. Keep P024-F2F-001 independent
of the two-node run.

The [P024-F2F-002 probe plan, revision 1](#f2f-probes-r1) is frozen.
Reuse P024-F2F-001's issuer checks under the active profile. Keep V1
runs isolated after cutover. The
[P042-F2F-006 wire probe plan, revision 1](042-inter-node-artifact-channel/f2f-wire-probes.md#revision-1)
is frozen. Carrier parity still requires separate Node results.
P042-F2F-002 repeats the checks live after P104-013. Neither live
routing nor four-node qualification is required for the isolated
trials. The optional profile adds no prerequisite to Alpha.

For [P042-F2F-006](042-inter-node-artifact-channel/f2f-wire-probes.md#controls)
supply reproducible signed controls, verifier inputs, pinned registry
and status snapshots and the expected decisions. Use FW01 and FW03
to compare permission and challenge bindings, FW04 for encoded sizes
and FW07 for the two queries and both recovery legs. Keep grant signing
at the issuer. For WSS have the test caller answer fresh challenges
with the bound key. A recorded proof is a replay control on a new
session. A carrier result cannot qualify issuance.

| ID | Task | Status | Depends on | Completion gate |
| --- | --- | --- | --- | --- |
| P024-F2F-001 | Issue and verify [private consent](#f2f-consent) | todo | P040-F2F-001, P024-010 | Exercise the F2F01/03/04/06 grant checks with real ordinary issuers and scoped revocation at the issuer boundary. Prove constrained signing, owner isolation, exact caller and target, the [P065 shared-node substitutions](065-local-relationship-layer/f2f-policy-baseline.md#acceptance), single-use return invitations and the [P072 registration gate](072-capability-registry.md#f2f-consent). Repeat [FD04](042-inter-node-artifact-channel/f2f-disposition-probes.md#fd04) with the real issuer and count invitations. Preserve all general issuer, service and delegation refusals. |
| P024-F2F-002 | Qualify [composite private consent and peer evidence](#f2f-cutover) | todo | P024-010, P040-F2F-001, P065-F2F-001, P104-016, P104-020 | Run the [frozen probe plan, revision 1](#f2f-probes-r1) in Node. Pin versioned projections, role domains and withdrawal. Require both signature components. Reproduce approvals and refusals for all four permission rows, including the registration gate. Record F2F04 substitutions and separate F2F06 availability, request and return results at S006. Supply fixtures for [P042-F2F-006](042-inter-node-artifact-channel/f2f-wire-probes.md#controls) before live admission. |

## Post-MVP Todo

### Capability Schema Acquisition

P024-008 consumes the shared
[P028 descriptor acquisition profile](028-service-schema-catalog.md#cross-node-descriptor-acquisition),
not a ledger-specific peer fetcher. Require exact `capability-schema.v1` identity,
digest, size bounds and source provenance, then cache an immutable verified
descriptor through its authoritative acceptor. Preserve offline cache reads.
Neither retrieval success nor a publisher signature grants the capability or
changes active validation policy. Keep compact delegation proofs inline where
their existing contract requires it; this work does not replace proof verification
with arbitrary network lookup or alter Network Ledger request/reply transport.

### Other Follow-Up

- Define the full `network-ledger` scope model: richer account selectors,
  per-operation limits, maximum hold lifetime, accepted receipt classes, and
  settlement policy refs.

## P076-036 presentation boundary

The closed `capability-passport-present.v2` carrier adds optional complete signed
issuance status to delegated Messaging receive-consent handoff. It changes no
signed passport/grant/status preimage. Local root/custody, exact scope and original
leases still establish authority. V1 remains open and accepts its existing
passport versions; legacy present-request responses remain V1. P076-037 adds an
explicit exact-passport V2 renewal request whose response must be V2 or a typed
refusal. It does not change generic advertisement or grant authority. See
[P076-037](076-limited-messaging-grants-decision.md#p076-037-status-acquisition-policy-and-contact-renewal).
This does not add V2
installers for generic dispatch, AD, references, batches or network-ledger. Those
consumers refuse the new carrier, including declared-schema/content mismatches.
See [P076-036](076-limited-messaging-grants-decision.md#p076-036-bounded-status-presentation-and-offline-acceptance).

P076-038 qualifies that narrow V2 Messaging carrier across two independently
admitted hosts. A signed status at most five seconds ahead of the evaluating
clock contributes durable negative knowledge, but it cannot authorize before
`as_of`; local renewal evaluation resumes at the signed time. This changes no
passport preimage, generic advertisement or V1 interpretation. See
[P076-038](076-limited-messaging-grants-decision.md#p076-038-two-physical-host-consent-renewal-qualification).

### Presentation budget follow-up — 2026-10-24

The Node AD acceptor's 65,536-byte materialization budget also applies to V1
presentations, including infrastructure passports. Both raw inline/reference
bytes and canonical carrier bytes are bounded; excess is refused before the
sink, never truncated. This is an intentional pre-release bound replacing the
previous unbounded AD materialization, not a new V2 acceptor.

The current producer-contract fixtures fit the bound:

| V1 fixture | Raw bytes | Compact JSON bytes |
|---|---:|---:|
| Sealer access | 1797 | 1378 |
| Network ledger | 1223 | 1043 |
| Community key access | 1797 | 1423 |
| Memarium space access | 1806 | 1387 |
| Memarium declassification | 1876 | 1461 |

The acceptor regression exercises these fixtures and exactly 65,536 / 65,537
bytes for both inline and file-backed artifacts. These are fixture measurements,
not a maximum for arbitrary extension-bearing V1 documents. Every configured
producer must respect the enforced budget. Delegated handoff requires the new
receiver carrier implementation; no implicit downgrade is introduced.

### P076-038 qualification checkpoint — 2026-10-28

The focused P076-038 physical gate passed on 2026-10-28. Attached and fetched
status still share one verifier and durable revision/revocation knowledge;
independent local root admission remains required. See P076-038 and
`node:docs/audits/ACCEPTANCE-P076-038-2026-10-28.md` for the exact qualified
carrier and pins. This does not qualify every capability advertisement.
