# Proposal 059: Participant, Nym, and Routing-Subject Key-Role Derivation

Based on:
- `doc/project/20-memos/participant-seed-contract-v1.md`
- `doc/project/20-memos/nym-layer-roadmap-and-revocable-anonymity.md`
- `doc/project/40-proposals/014-node-transport-and-discovery-mvp.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/40-proposals/030-identity-recovery-service.md`
- `doc/project/40-proposals/031-participant-key-passphrase-lock.md`
- `doc/project/40-proposals/037-generic-signing-service.md`
- `doc/project/40-proposals/038-key-roles-and-key-use-taxonomy.md`
- `doc/schemas/pseudonym-vault.v1.schema.json`

Promoted to:
- `doc/project/60-solutions/026-pseudonym-vault-and-key-roles/026-pseudonym-vault-and-key-roles.md`

## Status

Accepted - Node MVP runtime implemented

## Date

2026-05-16

## Executive Summary

Orbiplex already has one concrete role split in the Node networking layer:
Ed25519 signs long-lived identity artifacts while a static X25519 key-agreement
surface is deterministically derived for session establishment. Participant,
nym, and routing-subject handling, however, still mostly speaks in terms of one
signing key and does not yet define a coherent model for encryption, local
secret storage, or private recovery without publicly exposing `participant-id`.

This proposal extends the same layered discipline to participant, nym, and
routing-subject material.

Key decisions:

1. The current `orbiplex-participant-seed-v1` signing derivation remains stable
   and backward compatible; existing `mnemonic -> participant:did:key:...`
   mapping must not change.
2. New key roles are added through deterministic, versioned derivation from a
   participant root seed, not by ad-hoc chaining from one private key into the
   next.
3. `participant/vault-wrap` is a local symmetric wrapping purpose for encrypted
   vault storage, not a public wire identity.
4. Nyms SHOULD use random per-nym local seeds stored inside an encrypted
   participant-owned vault rather than being fully deterministically derived
   from the participant root.
5. Routing subjects (`routing:did:key:...`) SHOULD follow the same private
   vault discipline as nyms, but with delivery/contact semantics rather than
   authorship semantics.
6. `pseudonym-vault.v1` is the first schema seed for this private vault. It MAY
   be synchronised to external storage, but only
   as an opaque, encrypted, versioned blob with no public `participant-id`
   disclosure.
7. Public envelopes and encrypted payload metadata MUST NOT expose participant
   recovery recipients or otherwise reveal `nym -> participant` or
   `routing-subject -> participant` linkage.

MVP implementation decisions:

1. `participant/vault-wrap` defaults to the root-only compatibility profile;
   an optional `root+local-passphrase` profile adds a local second factor
   without changing the public role purpose.
2. The participant root remains implicit behind mnemonic/recovery flows; it is
   not materialized as a separate public or syncable artifact.
3. Vault synchronization uses a single-writer latest-snapshot model:
   importing an older version is rollback rejection, and importing a higher
   version that does not supersede the local latest snapshot is explicit
   conflict rejection.
4. `route:...` remains an advisory routing identifier with no mandatory
   keypair or recovery model. `routing:did:key:...` is the cryptographic
   routing-subject identity whose seed belongs in the encrypted vault.
5. `participant/dh` is a local-only role: it may be derived on demand for
   controlled direct/sealed protocols, but it is not published as a standing
   Seed Directory, node advertisement, capability advertisement, vault metadata,
   or recovery-bundle metadata artifact.
6. `participant/recovery-wrap` is implemented as a local sealed recovery-bundle
   wrapping purpose. It is not social recovery, escrow, or hardware custody.

