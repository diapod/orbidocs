# Proposal 032: Key Delegation Passports

Based on:
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/40-proposals/030-identity-recovery-service.md`
- `doc/project/40-proposals/031-participant-key-passphrase-lock.md`

## Status

Draft / Under Discussion.

## Date

2026-04-06

## Executive Summary

Capability passports are currently signed directly by a participant's private
key — the same high-value key that anchors the node's sovereign identity.
Every operational passport signing event therefore exposes that key to use,
increases its attack surface, and makes offline or locked-key operation
(Proposal 031) impractical for automated workflows.

This proposal introduces `key-delegation.v1` as a scoped delegation artifact:
a participant signs a delegation passport that authorises a separate
**proxy key** (`did:key`) to sign capability passports on the participant's
behalf, within explicit grant boundaries.  The proxy key can be node-resident,
frequently used, and rotated without touching the participant key.

The participant key is used once to issue (and, if needed, revoke) the
delegation.  All subsequent operational signing is performed by the proxy key.

P076's [bounded Messaging issuance decision](076-limited-messaging-grants-decision.md)
is a separate authority edge. `key-delegation.v1` proves signing on behalf of its
principal; it does not grant an ordinary participant authority to issue passports
for another beneficiary. The new `capability-passport.v2` signs its complete
issuance proof, without changing or extending the unsigned V1 `issuer_delegation`
field. The encrypted local proxy-key vault is reusable storage, not the source of
sovereign authority. Organization-backed issuance in P076-033 additionally uses
explicit `capability-issuance` threshold and `capability-revocation` any-authorized
policies from the active root; neither root-signing custody nor a signing proxy
substitutes for that issuance authority. The focused organization gate is
qualified separately from P076-034's final mixed candidate.

P076-034 local final qualification (2026-10-24) is recorded in the
[limited-Messaging decision](076-limited-messaging-grants-decision.md#p076-034-local-final-qualification-2026-10-24)
and `node:docs/evidence/limited-messaging/2026-10-24-final-candidate/README.md`: clean Node `f38b821c6259b8c4a321025f650aced21e1dd963` / Orbidocs `afe06116c6172e19398a50977577baf72975c7cd`,
`1559 conformance plus 188 original capsule executions`, one six-binary set and the complete ten-scenario runtime.
Signed public proofs qualify identically before/after extraction. This measures
the bounded Messaging issuance edge; it does not qualify all P032 use cases,
production root activation or release readiness. P076-036 remains planned.

## Problem

The current architecture couples three concerns in a single key:

1. **Identity anchor** — the participant key defines the participant's
   cryptographic identity and is embedded in `participant_id`.
2. **Operational signer** — the same key signs capability passports, revocations,
   and any future artifact that requires sovereign authority.
3. **Availability requirement** — because the key must be present for every
   operational signing event it cannot be kept cold or locked without breaking
   automated flows.

This coupling creates a security/availability trade-off with no good resolution:
locking the key (Proposal 031) breaks automation; keeping it hot reduces
key-at-rest security; rotating it changes the node's identity.

The delegation passport breaks the coupling by introducing a separate proxy key
whose scope is deliberately narrow and whose lifecycle is independent of the
participant key.

## Scope

This proposal covers:

- the `key-delegation.v1` artifact schema and its JSON Schema contract,
- `DelegationProof` — a compact inline bearer credential extracted from a full
  key-delegation passport and embedded next to proxy-key signatures,
- a **proxy key store** — generation, import, export, and local storage of
  non-participant, non-transport Ed25519 keys,
- extension of participant-signed artifacts (`capability-passport.v1`,
  issuer-signed `capability-passport-revocation.v1`, later participant
  ciphertexts) with optional `issuer_delegation` proof,
- a `/key` endpoint on the Seed Directory for registration and lookup of
  full delegation passports used for management, publication, audit, and
  revocation feeds,
- a `DelegationCache` on owning/managing nodes (analogous to `PassportCache`) for
  choosing a local proxy key; remote signature verification is self-contained,
- updated participant-artifact signing and verification algorithm that verifies
  the inline proof and then verifies the artifact with the proof's proxy key,
- daemon HTTP API for delegation lifecycle management.

Out of scope for this proposal:

- sub-delegation (proxy key delegating to a further proxy key) — the schema
  carries `max_chain_depth` to make this a future additive change,
- multi-signature (M-of-N) grants — noted in schema design but not implemented,
- `signing/org`, `signing/proxy`, or other non-capability grant types beyond
  `signing/capability`.

## Security Model

### What this improves

- **Participant key stays cold**: after issuing the delegation passport the
  participant key does not need to be available for routine operations.  It is
  only needed to issue, revoke, or re-issue delegations — infrequent, deliberate
  acts.
- **Blast radius of proxy key compromise**: a stolen proxy key grants signing
  authority only over the listed capabilities (or, if `*`, all capabilities),
  and only until the delegation expires or is revoked.  It does not grant
  identity authority, cannot change the participant's sovereign binding, and
  cannot create new delegations (at `max_chain_depth: 0`).
- **Forced expiry**: `expires_at` is mandatory.  There are no permanent
  delegations.  Short-lived proxy keys (30–90 days) limit the window of silent
  compromise.
- **Revocation path**: a delegation passport can be revoked at any time by the
  participant key.  Revocations propagate through the Seed Directory's existing
  revocation surface; consuming nodes must poll and respect them.

### What this does not protect against

- **Compromised participant key**: if the participant key is stolen the attacker
  can issue new delegations or revoke existing ones.  This proposal does not
  address the participant key's own security; that is Proposal 031's domain.
- **Delegation revocation lag**: nodes that cache delegation passports and do
  not poll the revocation surface promptly may continue to honour a revoked
  delegation for up to one cache TTL.  The TTL must be chosen to balance
  availability against revocation freshness.
- **Wildcard grant abuse**: a `["*"]` capability grant is operationally
  convenient but semantically equivalent to delegating full capability signing
  authority.  Operators should prefer explicit capability lists.

### Multisig note

The single-signature scheme of MVP does not prevent a future extension to M-of-N
signatures.  The `signature` object in `key-delegation.v1` is deliberately
structured to allow a future `co_signatures` array alongside the primary
`signature` field without breaking the schema.  This is noted as a Post-MVP
item.

## Design

### Proxy key store

A new category of keys managed by the daemon — distinct from the node transport
key and from participant keys — is called **proxy keys**.  Each proxy key is an
Ed25519 keypair identified by its public `did:key` representation.

#### Storage record

```
ProxyKeyRecord {
    key_id:     "key:did:key:z6Mk...",   // key: prefix + did:key
    did_key:    "did:key:z6Mk...",
    storage:    Plaintext { key_base64: "..." }
              | Encrypted { envelope: ParticipantKeyEnvelope },
    created_at: "<RFC3339>",
    label:      Option<String>,          // operator-supplied human label
}
```

The `Encrypted` variant reuses `participant-key-envelope.v1` from Proposal 031
verbatim (Argon2id KDF + AES-256-GCM AEAD).  Proxy key generation and import
therefore automatically benefit from the passphrase-lock subsystem without
duplication.

#### Generation

```
POST /v1/host/proxy-keys/generate
{ "passphrase": "<required for encrypted envelope>" }

