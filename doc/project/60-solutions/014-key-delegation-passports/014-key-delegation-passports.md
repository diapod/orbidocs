# Orbiplex Key Delegation Passports

`Orbiplex Key Delegation Passports` is a protocol-level solution component that decouples a participant's sovereign identity key from operational capability passport signing. A participant issues a scoped `key-delegation.v1` artifact authorizing a separate proxy key (`did:key`) to sign capability passports on their behalf within explicit grant boundaries.

The component uses an **inline proof model**: proxy-signed artifacts carry a self-contained `DelegationProof` embedding the delegation passport in compact form. Verifiers validate the proof inline without fetching the full delegation passport from a remote source. The full `key-delegation.v1` passport remains the canonical artifact for registration, operator management, local signing selection, publication, and revocation feeds.

The cross-artifact guidance is
[P032: Bounded Verification Material Across Artifact Families](../../40-proposals/032-key-delegation-passports.md#bounded-verification-material-across-artifact-families).
Reuse the current compact proof rather than adding a parallel evidence format.
Self-contained signature/delegation verification is relative to the receiver's
local trust and time context; it does not establish current non-revocation or
operation admission. Profiles bound size/work, document reference/cache
dependencies, preserve pseudonym privacy and qualify their network-disabled
verification separately. Current `done` rows below do not establish every
consumer's offline readiness, and the single-hop guard remains unchanged.

[P032's shared verification operations](../../40-proposals/032-key-delegation-passports.md#shared-verification-operations)
make this a common contract for family adapters, including
[Whisper signals, embargo proofs and case succession](../../40-proposals/013-whisper-social-signal-exchange.md#portable-verification-profiles).
They share evidence-access and verification laws without treating a nym
certificate or case-key commitment as a `DelegationProof`. This planned adoption
adds no delegation hop or universal proof carrier.

## Purpose

The component is responsible for:

- defining the `key-delegation.v1` delegation passport contract,
- providing the `DelegationProof` compact inline proof form,
- supporting participant signing context with both `Direct` and `Delegated` variants,
- managing proxy key lifecycle (generate, import, store, list, delete),
- issuing delegation passports signed by the participant key,
- building proxy-signed capability passports with embedded delegation proofs,
- verifying proxy-signed artifacts through the inline verifier path,
- exposing Seed Directory `/key` endpoints for delegation discovery,
- maintaining separate delegation and passport caches with background sync,
- exposing operator surfaces for delegation management.

## Scope

Planned descriptor-transfer continuation:
[P024-008](../../40-proposals/024-capability-passports-and-network-ledger-delegation.md#capability-schema-acquisition)
consumes [P028 acquisition/admission](../../40-proposals/028-service-schema-catalog.md#cross-node-descriptor-acquisition)
for exact `capability-schema.v1` refs over AD/INAC or admitted P088 pull.
This is a consumer binding, not new passport authority. Receipt, cached schema
availability and capability verification remain separate; existing inline proof
requirements and offline verification are not replaced with network lookups.

This document defines solution-level responsibilities of the Key Delegation Passports component.

It does not define:
- multi-hop delegation chains beyond the MVP single-hop guard (`max_chain_depth = 0`),
- delegation-based authorization for non-signing capabilities in MVP,
- cross-federation delegation discovery beyond Seed Directory `/key` surface,
- Node UI delegation management views (deferred to later UI iteration).

## Must Implement

### Delegation Passport Contracts

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`

Related schemas:
- `key-delegation.v1`
- `capability-passport.v1`

Responsibilities:
- define `KeyDelegationPassport` with schema version, delegation id, principal and proxy keys, grants, max_chain_depth, and expiry,
- define `DelegationProof` as the compact inline proof form embedded in proxy-signed artifacts,
- define `KeyDelegationSignature` with canonical signing under domain `key-delegation.v1`,
- validate structural integrity: principal key derives to participant id, proxy key starts with `did:key:`, delegation id starts with `delegation:key:`,
- support grant matching for wildcard `*`, `signing/capability`,
  `signing/agora-record`, and `signing/messaging-send`,
- build canonical payloads excluding both `signature` and optional `issuer_delegation`.

Status:
- `done`

### Participant Signing Context with Delegation

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/40-proposals/037-generic-signing-service.md`

Related schemas:
- `key-delegation.v1`
- `capability-passport.v1`

Responsibilities:
- provide `ParticipantSigningContext` with `Direct` and `Delegated` variants,
- route capability passport and issuer-revocation signing through `sign_as_participant`,
- verify proxy-signed artifacts against embedded `DelegationProof` at the inline verifier boundary,
- fall back from delegated to direct signing when no active delegation or unlocked proxy key is available.

Status:
- `done`

### Proxy Key Lifecycle and Daemon Storage

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/40-proposals/031-participant-key-passphrase-lock.md`

Related schemas:
- `key-delegation.v1`

Responsibilities:
- generate proxy Ed25519 keypairs and derive canonical `proxy:did:key:...` identifiers,
- store proxy private keys as plaintext or `ParticipantKeyEnvelope` when passphrase-protected,
- persist `ProxyKeyRecord` and `IssuedKeyDelegationRecord` through append-only facts, startup replay, and checkpoint capture,
- expose operator HTTP surfaces for proxy key create, import, list, and delete.

Status:
- `done`

### Delegation Issuance and Passport Integration

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`

Related schemas:
- `key-delegation.v1`
- `capability-passport.v1`

Responsibilities:
- build a `KeyDelegationPassport` from operator participant identity, local node identity, proxy key, grants, and expiry,
- sign the delegation passport with the participant key,
- when issuing a proxy-signed capability passport: resolve proxy key, resolve live delegation, verify grant coverage, build `DelegationProof`, sign with `ParticipantSigningContext::Delegated`,
- embed returned `issuer_delegation` in the capability passport,
- guard full-passport MVP: reject `max_chain_depth > 0` on registration and management surfaces.

Status:
- `done`

### Delegation-Aware Passport Verification

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`

Related schemas:
- `key-delegation.v1`
- `capability-passport.v1`

Responsibilities:
- verify proxy-signed capability passports through the inline `DelegationProof` without fetching the full delegation passport from a remote source,
- verify proof principal signature with `proof.principal_key`, derive to expected participant id, check expiry,
- verify the artifact signature with `proof.proxy_key`,
- check required grant at the domain-policy boundary,
- reject `max_chain_depth > 0` at verification time.

Status:
- `done`

### Seed Directory `/key` Delegation Endpoints

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`

Related schemas:
- `key-delegation.v1`

Responsibilities:
- expose `PUT /key/{delegation_id}` for delegation publication,
- expose `GET /key/{delegation_id}` for delegation fetch,
- expose `GET /key?proxy_key=...` for proxy-key lookup,
- expose `GET /key?participant_id=...&capability=...` for grant-aware discovery,
- flow delegation revocations through the same revocation feed as passport revocations, carrying `target_id` cleanly.

Status:
- `done`

Implementation note: `seed-directory` exposes `PUT /key/{delegation_id}`,
`GET /key/{delegation_id}`, and `GET /key?...` for proxy-key,
participant, and grant-aware discovery. Focused handler coverage verifies
signed delegation publication, get/query readback, and fail-closed rejection
of `max_chain_depth > 0` for the MVP single-hop guard.

### Delegation Cache and Background Sync

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`

Responsibilities:
- maintain a separate `DelegationCache` from `PassportCache` — related but not identical semantics,
- prefetch key delegations for local signing and operator views through background sync,
- invalidate delegation cache entries on delegation revocations,
- never pass `DelegationCache` into remote capability passport signature verification — proxy-signed artifacts verify from their embedded proof.

Status:
- `done`

### Operator Delegation Management Surfaces

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`

Related schemas:
- `key-delegation.v1`

Responsibilities:
- expose daemon HTTP endpoints for proxy key lifecycle, delegation issue/publish/revoke,
- expose optional schema exposure for `key-delegation.v1`,
- keep daemon contract stable before adding Node UI delegation views.

Status:
- `done`

Implementation note: daemon local-control routes expose proxy-key generate,
import, list, unlock, export, delete, delegation issue, active-delegation
lookup, issued-delegation list/detail, publish, and revoke. Node MVP tracking
marks the operator-visible active/revoked/expired read model and Seed Directory
publication/sync path as done; richer Node UI screens remain a product-layer
iteration, not a solution blocker.

### Private Agora provider scope {#private-agora-provider-scope}

P104-004 adopts the bounded verification split for
[S008 private provider authority](../008-agora/008-agora.md#private-provider-authority).
The passport holder proves possession of a provider-specific delegated
device key. The provider checks the exact grant scope, the delegation's
generation and durable device cut before granting each operation or
refresh. Use private provider-local owner references for this profile.
M1 freezes the wire format and verification inputs with the S008 owner.

## May Implement

### Multi-Hop Delegation Chains

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`

Related schemas:
- `key-delegation.v1`

Responsibilities:
- support `max_chain_depth > 0` for chained proxy delegations beyond the MVP single-hop guard,
- validate chain depth, expiry monotonicity, and grant narrowing at each hop.

Status:
- `planned`

### Node UI Delegation Management

Based on:
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/60-solutions/001-node-ui/001-node-ui.md`

Responsibilities:
- provide operator-facing UI for proxy key and delegation lifecycle management,
- surface delegation cache state in component health views.

Status:
- `planned`

## Out of Scope

- multi-hop delegation chains beyond the MVP single-hop guard,
- delegation-based authorization for non-signing capabilities in MVP,
- cross-federation delegation discovery beyond Seed Directory `/key` surface,
- the `ParticipantKeyEnvelope` passphrase-lock contract itself (see Proposal 031).

## Consumes

- `key-delegation.v1`
- `capability-passport.v1`
- `capability-passport-revocation.v1`
- `participant-bind.v1`
- Seed Directory `/revocations` feed

## Produces

- `key-delegation.v1`
- `DelegationProof` (embedded in `capability-passport.v1`)
- proxy-key and delegation records in daemon state
- Seed Directory `/key` responses
- operator management HTTP surfaces

## Related Capability Data

- `014-key-delegation-passports-caps.edn`

## Implementation Resources

- `014-key-delegation-passports-coding-guide.md` — step-by-step implementation guide
- `014-key-delegation-passports-impl.md` — implementation guidelines and layered rollout
- `014-key-delegation-passports-impl-decisions.md` — implementation decisions and trade-offs

## Notes

This solution component implements the inline proof model from Proposal 032. The key design invariant: proxy-signed artifacts are self-contained. A verifier validates the embedded `DelegationProof` without fetching the full delegation passport. The full passport is only needed for registration, management, publication, and revocation — never for online signature verification.

The component lives primarily in the `capability` crate (delegation types, grant matching, inline verification), with daemon-side storage, Seed Directory `/key` persistence, and operator HTTP surfaces. The `max_chain_depth > 0` guard is explicit at every registration, management, and verification boundary — the path for multi-hop chains is structurally prepared but intentionally blocked in MVP.

P076-038 applies the same portable-verification boundary to Messaging's existing
signed issuance status, without making that status a delegation proof. A status
signed up to five seconds ahead of the receiver's local clock may preserve
revision and withdrawal knowledge but cannot authorize passport use before its
signed `as_of`. The receiver's local retry uses the same verifier and current
root; no new issuance authority is inferred from transport. See
[P076-038](../../40-proposals/076-limited-messaging-grants-decision.md#p076-038-two-physical-host-consent-renewal-qualification).

P035-019 applies portable verification to Agora admission, with a distinct
P037 `witness-key-delegation.v1` role/profile/window contract. It does not change
the P032 v1 preimage or make a witness receipt a current capability. Local trust
admission, signed history and present authority remain separate. The planned
P032 v2 lower-time-bound and ingest migration analysis is recorded in
`node:docs/development/P032-V2-INGEST-ANALYSIS.md`; it supplies no v2 runtime claim.
The 2026-10-29 P035-019/LLR-002 qualification establishes ordinary read-only
Agora inspection with independently admitted witness trust and OS-denied network
access, including detached privacy. Its A–E results and exact source pins are in
`node:docs/audits/ACCEPTANCE-P035-019-2026-10-29.md`; no P032 authority or
additional delegation hop follows.

LLR-003/P041-001 preserve this authority boundary: Memarium carries the same
bounded receipt material, while historical ingest checks a separately admitted
current presenter capability. The P015 epoch closure is terminal issuer knowledge,
not a renewed certificate or capability. Material v2 remains locally verifiable;
v1 stays readable without inferred closure. Independent acceptance is owned by
LLR-003 and P041-001; implementation does not inherit P035-019 qualification.

The 2026-10-30 independent LLR-003/P041-001 qualification passed for the bounded
custody/current-presenter profiles, with real P015-006 status/closure lifecycle
and synthetic v2 certificates. Exact source pins, isolated consumers, retention
and exclusions are recorded in `node:docs/audits/ACCEPTANCE-PORTABLE-CUSTODY-2026-10-30.md`.
This does not close P015-005, P036 parent scope, LLR-009 or release qualification.


### Portable case succession boundary (2026-11-02)

P015-004's AuthenticSuccession is a pure possession/binding result. LLR-006's
historical P035 anchor adapter uses exact signed author bytes or the separately
admitted detached witness claim. It does not create local trust, ordered case
history, current authority or a P032 grant. Status scope checks reuse immutable
verified material without re-signing, truncating or silently fetching it.
LLR-008/009 retain their own acceptance/time and current-status gates.


### Ordered-case runtime qualification, 2026-11-07

P015 AuthenticSuccession now feeds qualified LLR-008 acceptance and LLR-007 continue-case as separate results. Historical status at acceptance and current source/case status remain distinct; no publication capability or source/ref merge follows. Full LLR-009 and production P015-005 remain open.
See `node:docs/audits/ACCEPTANCE-LLR007-LLR008-PEX001-2026-11-07.md` and `node:docs/evidence/portable-admission/2026-11-07-case-continuity-qualified`. Earlier staged pending claims are superseded only for this bounded profile.

Author closure now follows the actual continuity-key custody/PEX/authority path without predecessor CAS; a closed head preserves the historical successor and prevents current effects after recipient restart. Erasure alone is not closure. The expanded scoped review is recorded in `node:docs/audits/REVIEW-LLR007-LLR008-PEX001-2026-11-07.md`.

### Offline portable succession, 2026-11-22

LLR-009 independently qualifies the bounded Whisper presentation under local
trust on macOS, with a separate verdict for operator-enabled attestation.
P015-004 still establishes authentic succession. LLR-008 acceptance and current
case/source observations supply separate results. The proof scope and retained
offline measurements are at `node:docs/evidence/private-case-continuity/2026-11-22-llr009-portable-succession/README.md`.


## Private Agora Vault scope

The [S008 private Vault profile](../008-agora/008-agora.md#private-vault-passport)
applies the same separation of proof, scope, trust and freshness to an
opaque provider partition. Its provider-signed passport binds a
composite device holder and a generation in the provider's own
authority store. It carries no public participant chain. Provider
proof alone supplies no right to perform an artifact effect. The
consumer verifies a holder proof over the exact passport, selected
operation and current TLS channel. Current provider authority is
checked separately at the artifact effect.
This closed profile stays in its private provider audience.