For the proposed [standing nym](112-nymosium/nym-personas-and-operation-proofs.md#persona)
select only an S026 key created for standing use in this federation.
Check [origin and generation](112-nymosium/persona-privacy-baseline.md#lifecycle)
on import and restore. Keep generation independent of grant expiry.
Never derive K from a participant, matter or contact route.
A narrow or pairwise key
cannot become a standing author key by changing its label. Refuse
the inverse conversion and unknown origins too.
In [P112-018 NP10](112-nymosium/persona-proof-feasibility.md#registration)
distinguish proof of local key origin from proof of first registration
after B. Key generation alone cannot establish registry history.
A new persona identifier bound to a round cannot certify a fresh
signing key. Keep this alternative outside the r2 key rule.

[P112](112-nymosium.md#issuance) reuses the independent nym seed.
The participant signs a concealed commitment to its public descriptor
and exact use. Keep the signature on the private eligibility leg. Vault
restoration supplies no new eligibility or authority to open case evidence.
Keep [P112 notice destinations](112-nymosium.md#notice-and-standing)
independent of nym keys, redemption reply keys and identity recovery.
Use distinct one-use keys for notice encryption and proof of standing.
Verify new authority before replacing lost return material.

### Private benefit recovery after Alpha {#benefit-recovery}

[P114-002](114-private-reputation-and-benefits-across-nyms.md#lifecycle)
would reuse S026 encrypted custody and restore checks for an independent
claim secret, private return key, receipt and pending request state.
Keep the claim secret and return key in the protected vault. Do not
derive either from a nym seed or a recovery identifier. Show the
retention choice before deleting the author key. Verify recovery
separately. A restored wallet cannot authorize a second claim or
override current issuer and settlement state. Test loss and rollback
under PB01, PB06 and PB09.

## Context and Problem Statement

Orbiplex currently freezes the following relevant pieces:

- `orbiplex-participant-seed-v1` defines participant creation/import from a
  BIP39 mnemonic and yields one stable Ed25519 participant signing identity.
- `participant-key-envelope.v1` protects participant signing material at rest
  with a local passphrase-controlled envelope.
- Node transport already uses a deterministic Ed25519-to-X25519 split for
  static key agreement in the peer-session handshake.
- `nym-certificate.v1` defines pseudonymous authorship and certification, but
  does not yet define how nym private material is recovered, rotated, or stored
  without leaking participant linkage.
- `routing-subject-binding.v1` already defines a public
  `routing:did:key:...` delivery/contact surface with an Ed25519 signature plus
  a separate `encryption/key/public`, but it does not yet define how that
  routing-subject material is privately derived, stored, or recovered.

This leaves several gaps:

1. There is no stable participant-facing model for key roles beyond signing.
2. There is no private, syncable vault model for nym or routing-subject secret
   material.
3. A naive multi-recipient encryption envelope that includes a participant
   recovery key on the wire would leak participant linkage in public metadata.
4. A naive design that derives every nym or routing subject deterministically
   from one participant secret would maximize blast radius and reduce privacy
   isolation.

Orbiplex needs a design that preserves:

- stable participant identity derivation,
- pseudonymous nym publication,
- privacy-preserving routing-subject delivery/contact surfaces,
- no public `participant-id` leakage in recovery paths,
- deterministic recovery where it helps,
- and layered separation between signing, transport DH, and local sealed
  storage.

## Existing Facts

1. `requirements-006-node-networking-mvp.md` already permits deterministic
   static X25519 derivation from the Ed25519 node identity for MVP transport.
2. `participant-seed-contract-v1.md` freezes the participant signing path as
   BIP39 -> PBKDF2-SHA512 -> SLIP-0010 Ed25519 -> `m/44'/2268'/0'`.
3. `participant-key-passphrase-lock.md` protects a participant signing key at
   rest, but still treats the protected payload as one signing secret rather
   than a role-partitioned vault.
4. `nym-certificate-and-renewal-baseline.md` models nym authorship and
   certification, but not nym encryption-key recovery or vault synchronisation.
5. `routing-subject-binding.v1` already treats `routing:did:key:...` as a
   signed public routing subject and carries a separate
   `encryption/key/public` for delivery/contact use.

## Goals

- Preserve the existing stable participant signing identity path.
- Introduce a participant-facing key-role derivation model that is compatible
  with the current signer and recovery-seed baseline.
- Provide a clean private-storage model for nym and routing-subject secret
  material without public participant linkage.
- Make encrypted backup and cross-device sync of nym and routing-subject
  material possible.
- Keep wire protocols and recovery storage stratified.

## Non-Goals

- This proposal does not replace `orbiplex-participant-seed-v1`.
- This proposal does not define a public nym-to-participant recovery service
  API.
- This proposal does not add a public recovery recipient to message envelopes.
- This proposal does not define social recovery, threshold custody, or HSM-only
  operation.
- This proposal does not require all nyms or routing subjects to be
  deterministically derived from one root.

## Options Considered

### Option A: Fully deterministic pseudonym derivation from the participant root

Benefits:

- minimal local state,
- easy regeneration of all nym and routing-subject keys from one seed.

Risks:

- one participant-root compromise compromises all pseudonyms,
- weaker isolation between nyms and routing subjects,
- difficult partial retirement and migration,
- stronger pressure toward metadata linkage mistakes.

### Option B: Public multi-recipient envelopes with participant recovery key

Benefits:

- conventional hybrid-encryption recovery pattern,
- participant can decrypt any nym-targeted or routing-targeted payload.

Risks:

- envelope metadata risks exposing a stable participant recovery recipient,
- public wire artifacts become a linkage oracle,
- directly conflicts with the requirement to avoid public `participant-id`
  exposure.

### Option C: Deterministic participant role roots plus encrypted private pseudonym vault

Benefits:

- preserves stable participant signing identity,
- adds explicit role split,
- keeps participant linkage off the wire,
- allows cross-device sync via ciphertext-only blobs,
- gives better per-pseudonym isolation than full deterministic derivation.

Costs:

- requires a private vault format and local sync lifecycle,
- requires a recovery/export story stronger than raw signing-key export.

## Decision

Orbiplex adopts **Option C**.

### 1. Stable participant signing path remains unchanged

`orbiplex-participant-seed-v1` remains the canonical signing identity path for
`participant:did:key:...`.

The current mapping:

```text
BIP39 mnemonic
-> PBKDF2-SHA512 seed
-> SLIP-0010 Ed25519
-> m/44'/2268'/0'
-> participant signing key
-> participant:did:key:...
```

MUST remain backward compatible.

New key-role derivation MUST be additive. It must not silently remap existing
mnemonics to different participant identifiers.

### 2. Participant key roles are derived from a root-seed layer, not chained from ad-hoc private keys

The model introduces a conceptual participant root-seed layer.

For mnemonic-backed participants this is the mnemonic-derived seed material
before the final signing-key projection. Future implementations MAY materialise
that layer explicitly; current implementations MAY keep it implicit as long as
compatibility is preserved.

Role-specific derivation must be deterministic, versioned, and domain-separated.
Representative labels:

```text
orbiplex/v1/participant/signing
orbiplex/v1/participant/dh
orbiplex/v1/participant/vault-wrap
orbiplex/v1/participant/recovery-wrap
```

The core invariant is:

- one root material,
- multiple role-specific derivation contexts,
- no informal “private key A becomes private key B” chaining.

[P104 §7.3](104-post-quantum-cryptographic-migration.md#73-keys-and-identifiers)
adds signing and static key-agreement roles derived from the 64-byte BIP39
participant root before the historical SLIP-0010 signing branch. For the
static participant key of suite `x25519-mlkem768@v1`, the project owner
selected X-Wing on 2026-11-29. P104-008 derives its 32-byte packed
decapsulation key with the existing `derive_role_seed_v1` contract:

```text
HKDF-SHA256(ikm = participant BIP39 seed,
            salt = ASCII("orbiplex-role-derivation-v1"),
            info = ASCII("orbiplex/v1/participant/kem/xwing-768"), L = 32)
```

X-Wing expands these 32 bytes with SHAKE256 to 96 bytes: the first 64
are the FIPS 203 seeds `d || z` and the final 32 supply the X25519 private
input. The signer may cache expanded components locally. An authorized
transfer of the X-Wing private key uses its 32-byte packed form. The
`participant/dh` binding authorizes the complete public agreement key for
controlled direct exchange under P059-015. The corresponding `nym/dh`
and `routing-subject/dh` bindings travel directly within each subject's
own scope, signed by that subject's identity. Keep all three out of
standing discovery and publicly projected metadata. The existing
`routing-subject-binding.v1` in §4 has its own delivery contract.
[P104 §7.7](104-post-quantum-cryptographic-migration.md#key-agreement-binding)

P104-008 checks that restoring the phrase reproduces the same public key,
descriptor and CID and opens ciphertext produced before recovery. The v1
participant identifier and X25519 derivation keep their existing vectors.
Nym and routing roles use their own per-item seeds and purpose labels (§4).
Their recovery also requires the exported vault snapshot and the destination
unlock or provisioning step. Rotating mailbox keys follow the retention and
recovery policy in [P104 §6.1](104-post-quantum-cryptographic-migration.md#61-mailbox-v2-security-requirements).

#### P104-004 agreement purposes and successor keys {#indexed-xwing-derivation}

Take the IKM from the role. The participant uses its 64-byte BIP39
root and a nym or routing subject uses the 32-byte seed of its sealed
vault entry. HKDF-SHA-256 uses the existing P059 extraction salt
`orbiplex-role-derivation-v1` and produces a 32-byte X-Wing packed
seed. The purpose chooses the full label from this table.

| Role | Role agreement label | Agora Vault label |
| --- | --- | --- |
| Participant | `orbiplex/v1/participant/kem/xwing-768` | `orbiplex/v1/participant/agora-vault/kem/xwing-768` |
| Nym | `orbiplex/v1/nym/kem/xwing-768` | `orbiplex/v1/nym/agora-vault/kem/xwing-768` |
| Routing subject | `orbiplex/v1/routing-subject/kem/xwing-768` | `orbiplex/v1/routing-subject/agora-vault/kem/xwing-768` |

The key index ranges from 1 to 4294967295. At index 1, HKDF info is
the ASCII label alone. This preserves all three P104-008 agreement
keys. At higher indices the info is the ASCII label followed by one
zero octet and the index as four big-endian octets. Renewal of the
same key preserves its index. A successor has a higher index and
requires the [provider recovery authority](#provider-recovery-authority)
and its publication checks.
Use authenticated private history to choose that index. Index
exhaustion leaves the existing label unavailable for new successors.
Binding generation remains a distinct fact. Family policy grants the
right to use `agora-vault` to a specific subject. The owner's
private grant can refer to the recipient's independently held key.

The ceremonial X-Wing recipient for Vault recovery uses the
participant BIP39 root and the ASCII label
`orbiplex/v1/participant/vault-recovery/kem/xwing-768` as its entire
info. There is no key index or provider frame. This permits
recovery of portable Vault exports with the same phrase. Online
export consumes the independently installed public descriptor.
Provider-facing exports omit the recovery recipient CID.

The [independent vectors](../../schemas/golden/p059-xwing-purpose-derivation.v1.json)
cover both IKM sizes, initial and successor indices, the separation
of roles and purposes, and the ceremonial recipient. The
provider-bound owner derivations have
[separate vectors](../../schemas/golden/p059-provider-recovery-derivation.v1.json).

#### Vault recovery capsule v1 {#vault-recovery-capsule-v1}

The capsule carries private recovery content for a provider line or a
local bundle. Export uses the pinned X-Wing public descriptor and a
fresh, random 32-byte content key for each capsule. The ceremonial
recipient reconstructs its private key from the phrase. Keep the
recipient CID, participant identity, vault id and private inventory
out of the clear header. Provider acceptance authenticates exact
capsule octets in its own scope. Only the recovery ceremony can check
whether their payload opens and satisfies the private vault contract.

| Octets | Field |
| --- | --- |
| 0–7 | ASCII `OBXVRE01` |
| 8–1127 | Raw X-Wing encapsulation ciphertext, ML-KEM first |
| 1128–1151 | Random XChaCha20-Poly1305 nonce for the content-key wrap |
| 1152–1175 | Independent random XChaCha20-Poly1305 nonce for the payload |
| 1176–1223 | Wrapped 32-byte content key and 16-byte authentication tag |
| 1224–end | Encrypted payload and 16-byte authentication tag |

The profile accepts between 1 and 16775976 plaintext octets. The
complete capsule has a hard limit of 16777216 octets. Shorter limits
from the enrolled line and the transport also apply. An unknown
marker, empty payload or extra unauthenticated octet is refused.

The P104 §3.2 envelope derivation uses the X-Wing shared secret and
the JCS context below. Values for the recipient and audience come
from the independently admitted scope. The capsule serializes only
the octets in the framing table.

| Context member | Value |
| --- | --- |
| `suite` | `x25519-mlkem768-hkdf-sha256+xchacha20-poly1305@v1` |
| `domain` | `orbiplex/p059/vault-recovery/v1` |
| `recipient/key/id` | CID-based key identifier of the ceremonial recovery recipient |
| `audience` | Closed object with `kind: provider-line`, `provider/key/id` and the opaque `line/id`, or a closed object with only `kind: local-bundle` |

The key wrap authenticates octets 0–1175 as AAD. The payload
authenticates octets 0–1223. A provider-line opening uses the line
and provider of the verified readback. A local bundle supplies its
explicit local audience. Its outer admission checks the chosen copy's
provenance before installation. Anyone with the public recipient can
seal a new capsule. A fresh content key also supplies input
to the existing domain-separated derivation for an optional
case-key projection. The projection owner applies the existing case
policy and audit. Provider readback of a capsule supplies historical
content. The current observed head and authority generation still
govern repair and live activation.

The [capsule vectors](../../schemas/golden/p059-vault-recovery-capsule.v1.json)
use the first public X-Wing draft-11 Appendix C vector. A Python
generator derives the wrap key and uses libsodium to produce both
capsules. The Rust reader checks the exact context, key and payload.

#### Device-local publication journal

A request for a new publication names the previously confirmed local
operation, if any. A stale local predecessor is refused before
contacting the provider. The publisher checks a fresh, nonce-bound
head before assigning a new operation id and preparing the write.
If it has a previously confirmed head for this device and line,
the head in the new reply must agree with it.
Persist the exact signed CAS control and capsule together before
transmitting either. For a delegated publication, keep the last
confirmed operation and the pending write under one authenticated
local journal record. Durably mark a prepared write as potentially
sent before its first exchange. Recheck the local authority before
handing the request to the transport.

A [complete before-effect refusal from the pinned provider](../60-solutions/008-agora/008-agora.md#recovery-private-transport)
can settle the first exchange while that process still owns the
journal. The local refusal is bound to the exact attempted write and
preserves the previous signed receipt. A lost or truncated reply and
a refusal of a later retry leave a possibly sent write pending. If a
process stops during settlement, reopen the authenticated journal and
use its durable result. Older journal entries without receipts are
treated as possibly sent. After restart the publisher can repeat its
saved operation without projecting or re-sealing the live Vault.
A different operation cannot replace a pending write.

The publisher verifies and persists the exact signed receipt before
reporting a new confirmation. That receipt establishes the historical
acceptance of these bytes. After a definitive refusal, `resume` reports
the stored refusal without replaying the refused request or returning
the previous receipt as a new confirmation. The local publication
endpoint returns `503` with `status: refused` and
`reason: p059-provider-publication-refused`. An unknown outcome uses
`status: outcome-unknown` and `retry: resume`.
After stopped renewal proves that an expired operation never took
effect, `resume` returns HTTP 503 with `status: no-effect` and reason
`p059-provider-publication-expired-unaccepted`. It must not retry.

A newly authorized publication can name the last confirmed operation
as its predecessor. Reusing the confirmed catalog for a live recording
requires an independently fresh provider observation of that exact
head and generation and a matching current catalog. With an unresolved
write, only a fresh observation that proves the exact pending effect
can witness current authority. The model and runtime evidence are
tracked under [P104-004](104-post-quantum-cryptographic-migration.md#p104-cas-before-effect-model).

The publication journal lives in provider-device custody. Profile
backup explicitly excludes that subtree, including future enrolled
device keys. Restore refuses a cut containing this custody. A new
profile requires a device enrollment before it can publish.

#### Device enrollment and explicit publication {#device-enrollment-and-explicit-publication}

The profile's OS owner runs `orbiplex-node-daemon profile-recovery
provider-device` with the profile stopped. `prepare` takes the exact
`p059-provider-pin.local.v1` file as a candidate. The operator confirms
the bytes using an independent `sha256:<base64url>` fingerprint
(`fingerprint-compare`), an independently designated exact copy
(`designated-copy`), or both. All supplied evidence must agree before
enrollment or recipient reinstallation. A disagreement between sources
stops preparation (`p059-provider-device-pin-status-conflict`). A
candidate from a recovery bundle has no authority by itself. The copy
comparison requires a separate file. Only the operator can establish
independent provenance, including independence from a lost profile after
theft.

The stopped [provider](../60-solutions/008-agora/008-agora.md#recovery-provider-host)
can export the candidate before line admission. Compare the fingerprint
over the transferred bytes including the final newline. A later export
cannot replace an enrolled pin through preparation, even with matching
evidence for the replacement. **Changing providers is unsupported in v1.**
A different provider CID on an enrolled profile yields
`p059-provider-device-pin-conflict-provider-change-unsupported`.
This includes a candidate extracted from a bundle and a retry with
`--restore-recipient`. Other changes to an enrolled pin still yield
`p059-provider-device-pin-conflict`.

A fresh profile has no enrolled provider to compare. Its operator must
independently confirm the original pin to recover the existing line.
Another provider requires fresh admission, a separate line and new grants.
Data and rights stay with the original provider under its retention and
expiry rules. [P104-030](104-post-quantum-cryptographic-migration.md#p104-provider-succession)
owns any transfer.

The closed local pin carries
`address`, `server_name`, `trust_anchor_der`, `leaf_sha256`,
`provider_key_id`, `provider_descriptor` and `snapshot_bytes`.
The address is a numeric socket address. The DER anchor uses unpadded
base64url. Local interface addresses, loopback, unspecified and multicast
addresses are refused. Physical independence still depends on the
operator's provider selection.

`prepare` seals two independently generated device signing keys under
node-local custody and the participant scope. New enrollments seal the
approval method and local Unix time in seconds alongside the pin and its
digest. The result includes the public descriptors, pin references and
`pin/adoption` with `source` and `adopted/at`. The combined source is
`fingerprint-compare+designated-copy`. The time records a local decision
and gives no freshness guarantee. A retry checks the supplied evidence
and returns the original keys and decision. Legacy enrollments omit the
decision. Older strict readers cannot load the extended local metadata.
The archive still excludes this device-local state.

New preparations also seal the exact input file. A repeated approval
can fill missing bytes on an earlier enrollment only when both the
original fingerprint and the parsed pin match. It preserves the device
keys, delegation and original decision. Re-encoding a parsed candidate
cannot supply missing bytes. The [local bundle](#vault-recovery-bundle-v2)
can transfer the candidate to a replacement.

`owners` accepts the phrase on stdin in the stopped-profile ceremony.
It emits the two owner descriptors and the opaque line for provider-local
admission. The
provider's [local admission command](../60-solutions/008-agora/008-agora.md#provider-local-admission-and-preparation-of-the-next-reserve)
owns quota and the initial delegation. After cut and repair,
its rearm command protects the accepted repair and prepares the next
reserve. Rearming carries no successor authority. `confirm` constructs
an exact nonce-bearing query using the owner pair. It requires a signed
current observation naming both prepared keys in their correct roles.
It can install initial admission at generation 1 or acknowledge the
same previously saved grant. New successor grants require the receipt
verified by `succeed`. Neither public ceremony report contains the
participant ID or the phrase. The service never receives the phrase.

#### Renewing both delegations of the same device {#provider-recovery-device-renewal}

At two thirds of either credential lifetime, show the operator the
expiry and scope that needs renewal. A P059 binding, the pair of
provider delegations and a Vault passport have distinct validity.
Routine provider renewal keeps the two enrolled device keys and
requires both ceremonial owners to approve their exact existing
generation and the accepted Vault head. The
[S008 renewal](../60-solutions/008-agora/008-agora.md#recovery-device-renewal)
commits the next generation for both delegates. The operation also
works for an expired pair after fresh owner observation when the
publication journal has settled. It uses the original intent to
recover an unknown result and an independent current observation
before adopting the new credentials locally.

The stopped operator uses `provider-device review-renewal` with
`--data-dir`, `--participant` and `--mnemonic-stdin`. The report shows
the exact same-device keys, signed authority generation, prior interval,
and approved head candidate, including null for an empty line. It
also reports the renewal threshold and the provider's observed time.
The `provider-device renew-delegation` command takes the same local
arguments and a private `--request FILE`. The closed
`p059-provider-renewal.local.v1` request copies `provider/key/id`,
`line/id`, `authority/generation`, both device KeyIds,
`previous/valid-from`, `previous/valid-until` and `head` from the review.
The operator supplies `operation/id`, `valid/from`, `valid/until`,
`vault/operations` and the exclusive `intent/not-after`. The Vault
operations are an explicit set, listed in `put`, `list`, `get`, `delete`
order. A review of an admission-only generation can show
`"vault/operations": null`. The operator must choose the scope for a
fresh renewal. Copying that null into the request fails with
`p059-provider-device-renewal-shape`. An explicit empty array grants
only the line-writer lane. The command displays
the exact provider, opaque line, device KeyIds and Vault operations before
signing. The operator must independently recognize the reviewed head as
the base to keep.

A local publication with a pending CAS requires reconciliation before
staging a renewal. A confirmed local publication must agree with the
reviewed head. The daemon persists the exact signed intent, withholds
the prior live participant basis and sets a sealed pending commitment
before sending. On an unknown result retry with the same approval.
The pending commitment keeps device use unavailable while the result
is unresolved, including across restart. A changed approval can replace
an unconfirmed intent after provider-proven expiry, while the same
generation, pair and exact head are still current. The local daemon
keeps the previous grant until it has the authenticated receipt and
observes the exact currently registered replacement. It can reconcile
that generation even when its new validity interval already ended.
Ordinary loads enforce the expiration. This leaves the registered
generation available for another owner-approved renewal. The publication
journal can then read a confirmed old receipt as a historical predecessor.
It refuses to send any pending CAS from an earlier generation.

For an unknown delegated append, use `resume` to obtain the original
receipt while the delegation is valid. An early observation leaves it
pending even if the head still names the predecessor. The CAS might
still commit. At the exclusive deadline the writer loses retry authority.

Only stopped same-device renewal may settle the pending CAS by observation.
Match the pinned provider, line, registered pair, generation and previous
interval. Challenge the provider as the line owner. Require the exact
approved head and signed provider time `observed_at >= valid_until`.
The provider commits its clock floor before replying. This rules out a
later commit under that grant even across restart. Neither the local
clock nor a writer observation satisfies this rule.

| Signed head at or after expiry | Journal and operator outcome |
|---|---|
| Exact acceptance of the possibly sent CAS before expiry | Keep the intent and separate owner proof. On reopen, `resume` reports `settled` with `confirmation: owner-head-attestation`. |
| Exact predecessor, including the empty line | Preserve any earlier acceptance. Record terminal no effect with the signed proof. `resume` reports `no-effect` with `p059-provider-publication-expired-unaccepted`. Never resend that CAS. |
| Any other head | Keep the unresolved intent. Return `p059-provider-device-renewal-head-conflict` and use cut and succession. |

Keep the owner query and answer in the authenticated journal. Verify
the two signatures, nonce, scope, generation, time and decision again
when reading the proof. A prior refusal before effect keeps its own
reason. Observation never creates a provider receipt, satisfies a
receipt-only revocation review or grants live authority. Renewal still
requires the provider to compare its current head with the approved
head when committing. See the [P104-004 checks](104-post-quantum-cryptographic-migration.md#p104-expired-publication).

Same-device renewal stages private nym and routing activation only for
entries anchored to the exact approved predecessor. The stage closes
the old local windows before the owner act. The verified renewal
receipt and fresh delegate-pair observation become durable before the
replacement credential is available. The stage binds the exact owner
approval and the next generation. A cut or local retirement clears it.

The first accepted direct successor in the renewed generation must
carry the identical private entry scope, birth anchor and signed
binding revision. Its receipt can carry the lease forward with an
empty window. A fresh observation and the current local signed history
are required to admit live use with the same key index. If the first
CAS reply is lost, the fresh head can verify the exact staged
publication. Missing proof or a conflicting replacement head withholds
the affected scope. R6 remains available.

The [fresh isolated Agora readback](104-post-quantum-cryptographic-migration.md#p104-private-hosted-readback)
exercised this sequence through the ordinary stopped operator CLI,
two daemon publications and an independent provider restart. Direct
live KEM use of the private leases remains a separate claim.

#### Carrying a recording writer catalog across renewal {#provider-recording-writer-renewal}

After `renew-delegation`, run the stopped `provider-device
stage-recording-writer-renewal` with the same private request and mnemonic.
The command checks the exact retained renewal and signed receipt, the installed
device pair, and a fresh observation of the renewed authority. The catalog
commitment in the exact approved predecessor must agree with the catalog at
the current head and the sealed local catalog. A local change without a
confirmed publication, a changed provider catalog or missing prior adoption
withholds transfer. An absent catalog has no writer authority to transfer.

The local operation retains the binding floor, grants, restrictions and
addressing keys. It binds the existing usable recipient slot to the new
delegation generation and records the exact publication anchor. Replay leaves
that anchor in place. If no owner key is currently usable, the catalog is
retained and new writes remain blocked by its binding policy. A lost history
or a replacement device still follows repair and succession. Carrying the
catalog neither issues a key binding nor changes a recipient's validity.

The ordinary writer needs the matching catalog at the current, authenticated
provider head accepted in the renewed generation. Continue from the exact
prior CAS and publish the catalog in that generation. If ordinary publication
already confirmed the identical catalog in that generation, it supplies the
same proof. Old-generation publication and local staging alone withhold new
writes. Pending preparations retain their exact bytes and addresses. After a
confirmed PUT the retry path reconciles it by exact readback.

#### Renewing the participant binding {#provider-participant-binding-renewal}

Provider-side renewal and the same-key participant binding use separate
signatures and separate confirmations. Run the stopped CLI
`provider-device review-participant-renewal` with `--data-dir`,
`--participant` and `--mnemonic-stdin`. It reads the authenticated current
provider snapshot under the locally installed device pair. It reports the
exact previous binding, key index, accepted head and the rounded
two-thirds renewal threshold. The same-key renewal can also follow
binding expiry, when the effective signed chain remains complete and the
key is eligible.

`provider-device stage-participant-renewal` uses the same arguments and a
private `--request FILE`. The closed `p059-participant-renewal.local.v1`
request copies `provider/key/id`, `line/id`, `authority/generation`, `head`,
`binding/sha256` and `key/index` from the review. The operator adds the new
RFC 3339 `not-before` and `not-after`. The new binding takes the next
binding generation and retains the KEM key and index. Local history must
agree with the exact predecessor or include the identical staged revision.
Routine renewal requires locally authenticated first issuance of that
predecessor or earlier confirmed activation of the same revision. A fresh
profile importing signed facts cannot recreate either. A profile whose
initial issuance predates the local proof must use the succession ceremony
when it lacks confirmed activation. The authenticated local origin is
recorded with the first binding in one journal transaction.
The stopped profile seals the chosen head and revision and fences live use
before inserting the signed fact. Identical staging after restart is
idempotent. Local revocation, conflict, unavailable history or a changed
pending approval prevents staging.

Publish the staged revision through the ordinary provider publication as
the direct successor to the approved head. Open the stopped profile again
and run `provider-device confirm-participant-renewal` with the unchanged
request. It independently checks both snapshots and matches the current
accepted CAS and exact revision to the local publication and sealed
approval. It rechecks the installed delegate pair and fresh provider
observation, followed by the effective local journal. The short live use
window is bounded by the observation deadline and delegation expiry.
Staging, a publication receipt alone and a provider-side delegation renewal
leave participant authority withheld. R6 still opens retained ciphertext
under its own operator authorization.

#### Operator expiry status {#provider-credential-expiry}

`GET /v1/operator/identity/p059/credential-expiry` reports the latest
locally verified participant binding, the installed provider device
delegation, and the recording owner's signed binding in the local
catalog. The response follows
[`p059-credential-expiry.local.v1`](../../schemas/p059-credential-expiry.local.v1.schema.json).
On writer startup the daemon checks an existing role journal and narrows
eligible legacy read permissions before scanning expiry. Stopped reads
leave the file untouched. An unavailable participant binding can report
a journal safety or history capacity reason. An unavailable interval
cannot establish that renewal is unnecessary.

Its intervals include the renewal threshold at two-thirds
of the validity period, rounded up to the credential's clock precision.
For the participant, `renewal/pending: true` reports a sealed renewal
intent awaiting local confirmation. It can accompany the earlier
interval if staging stopped before the journal append, or the new
interval after that append. Even a `valid` interval and a successful
publication can coexist with this flag. Installation of the exact signed
revision on the same provider line clears the flag. Later expiry or
fencing of that activation does not reopen the ceremony. Revocation
and conflict keep their own status while an intent is outstanding.
Neither the interval nor the absence of the flag grants live use.
The view requires operator access and reads existing protected custody.
The provider can be offline and the profile can lack a stored mnemonic.
Provider receipts, passphrases, keys and private subject identifiers
are outside this local response.

With the scheduler enabled, the daemon checks those three intervals
once a minute and keeps the scan schedule across restarts. It logs
the transition into the renewal window or expiry and, when host
notifications are enabled,
publishes a durable operator notice linked to the status view. Repeating
the same observation after a restart reuses the notice. Short scoped
Vault passports are issued on demand.
Their interval is checked at issue and use, where a due or expired
passport can produce a diagnostic. An idle device has no passport
timer. These observations confer no authority.

#### Cutting the previous device {#provider-recovery-device-cut}

Run `provider-device observe --data-dir PROFILE --participant ID
--mnemonic-stdin` against the previously adopted provider pin. The
stopped-profile owner receives a fresh generation and exact registered
writer and Vault delegate, with their validity interval. The scope
may have an expired registered pair. Cutting that pair is an owner
operation and does not depend on the device's validity.

Use `provider-device cut --data-dir PROFILE --participant ID --request
FILE --mnemonic-stdin` with an owner-private
`p059-provider-device-cut.local.v1` request. It names
`provider/key/id`, the previous `authority/generation`,
`device/writer/key/id`, `device/vault/key/id`, a new
`operation/id` (32 bytes in multibase base64url), and
`intent/not-after` in epoch seconds. The deadline must be within
the owner-control window. Fresh observation must match the approved
generation and both keys before signing the prepare phase. A
[S008 cut challenge](../60-solutions/008-agora/008-agora.md#recovery-device-cut)
binds the admitted line and Vault owners.

The Node stages the exact signed application in its private,
generation-scoped journal before sending. A lost or unverifiable
reply leaves the result uncertain. Repeating the same approval
replays the exact bytes, including after the challenge deadline.
The provider can acknowledge a committed act after expiry. An
uncommitted application remains subject to provider expiry.

Replacing a pending approval requires a different operation ID and
a fresh signed provider observation at or beyond the old deadline.
The same earlier generation and both earlier keys must still be
registered. A confirmed journal record remains historical. Use
`observe` for proof of current authority before reviewing the
recovery base. Vault capability enforcement uses the shared
revocation state described by S008 and remains a distinct
integration gate.

#### Reviewing the recovery base after a cut {#provider-recovery-base-review}

The stopped-profile owner runs
`provider-device review --data-dir PROFILE --participant ID --request FILE
--mnemonic-stdin` after the provider has cut both old delegates. The
owner-private request uses `p059-provider-base-review.local.v1` and
names `provider/key/id`, the expected cut `authority/generation`, and
a `selection` object. The event is `loss`, `theft-with-protection`,
or `theft-or-unknown`. Both theft classes require `accepted/before`,
an exclusive cutoff in provider epoch seconds. Any class can name
an `exact` version with its ciphertext digest. Selecting that exact
entry still applies the cutoff. Without an exact selection, the
reader considers predecessors until it opens an eligible base.

The provider cut does not revoke the node signer. Either theft class can
include the private `mailbox/incident` input described in
[S023](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-incident-handoff).
The review prepares separate warnings and issuer requests for the named
correspondents. Without targets, the review reports `targets-required`.
A plain loss review refuses this input. The advisory lies outside
`review/sha256`. It grants no repair authority, changes no historical
facts and cannot confirm the receipt of a warning or a revocation.
The [private export](node:daemon/README.md#theft-review-and-isolated-mailbox-handoff)
checks that all pairs name the same federation and affected recipient,
each correspondent occurs once and each request matches its warning.
Only the chosen item leaves the local review. S023 owns comparison with
the correspondent's committed history.

The [hosted unreadable-head readback](104-post-quantum-cryptographic-migration.md#p104-unreadable-head-and-issued-passport)
exercised the same fallback with and without a cutoff. It installed
the older contents through one repair CAS against the current head.
The new device enrollment left the unproven participant successor
withheld.
The [physical head-blob-loss readback](104-post-quantum-cryptographic-migration.md#p104-accepted-head-payload-loss)
repeats the review against a missing provider blob. It retains the
signed acceptance and later restrictions, opens the older base locally,
and withholds successor and writer authority.

For `theft-with-protection`, the owner may include a closed
`participant/protection` object in `selection`. It names
`participant/id`, `provider/key/id`, the cut `authority/generation`,
the same `accepted/before` cutoff, and a short operator `reason`.
The `root`, `binding-signer` and `older-copies` members each name an
owner-private local `file` and the expected `sha256` of its exact bytes,
encoded as `sha256:` followed by unpadded base64url.
These are the owner's reviewed evidence about the root, the composite
binding signer and its reconstruction material, and earlier copies.
The operator establishes the protection facts for the incident. The
ceremony checks the scope and the bytes of each private regular file, up
to 64 KiB each. It reports the reason, case and evidence digests under
`participant/protection`. Keep that private report with the owner's
evidence. The approval digest and exact repair operation commit to it.

Without this object, the theft review and historical repair remain
available. Participant successor issuance and the positive recording
writer floor require either declared loss or a protected-theft decision
checked for this exact incident. Changed evidence or a changed reason
requires a new review and approval before staging. A staged exact repair
can still replay its bytes after a lost response.

The ceremony checks the pin and the fresh absence of both old grants.
It follows the signed catalog from the provider's exact current head.
During the cut with an unused repair reserve, the accepted head remains
an authenticated fact even if its ciphertext is missing or damaged.
The owner reviews that gap against the exact head version and digest;
the provider must not substitute a readable predecessor as the head.
It compares continuity across page boundaries and matches each
fetched snapshot to its catalog acceptance before authenticating the
capsule and inner Vault. A version without readable, authenticated
content appears as a gap. A missing or invalid provider proof aborts
the scan. The review
scans up to 128 entries and 64 MiB of retained snapshots, and stops
starting new fetches after two minutes. Reaching a bound before
selection yields a review-limit result without a selected base.

An optional `snapshot/copies` array supplies up to 16 independently
retained encrypted capsules. An item contains the exact `head` and a
local absolute `file` path to an owner-private regular file. Each
declared version must lie in the reviewed prefix, with one copy per
version. When the provider no longer holds the bytes, a fresh signed
snapshot reply still has to match the catalog acceptance. The copy
must match its length and ciphertext digest and open in the same
provider line before its Vault facts are considered. File paths and
ciphertext are absent from the review report. A successfully opened
copy contributes `content/source: retained-copy` to the corresponding
version. An invalid copy aborts the attempt. A version for which no
authentic bytes can be supplied remains a gap.

The local report separates the provider head and the selected base.
Across readable newer versions on the authenticated provider line it
retains every validated `Retired` subject, including a subject absent from
the base. Each ordinary Vault revision has its own inner snapshot ID.
The authenticated provider line supplies the common scope for the fold.
The report shows missing subjects relative to the newest readable
version, later additions awaiting approval and gaps for unavailable or
unreadable versions. It contains
private subject IDs and excludes seed or agreement proof material. Archive
restrictions and signed revocations have separate verification.
Review performs no write, disclosure grant, or activation.

##### Additional signed revocations {#provider-recovery-revocations}

After selecting a readable base, the stopped owner checks the local
agreement journal and may supply `agreement/revocations` in both requests.
This private object accepts only the following fields.

- `files` is an optional array of up to 32 objects. Each contains `scope`
  and an absolute `file` path to one owner-private regular file, up to
  16 KiB, holding the exact signed `key-agreement-revocation.v1`. The scope
  is `participant` or the private ID of an anchored nym or routing entry
  in the repaired Vault. A correspondent may supply the signed fact
  through a controlled exchange.
- `archive` optionally names an absolute cut `directory` and the approved
  `manifest/sha256` (64 lowercase hexadecimal digits). Verify the complete
  cut and operator identity before reading the dedicated historical role
  journal. Recheck member ownership, size and digest when extracting the
  database and persistent sidecars to private scratch (64 MiB combined).
  Rebuild SQLite shared memory there. Keep the original cut unchanged.

The expected signer and purpose come from the recovered participant or
the independently checked entry anchor. Verify every supplied record.
Reject unavailable declared evidence, wrong scopes, invalid signatures,
bindings submitted as revocations and unreadable journals. Preserve every
distinct verified revocation by signed content, including its effective
time. These inputs confer no authority and cannot fill provider coverage
gaps. Positive journal bindings, local holds and receipt status stay out
of this projection. An operator can still use R6 independently.

The private review commits to the counts, exact scoped file set and
verified restrictions, and to the archive manifest digest when supplied.
Paths and proofs stay out of the report. Repeat the inputs for the first
repair attempt. A changed commitment requires a fresh approval. A staged
CAS retries its original bytes. Restrictions learned after staging need
separate publication. A CAS receipt establishes no correspondent delivery.
The [hosted participant retake](104-post-quantum-cryptographic-migration.md#p104-hosted-repair-inputs)
verified both signed records after enrollment, with the original cut
unchanged and live participant activation withheld.

#### Approving and applying a repair {#provider-recovery-owner-repair}

Use the exact `review/sha256` printed by the review. The digest covers
the canonical JCS report fields before adding the digest itself.
The stopped-profile owner uses
`provider-device repair --data-dir PROFILE --participant ID --request FILE
--mnemonic-stdin` with the owner-private
`p059-provider-owner-repair.local.v1` request. It carries
`provider/key/id`, `authority/generation`, the previous `selection`,
`head` and `base` as exact version and digest pairs, and `review/sha256`.
Supply the same optional `snapshot/copies` when the review used retained
bytes. The repair rereads and verifies the copies before staging a new
CAS. A started repair retries its staged bytes from the journal.
A new repair requires a fresh cut view, the same provider head and
selected base, and the same reviewed facts and gaps. A change requires
a fresh review and explicit approval.

If the CLI stops without a receipt, retry the same approved operation
promptly. In the current repair generation, the ceremony can renew the
signed interval for the pending bytes. The provider can return the
original acceptance after the first interval expires. Check how much
time remains to recover a hidden recording by consulting
its [separate deadline](../60-solutions/008-agora/008-agora.md#recording-owner-retention)
and restore or extend it while the marker is still recoverable.

After the cut, use the [owner history and marker pages](../60-solutions/008-agora/008-agora.md#recording-owner-history)
for each affected recording partition. Compare PUT times and writing
devices with the incident window, including versions absent from the
chosen base. Compare deleting devices and recovery deadlines separately.
Restoring a recording requires its own signed owner decision. The
selection of a recovery base gives no such approval.

The approved base supplies content. Any verified later `Retired` on
the same authenticated provider line narrows that content. A later-only
retired subject is retained for historical custody. Later active additions
require a separate decision. The owner rewraps the base's optional case
projection for a fresh capsule key with the existing case scope and
unchanged inner bytes and horizons. The repaired inner Vault gets a new
snapshot ID and names the selected inner base in `supersedes`. The CAS
predecessor is the current provider head, whose storage version has its
own sequence.

The [combined protected-theft readback](104-post-quantum-cryptographic-migration.md#p104-combined-protected-theft)
exercised this split through the ordinary stopped CLI. Version two
supplied the repair contents and head six remained its CAS
predecessor. The cut was durable before repair and activation required
the enrolled replacement device. The
[later Vault restrictions readback](104-post-quantum-cryptographic-migration.md#p104-later-vault-restrictions-readback)
verified both retirements and the exact installed contents through
the ordinary X-Wing bundle export. Later active additions still
required owner approval.

A provider capsule that carries participant agreement history uses
`p059-provider-vault-payload.local.v2`. The reader retains support for v1
capsules with Vault contents and recording anchors. The private v2
projection contains an expected signing KeyId and up to 128 bounded
signed records for `participant/dh`. Each record retains its exact bytes.
Ordinary publication verifies the local journal and exports these facts
through the staged participant custody, without opening the mnemonic.
The provider sees the encrypted capsule and its outer acceptance.

When repairing the line, the ceremony derives the expected composite
signer independently from the participant's mnemonic. It checks each
binding and revocation in the selected base and newer readable versions.
Signed bodies deduplicate across randomized proof encodings. A valid
restriction survives an invalid sibling record. The selected base still
supplies the Vault contents and recording index. The review lists the
number of candidate records, while proof verification determines which
facts enter the repaired capsule.

A provider capsule that carries the nym and routing history projection
uses `p059-provider-vault-payload.local.v7`. The encrypted
`vault/agreement-histories` map uses the private Vault subject reference
of each anchored entry. Each value carries the format
`p059-vault-entry-agreement-history.local.v1`, the entry signing KeyId,
and up to 128 bounded exact signed bindings and revocations. The
original binding stays in its existing Vault anchor. An empty map
carries no additional facts. The reader also opens v1 through v6.

Ordinary publication verifies the local journals against the inspected
Vault entries. In repair, the selected Vault determines which entries
can contribute history, including later `Retired` entries restored
for historical custody. The recovered seed and original anchor set the
expected signer and scope. Repair retains a valid restriction even if
another readable version omits its entry or contains a damaged record.
Installation verifies and records the carried facts. It withholds the
live basis for every anchored entry before making the Vault current.
Later issuance still needs proof of a complete prefix and a fresh
basis. The carried facts establish local history.

##### Reviewing private entry successors {#provider-private-entry-successors}

Add `vault/successor-review` to the stopped `provider-device review`
request to review named private Vault subject references. Each map value
is an empty object for declared loss. After protected theft it carries a
`protection` object with the incident and three evidence files used for
participant protection. For this use, the `root` file addresses the
entry seed. The protection also carries `vault/entry` with
`subject/ref` and `anchor/sha256`, the digest of that entry's original
signed binding body. The operator reviews its seed, binding signer and
recoverable copies. The review report commits to the scoped evidence
digests and excludes paths.

For requested entries the stopped Node follows the authenticated
provider catalog from the current head to the start of the line, within
the review's version, byte and time bounds. Each entry must appear
continuously from its first publication, with the original anchor and the
private history projection on that interval. Keep the separately supplied
snapshot copies to authenticate unavailable versions. A missing ancestor,
missing projection, competing signed revision, changed anchor, retirement
or failed protection keeps the entry ineligible. Historical recovery
can use the selected base. The report names each eligible predecessor and
its current binding generation, key index, signed-body digest and first
acceptance. It also checks separately retained local facts before approving
the provider predecessor.

Copy `vault/successor-review` into the repair request and submit
`vault/successors` with the exact selected entries. Each value carries
`predecessor/sha256`, `predecessor/key/index`, `not-before` and
`not-after`. The request files for review and repair are limited to
64 KiB. The repair rechecks the exact report before signing, verifies
each scoped predecessor and deterministically derives the next indexed
X-Wing key. The repair operation id binds the requested scopes and
intervals. A successful repair carries the signed records and
`vault/agreement-successors` inside
`p059-provider-vault-payload.local.v8`. A retry uses the original
sealed CAS bytes. Installation verifies each recorded index and exact
signed revision in the corresponding journal history. Restored entries
keep their original anchors and require separate authorization for use on
the live path.

The private signer port's operator-file R6 path can open historical
envelopes for an indexed nym or routing key after installation. It
verifies the local Vault entry and its unchanged anchor, the requested
subject and signed binding, and the presence of that exact binding body
in the authenticated entry journal. It rederives only within the
historical format's index bound and uses a key whose descriptor CID
matches the binding. An absent or unreadable journal withholds an
indexed key. The first key can still be recovered from its original
anchor. Expiry or a local revocation
changes the historical status where applicable and leaves the retained
secret available to the authorized operator. An indexed key opened in
this way conveys no live basis. The output remains available only through
the owner-local recovery channel.

Use the stopped `provider-device activate-private-agreement` command
after installing the repaired Vault and the replacement device pair.
Supply `--request FILE --credentials-stdin`. The closed
`p059-provider-private-activation.local.v1` request carries the exact
`vault/subject/ref` and the approved `successor` request. The credential
input supplies the mnemonic and local Vault passphrase on separate lines.

The ceremony checks the pinned provider's accepted v8 repair and the
fresh observations of its head and replacement delegates. The installed
Vault must name the same private snapshot and the selected entry must
have the original anchor. The private role journal must contain the same
effective signed revision. The device-local record stores the checked
scope, revision, index, provider head and finite authority window under
the custody fence. The selected key derives from the existing Vault
entry. The authority record contains no copy of that seed and shares
the device-local exclusion from profile archives.

Live receipt and write selection check the authenticated journal and the
window. Ordinary publication collects the current signed revision and
its exact supplemental history from the same journal read for each
active private entry. The sealed device-local publication provenance
binds the private scope, original anchor and signed revision to the
exact CAS. Its scope commitments stay in the local journal.

The exact accepted direct successor advances the head for each matching
lease and preserves its deadline. Renewal requires a fresh observation
from the current delegate and an effective local signed revision. If a
reply was lost, that observation can also confirm the exact staged CAS
and its scope commitments. A different acknowledged head without the
binding evidence fences the affected lease. A local device cut fences
its windows before the owner act. Retirement fences the entry and
records signed restrictions for its original and locally activated
keys before Vault publication. An earlier effective revocation
continues to withhold live use. The operator can still open retained
local files under R6.

The issuance path handles declared device loss and an admitted
protected-theft decision. An eligible review prints
`participant/successor-predecessor` with `key/id`, `key/index`,
`generation` and the SHA-256 digest of the canonical signed body. The
review digest covers this selector. A complete, contiguous, effective
participant history in the reviewed snapshots supplies the predecessor.
The ceremony verifies each distinct key against its indexed derivation.
Renewal of the same key preserves its index. An expired or revoked key
can still establish the predecessor of a distinct key. The ceremony folds
locally retained restrictions without displacing the provider-derived
predecessor. Gaps, pending statements or conflicting generations prevent
issuance. Historical content repair can still preserve valid facts.

To approve issuance, add the closed `participant/successor` object to the
repair request with `predecessor/sha256`, `predecessor/key/index`,
`not-before` and `not-after`. The two predecessor fields must match
the reviewed evidence. The owner derives the next index, checks that
the new key has no prior binding or revocation and signs a distinct
`participant/dh` binding. The declared interval must cover staging
and fit the existing 365-day limit. Its binding generation advances separately.
The exact approval, including the interval, commits to a single CAS operation.

A repair carrying this candidate uses
`p059-provider-vault-payload.local.v3`. It includes the v2 history and
`participant/agreement-successor` with `key/index` and exact body
revisions for `binding` and `predecessor`. Readers continue to
support v1 and v2. Installation imports the authenticated history and
keeps the handle recovery-only. Live activation requires the candidate to
be verified against the accepted bytes and independently checked against
fresh provider authority. Protected-theft issuance uses the checked
local decision. Declared theft without admitted protection retains the
historical repair path. See [base review](#provider-recovery-base-review).

The command stages the exact signed control and encrypted capsule in
the device-local publication journal before sending. A repair slot is
scoped to the cut generation and the admitted line owner. If the
response is lost, repeating the approved request replays those exact
bytes. A different approval cannot replace a pending intent. Retry the
pending write before granting a successor generation. A write with
a missing receipt still depends on the provider's owner-repair
admission for the cut.

After authenticating and durably recording the exact receipt, the
stopped-profile repair opens the accepted capsule and merges its
[historical recording catalog](../60-solutions/008-agora/008-agora.md#recoverable-owner-recordings)
into local custody. The accepted capsule carries the catalog of the
approved content base. Replaying a receipt preserves accepted facts
and refuses conflicting anchors. When the local merge fails after
receipt persistence, repeat the same approved command to finish
locally from the journal. `repair-confirmed` reports the number of
catalog facts in the accepted capsule as `recordings/history-count`.

The installed recording catalog conveys historical facts. The
[local recording reader](../60-solutions/008-agora/008-agora.md#operator-recording-recovery)
uses that catalog and the newly authorized device. The owner can also
select the exact verified local repair to obtain a retained nym seed.

#### Installing the repaired local Vault {#installing-the-repaired-local-vault}

While the provider line remains cut, run `provider-device
install-repaired-vault --data-dir PROFILE --participant ID --request FILE
--credentials-stdin` on the stopped, prepared replacement. The
owner-private request uses `p059-provider-vault-install.local.v1` and
names `provider/key/id`, `authority/generation` and `head` from the exact
repair response. The `head` contains `version` and `ciphertext/sha256`.
Standard input supplies the mnemonic on the first line and the local
operational Vault passphrase in the remainder. Each is bounded to 4096
bytes. The credentials stay in the local ceremony process.

The ceremony matches the adopted local recovery recipient, verifies the
retained signed repair and receipt, then requires a fresh signed head
with the same complete acceptance in the cut generation. It opens the
exact capsule and rewraps the selected revision for the local operational
root. It imports the repaired participant observations with no current
basis before publishing the local Vault. This retains known revocations
and conflicts alongside existing local evidence. A different published
local Vault is a conflict.

The case owner imports the optional projection from the
[approved repair base](#provider-recovery-owner-repair) separately.
The operational Vault contains no recovery projection. Check
`case-keys/result` alongside `vault-installed`. Under the `account`
policy a first import reports `imported` for a new, usable case key.
An exact retry can report `already-present`. If the replacement has
since erased the key, the result is `erased-locally` and the local
erasure still governs its use. Older capsules may still contain the
secret. See the [repair and retry checks](104-post-quantum-cryptographic-migration.md#p104-case-key-repair)
and the [separate provider and bundle imports](104-post-quantum-cryptographic-migration.md#p104-hosted-case-recovery).
In those runs each clean profile reported the expected digest and
`imported`. The harness checked the active public key and included
the opted-in case in a new export after restart.

The immutable sealed revision reaches local storage before the `latest`
projection. When publication stops between those writes, repeating the
request resumes from the authenticated sealed revision. The response is
`vault-installed` with the exact repaired head and local Vault version.

Complete this installation before granting replacement device authority
with `succeed`. Installation supplies recovered Vault contents. Live
binding activation and signed revocation ingress have separate authority.

#### Installing a prepared replacement device

Device succession keeps the provider CID fixed.
For a prepared replacement, the stopped-profile owner runs
`provider-device succeed --data-dir PROFILE --participant ID --request FILE
--mnemonic-stdin`. The owner-private request uses
`p059-provider-succession.local.v1` and carries `provider/key/id`,
`authority/generation`, `operation/id`, `head` (the repaired
`version` and `ciphertext/sha256`, or null), `valid/from`,
`valid/until`, `vault/operations` and `intent/not-after`. Times are epoch
seconds. `operation/id` is a fresh multibase base64url encoding of 32 bytes.
The same ordered Vault operation set as in renewal is mandatory. The
ceremony displays the scope before signing the successor intent. A retained
approval file without the scope can reconcile an existing proof and receipt
from an admission-only generation. A fresh act requires the explicit set.
The stopped profile supplies the two public descriptors from its prepared
device keys. Both owner proofs bind their role-specific KeyIds. The
provider verifies the canonical blocks at those CIDs and installs both
with the successor authority. The provider operator still approves the
repaired head and prepares its capacity reserve.

The ceremony checks a fresh authority observation at the adopted pin.
While cut, it compares the signed head to the operator's exact request
and runs the
[dual-owner installation](../60-solutions/008-agora/008-agora.md#recovery-device-successor).
To save the local grant, the device verifies the exact signed acceptance
and then observes the prepared pair, expected successor generation and
exact validity and Vault operation set in a fresh provider response. After
a lost response, the same request recovers the committed challenge and
acceptance. A different
operation ID or head cannot reconcile that effect, even when the pair and
validity match. The recovered receipt records a historical effect. Current
provider-confirmed device rights still depend on the fresh observation.
#### Activating the confirmed participant agreement locally

After installing the repaired local Vault and succeeding the device,
use `provider-device activate-participant-agreement --data-dir PROFILE
--participant ID --request FILE --mnemonic-stdin`. The request is the
same private `p059-provider-succession.local.v1` file used for `succeed`.
Its head must identify the accepted owner repair carrying the v3
participant successor. The stopped ceremony reopens the exact repair
and its retained signed receipt. It authenticates the binding body,
the predecessor and both indexed recipient keys.

Activation reconciles the already installed device's exact success
receipt and verifies fresh nonce-bound head and delegation observations
at the adopted pin. The head and the locally installed delegate pair,
generation and validity must match. The local authenticated role history
must still select the same effective, unrevoked binding and exclude a
competing statement. Missing local history or a changed binding prevents
activation. The ceremony stores the exact signed-body revision with the
stopped profile's local key slots and stages all indexed predecessors
within the custody bound for R6.

The initial local freshness window ends at the earlier of delegate
expiry and 60 seconds from the oldest checked observation. Each local
live decision uses the protected history's time floor and exact current
body. A verified changed head or delegation durably fences the recorded
authority. An owner cut naming the locally installed pair fences it
before attempting the provider effect. A remote cut unknown to this
profile can leave a residual window until the observation expires.
Historical local reads keep their separate authorization.

The local v3 custody also pins the accepted head and the delegated
line scope. When an authorized participant selection or live receive
finds an expired window, the daemon can renew it without the mnemonic.
The installed line writer signs a fresh nonce-bound query. The pinned
provider must report the same exact head at that delegate generation,
and the protected journal must still select the same signed binding.
The new window uses a strictly newer observation and the existing
60-second and delegation bounds. A transport refusal supplies no
authority. The query holds no role lock. Before live use, the signer
reopens the protected authority under the same lock as durable fences,
so a loaded role cannot bypass a recorded change. A local wall clock
below the recorded journal floor suspends the live window until the
clock catches up or the operator resolves the clock state.

Advancing to a later publication requires device-local provenance
for the exact effective binding carried in that capsule. The publisher
derives the revision from the same authenticated journal read that
exports the signed facts. It seals that revision against the participant
and the SHA-256 of the exact signed CAS. The delegated publication
journal stages this seal alongside the control and ciphertext before
the first send. The provider receives its existing CAS and ciphertext.
The versioned local frame retains support for older journals.

The receipt or a fresh head observation must confirm the staged CAS
exactly. The signer advances across its current exact predecessor in
the same line and delegation and for the same signed binding. The
receipt alone leaves the live window unchanged. A fresh observation
can renew it under the usual time and journal checks even after loss
of the CAS response. The original intent remains available for exact
receipt reconciliation. Before replacing a confirmed intent, the
publisher reconciles its local anchor to preserve consecutive
publications across interruptions. An attested changed head without
matching provenance fences the existing authority. The publisher also
fences immediately when it acknowledges a changed head without a seal
for the current binding. A busy or unreadable local journal withholds
renewal until the comparison is available.

The v1 and v2 readers continue to work with their original rules, and
v2 requires a fresh stopped activation to gain the v3 anchor. Agora
Vault recipient authority is independently scoped to the
`agora-vault` bindings and the current owner policy.

#### Publishing from the ordinary daemon

The ordinary daemon exposes `POST
/v1/operator/identity/p059/provider-publication` through authenticated
loopback. The current local operator binding must match the Vault
participant. The
[closed request](../../schemas/p059-provider-publication-request.local.v1.schema.json)
selects `publish` with the last confirmed operation or `resume`.
**Local response revision, 2026-12-17.** The previous local mapping
(Orbidocs `368ca2db`, Node `88114570d`) grouped expiry without effect
with a provider refusal. Preserve HTTP 503 and the reason while
distinguishing these outcomes in the status field. Clients branch on
`status` even for HTTP 503. The terminal `no-effect` result forbids replay
of that CAS. Reserve HTTP 409 for this outcome in the next route version.
An invalid result at Schema Gate returns `outcome-unknown` with `resume`.
Schema Gate counts egress refusals by contract in the process health map
`metrics.schema_egress_refusals`. The P059 event reports the closed
variant and failed keyword without the instance path or response data.
The [closed response](../../schemas/p059-provider-publication-response.local.v1.schema.json)
distinguishes a receipt, owner settlement, refusal and expiry without
effect. General request and host errors keep their identity API shape.

**Local response revision, 2026-12-18.** On both `publish` and `resume`,
the local device check returns HTTP 422 with `status: unavailable` for
the following reasons. Earlier clients saw a generic identity error.
An unresolved renewal takes precedence over the old grant's interval.

| Reason | Operator action |
|---|---|
| `p059-provider-device-delegation-not-yet-valid` | Check the local clock and wait for the inclusive start. |
| `p059-provider-device-delegation-expired` | At or past the exclusive deadline, stop the daemon and use `provider-device review-renewal` before `renew-delegation`. |
| `p059-provider-device-renewal-pending` | Reconcile the existing [renewal](#provider-recovery-device-renewal) with the same approval. |

This check precedes dispatch. It leaves the publication journal intact.
A prior write may have reached the provider. Only the signed evidence
specified above can settle it. Local restrictions, private export and R6
retain their own rules while publication waits.

Publication requires the local operational Vault unlock. It reuses
the case-key projection policy of the local bundle and seals the
current cumulative Vault under the enrolled public recovery recipient.
The private `p059-provider-vault-payload.local.v1` object carries
`schema`, `participant_id`, `seed_contract`, `exported_at` and
`vault`. It can also carry `recordings/history`, the encrypted
[historical recording catalog](../60-solutions/008-agora/008-agora.md#recoverable-owner-recordings)
for that provider. The catalog can carry the immutable owner anchor,
its accepted successor slots, the checked owner Vault references, and exact
[grantee pointer capsules](../60-solutions/008-agora/008-agora.md#recording-read-pointer)
with their checked Vault references. An absent catalog has no entries.
Older catalogs may carry only first-version owner slots. The
provider-line context authenticates the ciphertext.

The private v4 payload additionally carries the
[recording writer catalog](../60-solutions/008-agora/008-agora.md#recording-writer-catalog)
under `recordings/writers`. The catalog contains the stopped ceremony's
signed Agora binding, revocation and recipient policy facts with indexed
owner key references. The provider has access to the capsule ciphertext.
A reader can recover the exact facts for review. Before the delegated
CAS, the publisher seals the SHA-256 of the JCS catalog beside the
exact signed control. The digest is computed from the same payload
object that is encrypted and uploaded. It stays in the device-local
publication journal. The live recording family obtains a fresh
observation from the enrolled delegate and checks the scope,
generation and exact staged CAS before opening that seal. Older
participant-only seals remain usable for the participant binding.
Local Sealer masters, device keys, role seeds, staged delivery intents,
the device-local binding adoption and local authority windows stay
outside the capsule. The adopted recording binding is independently
scoped to the enrolled generation. A fresh publication can confirm
the catalog after replacement while the binding still requires a
successor adoption.

The private v5 payload carries the writer catalog with the partition
addressing keys in its encrypted portion. Its local publication digest
is SHA-256 over JCS of the public-key and policy facts plus the address
projection. The projection uses `addressing/commitments` and maps each
private partition to its address generation and SHA-256 of the
32-byte address key. The signed CAS still binds the exact ciphertext.
A v4 catalog has no address keys and keeps the original digest profile.

An owner can rotate one partition on the stopped profile under the same
enrolled device. The ceremony matches the requested predecessor
operation against the fresh provider observation and the sealed local
catalog. It retains the newly generated key and its local revision
before preparing any provider publication. The first publication of
the changed catalog compares against that exact predecessor head.
Other partitions and the current binding remain in place. A repair can
advance a partition again when its address generation is already at or
beyond the delegation generation. The line CAS orders publications.

An approved loss repair preserves the keys of the selected confirmed
base unless a later reviewed version shows an address key change in
a base partition. In that case, and for theft or an unknown incident,
repair generates fresh keys before staging the ciphertext. Review
uses address commitments and discards the later keys. An exact repair retry replays those
staged bytes. The private v6 repair payload can include
`recordings/replacement-floor`, the 32-byte digest of the corrected writer
catalog, including its addressing commitments. The floor is eligible
after confirmed loss or a recorded theft-with-protection decision.
For each base writer scope, B authenticates the later roster history
under the same provider, partition, thread and owner. A linked,
effective chain permits the ceremony to append a narrowing revision.
Each retained grant belongs to the base and to every observed later
roster, with the half-open intersection of its intervals. Removed
or reintroduced rights and rights first observed later require an
independent owner decision. The owner sees held positives in
`recordings/writer-review` before approving the exact repair.

The same private report includes `base/vault-subjects`, the distinct
owner partitions of the selected base's verified writer policies.
Use these opaque identifiers to [inspect recordings and recovery
deadlines](../60-solutions/008-agora/008-agora.md#recording-owner-retention)
before repair. A partition introduced only later cannot enter this list.
A missing catalog or failed review leaves discovery incomplete. An owner
may still have an independent reference. The list grants no access and
does not establish the completeness of the provider's holdings.

The partition list participates in `review/sha256`. Repeat the review
before submitting a new repair if an earlier client omitted the list.
Keep the original request for reconciliation of a staged repair.

Verified key revocations survive independently of the roster decision.
A later binding for a grantee requires reconsideration of that grantee
before a new wrap. A changed owner binding, unauthenticated or missing
writer history, equivocation or a pending changed roster withholds
the writer floor. A previous repair with a withheld floor is not
sufficient to establish one. Historical reads remain available.

Installation verifies the exact current repair acceptance while the
line is cut. It retains the eligible floor and addresses in local
excluded custody. Issuance on the stopped replacement profile requires
the phrase and a fresh observation of that exact repaired head under
the succeeding device generation. One distinct derived recipient
key extends the authenticated binding history at the next key index.
The first delegated publication compares against the repaired head.
Only current provider confirmation of the resulting catalog makes the
staged key eligible for live recording. Its observation window and the
owner-authenticated repair time bound the clock used to select the
replacement roster.

If the result is uncertain, the operator uses `resume`, which sends
the staged ciphertext without opening the Vault or using the phrase.
A receipt confirms a historical storage effect. Prospective admission
and recovery of a current successor still have their own contracts.

The same checked recovery recipient may receive a
[private Agora recording pointer](../60-solutions/008-agora/008-agora.md#recording-read-pointer).
The recipient can place the original ciphertext into the recoverable
catalog with the stopped-profile import and an independently checked
operator request. See the [pointer import](../60-solutions/008-agora/008-agora.md#operator-pointer-import).
Its authenticated audience is the recording provider and grantee
access partition. The signed pointer belongs to historical recovery
custody. Current access still comes from the grantee's own valid
provider delegation.

#### Local export and import with a public recipient {#vault-recovery-bundle-v2}

The local recovery-bundle export capability supports the profile
`sealed-local-xwing`. It exports a closed
[`participant-recovery-bundle.v2`](../../schemas/participant-recovery-bundle.v2.schema.json)
after the ordinary local Vault unlock. The default `sealed-local`
and the `sealed-local-seed-aux` profile still use their v1 readers.

Participant creation, phrase import and the existing passphrase
ceremony enroll the public recovery recipient. The daemon derives
the expected legacy participant and checks it before installing the
pin. The node-local Sealer authenticates the installed descriptor and
its CID against the participant scope. Enrollment converges on the
same pin on retry. An authenticated but different pin, a malformed
pin and an unavailable pin cause refusal. The record carries public
material only. A stopped profile archive lists the record as
`historical-vault-recovery-recipient`. Identity restore leaves
that source envelope in the archive. The destination enrolls its
own copy from the phrase during recovery.

Export seals the latest cumulative Vault and optional Sealer master
recovery envelope inside the local-bundle capsule. It uses the random
capsule content key as input to the existing Vault snapshot derivation
and to the independent case-projection derivation. The case owner
retains opt-in, expiry, erasure, reporting and `require` policy.
The protected payload carries the participant and seed contract,
canonical export time, zero or one Vault snapshot, and the optional
Sealer recovery envelope. The clear report is diagnostic. The
artifact reserves 64 KiB from the 16 MiB local API limit for its
import wrapper.

The closed inner `participant-recovery-bundle-payload.local.v2`
has no provider candidate. If the device holds the exact pin bytes,
export uses `participant-recovery-bundle-payload.local.v3` inside the
same v2 capsule. This payload requires a closed `provider-pin` object.
Its `pin/base64url` encodes the exact candidate (at most 32 KiB,
unpadded base64url). Its optional `observed-generation` is the positive
generation of the last locally confirmed device delegation. Omit it
before confirmation. Neither field appears in the clear report. Earlier
readers reject this inner version. Upgrade before replacing a backup.

On the stopped replacement, `provider-device extract-pin` authenticates
the selected capsule with its independently recorded digest and the
phrase, then writes a new private candidate file. The report gives the
export time and observed generation, or null for an unconfirmed device.
These observations cannot establish current authority. Extraction and
ordinary import install no pin, approval, device key or delegation.
[Preparation](#device-enrollment-and-explicit-publication) still requires
independent evidence for the exact pin. A bundle without a candidate
remains usable for historical recovery.

The operator retains `capsule/sha256` separately at export. On B,
the local import wrapper supplies `expected-capsule/sha256` from
that independent record, the chosen bundle, the phrase, and the
target's local passphrase when creating its operational root. Import
checks the fingerprint of the decoded bytes against the independent
value and the displayed value before opening the capsule or
installing any state. The phrase selects the recipient and binds
the participant in the authenticated payload. The import preserves
the existing private Vault lineage and case-key checks. A fresh
profile keeps the public recipient, its new operational root and
the recovered data. The phrase stays in the recovery operation.
This is the historical recovery path R6.

### 3. Participant roles

The minimum role model is:

1. `participant/signing`
   - algorithm: Ed25519,
   - public role: authorship, consent, capability issuance, governance-bound
     participant actions,
   - stable public identifier anchor.

2. `participant/dh`
   - algorithm: X25519 or later equivalent,
   - private role: direct key agreement, sealed-session or recipient-side
     private communication where a participant-scoped DH surface is needed,
   - not required to be publicly advertised in MVP.

3. `participant/vault-wrap`
   - algorithm class: symmetric AEAD wrapping key derived from the participant
     root,
   - private role: encrypting participant-owned vault snapshots and local secret
     stores,
   - never a public wire identity.

4. `participant/recovery-wrap` (deferred but reserved)
   - private role: future escrow or recovery-bundle sealing distinct from both
     signing and ordinary vault wrap.

### 4. Nym and routing-subject private material live in an encrypted vault

Nyms SHOULD NOT be fully and publicly predictably derived from the participant
signing identity.

Instead, each nym SHOULD have its own local seed material:

```text
nym-seed -> nym/signing
nym-seed -> nym/dh
```

The `nym-seed` SHOULD be random and per-nym.

This material is stored inside an encrypted participant-owned vault protected by
`participant/vault-wrap`.

This gives:

- stronger separation between nyms,
- easier retirement of one nym without touching the others,
- no public participant recovery recipient on the wire,
- local recoverability after node loss.

Routing subjects SHOULD use the same storage pattern:

```text
routing-subject-seed -> routing-subject/signing
routing-subject-seed -> routing-subject/dh
```

Important boundary:

- `routing:did:key:...` is not merely an opaque route label;
- it is a delegated/public routing subject anchored in a signing key;
- `routing-subject-binding.v1` additionally carries a separate
  `encryption/key/public` for reply/contact delivery.

This makes `routing-subject` closer to a delivery/contact pseudonym than to a
plain advisory route label.

### 5. Private vault sync model

The first schema seed for this model is:

- `doc/schemas/pseudonym-vault.v1.schema.json`

The vault MAY be synchronised across devices or to external storage, but only as
an opaque ciphertext blob.

For MVP / full v1 runtime, synchronization is deliberately not a multi-writer
merge system. A node stores and imports opaque snapshots with `vault/version`
and `supersedes` lineage. Import accepts only a higher version that supersedes
the current latest local snapshot. Older snapshots are rejected as rollback;
parallel higher-version snapshots are rejected as conflicts.

A newly exported participant recovery bundle carries the latest cumulative vault
snapshot, rather than every superseded snapshot. That latest snapshot retains
all current private entries, seeds and their statuses; export does not remove
local snapshot history. A missing current pointer with surviving history refuses;
export never substitutes an older snapshot or an empty payload. An empty target
can restore it without predecessor snapshots. Import into an existing target keeps the same rollback and immediate
supersession checks: a recovery bundle is not permission to replace a conflicting
lineage or skip those checks. It is a recovery snapshot, not a snapshot-history
archive. This selection applies equally to both sealed recovery profiles and
changes neither the public vault schema nor its cryptographic framing.

The remote store must see only technical metadata needed for retrieval and
rollback detection, for example:

```json
{
  "schema": "pseudonym-vault.v1",
  "vault/id": "pseudonym-vault:01JV...",
  "vault/version": 17,
  "vault/profile": "participant-private-pseudonyms",
  "contents/kinds": ["nym", "routing-subject"],
  "crypto/kdf": "hkdf-sha256",
  "crypto/aead": "xchacha20-poly1305",
  "crypto/wrap-purpose": "participant/vault-wrap",
  "salt": "...",
  "nonce": "...",
  "ciphertext": "...",
  "supersedes": "pseudonym-vault:01JU..."
}
```

The store SHOULD NOT learn:

- `participant-id`,
- nym public identifiers as explicit metadata,
- routing-subject public identifiers as explicit metadata,
- plaintext nym handles,
- vault contents.

A synchronised vault is therefore:

- encrypted,
- versioned,
- mutable as local secret state,
- but not a public append-only fact stream.

#### Provider-backed recovery authority (P104-004) {#provider-recovery-authority}

A fresh profile can use R6 with its recovery material and retained
ciphertext. Restoring permission for live operations also requires an
independently pinned provider, current device authority, and the
provider's confirmation of a new, eligible successor binding. A restored
snapshot supplies private contents and authenticated historical facts.
The provider supplies evidence of its own durable authority and data
heads. The consuming family decides whether the evidence satisfies R7.

The owner and delegated writer apply the same
[one-of-one head rule](../60-solutions/008-agora/008-agora.md#recovery-head-policy).
Only the independently admitted response key counts. A TLS certificate,
a service endorsement, a second copy of the snapshot or an earlier
receipt cannot establish a second authority or replace a missing reply.
A signed empty line establishes no predecessor. It cannot reset a known
local head. Without an admissible current observation keep the local
recovery path available and withhold operations that require that proof.

Derive an opaque line id and a line owner for the pinned provider from
separate phrase-derived purposes. A distinct provider-specific owner
controls private Agora Vault access. The keys for both owner roles stay
in the ceremonial domain. A device gets separate random keys for
delegated writes to the line and for its delegated vault operations. The
line and vault authorities are bound to the two keys through a
provider-private device reference. Bind that reference only after the
provider verifies both owner proofs. A grantee uses an independent
ceremonial owner and device reference for its partition or artifact
grant. Archive and recovery bundle exports can carry public references.
They exclude keys or reusable secret credentials for the device
delegations. Recovery generates new device keys before delegation.
The [portable restore tests](104-post-quantum-cryptographic-migration.md#p104-portable-live-devices)
exercise both scopes while the original device still holds valid leases.

Use the existing participant BIP39 root as the 64-byte IKM for
the software recovery ceremony. HKDF-SHA-256 extracts with the P059
salt `orbiplex-role-derivation-v1`. The info for each provider-bound
output is the ASCII label, one zero octet and the full canonical
binary CID of the pinned provider's signing descriptor (68 bytes).
Use the checked provider descriptor selected by the independent pin.
The framed labels below are additive. Their outputs have no index or
authority generation in the derivation.

| Material | Label | Bytes |
| --- | --- | ---: |
| Opaque line id | `orbiplex/v1/provider-recovery/line/id` | 32 |
| Line owner ML-DSA-87 | `orbiplex/v1/provider-recovery/line/owner/sign/mldsa87` | 32 |
| Line owner Ed448 | `orbiplex/v1/provider-recovery/line/owner/sign/ed448` | 57 |
| Vault owner ML-DSA-87 | `orbiplex/v1/provider-recovery/vault/owner/sign/mldsa87` | 32 |
| Vault owner Ed448 | `orbiplex/v1/provider-recovery/vault/owner/sign/ed448` | 57 |

Form each owner as `mldsa87+ed448@v1` using its two seed outputs. The
ceremony retains the private material while preparing the owner query
and both cut phases. It hands the provider only the admitted public
descriptors and scoped proofs. Changing the pinned provider CID
derives a distinct line and owner pair. The
[enrollment rules](#device-enrollment-and-explicit-publication) forbid
using this derivation to move an existing line.
The [independent vectors](../../schemas/golden/p059-provider-recovery-derivation.v1.json)
use one public mnemonic with two canonical provider CIDs.

A freshly recovered owner can ask the pinned provider for the current
authority generation and exact delegate pair. The private lookup uses
both admitted ceremonial proofs and binds its response to the
client's fresh nonce. It needs only the opaque line, independent
provider pin and recovered owner keys. The lookup authorizes only the
disclosure. The cut still compares the
returned generation and delegate pair inside the effect transaction.

The operator verifies the provider pin before contact. A one-time
challenge binds the provider, scope and operation. To reclaim an
existing line and private vault rights, B proves possession of the
relevant owner keys. The provider atomically records the cut of A's
delegations before issuing new credentials. The authority revision
fences the cut independently of the snapshot head. Each owner signs the
exact delegate pair, target, generation, operation and deadline in its
own role domain. Applying the cut also signs the issued nonce. Refer to
[S008](../60-solutions/008-agora/008-agora.md#private-provider-authority)
for provider-side authorization and effect ordering.

Publication of issue and renewal facts takes effect once the provider
durably accepts the snapshot. Authenticated revocation and retirement
narrow local policy at their effective times and remain exportable to
correspondents while provider publication is pending. An expired device
delegation blocks publication until renewal. The provider can attest to
the latest fact it durably received. If a revocation never left the lost
device, its absence in a fresh provider response conveys no information
about that revocation. In the total-history-loss ceremony a fresh
provider response can support activation of the confirmed successor.
Historical access to the old key remains an R6 operation.

For a nym or routing subject, an eligible successor preserves the role,
subject and initial signed anchor of the private vault entry. Recover
the next indexed agreement key from the authenticated seed. The new
binding takes the next binding generation from the verified predecessor.
These are separate counters, since renewing a binding keeps its key
index. Loss permits succession when the signed history is complete.
After theft, the protection evidence and approval must cover this exact
entry, its seed, binding signer and recoverable copies. An exposed seed
requires a new entry. A retired entry can still serve R6 while its seed
exists. Its ineligibility for staging and live activation survives repair.

Keep staged successors in the exact repair approved by the operator.
Activate only the matching signed revision after checking the accepted
repair, the new device authority and current local history. The same
proof cannot activate another entry. Private subjects and anchors stay
within their scopes.

### 6. Advisory route ids are a separate class from routing subjects

Orbiplex currently has two route-like surfaces that must not be conflated:

1. `route:...`
   - an advisory route id, for example in TLS certificate CN extraction and
     endpoint consistency checks,
   - may be an opaque operational label,
   - does not by itself imply a private keypair.

2. `routing:did:key:...`
   - a delegated/public routing subject,
   - anchored in an Ed25519 signing identity,
   - usually paired with a separate encryption public key for contact/delivery.

This proposal concerns the second class. Opaque advisory `route:` labels do not
need vault recovery semantics unless a future proposal explicitly elevates them
into cryptographic subjects.

### 7. Wire privacy invariant

Public or federated payloads MUST NOT expose a participant recovery recipient as
an ordinary encryption recipient when the intention is pseudonymous delivery.

If a payload is addressed to a nym or routing subject, the public artifact may
reveal:

- the nym or routing-subject public identity,
- the relevant signature,
- attached or inline proof material.

It MUST NOT reveal:

- a public `participant-id` recovery recipient,
- a stable recipient handle that trivially maps back to the participant,
- explicit `nym -> participant` or `routing-subject -> participant`
  correlation metadata.

### 8. Recovery and export consequence

The current fallback export path that yields only raw participant private-key
material is not sufficient for full future role recovery.

If Orbiplex wants recoverable participant DH roles and private vault
restoration, then operators SHOULD preserve one of:

- the participant mnemonic / root recovery material,
- or a role-aware encrypted recovery bundle that includes enough material to
  restore the role tree and the private vault.

Raw signing-key-only export is therefore a legacy-compatible minimum, not a
future-complete recovery shape.

#### Device-local participant agreement custody (P104-028)

On a stopped profile, `provider-device provision-participant-agreement
--data-dir PROFILE --participant ID --index INDEX --mnemonic-stdin`
checks the enrolled recovery recipient against the ceremony. The
operator keeps the mnemonic outside the online profile before provisioning.
The ceremony stages the indexed `participant/dh` key and preserves index
1 for the original retained envelopes. Each slot binds an index, a key
ID and its 32-byte seed. The sealed `p059-participant-agreement-custody.local.v1`
record retains up to 32 slots, the public composite signing descriptor
and the scoped journal protection key. The profile archive excludes
this record with the other device-local custody.

A migrated signer uses this record with the ordinary participant unlock.
Any inherited current permission names the exact effective binding body
in the authenticated local journal at migration. A clean replacement
starts with historical use only. Staged keys and observed signatures carry
no new live authority. A newer effective binding that lacks confirmation
suspends live use of the inherited revision. Issuance, renewal and signing
a revocation use a distinct ceremony. Verified revocations still narrow
local use. Legacy journal entries remain historical after migration. A
current local basis requires an authenticated head. The device-local
v2 custody records the exact body revision and a bounded authority
window for an explicitly activated successor. The v3 custody adds the
accepted provider head and line scope for delegated renewal. Both
versions are excluded from profile archives. The v1 reader retains
the migrated historical and inherited custody behavior.

#### Staging the first participant agreement

For a fresh or imported profile, the authenticated local
`POST /v1/host/identity/participant/set-passphrase` accepts
`persist_recovery_seed: false` with the supplied recovery mnemonic. It
uses that input to protect the operational root with both recovery and
passphrase slots. It creates no durable mnemonic record. A profile with
an existing stored seed refuses this mode before rotation, leaving the
stored material available for a separately reviewed migration. Omitting
the field preserves the previous setup behaviour. Keeping the mnemonic
out of durable profile state still requires a trusted setup environment.

On a stopped profile created with a fresh participant and an offline
mnemonic, the operator can run
`provider-device stage-initial-participant-agreement --data-dir PROFILE
--participant ID --not-before RFC3339 --not-after RFC3339 --mnemonic-stdin`.
The ceremony verifies the enrolled recovery recipient and the exact
participant. An authenticated empty birth journal and a currently valid
interval admit the first `participant/dh` binding for derivation index 1.
A profile imported from the phrase without that birth has no authority to
issue the first binding.

The journal commits the signed body and clears the local birth basis in
one transaction. The ceremony then stages the sealed KEM slot. A failure
between those steps can be resumed with exactly the same interval. The
recorded bytes remain the source of truth. A different first request
conflicts once a body is stored. The CLI reports a body digest and
`authority: withheld`. Recreating the custody slot cannot restore the
birth basis. The ordinary publisher can carry the signed fact to the
pinned recovery provider without the mnemonic. A confirmed successor
still requires the independent [activation ceremony](#activating-the-confirmed-participant-agreement-locally).

#### Revoking a P059 agreement after loss of history {#revoking-participant-agreement}

When the offline signer is unavailable, the stopped profile owner may
first run `provider-device hold-participant-agreement --data-dir PROFILE
--participant ID --key-id KEY_ID`. The requested key must match a local
participant slot and verified history. The daemon commits one encrypted,
authenticated restriction per key. A repeat is idempotent. An unsigned
hold denies live receipt and new writes even after a same-key renewal.
It leaves R6 available and grants no authority to another key.

The local receipt reports `agreement-revocation-pending-signature` and the
slot index. A verified future revocation gives `agreement-revocation-scheduled`
and the same immediate local protection. An effective one takes precedence
and reports `agreement-revoked`. None of these receipts acknowledges
publication. The hold has no release operation and stays out of portable
signed evidence.
It survives restart with the journal. Loss of that journal before signing
can leave other devices unaware of the request.

On a stopped migrated profile, the operator can run
`provider-device revoke-participant-agreement --data-dir PROFILE
--participant ID --binding FILE --index INDEX --effective-at RFC3339
--mnemonic-stdin`. The private regular file carries the exact retained
signed binding. The ceremony verifies the enrolled recovery recipient,
the participant signing identity, the role purpose and the X-Wing CID
for the specified key index. The index selects key material independently
of the signed binding's generation. The effective time must be at or
before the ceremony's sampled clock.

The local journal commits the prior binding and terminal key revocation
in one transaction. This needs the authenticated binding and recovered
secret even when the profile has no live basis or provider connection.
An equal or later retry returns the earliest applicable signed record.
If the publication custody record is absent, the ceremony stages it for
historical use with authority withheld. A retry can complete that local
step after an interrupted journal commit. The ceremony returns the
signed `key-agreement-revocation.v1` JSON for controlled distribution.

##### Private nym and routing agreements {#revoking-private-agreements}

On the stopped profile the local passphrase unlocks an active, anchored
entry. The participant mnemonic and a current provider delegation are
unnecessary. The operator uses `provider-device review-private-agreement`
and `provider-device revoke-private-agreement` with `--data-dir PROFILE
--participant ID --request FILE --passphrase-stdin`. Each private request
is bounded to 4096 bytes.

The review request uses `p059-private-agreement-review.local.v1` and
`scope`, the private local entry ID. Review returns the generation,
agreement `key/id` and `binding/sha256` for each distinct signed binding
in the anchor and retained journal. The digest covers the signed content
without the proof. It makes no claim of currency. Alternatively, supply
`binding/file`, an absolute private regular file up to 16 KiB, to select
only that authenticated binding in both requests.

The decision uses `p059-private-agreement-revoke.local.v1`, the same
scope, the selected key and digest and an `effective-at` RFC3339 time no
later than the sampled clock. The signer checks the scope and derives
the original or indexed key from the entry seed. It commits the binding
and terminal restriction through the same journal transaction as the
private signer port. The receipt gives the byte length and SHA-256 of
the retained signed record. A renewal of that key remains revoked.
A different key retains its own status. This operation leaves the entry
status unchanged and grants no live authority. A `Retired` entry permits
R6 and export of an existing signature but refuses new management acts.

In the [hosted older-base repair](104-post-quantum-cryptographic-migration.md#p104-hosted-entry-repair),
B recovered the nym restriction from a profile cut and the routing
restriction from a separate signed file. B reproduced both exports
after enrollment. Neither restriction supplied a successor or a
correspondent acknowledgement.

##### Exporting the retained signature

On a stopped, passphrase-protected profile,
`provider-device export-agreement-revocation` reads one retained
signature without the mnemonic or a provider session. The operator
chooses a private scope and exact agreement `key/id`. The migrated
participant role or an anchored Vault entry supplies the verifier.
The earliest signed restriction by effective time is exportable even
before it takes effect. An unsigned local hold carries no such proof.
The private file preserves the original bytes. An identical retry
resumes the export and a different existing file is preserved on
refusal. The local receipt covers file persistence alone.
See the [restart checks](104-post-quantum-cryptographic-migration.md#p104-private-revocation-export).

The ordinary publisher reads the committed record without reopening the
mnemonic. The local restriction and its export take effect independently
of publication. An expired delegation leaves publication pending the
next owner ceremony. After renewal the operator requests publication of
the current state. Only a verified provider receipt confirms storage.
Check the [accepted snapshot for the signed record](104-post-quantum-cryptographic-migration.md#p104-renewed-revocation)
before counting the restriction as stored.
R6 historical read remains available with a retained key and the
revocation annotation. Subsequent admission checks continue to enforce
the authenticated restriction. The
[hosted readback](104-post-quantum-cryptographic-migration.md#p104-hosted-participant-revocation)
retained the same signed record through ordinary publication, older-base
repair and provider restart.

##### Correspondent adoption of a restriction {#correspondent-adoption}

P104-013 owns controlled delivery and retry for `participant/dh`,
`nym/dh` and `routing-subject/dh` at their live consumers. The
[P104 adoption rule](104-post-quantum-cryptographic-migration.md#correspondent-adoption-receipt)
requires a separate receipt key pinned for this correspondent, relation
and subject scope. After theft, B confirms it independently of A.
The correspondent must commit the fact to the history used for new
writes, including when the fact precedes the binding. Keep local export,
provider storage and each correspondent's adoption separate. Current
export and provider checks provide no adoption receipt.

##### Outstanding restrictions on a stopped device {#restriction-publication}

A busy publication journal gives `revocation-publication-journal-busy`.
Stop the writer before retrying. Local history exhaustion gives
`revocation-local-history-capacity`. Neither result establishes adoption.

Both restriction review and revocation receipt review read committed
publication records under the existing journal lock. If the slot has
never been written, the review can report an absent receipt without
creating a lock. A committed record without its lock or a busy journal
prevents inspection. Only the writer may discard staging bytes left
before rename. This rule covers delegated publications and retained
owner repairs.

A committed signed revocation or a retained `Retired` entry remains
publication work even when the device cannot yet stage a write. The
owner can reconstruct this work from authenticated local history and
the operational Vault with `provider-device review-restriction-publication`.
Compare the participant and each anchored entry in its own scope. Match
the exact signed bytes of revocations, including scheduled ones. Match
retirement by entry and original binding content, distinguishing an
unanchored legacy entry. Count the two kinds independently.

Use only the last ordinary snapshot backed by a verified provider
receipt. If none is retained, report all available local restrictions
as outstanding. A damaged proof or invalid scoped history fails the
comparison. Report only totals for local, outstanding and receipt-only
facts, the receipt reference if available and whether a write is pending.
Investigate receipt-only facts before preparing another snapshot.
Resolve an existing CAS separately. This read creates no send authority,
settles no write and covers neither unsigned holds nor missing history.
Use the separate checks for owner repair and correspondent adoption.

##### Checking provider storage for one restriction {#revocation-storage-review}

The stopped owner can compare `record/sha256` from a local issuance or
export with a particular retained acceptance. The request names the
pinned provider, the participant or private entry scope and one lane.
Ordinary publication selects the last confirmed device operation by
`operation/id`. Owner repair selects its generation and exact head.
`provider-device review-revocation-receipt` uses the owner's mnemonic
on protected stdin to open the corresponding provider-line capsule
locally. There is no need for a live delegation or a network exchange.

The reader verifies the signed write and provider receipt together.
Within the resulting capsule it authenticates the selected history
against the recovered participant or anchored Vault entry. It compares
the digest of each signed revocation before coalescing equivalent facts.
An invalid record in that scope prevents a positive result even if a
matching record precedes it.

`revocation-in-accepted-snapshot` witnesses historical storage of the
exact representation. `revocation-not-in-snapshot` says only that the
selected snapshot lacks that match. A missing or mismatched receipt
leaves the comparison unresolved. An earlier confirmation cannot cover
a later operation. Neither result establishes a live basis, updates the
publication journal's confirmed or pending state, or counts towards
correspondent delivery.

In the [hosted comparison](104-post-quantum-cryptographic-migration.md#p104-hosted-receipt-checks)
the cut device could still verify its own last confirmation. On the
replacement the repair used generation 2 even after enrollment at
generation 3. Both devices completed the checks with Agora stopped.

#### X-Wing role recovery (P104-008)

The participant uses the 64-byte BIP39 root. A nym or routing subject uses
the random 32-byte seed of its sealed vault entry. Under `orbiplex/v1/`,
each role (`participant`, `nym`, `routing-subject`) uses separate HKDF
labels ending in `sign/mldsa87` (32 bytes), `sign/ed448` (57 bytes) and
`kem/xwing-768` (32 bytes). Existing Ed25519 and X25519 paths keep their
own labels. Pairwise and rotated nym seeds belong to P015.

Each role signs its own direct binding using its composite signing key.
The subject is `participant:did:obx:u…`, `nym:did:obx:u…` or
`routing:did:obx:u…`. P104-013 owns adoption by live consumers and the
migration of the legacy X25519 reply key in `routing-subject-binding.v1`.
P015 owns nym continuity. The private binding omits legacy identifiers and
parent links. Keep the composite identifier out of public certificates,
subject summaries, recovery metadata, advertisements and directories.

On restore, match the operator's expected participant and the original
binding obtained through scoped exchange. For a vault entry, compare both
legacy public keys, the composite signing CID and the bound X-Wing
descriptor against the authenticated entry. An older entry without an
agreement anchor continues to supply its original keys. New issuance needs
a separate authority for the current history.

Each root, suite label and key index yields one static key. Renew a binding
at a higher generation with the same key and a self-referencing
`supersedes`, under
P104 §7.7. Effective revocation permanently disables new writes to that key.
Issuing a terminal revocation requires an authenticated binding for the
same scope and key, even after complete loss of local history. A signed
generation identifies the binding used by the issuer across renewals.
A local repeat returns the exact earliest retained revocation for that
key when its effective time already covers the request. A request for
an earlier effective time appends a signed revocation and preserves
the prior records.
Local owner recovery under R6 survives revocation and records it in the
trace. Loss without evidence of exposure can use an indexed successor
under P104-004. Compromise of the participant root or its binding-signing
material calls for a new phrase. A nym or routing subject with an exposed
entry seed needs a new entry. P104-018 must provide mailbox forward
secrecy independently of the recoverable participant key.

A `Retired` nym or routing entry with a retained seed admits only authorized
local recovery. Annotate a known revocation first, then a conflict, then
retirement. A successor vault must retain the retirement. When retiring an
anchored active entry, issue the terminal revocation before publication.
The first production operation that retires an entry must use the same
vault transition checks as import and reuse Node's `apply_retirements`
step before publishing the new version.
Destroying the seed and accounting for older snapshots and storage targets
is a separate P104-018 retirement operation.

A stopped-profile archive includes the role journal and SQLite sidecars as
historical evidence. `apply_identity` installs the recovered identity and
reseals the phrase. It leaves live authority behind. P104-004 owns activation
after history loss. When a local wall clock has jumped forward, stop the
profile, preserve its journal, correct the clock and wait for the recorded
time or recover locally into a separate profile. Keep live operations fenced
until the consuming family can establish currency independently.

## Proposed Model / Sequence

### Scenario: restore after node loss

1. The operator creates a participant from `orbiplex-participant-seed-v1`.
2. The node derives the stable participant signing identity.
3. The node derives `participant/vault-wrap` from the same participant root.
4. The node creates one or more nyms and routing subjects with random local
   seeds.
5. The node stores those seeds and local metadata inside a private encrypted
   vault.
6. The vault is encrypted locally and synchronised as ciphertext to one or more
   storage targets.
7. The node fails or the device is lost.
8. The operator imports the participant mnemonic or equivalent root recovery
   material on a new node.
9. The new node recreates the same participant signing identity and
   `participant/vault-wrap` material.
10. The new node downloads the latest encrypted vault snapshot, decrypts it,
    and restores the nym and routing-subject seeds.
11. The restored seeds recreate the nym and routing-subject signing and DH
    roles without any public disclosure of the participant recovery path.

## Trade-offs

### Benefits

- Preserves backward compatibility for participant identity.
- Reuses the same conceptual split already accepted for node networking.
- Keeps pseudonymous linkage off the wire.
- Supports private backup and cross-device sync.
- Covers both public-authorship pseudonyms and delivery/contact pseudonyms.
- Keeps signing, DH, and local sealed-storage semantics separate.

### Risks and Constraints

- Introduces a new local-state artifact that must be versioned and audited
  carefully.
- Makes raw signing-key-only recovery increasingly insufficient.
- Requires care in KDF label stability and migration.
- Requires explicit operator UX for vault sync, restore, and conflict handling.

## Failure Modes and Mitigations

| Failure mode | Impact | Mitigation |
|---|---|---|
| Participant root or mnemonic is compromised | All participant-scoped derived roles are compromised | Encourage passphrase lock, optional extra local secret factor, and explicit recovery hygiene. |
| One nym or routing-subject key is compromised | One pseudonymous surface is compromised, but others should remain isolated | Keep per-nym and per-routing-subject random seeds; do not derive every public pseudonymous surface directly from one public derivation path. |
| Vault ciphertext is tampered with or rolled back | Stale or corrupted nym/routing state | Use AEAD integrity, version counters, and `supersedes` / rollback detection. |
| Only raw signing-key export survives | Participant id can be restored but extended roles or private vault contents cannot | Mark raw signing-key export as legacy-minimum recovery only; add role-aware recovery bundle later. |
| Public envelope accidentally includes participant recovery recipient | Pseudonymous linkage leak | Make this a schema and policy violation at the envelope boundary. |
| `route:` and `routing:did:key:` are conflated in implementation | Wrong recovery model or false key assumptions | Keep advisory `route:` handling separate from cryptographic `routing-subject` handling. |

## Open Questions

Resolved for MVP:

1. The participant root-seed layer remains implicit behind recovery flows.
2. `participant/vault-wrap` is root-only by default, with an opt-in
   `root+local-passphrase` profile.
3. The minimal vault shape is `pseudonym-vault.v1`: ciphertext-only outer
   artifact, semantic runtime validation for crypto fields, version lineage,
   and private local plaintext records for nym and routing-subject seeds.
4. Multi-device editing is intentionally not a merge problem in MVP:
   single-writer latest snapshots are accepted, rollback and conflict are
   rejected.
5. `participant/dh` remains local-only and non-discoverable.
6. `participant/recovery-wrap` is a local sealed-bundle wrapping purpose.

Still open:

1. Whether a future post-MVP vault-wrap profile should add hardware-backed
   wrapping in addition to the implemented local-passphrase profile.

## Consequences

### Short-term

- No existing participant identifiers change.
- Node and docs gain a clean target for participant/nym/routing-subject
  recovery work.
- Future pseudonym privacy work stops relying on public participant recovery
  recipients.

### Long-term

- Role-aware participant recovery can replace signing-key-only export.
- Nym and routing-subject key rotation, vault sync, and cross-device restore
  gain one coherent foundation.
- Public protocol artifacts stay stratified: pseudonymous authorship and
  contact/delivery remain on the envelope/discovery boundary, while recovery and
  local secret storage remain private.

## Next Actions

Completed in Node MVP:

1. Promote `pseudonym-vault.v1` from schema seed to runtime import/export
   support.
2. Add role derivation for `participant/dh`, `participant/vault-wrap`,
   `nym/{signing,dh}`, and `routing-subject/{signing,dh}` without changing the
   existing participant signing vector.
3. Add local nym and routing-subject creation backed by private random seeds
   stored inside the encrypted vault.
4. Add role-aware participant recovery bundle import/export.
5. Add negative tests and runtime boundary policy for accidental participant
   recovery-recipient leakage in pseudonymous or routing metadata.
6. Add local-only `participant/dh` role catalog projection without publishing a
   standing participant DH key.
7. Add `participant/recovery-wrap` sealed-local recovery bundles.
8. Add optional `root+local-passphrase` pseudonym-vault wrapping.

Remaining follow-up:

1. Decide whether future hardware-backed vault wrapping is worth standardizing.

## Tracking

Status legend: `todo` (no implementation work started), `planned` (design
defined, awaiting implementation), `partial` (partially implemented), `done`
(fully implemented and integrated), `open` (a design decision is still
required before implementation can proceed), `deferred` (explicitly post-MVP
for this proposal). Status values are kept consistent with other tracker
tables in this project (see Proposal 057 §Tracking and Proposal 058
§Tracking for precedent).

P104-003 and P104-008 track qualification of the X-Wing primitive and
recovery of the new participant role respectively. The completed X25519
entries below refer to the v1 role.

| ID | Feature | Status | Evidence |
|---|---|---|---|
| P059-001 | Backward-compatible `orbiplex-participant-seed-v1` signing path preserved (existing mnemonic → participant signing identity unchanged) | done | §1 Decision; existing implementation per `participant-seed-contract-v1.md`. Invariant: no remapping of existing mnemonics; this row tracks that no regression is introduced. |
| P059-002 | Conceptual participant root-seed layer with versioned, domain-separated derivation labels (`orbiplex/v1/participant/{signing,dh,vault-wrap,recovery-wrap}`) | done | §2 Decision; Node `crypto` exposes stable role-purpose constants and derivation helpers while keeping the root implicit behind recovery flows. |
| P059-003 | `participant/signing` role (Ed25519 authorship / consent / capability / governance) | done | §3 Decision #1; equivalent to today's participant signing key. |
| P059-004 | `participant/dh` role (X25519 key agreement for direct / sealed paths) | done | §3 Decision #2; Node derives this role locally from the implicit participant root and keeps it non-discoverable. |
| P059-005 | `participant/vault-wrap` symmetric AEAD wrap key derived from the participant root | done | §3 Decision #3; Node supports the root-only compatibility profile and the opt-in `root+local-passphrase` profile for `pseudonym-vault.v1` sealing and opening. |
| P059-006 | `participant/recovery-wrap` role (escrow / recovery-bundle wrap) | done | §3 Decision #4; Node implements the local sealed-bundle profile. Escrow, social recovery, and hardware custody remain separate future procedures. |
| P059-007 | Per-nym random local seed storage inside encrypted participant-owned vault (`nym-seed → nym/signing`, `nym-seed → nym/dh`) | done | §4 Decision; Node creates local nym records from random per-item seeds inside private vault plaintext and reseals snapshots. |
| P059-008 | Routing-subject random local seed storage inside the vault (`routing-subject-seed → routing-subject/signing`, `routing-subject-seed → routing-subject/dh`) | done | §4 Decision; Node creates cryptographic `routing:did:key:...` subjects from random per-item seeds inside private vault plaintext. |
| P059-009 | `pseudonym-vault.v1` private vault format (versioned, AEAD-wrapped, `supersedes` chain) | done | §5 Decision + `doc/schemas/pseudonym-vault.v1.schema.json`; Node mirrors the schema, validates import/export, and enforces runtime crypto semantics. |
| P059-010 | Vault sync / restore runtime in Node (encrypted blob upload / download, version conflict handling, rollback detection) | done | §5 Decision; daemon import/export uses opaque blobs, single-writer latest, rollback rejection, and conflict rejection. |
| P059-011 | Role-aware participant recovery bundle (supersedes raw signing-key-only fallback export) | done | §8 Decision; daemon recovery-bundle export/import supports legacy full-root and sealed-local profiles, restores latest sealed vault snapshots, and fails closed for raw signing-key-only recovery. |
| P059-012 | Explicit signer / sealer purpose labels for `participant/signing`, `participant/dh`, `participant/vault-wrap` in capability surfaces | done | Node exposes a local role-purpose catalog with public, local-only, vault-private, and internal-wrap exposure tags without publishing private key material. |
| P059-013 | Wire privacy invariant enforcement — no participant-recovery-recipient and no participant-mappable handle in pseudonymous envelopes; negative tests and schema-gate policy | done | §7 Decision; Node rejects participant recovery-recipient leakage for pseudonymous/routing Artifact Delivery and Agora record paths and carries a negative vault-leak fixture. |
| P059-014 | Advisory `route:` vs cryptographic `routing:did:key:...` boundary kept distinct in implementation and recovery semantics | done | §6 Decision; Node protocol tests cover `route:` as advisory endpoint metadata while `routing:did:key:...` is the vault-backed cryptographic routing subject class. |
| P059-015 | `participant/dh` protocol-visible projection decision (publicly discoverable vs controlled-direct only) | done | MVP decision: controlled-direct/local-only. Node does not publish a standing `participant/dh` artifact in discovery, capability advertisement, vault metadata, or recovery-bundle metadata. **2026-11-29.** The [P104-008 recovery qualification](104-post-quantum-cryptographic-migration.md#xwing-role-recovery-qualification) checks direct binding recovery and keeps scoped composite identifiers in private records. P104-013 and P015 own live identifier adoption. |
| P059-016 | Participant root-seed layer materialization decision (explicit local artifact vs implicit behind recovery flows) | done | MVP decision: implicit root behind mnemonic/recovery flows; no separate public or syncable root artifact. |
| P059-017 | Minimal `pseudonym-vault.v1` shape covering sync, restore, rollback detection, and future partial rotation | done | MVP decision: ciphertext-only outer artifact with runtime semantic crypto validation, private plaintext seed records, `vault/version`, and `supersedes`. |
| P059-018 | Vault wrap derivation source decision (participant root only vs root + second local factor) | done | MVP decision: root-only remains the default compatibility profile; `root+local-passphrase` is implemented as an opt-in strengthened profile. |
| P059-019 | Multi-device concurrent vault edit merge strategy | done | MVP decision: no merge; single-writer latest accepts linear supersession, rejects rollback and concurrent conflict. |