→ 201
{ "key_id": "proxy-key:...", "proxy_key_did": "did:key:z6Mk...", "storage_mode": "encrypted", "unlocked": false }
```

The private key material never appears in the response.  The operator must call
the export endpoint explicitly to obtain it.

#### Import

```
POST /v1/host/proxy-keys/import
{
  "private_key_base64url": "<raw 32-byte Ed25519 scalar, base64url>",
  "passphrase": "<required for encrypted envelope>"
}

→ 201
{ "key_id": "proxy-key:...", "proxy_key_did": "did:key:z...", "storage_mode": "encrypted", "unlocked": false }
```

#### Export (download)

```
POST /v1/host/proxy-keys/{key_id}/export
{
  "format": "raw|envelope",
  "passphrase": "<optional>",
  "confirm": "export-understood"
}
```

- `format=raw` — returns the plaintext private key as base64url; only permitted
  with `confirm = "export-understood"`, and only if the key is currently
  unlocked or a passphrase is supplied in the JSON body.
- `format=envelope` — returns the `participant-key-envelope.v1` JSON blob
  exactly as stored on disk when already encrypted, or wraps plaintext material
  into a fresh envelope when a passphrase is supplied.

The export endpoint requires operator authentication (control token) and
produces an audit trace entry. Passphrases are intentionally carried in the
request body rather than URL query parameters.

#### List and delete

```
GET    /v1/host/proxy-keys
DELETE /v1/host/proxy-keys/{key_id}
```

Deletion is refused if the key is currently referenced by a non-revoked,
non-expired delegation passport.

### `key-delegation.v1` schema

```json
{
  "schema":          "key-delegation.v1",
  "delegation_id":   "delegation:key:<timestamp>:<random>",
  "proxy_key":       "did:key:z6Mk...",
  "grants": {
    "signing/capability": ["network-ledger", "escrow"]
  },
  "max_chain_depth": 0,
  "issued_at":             "2026-04-06T12:00:00Z",
  "expires_at":            "2026-10-06T12:00:00Z",
  "issuer/participant_id": "participant:did:key:z...",
  "issuer/node_id":        "node:did:key:z...",
  "signature":             { "alg": "ed25519", "value": "<base64url>" }
}
```

**Field notes:**

- `delegation_id` — unique identifier, pattern `^delegation:key:.+$`.
- `proxy_key` — `did:key` representation of the delegated public key.
- `grants` — a map from grant type to list of target identifiers.
  - `signing/capability` — the proxy key may sign `capability-passport.v1`
    artifacts for the listed capability IDs.  The special value `"*"` grants
    all capability IDs.  The list must be non-empty.
  - Additional grant types (`signing/org`, `signing/proxy`) are reserved for
    future proposals and must be ignored by verifiers that do not recognise them
    (open-world extension semantics).
- `max_chain_depth` — `0` means the proxy key may not itself create delegation
  passports.  A value of `1` would allow one level of re-delegation.  MVP
  implementations must reject any delegation passport where `max_chain_depth > 0`
  until sub-delegation is formally specified.
- `expires_at` — **mandatory**.  Implementations must reject delegation passports
  lacking this field.  The recommended maximum TTL is 365 days; issuance UI
  should warn for values exceeding that.
- `issuer/node_id` — the node on which the delegation passport was created (and
  on which the signing participant key resided at time of issuance).
- `signature` — Ed25519 signature of the canonical JSON representation of the
  compact delegation contract (`delegation_id`, `proxy_key`, `principal_key`,
  `grants`, `expires_at`), signed by the private key of
  `issuer/participant_id`.

The full `key-delegation.v1` passport is a registration and management artifact.
Its metadata (`schema`, `issued_at`, `issuer/node_id`, `max_chain_depth`,
`parent_delegation_id`) travels through Seed Directory and operator surfaces, but
does not enter the MVP signature payload.  The signature covers the smaller
contract that can be embedded later as `DelegationProof`.

### `DelegationProof` inline bearer form

Every signature made with a proxy key carries a compact proof:

```json
{
  "delegation_id": "delegation:key:<timestamp>:<random>",
  "proxy_key": "did:key:z6Mk...",
  "principal_key": "did:key:z6MkPrincipal...",
  "grants": {
    "signing/capability": ["network-ledger", "escrow"]
  },
  "expires_at": "2026-10-06T12:00:00Z",
  "principal_signature": "<base64url>"
}
```

Verification is self-contained:

1. derive `participant:did:key:...` from `principal_key` and compare it to the
   expected participant id,
2. verify `principal_signature` over the canonical compact proof payload using
   `principal_key`,
3. verify the surrounding artifact signature using `proxy_key`,
4. check `expires_at > now`,
5. in domain policy, check `grants` for the required operation/target pair.

The verifier does not need to fetch `key-delegation.v1` from the Seed Directory.
If it also consumes revocation feeds it may reject an embedded
`delegation_id` that appears there, but that is a revocation policy layer, not a
dependency of signature verification.

### Bounded Verification Material Across Artifact Families

**Application to P035 revision 2 (2026-12-26).** The reader supplies the
expected node descriptor and scope grant independently. The portable manifest
and framed pages are the only evidence input. Missing material stays unresolved.
No transport or cache may repair a malformed supplied member.

**Architectural guidance, 2026-10-23.** Generalize the existing inline-proof
pattern, not its authority: where transmission budgets and disclosure policy
permit, a signed artifact SHOULD carry the minimum public material needed to
verify its signature and the applicable delegation without a remote lookup.
This is guidance for artifact profiles and their adapters, not a new generic
envelope, schema, runtime capability or completion claim.

The minimum depends on the profile:

- direct signatures can reuse the public key recoverable from a canonical
  `did:key`; a second copy is not intrinsically necessary, and redundant copies
  must agree with the expected signer;
- delegated signatures carry the existing signed `DelegationProof`, including
  principal/proxy keys, grants and expiry, rather than an unauthenticated key list;
- organization or other authority profiles additionally need their admitted
  policy/decision evidence. Carry only the applicable public proof or an exact
  dependency already available locally, not the entire identity history.

For small independent messages, prefer inline material. A bounded transport
bundle may deduplicate evidence shared by several artifacts; references must
identify exact bytes under the existing contract, not a mutable "latest" key.
Reference-only profiles explicitly depend on a local cache or separately admitted
acquisition. Missing material yields an explicit unresolved/refused result, not
success, an unchecked alternative key, or an automatic fetch of attacker-chosen
URLs. Define byte, item, chain-depth and verification-work bounds before enabling
a profile. Future multi-hop proof bundles must reject cycles, unsupported key
uses and scope expansion; this guidance **does not lift the current MVP
single-hop restriction**.

Keep four claims separate:

| Claim | What the carried material can establish | Required external context |
|---|---|---|
| Signature validity | The signed bytes verify under a concrete key. | Accepted algorithm/canonicalization profile and expected signer binding. |
| Delegation validity | The principal signed a scoped, time-bounded delegation to that key. | Required purpose/audience/scope, verifier time and supported delegation semantics. |
| Trust/admission | The evidence matches a root or policy the receiver accepts. | The receiver's independently admitted trust anchors and current local policy; a bundled root cannot approve itself. |
| Freshness | A signed status snapshot reports state within its declared interval. | Profile-specific maximum age, clock assumptions and known revocations. An offline receiver cannot discover a later revocation from the old bundle. |

Verify whatever can be verified offline, but do not turn an unknown freshness or
missing policy result into operation admission. Existing fail-closed consumers
retain their rules; offline signature inspection does not imply offline delivery,
execution or authorization. A sender timestamp is not independent proof that a
historical signature preceded revocation. Historical-validity claims require
their own admitted time/status evidence.

Bind security-relevant metadata using each existing artifact's signed payload,
separately signed proof or AAD contract. Do not casually change signed preimages
or historical record ids to add a convenience field. Information-only labels
remain information-only. Preserve algorithm, key-role, domain, subject, target
and expiry checks; possession of a valid proof never grants an unrelated use.

For encrypted artifacts, distinguish verification of a signed outer envelope
from decryption or AEAD-tag verification. Carry only public parameters required
by the admitted encryption/signature profile; never private keys or content keys
as public verification material. Public keys alone do not make an AEAD ciphertext
publicly verifiable. Disclose neither a pseudonym's principal nor recipient lists
merely to make a public package self-contained. If disclosure policy conflicts
with self-containment, use the existing protected channel, bounded local material
or an explicit unavailable result rather than weakening privacy.

Implementation stays with the existing domain adapters, canonicalization,
signer, delegation verifier and local trust/revocation owners. P037 supplies
signing mechanics; S014 owns the inline-proof semantics. P035/Agora and
P060/Messaging bind these rules to their own envelopes. Do not introduce a
second certificate format or require every consumer to fetch the same evidence.

Whisper's separately owned
[portable case-succession profile (P013-LLR-009)](013-whisper-social-signal-exchange/long-lived-rumors.md#portable-case-succession-verification)
applies this rule through P015's nym verifier and P035's admission evidence.
It carries the case binding, successor certificate, accepted succession and
fresh case status within explicit bounds. It does not reuse the Messaging
passport carrier or treat a carried case authority as locally admitted trust.
The profile is planned; this cross-reference changes no existing grant or
runtime qualification.

For each adopting profile, add a network-disabled acceptance fixture with an
explicit local trust/status snapshot. Verify successful direct and delegated
signatures without lookups; wrong signer, substituted key/proof, wrong scope,
expired proof, stale or missing status, known revocation, missing referenced
material, oversize/deep chains and privacy-forbidden evidence must retain their
distinct outcomes. Network fallback must not occur. Reuse existing verifier and
replay fixtures; new evidence must state which profile and offline operation it
qualifies. Documentation alone does not extend existing runtime qualification.

#### Shared Verification Operations and Family Profiles {#shared-verification-operations}

**Design refinement, 2026-10-28.** This is a cross-artifact contract, not a
generalization of Messaging's carrier. P024 passports, P035 Agora records
(including opinions and Whisper), P060 Messaging and P013/P015 case artifacts
are consumers of this rule. P037 supplies signing mechanics; P081 supplies a
scoped-claim verifier/admission separation where a request-bound claim is needed.
No one consumer owns the others' evidence format, authority or freshness policy.

The reusable abstraction is a **bounded view of exact evidence with explicit
verification context**. Representations may remain inline proofs, attached
certificates or a family-specific presentation. The context is supplied by the
receiver: expected subject/use/audience, admitted profiles and trust, evaluation
time and locally retained status knowledge. Carried material cannot supply its
own expected authority. Keep domain context types distinct where their semantics
differ; this is not a universal map of optional security fields.

| Layer / operation | Reuse and preserved boundary |
|---|---|
| Signed bytes and signatures | Existing `canonical-json`, `crypto` and P037 signing/domain primitives; family adapters retain exact preimages, domains and key roles. Do not rewrap old signatures into a new universal format. |
| Bounded evidence access | Resolve an exact artifact from attached material or an explicitly supplied local store; account for bytes, items, nesting and verification work; reject substitution and cycles. Missing material stays explicit; acquiring it is a separate authorized effect. A reference/digest is not a trust assertion. |
| Proof semantics | Reuse existing small ports where they fit: P032 `DelegationProof`, Agora's `DelegationProofVerifier`, P015 `PublicationTimeVerifier`, and P081's suite verifier for scoped claims. A case commitment and an issuance delegation may share byte checks, but they remain different authorizations. |
| Domain interpretation | Check required use, audience, historical admission and current status through the owning profile. Keep authentic signature, valid delegation, historical admission and current permission as separate results. |
| Effects | The existing domain owner makes the admission/commit decision and rechecks its time/revision fences. No proof-view helper grants a capability or performs delivery. |

This table defines reusable operations and laws, not an already implemented
generic verifier API. During P013-LLR-009/ADC-005, compare the two Whisper
consumers and existing inline-proof adapters before adding helpers. Share
identical bounded resolution/accounting code at a substrate-free owner when
the contracts match; otherwise share law fixtures and record the concrete
reason for separation. No new crate, network resolver, global proof registry or
generic signing endpoint is required merely to adopt the rule. P037's signer
must not acquire a proof-fetching responsibility.

Each family profile specifies which claim it proves, the minimum evidence,
allowed representations and disclosure, exact binding rules, resource budgets,
required local trust/time/status inputs and missing/stale/conflicting outcomes.
Its tests reuse the common laws: byte preservation, no silent lookup, no trust
bootstrap from a bundled root, no successful fallback around bad supplied proof,
bounded work and no upgrade from signature validity to current authority.
Current permission is evaluated again when its required evidence expires or the
local authority/status view changes; a cached cryptographic result is not a
cached authorization. Numerical limits and revocation merge rules stay per profile.

**Related draft, 2026-12-31.** [P115 §3](115-scoped-subjects-and-identity-presentation.md#contract)
separates receiver constraints, supplied declarations and checked facts
before projecting an operation-specific view. Its reuse review starts
from this contract. A projection carries no independent grant and
cannot replace exact evidence for verification or reconciliation.

[P013's family matrix](013-whisper-social-signal-exchange.md#portable-verification-profiles)
applies this contract to the new Whisper mechanisms. P076 is one existing
qualification precedent for a bounded carrier and a zero-fetch consumer test;
it is neither the source of the cross-artifact rule nor a prerequisite for all
Whisper verification. P081's nonce-bound claim presentation is likewise not a
replacement for a retained, audience-bound succession artifact.

[Messaging recovery S027-009](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#consent-loss-recovery)
is another consumer of these laws. S027-009-01/05 reuse the existing P076-036
carrier and P076-037 acquisition policy, including zero-fetch verification of
complete local material, independent root trust and distinct missing/stale/refused
outcomes. New body pushes require current permission even after an earlier
admission. A session-authenticated historical INAC result read is not a portable
time receipt and does not require a new signed receipt family. This planned
consumer does not expand P076-038 or depend on unfinished Whisper ADC/LLR work;
share demonstrated byte/budget/reconciliation mechanisms, not domain authority.

### Extension to participant-signed artifacts

`capability-passport.v1` and issuer-signed
`capability-passport-revocation.v1` gain one optional field,
`issuer_delegation`, alongside existing `issuer/participant_id` and
`issuer/node_id`-style fields:

```json
"issuer/participant_id": "participant:did:key:z...",
"issuer/node_id":        "node:did:key:z...",
"issuer_delegation": {
  "delegation_id": "delegation:key:1775477969437951000:ab12",
  "proxy_key": "did:key:z6Mk...",
  "principal_key": "did:key:z6MkPrincipal...",
  "grants": { "signing/capability": ["network-ledger"] },
  "expires_at": "2026-10-06T12:00:00Z",
  "principal_signature": "<base64url>"
}
```

When both are absent the verifier uses the public key embedded in
`issuer/participant_id` (direct signing path — existing behaviour).  When
`issuer_delegation` is present, it gives the verifier the proxy key, original
participant key, grant set, expiry and principal signature inline.

The identifiers embedded in a proxy-signed capability passport form a complete
and unambiguous audit chain:

```
capability-passport
  issuer/participant_id   → sovereign identity that ultimately authorises the passport
  issuer/node_id          → node on which the passport was issued
  issuer_delegation.proxy_key          → proxy key did:key that produced the signature
  issuer_delegation.principal_key      → public key that derives to issuer/participant_id
  issuer_delegation.delegation_id      → management / revocation reference
  issuer_delegation.grants             → scope under which signing was authorised
  issuer_delegation.principal_signature→ issuer signature over the proof payload
