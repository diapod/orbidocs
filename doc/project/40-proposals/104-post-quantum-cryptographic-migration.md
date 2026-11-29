# Proposal 104: Post-Quantum Cryptographic Migration and Algorithm Agility

Status: **Proposed (Draft)**. Date: **2026-11-28**. Revised: **2026-11-29**
(composite signature suites now, new `node-id`, key-agreement policy levels).

Based on:

- [P014: Node Transport](014-node-transport-and-discovery-mvp.md),
  [P035: Agora Relay](035-agora-topic-addressed-record-relay.md) and
  [P037: Signing Service](037-generic-signing-service.md)
- [P038: Key Roles](038-key-roles-and-key-use-taxonomy.md) and
  [P059: Key Role Derivation](059-participant-and-nym-key-role-derivation.md)
- [S005: Sealer](../60-solutions/005-sealer/005-sealer.md),
  [S008: Agora](../60-solutions/008-agora/008-agora.md),
  [S023: Artifact Delivery](../60-solutions/023-artifact-delivery/023-artifact-delivery.md)
  and [S025: Contact Catalog](../60-solutions/025-contact-catalog/025-contact-catalog.md)
- [P105](105-swarm-genesis-founding-ceremony.md),
  [P106](106-federation-software-sovereignty.md) and
  [P107](107-guardian-powers.md) for the Guardian suite and custody suites.