```

For future sub-delegated chains (`max_chain_depth > 0`), each `key-delegation.v1`
record gains an optional `parent_delegation_id` field that points to the
delegation from which it was derived.  The root of the chain is always a
delegation whose issuer is a direct participant key (no `parent_delegation_id`).
This keeps chain traversal a simple ID-linked walk with a bounded depth, and
every step is independently verifiable.

`issuer_delegation` is excluded from the surrounding artifact's canonical
payload.  It has its own principal signature and can be copied unchanged beside
multiple proxy-key signatures until it expires.

### Capability passport issuance with proxy key

When the daemon issues or signs a passport:

1. The daemon resolves the proxy key from the proxy key store.
2. It tries to find a non-expired, non-revoked local delegation passport for
   this proxy key granting `signing/capability` over the requested
   `capability_id` (or `*`).
3. If found and the proxy private key is unlocked, it signs the capability
   passport with the proxy private key and embeds `delegation_passport.to_proof()`
   as `issuer_delegation`.
4. Otherwise it falls back to direct participant-key signing and leaves
   `issuer_delegation` absent.
5. `issuer/participant_id` is set to the issuing participant (the same
   participant who issued the delegation passport).

The signed capability passport is otherwise identical to a directly signed one
and follows the same storage and publication flow.

### Seed Directory `/key` endpoint

A new endpoint is added to the Seed Directory alongside `/cap` and `/revocations`:

#### Register delegation

```
PUT /key/delegation:key:1775477969437951000:ab12
Content-Type: application/json

{
  "delegation": { /* key-delegation.v1 object */ }
}
```

The Seed Directory verifies:
- The `key-delegation.v1` signature is valid (using the public key embedded in
  `issuer/participant_id`).
- `expires_at` is present and in the future.
- `max_chain_depth` is `0` (MVP restriction; relaxed when sub-delegation is
  specified).

On success the delegation is stored and indexed by both `proxy_key` and
`issuer/participant_id`.

#### Query by delegation ID (primary lookup)

```
GET /key/delegation:key:1775477969437951000:ab12

→ 200
{
  "delegation":    { /* key-delegation.v1 */ },
  "registered_at": "...",
  "node_id":       "node:did:key:z..."
}
```

Returns exactly one entry or `404`. This lookup is for operator inspection,
publication state, revocation/audit, and local prewarming. It is no longer
required by remote passport verification.

#### Query by proxy key (secondary lookup)

```
GET /key?proxy_key=did:key:z6Mk...
```

Returns all active (non-expired, non-revoked) delegations where `proxy_key`
matches the given `did:key`.  Multiple concurrent delegations for the same proxy
key from different participants are possible but unusual; the response is a list.
Used primarily by the background sync task for proactive cache pre-warming.

#### Query by participant (discovery and auditing)

```
GET /key?participant_id=participant:did:key:z...&capability=network-ledger
```

Returns all active delegations issued by that participant for the given
capability.  Useful for monitoring, auditing, and key rotation workflows.

#### Revocation

Delegation passports are revoked through the existing `/revocations` surface,
using the same `capability-passport-revocation.v1` schema with `revocation_id`
referencing the `delegation_id` field:

```json
{
  "schema":         "capability-passport-revocation.v1",
  "revocation_id":  "revocation:delegation:key:...",
  "target_id":      "delegation:key:<timestamp>:<random>",
  "signed_by":      "issuer",
  "reason":                "key_rotation",
  "revoked_at":            "...",
  "issuer/participant_id": "participant:did:key:z...",
  "issuer/node_id":        "node:did:key:z...",
  "signature":             { "alg": "ed25519", "value": "..." }
}
```

Seed Directory consumers poll `/revocations` with the existing cursor mechanism.
The daemon's background sync (`sync_seed_directories_once`) invalidates affected
delegation cache entries on receiving a matching revocation.

### `DelegationCache`

A new in-memory cache on every consuming node, structurally analogous to
`PassportCache`:

```rust
struct CachedDelegation {
    delegation:  KeyDelegationPassport,
    cached_at:   Instant,
    valid_until: Option<Instant>,  // None = use delegation.expires_at
}