- External: [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024) (hybrid key
  agreement for TLS 1.3), [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)
  (ML-KEM), [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) (ML-DSA),
  [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final) (SLH-DSA) and
  [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## Executive Summary

Every public-key operation in Orbiplex uses Curve25519: X25519 for key
agreement, Ed25519 for signatures and Ristretto255 for contact PSI. The
symmetric layer uses 256-bit keys and needs no migration. A recorded ciphertext
protected by X25519 alone can be decrypted once a cryptographically relevant
quantum computer exists ("harvest now, decrypt later"). Signatures can only be
forged after such a machine exists, but long-lived identity anchors need years of
lead time.

Decision: adopt PQ/T hybrids, not pure post-quantum algorithms. Use
X25519MLKEM768 from RFC 10024 for TLS and one Orbiplex hybrid KEM,
`x25519-mlkem768@v1`, with the same component order for Orbiplex-native key
agreement. Migrate confidentiality first: TLS, then the stored formats that
third parties keep (the AD Matrix mailbox and Agora vault key wraps). Prepare
signatures, but migrate them only after composite ML-DSA profiles are
published. `node-id` and participant identifiers stay Ed25519 `did:key`; PQ
keys are bound to them by signed records.

**Revision of 2026-11-29 (project owner).** Signatures no longer wait for an
external composite RFC; the two sentences above about signatures and
identifiers are replaced by §7:

- `mldsa87+slhdsa-sha2-256s@v1` for every Guardian-key signature and for the
  strongest custody rules;
- `mldsa87+ed448@v1` for participants, nodes, online release roles and user
  artifacts;
- `node-id` derives from the node's composite key; no production release
  exists, so this is a cut-over, not a migration;
- new node and participant identifiers are digests of immutable key
  descriptors (§7.6); existing `did:key` identifiers keep their meaning;
- key agreement by policy level: X25519MLKEM768 by default,
  SecP384r1MLKEM1024 preferred between controlled nodes, and required
  without fallback where a policy demands category 5. Native protocols mirror
  it with `x25519-mlkem768@v1` and `p384-mlkem1024@v1`.

`aws-lc-rs`, already in the Node lock file, covers TLS and ML-DSA, including
seed-based ML-DSA keys. It offers no safe seed-based ML-KEM key generation, so
RustCrypto `ml-kem` is the single ML-KEM backend (section 3). This proposal
changes no schema, capability or runtime by itself.

## Context and Problem Statement

Checked on `2026-11-28` against Node `e68457064`.

- **Fact.** TLS uses `rustls` 0.23.46. The `aws-lc-rs` provider's default
  groups contain X25519MLKEM768, placed first when the `prefer-post-quantum`
  feature is enabled, which the current workspace feature graph does. The
  `ring` provider offers no ML-KEM group.
- **Fact.** `network` installs `aws-lc-rs` as the process-default provider
  lazily, on the first peer TLS stream. `reqwest` 0.12 with `rustls-tls` uses
  the process default when one is installed and otherwise `ring`. An HTTPS
  client built before the first peer stream therefore negotiates classical
  X25519 only. No component requires a hybrid group or records the negotiated
  one.
- **Fact.** The peer session layer runs a 3DH X25519 schedule (static ×
  ephemeral in both directions plus ephemeral × ephemeral), HKDF-SHA256 with
  info `session-v1`, and ChaCha20-Poly1305. It is forward secret but classical.
- **Fact.** The AD Matrix mailbox suite `node-static-x25519+a256gcm` derives
  its AES-256-GCM key from static-static X25519 between the two node identity
  keys, with a fixed HKDF salt and info. Each node pair has one long-lived key,
  without forward secrecy. Ciphertexts persist on Matrix homeservers.
- **Fact.** Agora vault entries wrap content keys per recipient with
  `x25519-hkdf-sha256+xchacha20-poly1305` and an ephemeral sender key. Entries
  are replicated across relays.
- **Fact.** Contact PSI blinds candidate elements as Ristretto255 points.
- **Fact.** Signatures are Ed25519 with domain separation
  (`ed25519+domain-v1`). Schemas contain 240 `alg` fields; 94 schemas pin the
  value to `"const": "ed25519"`.
- **Fact.** Symmetric primitives: XChaCha20-Poly1305, ChaCha20-Poly1305 and
  AES-256-GCM with 256-bit keys; HKDF-SHA256, HMAC-SHA256 and SHA-256 digests;
  Argon2id; PBKDF2-SHA512 inside BIP39.
- **Fact.** `aws-lc-rs` 1.18.1 (in the lock file) exposes ML-KEM-768 in `kem`
  and ML-DSA-44/65/87 in `signature`, outside its `unstable` module.
- **Fact.** In that version `PqdsaKeyPair::from_seed` builds an ML-DSA key from
  a 32-byte seed. `kem::DecapsulationKey` offers only random `generate` and
  `new` over the 2,400-byte expanded key, from which it cannot return the
  encapsulation key. AWS-LC's seed-based ML-KEM generation
  (`EVP_PKEY_keygen_deterministic`, 64-byte seed, declared in an experimental
  header) is reachable only through unsafe FFI, which the workspace forbids
  (`unsafe_code = "forbid"`).
- **Fact.** RustCrypto `ml-kem` 0.3.0 provides `DecapsulationKey::from_seed`
  over the 64-byte `d || z` seed of FIPS 203 and deprecates the expanded key
  encoding. It is not in the Node lock file.

External state:

- **Fact.** FIPS 203, 204 and 205 standardize ML-KEM, ML-DSA and SLH-DSA
  (August 2024).
- **Fact.** RFC 10024 (Proposed Standard, August 2026) defines
  X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024 for TLS 1.3. In
  X25519MLKEM768 the ML-KEM shared secret precedes the X25519 one.
- **Fact.** NIST published the final IR 8547 on 2026-10-27. NIST's
  announcement ties it to federal deadlines of 2030 for key establishment and
  2031 for signatures on high-value systems, and to 2035 for completing the
  migration. Secondary reports state that quantum-vulnerable public-key
  algorithms are deprecated after 2030 and disallowed after 2035. P104-001
  verifies these dates against the report before any profile cites them.
- **Fact.** X-Wing (`draft-connolly-cfrg-xwing-kem`) and HPKE with ML-KEM
  (`draft-ietf-hpke-pq`) are still Internet-Drafts. Composite ML-DSA
  (`draft-ietf-lamps-pq-composite-sigs`) was in the RFC Editor queue in July
  2026.

- **Inference.** Exposure grows with how long recorded ciphertext stays
  valuable and with who can record it. Stored formats held by third parties
  come first, then live transport. Authentication can wait, but every
  signature format must already be able to name another algorithm.

## Proposed Model / Decision

### 1. Priority rules

1. **Confidentiality first.** Public-key key agreement whose output protects
   data a third party can record moves to a PQ/T hybrid now.
2. **Hybrid only in the first waves.** The classical component guards against
   young PQ implementations and cryptanalysis; the ML-KEM component guards
   against harvest-now-decrypt-later. Pure ML-KEM is a later profile.
3. **Signatures migrate now (revised 2026-11-29).** Formats gain algorithm
   agility, and signatures move to the composite suites of §7. The original
   rule, to wait for a published composite profile, is replaced.
4. **Symmetric layer unchanged.** Invariant: symmetric keys are at least
   256 bits; no 128-bit key is introduced.
5. **Identity (revised 2026-11-29).** `node-id` and new participant
   identifiers are digests of immutable key descriptors (§7.6). The original
   rule kept `node-id` unchanged; it is replaced because no production release
   exists yet. Existing `did:key` identifiers keep their meaning.

### 2. Migration table

Waves: `now` starts with the first slice; `next` follows once the hybrid KEM
and key bindings exist; `later` waits for the named external standard; `keep`
needs no change.

| Area / owner | Current | Exposure | Wave | Target algorithm or suite |
| --- | --- | --- | --- | --- |
| TLS carriers: peer WSS, seed directory, HTTP fetch, Room WSS / `network` | `aws-lc-rs` offers X25519MLKEM768 first; `reqwest` may fall back to `ring` (X25519 only); nothing enforced or recorded | Recordable traffic | `now` | Policy levels of §7.4: X25519MLKEM768 (RFC 10024) required between Orbiplex nodes; SecP384r1MLKEM1024 preferred between controlled nodes and required where policy demands category 5; external servers get a hybrid group first with an X25519 fallback; SecP256r1MLKEM768 only for a FIPS-oriented profile |
| AD Matrix mailbox / S023 | `node-static-x25519+a256gcm`: one static key per node pair, no forward secrecy | Highest: stored on homeservers | `now` | `x25519-mlkem768+a256gcm@v1`: per-message ephemeral X25519 plus ML-KEM-768 encapsulation to the recipient's bound key; forward secret |
| Agora vault key wrap / S008, P035 | `x25519-hkdf-sha256+xchacha20-poly1305`, ephemeral sender key | High: replicated across relays | `now` | `x25519-mlkem768-hkdf-sha256+xchacha20-poly1305@v1`; adds 1,088 bytes of ML-KEM ciphertext per recipient |
| Peer session layer / P014, `network` | 3DH X25519, `session-v1`, ChaCha20-Poly1305 | Medium while TLS is hybrid; end-to-end across relays | `next` | `session-v2`: the same 3DH plus one ML-KEM-768 encapsulation, both secrets and the transcript bound into HKDF-SHA256; a category-5 variant with P-384 and ML-KEM-1024 under the policy levels of §7.4 |
| Participant, nym and routing DH roles / P059 | X25519 keys derived by HKDF purpose from the root | Depends on consumer | `next` | Additional ML-KEM-768 role keys derived from the same root under new purposes; v1 purposes remain |
| PQ key binding / P037, P014 | — | — | `now` (contract) | `pq-key-binding.v1`: the composite identity key signs its ML-KEM public keys; `node-id` derives from the composite key (§7.3) |
| Long-lived signatures: identity artifacts, succession, federation root, recovery | Ed25519 | Forgery after a quantum computer; long verification lifetime | `now` | `mldsa87+slhdsa-sha2-256s@v1` for root packs and every Guardian-key signature; `mldsa87+ed448@v1` for participant and node artifacts (§7). Replaces the earlier ML-DSA-65 + Ed25519 plan |
| Short-lived signatures: handshakes, receipts, admissions | Ed25519 | Low | `next` | `mldsa87+ed448@v1` with the new `node-id` |
| TLS listener certificates and suites | ECDSA P-256, self-signed (`rcgen` default); default `rustls` suites | Low: endpoint authentication only (P014) | `now` (suites), `later` (certificates) | Profiles of §7.5: WebPKI ECDSA on public endpoints; AES-128-GCM refused where Orbiplex controls the choice; ML-DSA-87 for private mTLS once `rustls`/`webpki` support it |
| Contact PSI / S025 | Ristretto255 blinding | Medium: low-entropy inputs testable from recorded transcripts | `later` | No standardized PQ PSI or OPRF to adopt; bound transcript retention now and revisit |
| Symmetric AEAD at rest and in transit | XChaCha20-Poly1305, ChaCha20-Poly1305, AES-256-GCM, 256-bit keys | Grover leaves about 128-bit strength | `keep` | Unchanged; `aes-256-gcm-siv@v1` stays a reserved optional suite (S005) |
| KDF, MAC and hash | HKDF-SHA256, HMAC-SHA256, SHA-256, Argon2id, PBKDF2-SHA512 | Adequate | `keep` | Unchanged; SHA-384/512 only if a regulatory profile requires it |
| Mnemonic and root derivation / P059 | BIP39 → PBKDF2-SHA512 → SLIP-0010 | Symmetric seed | `keep` | Same root; ML-KEM, ML-DSA, SLH-DSA and Ed448 keys derive from it under new purposes, so no new mnemonic is needed |

### 3. Hybrid KEM `x25519-mlkem768@v1`

One L0 primitive in `node:crypto`, reused by the mailbox, vault wraps and
session v2:

- Encapsulation to a recipient's X25519 public key and ML-KEM-768
  encapsulation key yields `ct = mlkem_ct || x25519_ephemeral_pub` and a 32-byte
  shared secret.
- `ss = HKDF-SHA256(salt = suite id, ikm = ss_mlkem || ss_x25519,
  info = context || ct || recipient key refs)`. The ML-KEM secret comes first,
  as in X25519MLKEM768. **Inference.** Binding `ct` and the recipient keys
  into `info` prevents recombining components across encapsulations.
- An all-zero X25519 output, a malformed ciphertext or a wrong-length key is a
  typed refusal.
- When X-Wing or HPKE with ML-KEM is published as an RFC, it becomes a new
  suite id. Existing ciphertexts stay readable under their own ids.

ML-KEM decapsulation keys live behind the signer (P037). A new `decapsulate`
operation under `DomainPolicy` mirrors `derive_shared_secret`; callers never
hold the private key.

**Backend (decided `2026-11-28`).** RustCrypto `ml-kem` is the only Orbiplex
ML-KEM implementation, for generated and derived keys alike. ML-KEM private
keys are stored and derived as 64-byte FIPS 203 seeds (`d || z`). `aws-lc-rs`
keeps TLS and ML-DSA, including `PqdsaKeyPair::from_seed`. Tests cross-check
encapsulation against `aws-lc-rs` and FIPS 203 vectors.

### 4. Algorithm agility contract

- Every ciphertext and signature format names a versioned algorithm id.
  Readers dispatch through a registry, as the Sealer `CiphersuiteId` registry
  does; an unknown id is a typed refusal, never a fallback.
- Writers emit only the current profile. Readers accept the current id plus
  listed legacy ids for a dated read-only window.
- Between Orbiplex nodes, the signed peer handshake covers each side's
  supported suites, so a stripped hybrid offer is detected. The negotiated
  TLS group and session suite appear in diagnostics.
- A machine-readable crypto inventory lists every algorithm id with its
  format, primitive, owner and wave. A test fails when a new id constant is
  missing from it.

### 5. Identity continuity

**Replaced on 2026-11-29.** `node-id` and new participant identifiers are
digests of immutable key descriptors (§7.6). The original text stays for the
record:

`node-id` and participant identifiers remain Ed25519 `did:key` (P014, P059). A
`pq-key-binding.v1` record, signed by the identity key, binds ML-KEM keys and
later ML-DSA keys, with its own rotation. **Inference.** A binding signed with
Ed25519 stays trustworthy after Ed25519 falls only if it was anchored earlier,
for example in a succession chain or an Agora admission receipt; P104-004
chooses the anchor. A new identity format is a separate normative decision and
is out of scope.

### 6. Scenario: sealing an AD mailbox message

```mermaid
sequenceDiagram
    participant A as Sender node
    participant D as Directory or advertisement
    participant S as Sender signer
    participant M as Matrix homeserver
    participant B as Recipient node
    A->>D: Fetch recipient pq-key-binding.v1
    A->>A: Verify binding under recipient node-id
    A->>A: Encapsulate x25519-mlkem768@v1, derive AES-256-GCM key
    A->>M: Store x25519-mlkem768+a256gcm@v1 envelope
    B->>M: Fetch envelope
    B->>S: Decapsulate under DomainPolicy (recipient's own signer)
    S-->>B: Shared secret only
    B->>B: Open AEAD; unknown suite id is refused
```

A recorded envelope now needs both X25519 and ML-KEM-768 broken, and a later
compromise of either node's static key does not open earlier messages.

### 7. Signature suites and key-agreement policy (2026-11-29) {#suites}

#### 7.1 Suites

| Suite id | Components | Signature size | Used by |
| --- | --- | --- | --- |
| `mldsa87+slhdsa-sha2-256s@v1` | ML-DSA-87 (FIPS 204) and SLH-DSA-SHA2-256s (FIPS 205) | 4,627 + 29,792 bytes | Every Guardian-key signature (P105, P107); custody rules whose minimum requires it; the TUF `root` role (P106) |
| `mldsa87+ed448@v1` | ML-DSA-87 and Ed448 (RFC 8032) | 4,627 + 114 bytes | Participant and node artifacts, handshakes, receipts, online release roles and log checkpoints |

**Inference.** The strong suite pairs a lattice signature with a hash-based
one, so the trust anchor survives a break of either family; it needs no
classical component. The hybrid-with-classical rule of §1 rule 2 governs key
agreement; for these signatures the hedge spans two post-quantum families,
and SLH-DSA rests on hash security alone. Signing SLH-DSA-SHA2-256s takes on
the order of seconds (**Speculation**, to be measured), which suits rare acts
only.

#### 7.2 Composite records

- A record carries `suite`, `key/id` and one value per component, for example
  `{"suite": "mldsa87+ed448@v1", "key/id": "orbiplex:key:uAVUTQ…",
  "mldsa87": "...", "ed448": "..."}`.
- Every component signs the same payload in its pure variant: ML-DSA and
  SLH-DSA per FIPS 204 and FIPS 205, not their pre-hash variants, and Ed448
  per RFC 8032. All three accept a context string of up to 255 bytes, which
  binds the suite id and the artifact's signing domain, so a component
  stripped from one record cannot be replayed as a different suite.
- Verification requires every component. A record missing one is refused;
  there is no fallback to a single algorithm.
- `key/id` is the digest of the key's immutable descriptor (§7.6), which
  covers the suite id and the suite's public key; the suite's registry entry
  fixes the component order and verification rules, so components of
  different keys cannot mix. Records are ordered
  by the bytes of `key/id`.

**Custody suites.** Each custody rule in the root declares `custody/suite`.
The schema fixes minima: the strong suite for `federation-root`, for every
rule held by Guardian keys and for `software-release`, whose keys form the TUF
`root` role. Other rules choose from the list of admitted suites, and a client
refuses a signature below its rule's minimum.

#### 7.3 Keys and identifiers

- ML-DSA-87 keys derive from a 32-byte seed (FIPS 204 internal key
  generation), SLH-DSA-SHA2-256s keys from three 32-byte seeds, and Ed448 keys
  from a 57-byte secret, each under its own P059 purpose from the existing
  root. The mnemonic restores every component.
- **Fact.** `aws-lc-rs` builds ML-DSA keys from seeds
  (`PqdsaKeyPair::from_seed`). SLH-DSA and Ed448 need further implementations;
  the choice is Open Question 8.
- `node-id` is `node:did:obx:u…` over the CID of the node's
  `mldsa87+ed448@v1` descriptor (§7.6). Every consumer of
  `node:did:key:z6Mk...` identifiers (P014, P034, Seed Directory, AD, INAC,
  fixtures) moves to it in one cut-over; historical artifacts keep their
  `did:key` meaning.

#### 7.4 Key-agreement policy

| Policy level (`kem/policy`) | TLS group | Native suite | Behaviour |
| --- | --- | --- | --- |
| `default` | X25519MLKEM768 | `x25519-mlkem768@v1` | General traffic and varied clients |
| `prefer-cat5` | SecP384r1MLKEM1024 offered first, X25519MLKEM768 also offered | `p384-mlkem1024@v1`, falling back to `x25519-mlkem768@v1` | Controlled nodes when both ends support the profile; key share only for the preferred group, HelloRetryRequest otherwise. Migration and compatibility only: no category-5 guarantee |
| `require-cat5` | SecP384r1MLKEM1024 only | `p384-mlkem1024@v1` only | Where policy demands a category-5 component; refusal `kem-policy-unsatisfied`, never a fallback to 768 |

Rules:

1. **Controlled nodes** are declared as data in the operator's local policy.
   By default, nodes bound to the same operator (`node-operator-binding.v1`)
   use `prefer-cat5`.
2. **Server side.** A TLS server selects the group before it sees the peer's
   certificate. A per-peer requirement is therefore checked after the
   handshake against the negotiated group, and a mismatch closes the
   connection with the typed refusal. A per-listener or per-surface
   requirement applies directly.
3. **Recording.** The negotiated group and native suite enter the session
   trace and diagnostics, and the signed peer handshake covers the negotiated
   group, so a downgraded carrier is detected (§4).
4. **Federation floors.** A federation can require category 5 on chosen
   surfaces with a `transport-allowed` or `alg-allowed` floor (P106 §5.2).
5. **External servers.** Servers outside Orbiplex get a hybrid group first
   and an X25519 fallback, recorded in the trace.
6. **Component order.** `p384-mlkem1024@v1` follows the component order of
   SecP384r1MLKEM1024 in RFC 10024, as `x25519-mlkem768@v1` follows
   X25519MLKEM768. **Assumption.** In the NIST-curve groups the ECDH share
   comes first; to be checked against the RFC.

| Group | Client share | Server share |
| --- | --- | --- |
| X25519MLKEM768 | 1,216 bytes | 1,120 bytes |
| SecP384r1MLKEM1024 | 1,665 bytes | 1,665 bytes |

**Fact.** `aws-lc-rs` 1.18.1 exposes ML-KEM-768 in `kem`. **Speculation.**
Whether its `rustls` provider offers SecP384r1MLKEM1024 is unverified. Native
`p384-mlkem1024@v1` needs ML-KEM-1024 from the RustCrypto backend and a P-384
implementation.

#### 7.5 TLS profiles

| Profile | Certificate and handshake signature | Key agreement | Cipher suites | Guarantee |
| --- | --- | --- | --- | --- |
| Public HTTPS and public `wss://` | WebPKI ECDSA P-256; P-384 where a larger classical margin is wanted | `default` | `TLS_AES_256_GCM_SHA384`, then `TLS_CHACHA20_POLY1305_SHA256` | Hybrid confidentiality; classical authentication |
| Node-to-node carrier (P014) | Endpoint certificate; ML-DSA-87 once libraries allow | `default`; `prefer-cat5` between controlled nodes | As above | Identity and end-to-end protection come from the peer handshake |
| `private-classical-auth` (interim) | ECDSA P-384, both sides, separate TLS keys | per `kem/policy` | `TLS_AES_256_GCM_SHA384` only | Post-quantum confidentiality; explicitly no post-quantum authentication |
| `private-cat5` | ML-DSA-87 in the certificate key and in `CertificateVerify`, both sides; deployment-local trust path; separate TLS keys | SecP384r1MLKEM1024 only | `TLS_AES_256_GCM_SHA384` only | Post-quantum confidentiality and authentication |

Rules:

1. **TLS 1.3 only** between Orbiplex nodes. The hybrid groups exist only in
   TLS 1.3.
2. **No 0-RTT.** Orbiplex nodes never send or accept early data, on any
   surface. **Fact.** RFC 8446 §8 states that 0-RTT data is not protected
   against replay across connections. Content-level replay protection
   remains a separate matter and already exists: acceptance per
   specification digest, compare-and-swap, monotonic `pack_version` and one
   counted ballot per unit. Refusing early data is defence in depth. P014
   already assumes a fresh transport and handshake instead of resumption.
3. **No 128-bit suite where Orbiplex controls the choice.**
   `TLS_AES_128_GCM_SHA256` is neither offered nor accepted between Orbiplex
   nodes or on endpoints Orbiplex terminates, following the 256-bit invariant
   (§1 rule 4). RFC 8446 §9.1 requires implementing that suite, not
   negotiating it. `TLS_CHACHA20_POLY1305_SHA256` also uses a 256-bit key and
   suits hardware without AES acceleration on public and carrier profiles.
   Outbound connections to external servers offer AES-128-GCM last, as a
   recorded fallback like X25519 (§7.4 rule 5).
4. **A requirement is enforced; a preference guarantees nothing.** A profile
   that requires post-quantum protection enforces it when accepting the
   connection: offered groups, `signature_algorithms` and
   `signature_algorithms_cert` contain only the required algorithms, with no
   classical variant for the same identity. The session trace records whether
   the profile was met, and any policy that depends on post-quantum
   protection checks that record, never a preference. `prefer-cat5` and a
   preference for ML-DSA serve migration and compatibility.
5. **Profile pinning.** Once a peer identity has completed a handshake under a
   profile that requires post-quantum protection, the node pins that profile
   to the identity and refuses any later classical handshake for it.
   Otherwise an attacker could downgrade the connection by posing as an older
   client. Pins also come from policy, such as an operator relation or a
   federation floor. Removing a pin is an explicit, recorded operator act.
6. **Identity stays in the peer handshake.** Between Orbiplex nodes, TLS
   authenticates the endpoint only (P014). Node identity and end-to-end
   confidentiality come from the signed peer handshake and `session-v2`,
   which use the composite node key and a hybrid KEM. ML-DSA certificates on
   the carrier add defence in depth, not identity.
7. **Private mTLS** serves controlled nodes' services that run no peer
   handshake, such as private HTTP APIs. There TLS is the authentication, so:
   - the certificate key is a dedicated TLS key role (P038) derived under its
     own P059 purpose, never a component of the node identity key;
   - the trust path stays deployment-local (P014): an operator CA whose key
     is kept offline, or pinned leaf keys bound to `node-id` by a
     composite-signed record;
   - leaf certificates are short-lived and rotate automatically.

   **Inference.** Pure ML-DSA-87 here departs from the composite rule for
   artifacts. That is acceptable because TLS signatures are verified live, so
   recorded traffic gives a future forger nothing, and key agreement stays
   hybrid. **Speculation.** Support in `rustls` and `webpki` for ML-DSA
   certificates and the TLS 1.3 ML-DSA signature schemes is unverified.
   Until it exists, `private-cat5` is unavailable rather than degraded: a
   service that requires it does not start. `private-classical-auth` is a
   separate profile, labelled as giving no post-quantum authentication.
8. **Assumption.** `private-cat5` corresponds to the NSA CNSA 2.0 parameters
   (ML-KEM-1024, ML-DSA-87, AES-256, SHA-384) plus a P-384 hybrid component.
   This is from memory and is to be checked against the CNSA 2.0 advisory
   before any document cites it.

#### 7.6 Key descriptors and key identifiers (2026-11-29) {#key-descriptors}

An ML-DSA-87 public key has 2,592 bytes, and every suite containing ML-DSA
inherits that size. `did:key` carries the raw public key, so such an
identifier would run to several kilobytes. SLH-DSA-SHA2-256s is different: its
public key has 64 bytes, and its size lies in the signatures. Identifiers
therefore become digests of an immutable key descriptor, and the descriptor
travels separately. The `key_id` format below is decided; descriptor field
names stay illustrative until P104-016 freezes them.

```text
block     = UTF8(JCS(["orbiplex/key-descriptor/v1", descriptor]))
digest    = SHA2-512(block)
cid_bytes = 0x01 || 0x55 || 0x13 || 0x40 || digest
key_id    = "orbiplex:key:u" || BASE64URL_NO_PADDING(cid_bytes)
```

`JCS` is the named profile `orbiplex-canonical-json-jcs-v1`, and `||`
concatenates bytes or text, as the line requires. Example:
`orbiplex:key:uAVUTQ…`, 105 ASCII characters in full.

| Element | Value | Meaning |
| --- | --- | --- |
| Application prefix | `orbiplex:key:` | Key-descriptor identifier in the Orbiplex format |
| Multibase prefix | `u` | Base64url without padding |
| CID version | `0x01` | CIDv1 |
| Content codec | `0x55` | `raw`: the exact bytes; this profile fixes them as canonical JCS |
| Hash function | `0x13` | SHA2-512 |
| Digest length | `0x40` | 64 bytes |
| Digest | 64 bytes | SHA-512 of the block's exact bytes |

**Fact.** The [CID specification](https://specs.ipfs.tech/cid/) defines the
CIDv1 layout. The
[multicodec table](https://raw.githubusercontent.com/multiformats/multicodec/master/table.csv)
assigns `0x55` to `raw`, with status permanent, and `0x13` to `sha2-512`; it
lists `json-jcs` (`0xb601`) as a draft. CID fields are minimal unsigned
varints; every value in this profile fits in one byte. The binary CID has 68
bytes, its base64url form 91 characters, 92 with `u`, and 105 with
`orbiplex:key:`. `orbiplex:key:` is a proposed application namespace, not a
registered URI scheme.

**Descriptor contents.** The domain tag `"orbiplex/key-descriptor/v1"`
carries the schema version; the descriptor itself has two fields:

```json
{"suite": "mldsa87+ed448@v1",
 "public-key": "<base64url without padding of 2,649 bytes>"}
```

- `suite` is one exact id from the closed suite registry below, never an
  alias.
- `public-key` holds the suite's single public-key encoding. The registry
  entry fixes the components, their order, the key length, the validation
  and the signature algorithm, including that every component of a composite
  must verify. No field selects `raw`, `spki` or `pem`, and no component
  repeats its algorithm, length or position.

For `mldsa87+ed448@v1` the digest binds both component keys and their
interpretation. Hashing only the classical part would leave the post-quantum
part outside the binding.

**Component encodings.** *Raw* means the encoding a standard defines, never
whatever a library exports under that name:

| Algorithm | Public-key encoding | Bytes | base64url characters |
| --- | --- | ---: | ---: |
| ML-DSA-87 | `pkEncode(ρ, t1)`, FIPS 204 Algorithm 22 | 2,592 | 3,456 |
| SLH-DSA-SHA2-256s | `PK.seed ‖ PK.root`, 32 bytes each (FIPS 205; RFC 9909) | 64 | 86 |
| SLH-DSA-SHAKE-256s | `PK.seed ‖ PK.root`, 32 bytes each (FIPS 205; RFC 9909) | 64 | 86 |
| Ed25519 | Encoded public point, RFC 8032 §5.1.2 | 32 | 43 |
| Ed448 | Encoded public point, RFC 8032 §5.2.2 | 57 | 76 |

**Suite registry.** Each entry is closed and fixes the suite id, standard and
parameter set, key encoding, exact key length, component order, validation
rules and signature algorithm with its encoding:

| Suite | Public key | Bytes | Signature |
| --- | --- | ---: | --- |
| `mldsa87+ed448@v1` | `pk_ML-DSA-87 ‖ pk_Ed448`, encoded as in RFC 10073 §4 and §4.1 | 2,649 | The Orbiplex mechanism of §7.2 |
| `mldsa87+slhdsa-sha2-256s@v1` | `pk_ML-DSA-87 ‖ PK.seed ‖ PK.root` | 2,656 | The Orbiplex mechanism of §7.2 |

- **Scope of the RFC reference (decided 2026-11-29).** `mldsa87+ed448@v1`
  names the Orbiplex signing and verification mechanism of §7.2. Its
  definition refers to [RFC 10073](https://www.rfc-editor.org/rfc/rfc10073.html)
  only for the public-key encoding: the concatenation of §4.1 over the
  component encodings of §4. Documents say "public-key encoding as in
  RFC 10073 §4.1", never "RFC 10073 suite", which would claim a much wider
  conformance. RFC 10073 defines its own message preparation, prehash, labels
  and contexts for `id-MLDSA87-Ed448-SHAKE256`; this suite does not use them.
- **The suite selects the mechanism.** A verifier applies the rules of the
  suite named in the descriptor. A matching key layout is never a reason to
  try the RFC 10073 mechanism, nor a fallback after a failed verification.
- **Documentation, not migration.** The reference describes the byte layout
  this registry already fixed; it changes no hashed representation. Any later
  change to a suite's hashed representation needs an explicit migration of
  the descriptor format, even if the signature mechanism stays the same.
- **Fact.** OpenPGP orders the same pair the other way, Ed448 first
  ([RFC 9980](https://www.rfc-editor.org/rfc/rfc9980.html)). A suite id
  must therefore name one exact contract, not a list of algorithms.
- RFC 10073 defines no composite with SLH-DSA, so the strong suite stays an
  Orbiplex definition. Its components use FIPS 204 and FIPS 205 encodings in
  a fixed order with known lengths, so the block needs no markers or length
  fields.
- **An algorithm is never inferred from length.** SLH-DSA-SHA2-256s and
  SLH-DSA-SHAKE-256s have keys of the same size and layout. The pure or
  prehash variant is likewise fixed by the suite, never chosen by whichever
  check happens to pass.

**Validation order:**

1. The suite is supported.
2. Strict base64url decoding, with the canonical form confirmed.
3. The exact byte length.
4. Decoding of each component under its algorithm's rules.
5. Any further constraints of the profile.
6. Signature verification uses that same validated representation.

For Ed25519 and Ed448, length does not confirm a valid point: the decoder
follows RFC 8032, refusing non-canonical coordinates and encodings from which
no point can be recovered; for Ed448, the low seven bits of the last byte of
the public-key encoding must be zero. Checks for the neutral point, small
order or subgroup membership are explicit requirements of the profile
(P104-016), not accidents of the library. For ML-DSA, FIPS 204 states that
`pkDecode` yields coefficients in range; there is no on-curve analogue. No
valid encoding proves possession of the private key.

**SPKI is an import format.** **Inference.** For the composite above, SPKI
with its OID and no parameters takes 2,670 bytes, only 21 more than raw. The
argument for raw is the simpler interpretation path without ASN.1 parsing in
this contract. An import adapter checks the SPKI algorithm identifier and
parameters against an explicit table that maps each OID to the one suite it
denotes, extracts the standard raw bytes and builds the canonical descriptor.
An imported SPKI and directly supplied raw bytes then yield the same
descriptor and `key_id` only when both denote the same suite. An OID keeps
its meaning: `id-MLDSA87-Ed448-SHAKE256` denotes the RFC 10073 algorithm, so
a key imported with it is never labelled `mldsa87+ed448@v1`. Stripping the
wrapper does not license a new label; without a matching suite, the import is
refused.

**Rules:**

1. **Immutable.** The descriptor holds no endpoint, name, role or membership,
   for example in a Guardian circle. Those live in separate signed documents,
   so a change of network address never changes `key_id`.
2. **One canonical JCS block, under a named profile.** The block is the
   UTF-8 form of the whole pair `["orbiplex/key-descriptor/v1", descriptor]`
   canonicalized by `orbiplex-canonical-json-jcs-v1`, implemented as
   `node:canonical-json::CanonicalJsonProfile::JcsV1` ([P069](069-corpus.md)).
   The profile is named exactly, because Agora also uses
   `jcs-nfc-sha256-base64url` ([P035](035-agora-topic-addressed-record-relay.md)).
   The domain tag and version lie inside the hashed data. After checking the
   CID, the verifier checks the block's domain tag, schema, canonical form
   and keys: a valid CID confirms the content, and the profile fixes its
   interpretation.
3. **Two delivery contracts.** Each message states which one it uses:
   - **bytes by CID:** the Seed Directory or a cache returns the exact
     canonical bytes; the receiver checks their hash, then the profile;
   - **a JSON value:** an artifact or API message embeds the descriptor; the
     receiver parses it strictly, validates it, rebuilds the canonical block
     and computes the CID. Verification and later use of the key rely on that
     same validated interpretation.
4. **Closed descriptor schema.** These constraints belong to the schema; the
   shared canonicalizer keeps its existing contract:
   - field names and algorithm ids are ASCII, exactly as the schema defines
     them;
   - `public-key` is base64url without `=`, over the suite's key bytes, with
     checks of the alphabet, the decoded length, the binary key format and
     identical re-encoding; the field carries no multibase prefix, since the
     schema fixes its encoding;
   - one binary key format per suite: the standard raw encodings listed
     above, never SPKI;
   - only strings, objects, arrays and small integers; no floating-point
     numbers, which avoids JCS's IEEE-754 number model;
   - unknown fields are refused, and duplicate names are refused while
     parsing, before an object becomes a map that would hide them (I-JSON,
     RFC 7493);
   - no defaults are added, no algorithm names normalized and no keys
     repaired;
   - display names, endpoints and current permissions live in separate
     documents.

   For `mldsa87+ed448@v1`, the keys alone take 2,649 bytes, or 3,532
   base64url characters: 883 more before any structure. The digest length
   does not change, and for a descriptor fetched once and then cached the
   cost is acceptable.
5. **SHA-512 in full** for this high-assurance profile. Sixty-four bytes cost
   little, and the margin covers collision resistance too. **Inference.**
   SHA-256 stays a useful fingerprint: finding a key for a fixed digest and
   finding any collision are different requirements, which NIST treats
   separately.
6. **CIDv1 with `raw` rather than an own envelope.** A bare
   `version || multihash` would be one byte shorter. CIDv1 adds the content
   codec and reuses existing parsers and tools. `raw` is permanent in the
   multicodec table; `json-jcs` is a draft and would lengthen the identifier
   to 108 characters. Profile v1 admits exactly one codec, because the codec
   is part of the CID and changes its value. A CID implies no IPFS
   publication; descriptors travel by Seed Directory, direct exchange, cache
   and artifacts, as the protocol decides.
7. **One canonical text form: `u`.** Identifiers are mostly sent, copied and
   stored by programs, so base64url wins. Comparisons and database indexes
   must therefore be case-sensitive. `b` (base32lower, 123 characters with the
   prefix) would be chosen before the freeze only if identifiers had to
   survive case-insensitive environments; `z` (base58btc, 106 characters)
   offers no gain here. An interface may accept another multibase form on
   import and converts it to `u` before storing or signing anything. The
   protocol never admits several equal text forms, so signed documents,
   caches and comparisons need no aliases.
8. **Parser rules:**
   - the exact prefix and an ASCII alphabet;
   - canonical `u`, with no `=`, whitespace or characters outside the
     alphabet;
   - minimal varints;
   - the exact digest length and no trailing bytes;
   - explicit refusal of an unsupported version, codec or hash function;
   - the text must equal the canonical re-encoding of the decoded bytes,
     which rules out non-zero unused bits in the last base64 character
     ([RFC 4648 §3.5](https://www.rfc-editor.org/rfc/rfc4648.html#section-3.5)).
9. **Admitted profile:** CIDv1, `raw`, `sha2-512`, a 64-byte digest and a
   known descriptor schema, nothing else. That multihash can name other
   functions does not admit them.
10. **CBOR stays where a family needs it.** The
    [networking signing vectors memo](../20-memos/networking-signing-conformance-vectors.md)
    concerns deterministic CBOR signing inputs for handshakes and node
    advertisements, while Corpus uses JCS: each family picks its format by
    its contract. A family that uses CBOR names its exact profile, because
    RFC 8949 leaves several deterministic variants. A later transport may
    carry descriptor data in another wrapper, but it must rebuild the same
    JCS block; hashing other material would be a new profile with new
    identifiers.
11. **`did:key` is not reused.** Its specification encodes the key type and the
   public-key bytes, so the DID document follows from the DID alone. A digest
   inside `did:key` would change that contract.
12. **Existing identifiers keep their meaning,** including in historical
    artifacts, as P059 key decision 1 already requires for
    `mnemonic -> participant:did:key`. The step from an old `did:key` to the
    descriptor digest of the same key is a deterministic check. A step to new
    post-quantum keys needs an authorized migration or continuity proof.
13. **Key agreement is separate.** ML-KEM and other key-agreement keys are
    authorized in separate signed records and rotate without changing the
    identity anchor, as DID Core separates verification relationships.
14. **Nym privacy.** A key digest is still a stable, correlatable identifier.
    Nyms and routing identities keep separate descriptors and distribution
    scopes; no public catalogue may become a map from a participant to its
    pseudonyms.
15. **Self-contained artifacts carry full verification material:** root packs
    (each authorized custody key's descriptor), decision bundles, accession
    and enrollment records, and portable, archival or high-stakes artifacts.
    Their later verification must not depend on a catalogue being available.
    This follows the
    [P032 shared verification contract](032-key-delegation-passports.md#shared-verification-operations):
    bounded exact evidence, no silent lookup, and carried material never
    supplies its own expected authority.

**Versioning.** Three things change independently:

| What | Where | Changes when |
| --- | --- | --- |
| Container format | CID version, now `0x01` | The CID format itself changes |
| Descriptor schema | `"orbiplex/key-descriptor/v1"` inside the hashed block | The contract for interpreting a descriptor changes |
| Cryptographic suite | A field inside the descriptor | Another algorithm or composite is used |

Key rotation bumps no version: a new descriptor gives a new digest and a new
`key_id` under CID version 1. A move between two suites that the schema
already admits needs no schema change either.

**Narrow DID method.** Orbiplex protocols and libraries keep DID as their
interface, so a narrow, static DID method is defined over the same CID:
`did:obx:uAVUTQ…`, whose suffix is the same canonical CID text. The two
forms map one to one. **Inference.** Role-prefixed identifiers keep their
grammar: `node:did:obx:u…` and `participant:did:obx:u…`, as
`node:did:key:` and `participant:did:key:` do today.
[P108](108-did-obx-method.md) is the method specification for external
readers, with its ABNF, DID document, JSON-LD context, security and privacy
considerations and test vectors.

| Operation | Behaviour |
| --- | --- |
| Create | Build the descriptor locally and compute the identifier |
| Resolve | Obtain the block from context, cache, peer or catalogue; check the CID and schema; derive the DID document deterministically |
| Update | Unsupported; a new key yields a new DID |
| Deactivate | Unsupported in this static method; permission status lives in separate signed documents |
| Proof of control | A signature or authentication protocol with the key from the descriptor |

- **Fact.** [DID Core](https://www.w3.org/TR/did/) requires a method
  specification to define its syntax, operations, resolution, and security
  and privacy considerations; `did:<name>:<hash>` alone is no method.
- The DID document follows deterministically from the hashed data and the
  method's rules. No catalogue may add authentication keys or permissions to
  it; mutable endpoints and delegations live elsewhere under their own
  authorization.
- A composite keeps its AND semantics. Listing ML-DSA and Ed448 as two
  separate verification methods would not oblige anyone to check both
  signatures. The DID document therefore has one verification method of the
  Orbiplex type `OrbiplexKeyDescriptor`, which carries the whole descriptor
  (accepted 2026-11-29; P108 §6). A DID resolver alone still gives no
  cryptographic interoperability: the verifier must implement §7.2.
- **Name: `did:obx`** (selected 2026-11-29 under the project owner's
  delegation; replaces `did:opx`, decided earlier the same day).
  **Fact.** `did:orb` is a registered method maintained by TrustBloc, so the
  name in the
  [identity layering memo](../20-memos/node-identity-layering-and-upgrade-path.md)
  is unavailable. A screen on 2026-11-29 found `did:opx` used as an invalid
  near-miss of the registered `did:op` method in Ocean Protocol's tests, and
  several software marks and tokens named OPX. Neither name was in the W3C
  registry. The screen and its limits are recorded in
  [P108](108-did-obx-method.md#name-screen-2026-11-29).

**Existing methods considered.** As reported in the design discussion of
2026-11-29; each needs checking against its specification before citing:

| Method | What fits | Limit |
| --- | --- | --- |
| `did:peer:4` | Short hash form and long form with the document, close to first-contact exchange | Fixes SHA-256 and base58btc; static, designed for peer relationships |
| `did:vh` | Location-independent identifier, verifiable history, rotation | The current Editors' Draft has no post-quantum profile; `did:vh:1.0` requires SHA-256 and `eddsa-jcs-2022` |
| `did:webvh` | Published history and update specification | The domain is part of the identifier; v1.0 also requires SHA-256 and `eddsa-jcs-2022` |
| `did:scid` | General model of self-certifying identifiers, location separate from identifier | Working Draft; the registry of concrete formats is still open |

`did:peer:4` is a good construction pattern, but swapping its SHA-256 for
SHA-512 would break conformance with that method. For a later persistent
identity with rotation, contributing a post-quantum profile to `did:vh` or
the `did:scid` family comes first. Their mandatory log cryptography is still
classical, and post-quantum keys inside a document do not secure the
mechanism that authorizes its updates.

**Layers.** The current split between an atomic, self-verifiable key anchor
and a later identity-continuity layer, described in the
[identity layering memo](../20-memos/node-identity-layering-and-upgrade-path.md),
stays:

| Element | Identifies | On key rotation |
| --- | --- | --- |
| `key_id = H(key_descriptor)` | One key or composite suite | A new `key_id` |
| Optional persistent subject identifier | An identity under a declared update policy | May stay the same |
| State identifier | One version of a subject's keys and permissions | A new state |

Only the first row is in scope now. A persistent participant identifier could
later be the digest of an initial document, with later keys authorized by a
signed history. That needs rules for recovery, forked histories and
freshness; the digest of a new key alone establishes no continuity with the
old one.

**First contact.**

1. The verifier knows the expected `key_id`, or takes it from a document it
   already trusts.
2. It obtains the descriptor from the peer, the Seed Directory, a cache or the
   artifact.
3. It checks the format and recomputes the digest.
4. Where the operation needs a permission, it checks a signed statement of
   that permission.
5. A live peer proves possession through the protocol's proof bound to a
   fresh challenge or to the connection transcript.

Sending a public key proves no possession of its secret. When an untrusted
catalogue supplies an identifier, a matching key and a claim such as "this is
Guardian X", a matching digest proves only that the data is consistent. The
binding to Guardian X must come from an accepted root pack, a delegation or
another explicitly adopted source of trust.

**Distribution.** The Seed Directory suits descriptors well: it builds
discovery projections from signed facts, and clients verify for themselves.
Two kinds of data stay apart:

- immutable `key_id → descriptor` entries, which can be cached and replicated
  and are checked by the digest;
- mutable validity and permission statements, which need signatures,
  versions and a freshness policy.

A malicious catalogue can refuse to answer, hide a newer state or return an
older, still validly signed document. The digest defeats substitution under a
known identifier; freshness needs its own rule. First contact means a given
verifier's first contact with a given key: a new client, or one that lost its
cache, must be able to obtain the descriptor again.

## Invariants

- New writes in a `now`-wave format use the hybrid suite; a classical write
  happens only under an explicit, dated, visible legacy permission.
- Symmetric keys are at least 256 bits.
- PQ private keys never leave the signer.
- An unknown algorithm id is refused, never replaced by a default.
- Every composite signature verifies all of its components; a record missing
  one is refused.
- No negotiated key agreement falls below its policy level; `require-cat5`
  never falls back.
- A signature below its custody rule's suite minimum is refused.
- Orbiplex nodes never send or accept TLS early data.
- A connection under a post-quantum-required profile, or to an identity
  pinned to one, never completes with a classical variant.
- A `key_id` covers every component key and the verification profile; a
  digest never replaces the key inside `did:key`, and existing `did:key`
  identifiers keep their meaning.

## Trade-offs

### Decision record

- **Options considered.** (A) Wait until 2030. (B) Pure PQ now. (C) Hybrid
  confidentiality now, signatures after published composite profiles. (D) Wait
  for X-Wing or HPKE with ML-KEM to become RFCs.
- **Decision.** (C). (A) leaves stored ciphertext exposed while the recording
  clock runs. (B) bets on young implementations without a classical floor. (D)
  delays the stored formats that matter most; versioned ids keep a later switch
  to a published hybrid KEM cheap.
- **Consequences.** Short term: larger envelopes, one new primitive, signer
  work and dual-read windows. Long term: one agility mechanism serves every
  later algorithm change.
- **Revision (`2026-11-29`).** Options: keep waiting for the LAMPS
  composite RFC with ML-DSA-65 + Ed25519; adopt Orbiplex composite suites
  now. Decision (project owner): composite suites now, as in §7, a new
  `node-id`, and three key-agreement policy levels. Consequences: larger
  signatures (about 34 KB for the strong suite, 4.7 KB for the standard one),
  an own composite format to document with vectors, new SLH-DSA, Ed448 and
  P-384 implementations, and one identifier cut-over before any production
  release. The signature part of decision (C) is replaced; its
  confidentiality part stands.
- **Identifiers (`2026-11-29`).** Options: `did:key` with a composite
  multicodec; Ed25519 `did:key` plus a binding record; digests of immutable
  key descriptors. Decision (project owner): descriptor digests with SHA-512
  (§7.6); `did:key` keeps its meaning and is not reused for digests.
  Consequences: identifiers stay short and self-verifiable against a
  supplied descriptor; descriptors must travel by first contact, Seed
  Directory, cache or inside self-contained artifacts; freshness of mutable
  statements needs its own policy.
- **Key identifier format (`2026-11-29`).** Options: an own
  `version || multihash` envelope; CIDv1 with `raw`, `json-jcs` or
  `dag-cbor`; multibase `u`, `b` or `z`; JCS or deterministic CBOR for the
  block; an existing DID method (`did:peer:4`, `did:vh`, `did:webvh`,
  `did:scid`) or a narrow own method. Decision (project owner): a JCS block
  under `orbiplex-canonical-json-jcs-v1`, CIDv1 with `raw` and `sha2-512`,
  one canonical text form in multibase `u` behind `orbiplex:key:`, and a
  narrow static DID method `did:opx` over the same CID. DAG-CBOR was first
  chosen and then withdrawn the same day. Consequences: 105-character
  identifiers; the existing canonicalizer and its vectors; descriptors about
  a third larger than binary ones; case-sensitive comparison everywhere; a
  method specification to write.
- **DID method name (`2026-11-29`).** Replaces the name in the decision
  above: `did:obx` instead of `did:opx`, selected under the project owner's
  delegation after a collision screen. The method specification and its
  decisions D1–D8 are [P108](108-did-obx-method.md#decision-record).
- **Key encodings (`2026-11-29`).** Options: standard raw encodings or SPKI
  in the descriptor; one field or per-component fields. Decision (project
  owner): standard raw encodings, exactly one per suite, in a single
  `public-key` field, with a closed suite registry; SPKI only as an import
  format. Consequences: no ASN.1 in the identity contract; the suite id
  alone fixes the interpretation of the key bytes.
- **Scope of RFC 10073 (`2026-11-29`).** Options: adopt
  `id-MLDSA87-Ed448-SHAKE256` in full; keep the Orbiplex mechanism and refer
  to the RFC for the key encoding only. Decision (project owner): the latter.
  `mldsa87+ed448@v1` keeps its mechanism; its key encoding follows RFC 10073
  §4.1; verifiers select the mechanism by suite; SPKI with the RFC's OID is
  never relabelled. Consequences: one signature construction for both
  suites today; a full migration later needs fresh keys and new
  `key_id`s (Open Question 12).
- **TLS profiles (`2026-11-29`).** Decision (project owner): no 0-RTT on any
  surface; post-quantum requirements enforced at acceptance and pinned per
  peer identity; `private-cat5` as the high-margin private profile;
  `private-classical-auth` as a separately labelled interim profile.
- **ML-KEM backend (`2026-11-28`).** Options: `aws-lc-rs` alone (no safe
  seed-based generation; unsafe FFI is forbidden), two backends (`aws-lc-rs`
  for random keys, RustCrypto for derived ones), or RustCrypto `ml-kem` alone.
  Decision: RustCrypto `ml-kem` alone. One primitive keeps one implementation,
  seeds replace expanded keys at rest, and P059 derivation needs no workaround;
  the cost is one new pinned dependency.

### Further trade-offs

Sizes grow: an ML-KEM-768 encapsulation key is 1,184 bytes and a ciphertext
1,088 bytes; an X25519MLKEM768 TLS client share is 1,216 bytes. An ML-DSA-65
public key is 1,952 bytes and a signature 3,309 bytes, so signature migration
costs far more space than key agreement. Under the revised suites (§7.1), an
ML-DSA-87 public key is 2,592 bytes and a signature 4,627 bytes, and an
SLH-DSA-SHA2-256s signature is 29,792 bytes. `aws-lc-rs` is already present and
FIPS-oriented but is C and assembly. RustCrypto `ml-kem` is pure Rust and adds a
dependency, but it is the only safe route to seed-derived ML-KEM keys and lets
the signer store 64-byte seeds instead of 2,400-byte expanded keys. Keeping the
primitive behind `node:crypto` lets the backend change without touching
formats.

## Failure Modes and Mitigations

| Failure | Required behavior |
| --- | --- |
| ML-KEM implementation or cryptanalytic break | Hybrid keeps X25519 strength; suite id allows replacement |
| X25519 break by a quantum computer | ML-KEM component keeps recorded `now`-wave data confidential |
| Hybrid offer stripped between Orbiplex nodes | Signed supported-suite list detects it; Orbiplex-to-Orbiplex TLS refuses classical groups |
| Peer without a PQ key binding | Refuse new `now`-wave writes after the dated cutoff; before it, write v1 only under visible legacy permission |
| Binding forged after Ed25519 falls | Bindings are anchored before use; unanchored bindings are not trusted for new writes |
| Data already sealed under v1 | Cannot be fixed retroactively; re-seal where Orbiplex controls storage, expire v1 items where retention allows, state the residual exposure |
| Envelope exceeds relay or homeserver limits | Measure in P104-005/006; cap recipients per vault entry; refuse with a typed reason |
| Backend API churn | Wrapped in `node:crypto`; known-answer and negative vectors guard behavior |
| Provider initialization order selects `ring` | Provider installed at process start; production graph checked for `ring` as a TLS provider |
| One component of a composite signature stripped or swapped | Every component required; suite and domain bound in the context string; `key/id` covers all public keys |
| Key agreement negotiated below its policy level | Post-handshake check against the peer's class; `require-cat5` offers no other group; typed refusal |
| Attacker poses as an older client to downgrade a pinned peer | Profile pinned per identity; classical handshake refused |
| Replayed TLS early data repeats an operation | Early data refused; content-level replay protection independent of TLS |
| Catalogue substitutes a key under a known identifier | Digest of the descriptor recomputed on receipt |
| Catalogue withholds or serves stale signed status | Freshness policy for mutable statements; several sources; status age shown |
| Catalogue claims a role for a valid key | Role bindings accepted only from a root pack, delegation or other adopted trust source |

## Open Questions

1. **Seed-deterministic PQ keys — resolved on `2026-11-28`.** `aws-lc-rs`
   derives ML-DSA keys from seeds but not ML-KEM keys; RustCrypto `ml-kem` is
   the single ML-KEM backend (section 3 and the decision record).
2. **Distribution of PQ public keys.** Default: a separate signed binding
   record referenced from the advertisement, keeping `node-advertisement.v1`
   lean as P014 requires.
3. **Legacy cutoff.** Default: a dated cutoff after which `now`-wave formats
   refuse classical writes; before it, status shows `classical-exposure`.
4. **Mailbox AEAD.** Default: keep AES-256-GCM; switching to
   XChaCha20-Poly1305 is orthogonal and recorded in S023 if chosen.
5. **Composite signature profile — resolved on `2026-11-29`.** Replaced by
   the suites of §7.
6. **Participant identifiers — resolved on `2026-11-29`.** Participant and
   node identifiers are digests of immutable key descriptors (§7.6).
7. **Identifier encoding — resolved on `2026-11-29`.** A CIDv1 profile
   (`raw`, `sha2-512`) in multibase `u` behind `orbiplex:key:`, plus a narrow
   static DID method over the same CID (§7.6).
8. **SLH-DSA, Ed448 and P-384 implementations.** Which libraries, pinned and
   reviewed like RustCrypto `ml-kem`, serve the new components in Rust and in
   the Python ceremony tool?
9. **Descriptor encoding — resolved on `2026-11-29`.** JCS under
   `orbiplex-canonical-json-jcs-v1`, addressed by the CID codec `raw`. A
   DAG-CBOR variant considered the same day was withdrawn before any freeze.
10. **DID method name — resolved on `2026-11-29`.** `did:obx`, replacing
    `did:opx` the same day (P108 D1); registration in the W3C registry
    follows the descriptor freeze (P104-017, P108-003).
11. **Binary key format — resolved on `2026-11-29`.** Standard raw encodings,
    exactly one per suite, in one `public-key` field; SPKI only as an import
    format (§7.6).
12. **Migration to the full RFC 10073 mechanism.** `mldsa87+ed448@v1` stays
    the Orbiplex mechanism (decided 2026-11-29). Whether to move to the full
    RFC 10073 algorithm later needs an assessment of:
    - the differences between §7.2 and the RFC's message preparation,
      prehash, labels, contexts, signing and verification;
    - a new suite id or a new version of the suite;
    - key generation and continuity with existing identities: RFC 10073
      requires fresh component keys and forbids their reuse in other
      contexts or combinations, so a migration issues new keys and never
      relabels key material already used by the current mechanism;
    - historical interpretation of existing signatures, which keep their
      suite.

    The suite is part of the hashed descriptor, so a new suite yields a new
    `key_id` even with identical key bytes.

## Next Actions

Close P104-001 and P104-002 first; they need no new format. Then build the
hybrid KEM and signer operations (P104-003, P104-004) and migrate the two
stored formats (P104-005, P104-006). Session v2 and PQ role keys follow. The
composite signature suites (P104-012), the identifier cut-over (P104-013) and
the key-agreement policy levels (P104-014) run in parallel with them.

## Implementation Recommendations

- Put `x25519-mlkem768@v1` in `node:crypto` beside the existing X25519 KDF,
  reusing its zero-output and empty-material checks; do not add a second
  crypto crate.
- Use the `aws-lc-rs` already in the lock file for TLS and ML-DSA. Add
  RustCrypto `ml-kem` as the single ML-KEM backend (section 3); pin and review
  it in P104-003.
- Extend the P037 signer with `decapsulate`, mirroring `derive_shared_secret`
  and its `DomainTag` policy, rather than giving callers key material.
- Reuse the Sealer registry pattern for suite dispatch and typed refusal.
- Pair every format change with positive, negative and cross-version vectors:
  v1 readable, v2 written, unknown refused.

## Implementation Tracker

All rows are planned. Documentary adoption is not runtime completion.

| ID | Task | Status | Depends on | Acceptance / owners |
| --- | --- | --- | --- | --- |
| P104-001 | Crypto inventory and agility baseline | todo | — | Inventory of every algorithm id with format, primitive, owner and wave; a test fails on an unlisted id constant; IR 8547 dates verified against the report; vector sources chosen. Node crypto owner |
| P104-002 | Hybrid TLS by construction | todo | — | `aws-lc-rs` installed as process provider at daemon and tool start, before any client; `reqwest` no longer falls back to `ring`; Orbiplex-to-Orbiplex TLS requires X25519MLKEM768; external servers get it first with an X25519 fallback; negotiated group in diagnostics; tests against classical-only and hybrid servers; no `ring` TLS provider in the production graph. `network` owner |
| P104-003 | Hybrid KEM primitive `x25519-mlkem768@v1` | todo | P104-001 | Combiner as in section 3; known-answer vectors plus negative cases (zero X25519 output, malformed ciphertext, wrong key length); constant-time comparisons; RustCrypto `ml-kem` pinned and reviewed as the backend behind `node:crypto`, keys stored as 64-byte seeds and cross-checked against `aws-lc-rs` encapsulation. Node crypto owner |
| P104-004 | Signer KEM operations and PQ key binding | todo | P104-003 | ML-KEM keys held by the signer; `decapsulate` under `DomainPolicy`; `pq-key-binding.v1` schema signed by the Ed25519 identity, with rotation and a chosen anchor; publication route decided (OQ2). P037 signer and identity owners |
| P104-005 | AD Matrix mailbox v2 | todo | P104-003, P104-004 | `x25519-mlkem768+a256gcm@v1` written with per-message ephemeral keys; v1 read-only for a dated window; legacy write policy applied (OQ3); size measured against homeserver limits; v1 items expired where AD controls retention. S023 owner |
| P104-006 | Agora vault key wrap v2 | todo | P104-003, P104-004 | `x25519-mlkem768-hkdf-sha256+xchacha20-poly1305@v1` per recipient; v1 read-only; recipient count capped by measured relay limits. S008 owner |
| P104-007 | Peer session v2 | todo | P104-003, P104-004 | 3DH plus ML-KEM-768 bound into HKDF with the transcript; signed supported-suite list; downgrade and mixed-version tests; v1 coexistence window dated. P014 / `network` owner |
| P104-008 | PQ participant, nym and routing role keys | todo | P104-001, P104-003 | New derivation purposes from the existing root; recovery from the mnemonic reproduces PQ keys; vectors. P059 owner |
| P104-009 | ~~Composite signature profile~~ | superseded | P104-001 | Replaced on 2026-11-29 by P104-012: no external gate; suites as in §7 instead of ML-DSA-65 + Ed25519 with an SLH-DSA co-signature |
| P104-010 | Contact PSI exposure bound | todo | — | Transcript retention bounded and documented; exposure recorded in S025; PQ PSI remains a research item. S025 owner |
| P104-012 | Composite signature suites | todo | P104-001 | `mldsa87+slhdsa-sha2-256s@v1` and `mldsa87+ed448@v1`; composite record format, context-string binding, `key/id`, mandatory verification of all components; custody-suite minima; seed derivation of every component; libraries chosen (OQ8); known-answer, negative and cross-implementation vectors shared with the Python ceremony tool. Signer and identity owners |
| P104-016 | Key descriptor contract | todo | P104-012 | Closed descriptor schema (`suite`, `public-key`) and closed suite registry with standard raw encodings, key lengths, component order, validation rules and signature algorithms; explicit identity, small-order and subgroup rules for Ed448 points; SPKI import adapter with an explicit OID-to-suite table, refusing keys whose OID denotes another algorithm (such as RFC 10073 `id-MLDSA87-Ed448-SHAKE256` for `mldsa87+ed448@v1`); block as JCS under `orbiplex-canonical-json-jcs-v1` with the domain tag inside; CIDv1 (`raw`, `sha2-512`, 64-byte digest) in canonical multibase `u` behind `orbiplex:key:`; both delivery contracts; full-path vectors descriptor → JCS bytes → SHA-512 → CID → `key_id` text, added to the existing canonical JSON vectors; negative vectors for duplicate fields, non-canonical base64url in keys and identifiers, wrong key length, unsupported suite, padding, whitespace, non-minimal varints, trailing bytes, non-zero pad bits and foreign codecs or hashes; vectors shared with the Python ceremony tool; deterministic check from an old `did:key` to the descriptor digest of the same key. Identity owner |
| P104-017 | `did:obx` method specification and resolver | todo | P104-016; P108-003 | [P108](108-did-obx-method.md) holds the specification (drafted 2026-11-29; decisions D1–D8 accepted). Implement its parser and deterministic DID document generation. Reproduce every P108 vector in Rust and Python, including the SLH-DSA and ML-KEM public keys and signature S1 that only OpenSSL has produced so far. Test a supplied descriptor, a wrong CID and each refusal vector; a signing verification method requires all components. The public parser accepts a canonical CID without fetching or claiming live authority. Attempt registration in the W3C DID method registry with P108's `registry-entry.json` after P108-002 and P108-003. Identity owner |
| P104-013 | Identifier cut-over | todo | P104-016 | `node-id` and new participant identifiers as descriptor digests; descriptors carried in root packs, decision bundles, accession and enrollment; separate descriptors and distribution scopes for nyms and routing identities; P025 entries for immutable descriptors kept apart from signed mutable status; every consumer, fixture and schema updated in one change before the first production release; historical `did:key` meaning preserved. P014, P034, P025 and identity owners |
| P104-014 | Key-agreement policy levels | todo | P104-002; P104-003 | `kem/policy` levels `default`, `prefer-cat5`, `require-cat5`; SecP384r1MLKEM1024 in TLS; native `p384-mlkem1024@v1`; controlled-node declaration; post-handshake check for per-peer requirements; refusal `kem-policy-unsatisfied`; negotiated group in traces. `network` and Node crypto owners |
| P104-015 | TLS profiles | todo | P104-002 | TLS 1.3 only between nodes; 0-RTT neither sent nor accepted anywhere; `TLS_AES_256_GCM_SHA384` first, `TLS_CHACHA20_POLY1305_SHA256` second on public and carrier profiles, AES-128-GCM refused where Orbiplex controls the choice and offered last outbound to external servers; WebPKI ECDSA on public endpoints; post-quantum requirements enforced at acceptance, recorded in the trace and pinned per peer identity; `private-classical-auth` and `private-cat5` with dedicated TLS keys and a deployment-local trust path; `private-cat5` refuses to start until ML-DSA-87 support is verified. `network` owner |
| P104-011 | Convergence review and closeout | todo | P104-002, P104-005, P104-006, P104-007 | Inventory shows every `now`-wave row on hybrid suites; legacy windows dated and visible; residual v1 exposure stated. Node crypto owner |

P104-001 through P104-006 form the first slice. P104-009 cannot start before
its external gate, and no row claims compliance with a regulatory deadline.