// primary index: keyed by delegation_id (exact, deterministic lookup)
// secondary index: keyed by proxy_key did:key (for proactive pre-warming by capability)
type DelegationCache = HashMap<String, CachedDelegation>;
```

Two management lookup paths are supported:

- **By `delegation_id`** (primary for management/revocation): exact match from
  the `issuer_delegation.delegation_id` field embedded in the capability
  passport, or from an issued-delegation record.
- **By `proxy_key`** (secondary, used for operator inspection and ad hoc
  lookup): Seed Directory answers `GET /key?proxy_key=...`, but the daemon's
  proactive sync does not enumerate by capability class.

The cache is populated:
- proactively by the background seed-sync task using known `delegation_id`
  values from local issued-delegation records and inline `issuer_delegation`
  proofs observed during verification/admission,
- on-demand when a verifier encounters a `delegation_id` not present in the
  cache (fires an async Seed Directory fetch via `GET /key/{delegation_id}`).

TTL default: 10 minutes.  Revocation events (received via `/revocations` poll)
immediately invalidate matching entries regardless of TTL.

### Verification algorithm

The updated capability passport verification procedure:

```
verify_capability_passport(passport, sovereign_participant_ids, now, required_grant):

  participant_id = passport["issuer/participant_id"]
  unless participant_id ∈ sovereign_participant_ids:
    reject("issuer is not a sovereign participant")

  proof = passport["issuer_delegation"]
  if proof is absent:
    // direct signing path — existing behaviour
    verify_signature(passport, public_key_from_did_key(participant_id)) or reject
    return OK

  // proxy signing path
  if participant_id_from_did_key(proof.principal_key) != participant_id:
    reject("delegation issuer mismatch")

  verify_signature(proof.canonical_payload, proof.principal_key, proof.principal_signature)
    or reject("delegation proof signature invalid")

  if proof.expires_at <= now:
    reject("delegation proof expired")

  verify_signature(passport, proof.proxy_key) or reject("proxy signature invalid")

  grants = proof.grants[required_grant.type] ?? []
  unless required_grant.target ∈ grants or "*" ∈ grants:
    reject("capability not covered by delegation grant")

  return OK
```

The remote verification path has no Seed Directory fetch and no
`DelegationCache` dependency.  Seed Directory and the local cache remain useful
for discovering, publishing, listing, revoking, and choosing local delegation
records before signing.

## Components and Roles

### Daemon — proxy key store

- Stores `ProxyKeyRecord` in the daemon state/commit-log projection.
- Shares the `ParticipantKeyEnvelope` format (and unlock/lock mechanism from
  Proposal 031) for encrypted storage.
- Exposes runtime-first HTTP surface for generation, import, export, unlock,
  listing, and deletion under `/v1/host/proxy-keys/...`.

### Daemon — delegation passport lifecycle

- Issues `key-delegation.v1` passports on operator request: resolves proxy key,
  builds and signs the artifact, and stores a full
  `IssuedKeyDelegationRecord` with `stored_at`, `last_published_at`,
  `published_endpoints`, `last_revoked_at`, and `last_revocation_id`.
- Lists and reads issued delegation records under `/v1/host/delegations`.
- Publishes through `POST /v1/host/delegations/{delegation_id}/publish`.
- Revokes through the existing `capability-passport-revocation.v1` path with
  `target_id = delegation_id`, then projects that state into the local record.

### Daemon — verification layer

- Extends participant signing with `ParticipantSigningContext`:
  `Direct { participant_id, private_key }` or
  `Delegated { proxy_private_key, proof }`.
- Extends capability-passport and issuer-revocation verification to accept
  inline `issuer_delegation` and to check the required grant at the policy
  boundary.
- Keeps `DelegationCache` on the management/signing side; remote verification is
  self-contained.

### Daemon — background sync

- `sync_seed_directories_once` refreshes `/key/{delegation_id}` by known
  delegation ids: locally issued records plus ids observed in inline
  `issuer_delegation` proofs during verification/admission.
- Populates `DelegationCache`, invalidates entries matching revocations from
  `/revocations`, and projects delegation revocations into local issued records
  so future local delegated signing does not reuse revoked delegations.

### Seed Directory — `/key` surface

- Accepts `PUT /key/{delegation_id}` registrations; verifies delegation
  signature and policy constraints before storing.
- Answers `GET /key?proxy_key=...` and `GET /key?participant_id=...&capability=...`
  queries.
- Participates in the existing `/revocations` cursor feed for delegation
  revocation events.

### Node UI — delegation management

- Lists active proxy keys and their associated delegations.
- Guides operator through: generate/import proxy key → issue delegation → publish
  to Seed Directory.
- Shows delegation expiry prominently; warns when `expires_at` is within 14 days.
- Shows revocation action on each live delegation.
- Handles `signing_key` display in capability passport detail view.

## Workflows

### Issue a delegation passport

1. Operator generates or imports a proxy key via
   `POST /v1/host/proxy-keys/generate` or
   `POST /v1/host/proxy-keys/import`.
2. Operator opens "Delegation" panel; selects the proxy key and the capability
   IDs to grant (e.g. `network-ledger`); sets `expires_at`.
3. UI calls `POST /v1/host/proxy-keys/{key_id}/issue-delegation`.
4. Daemon verifies the participant key is available (unlocked per Proposal 031
   if passphrase-locked), builds and signs the `key-delegation.v1` artifact,
   and stores it in the local issued-delegation read model.
5. Operator publishes: `POST /v1/host/delegations/{delegation_id}/publish`.
6. Daemon pushes the delegation to Seed Directory `PUT /key/{delegation_id}`;
   logs the accepted endpoints with `last_published_at`.

### Sign a capability passport using the proxy key

1. Operator (or automated flow) calls
   `POST /v1/host/capabilities/capability.passport.issue`
  for a capability covered by an active local delegation.
2. Daemon chooses a participant signing context. If a matching delegation and
   unlocked proxy key are available it chooses `Delegated`; otherwise it chooses
   `Direct` and requires the participant key.
3. In delegated mode the daemon signs the capability passport with the proxy key
   and embeds `issuer_delegation`. The participant key is not required.
4. Capability passport is stored and may be published to Seed Directory `/cap`
   as usual.

### Rotate proxy key

1. Operator generates a new proxy key.
2. Operator issues a new delegation passport for the new key.
3. Operator revokes the old delegation: the local daemon stops choosing it for
   future signatures. Already issued capability passports remain valid until
   their own `expires_at` and the embedded proof's `expires_at` unless the
   passport itself is revoked or a consuming policy additionally rejects
   revoked proof `delegation_id`s.
4. Operator deletes the old proxy key from the store (refused if it is the
   `signing_key` of any non-expired capability passport that hasn't been
   superseded — UI should warn).

### Emergency revocation

1. Participant key is unlocked.
2. Operator calls `POST /v1/host/delegations/{delegation_id}/revoke`.
3. Daemon signs a revocation artifact and publishes to Seed Directory
   `/revoke`.
4. Other nodes pick up the revocation on their next `/revocations` poll; their
   `DelegationCache` entries are invalidated.
5. Future local issuance does not use the revoked delegation. Already-issued
   proxy-signed artifacts still carry enough proof to verify until proof expiry;
   revoke the capability passport too if the intended effect is immediate
   withdrawal of that passport.

## Relationship to Prior Proposals

### Proposal 024 (Capability Passports)

This proposal extends Proposal 024's signing model. The
`capability-passport.v1` schema gains optional `issuer_delegation` carrying a
compact inline proof. Verification logic gains the proof → proxy-key branch.
All existing direct-signed passports continue to work without modification.

That branch belongs to v1. [P024-014](024-capability-passports-and-network-ledger-delegation.md#service-scope)
requires direct operator and node signatures on the proposed v3
service passport. A proxy needs a separately approved service profile.

### Proposal 025 (Seed Directory as Capability Catalog)

The Seed Directory gains a new `/key` endpoint alongside `/cap` and
`/revocations`.  The operational model (node pushes, directory verifies and
stores, consumers poll) is identical.  Delegation revocations flow through the
existing `/revocations` cursor.

### Proposal 030 (Identity Recovery Service)

Orthogonal.  Proposal 030 addresses recovery after loss of the participant key;
this proposal reduces how often the participant key must be used.  Together they
form a coherent key hygiene strategy: the participant key is cold (030 ensures
it can be recovered if lost; 032 ensures it rarely needs to be live).

### Proposal 031 (Participant Key Passphrase Lock)

Directly complementary.  Proposal 031 makes the participant key require explicit
human unlock; this proposal reduces the operations that require the participant
key to fire, making the locked-by-default posture practical for production nodes.

The proxy key store shares the `ParticipantKeyEnvelope` storage format with
Proposal 031's key encryption layer, avoiding parallel implementations.

## Known Limitations (MVP)

- **`max_chain_depth: 0` only**: sub-delegation is not implemented.  The field
  exists in the schema but verifiers reject any delegation with a non-zero value.
- **Single signature**: M-of-N multisig is not implemented.  The schema is
  designed to accommodate a future `co_signatures` extension field without
  breaking existing delegations.
- **`signing/capability` grant type only**: other grant types (`signing/org` etc.)
  are reserved namespace entries.  Verifiers ignore unknown grant types; issuance
  UI must not allow them until a covering proposal is accepted.
- **Revocation lag**: consuming nodes that do not run the seed-sync background
  task (or run it infrequently) may honour a revoked delegation for up to one
  cache TTL.  This is a deployment concern, not a protocol flaw, but it means
  revocation is eventually consistent, not immediate.
- **No wildcard revocation**: revoking all delegations for a participant (e.g.
  after participant key compromise) requires enumerating and revoking each
  delegation individually.  A "revoke all by issuer" shortcut is a Post-MVP
  item.
- **Proxy key tied to a single node**: the proxy key store is local.  A proxy
  key generated on one node cannot be automatically shared with sibling nodes in
  a multi-node deployment.  Operators must import/export manually.

## Post-MVP

- **Sub-delegation** (`max_chain_depth: 1`): a proxy key may issue a further
  delegation, allowing tiered key hierarchies for large operator teams.
- **M-of-N multisig**: `co_signatures` array in `key-delegation.v1`; verifier
  requires ≥ M valid signatures over the same canonical payload.
- **Additional grant types**: `signing/org` (sign org identity artifacts),
  `signing/proxy` (explicit permission to create sub-delegations),
  `signing/revocation` (proxy key may sign revocations on behalf of participant).
- **Wildcard revocation**: `POST /key/revoke-all?issuer=participant:did:key:z...`
  for emergency key compromise scenarios.
- **Delegation health monitor**: daemon background task that warns when
  active delegations are within N days of `expires_at`; surfaces in UI and
  optionally triggers an SSE event.
- **Cross-node proxy key sync**: a signed export bundle that can be imported on
  a sibling node, with the provenance of the original node recorded.

## P076-036 bounded observation material

Messaging V2 presentation may carry one existing signed revocation status under
explicit per-grant disclosure opt-in. The receiver authenticates this material
even with useful cached evidence. Shared monotonic local knowledge preserves
withdrawals separately from the selected signed snapshot. Useful attached/local
evidence avoids acquisition; missing or stale evidence permits one bounded online
attempt. This is not a product NoFetch policy. The original signed lease, at most
300 seconds from `as_of` and possibly shorter by profile, remains authoritative.
Current root/custody, scope and time are checked at use. The attachment never
installs authority or creates consent, and does not claim later offline delivery.
See [P076-036](076-limited-messaging-grants-decision.md#p076-036-bounded-status-presentation-and-offline-acceptance).

The review follow-up keeps a fixed 60-second builder margin, so profiles with
budgets at or below that margin normally omit the attachment and rely on exact
local observations or online fallback. Local observation
store capacity has a distinct unavailable cause; it is neither issuer revocation
nor a claim that the remote status authority is down. Owner policy changes are
audited local metadata, not signed delegations, and create no authority.

P076-038 keeps the signed `as_of` as the first possible authorization time.
Within five seconds of local clock lead, a signed status can advance durable
revision and withdrawal knowledge while use remains pending. The local retry at
`as_of` rechecks the current root and profile without another status acquisition.
This tolerance never extends `valid_until` or the 300-second lease. See
[P076-038](076-limited-messaging-grants-decision.md#p076-038-two-physical-host-consent-renewal-qualification).

## Private provider-bound Vault profile

S008 defines
[`agora-vault@v1`](../60-solutions/008-agora/008-agora.md#private-vault-passport)
for private holder proof at one admitted Agora provider. The profile
uses the same separation of proof, scope, trust and freshness.
Its opaque partition and composite device reference do not expose a
portable participant identity chain. A provider-signed passport is
checked against the exact issuance request. Private effects require
a holder proof over the exact passport digest, operation selector and
jointly derived channel binding. The provider rechecks the current
generation and grant in the effect transaction.
