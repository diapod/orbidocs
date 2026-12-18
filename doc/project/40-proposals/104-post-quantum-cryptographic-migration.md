# Proposal 104: Post-Quantum Cryptographic Migration and Algorithm Agility

Status: **Proposed (Draft)**. Date: **2026-11-28**. Revised: **2026-11-29**
(native X-Wing and MLKEM1024-P384, composite signatures, new `node-id`,
key-agreement policy levels, mailbox
guarantees, recovery per role, and the canonicalization of signed and
content-addressed JSON in P104-001 and P104-022–024).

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

Orbiplex-native protocols currently use X25519 for key agreement, Ed25519
for signatures and Ristretto255 for contact PSI. TLS has its own group and
certificate negotiation. Orbiplex's content AEADs use 256-bit keys. A recorded ciphertext
protected by X25519 alone can be decrypted once a cryptographically relevant
quantum computer exists ("harvest now, decrypt later"). Signatures can only be
forged after such a machine exists, but long-lived identity anchors need years of
lead time.

Start with the crypto inventory and measurement at real TLS endpoints.
Stored AD mailbox messages and Agora wraps have the longest exposure and
need family-owned migration paths. Each native envelope family binds its application context in the key
schedule above the KEM. TLS uses the groups standardized by RFC 10024.

**Project-owner decisions, 2026-11-29 (§7).**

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
  without fallback where a policy demands category 5. Section 7.4 maps
  each floor separately to envelope KEMs and P014 static session suites.

The project owner accepted [review decisions R1–R7](#review-decisions-r1-r7)
on 2026-11-29. R1 fixes the layer boundary. The owner selected X-Wing
for native `x25519-mlkem768@v1` and CFRG `MLKEM1024-P384` for native
`p384-mlkem1024@v1`. The owner accepted BoringSSL as the independent
peer for Node's RustCrypto X-Wing and Noble for its RustCrypto P-384 KEM.
The qualification and recovery criteria are specified separately for
[X-Wing](#xwing-freeze) and [MLKEM1024-P384](#mlkem1024-p384).

**Review corrections (2026-11-29).** The sender-ephemeral mailbox flow does
not give forward secrecy against compromise of the recipient; that protection
stays a requirement, designed by AD in P104-018 (§6.1). Mailbox v2 must
authenticate the sender before INAC admission. One signed binding authorizes
a whole key-agreement set (§7.7). Sections 3.1 and 3.3 define the native
KEM byte profiles. Section 7.2 defines the composite signing bytes and §7.3 describes
recovery per role.

P104-001 inventories deployed JSON preimages across Node. The first
canonicalization changes use JCS for Agora and Seed Directory query
attestations (P104-022), Agora record addresses and long-lived author
signatures (P104-023), and the organization custody decision shared with
P076-042 (P104-024). Historical proofs keep their original byte contracts.
The Seed Directory attestation and Agora record formats specify composite
proofs in v2.

`aws-lc-rs`, already in the Node lock file, covers TLS. Its ML-DSA signing API
takes no context string, which §7.2 requires, so P104-012 chooses the ML-DSA
backend for composite records. It offers no safe seed-based ML-KEM key
generation, so RustCrypto `ml-kem` is the single ML-KEM backend for native
protocols (section 3).
This proposal changes no schema, capability or runtime by itself.

[P110](110-dns-independent-federation-bootstrap.md)
uses the descriptor, composite record and query attestation contracts
for an optional bootstrap experiment. Its tracker is independent of
P104-011. The cryptographic migration can close without OpenDHT.

## Context and Problem Statement

Checked on `2026-11-28` against Node `e68457064`.

- **Fact.** TLS uses `rustls` 0.23.46. The `aws-lc-rs` provider's default
  groups contain X25519MLKEM768, placed first when the `prefer-post-quantum`
  feature is enabled, which the current workspace feature graph does. The
  `ring` provider offers no ML-KEM group.
- **Fact.** `network` installs `aws-lc-rs` as the process-default provider
  lazily, on the first peer TLS stream. `reqwest` 0.12 with `rustls-tls` uses
  the process default when one is installed and otherwise `ring`. An HTTPS
  client built on this fallback offers only classical groups, including
  X25519, P-256 and P-384. The selected group depends on the peer. The
  provider configuration alone supplies no observation of a handshake.
- **Fact.** The peer session layer runs a 3DH X25519 schedule (static ×
  ephemeral in both directions plus ephemeral × ephemeral), HKDF-SHA256 with
  info `session-v1`, and ChaCha20-Poly1305. It is forward secret but classical.
- **Fact.** The AD Matrix mailbox suite `node-static-x25519+a256gcm` derives
  its AES-256-GCM key from static-static X25519 between the two node identity
  keys, with a fixed HKDF salt and info. Each node pair has one long-lived key,
  without forward secrecy. Ciphertexts persist on Matrix homeservers.
- **Starting fact.** The Agora Vault v1 schema admits a recipient X25519
  wrap. The former recorded-message producer in
  `node:messaging-service/src/lib.rs` emitted `dev-key-commitment` and
  discarded the content key. The vault API in
  `node:agora-service/src/main.rs` stores and retrieves ciphertext.
  A successful lookup of such a recording cannot demonstrate decryption
  or replication through the public Agora relay.
- **Fact.** Contact PSI blinds candidate elements as Ristretto255 points.
- **Fact.** Both `ed25519` and `ed25519+domain-v1` exist. In
  `node:signer-service/src/engine.rs`, domain wrapping defaults to off.
  Families also define their own signed preimages. At the 2026-11-29
  checkout, 109 canonical schema files declare a JSON Schema
  `properties.alg` (121 declarations), and 60 constrain at least one
  directly to `const: ed25519`. References, other field names and
  suite choices in executable code need separate inspection in P104-001.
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

Checked on `2026-11-29` against Node `97d2a4ff8`:

- **Fact.** The daemon's locked normal/build feature graph enables
  `aws_lc_rs`, `prefer-post-quantum` and `ring` on rustls 0.23.46.
  `bounded-http-fetch-host/Cargo.toml` enables `ring` in normal
  dependencies even though its explicit `ring::default_provider()` call
  is in a test. P104-002 checks features per shipped executable as well as
  the outcome of a real connection.
- **Fact.** `aws-lc-rs` 1.18.1 `PqdsaKeyPair::sign` takes only the message, so
  it signs ML-DSA with an empty context string.
- **Fact.** The `rustls` 0.23.46 `aws-lc-rs` provider offers X25519MLKEM768,
  SecP256r1MLKEM768, MLKEM768 and MLKEM1024 in `kx_group`, but not
  SecP384r1MLKEM1024. `rustls` reports the negotiated group on the connection
  (`negotiated_key_exchange_group`); `reqwest::tls::TlsInfo` exposes only the
  peer certificate.
- **Fact.** The AD mailbox `open` derives its key with the declared sender's
  static key, so a successful open authenticates the sender implicitly. AD
  then passes the returned `sender_node_id` to `admit_inac_frame` and caches
  inline payloads only after admission.
- **Fact.** The session layer derives the peer's static X25519 key from its
  Ed25519 identity key.
- **Fact.** Other consumers already depend on classical keys.
  `node:nym-core/src/sealed.rs` uses X25519 in the versioned issuance
  exchange. The Whisper PEX offer reader in `node:whisper-core/src/pex/offer.rs`
  bounds the entire offer at 4,096 bytes. A single raw ML-DSA-87 signature
  exceeds that limit. P104-001 must inventory both families before a
  change of primitive or node identifier can count as their migration.
- **Fact.** The participant phrase generator produces 12 BIP39 words from 16
  bytes of entropy; the seed contract accepts 12 or 24 words. Node identity
  keys come from 32 random bytes, outside the phrase path. Nym and routing
  seeds are random and live in the encrypted vault (P059 §4).
- **Fact.** The daemon's restore path refuses a root pack above 1,048,576
  bytes (`RESTORE_ROOT_PACK_BYTES`).
- **Fact.** `apply_domain_wrap` of the `ed25519+domain-v1` profile signs a
  32-byte SHA-256 digest of a tagged frame, not the payload itself.

External state:

- **Fact.** FIPS 203, 204 and 205 standardize ML-KEM, ML-DSA and SLH-DSA
  (August 2024).
- **Fact.** RFC 10024 (Proposed Standard, August 2026) defines
  X25519MLKEM768, SecP256r1MLKEM768 and SecP384r1MLKEM1024 for TLS 1.3. In
  X25519MLKEM768 the ML-KEM shared secret precedes the X25519 one.
- **Fact.** NIST published the final IR 8547 in October 2026. It describes
  NIST's transition approach and federal priorities. P104-001 checks the
  scope and dates in the report before any Orbiplex profile cites them.
  [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)
- **Fact.** [RFC 10073](https://www.rfc-editor.org/rfc/rfc10073.html)
  was published in November 2026. The standard Orbiplex signature suite
  adopts its composite key encoding. The signing mechanism is specified
  separately in §7.2.

- **Inference.** Exposure grows with how long recorded ciphertext stays
  valuable and with who can record it. Stored formats held by third parties
  carry the longest exposure. Live transport can be measured immediately.
  Composite authentication and identity work proceeds alongside both.

## Proposed Model / Decision

### 1. Priority rules

1. **Confidentiality first.** Public-key key agreement whose output protects
   data a third party can record moves to a PQ/T hybrid now.
2. **Hybrid key agreement in the first waves.** The classical component guards against
   young PQ implementations and cryptanalysis; the ML-KEM component guards
   against harvest-now-decrypt-later. Pure ML-KEM is a later profile.
3. **Signatures migrate now (revised 2026-11-29).** Formats gain algorithm
   agility, and signatures move to the composite suites of §7. The original
   rule, to wait for a published composite profile, is replaced.
4. **Symmetric protection.** Content AEADs and TLS where Orbiplex controls
   the choice use 256-bit keys. Section 7.5 defines the recorded exception
   for outbound TLS to external servers.
5. **Identity (revised 2026-11-29).** `node-id` and new participant
   identifiers are digests of immutable key descriptors (§7.6). The original
   rule kept `node-id` unchanged; it is replaced because no production release
   exists yet. Existing `did:key` identifiers keep their meaning.

### 2. Migration table

Work marked `now` can begin in this migration. `next` needs the lower-layer
contracts, `later` needs the prerequisite in its row, and `keep` preserves
the existing use. The tracker gives the implementation dependencies.

| Area / owner | Current | Exposure | Wave | Target algorithm or suite |
| --- | --- | --- | --- | --- |
| TLS carriers: peer WSS, seed directory, HTTP fetch, Room WSS / `network` | `aws-lc-rs` offers X25519MLKEM768 first; `reqwest` may fall back to `ring` (classical groups only); no shared hybrid group requirement or negotiated-group readback | Recordable traffic | `now` | Policy levels of §7.4: a permitted hybrid group required between Orbiplex nodes, X25519MLKEM768 by default; SecP384r1MLKEM1024 preferred between controlled nodes and required where policy demands category 5; external servers get a hybrid group first with an X25519 fallback; SecP256r1MLKEM768 only for a FIPS-oriented profile |
| AD Matrix mailbox / S023 | `node-static-x25519+a256gcm`: one static key per node pair, no forward secrecy | Highest: stored on homeservers | `now` | Candidate `x25519-mlkem768+a256gcm@v1` baseline: per-message sender-ephemeral X25519 plus ML-KEM-768 encapsulation to the recipient's bound key-agreement key (§7.7); sender authenticated before INAC admission; recipient forward secrecy is a requirement designed in P104-018 (§6.1) |
| Agora vault key wrap / S008, Messaging | v1 admits an X25519 wrap; the former recorded-message writer emitted `dev-key-commitment` | A party retaining the ciphertext and a recoverable wrap can archive both | `now` | `x25519-mlkem768-hkdf-sha256+xchacha20-poly1305@v1` per recipient. P104-006 adds a recoverable write/read path and tests the legacy commitment outcome |
| Peer session layer / P014, `network` | 3DH X25519, `session-v1`, ChaCha20-Poly1305 | Medium while TLS is hybrid; end-to-end across relays | `next` | P104-007 and P104-026 define the baseline and category-5 session schedules and any suite additions after review. P014 binds the selected profile, contributions and transcript into the session schedule. P104-014 supplies the §7.4 policy floor. |
| Participant, nym and routing DH roles / P059 | Purpose-separated X25519 keys under their respective role roots | Depends on consumer | `next` | Derive one packed X-Wing seed per agreement role from that role's own source and purpose. Nym and routing recovery requires the corresponding per-item seed in the recovery export (§7.3). Keep v1 purposes for historical reads |
| Key-agreement binding / P037, P014 | — | — | `now` (contract) | `key-agreement-binding.v1` (§7.7, formerly `pq-key-binding.v1`): the composite identity key signs the whole key-agreement set (both keys, suite, purpose, subject, generation, validity); `node-id` derives from the composite key (§7.3) |
| Long-lived signatures: identity artifacts, succession, federation root, recovery | Ed25519 | Forgery after a quantum computer; long verification lifetime | `now` | `mldsa87+slhdsa-sha2-256s@v1` for org root quorum and every Guardian-key signature. A new non-root custodian signs C1 under the appointed rule (§7.2). Participant and node artifacts use `mldsa87+ed448@v1` (§7). Replaces the earlier ML-DSA-65 + Ed25519 plan |
| Short-lived signatures: handshakes, receipts, admissions | Ed25519 | Low | `next` | `mldsa87+ed448@v1` with the new `node-id` |
| TLS listener certificates and suites | ECDSA P-256, self-signed (`rcgen` default); default `rustls` suites | Low: endpoint authentication only (P014) | `now` (suites), `later` (certificates) | Profiles of §7.5: WebPKI ECDSA on public endpoints; AES-128-GCM refused where Orbiplex controls the choice; ML-DSA-87 for private mTLS once `rustls`/`webpki` support it |
| Contact PSI / S025 | Ristretto255 blinding | Medium: low-entropy inputs testable from recorded transcripts | `later` | No standardized PQ PSI or OPRF to adopt; bound transcript retention now and revisit |
| Symmetric AEAD at rest and in transit | XChaCha20-Poly1305, ChaCha20-Poly1305, AES-256-GCM, 256-bit keys | Grover leaves about 128-bit strength | `keep` | Unchanged; `aes-256-gcm-siv@v1` stays a reserved optional suite (S005) |
| Query result digests / Agora (S008), Seed Directory (S031) | Both v1 attestations normalize string values before hashing | Distinct code-point sequences in the committed projection can share a digest | `now` (contract) | P104-022 migrates the two query proofs to JcsV1 and SHA-512. Seed Directory signs its v2 attestation with the node's composite key ([§4.1](#query-attestation-digests)) |
| Agora record addresses and long-lived author signatures / P035, S008 | Both v1 preimages normalize string values to NFC. Authors sign with Ed25519. | Retained records, replies and revision chains depend on historical verification | `now` | P104-023 uses JcsV1 for both record preimages and the §7.2 composite proof for new signatures. Original v1 addresses and signatures remain verifiable ([§4.2](#agora-record-canonicalization)) |
| Organization custody decisions / P076, Agora (S008) | V1 uses NFC for the record target and the quorum's signing input | Both admission paths and ceremony tooling must identify the same root rule and exact author envelope | `now` (contract) | One `org-custody-decision.v2` for P104-024 and P076-042 ([§4.3](#agora-custody-decision)) |
| Existing KDF, MAC and hash uses | HKDF-SHA256, HMAC-SHA256, SHA-256, Argon2id, PBKDF2-SHA512 | Depends on use | `keep` | Keep existing purposes. New descriptor CIDs use SHA-512 (§7.6). Each new wire profile fixes its own hash |
| Mnemonic and root derivation / P059 | BIP39 seed after PBKDF2-SHA512; SLIP-0010 for the historical signing branch | Symmetric seed | `keep` | The same participant root supplies separate purposes for the X-Wing seed and the ML-DSA and Ed448 signing components. Restoration per role in §7.3: the phrase alone restores no node key, no nym or routing seed and no rotating key-agreement key; new Guardian keys need a 256-bit source |

### 3. Native hybrid envelope KEMs

The mailbox and vault wraps share the L0 KEM in `node:crypto`. P014 session
v2 reuses component primitives with key material dedicated to session
use. Its proposed schedule consumes three DH terms, an ML-KEM
contribution and an authenticated transcript. P104-007 and P104-026
review the key roles and encapsulation direction before defining any
session descriptors (§7.3, §7.6). The X-Wing and MLKEM1024-P384
combiners and their qualification apply to the envelope KEMs. Each envelope
family binds its application context in §3.2. The earlier formula
`info = context || ct || recipient key refs` left encodings, field
boundaries, order and the kind of reference open, so two correct
implementations could derive different secrets; it is replaced.

#### 3.1 X-Wing KEM contract {#31-kem-contract}

**Selected on 2026-11-29.** Native `x25519-mlkem768@v1` uses X-Wing as
specified in draft revision 11, with the Orbiplex input refusals below.
The published analysis covers this particular combination of X25519 and
ML-KEM-768 as a standalone KEM. The other candidate used HKDF-SHA256 with
salt `UTF8("orbiplex/kem/x25519-mlkem768@v1")`, input `ss_M || ss_X`,
`info = ct || pk` and a 32-byte output. It had
an explicit byte contract but lacked a comparable security analysis for
use outside TLS. R1 assigns the application context to §3.2. P104-018
owns mailbox sender authentication and protection against later compromise
of the recipient. [X-Wing §§4–6](https://www.ietf.org/archive/id/draft-connolly-cfrg-xwing-kem-11.html#section-4)
and [security analysis](https://eprint.iacr.org/2024/039).

The portable private key is a **32-byte packed seed**. Generate it from a
cryptographic RNG for random keys or derive it under the role's versioned
purpose (§7.3). SHAKE256 expands the seed to 96 bytes. The first two
32-byte slices supply the ML-KEM inputs `d` and `z`. The last slice
supplies the X25519 private input. The signer may cache the expanded
components locally. Authorized software backup, export and
import of the private key use the protected packed seed. Import checks
its length and rederives the public key against the expected descriptor.
The backend applies the FIPS 203 §7.3 check on loading the ML-KEM
decapsulation key. Expanded private components never cross an
implementation boundary. [X-Wing §§5.2 and 5.5.1](https://www.ietf.org/archive/id/draft-connolly-cfrg-xwing-kem-11.html#section-5.2)

```text
pk    = pk_M (1184) || pk_X (32)                      1216 bytes
ct    = ct_M (1088) || ct_X (32)                      1120 bytes
label = hex("5c2e2f2f5e5c")                               6 bytes
ss    = SHA3-256(ss_M || ss_X || ct_X || pk_X || label)  32 bytes
```

The family supplies the authorized recipient key (§7.7). Encapsulation
generates fresh randomness for both components. The combiner takes the
exact encoded X25519 public values, including the sender's ephemeral
`ct_X`. The two sides return the same `ss` to the envelope key schedule.

| Outcome | When | Result |
| --- | --- | --- |
| `kem-malformed` | Wrong length of `pk` or `ct`, or the ML-KEM encapsulation key fails the FIPS 203 §7.2 check | Refuse before returning a hybrid secret. |
| `kem-malformed` (Orbiplex profile) | X25519 yields an all-zero shared secret during encapsulation with the recipient's `pk_X` or during decapsulation with the received `ct_X` | Reject on both paths before combining the secrets. Check the result in constant time, including for nonzero, low-order inputs. |
| ML-KEM implicit rejection | A correctly sized `ct_M` fails ML-KEM's internal re-encryption check with a valid X25519 share | L0 returns the combined secret. The caller receives no validity flag. |
| `content-auth-failed` | The envelope AEAD tag fails | The same outward error covers an incorrect derived key and altered authenticated content. |

##### Evidence required for suite freeze {#xwing-freeze}

**Accepted pair and diagnostic (2026-11-29).** The Rust 1.88.0 probe used
RustCrypto `x-wing 0.1.1`, `ml-kem 0.3.4` and `x25519-dalek 3.0.0`.
The crate documents draft-06. P104 uses draft-11 as its conformance target.
The independent peer was BoringSSL at `a003590712db258f80de823b660ee788589c98cf`,
using its standalone X-Wing API. Both reproduced the full `pk`, `ct` and
`ss` for all three draft-11 Appendix C vectors and decapsulated additional
ciphertexts produced by the other peer. Each returned a different secret
after a bit flip in the ML-KEM ciphertext with a valid X25519 share.
BoringSSL refused X25519 inputs `u = 0` and `u = 1` on both paths.
RustCrypto's `DecapsulationKeyRejectNonContrib` refused both on decapsulation.
Its stock encapsulator passed the all-zero DH result to the combiner and
returned a secret for both inputs. These probes ran outside Node.
[RustCrypto source](https://github.com/RustCrypto/KEMs/blob/086c295975026cc9fcecc508f38cdcb9a08d4906/x-wing/src/lib.rs)
and [BoringSSL source](https://github.com/google/boringssl/blob/a003590712db258f80de823b660ee788589c98cf/crypto/xwing/xwing.cc).

**Private L0 sender trial (2026-11-29).** A standalone Rust 1.88.0 sender
built from the same ML-KEM and X25519 crates and `sha3 0.12.0` reproduced
the exact ciphertext and shared secret for all three Appendix C vectors.
Fresh ciphertexts passed between Rust and the pinned BoringSSL peer in
both directions, with `DecapsulationKeyRejectNonContrib` on the Rust
receiver. The sender performed one DH with the recipient in each case.
The combiner ran once per valid vector and zero times across 12 low-order
cases (three vectors × `u = 0, 1` × high bit clear or set). With fixed
coins, flipping the high bit of a valid `pk_X` preserved the ciphertext
and changed the shared secret, as required by the raw `pk_X` input to SHA3.

**Node provider migration (2026-11-29, Node `662844a4fa56`).** The workspace
and standalone ceremony unlock helper now lock `x25519-dalek 3.0.0`. On
Rust 1.88.0 (`aarch64-apple-darwin`), all 45 `crypto` tests, the network
handshake, two signer DH tests, the Whisper PEX regression and all three
unlock-helper tests passed with `--locked --offline`. The daemon passed
`cargo check`. Its normal dependency graph contains one X25519 provider.
The pre-existing curve arithmetic dependencies remain at 4.1.3 and 5.0.0.

Against Node `ee6a8d2e8` with provider 2.0.1, the public X25519 API
matched RFC 7748 §§5.2 and 6.1 and all 518 pinned Wycheproof DH results.
The recipient validator accepted 487 and rejected the same 31 zero results.
Thirteen role, static-key, HKDF and session outputs were byte-identical.
A separate Rust binary linked the migrated `node:crypto`, the private
diagnostic sender and `x-wing 0.1.1` to one `x25519-dalek 3.0.0`.
Rust and the pinned BoringSSL peer matched all three Appendix C vectors
and opened each other's ciphertexts. Each refused 42 low-order inputs on
each KEM path (14 encodings × 3 vectors). The Rust sender used one peer DH
and zero combiner calls per refusal. Both accepted `4` and `p+4` with equal
DH and distinct hybrid secrets. The production L0 adapter, envelope-reader
matrix and role recovery retain the acceptance criteria below.

**Node L0 checkpoint (2026-11-29, Node `0fcac2dff`).** The production
`crypto::xwing` adapter uses the existing X25519 provider and the
strict RustCrypto decapsulator. On Rust 1.88.0, all three Appendix C vectors
matched through Node. A fresh build of the pinned BoringSSL peer matched
the vectors, exchanged fresh ciphertexts in both directions, and
repeated low-order and implicit rejection cases. Each peer refused all
42 low-order inputs in each direction. The Node sender counted one
recipient DH and no combiner calls per refusal. The tested Node Git tree
was `9b1ac3104593de062271af09a7c6bb7cf5ca0608`. The independent runner
lives in `node:tools/acceptance/fed-crypto/run-xwing-boringssl.sh`.

The synthetic envelope test composes the real adapter with the existing
`derive_envelope_aead_key_v1` and XChaCha20-Poly1305 open. It passed all
four matrix cases and the fixed-AAD control. The full `crypto` package
passed 50 ordinary tests. The helper passed its three legacy tests with
its independently updated lockfile. Both graphs retained one
`x25519-dalek 3.0.0` provider. Added dependency notices and exact scope
are in `node:docs/development/P104-XWING-NOTICES.md`. The existing
envelope KDF remains shared. The raw KEM module keeps the RFC 7748 input
boundary and passes serialized descriptor validation to P104-016.

**P104-003 closure (2026-11-29, Node `c867cd11d`).** A second fresh
BoringSSL build checked the byte-exact raw X25519 `4` and `p+4` controls
on both peers and both KEM paths. Node counts one DH and one combiner
call for each positive control. The final tested tree is
`61deb9f08e3359432f50481c54435ac4fccdc79e`. Orbidocs `2287717b`
recorded a full crypto regression of 51 tests including the peer. The
retention audit located the two filtered X-Wing logs below. It did not
locate a separate full-regression log for that historical count. A locked Rust 1.88
component probe crossed RustCrypto ML-KEM-768 0.3.4 with AWS-LC
`aws-lc-rs 1.18.1` / `aws-lc-sys 0.45.0` in both directions with fresh
ciphertexts. The daemon's normal Cargo graph also resolves exactly one
`x25519-dalek 3.0.0`. Ordinary role recovery remains part of P104-008.

The original logs are relative to `fed-crypto/xwing-l0-20261129/` in the
Orbiplex acceptance archive. Each records a fresh build of the pinned BoringSSL
peer and `cargo test --locked -p orbiplex-node-crypto --lib xwing -- --include-ignored`
on Rust 1.88.0. The tested tree recorded in each log matches the listed commit.

| Node | Log | SHA-256 | Result |
| --- | --- | --- | --- |
| `0fcac2dff` | `qualification.log` | `a8fcf5e10178e625c116f10cefa1e7498281f571276d27c88986e8be1211a6d7` | 5/5 X-Wing tests |
| `c867cd11d` | `qualification-aliases.log` | `2809c02c7cb43bb41056e9c31cf2e90baff344d56909a42ccfd0b5de5a0b46a3` | 5/5 X-Wing tests, including the extended alias controls at both peers |

The passing loops cover 14 low-order encodings across three vectors, giving
42 refusals on each KEM path at each peer. Raw X-Wing accepts `4` and `p+4`.
They produce equal nonzero DH outputs and different hybrid secrets because the
combiner binds the original share bytes. For a durable descriptor the reader
accepts `4` and refuses `p+4` at the matching CID of each candidate block.

**Evidence review (2026-11-29).** The Appendix C and BoringSSL exchange are
retained. The AWS-LC component probe was diagnostic. Its source and independent
FIPS 203 known-answer cases were not retained in the repositories. The branch
review recovered the external ML-KEM-768 probe and repeated both directions
with the locked dependencies. The [review record](#fed-crypto-review-20261129)
also identifies its archived source, lock and result. P104-027
owns repeatable component evidence for each envelope suite before its freeze.

1. **P104-003, byte interoperability.** Run the pinned Appendix C vectors
   through Node's L0 entry points on Rust 1.88 and through BoringSSL.
   Reproduce every `pk` from its packed seed and every `ct` and `ss` from
   the 64-byte test encapsulation seed (32 bytes of ML-KEM coins, then 32
   bytes of X25519 ephemeral input). Exchange fresh ciphertexts and
   decapsulate them at the other peer. Reload the packed seed and repeat
   decapsulation. Keep caller-supplied coins in the test harness.
   [Published vectors](https://www.ietf.org/archive/id/draft-connolly-cfrg-xwing-kem-11.html#appendix-C)
2. **P104-003, refusal and envelope vectors.** Exercise each outcome above.
   Substitute each low-order input below for the recipient's `pk_X` on
   encapsulation and for the received `ct_X` on decapsulation, leaving the
   ML-KEM component valid. Both peers must refuse each case. Verify in the
   Node code that encapsulation and decapsulation check the actual `ss_X`
   in constant time before calling the combiner. Each failure returns
   `kem-malformed` without producing a hybrid secret. Run the
   [shared §3.2 envelope test](#envelope-implicit-rejection) on the first
   Appendix C vector with its valid X25519 share. An independent §3.2 reader must
   derive the same AEAD key and open a synthetic envelope. Changing the
   suite, family domain or expected recipient CID must prevent opening.

   Keep the four encodings of 0 and 1 from the trial. Add Wycheproof's
   public inputs `tcId` 63–68 (the two order-eight coordinates and
   `p−1`, each with the high bit clear or set), 74–75 (`p`, `p+1`)
   and 81–82 (their high-bit aliases), where `p = 2²⁵⁵−19`. All yield
   zero DH. As a positive control, use `tcId` 89 (`p+4`) and its
   canonical encoding 4. With the same scalar they yield the same
   nonzero DH. Accept both on both KEM paths. With the other inputs
   fixed, check the hybrid secret against the combiner using the original
   wire share. Changing its encoding changes the hybrid secret.
   [Wycheproof X25519 vectors in the pinned BoringSSL tree](https://github.com/google/boringssl/blob/a003590712db258f80de823b660ee788589c98cf/third_party/wycheproof_testvectors/x25519_test.json)
   and [RFC 7748 §5](https://www.rfc-editor.org/rfc/rfc7748#section-5).

   Count peer DH and combiner calls at the private Node sender in tests.
   Require one of each on valid Appendix C inputs and on the positive
   control. Each low-order substitution must produce one peer DH, zero
   combiner calls and `kem-malformed`. The separate base-point
   multiplication `X25519(e, 9)` produces `ct_X`. Length and ML-KEM
   decoding errors can return before any DH. On the stock strict
   decapsulator, check the outward refusal and review its check on the
   computed DH before combining. Repeat the extended diagnostic cases through
   the production L0 adapter before freezing the suite.

3. **P104-008, role recovery.** Reproduce P059's role seed across
   implementations. Through the normal role restore path, recover the
   identical public bytes, descriptor and CID, and open a fixture sealed
   before recovery. The signer uses the same §3.1 refusal rules after restore.

P104-003 delivers its primitive vectors first so downstream work can use
them. Freeze the X-Wing envelope suite after the P104-003 L0 results,
P104-027 component evidence for ML-KEM-768 and P104-008 role recovery are
recorded. P104-005 and P104-006 exercise the live family paths. Any later
change to the frozen construction requires a new suite id.

The earlier Go 1.27.0 diagnostic reproduced the recipient public key,
the ephemeral X25519 public key and the decapsulated secret for all three
vectors. The [component qualification](#mlkem-component-qualification)
covers the Node L0 adapter and the synthetic §3.2 reader. The
[P104-008 recovery qualification](#xwing-role-recovery-qualification)
covers the retained-key path through the daemon.

#### 3.2 Envelope key schedule

Context binding lives one layer up, in each envelope family:

```text
aead_key = HKDF-SHA256(salt = empty, ikm = ss,
                       info = UTF8(JCS(["orbiplex/envelope-key/v1", context])),
                       L    = 32)
```

`context` is a closed object defined by the family (AD mailbox, Agora vault
wrap) under `orbiplex-canonical-json-jcs-v1`. It holds at least the envelope
suite id, the family's domain and the recipient's key-agreement `key/id`
(§7.7); a family that authenticates the sender also binds the sender's
identity. Each family freezes its field names, types, source of values and
authenticated header (including the AEAD nonce handling) in its envelope
profile. A cross-reader vector covers those bytes and the resulting key.
Agora reconstructs the recipient key reference from the authorized local
context. Its public vault projection exposes the full encryption header
and keeps the recipient hint opaque. Publishing a stable recipient CID in
that header would link recordings across lookups.
JCS fixes serialization once the values are known. The family rejects
unknown context fields before deriving the key.

**Recipient binding at open.** The family takes the expected agreement
`key/id` from the verified binding for the authorized local recipient.
A received field or hint cannot replace that value. P104-005 and P104-006
must demonstrate this through each family's reader. Open the same valid envelope
for B twice, once in B's authorized context (success) and once in A's
(refusal before plaintext release). For Agora, keep the opaque hint
identical in both attempts. An undeclared recipient field in a closed
header fails validation. The component test in
`node:crypto/tests/envelope_aead_key_v1.rs` fixes the hybrid secret as
well, so a different KEM output cannot mask a missing HKDF binding.

ML-KEM decapsulation keys live behind the signer (P037). A new `decapsulate`
operation under `DomainPolicy` mirrors `derive_shared_secret`; callers never
hold the private key.

**Backend (decided `2026-11-28`).** The selected backend for native ML-KEM
is RustCrypto `ml-kem`, for generated and derived keys alike. Its FIPS
203 input `d || z` is 64 bytes, regenerated inside the signer from the
packed seed of the selected suite (§3.1, §3.3). P104-003 pins the
dependency and cross-checks the ML-KEM component against `aws-lc-rs`
and FIPS 203 vectors. TLS keeps
its own provider. P104-012 selects a context-capable backend for native
composite signing.

##### Shared envelope test for ML-KEM implicit rejection {#envelope-implicit-rejection}

P104-003 and P104-025 use one suite-parameterized test at the envelope
reader. Seal the fixture once and run each row on a fresh copy. Count one
call at entry to the KEM decapsulation adapter (including a length
refusal), one per §3.2 key derivation and one per actual AEAD open.

| Change from the sealed fixture | Key reaching AEAD | Decapsulate / HKDF / AEAD open | Reader result |
| --- | --- | --- | --- |
| None | Original key | 1 / 1 / 1 | Original plaintext |
| Flip bit 0 of the first ML-KEM ciphertext octet (`ct_ML[0] ^= 0x01`). Preserve the classical share, sealed body and tag. | Key derived from the implicit-rejection secret | 1 / 1 / 1 | `content-auth-failed`, no plaintext |
| Flip bit 0 of the final octet of the 16-byte AEAD tag. Preserve the entire KEM ciphertext and encrypted body. | Original key | 1 / 1 / 1 | `content-auth-failed`, no plaintext |
| Remove the last octet of the KEM ciphertext | No key derived | 1 / 0 / 0 | `kem-malformed`, no plaintext |

**Public test vectors.** P104-003 uses the first X-Wing draft-11 Appendix C
vector (1,088 ML-KEM octets followed by 32 X25519 octets). P104-025 uses
P108 V4 (1,568 ML-KEM octets followed by 97 P-384 octets). For each test
key, take `z` from octets 32 through 63 of the expanded packed seed.
Independently compute `J(z || ct_ML′) = SHAKE256(z || ct_ML′, 32 bytes)`
on the mutated ML-KEM prefix. Use that result and the original classical
contribution in the suite's combiner. Check that decapsulation returns the
expected 32-byte hybrid secret below and that §3.2 derives a key different
from the original. The signer returns the hybrid secret without a validity
flag. [FIPS 203, Algorithm 18](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf#page=43).

| Fixture | Implementations that agreed on the hybrid secret | Expected hybrid `ss` after the ML-KEM bit flip (hex) |
| --- | --- | --- |
| [X-Wing Appendix C, first vector](https://www.ietf.org/archive/id/draft-connolly-cfrg-xwing-kem-11.html#appendix-C) | RustCrypto and BoringSSL | `0a403cbc6fe416a9d0582a3328819905fb512902a6a52ce32819cf80aaf2a9e8` |
| [P108 V4](108-did-obx-method/vectors-v1.json) | RustCrypto and Noble | `72d8031ce0e7da329c8ce8147c054e93c827cd59540a346f0c96047d91896819` |

**Synthetic envelope profile.** Use XChaCha20-Poly1305, nonce `00..17`
(24 octets) and ASCII plaintext `P104 envelope implicit-rejection control`.
The closed test context has three fields. Set `domain` to
`orbiplex/test/implicit-rejection/v1`, `recipient/key` to the §7.6
`key/id` of the vector's public key, and `suite` to
`test-envelope/<KEM suite>+xchacha20-poly1305`, substituting the native
wire id from §3.1 or §3.3. Use the §3.2 key schedule above. The AAD is
the UTF-8 JCS object with fields `ct`, `domain`, `nonce` and `suite`.
Encode the entire received KEM ciphertext and nonce as lowercase hex.
Copy `domain` and `suite` from the test context.

**AAD control.** Changing `ct_ML` also changes this profile's AAD.
In a separate AEAD call, hold the original AAD, nonce, encrypted body
and tag fixed. The original key must open the plaintext and the key
derived after implicit rejection must fail authentication. This isolates
the effect of the key change. Count only envelope-reader calls in the matrix.

**Standalone results (2026-11-29).** Both suites passed all four rows
with the counts shown, and both passed the fixed-AAD control. The envelope
probe used RustCrypto's strict X-Wing decapsulator and Noble's P-384
decapsulator. Node acceptance requires repeating the matrix and AAD control
through its reader for each suite. Compare the public error code and details
for the two authentication failures, plus status and retry behavior wherever
the family exposes them. Both paths must stop before releasing plaintext or
passing it downstream. Where an outer signature covers a mutated field,
use an authorized test signer so the fixture reaches AEAD verification.
Keep counters and intermediate-key comparisons inside the test harness.

#### 3.3 MLKEM1024-P384 for native envelopes {#mlkem1024-p384}

**Selected on 2026-11-29.** The wire id `p384-mlkem1024@v1` selects
`MLKEM1024-P384` from CFRG concrete-hybrid-kems **-04**, using the CG
construction in hybrid-kems **-12**. Its standalone KEM analysis and
public vectors address native use outside TLS. The superseded candidate
copied the TLS component order and used HKDF-SHA256 with a suite-specific
salt and `ct || pk` as info. Both candidates produce 1,665-byte public
keys and ciphertexts. Implementations dispatch by the authorized suite
and decode exactly one layout. [Concrete suite §4.3](https://www.ietf.org/archive/id/draft-irtf-cfrg-concrete-hybrid-kems-04.html#section-4.3)
and [CG §5.5](https://www.ietf.org/archive/id/draft-irtf-cfrg-hybrid-kems-12.html#section-5.5).

```text
pk = ek_ML (1568) || pk_P384 (97)
ct = ct_ML (1568) || ct_P384 (97)
ss = SHA3-256(ss_ML || ss_P384 || ct_P384 || pk_P384 || ASCII("MLKEM1024-P384"))
```

The portable private key is a 32-byte seed. SHAKE256 expands it to 112
bytes. The first 64 supply the ML-KEM-1024 inputs `d || z`. The final
48 supply `RandomScalar` with a big-endian P-384 candidate. The draft
accepts `1 ≤ scalar < n`, where `n` is the group order. Exhaustion of
this fixed input is an error. Deterministic derivation must neither reduce
a rejected candidate modulo `n` nor read another SHAKE block. A retained
software key uses its own suite- and purpose-specific seed. Backups protect
the packed seed and restore it against the expected descriptor.

Both P-384 wire points use uncompressed SEC1 (`0x04 || X || Y`,
48 bytes per coordinate). Check the prefix, coordinate range
and curve equation, and reject infinity on both KEM paths. The ECDH
input to the combiner is the shared point's 48-byte big-endian
x-coordinate, including leading zeros. A valid finite point can have
`x = 0`. The all-zero X25519 refusal belongs to §3.1. Check the ML-KEM
encapsulation key under FIPS 203 §7.2. Wrong lengths and malformed
public points or keys produce `kem-malformed`. With a valid P-384 point and correctly sized `ct_ML`,
ML-KEM implicit rejection still yields a combined secret. The envelope
reports the same `content-auth-failed` as for a bad AEAD tag.
[CFRG group and sampling rules](https://www.ietf.org/archive/id/draft-irtf-cfrg-concrete-hybrid-kems-04.html#section-3.1.1).

**Orbiplex vector V4.** Use the 32 consecutive octets `00..1f` as the
key seed and the 80 consecutive octets `00..4f` as deterministic
encapsulation randomness. ML-KEM takes `00..1f`. The ephemeral P-384
scalar takes `20..4f` in big-endian order. The ten CFRG B.3 vectors each
repeat one octet throughout their encapsulation randomness. V4 tests
the split and byte order with different octets. Its descriptor, CID,
full ciphertext and shared secret are carried together in the
`p384-key-agreement-descriptor` fixture.
[P108 vectors](108-did-obx-method/vectors-v1.json),
[CFRG B.3](https://www.ietf.org/archive/id/draft-irtf-cfrg-concrete-hybrid-kems-04.html#appendix-B.3)
and [deterministic encapsulation](https://www.ietf.org/archive/id/draft-irtf-cfrg-hybrid-kems-12.html#appendix-A).

**Accepted pair and diagnostic (2026-11-29).** On Rust 1.88.0 a standalone
L0 prototype used RustCrypto `ml-kem 0.3.4`, `p384 0.14.0`, `sha3 0.12.0`
and `shake 0.1.0`. Its independent peer was `@noble/post-quantum` version
`0.7.1`, using `ml_kem1024_p384` from its `hybrid.js` module.
Both matched the complete `pk`, `ct` and `ss` for all ten CFRG B.3
vectors and P108 V4. Each decapsulated
a fresh ciphertext produced by the other peer. For the 48-byte scalar
input to deterministic encapsulation, both accepted `n−1` and refused
`0` and `n`. Noble also accepted a valid ECDH result with `x = 0` on
both paths and included all 48 zero octets in the combiner.
[RustCrypto ML-KEM](https://docs.rs/ml-kem/0.3.4/ml_kem/),
[RustCrypto P-384](https://docs.rs/p384/0.14.0/p384/)
and [Noble source](https://github.com/paulmillr/noble-post-quantum/blob/0.7.1/src/hybrid.ts).

| Evidence | Owner and acceptance |
| --- | --- |
| Descriptor format | P104-016 reads the published V4 `public-key-hex`, validates the two components and derives the JCS block and CID with independent readers. The fixture supplies all public input needed for descriptor acceptance. Resolve the descriptor as an agreement key. DID resolution of the same CID yields `NOT_A_SIGNING_KEY`. Swapping the components changes the block and CID. Refuse a mismatch against a supplied expected `key/id`. Pass the fixture to the signed binding verifier. Never retry with the TLS order. This fixes the public format for downstream work. |
| Primitive interoperability | P104-025 repeats all ten B.3 vectors and V4 through Node's Rust 1.88 L0 entry points and Noble. Match complete `pk`, `ct` and `ss` byte for byte and exchange fresh ciphertexts in both directions. Run the [P-384 adapter regressions](#p384-adapter-regressions) through the same KEM paths. Test malformed ML-KEM keys and run the [shared §3.2 envelope test](#envelope-implicit-rejection) with V4. Deterministic coins belong in the test harness. |
| Signer, recovery and envelope | P104-025 regenerates the V4 public key from seed `00..1f`, compares all 1,665 bytes and the P104-016 CID, and checks the signed agreement binding against the expected CID, suite and purpose. Exercise P-384 through the purpose-bound signer, including locked, revoked and wrong-purpose refusals. Restore a retained seed through the normal backup reader, match the descriptor CID and open a pre-backup fixture. An independent §3.2 reader derives the same AEAD key and rejects a changed suite, domain or expected recipient CID. |

Freeze the **native suite** after P104-016's descriptor evidence and
P104-025's interoperability, signer and recovery evidence and P104-027's
ML-KEM-1024 component evidence are recorded. The
[component qualification](#mlkem-component-qualification) satisfies the
P104-027 condition for this suite.
P104-016 can close directly on the public fixture. P104-014 owns policy,
P104-015 owns TLS evidence and P104-026 owns the category-5 peer session.
P104-026 consumes the qualified components for its own session schedule. A change
to frozen bytes or mechanism requires a new suite id.

The earlier Go 1.27.0 and OpenSSL 3.6.4 component harness also reproduced
the B.3 and V4 public keys, deterministic ciphertexts and shared secrets.
The Node adapter, descriptor, signer, envelope and backup acceptance cases
above remain open.

##### P-384 adapter regressions {#p384-adapter-regressions}

**Standalone trial (2026-11-29).** With the RustCrypto and Noble versions
above, both implementations produced identical 1,665-byte ciphertexts
for the two encapsulations below. All four 32-byte KEM secrets matched
an independent SHA3-256 calculation. Each of the four Rust operations made
one peer ECDH call and one CG combiner call. A separate Rust probe counted one
scalar decode, one point decode, one peer ECDH and one combiner call for
each combination of scalar `1` or `n−1` and point `Q₀` or `−Q₀`.
All six malformed scalar inputs and all sixteen malformed SEC1 inputs
returned before either ECDH or the combiner.

**Positive cases.** For each `x` in `{0, 2}`, construct the P-384 point
`Qₓ = (x, y)` with `y = (x³ − 3x + b)^((p+1)/4) mod p`, where `p` is
the field prime and `b` the curve coefficient. Generate the recipient key
from seed `00..1f`. Use the 32 descending octets `ff..e0` as ML-KEM coins.

- For encapsulation, keep the recipient's ML-KEM key, use `Qₓ` as
  `pk_P384` and set the ephemeral scalar to 1. The sender emits `ct_P384 = G`.
- For decapsulation, restore the original recipient from the seed. Keep the
  valid ML-KEM ciphertext and set `ct_P384 = d⁻¹Qₓ`, where `d` is the
  restored P-384 scalar and the inverse is modulo the group order `n`.
  The resulting shared point is `Qₓ` on each path. The paths bind different
  public keys and ciphertexts in the CG combiner.

| ECDH x-coordinate, encoded in 48 bytes | Expected encapsulation `ss` (hex) | Expected decapsulation `ss` (hex) |
| --- | --- | --- |
| 48 zero octets | `0f13e2050045f92e67d0a5e9ed107019b31921a7fa7cd1d84c3b2eac90ddcbaa` | `36633b151dc153f12f8ee911536e798323a5e15818c1936a1d2fff042416bf71` |
| 47 zero octets followed by `02` | `111e09485b800a68247d138dc3f5d87d343c10406c1be81c5d07736bf48f041b` | `659251dbe6ca226706729c87fc8eddf512e08f790ead3ce3f8fdf870eb76ba80` |

**Node acceptance.** On each path, compare the complete secret with its
column above and with Noble. Check one scalar decode per fresh candidate
and one point decode per admitted SEC1 input. In tests, count calls to
the private adapter's peer ECDH and CG combiner. Require one of each for every positive
case. Count fixed-base public-key derivation separately. Exercise the
following refusals with the other component valid and assert zero peer
ECDH and zero combiner calls for each refusal.

- At the scalar decoder shared by seed expansion and deterministic
  encapsulation, accept `1` and `n−1`. Reject 47 or 49 bytes, zero, `n`,
  `n+1` and 48 octets of `ff`. The `n+1` case detects an accidental
  reduction to 1. Supply candidates directly at the decoder in tests.
- Substitute each malformed SEC1 value in turn for the recipient point
  and for the ciphertext point. Cover length, prefix, valid compressed
  encoding, infinity, off-curve coordinates including `(0,0)`, and each
  coordinate equal to `p`. In particular, `(p, y₀)` must yield
  `kem-malformed` even though reduction modulo `p` would give the valid `Q₀`.

### 4. Algorithm agility contract

Throughout P104, **JCS** means `orbiplex-canonical-json-jcs-v1`
(`CanonicalJsonProfile::JcsV1`). New Orbiplex-native JSON signing inputs
and wire commitments use this profile. A family may require NFC for a
particular field and validate it before canonicalization. Externally
specified formats, binary preimages and deployed family versions retain
their own byte contracts. For deployed NFC formats, select
`JcsNfcStringsV1` by family and version for historical verification and
replay. Legacy writes require the explicit permission and cutoff below.

- Every new native ciphertext and signature format names a versioned
  algorithm id. A family with an external wire format resolves its scheme
  from the verified format and expected key, e.g. the P106 TUF role verifier.
  Readers dispatch through a registry, as the Sealer `CiphersuiteId` registry
  does; an unknown id is a typed refusal, never a fallback.
- Writers emit only the current profile. End of support separates three
  operations under [R6](#review-decisions-r1-r7):

  | Operation | Rule for a legacy id |
  | --- | --- |
  | New writes and acceptance of live traffic | Refused after a dated cutoff; before it, allowed only under visible legacy permission |
  | Verification of a historical signature | Never ends: a signature stays verifiable under its own suite, judged as of its witnessed time; trust after a component break rests on anchoring before the break |
  | Decryption of stored data by an authorized operator | Local recovery may decrypt and re-seal retained data when the necessary keys still exist. Retirement under §6.1 requires destruction of the secret. A vault entry marked `Retired` with its seed still present remains locally readable under R6. Recovery grants no network admission and cannot restore a retired key to service |

  For P059 the operator explicitly unlocks local custody and selects a
  local store, a restored archive or a file. Only the local owner may read the
  result or seal it under a local storage key. Network ingress, INAC
  admission, replies, protocol writes and publishing bindings have separate
  entry points. Sender-controlled timestamps and recipient fields cannot
  choose the operation. An effective revocation is visible in the local
  recovery trace and blocks live use before KEM work.

  Acceptance covers an old `data-dir`, a backup taken before migration, a
  message pending at the switchover and a historical signature checked after
  the write cutoff (P104-011). P104-013 also exercises a predecessor's
  last authorized legacy signature during the succession window. After
  that window, a new identity needs the family's independent authorization
  or recovery procedure to acquire the same role.
- Between Orbiplex nodes, the signed peer handshake covers each side's
  supported session suites and its observed TLS group, when carried over
  TLS. Direct peers compare the latter with the group on their own
  connection (§7.4). On a relayed path each endpoint evaluates its own TLS
  leg. Record both the local carrier group and the selected session suite.
- A machine-readable crypto inventory associates each wire use with the
  declaring contract, actual writer, reader, primitive, owner and wave.
  Check supported choices against the production dispatch and schemas.
  This also covers implicit choices and literals outside Rust constants.
  Trace each direct and wrapped use of `JcsNfcStringsV1` to the data it
  signs, authenticates or identifies and the consumers that rely on it.
  Record signed inputs, other wire commitments, local-only digests and
  validation-only comparisons separately. A digest bound by a peer's
  signed declaration is a wire commitment even if computed in local storage.
  For example, Room sealed relay uses NFC for frame signatures and payload
  digests. Corpus room invitations use it for both the invite ID and signing
  bytes in deployed v1 and v2. The Case authority signer compares selected
  inputs to the NFC encoding *after* checking the supplied JCS bytes, then
  signs the supplied payload. P104-001 traces these and the Agora custody,
  operator-extension, Inquirium, NSE and daemon uses to their owners.

#### 4.1 Query-attestation digests (P104-022) {#query-attestation-digests}

**Current contract.** Both `agora-query-attestation.v1` and
`seed-directory-query-attestation.v1` fix `result/digest-alg` to
`jcs-nfc-sha256-base64url`. Unicode string values that differ only in
composition can therefore produce identical canonical input to SHA-256.
The families make different claims:

- Agora hashes the query scope, filter, ordered record IDs, next cursor
  and pruning notice for the **returned** page, after policy filtering.
  Its current emitter produces an unsigned attestation. The underlying
  `agora-record.v1` ID and signing preimage also use `JcsNfcStringsV1`
  through `agora-core/src/canonical.rs::canonical_json_string`. Scoped claims, admission
  metadata and publication receipts have separate `JcsV1` uses.
  [P035](035-agora-topic-addressed-record-relay.md)
- The Seed Directory hashes the response body before adding
  `query_attestation`. It also applies `JcsNfcStringsV1` to the
  attestation without `signature` when signing the envelope. The query,
  projection high-water mark and validity interval belong to that signed
  claim. [P054](054-user-maintained-federated-seed-directory.md)

**Proposed v2.** Preserve each family's projection and signature requirement.
Use `orbiplex-canonical-json-jcs-v1` for the result preimage, preserving
Unicode code points in that projection. HTTP whitespace and JSON escaping
can still differ for the same value. Represent canonicalization, hash and
digest encoding as separate identifiers in a stable wire shape. The initial
v2 profile requires JcsV1, full SHA-512 and unpadded base64url for every
writer and reader. Encode the 64 digest bytes in 86 canonical characters.
V1 retains its SHA-256 digest. Refuse an unknown combination, an inconsistent
digest length or noncanonical encoding. A request for v2 requires a v2
result even when a v1 proof is available. SHA-512 gives the attested
projection a larger collision-resistance margin at a cost of 43 extra
base64url characters per digest. The Agora page still cites the actual
SHA-256 record addresses. [NIST hash-function strengths](https://csrc.nist.gov/projects/hash-functions)

Agora continues to emit an unsigned page proof. Seed Directory v2 requires
a `signature` object whose `proof` is the closed §7.2 record selected by
`proof.suite`. Its first suite is `mldsa87+ed448@v1`. Sign the JCS bytes
of the complete attestation without `signature` under
`seed-directory-query-attestation.v2/envelope`. This binds the profile,
result digest, request, projection height and validity. Verify the proof
against the expected directory and its authorized node descriptor (§7.6).
A caller requesting a signed Seed Directory proof must receive it or an
explicit unavailability result. Preserve v1's signing domain and reader.
Supply [SJ06](076-federation-identity-and-network-selector/service-evidence-integration.md#routes)
with offline v2 request and answer pairs before live qualification.
Bind the expected key to the directory's v3 passport. Exercise both
aliases, wrong signer, changed request and expired answer.

#### 4.2 Agora record addresses and author signatures (P104-023) {#agora-record-canonicalization}

Publish `agora-record.v2` alongside `agora-record.v1`. The record schema
selects one canonicalization profile for both operations below. V1 uses
`JcsNfcStringsV1`. V2 uses `orbiplex-canonical-json-jcs-v1` (`JcsV1`),
preserving the Unicode code points of string values. Field-specific rules
such as NFC for new resource identifiers still apply at authoring.

| Operation | Top-level fields omitted before canonicalization | Result |
| --- | --- | --- |
| Compute `record/id` | `record/id`, `signature`, `relay/received-at`, `relay/id`, `relay/hops` | `sha256:` followed by unpadded base64url of SHA-256 of the canonical bytes |
| Build the author signing input | `signature`, `relay/received-at`, `relay/id`, `relay/hops` | Canonical bytes including the computed `record/id` |

**Record address size and collision margin.** The v2 record keeps the full SHA-256 address
(43 unpadded base64url characters after `sha256:`). Mixed-version
threads, receipts, query pages and SSE `Last-Event-ID` carry these addresses.
SHA-512 would add 43 characters per reference. Readers that handle both
versions would need to admit a second address shape, including in replay
results whose current schema fixes the prefix and width. The signed record
schema already identifies which projection to hash.
This choice retains SHA-256's 128-bit classical collision strength. A
deliberately prepared pair of records with a colliding address could make a third party's
reply or a relay lookup ambiguous even if both author signatures verify.
Substitution for a particular record already published requires a second preimage.
The quorum separately commits to the full signed envelope under §4.3.
[Historical ingest result schema](../../schemas/agora-historical-ingest-result.local.v1.schema.json) ·
[NIST hash-function strengths](https://csrc.nist.gov/projects/hash-functions).

**Field coverage.** Node v1 builds both projections from the JSON it can
serialize back from `AgoraRecord`. The v1 schema names 19 top-level fields.
Of those, only `record/policy` is missing from the Rust type. The record
and resource-reference schemas also admit additional properties.
[Record schema](../../schemas/agora-record.v1.schema.json) ·
[Resource reference schema](../../schemas/resource-ref.v1.schema.json)

| Location | Deployed v1 behavior | Required v2 behavior |
| --- | --- | --- |
| `record/policy` and additional top-level members | The typed envelope drops them before hashing or signing. | Cover each admitted member in both projections. The exclusions above match exact names at the top level. |
| Items of `record/about` | The typed `ResourceRef` keeps `resource/kind` and `resource/id` and drops additional members. | Cover each complete admitted item. Resource lookup can still use the kind and ID pair. |
| `content` and `author/nym-proof` | Both carry JSON values. Their admitted nested members already enter both projections, even a member named `signature`. | Preserve both trees. Embedded proofs also retain their own verification contracts. |
| Top-level `signature` | Both projections omit the entire object by design. The typed signature drops unknown direct members. Verification consumes `alg`, `value`, `key/public` and, when present, `key/delegation`. | Preserve the exclusion and verify the signer and any required proof separately. An extension inside this object can carry authority only under its own verified contract. |

Both projections include `schema`. Even an ASCII-only record issued as v2
therefore has a new address and needs its own author signature. A relay
keeps each retained v1 envelope under its published ID through restart,
restore and index rebuild. No migration step reissues, re-signs or aliases
it. A v2 reply, revision or policy reference may cite a v1 ID under the
existing same-topic, authorship and dangling-reference rules for that
field. Receipts and query attestations continue to cite the ID they observed.
[P035](035-agora-topic-addressed-record-relay.md)

Historical verification dispatches on the stored record's `schema`,
recomputes its ID, then checks the original signature with the applicable
author key and proof. V1 verification after the live-write cutoff retains
raw Ed25519 over the NFC signing bytes and the original direct, delegated
and nym authorship checks. A valid deployed v1 signature establishes the
normalized values in its historical projection. A receipt bound to the
original author buffer can separately establish which bytes were received.
It cannot extend the coverage of the author's signature. Refuse an unknown
schema or a mismatched ID or signature without trying another profile.
Historical verification and live admission follow the separate rules in §4.
New writes follow the signature-suite policy of §§4 and 7.

**V2 signer dispatch.** Freeze the `signature` object in this envelope
version. Its `proof` member contains exactly the §7.2 record selected by
`proof.suite`. The first live author suite is `mldsa87+ed448@v1`, under
the family domain `agora.record.v2`. The family may carry `key/delegation`
beside `proof`; the authority verifier checks that evidence separately.
Resolve the expected descriptor from the author, the admitted nym proof
or the authorized delegation and verify both components against that key.
Enable each author path only when its subject and proof formats support
that binding. Refuse unsupported combinations without trying Ed25519.
Changing only the signature object leaves the v2 address unchanged.
Changing a covered author identifier during succession changes the address.
Published envelopes and receipts over their original bytes retain their
own evidence.

#### 4.3 Agora organization custody decision (P104-024) {#agora-custody-decision}

P104-024 and P076-042 share one `org-custody-decision.v2` schema. A
decision binds two things: the governing root rule identified by `org/id`
and purpose `agora-authority`, and the digest of the specific record
authorized under it. In the accepted root applicable to the decision, follow
the named org's attestation-root reference to its custody policy. Select its
unique `agora-authority` rule and check the topic against the signed
namespaces and the delegation against the rule's TTL when present.
An absent rule grants no authority. P104-024 consumes the signed fixture from
[P105-005](105-swarm-genesis-founding-ceremony.md#agora-custody-rule) and
its [P106-002 mixed-purpose variant](106-federation-software-sovereignty.md#authority).
The quorum projection below applies to threshold decisions.

| Operation | Proposed v2 input and verification |
| --- | --- |
| Compute `target/record_digest` | Use the complete §4.2 v2 author envelope, retaining `record/id`, the author proof and delegation. Remove the three top-level relay fields and only the embedded decision at `signature` → `key/delegation` → `org/custody_decision`. Hash its JCS bytes with full SHA-512 and encode as `sha512:` plus 86 canonical unpadded base64url characters. Refuse a missing projection, a different hash profile or a mismatched target. |
| Verify the quorum | Each signer signs the JCS bytes of the complete v2 decision without its top-level `signatures`, under domain `org-custody-decision.v2`. Apply §7.2 and the resolved rule's suite floor, authorized signers and threshold. The rule identity, topic, target digest and any validity constraints are covered by every signature. |

Freeze the signed author envelope with its delegation before quorum
signing. Insert the assembled decision into that existing delegation. The
target digest, record ID and author signing input must all remain stable.
The quorum signs a single target digest per decision. A collision here
could transfer its approval to another signed envelope. The v2
decision therefore takes the larger SHA-512 collision margin at a cost of
43 characters per decision. Existing record references keep the §4.2 format.

Pin both deployed v1 NFC projections independently for historical replay:
the SHA-256 digest of the typed target record with its inline decision
removed, and the typed decision without `signatures`. Verify under the
applicable historical authority. The initial live pairing is v2 decision with v2 record. Both
admission paths refuse unsupported pairings and verify the target and
quorum before granting authority. P076-042 owns rule selection from the
active root, ceremony commands and end-to-end admission.
[P076 shared contract](076-federation-identity-and-network-selector.md#agora-root-custody-decision)

### 5. Identity continuity

New node and participant identifiers commit to immutable signing-key
descriptors (§7.6). Rotating a key-agreement set changes its signed binding
(§7.7) while preserving the subject. Replacing the signing key changes the
identifier. A consumer carries authority forward only through the owning
family's verified succession procedure. A historical Ed25519 `did:key`
continues to identify the original key (§7.6 rule 12).

### 6. Scenario: sealing an AD mailbox message

```mermaid
sequenceDiagram
    participant A as Sender node
    participant D as Directory or advertisement
    participant S as Sender signer
    participant M as Matrix homeserver
    participant B as Recipient node
    participant R as Recipient signer
    A->>D: Fetch recipient key-agreement-binding.v1
    A->>A: Check expected recipient, mailbox purpose and current binding (§7.7)
    A->>A: Encapsulate and prepare envelope context (§3)
    A->>S: Use sender key as specified by the P104-018 sealing mechanism
    A->>M: Store x25519-mlkem768+a256gcm@v1 envelope
    B->>M: Fetch envelope
    B->>B: Dispatch by suite and recipient key id, refuse unsupported or retired
    B->>R: Decapsulate with selected mailbox key under DomainPolicy
    R-->>B: Shared secret only
    B->>B: Authenticate content and sender under the selected suite
    B->>B: Pass verified sender to INAC, cache plaintext only after admission
```

**Correction (2026-11-29).** An earlier sentence here claimed that a later
compromise of either node's static key does not open earlier messages. That
claim for the sender assumes its per-message secrets have been erased.
Anyone who later obtains both recipient decapsulation keys can open stored
envelopes sealed to that key pair under the baseline KEM. **Fact.**
[RFC 9180 §9.7.4](https://www.rfc-editor.org/rfc/rfc9180.html#section-9.7.4)
states the same limit for HPKE: no mode is forward secret with respect to
recipient compromise.

#### 6.1 Mailbox v2 security requirements {#61-mailbox-v2-security-requirements}

Three separate requirements; meeting one does not meet another:

1. **Confidentiality against recording.** With endpoint secrets intact, a
   passive recorder should still be unable to recover the envelope key after
   a later break of one KEM component. This is the security goal reviewed in
   P104-003.
2. **Sender authentication.** Encrypting to the recipient's public keys
   proves nothing about the sender: anyone holding those keys can produce a
   well-formed envelope that claims any `sender/node-id`. Today's static-static
   suite authenticates implicitly; the sender-ephemeral flow does not. The v2
   contract binds sender, recipient and content. The S023 plan selects a
   composite signature by the online node identity key over a closed header
   that includes the recipient's agreement `key/id` and the digest of the
   complete INAC frame. The proof and frame are encrypted together. An
   authorized recipient can present the signed header and exact frame as
   independently verifiable proof. P104-018 still owns the wire profile
   and the authorized mapping from the claimed sender to its signing key.
   **Acceptance.** An
   envelope whose content authenticates but whose declared sender cannot
   be authenticated as that node is refused with `sender-unauthenticated`.
   Only the authenticated node identity reaches INAC. Plaintext
   enters the peer artifact store only after INAC accepts the frame. The
   existing bounded store for sealed chunks can reassemble ciphertext first.
3. **Recipient forward secrecy (decided 2026-11-29, project owner).** It stays
   a requirement of mailbox v2, and P104-005 depends on its design by AD
   (P104-018). That design states:
   - the mechanism, for example rotating or one-time recipient keys whose
     secrets are destroyed on schedule;
   - the deterministic P059 participant key remains derivable from its phrase;
     revocation of that role cannot supply mailbox forward secrecy;
   - when protection is obtained: when the recipient destroys the key, not
     when the sender seals;
   - what happens to an envelope that arrives after its key is gone, for
     example the typed refusal `recipient-key-retired` and a re-seal by the
     sender;
   - how erasure covers all recoverable copies and derivation material,
     including backups and restore from an older snapshot (§7.3). State the
     exposure window while a copy still permits decryption.

Replay protection stays where it is: AD idempotency keys and INAC invitation
and passport consumption (S023).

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

##### Root pack byte budget {#root-pack-byte-budget}

The current archive restore limit is **1,048,576 bytes**, inclusive.
P104-019 uses this as the common budget for the revised ceremony, startup
and restore. The unit is the complete encoded pack. The following sizes use
compact ASCII examples. Measure the final pack as UTF-8 including any
[P105 presentation text](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#input).
The estimates use unpadded base64url, the full 105-byte
`orbiplex:key:` identifier, the two-field descriptor in §7.6 and the two
evidence shapes in §7.2. Each object size includes its field names, quotes
and internal punctuation.

| Suite | Public-key text (B) | Component signature texts (B) | Descriptor (B) | Bare record (B) | Wrapped C1 (B) |
| --- | ---: | ---: | ---: | ---: | ---: |
| `mldsa87+slhdsa-sha2-256s@v1` | 3,542 | 6,170 + 39,723 | 3,597 | 46,084 | 46,140 |
| `mldsa87+ed448@v1` | 3,532 | 6,170 + 152 | 3,576 | 6,491 | 6,547 |

The C1 wrapper adds 56 bytes around a complete signature record. A Guardian
authorizing an org root and accepting a new non-root assignment supplies
**92,224 bytes of evidence** under one strong CID. With its full descriptor
in each of the two rule rosters, those four objects occupy **99,418 bytes**.
For a user-suite holder in one eligible non-root rule, the descriptor and
C1 cost **10,123 bytes**. Two such rules carrying the same descriptor
require **13,699 bytes**, including just one C1. The user suite's bare
record size describes the inner proof encoding. D17 requires the strong
suite for org root quorum.

The earlier 1,087,570-byte lower bound for 22 root-only Guardians counted
only their base64url key and signature values. Including their 22 bare
records and 22 descriptors gives 1,092,982 bytes before the rest of the pack.

For an exact count, serialize the **complete candidate** with the top-level
`signatures` member present as `[]` and call its length `draft_bytes`.
Count each descriptor wherever the candidate actually carries it. An
outgoing C2 signer can contribute a bare record while its descriptor lives
only in the predecessor. One C1 covers all new non-root assignments of its
CID, even when several rules carry that descriptor.

```text
n = number of entries in signatures
pack_bytes = draft_bytes + sum(encoded bytes of each entry) + max(0, n - 1)
```

The final term counts commas between entries. The input to this formula
already contains the array brackets. The signed payload `M` omits the whole
member and has a different length. Record both lengths and compare the
prediction to the actual assembled file.

The following genesis examples put a full descriptor in each rule that
lists the key. Every root seat signs. The amounts are exact **object
subtotals**. The headroom must also cover the remaining pack fields,
roster containers, array separators and any references.

| Composition | Last count with headroom | Object subtotal (B) | Headroom (B) | Next count and subtotal (B) |
| --- | ---: | ---: | ---: | ---: |
| Strong root-only holders | 21 | 1,043,301 | 5,275 | 22 → 1,092,982 |
| Strong holders, each in the root and one non-root rule | 10 | 994,180 | 54,396 | 11 → 1,093,598 |
| Three strong root-only holders plus user-suite holders in one non-root rule | 88 users | 1,039,867 | 8,709 | 89 → 1,049,990 |
| Three strong root-only holders plus the same user roster in two non-root rules | 65 users | 1,039,478 | 9,098 | 66 → 1,053,177 |

For a mixed example with **ten dual-role Guardians and five additional
user-suite holders** in a separate rule, the ten bare and fifteen wrapped
records add **954,999 bytes**, including their 24 separators. The complete
empty-array draft may be at most **93,577 bytes**. A draft of 93,578 bytes
with that evidence produces 1,048,577 bytes. The schema, charter and optional
pack contents determine which compositions fit. P105-014 publishes measured,
signed fixtures for the supported profile. [P105 pack-size acceptance](105-swarm-genesis-founding-ceremony.md#pack-size-acceptance)

#### 7.2 Composite records

- A record carries `suite`, `key/id` and one value per component, for example
  `{"suite": "mldsa87+ed448@v1", "key/id": "orbiplex:key:uAVUTQ…",
  "mldsa87": "...", "ed448": "..."}`.
- Every component signs the same payload in its pure variant: ML-DSA and
  SLH-DSA per FIPS 204 and FIPS 205, not their pre-hash variants, and Ed448
  per RFC 8032. All three accept a context string of up to 255 bytes, which
  binds the suite, the artifact's signing domain and the complete signing
  key descriptor.
- Verification requires every component. A record missing one is refused;
  there is no fallback to a single algorithm.
- `key/id` is the digest of the key's immutable descriptor (§7.6), which
  covers the suite id and the suite's public key; the suite's registry entry
  fixes the component order and verification rules, so components of
  different keys cannot mix.

**Byte contract.** [R2](#review-decisions-r1-r7) fixes the component context
and ordering within and across record classes. Rust and Python must produce and
verify the same bytes:

1. **Signed bytes.** The artifact family supplies the exact preimage `M`
   and its signing domain. Its profile names the serialization, projection
   and fields omitted. P105 enrollment and both pack record classes use
   `orbiplex-canonical-json-jcs-v1` (`JcsV1`) on the
   [P105 input domain](105-swarm-genesis-founding-ceremony.md#artifacts).
   Enrollment remains ASCII. Only the revised pack admits the three
   [presentation text paths](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#input).
   Both signature classes cover their exact UTF-8 serialization.
   Enrollment omits `proof`. Both pack classes sign the whole pack with only
   the top-level `signatures` member removed.
   A binary transcript keeps its family's
   encoding. The composite signer passes `M` unchanged to both pure
   algorithms. The legacy `apply_domain_wrap` framing stays with
   `ed25519+domain-v1`.
2. **Context string,** the same for every component:

   ```text
   ctx = ASCII("orbiplex/sig/v1:" || suite || ":" || domain) || 0x00 || cid_bytes
   ```

   `suite` is the exact ASCII id without `:`. The family supplies a
   nonempty printable ASCII `domain`, for example
   `federation-guardian-enrollment.v1`. The final 68 bytes are the binary
   CID of the complete signing descriptor (§7.6). P104-012 takes these
   bytes as an input. P104-016 computes them and P104-020 checks them
   against the expected key. Each algorithm binds its own component key;
   including the CID also binds its signature to the other component. A
   family whose complete context would exceed 255 bytes is refused when
   defined. Vectors include a changed signing CID with the same suite,
   domain and payload.
3. **Component encodings.** ML-DSA-87: 4,627 bytes (FIPS 204 `sigEncode`);
   SLH-DSA-SHA2-256s: 29,792 bytes (FIPS 205); Ed448: 114 bytes (RFC 8032).
   Each is canonical base64url without padding in the field the suite
   registry names (`mldsa87`, `slhdsa-sha2-256s`, `ed448`). Refuse duplicate
   names before constructing a map, unknown or missing fields, wrong decoded
   lengths and a mismatch on re-encoding before signature verification.
4. **Expected key.** The verifier takes the expected keys from its
   verification context: the custody rule's
   authorized keys in an accepted root, a delegation or, for a self-signed
   proof, the descriptor in the same record (P032). `key/id` only selects
   among them. Require membership in that set, the descriptor's recomputed
   CID, and exact equality of the record and descriptor suites before using
   the validated key. Embedded possession and externally authorized
   signatures have different caller-supplied expectations.
5. **Order and duplicates.** Within a record class, sort signatures by
   the ASCII bytes of their `key/id` text. That equals JCS member order
   for an object keyed by `key/id` and the default string order in Rust and
   Python. It differs from the order of the binary CIDs, because the
   base64url alphabet is not in ASCII order. Refuse a repeated `key/id`
   within a class. The P105 pack defines the two classes and their order below.
6. **Embedded proof.** A record that proves possession of its own key, such
   as the P105 enrollment, carries `proof` with `suite`, a `key/id` equal to
   the record's `key/id`, and the components. The expected key is the
   record's own descriptor; the proof confers no authority.

**P105 pack signatures.** A detached file carries exactly one entry for the
pack's `signatures[]`. The entry shape selects the verification inputs before
either component is checked. Both rows sign the same `M` from rule 1.
Supply the signing domain once, in `ctx`. Each component takes `M` itself
as input. The ceremony displays its digest for comparison.

| Entry, in assembly order | Domain in `ctx` | Expected signer and effect |
| --- | --- | --- |
| Bare §7.2 composite record | `federation-root.v1` | Use the strong suite for the explicitly appointed Guardian roster. Apply P105 C2 and C3 to the predecessor and draft under [P076-044](076-federation-identity-and-network-selector.md#guardian-root-signing-policy). A valid signature also supplies C1 for that CID's own new root seats. Listing an attestor alone neither requires nor authorizes a bare root signature. |
| Closed object with exactly `schema` = `federation-root-custody-consent.v1` and `proof` = §7.2 composite record | `federation-root-custody-consent.v1` | Resolve `proof.key/id` against the descriptor newly appointed outside the designated pack-signing role in the signed draft, including a `federation-root` seat used only for endorsements. Verify descriptor, CID, both components and every applicable rule's suite requirement. This evidence supplies C1 only. |

P105 compares designated pack-signing seats separately from the other
`(org/id, purpose, key/id)` assignments in the draft and its digest-linked
predecessor (empty sets at Genesis). Promotion requires a fresh bare
record even with the same org, purpose and key. One consent covers all
of that CID's other new assignments. A holder newly appointed to both
classes supplies one entry of each kind. Require bare entries first,
wrapped entries second, and rule 5 order within each class. Refuse
unknown shapes and superfluous consents. A valid consent under the
strong suite still contributes zero to C2 and C3. [P105 §7](105-swarm-genesis-founding-ceremony.md#custody-consent)
owns the assignment comparison and quorum evaluation.

**P104-012 acceptance (2026-11-29, Node `8d1bb41c3`).** On Rust 1.88.0
and independent OpenSSL 3.6.4, both production Rust signatures verified
in OpenSSL and both fresh OpenSSL signatures verified in Rust. The exact
V1 and V2 public keys and both deterministic S1 components matched the
public corpus. Both readers refused mutations of the message, domain,
CID, or either signature component. Rust checked the 255-byte context
boundary. The generic signer refused all four reserved composite and
fixture domains under wildcard authorization in both legacy signing modes.
The tested Node tree is `816d70177229abf276cbf0bf3d9ed5f7601fc107`.
The runner is `node:tools/acceptance/fed-crypto/run-composite-signatures.sh`.
The crypto, signer and existing helper suites passed 55, 60 and 3 tests
respectively. P104-016 owns descriptor admission and P104-020 owns the
typed custody and record-level checks.

**Backend.** `aws-lc-rs` 1.18.1 signs ML-DSA with an empty context only (see
Context), so it cannot produce these signatures. P104-012 qualifies the
component backends with primitive vectors in Rust and Python using a
supplied CID, context and payload. P104-020 checks the complete record
profile on shared enrollment and pack fixtures. P105-014 exercises the
ordinary genesis host and ceremony tool with those vectors. Compare public
keys, CIDs, contexts and payload bytes, verify signatures in both
directions, and compare assembled packs from the same detached records.
Independent hedged signing operations may produce different signatures.

**Custody suites.** Each custody rule in the root declares `custody/suite`.
The schema fixes minima: the strong suite for `federation-root`, for every
rule held by Guardian keys and for `software-release`, whose keys form the TUF
`root` role. Other rules choose from the list of admitted suites, and a client
refuses a signature below its rule's minimum.

**Service records at the proposed cutover.** Reuse the same context
and component checks for [P024-014](024-capability-passports-and-network-ledger-delegation.md#service-scope)
and [P076-049](076-federation-identity-and-network-selector/service-evidence-baseline.md#bytes).
Their profiles own the projections, role domains and expected signers.
The two v2 service acts use their distinct schema literals as domains.
The inner records survive in the signed pack payload. Bare service
records never count as C1 consent, root approval or Electum ballots.
Exchange SE09–SE10 inputs and results in both languages before cutover.
The P104-020 Genesis result alone covers none of these service fixtures.
Use [P076-050 SI09–SI10](076-federation-identity-and-network-selector/service-evidence-implementation.md#corpus)
for the service projections. Keep the two passport role domains,
passport withdrawal and both v2 service domains separate. Exercise
typed signer entry points and the generic signing refusals in P037.

#### 7.3 Keys and identifiers {#73-keys-and-identifiers}

- ML-DSA-87 keys derive from a 32-byte seed (FIPS 204 internal key
  generation), SLH-DSA-SHA2-256s keys from three 32-byte seeds, and Ed448 keys
  from a 57-byte secret, each under its own purpose from the source the
  table below names for the role.
- **Fact.** `aws-lc-rs` builds ML-DSA keys from seeds
  (`PqdsaKeyPair::from_seed`) but signs without a context (§7.2). SLH-DSA and
  Ed448 need further implementations; the choice is Open Question 8.

**Recovery per role.** [R5](#review-decisions-r1-r7) sets the entropy floor
for new software Guardian keys. P059's mnemonic role root is the
64-byte BIP39 seed with the existing empty BIP39 passphrase
(`identity::participant_root_material_from_seed_phrase`). The historical
Ed25519 signing branch alone then follows SLIP-0010 at `m/44'/2268'/0'`.
The local envelope unlock passphrase belongs to P031. P104-008 freezes
the full purpose labels, source bytes, KDF salt, expansion and output slices
for its identity and envelope roles. P104-007 and P104-026 own the node
session roles proposed below for review after the v1.0 descriptor freeze.
Start with the existing HKDF role derivation
(`crypto::derive_role_seed_v1` currently outputs 32 bytes). Pin the existing
32-byte vectors as well as the longer outputs in Rust and Python. Each
literal derivation label below is the complete ASCII HKDF `info` under
salt `orbiplex-role-derivation-v1`. A binding purpose names the allowed use
of the resulting key (§7.7).

| Role | Secret source | Derivation: label, output | Restored from |
| --- | --- | --- | --- |
| Participant signing (`mldsa87+ed448@v1`) | BIP39 role root above | `orbiplex/v1/participant/sign/mldsa87` (32 bytes) and `orbiplex/v1/participant/sign/ed448` (57 bytes) | The phrase |
| Participant static key agreement (§7.7) | The same role root | P059's `derive_role_seed_v1` uses the full label `orbiplex/v1/participant/kem/xwing-768` to derive one 32-byte packed X-Wing seed (§3.1). The binding purpose remains `participant/dh`. | The phrase restores the same static public key, descriptor and CID and permits decapsulation of earlier ciphertext. P104-018 owns mailbox key retirement and backup. |
| Guardian (`mldsa87+slhdsa-sha2-256s@v1`) | A phrase of at least 256 bits of entropy (24 words) used for this role, or a hardware backend | `orbiplex/v1/guardian/sign/mldsa87` (32 bytes) and `orbiplex/v1/guardian/sign/slhdsa-sha2-256s` (one 96-byte expansion) | That phrase, or the hardware's own recovery |
| Node identity and envelope KEMs | Independent random material from the operating system per purpose and suite, including a 32-byte packed seed for each retained `p384-mlkem1024@v1` key (§3.3) | None | The node backup restores the identity and its backed-up static keys. P104-018 governs retention and exclusion of retired mailbox secrets. Succession requires access to the predecessor's signing key |
| Proposed node static session key, `session-x25519+mlkem768@v1` | Fresh 32-byte OS seed per key generation, private to this node, suite and `session` purpose | `orbiplex/v1/node/session/x25519-mlkem768/x25519` (32-byte X25519 input) and `orbiplex/v1/node/session/x25519-mlkem768/mlkem768` (64-byte FIPS 203 `d ‖ z`) | The node backup restores this seed with its purpose, suite and generation. Match the expected static descriptor CID before enabling the signer handle. |
| Proposed node static session key, `session-p384+mlkem1024@v1` | A separate fresh 32-byte OS seed per key generation under the same provisioning rule | `orbiplex/v1/node/session/p384-mlkem1024/p384` (48-byte big-endian scalar candidate) and `orbiplex/v1/node/session/p384-mlkem1024/mlkem1024` (64-byte FIPS 203 `d ‖ z`) | The same node backup check, using this suite's descriptor and generation. |
| Nym and routing identities | An independent random seed per nym or routing subject in the encrypted vault (P059 §4) | Separate signing component purposes and one X-Wing seed purpose in the corresponding P059 role namespace | Participant phrase and the P059 recovery-bundle snapshot rewrapped for export, plus the destination unlock/provisioning step. The operational vault has its own secret |
| Private mTLS keys (§7.5 rule 7) | Node | Own P059 purpose | Reissued; leaf certificates are short-lived |

For the software Guardian, feed the one 96-byte SLH-DSA expansion to
key generation as bytes `[0..32)` for `SK.seed`, `[32..64)` for
`SK.prf` and `[64..96)` for `PK.seed`. The separately labelled
ML-DSA expansion is 32 bytes. The participant Ed448 expansion is 57 bytes.
These lengths and slices are part of the role contract. The historical
32-byte role API retains its HKDF inputs and output.

The P105-014 software trial can implement this derivation after P104-012
with a 24-word software Guardian phrase. P104-004 is required for the
remaining bound KEM recovery work under P104-008.

Session ephemerals and encapsulation coins come from fresh handshake
randomness and stay out of the static key backup. Recovery of a retained
session key must reproduce both component public keys and permit a fresh
handshake under the current binding. The proposed P104-026 derivation
feeds the separately labelled 48 bytes to the §3.3 scalar check
(`1 ≤ scalar < n`). On rejection, new provisioning draws a fresh session
seed before publication. Restore fails if the backed-up seed yields an
invalid scalar. Pin
these outcomes and the independently derived public key before freeze.

The node is the only role with a defined source and recovery path for a
retained `p384-mlkem1024@v1` agreement key in this revision. P059 defines
X-Wing for the participant, nym and routing agreement roles. Adding P-384
to any of those roles requires a source, a distinct purpose-specific
derivation or provisioning contract, and a restore vector. A policy floor
cannot create such a binding. Where `require-cat5` applies, a role with
only X-Wing receives `kem-policy-unsatisfied` (§7.4).

- **Inference.** A key is no stronger than its source. Deriving two
  category-5 keys from a 12-word phrase (128 bits of entropy) adds no
  entropy, so new software Guardian keys need a source of at least 256 bits: the
  genesis wizard generates 24 words and refuses a 12-word phrase for the
  Guardian role (P105 §5). **Speculation.** Grover's algorithm would in
  principle cut the search over a 128-bit phrase further; the practical cost
  is unknown. Existing 12-word phrases keep restoring participant keys.
- Expected results for P104-008: an old 12-word phrase restores the
  historical participant `did:key` and the new participant keys, but no
  Guardian key and no nym. The phrase with the exported recovery snapshot
  restores the included nym and routing seeds through P059 import. The
  destination opens or provisions its operational secret. A copy of the
  operationally sealed vault plus the phrase alone is insufficient.
  For each retained X-Wing role, verify the expected public descriptor
  and CID after restore, then open ciphertext sealed before backup.
  A wrong seed must fail the expected-CID check before the key is installed.
  A node backup restores the node identity and the static key-agreement
  keys included under their retention contract.
- `node-id` is `node:did:obx:u…` over the CID of the node's
  `mldsa87+ed448@v1` descriptor (§7.6). Every consumer of
  `node:did:key:z6Mk...` identifiers (P014, P034, Seed Directory, AD, INAC,
  fixtures) moves to it in one cut-over; historical artifacts keep their
  `did:key` meaning. In particular the
  [P105-005 common pack](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#routes)
  uses the new ID for both peers and directories.
  [P076-049](076-federation-identity-and-network-selector.md#service-evidence-cutover)
  owns the corresponding service proofs and withdrawals before D9.

##### Private direct copies at P104-013 {#f2f-cutover}

Apply [R6](#review-decisions-r1-r7) to both AD and INAC.
The [P024-F2F-002 probe plan, revision 1](024-capability-passports-and-network-ledger-delegation.md#f2f-probes-r1)
is frozen for the optional composite consent, withdrawal and personal
caller proofs. Node trials remain open. Reuse P104-016 and P104-020.
Test the switch with an unsupported peer and an outstanding V1 hold.
Refuse legacy live authority even with a warm cache. Verify historical
bytes separately. Check the
[F2F06 transition](040-custodial-redelivery-and-tombstones.md#f2f-cutover)
before claiming recovery across the switch. An unavailable F2F profile
stays disabled and does not delay the common identifier cutover.

For the private carrier use
[FW04](042-inter-node-artifact-channel/f2f-wire-probes.md#fw04) to
measure the complete encoded exchange, including the composite caller
proof. Repeat [FW08](042-inter-node-artifact-channel/f2f-wire-probes.md#fw08)
with current peer and Agora selectors. Record support for each signed
payload family separately from support for the transport identity.

#### 7.4 Key-agreement policy

P104-007 and P104-026 review the session column before standardizing the
session profiles. Carrier and envelope selections follow their own columns.

| Policy level (`kem/policy`) | TLS group | Envelope KEM | Proposed P014 session suite (outside v1.0) | Behaviour |
| --- | --- | --- | --- | --- |
| `default` | X25519MLKEM768 | `x25519-mlkem768@v1` | `session-x25519+mlkem768@v1` | General traffic and varied clients |
| `prefer-cat5` | SecP384r1MLKEM1024 then X25519MLKEM768 | `p384-mlkem1024@v1` then `x25519-mlkem768@v1` | `session-p384+mlkem1024@v1` then `session-x25519+mlkem768@v1` | Controlled nodes when both ends support the profile. TLS sends a key share only for the preferred group and uses HelloRetryRequest otherwise. A fallback to 768 provides no category-5 guarantee. |
| `require-cat5` | SecP384r1MLKEM1024 only | `p384-mlkem1024@v1` only | `session-p384+mlkem1024@v1` only | Where policy demands a category-5 component. Refuse an unmet floor with `kem-policy-unsatisfied`. |

Rules:

1. **Controlled nodes** are declared as data in the operator's local policy.
   By default, nodes bound to the same operator (`node-operator-binding.v1`)
   use `prefer-cat5`.
2. **Server side.** A TLS server selects the group before it sees the peer's
   identity. Enforce the listener floor at negotiation. Once the peer is
   authenticated (by the P014 signed exchange or private mTLS), check the
   observed group against that identity's effective minimum. Close on a
   mismatch before dispatching application traffic. A client with a known
   peer minimum also applies it before sending data.
3. **Recording.** Record the locally negotiated group for the TLS
   connection and the selected P014 profile and its static session suite. The P014
   peers sign their supported session suites and their observed carrier
   group (§4). For a direct carrier check the signed group against the
   local observation. A report about another TLS leg cannot satisfy the
   policy for this leg.
4. **Federation floors.** A federation can require category 5 on chosen
   surfaces with a `transport-allowed` or `alg-allowed` floor (P106 §5.2).
5. **External servers.** On outbound routes to external servers, offer a
   hybrid group first and allow a recorded X25519 fallback where policy
   permits. An unsuccessful Orbiplex peer handshake never reclassifies its
   route as external.
6. **Component order is specific to the protocol.** In TLS,
   `SecP384r1MLKEM1024` puts the 97-byte uncompressed P-384 point before
   the 1,568-byte ML-KEM-1024 key or ciphertext. Its 80-byte TLS input
   starts with the 48-byte ECDH x-coordinate followed by the 32-byte
   ML-KEM secret. Native `p384-mlkem1024@v1` puts ML-KEM first in both
   public fields and in the CG combiner. The TLS terminator reports the
   group actually negotiated on its connection. The native signer and
   envelope reader use the family-authorized agreement descriptor.
   [RFC 10024 §4](https://www.rfc-editor.org/rfc/rfc10024.html#section-4)
   and [native contract §3.3](#mlkem1024-p384).

| Group | Client share | Server share |
| --- | --- | --- |
| X25519MLKEM768 | 1,216 bytes | 1,120 bytes |
| SecP384r1MLKEM1024 | 1,665 bytes | 1,665 bytes |

**Fact (2026-11-29).** The pinned `rustls` provider offers no
SecP384r1MLKEM1024 (see Context). With that stack, `prefer-cat5` offers only
X25519MLKEM768, and a TLS surface that requires `require-cat5` is unavailable
rather than degraded: it refuses to start, as `private-cat5` does (§7.5
rule 7). **Speculation.** A custom `SupportedKxGroup` over the `aws-lc-rs`
P-384 and ML-KEM-1024 primitives could close the gap before upstream support;
P104-015 evaluates provider support and qualifies the real TLS group. The [native P-384 contract](#mlkem1024-p384) specifies
the RustCrypto implementation and its independent Noble test peer.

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
   surface. **Fact.** TLS 1.3 early data is not protected
   against replay across connections. Content-level replay protection
   has its own evidence. Node checks a persistent `pack_version` floor on
   root restoration and has a peer handshake replay cache. Electum's
   proposed tally admits at most one counted ballot per represented unit. Its
   implementation and acceptance belong to [P103](103-electum-decision-and-voting-substrate.md).
   Every P014 reconnect requires a fresh signed peer
   handshake. A TLS resumption that cannot evidence the required fresh group
   or certificate authentication must use a full handshake before admission.
   In particular, PSK-only has no fresh group, and a PSK handshake has no
   fresh server `CertificateVerify` for `private-cat5`.
   [RFC 9846 §§2.2–2.3](https://www.rfc-editor.org/rfc/rfc9846.html#section-2.2)
3. **No 128-bit suite where Orbiplex controls the choice.**
   `TLS_AES_128_GCM_SHA256` is neither offered nor accepted between Orbiplex
   nodes or on endpoints Orbiplex terminates, following the 256-bit invariant
   (§1 rule 4). `TLS_CHACHA20_POLY1305_SHA256` uses a 256-bit key and suits
   hardware without AES acceleration on public and carrier profiles.
   Outbound connections to external servers offer AES-128-GCM last, as a
   recorded fallback like X25519 (§7.4 rule 5).
   [RFC 9846 §9.1](https://www.rfc-editor.org/rfc/rfc9846.html#section-9.1)
4. **Enforce each required property.** Limit the groups and cipher suites to
   those permitted by the profile. A hybrid group can be paired with the
   classical endpoint authentication specified in the table. Where the
   profile also requires PQ authentication, enforce its allowed
   `CertificateVerify` schemes, leaf keys and certification path (rule 7).
   The admission decision uses the verified properties of the connection
   and records the outcome. A configured preference confers no minimum.
5. **Profile pinning.** Once a peer identity has completed a handshake under a
   profile that requires post-quantum protection, the node pins the required
   properties to the authenticated identity for that surface. A later
   connection must satisfy both the pin and the current applicable floors.
   Pin creation follows successful authentication and policy checks.
   Pins also come from policy, such as an operator relation or a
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
   - the trust path stays deployment-local (P014). Use an offline operator
     CA, or pinned leaf keys bound to `node-id` by a composite-signed
     record. For `private-cat5`, require PQ authentication of each issuer
     link up to the configured trust anchor, or validate the authorized
     leaf pin directly;
   - leaf certificates are short-lived and rotate automatically.

   **Trade-off.** Private mTLS relies on ML-DSA-87 alone for live endpoint
   authentication. A break of that signature would allow impersonation
   on future connections. Confidentiality of past sessions depends on
   their key exchange and session-secret erasure. Support in `rustls` and `webpki` for ML-DSA
   certificates and the TLS 1.3 ML-DSA signature schemes is unverified.
   Until it exists, `private-cat5` is unavailable rather than degraded: a
   service that requires it does not start. `private-classical-auth` is a
   separate profile, labelled as giving no post-quantum authentication.
8. **Parameter choice.** CNSA 2.0 lists ML-KEM-1024, ML-DSA-87, AES-256
   and SHA-384 among its general-purpose parameters. Orbiplex adds P-384
   in its hybrid group. Conformance to a CNSA deployment profile would
   require separate evidence. [NSA CNSA 2.0 FAQ, p. 3](https://www.nsa.gov/Portals/75/documents/CNSA%20Suite%20documents%2009-2026/CSI_CNSA_2.0_FAQ_.pdf)
9. **Every termination point counts.** Locate the peer WSS client and
   server, each HTTPS client and the deployed Room TLS terminator. The
   Room WS listener may receive plaintext WebSocket traffic from that
   terminator. The component terminating TLS must report the negotiated
   group, cipher suite and signature scheme from the connection. Record a
   resumed authentication as such. If a required property cannot be
   established, refuse admission. Minima and pins persist across a restart.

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
rules and permitted mechanism. The signing suites also fix the signature
algorithm and encoding.

| Suite | Public key | Bytes | Permitted mechanism |
| --- | --- | ---: | --- |
| `mldsa87+ed448@v1` | `pk_ML-DSA-87 ‖ pk_Ed448`, encoded as in RFC 10073 §4 and §4.1 | 2,649 | The Orbiplex mechanism of §7.2 |
| `mldsa87+slhdsa-sha2-256s@v1` | `pk_ML-DSA-87 ‖ PK.seed ‖ PK.root` | 2,656 | The Orbiplex mechanism of §7.2 |
| `x25519-mlkem768@v1` | `ek_ML-KEM-768 ‖ pk_X25519` | 1,216 | X-Wing envelope KEM (§3.1) |
| `p384-mlkem1024@v1` | `ek_ML-KEM-1024 ‖ pk_P384` | 1,665 | MLKEM1024-P384 envelope KEM ([§3.3](#mlkem1024-p384)) |

- **The suite fixes the key's use ([R3](#review-decisions-r1-r7)).** Envelope
  keys get descriptors and `key_id`s under the same contract, so envelopes
  and bindings can name them (§3.2, §7.7). Each reader requires the exact
  descriptor suite and use for its operation. A matching CID cannot satisfy
  a different expected use.
- **Session additions (accepted 2026-11-29).** P108 v1.0 admits the four
  entries above. P104-007 and P104-026 review the key roles, ML-KEM
  encapsulation direction, authenticated transcript and key confirmation.
  The review evaluates protection of recorded sessions after later
  compromise of long-term keys. Each accepted addition ships with
  independent Rust and Python descriptor fixtures, if the reviewed schedule
  requires such a descriptor, in a P108 v1.x revision. The schema tag and
  existing descriptor CIDs carry forward.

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

1. The suite is supported, and its use matches the expected use.
2. Strict base64url decoding, with the canonical form confirmed.
3. The exact byte length.
4. Decode each component under its algorithm's rules. Apply the ML-KEM
   encapsulation-key check of FIPS 203 §7.2. In the X-Wing envelope descriptor,
   read the final 32 bytes (`pk_X`) as an unsigned little-endian integer.
   Require bit 255 clear and `u < p`, where `p = 2^255 − 19`. Check the
   received bytes before X25519 decoding. Refuse aliases even if the
   descriptor's CID matches its bytes. Never clear the bit, reduce modulo
   `p` or substitute the CID of a repaired descriptor. In the P-384 envelope
   descriptor, require the 97-byte uncompressed SEC1 `04 ‖ x ‖ y` after
   the ML-KEM key. Both 48-byte big-endian coordinates must be less than
   the field prime and satisfy the curve equation. Refuse infinity.
5. For the Ed448 signing component, require a non-identity point in the
   prime-order subgroup after canonical decoding. Require `A ≠ O` and `[L]A = O`
   for the Ed448 prime subgroup order `L`. This rejects small- and
   mixed-order keys. Apply the same rule in P108 §4.5.
6. Signature verification uses that same validated representation.

The X-Wing descriptor admits one encoding of a Montgomery u-coordinate.
The raw §3.1 KEM still processes `pk_X` and `ct_X` under RFC 7748 and
checks the resulting DH for all-zero. For example, `4` and `p+4` produce
the same nonzero DH for the test scalar. Only `4` passes the descriptor
encoding check. The KEM combiner binds the original share bytes in either case.

For Ed25519 and Ed448, length does not confirm a valid point: the decoder
follows RFC 8032, refusing non-canonical coordinates and encodings from which
no point can be recovered; for Ed448, the low seven bits of the last byte of
the public-key encoding must be zero. For ML-DSA, FIPS 204 states that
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
   Agora v1 record IDs and author signatures use `JcsNfcStringsV1`.
   The two v1 query attestations use the same canonicalizer and label their
   digest `jcs-nfc-sha256-base64url`.
   [§4.1](#query-attestation-digests) · [§4.2](#agora-record-canonicalization)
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
    advertisements. Corpus query dispatch uses JCS, while existing Corpus
    room invitations use the NFC profile. Each family pins its format.
    A family that uses CBOR names its exact profile, because
    RFC 8949 leaves several deterministic variants. A later transport may
    carry descriptor data in another wrapper, but it must rebuild the same
    JCS block; hashing other material would be a new profile with new
    identifiers.
11. **`did:key` is not reused.** Its specification encodes the key type and the
    public-key bytes, so the DID document follows from the DID alone. A digest
    inside `did:key` would change that contract.
12. **Existing identifiers keep their meaning,** including in historical
    artifacts, as P059 key decision 1 already requires for
    `mnemonic -> participant:did:key`. An old `did:key` gets no descriptor
    and no `key_id`: the closed registry admits no Ed25519 suite, so one key
    never carries two identifiers under [R4](#review-decisions-r1-r7).
    Moving from an old identity to new
    keys requires a succession. For nodes reuse the
    [P014](014-node-transport-and-discovery-mvp.md) succession decision.
    Its closed v1 schema requires two `node:did:key` identifiers and two
    Ed25519 proofs. P104-013 specifies a distinct proposed
    `node-succession.v2` for the transition. It carries the successor
    descriptor and binds both identities, the descriptor and a required
    `expires-at` in a common unsigned payload. Exclude both proofs and
    the payload-derived succession id when constructing it. Each key signs that payload
    using its declared profile and the v2 succession domain. Check the old
    Ed25519 proof against the expected predecessor, the composite proof
    against the recomputed successor CID, and apply the existing local
    acceptance decision. Issue the predecessor proof before its write
    cutoff or within an explicitly permitted, dated migration window (§4).
    Endpoint evidence and TLS pins require separate acceptance for the
    successor. Historical v1 proofs retain their v1 reader.
    A participant or nym verifier can carry authority forward only under
    a succession rule of its own family, such as the scoped nym continuity
    of [P015](015-nym-certificates-and-renewal-baseline.md).
    Local recovery of both keys from one phrase is no public succession
    evidence, and P059's vault does not publish identity links.
13. **Key agreement is separate.** ML-KEM and other key-agreement keys are
    authorized by `key-agreement-binding.v1` (§7.7) and rotate without
    changing the identity anchor, as DID Core separates verification
    relationships.
14. **Nym privacy.** A key digest is still a stable, correlatable identifier.
    Nyms and routing identities keep separate descriptors and distribution
    scopes. Their §7.7 agreement bindings travel by controlled direct exchange
    within the corresponding subject's scope, as does `participant/dh` under
    P059-015. P059 uses `participant:did:obx:u…`, `nym:did:obx:u…` and
    `routing:did:obx:u…` as private signing subjects. Until P104-013 only the
    direct binding reader accepts these role-prefixed identifiers. P015 owns
    scoped continuity. Revisit this grammar if P104-013 chooses pairwise or
    scope-specific subjects. Keep both the identifiers and their links out of
    summaries, bundle metadata, directories, advertisements and certificates.
    For [P112](112-nymosium.md#issuance), review the new profile's public
    nym descriptor, participant commitment, sealed evidence, redemption
    proof and status in distinct signing domains. Exclude private role
    IDs and key digests identifying the participant or another context
    from public certificates. Qualify those bindings under P112-003.
    [P112 custody review](112-nymosium.md#reuse) must prove separation
    of the executor's sealed binding from any identity release key.
    Reuse the admitted hybrid envelope and purpose-separated descriptors.
    Verify [P112 notice and standing](112-nymosium.md#notice-and-standing)
    with independent return keys. Test destination substitution, key
    loss and replay. Keep the two [digest purposes](112-nymosium.md#exclusions)
    separate across rotation without a reverse lookup. Use a distinct
    purpose for the [pool locator](112-nymosium.md#return-pool).
    Under P112-003 review the participant and X1 derivations against
    one scoped KDF profile with separate locator and destination
    authentication labels. Verify the X1 proof against the dispatch
    nonce before encryption. Test per-issuance envelope binding, seed
    rotation, erasure, one-use dispatch grants and protected recovery.
    Neither the pool nor eligibility may receive the seed. Refresh
    supplies no participant keys to the executor.
    Record share authentication, independent recovery domains, threshold
    and erasure tests after backup restore. No commitment or KEM alone
    proves those properties.
15. **Self-contained artifacts carry full verification material:** root packs
    (each authorized custody key's descriptor), decision bundles, accession
    and enrollment records, and portable, archival or high-stakes artifacts.
    Their later verification must not depend on a catalogue being available.
    This follows the
    [P032 shared verification contract](032-key-delegation-passports.md#shared-verification-operations):
    bounded exact evidence, no silent lookup, and carried material never
    supplies its own expected authority.
    [P076-048](076-federation-identity-and-network-selector/nymosium-policy-references.md#authority)
    separates pack verification from evaluation of the pinned mandates.
    Carry the latter evidence in a bounded offline bundle. Verify prior
    adoption and detached `sanction-policy` signatures independently.
    P113-003 owns these policy bytes. A P104-020 pack fixture alone
    cannot qualify them.

**Post-Alpha research.** [P112-010](112-nymosium.md#late-context-binding)
evaluates anonymous issuance and local Whisper context binding.
Require two independent post-quantum assessments under collusion
of both offices. Record assumptions, proof sizes, verification
budgets and [conformance vectors](112-nymosium.md#late-context-acceptance)
for each. Neither Alpha nor P104 closure depends on this research.

- **Unforgeability and soundness.** Assess credential issuance,
  holder possession, scoped derivation, revocation and execution
  binding. Reject forged eligibility or extra effective sources.
- **Long-term unlinkability.** Assume an observer archives public
  nullifiers, presentations and custody ciphertexts for later
  quantum analysis. Assess cross-context linkage and identification
  separately from forgery. For an encrypted binding reference use
  the admitted hybrid ML-KEM envelope with fresh randomness per
  act. Independently prove consistency with the credential and
  confinement to the authorized opening. A KEM alone proves
  neither property.

For [private influence counting](112-nymosium.md#private-influence-counting)
review the shared PRF, threshold keys, local ciphertext rerandomization
and proof of consistent issuance and withdrawal inputs as one candidate.
Assess archived public ciphertexts in signed acts, proofs, transcripts
and retained shares against later quantum analysis and later quorum
compromise. Check [epoch isolation and erasure](112-nymosium.md#influence-views)
across backups and recovery paths under [LC08](112-nymosium.md#mpc-acceptance).
Report the limits of destruction evidence, including copies made before
erasure. Approval of a custody envelope cannot qualify this construction.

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
- **Only signing descriptors are DID subjects (accepted 2026-11-29).** A
  signing descriptor supports the signature-based control proof above. A
  key-agreement descriptor keeps its `orbiplex:key:` identifier, but
  resolving it as `did:obx` fails with `NOT_A_SIGNING_KEY` (P108 §5.2). It
  cannot serve as a signing subject or authorize another binding; its
  subject and purpose come from the separate §7.7 authorization.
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

**Freshness has an owner ([R7](#review-decisions-r1-r7)).** P025 distributes signed
status and decides nothing. The artifact family that uses a key decides
whether the status suffices for a new operation, from its admitted sources,
the evaluation time and its locally retained knowledge of revocations, under
the [P032 contract](032-key-delegation-passports.md#shared-verification-operations):
explicit receiver context, no silent fetch. Each family profile states its
outcome for these cases; the defaults are:

| Situation | Default outcome |
| --- | --- |
| Status missing | A new operation that needs the permission is refused (`status-unavailable`); verifying a historical signature is unaffected |
| Two valid statements conflict at one version | Refused (`status-conflict`) and shown to the operator |
| A statement older than the one retained locally | Refused (`status-rollback`); the newer one stays |
| Restart | The highest version seen is persisted, so a restart does not reopen a rollback |
| Known revocation | New operations refused from the revocation's effective time |

The persisted state includes the version and identity of the accepted
statement, conflicts and known effective revocations. A duplicate of the
same signed content is idempotent. Equal versions with different signed
content remain a conflict across restart. A lost cache can be refilled from
verified material. Loss of the durable status history requires the family's
freshness evidence before a new operation that needs current permission.
For a historical claim of authorization the family evaluates evidence as of
the claimed time, separately from checking a signature mathematically.

#### 7.7 Key-agreement binding {#key-agreement-binding}

After the cut-over, identity keys only sign: the node descriptor holds
ML-DSA-87 and Ed448 keys, and nothing authorizes the static X25519 key that
today's 3DH derives from Ed25519. The former `pq-key-binding.v1` bound
ML-KEM alone and named Ed25519 as its signer. Under [R3](#review-decisions-r1-r7),
one record authorizes the whole key-agreement set:

```json
{"schema": "key-agreement-binding.v1",
 "subject": "node:did:obx:uAVUTQ...",
 "purpose": "ad-mailbox",
 "key/id": "orbiplex:key:uAVUTQ...",
 "key/descriptor": {"suite": "x25519-mlkem768@v1", "public-key": "..."},
 "generation": 4,
 "not-before": "2026-12-01T00:00:00Z",
 "not-after": "2027-01-01T00:00:00Z",
 "supersedes": "orbiplex:key:uAVUTQ...",
 "proof": {"suite": "mldsa87+ed448@v1", "key/id": "orbiplex:key:uAVUTQ...",
           "mldsa87": "...", "ed448": "..."}}
```

1. **Whole set.** The descriptor's suite fixes both keys, their order and the
   algorithms (§7.6), so the binding covers the classical and the
   post-quantum key together, never ML-KEM alone. The subject's identity key
   signs the JCS bytes of the binding without `proof`, under domain
   `key-agreement-binding.v1` (§7.2). Verify `subject` against the expected
   subject and its signing descriptor, then match `proof.key/id` to that
   descriptor. The outer `key/id` must instead match the recomputed CID of
   `key/descriptor`, whose suite must allow key agreement. This is an
   identity authorization of another key, distinct from an enrollment
   proof of possession.
2. **One purpose.** A P014 peer requires a verified node binding with
   `purpose = session` and the exact session static suite selected by its
   signed handshake profile. Envelope families admit only their envelope
   KEM suites under the appropriate purpose (`ad-mailbox` or `agora-vault`).
   Check both values before invoking a signer. P059 agreement roles use
   `participant/dh`, `nym/dh` and `routing-subject/dh`. Each binding names
   and is signed for the subject at that scope. Provision separate key material by purpose. Issuers refuse a second
   purpose for the same key, and recipients refuse observed conflicting uses.
   On local provisioning or import, compare the public components against
   the node's known keys for other purposes. Refuse a repeated static
   component across session and envelope uses in either registration order,
   even under a different suite and CID.
3. **Validity.** Require `not-before < not-after`, an evaluation time in
   the half-open interval and the maximum lifetime specified by the family.
   S023 verifies the exact binding and the [signed mailbox epoch](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#signed-mailbox-epoch-record)
   as a pair before deriving the epoch's write and receive boundaries.
4. **Rotation and selection.** Track generations separately for each
   `(subject, purpose, suite)`. The first binding omits `supersedes`; each
   rotation increases the generation and identifies the preceding key in
   that stream. P059 v1 also permits renewal with a higher generation and
   the same `key/id` in both `supersedes` and `key/id`. The issuer must know
   the current generation, including any effective revocation. Its maximum
   interval is 365 days. Revocation of the static key is terminal across all
   its renewals for that root and suite label. To revoke, authenticate a binding
   for that same subject, purpose, suite and key. Current status is unnecessary.
   The [stopped P059 ceremony](059-participant-and-nym-key-role-derivation.md#revoking-participant-agreement)
   verifies the retained binding against the recovered key index and records
   the terminal restriction before returning the signed fact.
   The signed generation identifies the source binding. A P059 local
   issuer reuses the exact earliest retained revocation when it is
   effective by the requested time. An earlier effective time adds a
   signed fact. Check the successor link against the known predecessor.
   A gap needs the intervening evidence or a family-authorized fresh
   checkpoint. Compare verified content without the randomized proof.
   A different binding at the same generation is a conflict, including
   when it names the same key with different validity. In an admitted
   effective prefix, a signed body that differs from the retained revision
   at that generation is also a conflict. An absent effective generation
   leaves current status unavailable. Persist the highest effective
   generation and its binding identity. Advance the durable
   evaluation clock even when an attempted write is refused. A verified
   future binding may be retained pending its `not-before`; it cannot
   authorize an early write or displace the current binding. Once the
   successor takes effect, expiry, revocation or a conflict cannot revive
   an older generation. For a new write, first
   apply the effective §7.4 policy to the admitted suites, then use the
   current valid binding of the selected suite. For P059 live receipt, match
   the authenticated recipient key against the current local binding. A
   previously observed, older generation for the same key can identify an
   in-flight message after renewal. Concurrent category-3 and
   category-5 offers can coexist. A larger generation in another suite
   cannot override a policy minimum. P104-018 owns mailbox secret retirement.
5. **Revocation.** `key-agreement-revocation.v1` names the subject,
   purpose, suite, generation, key identifier and effective time. The
   subject's identity key signs the JCS bytes without `proof` under the
   distinct domain `key-agreement-revocation.v1`. Retain an authenticated
   revocation even if its binding arrives later. Apply §7.6 freshness.
6. **Cache loss.** Refill discarded bindings from a source admitted for
   that subject and purpose and check them against durable state. For the
   three P059 roles, reacquire the binding through controlled direct exchange
   in the original subject's scope. S023 admits a signed advertisement
   hint for `ad-mailbox`. The sender verifies both referenced records
   independently under the [S023 discovery contract](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-advertised-epoch).
   After loss of durable state, require the family's evidence for a
   current binding. A matching signature and unexpired interval alone
   cannot establish currency. Refuse a write lacking an admissible binding
   (`ka-binding-unavailable`). Surface a detected conflict or rollback
   under its §7.6 reason. Under the
   [§4 local recovery rule](#4-algorithm-agility-contract), a P059 handle
   restored without durable status is `recovery-only`. A retained key can
   open local data after revocation. An old signed binding can establish
   the expected historical key. Activation, live receipt and new writes
   require admissible current status. Restore never mints a replacement
   binding with a new interval. The
   [P059 provider pin](059-participant-and-nym-key-role-derivation.md#device-enrollment-and-explicit-publication)
   identifies whose response to verify. Even an independently approved pin
   establishes neither the current head nor permission to write.
   Apply the [S008 one-of-one head policy](../60-solutions/008-agora/008-agora.md#recovery-head-policy)
   to both owner and delegated queries. Replicas of one provider and
   repeated signatures never supply independent votes.
   Apply `require-cat5` when selecting a recipient for a new write. An
   existing X-Wing envelope remains recoverable locally.
7. **One contract.** P104-004 defines it; session v2 (P104-007 and P104-026), the AD
   mailbox (P104-005), Agora vault wraps (P104-006) and participant roles
   (P104-008) consume it. OQ2 selects the discovery route per purpose.
   Keep the three P059 bindings out of public catalogues, advertisements and
   publicly projected vault or recovery metadata. Existing subject-scoped
   delivery proofs retain their own wire contracts.

##### Correspondent adoption receipt {#correspondent-adoption-receipt}

The operator pins a dedicated signing key for one correspondent, relation
and subject scope. The pin comes from controlled exchange, never from the
receipt. Refuse reuse across correspondents, relations or subject scopes.
After theft, confirm the pin independently of the lost profile. Separate
keys limit linkage by third parties. The owner knows the correspondent.

The correspondent signs only after committing the authenticated revocation
to the history that governs its write selection. The receipt carries the
SHA-256 of the exact received record and the earliest effective time for
that key in the committed history. An earlier restriction takes precedence.
The receipt names no subject or node. An exact retry returns the stored
receipt, even if a later commit further restricted the key.

The receipt records one historical adoption. It grants no authority,
releases no local hold and does not cover another device or a restored
copy. Storing a file or a provider snapshot cannot establish adoption.
The first live family that retains foreign agreement history owns the
schema, implementation and qualification.

For [P059 roles](059-participant-and-nym-key-role-derivation.md#correspondent-adoption),
P104-013 must demonstrate controlled delivery and offline retry for
`participant/dh`, `nym/dh` and `routing-subject/dh`. Deliver a revocation
before the binding and verify after restart that the real writer cannot
select that key once the restriction takes effect. With an earlier
restriction already in force, check both the new digest and the earlier
time. Lose the reply after commit and repeat the request. Require the
same receipt. Reject cross-scope key reuse and unconfirmed pins after theft.

## Invariants

- New writes use the current suite for their family and purpose. A legacy
  write requires explicit, dated, visible permission.
- Content AEADs and Orbiplex-controlled TLS use 256-bit keys (§7.5).
- Callers of signer operations never receive private key material. Each
  custody owner controls its own generation, storage and recovery boundary.
- An unknown algorithm id is refused, never replaced by a default.
- Every composite signature verifies all of its components; a record missing
  one is refused.
- Each admitted key agreement meets its policy level. A `require-cat5`
  surface refuses a lower group or suite.
- A signature below its custody rule's suite minimum is refused.
- Orbiplex nodes never send or accept TLS early data.
- Protected application traffic is admitted only when the authenticated
  peer and the measured connection satisfy the active floor and pin (§7.5).
- A `key_id` covers every component key and the verification profile; a
  digest never replaces the key inside `did:key`, and existing `did:key`
  identifiers keep their meaning.
- A mailbox envelope whose sender is not confirmed never reaches INAC or the
  peer artifact store.
- A key-agreement key is used only under a valid binding signed by its
  subject's identity key for that purpose.
- A historical signature stays verifiable under its own suite after the
  write cutoff of that suite.
- A key is never stronger than its secret source; new Guardian keys come from
  a source of at least 256 bits.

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
- **Mailbox discovery (accepted for isolated S023, 2026-12-13).**
  P014 advertisements need to stay small. A sender also needs to
  distinguish two signed pairs for the same generation. Carry only the
  existing epoch reference in an optional signed annotation. Inline
  signed records would enlarge every refresh. A new P025 binding store
  would add ordering and visibility obligations to discovery. Controlled
  exchange costs a separate handoff and keeps adoption with the sender.
  The hint links announcements for the epoch. Revisit disclosure and
  signer admission at the P104-013 cutover before production use.
- **Mailbox forward secrecy (`2026-11-29`).** Options: drop the claim; keep
  it as a requirement. Decision (project owner): a requirement; P104-005
  depends on the AD design P104-018 (§6.1). Consequences: the mailbox v2
  envelope cannot freeze before that design; the sender-ephemeral flow is
  documented with its real limit.
- **ML-KEM backend (`2026-11-28`).** Options: `aws-lc-rs` alone (no safe
  seed-based generation; unsafe FFI is forbidden), two backends (`aws-lc-rs`
  for random keys, RustCrypto for derived ones), or RustCrypto `ml-kem` alone.
  Decision: RustCrypto `ml-kem` alone. One primitive keeps one implementation,
  seeds replace expanded keys at rest, and P059 derivation needs no workaround;
  the cost is one new pinned dependency.
- **Native 768 KEM (`2026-11-29`, after R1).** The project owner selected
  X-Wing draft-11 for `x25519-mlkem768@v1`. Section 3.1 records the HKDF
  alternative, the outside-TLS rationale and the wire and private-key
  contracts. The owner accepted RustCrypto and BoringSSL as the P104-003
  interoperability pair and a private L0 sender built from RustCrypto
  primitives. It computes the recipient DH once and passes the checked
  result to the combiner. P104-003 and P104-008 own the [evidence for suite freeze](#xwing-freeze).
- **Native 1024 KEM (`2026-11-29`, after R1).** The project owner selected
  CFRG `MLKEM1024-P384` for `p384-mlkem1024@v1`. The earlier HKDF
  candidate was never frozen. The native descriptor uses PQ-first order,
  which changes its CID for the same component keys. P104-016 owns the
  public format. The owner accepted RustCrypto and Noble as the P104-025
  interoperability pair and a private P-384 adapter in Node's L0 crypto layer.
  It decodes the scalar and the peer's SEC1 point once at their byte boundaries.
  P104-025 owns native qualification. P104-014 owns the policy floor. [Selection and freeze criteria](#mlkem1024-p384).
- **Agora record and custody hashes (accepted by the project owner, 2026-11-29).**
  Keep `sha256:` for record addresses and all references to them. In
  `org-custody-decision.v2`, use `sha512:` for the single
  `target/record_digest` approved by the quorum. Historical v1 decisions
  retain their original SHA-256 verification. P104-023 owns the
  [record address](#agora-record-canonicalization). P104-024 and P076-042
  share the [custody target](#agora-custody-decision).

#### Review decisions R1–R7 {#review-decisions-r1-r7}

The project owner accepted these seven design decisions on **2026-11-29**.

| ID | Accepted decision | Tracker |
| --- | --- | --- |
| R1 | **KEM boundary (§3).** The native L0 KEM operates on fixed-length bytes without an application-context parameter. The envelope binds its family-defined context in the JCS key schedule (§3.2). The subsequent owner decisions select X-Wing for the native 768 suite and MLKEM1024-P384 for the native 1024 suite. | P104-003 and P104-008 qualify X-Wing. P104-016 fixes the descriptor from public V4 bytes. P104-025 qualifies MLKEM1024-P384. |
| R2 | **Composite signatures (§7.2).** Each component binds the suite, family domain and binary CID of the signing descriptor in `ctx`. In a root pack, assemble bare root signatures first and wrapped C1 consents second. Within each class sort by the ASCII bytes of the full `key/id` text. Reject a duplicate within a class. A dual-role CID may occur once in each class under its respective domain. A wrapped consent contributes zero to C2 and C3. | P104-012, P104-020, P105-003, P105-005, P105-014 and P108-003 |
| R3 | **Agreement keys (§7.6–§7.7).** One closed descriptor registry covers signing and key agreement. The suite determines the allowed use. A subject signs a `key-agreement-binding.v1` over the complete agreement key set for one purpose, its generation and validity. Rotation preserves the subject’s signing identifier. | P104-016, P104-004 and P104-017 |
| R4 | **Historical identity (§7.6 rule 12).** An Ed25519 `did:key` retains its v1 meaning and gets no descriptor alias. Node continuity requires a locally accepted succession with a legacy predecessor proof issued within the permitted window and a composite successor proof. After cutoff, acquisition of the role requires independent authorization or recovery. Endpoint evidence and TLS pins require their own acceptance. | P104-013 with P014 and P108 |
| R5 | **Guardian entropy (§7.3).** New software Guardian keys require at least 256 bits of source entropy. Genesis generates 24 BIP39 words and refuses 12 for this role. Existing 12-word participant phrases remain recoverable. Hardware Guardians use their backend’s recovery procedure. | P104-008 and P105-014 |
| R6 | **End of support (§4).** Each family dates the cutoff for new writes and live admission. Historical signatures remain verifiable under their original suite, with trust evaluated at the witnessed time and anchoring before a component break. Authorized local recovery may decrypt and re-seal data if the keys are retained. It grants no live admission and cannot reactivate retired keys. | P104-001, family migration rows and P104-011 |
| R7 | **Status freshness (§7.6).** P025 distributes signed statements. Each consuming family decides freshness from its admitted evidence. The defaults are `status-unavailable` for missing required evidence, `status-conflict` for conflicting content at one version and `status-rollback` for an older version. Persist the version, statement identity, conflicts and known revocations across restart. Refuse new operations from effective revocation. Evaluate historical authority as of the witnessed time. | P104-004, P104-013 and P104-011 |

### Further trade-offs

Sizes grow: an ML-KEM-768 encapsulation key is 1,184 bytes and a ciphertext
1,088 bytes; an X25519MLKEM768 TLS client share is 1,216 bytes. An ML-DSA-65
public key is 1,952 bytes and a signature 3,309 bytes, so signature migration
costs far more space than key agreement. Under the revised suites (§7.1), an
ML-DSA-87 public key is 2,592 bytes and a signature 4,627 bytes, and an
SLH-DSA-SHA2-256s signature is 29,792 bytes. `aws-lc-rs` is already present and
FIPS-oriented but is C and assembly. RustCrypto `ml-kem` is pure Rust and adds a
dependency, but it is the only safe route to seed-derived ML-KEM keys and lets
the signer regenerate the ML-KEM component from the packed X-Wing seed. Keeping the
primitive behind `node:crypto` lets the backend change without touching
formats.

## Failure Modes and Mitigations

| Failure | Required behavior |
| --- | --- |
| ML-KEM implementation or cryptanalytic break | Hybrid keeps X25519 strength; suite id allows replacement |
| X25519 break by a quantum computer | ML-KEM component keeps recorded `now`-wave data confidential |
| Hybrid offer stripped between Orbiplex nodes | Sign the native offers and selected session suite. Check the observed TLS group against the local policy on the same carrier leg (§7.4). Both checks precede protected traffic |
| Peer without a key-agreement binding | Refuse new `now`-wave writes after the dated cutoff; before it, write v1 only under visible legacy permission; `ka-binding-unavailable` after cache loss |
| Stale, revoked or conflicting key-agreement binding | Apply §7.7 at write admission. Expiry, revocation, conflict or loss of freshness evidence cannot reactivate a superseded key |
| Forged sender in a mailbox envelope | Sender confirmed before INAC admission and caching; `sender-unauthenticated` otherwise |
| Recipient secrets compromised | In the baseline flow, possession of both recipient KEM components allows recorded envelopes addressed to that key set to be opened. P104-018 defines when the delivered design protects earlier messages and which backups remain exposed |
| Correctly sized ML-KEM ciphertext fails the re-encryption check with a valid classical share | The KEM returns a hybrid secret. Opening the original sealed body and tag yields `content-auth-failed` at the [§3.2 boundary](#envelope-implicit-rejection). |
| Root pack larger than a limit on its path | Supported composition fixed and the boundary pack tested end to end (P104-019) |
| Status rolled back after a restart | Highest version seen persisted; `status-rollback` |
| Guardian key derived from a 128-bit phrase | Genesis mode refuses phrases below 256 bits for the Guardian role |
| Data already sealed under v1 | Cannot be fixed retroactively; re-seal where Orbiplex controls storage, expire v1 items where retention allows, state the residual exposure |
| Envelope exceeds relay or homeserver limits | Measure in P104-005/006; cap recipients per vault entry; refuse with a typed reason |
| Backend API churn | Wrapped in `node:crypto`; known-answer and negative vectors guard behavior |
| Provider initialization order selects `ring` | Provider installed at process start; production graph checked for `ring` as a TLS provider |
| One component of a composite signature stripped or swapped | Verify every component over the same preimage with the suite, domain and expected descriptor CID bound into its context (§7.2) |
| Key agreement negotiated below its policy level | Post-handshake check against the peer's class; `require-cat5` offers no other group; typed refusal |
| A pinned peer presents a weaker connection | Evaluate the pin and current floor for that authenticated identity before releasing protected traffic (§7.5) |
| Replayed TLS early data repeats an operation | Early data refused; content-level replay protection independent of TLS |
| Catalogue substitutes a key under a known identifier | Digest of the descriptor recomputed on receipt |
| Catalogue withholds or serves stale signed status | Freshness policy for mutable statements; several sources; status age shown |
| Catalogue claims a role for a valid key | Role bindings accepted only from a root pack, delegation or other adopted trust source |

## Open Questions

1. **Seed-deterministic PQ keys — resolved on `2026-11-28`.** `aws-lc-rs`
   derives ML-DSA keys from seeds but not ML-KEM keys; RustCrypto `ml-kem` is
   the single ML-KEM backend (section 3 and the decision record).
2. **Distribution of discoverable node agreement bindings.** Resolved
   for the S023 X-Wing mailbox on 2026-12-13. A recipient may include the
   [exact epoch reference](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-advertised-epoch)
   in its signed, federation-scoped node advertisement. The sender obtains
   both records separately by controlled exchange and verifies them
   against its admitted roster. This adds no P025 entry kind or lookup.
   The issuer history still controls selection. P104-007 and P104-026 own
   session publication after the P014 schedule review. P059 participant,
   nym and routing bindings stay in controlled direct exchange (§7.6 rule 14).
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
8. **Composite signature backends — selected on `2026-11-29`.** The Node
   backend ADR (`node:docs/development/ADR-PQ-CRYPTO-BACKENDS.md`,
   Node `b0fde93be`) pins the adapters and the OpenSSL 3.6.4 reference.
   A standalone Rust 1.88 probe reproduced V1, V2 and S1 and verified
   contextual SLH-DSA in both directions with OpenSSL. P104-012 repeats
   the checks through Node and reviews the workspace and helper lockfiles.
   P104-025 still owns native P-384 integration. The TLS provider and
   negotiated groups stay under §7.4.
9. **Descriptor encoding — resolved on `2026-11-29`.** JCS under
   `orbiplex-canonical-json-jcs-v1`, addressed by the CID codec `raw`. A
   DAG-CBOR variant considered the same day was withdrawn before any freeze.
10. **DID method name — resolved on `2026-11-29`.** `did:obx`, replacing
    `did:opx` the same day (P108 D1); registration in the W3C registry
    follows the descriptor freeze (P104-021).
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
13. **Mailbox v2 mechanisms (P104-018).** [S023's accepted isolated design](
    ../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-design-decision)
    uses random epoch keys and an inner composite sender signature.
    The [wire profile](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-wire-profile)
    specifies the shared bytes for both carrier shapes. S023 owns its
    time authority and backend-specific evidence of physical erasure.
    P104-005 owns fresh runtime qualification. The [retirement contract](
    ../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-retirement-and-bounded-retry)
    separates cryptographic retirement from INAC effect history.

## Next Actions

Order of work after the review of 2026-11-29:

1. **Now, in parallel:** establish the relevant P104-001 inventory slice and
   measure the negotiated TLS group at each in-scope termination point under
   P104-002. Complete the broader inventory in parallel with P104-003 and
   P104-012. OQ8's backend ADR precedes primitive integration.
2. **AD guarantees and the whole key-agreement binding:** P104-018 and the
   contract of P104-004 (§6.1, §7.7).
3. **Signature and recovery contracts:** P104-012, P104-020 and the recovery
   table of P104-008 (§7.2, §7.3).
4. **Dependencies and closure criteria:** the stages below; P104-011 closes
   only after signatures and identifiers are accepted.

| Stage | Rows | Output |
| --- | --- | --- |
| A. Primitives and their vectors | P104-001, P104-003, P104-012, P104-025 (L0), P104-027 | Byte-exact native KEMs and composite signature with full vectors and retained ML-KEM component evidence per parameter set |
| B. Descriptor, CID and DID syntax | P104-016, P104-017 | `key_id`, the closed registry and the `did:obx` grammar (P108); registration (P104-021) on its own timeline |
| C. Signed records of concrete families | P104-020, P104-004, P104-018, P104-019, P104-024 | Record profile, key-agreement binding, mailbox design, capacity budget and Agora custody decision contract |
| D. Switching consumers | P104-005, P104-006, P104-007, P104-008, P104-013, P104-014, P104-015, P104-022, P104-023, P104-025 (integration), P104-026 | Each family moves under its own acceptance |
| E. Closeout | P104-011 | Inventory, end-of-support cases, convergence review |

P104-025 can start the §3.3 primitive vectors after P104-001. Its closing
signer and recovery tests use the P104-004 interface and the public
descriptor from P104-016. P104-026 can integrate the P104-007 handshake once the P104-025 component
vectors and purpose-bound signer support are available. Envelope and backup
qualification stays with P104-025. P104-013 can use the baseline
session while the category-5 variant is being qualified.

P104-002 and P104-010 run beside the stages. After P104-001, the families
can develop their v2 projections, SHA-512 query vectors and unsigned Agora
page reader. Signed v2 rollout and closure of P104-022/023 require the
composite signer and record verifier (P104-012/020) and the integrated
subject/key support in P104-013. P104-024 freezes the custody schema and
vectors for P104-023 and P076-042. P104-023 verifies those vectors against
the rule from the signed root fixture. P076-042 uses the resulting record path to
exercise a ceremony-assembled decision against an active root on both
admission paths. Report that integration under P076-042.
Every integration row names the
owner of the semantics, the real entry point, observable success and refusal,
and the behaviour of old data. Today Node has a root loader, a Python
ceremony tool and an unlock helper. The proposed Guardian enrollment,
Electum bundle and Guardian intervention wire families have no matching
implementation at the reviewed revision. Use fixtures to develop the
P104 mechanisms. The following normal-path results belong to the receiving
proposals and are required for P104-011:

| Family | Semantic owner and acceptance | P104 supplies | Result P104 takes over |
| --- | --- | --- | --- |
| `federation-root` packs and Guardian enrollment | P105-001, P105-014 (enrollment and signing), P105-005 (signed schema and C1), P105-004, P105-006, P105-007, P105-009 (assembly, admission and recovery) | P104-016, P104-020 and the P104-019 boundary fixture | Rust and Python assemble identical bytes from the same root signatures and C1 consents. Installation and restore enforce each class's authority and suite. |
| Service scope, endorsement and withdrawal | P024-014, P025-013, P076-050/051/052 | P104-016/020 and P104-013 for live use | Use SI01–SI10 offline for P076-050. Integrate P076-049 r3 SE01–SE10 and [OA01–OA10](076-federation-identity-and-network-selector/organization-service-decisions.md#acceptance) via [P076-051 SJ01–SJ10](076-federation-identity-and-network-selector/service-evidence-integration.md#handoff) with verified owner evidence, signed P014 advertisements and offline v2 answers. Check historical separation, replay and effective status at the consuming node. |
| Electum decision bundles | P103-017 | P104-020 | A certified bundle verified offline against the expected certifier threshold with carried descriptors |
| Guardian interventions | P107-004 | P104-020 | The intervention verifier checks Guardian signatures and authority as of the witnessed time through an admitted carrier, within the intervention family's own size limit |
| TUF roles | P106-014, P106-004 | P104-012 and the verification inputs from P104-020 | A signed TUF role verified through the updater's metadata path. A signature below the role's suite minimum is refused |

## Implementation Recommendations

The following map was checked against Node `97d2a4ff8` on 2026-11-29.
Paths below are relative to Node unless marked otherwise. Current functions
locate an existing responsibility. The proposed suites, formats and
operations still require implementation.

| Boundary | Change at the existing owner |
| --- | --- |
| Wire contracts and vectors | Author new schemas, valid and invalid examples and golden vectors under Orbidocs `doc/schemas/`. Add the selected mirror targets in `orbidocs:scripts/sync-node-schemas.py`, run `make sync-schemas` and `make check-schema-mirrors` in Orbidocs. In Node, register the family, embedded schema and permitted boundaries in `schema-gate` and exercise the importing and exporting owners. Merely mirroring the schema does not activate a parser. |
| Bytes, structure and identity | At a raw JSON input, call `json-utils::parse_json_strict(bytes, maximum_bytes, maximum_depth)` before a map can discard duplicate fields. Schema Gate takes the resulting value. For a JCS preimage, use `canonical-json::canonical_json_bytes(CanonicalJsonProfile::JcsV1, ...)`. Hash the §7.6 descriptor bytes with SHA-512; the shared digest helper produces SHA-256. CBOR handshakes and legacy preimages retain their family codecs. |
| Algorithm dispatch | `sealer-core::CiphersuiteId` represents an on-wire name. `sealer-service::CiphersuiteRegistry` selects registered symmetric implementations. Follow its typed refusal pattern. Keep the admitted descriptor suites and their signing/agreement uses closed under §7.6. The inventory in P104-001 describes deployed uses and does not authorize any of them. |
| Public evidence and permission | P025 currently publishes specific entry kinds and verifies node advertisements. S023 uses only the signed hint and controlled exchange. If a later profile selects directory publication of the records, implement publish/lookup through `seed-directory/src/{handlers,verify,store}.rs` and `seed-directory-client`. Exercise immutable descriptor lookup by CID and mutable signed binding/revocation as separate cases. The consuming family verifies the expected subject, purpose and freshness, including on a cache hit. Self-contained verification uses the carried material offline. |

For each family, run the real writer and reader, its applicable legacy case,
and refusal of an unknown suite. Distinguish a retained decryptable record,
a retired key and a legacy commitment whose writer discarded the key.
Record changes to crate ownership or runtime surfaces in the existing
capability slice of `docs/implementation-ledger.toml` and regenerate
`docs/IMPLEMENTATION-LEDGER.md` with `tools/generate-implementation-ledger.py`.
The per-task backlog stays in this tracker.

**Reference runs.** Connect two real nodes and read the TLS group from
the connection. For identity, verify a Guardian enrollment in both
directions between Rust and Python, comparing public keys, CIDs and signed
bytes. For storage, exercise the authorized recipient's read after delivery
or restore. Complete the diagnostic path first, then start a fresh
qualification run (`node:DEV-GUIDELINES.md`, "Run the Full Scenario Before
Formal Qualification").
**Emerging abstractions at each stage close.** Consult
`docs/development/REUSE-INDEX.md` for reviewed constructs. Compare the
real uses of descriptor parsing, suite verification and status reading. Share
an operation at the lowest layer that owns its semantics when invariants,
errors, permissions and lifecycle agree. Record consolidation, justified
separation, or deferral with an owner and a return condition in the tracker
(`node:DEV-GUIDELINES.md`, "Retrospective Convergence Review").

### Stored envelopes and discovery in Node

- **Query-attestation migration (P104-022, [§4.1](#query-attestation-digests)).**
  Keep the page projection in `agora-http/src/api.rs` and the body and
  signed-envelope projections in `seed-directory/src/handlers.rs`. Reuse
  `canonical-json` for the bytes and the workspace SHA-512 and base64url
  primitives at the shared digest operation. Preserve the v1 SHA-256
  helper. Seed Directory's current `SeedDirectorySigner::sign` returns a
  single string. Adapt its production node signer to supply the typed §7.2
  proof and the authorized directory identity for v2. Verify both components,
  the expected signer, signed digest metadata and recomputed response digest.
  Introduce version-aware readers before switching writers. Preserve v1
  verification, including its NFC signing bytes and explicit Seed Directory
  `attest` selectors. Agora's UI labels the actual schema; the Python offer
  catalog can read previously stored proofs. Both v1 emitters derive
  `attestation/id` from the digest suffix. Namespace v2 result references
  by family version and digest profile. Preserve the issued v1 references.
  Key cached signed attestations by the complete claim, including issuer,
  query, projection height and validity interval.
- **Agora record migration (P104-023, [§4.2](#agora-record-canonicalization)).**
  Freeze the v2 envelope and test vectors with P035/S008. Reuse the
  creation-only authoring contract at the writer.
  In Node, let `agora-core` map the validated record schema to the existing
  `canonical-json` profile. Share that selection between `id.rs` and
  `signature.rs`, reusing their distinct field exclusions. Route
  `sign_adapter.rs` and `verify.rs` through those operations. Keep the
  authorization domain explicit at the host signer and admit the v2 domain
  in its policy. Where v1 expects one raw Ed25519 value, the v2 adapter must
  return the closed composite proof. Measure a fully signed record with its
  required evidence against the actual authoring and Matrix carrier limits.
  Keep existing v1 helpers for other proof families.
  Keep the v1 typed projection for historical verification. For v2, reuse
  `json-utils::parse_json_strict` at the byte boundary with the caller's
  size and depth limits. Reject duplicate members during parsing.
  Validate and retain the complete admitted JSON value for both
  projections, storage and replay. Derive typed views for field access.
  Preserve the value at the HTTP `records.sign` request, the daemon's
  `AgoraRecord::from_value` boundary and Matrix's `AuthorEnvelopeBytes`
  decoder. SQLite currently serializes the typed record on insert and
  rebuilds it on read. Use the retained v2 value when comparing with an
  original author buffer and when serving a stored record.

    **Field-coverage vectors.** Freeze expected canonical bytes for *each*
    projection independently of Node. Use separate cases for `record/policy`,
    an envelope extension and an extension on one `record/about` item.
    Check the member itself in both byte vectors as well as the resulting
    ID and author signature. Include an admitted extension set to JSON
    `null` versus absent. Use nested members in `content` and
    `author/nym-proof` as positive controls. Check the three named relay
    fields and the whole signature object as exclusion controls.
    Vary `record/id` alone to check that only the signing input binds it.
    Historical v1 fixtures must reproduce the deployed preimages and verify
    under their published IDs even when the retained input has extra fields.

    **Organization authority.** Use the [P104-024 projections](#agora-custody-decision)
    at both the HTTP service and daemon `agora.record.admit` paths. The
    implementations in `agora-service/src/main.rs` and `agora-authority/src/lib.rs`
    currently duplicate the v1 target and quorum preimage builders. Share
    the versioned operations in the authority layer with the P076-042
    ceremony verifier through common vectors. Preserve historical v1
    evidence. [Agora P22](../60-solutions/008-agora/008-agora-backlog.md)

    Deploy readers before enabling v2 authors. Trace v1 literals in authoring
    and consumer contracts. Exercise SQLite's verifying `fetch_by_id`, HTTP
    GET and SSE `Last-Event-ID`, thread projections and Matrix replay.
    On Matrix, the inner record selects the profile independently of the
    carrier version. An older relay's refusal cannot trigger a v1 rewrite.
- **KEM.** In `crypto/src/lib.rs`, `X25519Keypair::diffie_hellman` supplies
  raw agreement. `derive_x25519_shared_hkdf_sha256_v1` already expands that
  one secret and rejects empty salt or info. Preserve its existing callers
  and vectors. Implement X-Wing encapsulation as a private, fallible
  function in `node:crypto`. Reuse `x-wing 0.1.1` for seed expansion,
  key generation and strict decapsulation (`DecapsulationKeyRejectNonContrib`).
  Use the existing exact `x25519-dalek 3.0.0` dependency in `node:crypto`.
  When adding X-Wing to the shipped path, check the normal daemon graph
  with `cargo tree --locked -p orbiplex-node-daemon -e normal -i x25519-dalek`.
  Both callers must resolve to that provider. Repeat the legacy and X-Wing
  vectors on the workspace MSRV and keep the standalone ceremony lock in sync.
  The sender validates the 1,216-byte key and decodes its ML-KEM component
  with `ml-kem 0.3.4`. Generate fresh coins internally. Compute
  `ss_X = X25519(e, pk_X)` once with `x25519-dalek 3.0.0` and check
  `ss_X.was_contributory()` in constant time. On failure return
  `kem-malformed`. On success, feed that same secret and the original
  wire bytes of `pk_X` to the §3.1 combiner using `sha3 0.12.0`.
  Zeroize secret intermediates. Keep the fixed-scalar probe in
  `validate_x25519_public_key` for standalone public-key validation,
  outside the sender path. Run the [sender regression](#xwing-freeze)
  through Node's L0 encapsulation entry point.
- **Native P-384 (P104-025).** Keep the adapter private to `node:crypto`.
  Reuse the ML-KEM backend and the signer's purpose-bound key handle. Decode
  each 48-byte scalar candidate once with `p384::NonZeroScalar::try_from`
  on the byte slice. The pinned implementation checks exact width and
  `1 ≤ scalar < n`. After splitting the 1,665-byte key or ciphertext,
  require a 97-byte SEC1 component beginning with `04`. Parse it once with
  `p384::PublicKey::from_sec1_bytes`. This checks both field elements, the
  curve equation and exclusion of infinity. Retain the typed point for ECDH
  and its original bytes for the combiner.

  On encapsulation, borrow the same scalar for `PublicKey::from_secret_scalar`
  to derive `eG` and for `ecdh::diffie_hellman(&e, peer.as_affine())` to
  derive `eQ`. Encode `eG` with `to_sec1_point(false)`. On key load,
  derive the recipient's uncompressed public bytes once from `d` and retain
  them with the loaded key for decapsulation. On both paths, pass all 48
  bytes of `raw_secret_bytes()` directly to the §3.3 combiner, including
  an all-zero coordinate. Zeroize secret intermediates. Keep caller-supplied
  encapsulation coins and [call counters](#p384-adapter-regressions) in tests.
  [RustCrypto scalar decoder](https://github.com/RustCrypto/traits/blob/8fffd5b1e6c5b9272b18efa967c55a8bd78d0d9b/elliptic-curve/src/scalar/nonzero.rs#L371-L382)
  and [point decoder](https://github.com/RustCrypto/elliptic-curves/blob/ef3a3b10c0ff2f48101591a15b403355c3c7adb7/primeorder/src/affine.rs#L94-L110).

  The TLS provider owns its RFC 10024 layout. The §3.2 empty-salt
  HKDF uses `derive_envelope_aead_key_v1` in `node:crypto` for both native
  suites. Each family validates its context and builds its authenticated header.
- **Matrix.** The daemon wires one `MatrixMailboxSealer` into both
  `MatrixMailboxDeliveryAdapter` and `MatrixMailboxInboundWorker`.
  Keep `NodeStaticMatrixMailboxSealer` (`daemon/src/crypto_host.rs`) as the
  legacy reader. Inject a v2 implementation with the signer and verified
  mailbox binding. `ad-host/src/matrix_mailbox.rs` owns the outer event,
  chunk assembly, execution rechecks and INAC handoff. Specify which inner
  payload versions each outer and chunk version carries. Reassembly currently
  reconstructs a v1 outer event. Compare both outer addresses with the
  authenticated sender and local recipient on direct and reassembled events.
  Validate signed input before decoding it into a JSON map that discards
  duplicate fields. Map family refusal codes to AD's `FailureClass` and its
  retry policy at the adapter boundary.
- **Recorded messages at the starting baseline.** The former
  `messaging-service::build_agora_vault_entry` created a fresh content key
  and stored its digest as `dev-key-commitment`. Its legacy PUT and retry
  path was removed on 2026-12-03 after the historical V1 evidence review.
  The legacy `AgoraVaultStore` upserts by subject and artifact id.
  Its public HTTP projection includes the encryption object. Story-010
  checked stored ciphertext and visibility. The [private v2 reader](../60-solutions/008-agora/008-agora.md#private-recording-client)
  instead authenticates a partition and verifies the visible chain
  against an independent anchor. The producer preserves the prepared
  bytes and recipient decision across an uncertain PUT. A private PUT
  alone does not publish to the legacy store.
- **Contact PSI.** In `contact-catalog-service/src/lib.rs`, `evaluate_psi`
  returns evaluated elements and candidate tokens. The subsequent lookup by
  match token calls `audit_lookup_result` and writes the SQLite audit row.
  Inventory retention at those two boundaries separately. S025 and P058-028
  own the existing caller–entry audit correction. The Ristretto operations
  in `crypto::contact_psi` are independent of those persistence decisions.

### Transport and peer sessions in Node

| Entry point | Change at its owner |
| --- | --- |
| Peer WSS, `network/src/lib.rs` | `wrap_client_tls_stream_with_observation` completes TLS and records the server certificate. `wrap_server_tls_stream` boxes the live stream before the handshake completes. Obtain negotiated facts on both sides while the connection is still accessible. Keep those facts associated with the same session. Preserve WebPKI checks, certificate evidence and the existing I/O deadlines. |
| Peer admission, `peer-runtime/src/lib.rs` and `daemon/src/lib.rs` | The responder's `hello_guard` runs before `accept_responder_hello_with_signer` verifies the signature. Create a pin only after verified peer identity and a successful policy check. The dialer already checks expected identity and certificate pins in `enforce_dial_transcript`. A certificate fingerprint and a minimum crypto profile have distinct lifetimes and keys. Use the same authorized profile decision on the supervisor and direct daemon paths, before capability traffic or session-worker publication. The host supplies current floors and durable pins. |
| Room and HTTPS | `room-wss::connect_room_wss` has a default connector and a host-supplied rustls configuration. The Room listener accepts WebSocket over TCP. For deployments with a terminating proxy, test and report the TLS leg at that proxy. Owner paths for HTTPS include both `seed-directory-client` builders, `agora-matrix-client::AuthenticatedHttpClient` and the per-hop builder in `bounded-http-fetch-host`. Extend `http-runtime::HttpClientBuilder` for shared clients, preserving origin-specific roots, DNS/address binding, redirect policy and host-owned pooling. Required protection must be established before a protected request is sent. The pre-migration check inspected leaf DER after the request. The reviewed implementation also enforces the pin during the TLS handshake and binds the checked response to its connection. |
| Session v2 | `protocol::PeerHandshakeV1::signing_input_v1` defines the signed CBOR projection. Version the hello/ack, their actual signed projection and both Schema Gate directions together. For v2, parse bytes strictly before creating a JSON map: today `network::decode_ingress` calls `serde_json::from_slice` into a `Value`, losing duplicate names before Schema Gate sees them. Freeze the KEM direction, authenticated key references, transcript order and key-confirmation point with P014. In `crypto`, the existing `derive_session_keys_v1_with_dh` converts the remote Ed25519 key to X25519 and salts the KDF with two nonces. Keep it for v1. P104-007 and P104-026 share this handshake and use separate session handles for each static suite. P014 specifies the ordered 3DH inputs, ML-KEM contribution and authenticated transcript for each negotiated session profile. Keep the §3.3 CG combiner within the envelope KEM. Route secret operations through the appropriate signer handle. Today's `network::NodeSelfSigner` and `daemon::signer_integration::HostSignerNodeSelf` assume a node-self key and a 32-byte DH exchange. |

### State transitions to model in Lean

Schedule the following small Lean 4 models before implementing the respective
Rust transitions. Follow `node:DEV-GUIDELINES.md`, “When to Model a Protocol
in Lean”, and the correspondence pattern in `node:messaging-core/lean/README.md`.
The Messaging pilot supplies the method. Each owner defines its own events.

| Owner and decision | Invariant and allowed path | Production correspondence |
| --- | --- | --- |
| P104-004, authorization to use a §7.7 binding for a new write | Within one `(subject, purpose, suite)` history, prepublication alone leaves the current binding eligible. Once a successor takes effect, a new write cannot use the superseded binding. An effective revocation excludes its key. Restart and clock rollback preserve both restrictions. Repeating the same signed facts is idempotent. Conflicting records at the same generation block the choice. A fresh, authorized successor permits a write | Model the planned Rust binding-selection function (proposed `select_write_binding`) over verified facts, the family's freshness policy, its decision time and durable rotation state. Run its traces through a real consumer in P104-005, P104-006 or P104-007. Include loss of the cached descriptor and loss of the durable history as distinct inputs |
| P104-014 and P104-015, admission of a protected peer connection | Once a floor or pin takes effect, a slower concurrent handshake or a restart cannot admit a weaker connection for that identity. A connection meeting the current floor and pin succeeds. An explicit unpin still respects the active floor | Model the planned Rust peer-admission predicate (proposed `admit_peer_connection`) over an authenticated identity, evidence from that same connection and the current policy revision. Carry authenticated results and measured TLS evidence out of the two `network` WSS handshake paths. Apply the host-owned predicate at peer admission in both `peer-runtime` and the direct daemon path, and at the private mTLS boundary that establishes identity. Exercise a stale admission decision racing a stronger pin |

For each model, record the actual Rust function at implementation time, the
reachable allowed trace and the refused traces. Run those traces through both
Lean and the production function. Exercise the assumptions separately at the
real boundary, including durable writes before effects, restart, authenticated
inputs and collection of negotiated TLS parameters. Wire encodings, composite
signatures and KEMs use interoperability and negative vectors.

**Conditional AD model (P104-018 → P104-005).** If the selected design has
an irreversible retirement or consumption transition, S023 specifies the
event that commits it, the backup assumption and late-delivery semantics.
Model a delayed envelope after that event and a valid delivery before it.
Test the same decisions in the Matrix inbound path at
`process_matrix_mailbox_event`: a refused envelope causes zero INAC
admissions and zero writes of admitted artifacts. Physical key erasure and
the contents of backups require separate evidence.

### Signing, identity and custody in Node

- **Signer boundary (P104-004, P104-012).** Start at
  `signer-core::HostSigner` and its typed requests. Today
  `signer-service::SignerEngine` authorizes the caller and domain through
  `DomainPolicy` and resolves a local `KeyRef` using its backend and unlock
  cache. `UnlockedSigningKey`
  holds an Ed25519 seed and derives static X25519 from it. Add separate
  suite- and purpose-bound agreement key handles. Bind each composite
  signing context to the public descriptor of the selected local key.
  Preserve caller authorization, reserved signing domains, revocation, unlock
  scopes and audit in both the daemon and offline compositions. Expose
  decapsulation to a middleware caller via `signer-http` only if that
  consumer has a declared host capability. Binding freshness and permission
  to use a remote key belong to the consuming family.
- **Public identity (P104-013, P104-016, P104-017).**
  `participant-id-core::ParticipantId` validates the public syntax today.
  `crypto` constructs scoped identities from multibase Ed25519 keys.
  Keep identifier parsing usable by low-dependency callers. Supply the
  descriptor explicitly to the operation that checks its CID, component
  keys and use. Resolving a trusted subject, looking up a descriptor and
  enforcing current status are three distinct calls. P025 currently has
  a closed `SeedDirectoryEntryKind`. Any new published entry needs its own
  contract and read path, with no grant of authority from discovery.
- **Key sources and recovery (P104-008, P104-013).** Keep role expansion in
  `crypto`, mnemonic import in `identity/src/seed.rs`, per-item seeds in
  `pseudonym-vault` and file custody in the daemon. Trace the normal
  `identity_store::ensure_node_identity` startup and the profile archive
  restore path before changing the on-disk identity. For nyms and routing
  subjects, exercise `recovery_snapshot_for_export` and
  `recover_snapshot_for_participant` in `daemon/src/pseudonym_vault_runtime.rs`:
  export rewraps under a recovery-export secret; ordinary local access
  uses the operational secret. Verify identifiers and usable keys after
  a restart from the restored data directory.
- **Genesis pack (P104-019, P104-020).** In the ordinary startup path,
  `DaemonConfig::apply_federation_root_pack_defaults` reads the file and
  `parse_federation_root_pack` currently uses `serde_json::from_str`.
  Restore runs `parse_json_strict` first, then reparses. Today the inclusive
  1 MiB raw-byte limit and depth 64 apply on restore. Python's
  `federation_root_ceremony.py` reads with `json.load` and its current
  writer emits indented JSON with a newline. In the revised paths, bound the
  file read before parsing or canonicalizing it. Use one strict parse of
  the original bytes in Node for startup and restore and retain those bytes
  for the pack digest. Schema Gate checks the parsed shape. For assembly,
  preflight the selected signers under the [byte budget](#root-pack-byte-budget)
  and check the actual final bytes before publishing the file. Apply the P105
  family-specific input profile before signing or verifying. Replay the
  [complete signed examples](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#vectors)
  in addition to the P104-020 preimages. Dispatch the two closed
  pack entry shapes at the root boundary.
  Pass the expected descriptor, domain, suite and `M` to the shared §7.2
  verifier. Keep verified C1 signers separate from the signers eligible for
  predecessor and current root quorums. Test real data-directory packs
  with signature verification enabled,
  including the byte and nesting limits; the bundled fixture has its own
  digest-pinned exception. The legacy participant unlock operation returns
  an Ed25519 key record to its caller. The software Guardian path instead
  uses the helper's dedicated signing operation. It checks the canonical
  preimage for the selected family before opening the encrypted profile
  and returns the public proof. Hardware signers follow the same operation
  boundary. The daemon's `offline_signing::sign_once`
  has a separate package-import policy. Genesis owns its offline composition.

## Review evidence, 2026-11-29 {#fed-crypto-review-20261129}

Node `3e8e36bf2920` and Orbidocs `291bd72c` are the tested source revisions.
The Orbiplex acceptance archive, maintained outside both Git repositories,
holds the collection `fed-crypto/branch-review-20261129/review-v1`. It
contains the command logs, source and tool fingerprints, failure controls,
two-daemon observations and `SHA256SUMS`. The manifest covers 38 files. Its
SHA-256 is `61c2c867aeced915d573d183778968231fbbdf3aa56b3b383704fd9bd6e54672`.

| Scope | Result |
| --- | --- |
| P104-002 transport | 1,037 passing tests across 15 crates and 113 daemon tests covering the changed paths. Local Conduit separately exercised join, idempotent send and sync. Two ordinary daemons negotiated TLS 1.3 and X25519MLKEM768 in both cold-start orders. Room published over WSS. Caddy refused classical-only TLS before forwarding. |
| Pool and pin | The async and blocking Seed Directory requests reused the observed socket on the same runtime. A changed pin invalidated the pool and revocation cursor. The old certificate was refused before HTTP. Remote plaintext and an absent reqwest provider were refused at their respective boundaries. |
| P104-012/016/017/020 and P105-014 | 637 tests passed across five crates. Separate peers exercised all three normally ignored tests. Rust and OpenSSL 3.6.4 verified fresh enrollment, root and C1 records in both directions. The custody run passed all 45 Python and 3 standalone helper tests. Both readers agreed on all 32 ASCII control characters and the 64/65 depth boundary. |
| Public package | 2,400 schema mirrors agreed, including the enrollment's descriptor reference. The generator reproduced both copies of P108's corpus. JavaScript passed 35 JSON-LD checks and Ruby passed 40, with equal N-Quads. |
| KEM evidence | Five X-Wing tests passed with the pinned BoringSSL peer. The external ML-KEM-768 diagnostic also passed with RustCrypto 0.3.4 and AWS-LC 1.18.1. P104-027 retains its separate FIPS 203 and per-parameter-set gates. |

### Follow-up review F-19 through F-26 {#fed-crypto-followup-20261129}

The Orbiplex acceptance archive holds `fed-crypto/branch-review-20261129/review-v2`.
Its `SHA256SUMS` covers 21 files and has SHA-256
`c8a43215eba2dd2066dbbd00ddbb410f3d4a4e6390e8a0155cc78fdb7b9a25f7`. The tested revisions are Node
`65b509992ea9` and the local P108 method text at Orbidocs `f4d6a72f`.

| Scope | Observed on 2026-11-29 |
| --- | --- |
| Seed Directory | Two node-candidate reads used the same socket. Equivalent routes received one advertisement PUT. A conflict with an unbuildable pinned route received zero. Independent destinations stayed eligible. |
| Plaintext transport | The status reader and withdrawal publisher require the numeric loopback base to be admitted by local configuration. Changing its port or path triggered refusal. The bounded fetch owner retains per-hop address admission for external HTTP. |
| P108 and fixtures | Both readers distinguished an invalid URL, a resolution problem and a missing fragment. OpenSSL 3.6.4 and the rebuilt helper ran the 45 ceremony tests and three helper tests. Both P076 fixture profiles explicitly admitted their own forwarder. |
| Regression scope | The eight affected Rust crates passed 189 tests, the daemon passed 90 selected tests, and the default-skipped Matrix and Genesis paths ran separately with their peers. The publication fingerprints and the pinned reqwest archive check passed. |

## ML-KEM component qualification, 2026-11-29 {#mlkem-component-qualification}

Node `0ca2d5dbd2f8a5d66442b5c7b7d19f6a2493412e` ran on Rust 1.88.0,
`aarch64-apple-darwin`. The Orbiplex acceptance archive holds
`fed-crypto/p104-027-20261129/qualification-v1`. Its `SHA256SUMS` covers
31 files and has SHA-256 `4c00f09151fd7a364e30d65ffdd399a2547c2626ccdb0299d840f46f661aaeb6`.
It covers the original NIST inputs and notice, source archive for the peer,
commands, source and graph differences, and separate result logs.

| Scope | Result on the pinned revision | Evidence in the collection |
| --- | --- | --- |
| NIST ACVP samples | RustCrypto `ml-kem 0.3.4` matched 80/80 ML-KEM-768 and 80/80 ML-KEM-1024 cases. Each set covered 25 key generations from `d ‖ z`, 25 encapsulations from `m`, ten decapsulations and ten checks each of expanded `dk` and `ek`. Five valid and five modified ciphertexts matched the expected key. Python independently reproduced `SHAKE256(z ‖ c, 32)` for all five modified ciphertexts per set. | `mlkem.log`, `inputs/` |
| Independent component peer | RustCrypto and `aws-lc-rs 1.18.1` / `aws-lc-sys 0.45.0` matched secrets for a fresh ciphertext in each direction for both parameter sets, four exchanges in total. AWS-LC used its public randomized APIs. | `mlkem.log`, `component.tree` |
| X-Wing | A newly built BoringSSL peer and Node passed 5/5 tests including full Appendix C vectors, refusals and fresh exchanges. | `xwing.log` |
| Envelope | 4/4 tests passed. The production seal reproduced the complete Noble ciphertext and tag on both fixtures. The reader used the received header's AAD. The fixed-AAD control independently measured suite, domain and expected recipient binding. | `envelope.log`, `envelope-provenance.log` |
| Full crypto regression | 57/57 with the BoringSSL and OpenSSL 3.6.4 peers enabled, zero skipped. The 49 unit and 8 integration tests include the two focused runs above. | `crypto.log` |
| Descriptor boundary | The Rust matched-CID fixture test and the seven Python descriptor tests passed, including the canonical and noncanonical V3 controls. | `descriptor.log`, `python-descriptor.log` |

The harness in `node:tools/acceptance/fed-crypto/mlkem-component/` joins NIST
inputs and outputs by operation, group ID and case ID. The internal projection
supplies the independent labels for modified ciphertexts. The pinned
[ACVP-Server revision](https://github.com/usnistgov/ACVP-Server/tree/ad33b3d9504491767f1aa76382464f3b3fa2359e)
includes its redistribution terms in the root README. These results establish
agreement on public samples and fresh cross-implementation ciphertexts.
FIPS module validation has its own process.

Both the source comparison against `c867cd11d` (`crypto/` and `Cargo.lock`)
and the resolved daemon build graph triggered fresh X-Wing qualification.
The crypto closure grew from 115 to 141 build units (89 to 113 packages),
including host and build-script dependencies. The collection preserves both
feature trees and unit graphs. P104-025 owns the native P-384 interoperability,
signer and recovery gates.

### P104-008 X-Wing role recovery qualification {#xwing-role-recovery-qualification}

The 2026-11-29 campaign used Node `fab950e03fc3` and fresh profiles with a
process restart between import and open. The acceptance archive collection
is `fed-crypto/p104-008-recovery-20261129/qualification-v1`. Its
`SHA256SUMS` digest is
`0e541e28d2727e2065859fab3e5c7944ed5ca61f605baad3ccdb25c3ffd9d0fe`.

- The normally imported BIP39 phrase restored the participant role. The
  independent binding from the source constrained the derived public key
  and CID. The nym and routing roles restored from the ordinary sealed
  vault bundle and matched its private anchors and legacy public fields.
  All three opened the original, unchanged ciphertexts sealed before backup.
  Legacy snapshots without an anchor retain their Ed25519 and X25519 readers.
- A source restart with durable authority kept the binding active. A clean
  destination remained recovery-only and refused live receipt, issuance and
  renewal. An authenticated revocation refused live use and annotated the
  owner-local open. The two interrupted bundle imports resumed without a
  generation change. The identity archive trial started the daemon with
  the recovered node ID and signing key and observed no generation event
  on that boot. A fresh-profile control emitted the event.
- The restored signer performed one X25519 DH and one combiner call on a
  valid control. All 14 Wycheproof low-order inputs returned
  `kem-malformed` with one DH and zero combiner calls. BoringSSL
  reproduced the three independent role vectors and OpenSSL 3.6.4 reproduced
  the signed corpus. Lean 4.19.0 checked activation over an already-effective
  prefix. Separate Rust tests covered effective times, gaps and conflicts.
  Paired consumer traces remain with P104-004. Rust 1.88 passed 222 library
  tests, including two separately enabled peer cases, and 24 selected
  daemon tests. The unrelated Genesis export test remained skipped.

The convergence review reused `read_descriptor`, the existing KDF and
AEAD operations, the daemon signer engine and vault reader. P059 evidence
and operator-local file recovery share the engine with live receipt and
use distinct authorities. The P059 port lives in the AGPL signer service.
The Apache `HostSigner` package still ships eight source files. A second
backend under P104-025 is the point to review a neutral decapsulation port
and its grant. P104-004 and its first live family own post-loss activation
and the choice of current evidence. P104-013 and P015 own live identifiers
and continuity.

#### Historical recovery review on 2026-11-30 {#p104-008-historical-review}

Node `1f50b36cca1a` and Orbidocs `0085a4413f10` were qualified on fresh
profiles. The acceptance archive collection is
`fed-crypto/p104-008-review-20261130/qualification-v1`. Its `SHA256SUMS`
digest is `3bc02c51ee163f1d90cf205e9b9de7eaeaa4601a8772da6e4da6d2b3b5f1a020`.

The clean destination issued a terminal revocation against the source
binding without prior history. Ordinary vault import recorded revocation
before publishing an anchored retirement and rejected reactivation. The
owner could still open the original ciphertext. Archive restore through
`apply_identity` preserved local recovery and withheld live authority.
The journal authenticates the record count and authority together. A rollback
of the complete journal to an older authentic copy requires external
freshness evidence. Rust 1.88 passed 223 library tests including two
independent-peer cases, plus 43 distinct daemon tests. The restored signer
rejected all 14 low-order inputs before the combiner. Lean 4.19 checked the
already-effective history abstraction. The paired live-family traces belong
to P104-004.

On Apple M4 Max (macOS 27.2.1), the daemon libtest used Cargo's `test`
profile, which inherits `dev`. At the pinned Node revision, workspace
crates used `opt-level = 1`. Non-workspace dependencies used
`opt-level = 0`, with `sha2` at `opt-level = 3`. These timings describe
the development build. P104-028 requires an optimized run to set the
production latency budget.

The 12 cases covered a participant with a retained phrase and a nym in
vaults of 1, 10 and 100 entries, each with 1, 10 or 100 journal records.
The larger journals used synthetic future-dated revocations. Each cell
contains one first receive after restart and three warm receives through
the test-authorized signer. Cold calls took 70.3–1389.0 ms. Warm medians
were 65.5–178.3 ms with one record and 1273.9–1383.6 ms with 100 records.

A separate debugger run observed one successful journal commit, three
SQLite VFS sync calls and four Darwin `fsync` calls on the receive thread
in each of the 48 calls. These operation counts are the historical I/O
baseline. The archive contains the samples and per-cell counts.

### P104-028 optimized receive baseline (M0) {#p104-028-optimized-baseline}

On 2026-11-30, the first optimized run used Node `1f50b36cc` and the
criteria from Orbidocs `5886709b`. Direct inspection of the original
executable matched its recorded SHA-256 and found the embedded compiler
commit `88d9e12ae178fab0fb5cc050a94da85685d449ea` from Homebrew Rust 1.98.0.
The Cargo wrapper selected 1.88.0 while the compiler lookup followed
`PATH`. Preserve that run as historical diagnostic evidence.

The comparison baseline uses a new build of the same Node revision and
lockfile on Apple M4 Max and macOS 27.2.1. Node `4966ea047` records how to
pin Cargo and the compiler by absolute path. The executable independently
identifies Rust 1.88.0 commit `6b00bc3880198600130e1cf62b8f8a93494488cc`.
The locked offline test profile stays at workspace optimization level 1
and dependency level 3, with incremental compilation disabled. Fixture
profiles ran on internal APFS. Node `1d86c65ff` resolves the Rust 1.88
legacy symbols in the LLDB probe. A complete diagnostic matrix preceded
a fresh matrix with the same executable and probe.

The matrix contains twelve cells, each with a first receive after process
startup and unlock and three warm calls. The participant uses a retained
phrase. Nym vaults contain 1, 10 or 100 entries. The larger journals extend
the original binding with distinct signed future-dated revocations.
First receives took 5.294–97.606 ms. Warm medians ranged from 4.145 to
95.299 ms and the largest single warm sample took 95.476 ms. The largest
first and warm samples in the one-record cells took 15.591 and 13.036 ms.
Separate LLDB processes observed one journal commit, three SQLite VFS
sync calls and four Darwin file sync calls in each of 48 receives.

Before activating the first family, repeat the twelve cells through its
local receiver, from key resolution through authenticated open of one
wrap and delivery of the local result. Exclude network, fixture setup,
startup and unlock from the measured interval. On the comparable
optimized build and test host, each first receive must complete within
125 ms and each warm receive within 25 ms. The warm limit leaves
headroom over the measured one-record cases. Steady-state receipt with no
durable transition uses zero role-journal commits and sync calls. A cold
call or required durable transition may use up to one journal commit,
three SQLite VFS sync calls and four file sync calls. Test expiry,
revocation and clock rollback separately from the steady-state case.

**Agora local receive diagnostic (2026-12-01, Node `9cccc231b`).**
The first-family fixture uses the device-sealed grant index, ordinary
operator lease, actual V2 recipient wrap and durable local output. It
supplies exact LIST/GET data locally and keeps the mnemonic outside the
profile during receipt. The verified Rust 1.88 build retains the M0
optimization levels. Separate runs captured 48 timings on external APFS
and 48 timings plus 48 independent I/O observations on internal APFS.
Nine external and six internal cells meet both latency limits. On internal
APFS, 10-entry nym cells took up to 31.750 ms warm. The 100-entry cells
exceeded both limits on both volumes. All internal I/O samples have zero
role-journal commits and SQLite VFS syncs. They also show 7–8 `fsync`
calls and 7–8 `F_FULLFSYNC` requests on the receiving thread, including
output publication. The hot path currently checks every nym anchor and
uses a directory opener that synchronizes an existing custody directory's
parent. Optimize both paths and repeat the complete matrix against the
same limits. This diagnostic leaves P104-028 open. The private evidence
manifest at `fed-crypto/p104-028-agora-local/evidence/agora-local-receive-manifest.json`
has SHA-256 `b6f01774620d77604f42e474fcce75521f217ec4e96b05cccfdf73827fd4f230`.

**Agora custody read diagnostic (2026-12-01, Node `c65143a00`).**
The grantee opens already published state and the installed node key
under a shared custody lock. A missing key remains missing. Read receipt
checks the selected nym's PQ anchor and rejects ambiguous subject IDs.
Historical recovery and staging still check every anchor. The same build
profile and internal APFS produced 48 timings and 48 independent I/O
observations. Each observation had zero journal commits, SQLite syncs and
file syncs outside the two marked output operations. Eleven cells met
both latency limits. In the 100-nym, one-journal-record cell the first
read took 41.521 ms and the warm calls took 38.044, 84.552 and 28.036 ms.
The 25 ms limit applies to each warm call. The complete diagnostic keeps
P104-028 open and holds the fresh run. The acceptance archive manifest
`fed-crypto/p104-028-agora-custody/evidence/agora-custody-io-manifest.json`
(SHA-256 `628848dda017b1cfe6b2d4859e63a37ee0a97eea6d0c7a9f1c73ca2c9f1aa02e`)
retains both sample sets and the exact diagnostic executable.

**Scoped nym read diagnostic (2026-12-01, Node `285c5a8de`).**
The reader authenticated the entire sealed Vault, checked all entry
shapes and scope uniqueness, and rederived legacy keys and verified
the PQ anchor for the requested entry. The final output check compared
the digest of the installed Vault against the bytes read at admission.
All 48 I/O observations met the original limits. Nine of twelve cells
met the latency limits. The three 100-nym cells recorded warm calls
from 29.571 to 32.554 ms, above the 25 ms limit. Thirty-three targeted Rust
regressions passed. A separate measurement of the exact native SHA-256
dependency took 1.934–1.970 ms per 1 MiB, and direct byte equality took
0.020–0.021 ms for the same data. The diagnostic and microprobe inputs,
raw outputs and build pins are retained in the acceptance archive manifest
`fed-crypto/p104-028-agora-nym-projection/evidence/agora-nym-projection-manifest.json`
with SHA-256 `d3f5ce0f6cafff1128e65ffc3dda1a566861a60169694ddffec0363829117e4e`.

**Exact Vault bytes diagnostic (2026-12-01, Node `79580c1aa`).**
The reader retains the already-read sealed bytes and compares them
directly against the installed Vault at each authority check. The
regressions cover a change to the exact encoding and retirement between
admission and output. All 33 focused Rust regressions passed. The same
optimized Rust 1.88 build profile and internal APFS produced 48 timings
and 48 independent I/O observations with fixture provider LIST and GET.
All twelve cells met both budgets. The slowest cold read was 21.160 ms
and the slowest warm read was 18.736 ms. Each I/O observation recorded
the two marked output sync operations, zero other syncs, zero
role-journal commits and zero SQLite VFS syncs. The acceptance archive
manifest `fed-crypto/p104-028-agora-exact-vault/evidence/agora-exact-vault-manifest.json`
has SHA-256 `7a52017f22464319618bb23a7c1992a7efdb15c0e3c9d0be616e35424465b41e`.
The renewed history-load matrix and integrated campaign remained open
at this checkpoint.

**Revocation retry and renewed history load (2026-12-01, Node `caed4e117`).**
A local issuer reuses the exact earliest effective revocation after
reopen. An earlier effective time adds one record. An equivalent or
later time adds none. The test starts with no durable basis, verifies
the source binding and counts the authenticated records. Seventy-six
targeted Rust tests passed and one existing qualification-only test
was skipped. The matrix now fills the journal with distinct
same-key signed renewals. It removes the stored mnemonic during
current local receipt. The diagnostic and fresh repetition each met
latency and I/O in 12/12 cells with fixture provider LIST and GET.
Diagnostic maxima were 23.853 ms cold and 20.534 ms warm. Fresh
maxima were 23.738 ms cold and 19.755 ms warm. Each set of 48 I/O
observations recorded two marked output syncs, zero role-journal
commits, zero SQLite VFS syncs and zero non-output file syncs.
The pinned source, binaries and observations are retained in
`fed-crypto/p104-028-agora-revocation-retry/evidence/agora-revocation-retry-manifest.json`
with SHA-256 `3ab9909403e4783e13d918d1d69cb1c8599db1b5a26091732078f6a8c9de8d16`.
The integrated first-family campaign and production admission
remain open.

<a id="p104-028-agora-hosted-retake"></a>
**Ordinary Agora grantee retake (2026-12-01, Node `caed4e117`).**
A fresh isolated topology rebuilt the standard daemon, Messaging and
Agora executables under the pinned Linux image. The owner wrote a
recording through the authenticated host capability at the independent
provider. The separate grantee created two private nyms and imported
the protected pointer for one of them. The daemon refused the other
nym, a different grant revision and the historical pointer on its own.
Exact stage replay left its sealed index unchanged. Following provider
restart and removal of the local mnemonic, the selected nym read
1,140 original bytes with its ordinary passphrase and scoped read-only
passport. The output was mode `0600`. After grant expiry the same
device, whose delegation remained valid, received a refusal and no
file. This exercises the latest scoped Vault and output checks with
ordinary processes. The Rust 1.94.1 Linux run provides functional
evidence. The optimized Rust 1.88 native matrix above supplies the
latency and I/O results. The acceptance archive
`fed-crypto/p104-agora-hosted-retake/evidence/agora-hosted-retake-manifest.json`
(SHA-256 `e9dd9b04ac46f850ebcb42e24c244394fd3c4fb8e0d9437c01c1cabf3d259caf`)
retains 27 checked members, including all three runtime executables.

The acceptance archive collection
`fed-crypto/p104-028-m0-20261130/baseline-v2` contains verified build
profiles, source and executable pins, the probe, the raw run and the
complete matrix. Its `SHA256SUMS` digest is
`f3f14094bd7dbda5ad7b5f42882ba6fb633fb4d878c75b20e04551fa9a790141`.
The historical `baseline-v1` collection retains its original manifest
digest `c0840c4ff4e5ecebdb878cbe6faf4d1bb570ca69442d987caacd15da94ca9f5e`.


### Current-source Agora local receive budget (2026-12-02) {#p104-028-agora-current-source-budget}

The optimized Rust 1.88 test build used Node `1957fb691` and Orbidocs
`fe006ab1`, the locked dependency graph, workspace opt-level 1,
dependency opt-level 3 and disabled incremental compilation. The exact
measured executable contains the Rust 1.88 compiler marker. On Apple M4 Max
and macOS 27.2.1, the fresh twelve-cell matrix on internal APFS produced
48 timings and 48 separate LLDB I/O observations. All cells met the
125 ms first-read and 25 ms per-warm-read budgets. Maxima were 23.666 ms
and 22.509 ms respectively. Each I/O observation recorded zero role-journal
commits, zero SQLite VFS syncs and only the two marked output syncs
(file and parent directory: two `fsync` and two `F_FULLFSYNC` requests).

The timed boundary includes the current grantee index, the real V2 X-Wing
wrap, authenticated opening and durable local result. Fixture data supplies
provider LIST/GET; the interval excludes network, setup, startup and unlock.
An earlier diagnostic run also passed 12/12 cells. The private development
collection `fed-crypto/p104-028-agora-current-source-20261202/scoped-evidence`
retains both successful diagnostic logs, the fresh log, build profiles and
exact executable. Its six-member `manifest.sha256` has SHA-256
`ab75c107fafb8857ba01201295af6621804f12349902956236a47aadb7e06f3d`
and passed 6/6 readback. The first-family **local** cost gate is met on
this build. Integrated provider latency, the remaining M2 matrix and
production admission remain open.

### Instrumented admitted Agora receive (2026-12-03) {#p104-028-integrated-receive-tooling}

The opt-in daemon test calls the ordinary stopped-profile grantee reader
after owner checks, admission and a single-use unlock. It measures the
real provider exchange and durable output. Each successful sample checks
the result against independent expected bytes. The local interval
subtracts only timed TCP connect, read and write calls on the measuring
thread. TLS computation and verification stay in local time. Each sample
opens a new operator and single-use lease. The later samples share the
process and system caches.

Rust 1.88 passed four transport tests and checked the daemon test surface.
The independent Darwin I/O probe passed its private FIFO launch check.
The matrix evaluator passed four synthetic report checks covering sample
coverage, timing arithmetic, individual warm calls and I/O attribution.
The eight-member private tooling manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-tooling-checks/manifest.sha256`
passed readback (SHA-256
`81e81bf9c92c135012b001f48f35215bfb56d879af77bed7b419bf4f644077e7`).
The first comparable native build stopped under disk pressure. The full
Linux test binary hit the builder's memory limit. A separate topology
probe booted a fresh Linux guest, confirmed its distinct on-link IPv4
address and received its authenticated TCP challenge response directly
from the Mac. The guest had no default route. The five-member private
manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-vm/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`ee04a23be125791b61c9cd66c5c29ae4725248308c808a03a0124efc36f9b42d`).
The isolated host-to-guest path passed. The native Rust 1.88 retake
linked on the reference profile and matched 594 common target profiles.
Independent readback verified its compiler commit marker and exactly one
symbol for each of the six I/O observation points. Its seven-member
private manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-comparable-evidence/manifest.sha256`
passed readback (SHA-256
`d3530069944f80fe972c892ae321074d70716949ba701cb052f0deba949f450b`).

The separate Linux example reused the same stopped-profile read. On a
fresh isolated nym profile with one birth record, ordinary Messaging
stored the recording at its independent Agora provider. After ordinary
pointer import and current grant staging, the profile no longer held its
mnemonic. The normal CLI and all four measured reads recovered the same
exact bytes. Each sample opened three private TLS connections. Wrong
passphrase and wrong grant revision both refused without local output.
The Linux diagnostic used Rust 1.94.1 and an unoptimized daemon package.
The 11-member manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/linux-n1-evidence/manifest.sha256`
passed readback (SHA-256
`aed12d30c4509546ee8566118261735840b6acbbad328f17d692e2274e3441a5`).
The exact Agora ELF also passed a paired startup control in a fresh
Ubuntu ARM64 guest. Configuration without `listen_port` made Agora exit
with code 101. Setting `listen_port: 0` allowed the same executable to
serve `/readyz` on guest loopback and shut down normally. The four-member
private manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-vm-provider-abi-config/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`16579ece12d92bed6eb6fdb4fe0584bd55b27be1849ddf4772e3de0e7925fcad`).
A separate Rust 1.88 native CLI for ordinary profile setup linked without
the measurement feature and refused missing profile arguments before any
effects. Its six-member private manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-admin-evidence/manifest.sha256`
passed readback (SHA-256
`7e802b981162d88067fd26ad41a0977031a209a5c187941130838a78fc016bf2`).

### Native Agora setup controls (2026-12-03) {#p104-028-native-agora-setup-controls}

The disposable provider setup trial verified the private host Unix
socket to guest vsock path. The nonroot guest refused a wrong HMAC,
answered a fresh authenticated challenge and shut down normally. The
controller checked the distinct on-link IPv4 address and the guest had
no default route. No provider data was sent. The eight-member private
manifest at `fed-crypto/n1-vsock-gate/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`588fbb025a637dba6f0ba4074b622138cc055cf201a160c27da46ef64780d013`).

The Rust 1.88 native Messaging executable built at Node `f7d1456df`
refused extra arguments to a private recovery command before effects.
Its seven-member private manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-messaging-build.RPLuYutI/manifest.sha256`
passed readback (SHA-256
`bbeabdfcd66d90c8efadf8e4fc64f9aa6ab772935178a2f3d5b84c2163a3730b`).
Fresh private-listener admission, ordinary native Messaging PUT and the
comparable native timing and independent I/O matrix remain open.

### Native Agora grantee N1 before custody I/O correction (2026-12-03) {#p104-028-native-agora-n1-before-custody-fix}

Native macOS profiles confirmed both independent scopes over pinned TLS
with ordinary Agora in a separate Ubuntu guest. Ordinary native Messaging
stored the recording and both the owner and the admitted grantee read the
same 1,143 exact bytes. The grantee staged revision one from the signed
grant, moved the stored mnemonic outside the profile and then opened the
recording. The signed grant retry returned identical capsule bytes. The
local inspector authenticated one active nym and a single signed birth
record. Wrong passphrase and uninstalled grant revision each refused
without local output.

The optimized Rust 1.88 native timing build retained exact reads at
77.524 ms local for the first sample and 51.925 and 43.812 ms for the
next two. Both warm samples exceeded 25 ms. The fourth sample refused
`p059-provider-device-recording-authority`. A separate debugger run
observed a future-passport comparison and completed all reads, so the
cause of the refusal remains unconfirmed.

Using the exact distribution resources on internal APFS, the independent
LLDB pass recovered the exact bytes in all four samples. Each observed
zero role-journal commits, zero SQLite VFS syncs and four non-output
`fsync` and `F_FULLFSYNC` pairs beyond the two required output syncs.
The ordinary reader opened installed device custody twice. Each open used
the lifecycle path and synced the parent and custody directories. This
diagnostic fails both the warm and I/O budgets. Correct the read-side
custody path and repeat the integrated measurement before expanding the
matrix.

The private 11-member manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-n1-live-before-custody-fix/manifest.sha256`
passed readback (SHA-256
`48388e76f0e8b977cecedb9570867844750f115b63bcd2253019e235a67ef33d`).
The evidence contains no mnemonic, device secret or provider custody file.

### Native Agora grantee N1 after custody I/O correction (2026-12-04) {#p104-028-native-agora-n1-enrollment-barrier}

The runtime and status readers use the existing enrollment lock in shared
mode and read the authenticated installed record. The exclusive lifecycle
owner durably records an installation barrier before replacing the record.
The reader withholds use while the barrier exists. After interruption the
owner authenticates and synchronizes the visible record before removing
it. Provider generation and signed passport checks remain in the family
read. Lean 4.19 checked the visible-versus-durable record invariant and
recovery reachability. Five custody and renewal tests passed, including
interruption before rename and after rename but before directory sync.

A fresh N1 with the same optimized Rust 1.88 profile confirmed all 594
common artifact profiles and six independent debugger symbols. Ordinary
native Messaging stored the recording, and the admitted grantee recovered
the exact bytes without a stored mnemonic. Four timings returned exact
bytes at 52.062, 23.344, 25.517 and 22.641 ms local. The third sample
exceeded the 25 ms warm limit. All four independent LLDB samples recovered
the same bytes and measured zero role-journal commits, zero SQLite VFS
syncs and only the two output synchronization operations. The N1 I/O
budget passes. The warm budget, full native matrix and cause of the earlier
intermittent authority refusal remain open.

The private 14-member manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-n1-enrollment-barrier-evidence/manifest.sha256`
passed readback (SHA-256
`bb3fd72b5a7a25aaa21c2466d76c233c1ef0055d620473fe10951c3ce1645cb5`).

### Native current-grant lookup and unresolved preparation (2026-12-04) {#p104-028-native-current-grant-lookup}

Node `863738a2f` selects the local grant using the authenticated
enrollment generation. Before opening the provider session the reader
loads the full credential again and checks the exact grant under that
credential. The initial local lookup therefore needs only the validated
generation, provider and validity window. Three custody and two renewal
tests passed. The pinned optimized Rust 1.88 build matched all 594 common
artifact profiles and six independent debugger symbols.

Two new isolated writer and grantee preparations reached ordinary
Messaging but retained an unknown PUT outcome. Neither supplied an admitted
grantee for measurement. Restart and reconciliation preserved the exact
prepared bytes and the unresolved possible effect. In the second fixture
the normal host capability replied `withheld` with `policy-changed` to an
explicit read-only reconciliation. That reply describes the reconciliation
and cannot establish what happened on first disclosure. Both guest
providers stopped normally. The warm budget and the full native matrix
remain open.

The private 13-member manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-grant-generation-evidence/manifest.sha256`
passed readback (SHA-256
`fef4c175e32d5e6b20fdf47c269d4e5056f6feab4bdd9db695ee1515a86e72d3`).
It links the first fixture's independently verified five-member manifest.

### Observed native Agora first disclosure (2026-12-04) {#p104-agora-native-first-disclosure}

A fresh isolated provider admitted separate writer and grantee scopes.
The independent provider observer read both scopes before ordinary
Messaging submitted one recording. The native acceptance build of
Messaging observed one `stored` response to its existing first-disclosure
call, and the worker settled the recording as stored. The writer line had
two accepted versions and one recording row afterward. The grantee line
retained zero accepted versions and recording rows. The provider counters
show the resulting store state. An ordinary grant and read on the grantee
independently returned the exact 1,143 bytes from the writer. Authenticated
inspection established the selected Nym's one-entry vault and one-record
journal without a stored mnemonic. The admission preflight for timing
passed for this fixture.

The observer and Messaging marker are acceptance-only. A focused test
checked that only first disclosure projects a marker. The retry regression
passed with and without the marker. The earlier attempts with an unknown
PUT outcome retain their separate evidence. Their cause, the warm budget
and the full native matrix remain open.

The private 11-member manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-n1-first-disclosure-evidence/manifest.sha256`
passed readback (SHA-256
`00092c69468430a377ddc602be17ebcfaa490a6f7675bdaafa63485f1eb21e96`).

### Native Participant P0/J1 receive (2026-12-04) {#p104-native-participant-p0-j1}

A fresh writer process and a separately admitted Participant grantee used
the real private TLS provider and ordinary Messaging. Their version-one
recordings matched all 1,143 bytes. The independent helper exported the
exact accepted grant proof and verified one signed historical journal
record, zero Nyms, no live P059 basis and no online P059 key slot. The
stopped receiver held no mnemonic. The collector replayed the measured
cell against those private witnesses and the retained exact readbacks.

On the pinned optimized Rust 1.88 build the first local receive took
48.253 ms. Warm receives took 24.363, 22.533 and 22.277 ms. A separate
I/O phase returned the same four recordings with zero journal commits
and SQLite syncs and two output syncs per read. The same build refused
the wrong passphrase and wrong grant revision with empty output
directories. The P0/J1 cell passed its latency and I/O budgets.

Four diagnostic launches at different wall-clock phases produced
16 exact reads and no refusal. Those reads are outside the timing
qualification. They do not identify the phase of the authorizing Nym
passport refusal. The other cells and the full native matrix remain
open. The Participant guest stopped cleanly, and the cleanup receipt
accounts for the removed reproducible VM files.

The private 15-member manifest at
`fed-crypto/p104-028-participant-p0-j1-20261204/measured-cell-evidence/manifest.sha256`
passed readback (SHA-256
`d415b80ee522a0683de27aa6a1bd000a46afc016be40c694795a0bcdbb62f2d1`).
It links the independently verified 13-member ordinary and signed-depth
collection.

### P059 device archive quarantine (2026-12-04) {#p104-device-archive-quarantine}

On the retained Node `45996c4d0` runtime, A enrolled and used ordinary
Messaging with an independent Agora. Ordinary `backup`, `verify`,
`restore` and `apply-identity` agreed on the exact cut. A's installed
P059 device directory was excluded by the archive inventory and was
absent from the cut and quarantined B. B's device confirmation returned
`profile_recovery.required`. A returned the same 1,140 bytes before and
afterward. Independent provider readback showed the same generation,
head, delegates and recording.

The private six-member collection at
`fed-crypto/p104-m1-archive-noncloning-20261204/campaign-filevault-model/scoped-evidence/manifest.sha256`
passed readback with SHA-256 `7164a2f8e7b10740d75fbf3d21cda5e871a241d9a021a33d20664ea6c6106e9b`. B was retained
for the ordinary recovery continuation.

In the first continuation, S027 refused configuration because the
old cut projected the historical recovery recipient into the runtime
path list. The [archive projection](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#archive-runtime-paths)
now treats that recipient as recovery evidence and recognizes the
exact binding in older cuts. A pinned Linux build and the retained
Messaging executable prepared, selected and activated the runtime
image on the same B. The marker still refused B before activation.
After activation the stopped P059 confirmation refused at the profile
lease check, before checking device custody. The selected image and
activation receipt remain available for the next local command test.

The private two-member activation collection at
`fed-crypto/p104-m1-archive-noncloning-20261204/positive-s027/scoped-evidence/manifest.sha256`
passed readback with SHA-256 `af32812c0fddedb19fc163c3e56e72b1e5eefce081802a4cabd8e149b0e65874`. The executor had
no network access. Runtime startup and P059 enrollment remain open.

Rust 1.88 passed 56 profile recovery tests. Three fixture-dependent tests
were skipped. The focused four-member private collection at
`fed-crypto/p104-s027-archive-focused-20261204.ibeY2goZ/scoped-evidence/manifest.sha256`
passed readback with SHA-256 `5d6c312d9928d4d4010c3005d6cdd81c5e289057f5fc6f30f69780055f53100c`.

The same activated B passed ordinary `check-config`. Its subsequent
no-network daemon run refused the configured local ModelStore root with
`ENOENT`, before readiness, local Sealer initialization or P059
enrollment. The cut includes the historical ModelStore directory and
registry. Independent checked SQLite readback found the old root
identity and zero assets or pending owner operations. The selected
image lacks the model directory and index. Completing startup on that
B requires the ModelStore owner's empty-store restore disposition.

The one-member private refusal collection at
`fed-crypto/p104-m1-archive-noncloning-20261204/positive-s027/scoped-model-root-refusal/manifest.sha256`
passed readback with SHA-256 `ad98d4e68f2f578c3981e924b523a5f1a70a464353e4bfd928e121620adc42c0`.

The stopped-provider confirmation guard had acquired an exclusive
runtime lease and then requested a second shared lease while checking
activation. The stop-only device, archive and current-recording paths
now verify activation using the already-held descriptor for the exact
directory. Checks of other ancestors and activation evidence still
apply. Rust 1.88 passed 10 custody-fence, 56 profile recovery and one
recording-admission test, with three fixture-dependent skips.
The five-member private collection at
`fed-crypto/p104-m1-archive-noncloning-20261204/positive-s027/native-held-lease-verify-1796349533700997000/manifest.sha256`
passed readback with SHA-256 `e5a7585bdb14a91f4483eedb7eb0659ca5f6df4ee44fcfa0917922b8b31dfcf7`. The updated stopped gate still
needs the same-B installed retake. P059 enrollment and the ModelStore
startup disposition remain open.

#### Device credentials during a live delegation (2026-12-15) {#p104-portable-live-devices}

At Node `00711d406` the [S027 restore tests](node:daemon/src/profile_recovery/archive/restore/identity.rs)
took separate cuts for an owner with Put, List, Get and Delete and a grantee
with List and Get. A [local provider fixture](node:daemon/src/identity_host/vault_recovery_bundle/publication/device/tests/portable.rs)
signed a one-hour delegation for each device pair. A loaded its writer and
Vault holder before backup and again after the checks on B. Both keys still
matched the signed observation within the original interval.

The verified manifest excluded device custody. B received every file in
the `apply_identity` installation receipt. Neither lease opened on B.
Both returned `p059-provider-device-not-prepared`. With an independent pin
and the archived recipient, repeated preparation returned the same fresh
pair. Neither key matched either key on A. Both leases then returned
`p059-provider-device-not-confirmed`. The original observation failed
the delegation check against the new pair.

Both tests passed again serially on macOS with Rust 1.88. The check stops
at local custody before CAS or a private Vault request. It does not activate
an S027 runtime or contact a remote provider. The
[installed B readmission](#p104-s027-same-b-p059-readmission),
[independent reader](#p104-s027-joined-grantee) and
[provider passport checks](#p104-vault-windows) cover separate runs.

#### Restore the archived recipient under the new device Sealer {#p104-archive-recipient-reenrollment}

The stopped `prepare --restore-recipient --mnemonic-stdin` action checks the
exact S027 activation and archived operator. It independently opens the
archived public recipient with the recorded Sealer and compares that CID
with the key derived from the operator's phrase. The current Identity
records must match the installed cut. The command enrolls the public pin
using the existing local Sealer and prepares a fresh device for the
separate provider ceremony.

Four focused Rust 1.88 tests passed on Node `39f9b791f`. They cover a
missing local Sealer, a mismatched anchor, archival owner and cut binding,
and retry after interrupted device publication. The six-member private
collection at
`fed-crypto/p104-m1-archive-noncloning-20261204/positive-s027/native-recipient-reenrollment-interruption-1796357632199676000/manifest.sha256`
passed readback with SHA-256
`adb54a7d2228004da1b956350b7c1bd4c29ecbd49c34904c59b4b202a4d87c46`.
The [installed B retake](#p104-s027-installed-empty-model-owner) below
repeats the stopped preparation after ordinary startup.

#### Empty ModelStore owner continuation {#p104-s027-empty-model-owner}

Node `5739637f8` adds a stopped S027 operation for the exact activated
selection and its captured explicit model root. The owner checks the
historical marker, layout and SQLite registry, including both exact-GC
tables. It records a new root and owner pair in one durable intent. Ordinary
startup and backup refuse while that intent is pending. Repeating the
operation reuses the same pair and independent registry and marker checks.
The archived model owner remains historical.

Lean 4.19 checked the resume model. Rust 1.88 passed 58 ModelStore and
57 profile recovery tests with three existing fixture skips. The six-member
private evidence manifest at
`fed-crypto/p104-model-empty-s027-reviewed.UkjQAAbt/manifest.sha256`
passed checksum readback with SHA-256
`8d9bfeeb6df43a0a061da8a4674a3e5e30a3f8551b617cb30cb59c67fefe3ade`.
The installed retake below records those three observations separately.

#### Installed B startup and stopped P059 preparation {#p104-s027-installed-empty-model-owner}

The pinned Linux build of Node `5739637f8` exercised the same activated B
on its retained filesystem with the cut and control mounted read-only.
The wrong selection digest refused without changing the owner records.
After an interrupted ModelStore publication, the retry reused the exact
root marker and registry. The durable receipt matched the pending intent
and the next invocation returned the same owner pair. The old model
owner remained in the cut. The private prior-attempt manifest at
`fed-crypto/p104-m1-archive-noncloning-20261204/positive-s027/empty-owner-ordinary-start-1796360309536879000/manifest.sha256`
passed 2/2 readback with SHA-256
`e310bc448a266d5cf716a00afb888b36b46bb94d49edeb4e6539cf5c6bd67210`.

The fixture first exposed the S027 control directory with a different
Linux UID. The operator mapping was corrected on the same inode while
the protected records kept their hashes. The first ordinary start then
reached the Messaging executable path and refused because the fixture
had omitted its approved companion mount. The retake mounted the exact
previously inspected Messaging executable at that path. The ordinary
daemon reported `running` health and then stopped gracefully. The
activation and restored node identity stayed byte-identical. The new
local Sealer held its own epoch-one key and reused it across the retry.

After shutdown the stopped P059 entry prepared a new local device. Both
invocations returned the same public device keys and state `prepared`.
A's enrollment remained byte-identical. This container had no network
access. The [separate readmission](#p104-s027-same-b-p059-readmission)
used the resulting stopped profile. The private successful manifest at
`fed-crypto/p104-m1-archive-noncloning-20261204/positive-s027/empty-owner-ordinary-start-1796360390044280000/manifest.sha256`
passed 2/2 readback with SHA-256
`a8978f68a4677326c1c27f228250f808fa6ee1e71e6671c9549f0ca4fbb23f56`.

#### Same restored B readmitted and activated in the loss diagnostic {#p104-s027-same-b-p059-readmission}

The exact B from the installed startup diagnostic used its prepared
device against an isolated copy of the original signed Agora provider.
Only the runtime B mount was writable for the archived profile. The
original provider, A enrollment, cut, control, B activation and B node
identity kept their recorded bytes. Linux bind metadata temporarily
reported a different owner. A bounded descriptor-based check waited for
the correct owner on the original inodes. The CLI refusal on one retry
occurred before the operation. The next process returned the exact
already committed cut receipt.

The loss review recovered the authenticated Participant predecessor
from head 2. At authority generation 2 the signed cut removed both
earlier delegates. Owner repair published head 3 with key index 2 and
repeated the same receipt. Installation of that vault left activation
closed until the provider admitted B. The first succession attempt
preceded provider rearm. The stopped registry contained no accepted
attempt or successor challenge. The operator rearmed against head 3 and
replaced the expired, unaccepted request. The provider confirmed the
prepared B pair at generation 3. After provider restart B activated only
index 2. Its historical LIST and open recovered the original 1,140 bytes,
with local status `recovery-only`.

An independent offline readback compared both stopped registries. It
confirmed the original generation 1 and head 2, the unchanged encoded
recording, and exactly one cut, one repair and one accepted successor in
the copy. The old delegates had expired before this run. The old-device
refusal with a still-valid passport and an ordinary family operation
under the successor on this same restored runtime remain separate
checks. P104-004 and P104-006 remain in progress.

The ten-member private acceptance manifest at
`fed-crypto/p104-m1-archive-noncloning-20261204/positive-s027/same-b-readmission.ax6tghA7/scoped-evidence/manifest.sha256`
passed 10/10 readback with SHA-256
`431f4f7985e52d462636ab17201f07a1f0f5c29e7f498c2d9ccc2d80497b6323`.

#### Same-B ordinary writer preserves an expired roster boundary {#p104-s027-same-b-expired-recording-roster}

On 2026-12-04 the same restored B staged the exact writer replacement twice
and published it through the ordinary operator route. Its local master
Sealer was absent, so the operator initialized a fresh master and unlocked it.
The existing node AEAD epoch, restored identity, signed root, cut and
activation retained their bytes. The local master from the cut stayed
in the archive. Messaging initially refused receive authorization with
`passport-missing`. The current operator recorded explicit local consent
and the ordinary acceptor admitted the signed envelope. The consent
was still effective after restart.

Agora durably confirmed catalog head 4 at delegation generation 3.
The same message's job reached seven attempts across the restart.
A separate call to the bound PREPARE capability returned
`recording-preparation-unavailable`. The stopped Messaging database
held the exact job without a prepared candidate or possible-effect
marker. The stopped provider still had the one original recording and
its exact encoded bytes. Fresh writes and current readback remain
open on this B.

OpenSSL 3.6.4 independently verified the archived owner roster's two
signature components. Its signed interval ended before the approved
replacement and the new message. The repaired catalog's review had
carried the prior roster with no later narrowing or new grants. The
existing write decision requires an effective roster even when the
key binding and device delegation are current. Renewal calls for a
fresh stopped owner decision linked to the exact signed roster and
current catalog head. The operator states any desired grants. Preserve
expired and removed grants as historical facts and require explicit
terms for any new authorization. The current write may proceed once
the resulting catalog has fresh provider confirmation and the new
roster is effective. Reuse the catalog owner, signed policy chain and
ordinary pending job.

[RecordingPolicy.lean](node:identity/lean/RecordingPolicy.lean)
now checks the explicit approval, exact predecessor and publication
requirements before the Rust transition. Lean 4.19 checked the
expiry, future-effective, unconfirmed, stale catalog and successful
replacement traces. The four-member private acceptance manifest at
`fed-crypto/p104-m1-archive-noncloning-20261204/positive-s027/same-b-readmission.ax6tghA7/recording-policy-readback.p0if9SfN/manifest.sha256`
passed 4/4 readback with SHA-256
`9332e9bf7e03503e6996ba07c50fa8afb2c97a4ac7ac98464fb7fff6e867faae`.

#### Explicit recording policy renewal and the same-B mount boundary {#p104-recording-roster-staging}

The stopped writer command can review the confirmed provider head and the
last exact signed roster for one existing provider, partition and thread.
A separate operator request approves that head and predecessor, a fresh
interval and a complete list of grants. An empty list authorizes only the
owner. The daemon keeps the signed history and stages one new policy with
the next generation. The old roster's expiry remains a fact about its
original interval. The local staged record preserves the exact publication
parent and acknowledges an exact retry. Each live write still checks the
current signed roster and a fresh observation of the published catalog.

Rust 1.88 passed all nine writer-authority tests after the fixture's expired
roster listed the enrolled grantee. The regression checks the exact head
and predecessor, an explicit empty successor roster, exact local replay,
and refusal to use that successor under the old provider digest. The
five-member retake passed checksum readback in the private acceptance
archive at `fed-crypto/p104-recording-roster-rust188-retake-2k26ecsu/manifest.sha256`
(SHA-256 `14720281dd106ab8a758e6bdc5d43bfdbc6b51807399de509b3232c13a3aa077`).
The first fixture refusal remains in `fed-crypto/p104-recording-roster-rust188.SPpGrHe1/manifest.sha256`.

The first installed continuation with the roster staging build stopped
at the S027 boundary. Linux reported different inodes for both the
retained runtime and its control directory, with the same device and
owner. The actual daemon refused its ordinary preflight before provider
access. The companion Agora copy stayed at generation 3 and head 4 with
one existing recording. B's identity and activation, the archived cut
and control, A's enrollment and the original provider remained intact.
The refused attempt reached neither publication nor a Messaging retry. A
separate fresh restore subsequently exercised both through the ordinary
routes.

The five-member private acceptance manifest at
`fed-crypto/p104-m1-archive-noncloning-20261204/positive-s027/same-b-readmission.ax6tghA7/live-recording.JMIhkU5s/guard-manifest.sha256`
passed 5/5 readback with SHA-256
`12fd74c17e1423430c872d82f1862348487db0d9d5609b670f6efe9424ae00a9`.

#### New recipient evidence on a confirmed recording catalog {#p104-recording-new-recipient}

Roster approval can carry the signed `agora-vault` binding history and
signing descriptor of a new recipient named by the approved grant. The
writer verifies the same binding contract as initial admission. It refuses
missing, unapproved, duplicate or wrong-purpose evidence, and retains the
older roster and all existing histories. The exact local receipt includes
the recipient evidence. A changed input is a different approval, and live
preparation still needs confirmation of the published catalog.

Rust 1.88 passed ten writer-authority tests. The five-member private
collection `fed-crypto/p104-roster-new-grantee-rust188-yvzz8fuj/manifest.sha256`
passed checksum readback (SHA-256
`3156140fdbfcbe39051c8fea4c630a466db6bb45a64f217f323e329ff9f76aeb`).
The separate joined diagnostic below exercises the runtime grant and reader.

#### Restored writer and independent grantee on one provider fork {#p104-s027-joined-grantee}

An offline Linux build from Node `19fc9086c` continued the activated S027
profile on a separate provider fork at head 5. An independently bootstrapped
reader outside the conversation enrolled its own read-only `list/get`
partition. The retained B provider stayed intact. The stopped B ceremony
refused the missing recipient evidence, then staged the signed binding and
approved roster exactly once. Ordinary publication confirmed head 6.

One signed envelope accepted before the new roster's start time received
only the owner wrap. An attempt to share it returned
`recording-share-no-wrap` and created no grant or pointer. A different
signed envelope accepted after the start time produced two wraps through
ordinary Messaging. The stored digest matched the exact provider entry.
The owner exported the signed grant and sealed pointer. An exact export
retry returned the same grant, and the reader's scoped list and local
read stayed withheld until the pointer was staged.

After provider restart, the independent reader staged the exact pointer
idempotently, listed the granted entry, and used ordinary `read-granted-recording`
to get and open the original 1,224 bytes with active custody. The diagnostic
validated the exact plaintext, the provider digest and the read-only
partition mask. The private 34-member collection at
`fed-crypto/p104-new-grantee-joined-758uzv5z/grantee-open/manifest.sha256`
passed checksum readback (SHA-256
`f2dfd75f43ebb247dd72b9e465f2cbf950076e9830cd3ab08591c4851816775f`). It binds
the stopped-provider source, fresh exact build, earlier withholding cases and
restart readback.

The reader published its own encrypted catalog at head 1 through ordinary
P059. A fresh device with the reader's phrase and independently supplied
public pins cut both old delegates while they remained within their validity
window. It reviewed the signed base, repaired head 2, installed the private
catalog and confirmed generation 3. After provider restart, it discovered
the grant in the repaired catalog and opened the same 1,224 bytes with
`recovery-only` custody. The new device received the source authority pin.
The encrypted pointer came from the repaired catalog. The still-unexpired
old device was refused on the provider read and produced no output. The
provider descriptor registry and recording bytes remained unchanged.

The private 48-member replacement collection passed checksum readback at
`fed-crypto/p104-new-grantee-joined-758uzv5z/grantee-replacement/manifest.sha256`
(SHA-256 `71e9cc42d3e6011e3af1cb745ebd287d15ea59a0d2ef57e92ca2f9bfabcba671`).
The exact-limit repetition on this restored path and the full joined
qualification retain their own gates.

#### Renewing the owner recording binding {#p104-agora-owner-binding-renewal}

The stopped roster ceremony can extend the owner binding on the same
`agora-vault` key, including after expiry. Its review names the signed
generation, body digest, key ID and expiry. The owner approves that exact
revision and a separate binding interval. A stale revision, a change of key
or an effective revocation prevents renewal. The signed successor and its
roster require confirmation of the resulting catalog before live use.
Device delegation renewal has its own authority and validity period.

Rust 1.88 passed eleven writer-authority cases. They cover an expired
binding, a stale approval, changed replay, terminal revocation, provider
confirmation and the scheduled start. The private five-member collection
`fed-crypto/p104-agora-binding-renewal-rust188-qayowqky/manifest.sha256`
passed readback (SHA-256
`238d6cebf543bbc15b2ef47a28e447032691d8b1d9c30ae5ceef679023407882`).
Lean 4.19 checked same-key preservation, the revocation fence and exact
predecessor traces. The separate three-member collection
`fed-crypto/p104-owner-binding-lean-N2CMCWP9/manifest.sha256` passed readback
(SHA-256 `82ba1dc131a5296b5c58be353dc5eb72c5b59a43e89b6a89e745956deb171a84`).

On the prior installed daemon, restored B renewed its device delegation to
generation 4, replayed the exact stopped writer stage and confirmed head 7
through ordinary P059. The original archive and existing stored recordings
were unchanged. The separate seven-member collection
`fed-crypto/p104-restored-writer-delegation-renewal-UJR8rU6L/manifest.sha256`
passed readback (SHA-256
`e447fd61b81d986b9a0f28b35436398af0593041325374f763c89de3bb9a6668`).
The clean Node `13bb5f2e6` Linux build passed. In two exact-limit attempts
Docker presented different inodes for the retained B runtime and control
directories than the S027 activation recorded. Two independent containers
confirmed the new values. The actual daemon refused ordinary startup and
left the saved activation, identity and original cut intact. The refusal
collection `fed-crypto/p104-restored-writer-anchor-refusal-JRJB2rIq/manifest.sha256`
passed readback (SHA-256
`7dbac9188edd81aee9386ceddf94eaf12074c3f267f44387829fef4486e3312b`). That attempt stopped before the installed ceremony and exact-limit write.
The fresh activation below kept the recovery mount through daemon restarts.

#### Exact 176 KiB after a fresh S027 restore {#p104-agora-restored-exact-limit}

Node `13bb5f2e6` verified the original cut and activated a fresh
FileVault-backed destination. One isolated mount stayed attached from
activation through ordinary daemon restarts. The pre-activation startup
check refused, and ModelStore accepted the exact restoration retry. The
provider was a separate copy. The fresh B cut both still-valid predecessor
delegates, repaired head 7 to 8, installed the private catalog and was
readmitted at generation 6. Participant key index 3 opened the way to
live activation, while the local historical reader recovered the original
1,140 bytes under the retained historical key. The archive, prior provider
and activation anchors matched their original fingerprints.

The stopped writer staged the replacement binding and ordinary P059
confirmed head 9. An exact roster and owner-binding renewal approval
refused a wrong predecessor and accepted an identical retry. With the
prior roster expired and the replacement catalog awaiting confirmation,
preparation returned HTTP 503. Head 10 admitted the renewed catalog.
The ordinary Messaging worker stored exactly 180,224 bytes with two wraps.
One more byte of canonical plaintext produced
`recording-entry-too-large` before any provider effect. The owner opened the
original 132,242 bytes. Independent C2 was refused with
`recording-recipient` before pointer installation and produced no file.
After the provider restarted, C2 installed the exact pointer idempotently,
listed the grant and opened the same 132,242 bytes through active custody.

An independent readback verified eight linked collections, the exact
stored digest and both plaintext outputs. The private audit
`fed-crypto/p104-m2-stable-s027-qBoIRpqO/qualification-check/manifest.sha256`
passed readback (SHA-256
`ea2d597d6757ff4b74283c548cde7abb306d66928f1d031d7d7691433a97d8ef`).
No task containers remained. The result covers the restored exact-limit
path. The complete M2 campaign and production qualification remain open.

#### Fresh S027 restore, roster publication and exact Messaging retry {#p104-s027-fresh-recording-renewal}

Node `6bd58ccc7` restored the retained cut into a fresh private destination
on FileVault. The archive was mounted read-only. The ordinary startup
refused the closed candidate, and the recovery executor verified and
activated the selected image. The ModelStore owner resumed the exact pending
record after checking guest custody. The daemon reached running health and
stopped cleanly. The runtime and control inodes agreed with the activation
record after reopening the container. Neither the original restore nor
A's enrollment supplied device custody to this B.

The fresh B cut both predecessor delegations on a separate provider copy,
repaired the line at head 3 and activated Participant key index 2 after
provider restart. The operator recovered the original 1,140 bytes. A's
credentials were already out of their validity window in this diagnostic.

Ordinary Messaging admitted one new envelope with current local consent.
At head 4 the expired roster left a durable job without a prepared entry
or a provider write. The stopped ceremony reviewed the exact predecessor,
refused a wrong digest and staged the approved owner-only successor. Its
exact replay returned the same revision. After the successor start time,
PREPARE still refused while the provider held head 4. Ordinary publication
confirmed head 5. The same durable job settled once under B's generation 3
and the ordinary owner read returned the exact 1,188-byte envelope. The
original provider and archived data remained unchanged.

The host harness stopped at its final comparison of a printable artifact ID
with a SQLite BLOB, after the provider and Messaging had settled. The
independent readback decoded the canonical ID, checked the exact write
receipt digest against the stored bytes and found one new entry alongside
the unchanged historical entry. It also checked the activation digests and
all 82 members of the three diagnostic manifests. The two-member private
readback collection is at
`fed-crypto/p104-m2-fresh-s027-c0ipc17m/joined-readback/manifest.sha256`
(SHA-256 `fd5cb4ea49199c7856a72c5848f82dbe457e5e620bef9ff8e9c8a05720bad87f`).
The joined qualification with an independent authorized grantee and the
remaining P104-006 acceptance gates stay open.

### Native Participant P0/J10 and P0/J100 receive (2026-12-04) {#p104-native-participant-j10-j100}

Separately enrolled Participant grantees recovered the same 1,143 bytes
as their respective ordinary writers. The independent journal reader
authenticated zero Nyms and respectively ten and one hundred signed
facts. Both recovered profiles lacked a stored mnemonic and a P059
live basis or online slot. The measured cells used the same pinned
optimized Rust 1.88 native reader as P0/J1.

P0/J10 completed four exact reads at 50.995 ms cold and 20.777,
21.025 and 22.452 ms warm. Four independent I/O samples returned the
same exact bytes with zero journal commits and SQLite syncs and two
output syncs each. The private 10-member measurement collection at
`fed-crypto/p104-028-participant-p0-j10-20261204/measured-cell-evidence/manifest.sha256`
passed readback with SHA-256 `ff2c6751c2a4b044434afbb4f74ae2e630fc12971e3758f4792de3029e5d707a`.

P0/J100 returned four exact timing files at 47.979 ms cold and 25.674,
22.154 and 21.940 ms warm. One warm result exceeded 25 ms. The I/O phase
returned two exact files before refusing the next read, so the evaluator
admitted zero I/O samples. In a separate failure-only probe, the local
operator lease succeeded and the authorizing fetch plan refused an
authenticated passport in phase `not-yet-valid`. That probe supplied
neither a timing sample nor a UTC offset bound. It identifies this
specific Participant refusal. The prior Nym refusal still lacks a
captured authorizing phase.

The private three-member P0/J100 diagnostic collection at
`fed-crypto/p104-028-participant-p0-j100-20261204/receive-diagnostic-evidence/manifest.sha256`
passed readback with SHA-256 `8329661f7f75b232437c6961d380190bcac84c5d7e6b725d51223c6b14f43c5c`. The complete budget
and the fresh integrated matrix remain open.

### Local recording-passport preflight (2026-12-04) {#p104-recording-passport-preflight}

The [S008 reader](../60-solutions/008-agora/008-agora.md#private-vault-grants)
uses one local preflight for current owner, current grantee and historical
operator reads. After verifying the provider's passport, a signed start
at most one second ahead can request one wait before the first LIST or
GET. The daemon resamples UTC and the applicable authority after waking
and applies the same signed half-open interval. A stale grant, expired
lease, expired passport or sample still before the start gives a
refusal. Existing per-request signing and provider checks still apply.

Lean 4.19 and the Rust 1.88 reader agree on 12 shared traces, including
the exact delay limit, a lost authorization and a regressed UTC
sample. The optimized Rust build passed three focused tests covering
that decision, exact readback and output reauthorization. The private
five-member build collection at
`fed-crypto/p104-028-passport-start-20261204.n9Sy3O3W/native/manifest.sha256`
passed readback with SHA-256 `9f6db0ab4bf50cea206b6b09cf87a354794ed78dd7170de24dc5f8814e31bb03`. The wait is part of the
local latency measurement. The timing and independent I/O gates still
apply to the full native matrix.

### Native P0/J100 passport-preflight retake (2026-12-04) {#p104-p0-j100-passport-retake}

A fresh admitted Participant grantee used the pinned Rust 1.88
reader with the passport preflight after ordinary Messaging wrote
version one. The independent inspector authenticated 100 signed
historical facts, zero Nyms and absent online P059 custody. The four
timing reads matched every one of the original 1,143 bytes. Local times
were 43.821 ms cold and 23.510, 20.400 and 23.518 ms warm. All four
met their limits.

The independent I/O observer stopped on its LLDB subprocess timeout
before it produced a readback or any counters. The original I/O phase
admitted zero samples. The private six-member diagnostic collection at
`fed-crypto/p104-028-participant-p0-j100-retake-72b4d/original-retake-diagnostic-evidence/manifest.sha256`
passed readback with SHA-256 `ec7544d8f3593924291a7ed73abb864162968293fe5d37592e52ac31fce86a65`.

A separate I/O-only retake used the same executable, profile, grant,
historical depth report and evaluator. The observer used an owner-private
FIFO on internal APFS and retained launch markers. All four reads
returned the exact bytes with zero journal commits and SQLite syncs.
Each had two output syncs, observed as two `fsync` and two
`F_FULLFSYNC` calls. The addendum pins both original phase digests
and preserves the timeout. The four-member private collection at
`fed-crypto/p104-028-participant-p0-j100-retake-72b4d/independent-io-addendum-apfs/manifest.sha256`
passed readback with SHA-256 `3f83b2f070c2aafeb98547a3047b47a8eb5fa3e98521249c645c24183eac8824`. The two independent
phases meet the P0/J100 local budgets. The full pinned native matrix
remains open.

### Native N1 passport predicate (2026-12-04) {#p104-native-n1-passport-predicate}

The optimized Rust 1.88 reader returned the exact 1,143 bytes at 53.597 ms
local on its first attempt. Its first warm attempt refused with
`recording-authority`. Independently, all four LLDB I/O samples returned
the exact bytes with zero journal commits and SQLite syncs and only the
two output syncs. On the exact same binary both wrong-passphrase and
wrong-grant checks left no output. The private 12-member manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-n1-current-grant-receive-evidence/manifest.sha256`
passed readback (SHA-256
`c5a1b7f8a45437dde0fc5cdea3fc103097e475f1560bc38c6f93b917e7ab2237`).

A passive probe stopped only on failure branches and reproduced the warm
refusal. The operator lease check had succeeded. The current-passport
predicate refused at fetch planning, before the recording operations.
A separate successful run observed `not-yet-valid` at the advisory
passport check in session construction. It did not establish the phase
that caused the authorizing refusal. The warm budget and the full native
matrix remain open. The combined depth helper reproduced the exact
accepted grant proof and the authenticated one-entry, one-record Nym
inspection. The provider and guest shut down normally. The private
12-member manifest at
`fed-crypto/p104-028-integrated-candidate-20261203/native-n1-passport-predicate-evidence/manifest.sha256`
passed readback (SHA-256
`460199401f57974d91aa98da4cc30a55a3b5ecbc21e95b31f63259e425384e39`).

### Native N1/J1 after passport preflight (2026-12-04) {#p104-native-n1-j1-start-preflight}

Ordinary native Messaging stored one recording at the separate, pinned
Agora provider in an on-link Ubuntu guest. The selected grantee admitted
one Nym and one authenticated journal record, then removed the stored
mnemonic. The independent provider observer counted two accepted writer
snapshots and one recording. The grantee partition retained zero
snapshots and recording rows.

The optimized Rust 1.88 reader opened all 1,143 bytes at 50.769 ms cold
and 24.521, 22.869 and 22.795 ms warm. Four independent LLDB samples
returned the same bytes with zero journal commits and SQLite syncs and
two output syncs each. The same build refused the wrong passphrase and
uninstalled grant revision with empty output directories. Agora and
the guest stopped normally. The 11-member private manifest at
`fed-crypto/p104-028-native-n1-current-duxawqVK/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`9d1b01a628496c610db2f07ce0159e3f28a2d3155830eb13fb6bc74a0911b98a`). The N1/J1
cell meets both limits. The complete native matrix remains open.

The first N100/J1 preparation reached two ordinary births. A later
mint returned HTTP 428 `pseudonym_recovery_bundle_not_current` while the
last authenticated backup was behind the live Vault. The refusal kept
both encrypted birth commitments and both provider line counters
unchanged. This attempt ended before measurement. The seven-member
private collection
`fed-crypto/p104-028-native-n100-current-b86roRf3/scoped-refusal/manifest.sha256`
passed readback (SHA-256
`8ac8d98f51366bb2913ab6387198cdbb200efbb3ae2d9d6bbdd06f949d65e609`).

### Native N100/J1 exact readback and warm budget (2026-12-04) {#p104-native-n100-j1-warm-budget}

Successive diagnostic preparations exported the current recovery bundle
after each ordinary nym mint. A generic 1 MiB fixture reader first
stopped at the export response after 62 births and later at the mint
response after 83 births. Neither attempt published a provider snapshot
or reached a timed read. The refusal collections passed readback:

- `fed-crypto/p104-028-native-n100-backup-ho4wg414/scoped-size-refusal/manifest.sha256`
  (six members, SHA-256
  `b9fbf0bf43c4fe665cf0f9975402076b3bc53ef1d26f8ee0bb7723af40203b4f`).
- `fed-crypto/p104-028-native-n100-budget-kH4DNa9x/scoped-size-refusal/manifest.sha256`
  (seven members, SHA-256
  `b46c49fecea75d9d74e20c23e6d634060137a6fc8ae659ee9399422dd5e6d37e`).

A fresh preparation bounded those two fixture responses at 16 MiB,
using the daemon's request size ceiling as the reference. The ordinary
mint and export completed for all 100 nyms. The independent provider
observed two accepted writer snapshots
and one recording. The selected grantee retained one authenticated
journal record and removed its stored mnemonic.

The same optimized Rust 1.88 reader as N1/J1 returned the exact 1,143
bytes at 58.117 ms cold and 33.335, 34.162 and 28.977 ms warm.
All three warm reads exceeded the 25 ms limit. Four independent LLDB
I/O reads returned the same bytes with zero journal commits and SQLite
syncs and two output syncs each. The same build refused the wrong
passphrase and wrong grant revision with empty output directories.
Agora and the guest stopped normally. The 13-member private collection
`fed-crypto/p104-028-native-n100-readback-dMaHAoGp/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`7729141f29cafa3a4c821c8aeaf4c8b5b61aecec2c1c378892b7e2880f1bae51`).

A separate LLDB session traced the authenticated Vault open and three
exact Vault byte rechecks per read. All four outputs matched. The
instrumented spans overlap and include debugger overhead. The
four-member private diagnostic collection
`fed-crypto/p104-028-native-n100-readback-dMaHAoGp/stage-evidence/manifest.sha256`
passed readback (SHA-256
`73c2628c36f766c422e72b971328fe3372b92648885c22e6358621f6b56132d8`).
The warm budget and the complete native matrix remain open.

### N100/J1 component cost isolation (2026-12-04) {#p104-native-n100-j1-component-cost}

On optimized Rust 1.88, a synthetic 100-nym Vault opened in a median of
6.392 ms across 144 samples. Moving the parsed JSON fields instead of
cloning them changed the median to 6.301 ms across 144 samples. All 16
Vault tests passed in the experimental build. On the retained 1,268,662
byte Vault, three exact file comparisons took a median of 0.305 ms per
sample. Streaming comparisons took 0.332 ms with 64 KiB chunks and
0.316 ms with 256 KiB chunks. Each comparison mode had 32 samples.
The existing decoder and byte comparison are retained.

The next diagnostic uses the ordinary provider path to measure passport
exchange, LIST-VERSIONS, GET, Vault opening and output separately.
The component measurements exclude the live provider and durable
publication. The native warm budget remains open. The 15-member
private collection
`fed-crypto/p104-028-vault-copy-611cizr0/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`6b5dd1fed542872928d967c78a6f2752c747ad45739c6d81834273f874ce7dd5`).

### Native N100/J1 provider and custody stages (2026-12-04) {#p104-native-n100-j1-stages}

A fresh isolated Agora admitted one recording from ordinary native
Messaging and a separate grantee. The grantee minted 100 nyms with a
current recovery export after each mint and removed its stored mnemonic.
Both phases used the same optimized Rust 1.88 build and active grant.
The reader returned the exact 1,143 bytes four times with the stage
probes off and four times with them on. Wrong passphrase and wrong
grant revision produced zero files. Agora and the guest stopped normally.

Without the probes the first local receive took 61.165 ms. The warm
receives took 32.602, 31.266 and 31.515 ms. With the probes the warm
receives took 30.660–34.693 ms. Every warm sample exceeded 25 ms.
The median warm sample spent 11.401 ms of local time across passport
issuance, LIST-VERSIONS and GET after subtracting their TCP calls.
The corresponding stage medians were 7.871 ms to authenticate and
select from the Vault, 1.991 ms to check the selected nym anchor,
7.819 ms for two output synchronization calls, and 0.234 ms for three
exact Vault byte rechecks. Each stage median uses its own samples.

The 13-member private collection
`fed-crypto/p104-028-native-n100-stage-54tmq6no/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`75006f1df01e19c1f2bde9423b8a9b01c1aa654d3556120d4a7a5bdd3bc130e3`).
The warm budget remains open. Any optimization needs a fresh
unprobed comparison and separate I/O observations through the same
provider path.

### Native Agora proof reuse and passport wait (2026-12-04) {#p104-native-local-read-proof}

The installed Vault credential retains the checked descriptor of its
local holder key. Its passport request carries the exact local reply
expectation. Current owner and grantee reads carry a typed proof for one
passport, TLS exporter and action. The transport checks those claims
before sending the existing frame. The provider verifies the full wire
proof under its current grant. Operations supplied as raw proof bytes
continue through the transport verifier. The Rust suite passed 68 tests
across identity, transport and the focused daemon groups.

The initial grantee minted 100 nyms with a current recovery export.
The writer remained in an unknown outcome. After restarting Messaging,
the pending job
reached four attempts with the same prepared bytes and artifact.
The provider retained writer head 1 and zero recording rows. This run
ended before timing. The eight-member private collection
`fed-crypto/p104-028-local-read-proof-8pkeydc5/scoped-refusal/manifest.sha256`
passed readback (SHA-256
`5d77bd275a1ecc4bfe7ef940193587ef04b7dc64ccc85810844cfb44db04b286`).

A fresh ordinary writer and grantee completed the same N100/J1 fixture.
Two timing batches per build alternated baseline, candidate, candidate,
baseline through the same provider. Across six warm samples per build,
the local median fell from 30.622 to 27.663 ms. All six candidate warm
samples exceeded 25 ms. All four independent candidate I/O samples
passed. The 20 comparison and I/O readbacks matched the exact 1,143
bytes. Wrong passphrase and wrong grant revision produced zero files.

On that same fixture a separate stage probe returned eight exact
readbacks and reproduced two local spikes of 411.189 and 417.276 ms.
The waits for the signed passport start took 377.122 and 383.307 ms.
The runtime's bounded wait retains the signed validity boundary. The
warm budget remains open. Operational NTS is tracked separately in
P104-005. The 19-member private collection
`fed-crypto/p104-028-local-read-retake-amqj7eja/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`7050be06c0b3b2006806200c01ba0e4d318b3eb9a06c63a737b0cb740c5d41de`).

### Current nym grant read projection (2026-12-04) {#p104-current-nym-read-projection}

New device-local nym stages authenticate the current Vault, verify the
active entry and match its dedicated Agora agreement key against the
independent recipient index. They retain only the Agora-purpose packed
KEM seed inside a projection sealed with the same operational Vault
secret under a distinct purpose. The projection binds the exact Vault
bytes, nym, recipient CID and index. The current reader needs that
publication and the current operational secret. It still checks the
recipient CID and the existing lease, grant and Vault checks at the
decapsulation and local release boundaries. Earlier stages and changed
Vault publications take the ordinary authenticated Vault read path.
The device grant remains excluded from the profile archive. Historical
read and restore continue to use their existing custody.

Optimized Rust 1.88 passed 19 recording checks and one passport-window
check. The current-grant fixture exercised both key-open paths and
refused a missing Vault, missing operational unlock, modified projection,
wrong key index and retired nym. Lean 4.19 checked nine theorems for the
publication, custody and release guards. The 10-member private acceptance
manifest
`fed-crypto/p104-028-nym-projection-component-JFfH13O8/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`9a15240adc839e6ce14d8b9ba6b5fe4fb23329505f194f13e1e2a2d09bfb56b3`).

The first installed N100/J1 attempt reached the ordinary recording and
V1 stage. The candidate refused the fixture's ambiguous middleware roots
before V2 stage. A stopped-profile probe with one resource root reached
the expected provider-authority refusal after the provider stopped. The
fresh retake then stopped earlier. Its ordinary Messaging job retained an
`outcome-unknown` preparation after two attempts. Both providers shut
down cleanly. The two trials produced zero timing samples. Their private
acceptance manifests passed six-member readback each.

- `fed-crypto/p104-028-nym-projection-component-JFfH13O8/scoped-refusal/manifest.sha256`
  has SHA-256 `e2bab7a120d59ae373a08a213e00011341e30da4d4a6c1c76347fad1bad70627`.
- `fed-crypto/p104-028-nym-projection-retake-gnuxz7cl/scoped-refusal/manifest.sha256`
  has SHA-256 `0c89ff25668bbe1e6af123fb6209d3ed574d6c05bef7c43a317b378cdaf9fdf0`.

An installed N100/J1 trial then stored one ordinary recording. The same
private grantee installed a V2 index through `stage-recording-grant`,
repeated the command with byte-identical sealed custody, and read the
original 1,143 bytes through `read-granted-recording`. The recording
writer probe observed a settled job and one provider recording row. This
run did not reproduce the previous `outcome-unknown`.

The timing inspector refused the new sealed record. The pinned inspector
accepts V1. It authenticated the same stopped fixture with its exact
V1 grant and verified N100/J1. The fixture then restored the exact V2
record. No timing samples came from this trial. The four-member private
manifest
`fed-crypto/p104-028-writer-window-probe-Q0Amthp0/ordinary-v2-evidence/manifest.sha256`
passed readback (SHA-256
`50eb7d97c2e640305e29aa9c34174008bc9eee885ea74b33c43afe36d68ba2c2`).

### Paired native N100/J1 timing (2026-12-04) {#p104-paired-nym-read-projection}

The fresh isolated trial prepared one recording and a 100-nym Vault
with journal depth one for the selected nym. It ran the same optimized
Rust 1.88 reader on the same operator profile and provider in the order
V1, V2, V2, V1. Both sealed indices came from the ordinary stage command.
The older inspector checked the exact V1 index before restoring V2.
The ownership checks and signed passport start remained in local elapsed
time. V2 reduced the warm median from 27.026 to 19.455 ms. Its six warm
samples ranged from 18.604 to 20.616 ms and each met 25 ms. All six V1
warm samples exceeded that limit. The two V2 cold samples took 42.923
and 40.996 ms and met 125 ms.

All 20 readbacks returned the original 1,143 bytes. The four independent
V2 I/O observations each showed two output syncs, zero commits and zero
SQLite `xSync` calls. Wrong passphrase and wrong grant revision produced
no output. The writer probe again settled with one accepted recording.
These probes did not establish the cause of the earlier unknown result.
The provider and guest stopped cleanly. The 23-member private acceptance
manifest
`fed-crypto/p104-028-writer-window-retake-vcfczx0u/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`23242796b719b4484c8e3912b3a94003e297d7d37421391f9f85aa4402596063`).

N100/J1 met the measured local budget in this diagnostic. The remaining
matrix and fresh joined qualification remain open.

### Paired native N100/J100 and N10/J10 timing (2026-12-04) {#p104-paired-deep-nym-read-projection}

Each isolated run staged one recording and verified the selected active
nym's birth record under the normal stopped operator. The pinned fixture
helper exported the exact accepted grant proof and added authenticated
same-key renewals with a start at least ten minutes after the later of
the grant and device expiry. An independent invocation authenticated
the complete selected scope and confirmed its depth. The fixture
kept generation one active and left the measured Vault unchanged.

The reader binary and the provider were fixed within each V1, V2, V2,
V1 comparison. Measured local time retains the signed passport start.

| Cell | V1 warm median | V2 warm median | V2 warm samples within 25 ms |
| --- | ---: | ---: | ---: |
| N100/J100 | 26.261 ms | 20.194 ms | 6/6 |
| N10/J10 | 18.725 ms | 17.934 ms | 6/6 |

Both V2 cold measurements in each cell met 125 ms. Each run returned
20 exact readbacks, passed four independent I/O observations with two
output syncs and zero commits or SQLite `xSync` calls, and refused the
wrong passphrase and grant with an empty output directory. Both
providers and guests stopped cleanly. The private evidence manifests
passed 25-member readback each.

- `fed-crypto/p104-028-native-n100-j100-__llwd0d/scoped-evidence/manifest.sha256`
  has SHA-256 `42ed475f95649dcb5f7fba921c2369ea735b85883b9d1e7e62b5884f3643f187`.
- `fed-crypto/p104-028-native-n10-j10-0yv81p9i/scoped-evidence/manifest.sha256`
  has SHA-256 `c0b1d1a1ad4a0b25339665674f0d81ca2e0ed62a033068515a967903ab065939`.

### Native N10/J1 local timing limit (2026-12-04) {#p104-n10-j1-warm-limit}

The paired run returned 20 exact recordings, passed both V2 cold
samples and four independent V2 I/O observations, and refused both
controls without output. Four of six V2 warm samples met 25 ms. The
middle warm sample exceeded that limit in each V1 and V2 series. The
V2 misses measured 231.184 and 123.366 ms. The complete result leaves
this cell's local timing limit open. An earlier passport-start trace
provides a specific stage to check for these delays. The N10/J1 samples
do not isolate the cause. The private 22-member manifest
`fed-crypto/p104-028-native-n10-j1-hyim1kr_/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`d243d42ffff371a691a7e5b553218ddcd53dcfbac9bbfdb01a9e4922ef2177f0`).

A separate N10/J100 attempt stopped while installing the owner reference.
The ordinary command returned `p059-provider-device-recording-authority`
before the writer started. The provider's after-readback found zero
recording rows and the provider and guest stopped cleanly. This trial
produced no timing samples. Its eight-member private evidence manifest
`fed-crypto/p104-028-native-n10-j100-k31va439/scoped-refusal/manifest.sha256`
passed readback (SHA-256
`9c8e1f7433836889969a8d36cfdc5455c6fece7ad871923fb509a641accc57b9`).
The N100/J10 attempt reached the same refusal before timing. Its
provider also reported zero recording rows and shut down cleanly.
The eight-member private evidence manifest
`fed-crypto/p104-028-native-n100-j10-4036wp6g/scoped-refusal/manifest.sha256`
passed readback (SHA-256
`ceef39e5f97f140f62b9cb4d72c5d48ab0881a77fd7f4605e096986321f3c602`).

The aggregate diagnostic rechecked the underlying manifests for all
nine Nym trials. Seven have measurements from the same reader build.
Six met both local timing and I/O limits, and two stopped before timing.
The private aggregate manifest at
`fed-crypto/p104-028-native-n10-j10-0yv81p9i/nym-matrix-summary/manifest.sha256`
has SHA-256 `625a0a77f343b817cb53e1482a08e2a02b1aa0a5c7e88522f66cac62ecc8d183`.
The complete native matrix and fresh joined qualification remain open.

### Current-reader P0/J100 retake (2026-12-04) {#p104-current-p0-j100-retake}

The fresh admitted Participant cell used the same pinned reader as the
nine Nym probes. The stopped-profile helper authenticated 100 historical
records and zero Nyms, with neither an online P059 slot nor live basis.
The ordinary provider recording and grant were accepted before timing.
The independent collector replayed the cell receipt, its depth witness
and both phases. Local timing was 46.352 ms cold and 23.280, 16.164 and
17.239 ms warm. All eight reads returned exact bytes. Independent I/O
showed two output syncs and zero commits or SQLite `xSync` per read.
Both refusals produced no output. Agora and the guest shut down cleanly.
The private 16-member manifest
`fed-crypto/p104-028-native-p0-j100-current-8by2nc6e/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`be21c800a8b92d47c897ede53178c78c3cb52e493f764cb173c5d8543efd7666`).

### Current-reader P0/J1 and P0/J10 retakes (2026-12-04) {#p104-current-p0-short-retakes}

The independently admitted Participant profiles used the same pinned reader
as P0/J100 and the Nym trials. Each had zero Nyms and respectively one or ten
authenticated journal records. Each returned eight exact reads across the timing
and independent I/O phases. All I/O samples met the limits and observed two
output syncs, zero commits and zero SQLite `xSync` per read. The wrong passphrase
and wrong grant controls produced no output. Both providers shut down cleanly.

| Cell | Cold (125 ms limit) | Warm (25 ms per sample) | Result |
| --- | ---: | --- | --- |
| P0/J1 | 141.209 ms | 21.507, 17.765, 17.506 ms | Cold sample exceeded the limit |
| P0/J10 | 42.431 ms | 31.501, 17.164, 18.744 ms | First warm sample exceeded the limit |

Both private 16-member manifests passed readback.

- `fed-crypto/p104-028-native-p0-j1-current-ur8eq7ju/scoped-evidence/manifest.sha256`,
  SHA-256 `fd255f3a5d6b957cddbaaf3c6b01e5b4a46b9fd1a0d17a4213dd40c15c641d35`.
- `fed-crypto/p104-028-native-p0-j10-current-1evwxhvt/scoped-evidence/manifest.sha256`,
  SHA-256 `51a4e01f3ac1ca125929b5603eb7f2090b5bb69afae92a9f78801983ce401b7d`.

The pinned reader now has measurements for ten of the twelve native cells.
Seven met both budgets. P0/J1, P0/J10 and N10/J1 exceeded a latency limit.
N10/J100 and N100/J10 stopped at owner-reference installation before timing.
The cause of the Participant timing misses remains undetermined. The later blocked-cell retakes complete the matrix.

### Owner-reference admission probe (2026-12-04) {#p104-owner-reference-admission-probe}

An instrumented build ran the stopped operator command twelve times on a
fresh native fixture. Each verified a newly presented passport, signed LIST
while the passport was current and installed the same reference. At the
instrument's first sample after verification, the signed start was between 302
and 1,207 ms in the past. The isolated provider reported zero recording rows
before and after the probe. Agora and the guest shut down cleanly.

This probe did not reproduce either pre-timing refusal. The next distinguishing
case needs a verified passport with a signed start still in the future at the
local signing boundary. The nine-member private manifest passed readback at
`fed-crypto/p104-028-owner-reference-probe-YkAnfJnD/scoped-evidence/manifest.sha256`
(SHA-256 `f8d9926a6b2526fde62ae201a9e5d22cc38b5d657f4587919309f31eee887582`).

### Owner-reference signed-start boundary (2026-12-04) {#p104-owner-reference-signed-start}

A controlled native fixture changed only the local signing-time sample to
500 ms before the verified passport's signed `valid/from`. The original
stopped installer then returned `p059-provider-device-recording-authority`
before LIST; ordinary controls before and after installed the same reference.
This reproduces the refusal mechanism, **not** the unobserved timing of the
two earlier Nym cells. Its private ten-member manifest passed readback at
`fed-crypto/p104-028-owner-reference-controlled.T5PXymye/scoped-evidence/manifest.sha256`
(SHA-256 `a2212b0ab9c854f1f60047e28297469621ad5c8013b7df7127ca1eea460b050e`).

The reviewed candidate shares the current-reader's bounded start wait with
the stopped owner-reference installer. On an isolated provider and ordinary
CLI, an acceptance-only advancing-clock probe produced four outcomes: ordinary
install, install when the first sample was 499 ms before the signed start,
refusal before LIST at 1,499 ms, then ordinary install. The wait is capped at
one second and the actual LIST signature still checks current local authority
and the signed half-open interval. Rust 1.88 passed 19 recording checks and
the passport-window check. Lean 4.19 passed all 12 shared signed-start traces.
The provider reported zero recording rows before and after and shut down
cleanly with the guest. The private 13-member manifest passed readback at
`fed-crypto/p104-028-owner-reference-wait.dICccKH2/scoped-evidence/manifest.sha256`
(SHA-256 `ae92f1148113d065cf9b9ec80c1bd18cf80a17cc9c1b466aae3af5c71a74fac4`).
The probe binary contained the reviewed product change plus the documented
clock instrumentation; ordinary fresh retakes use the uninstrumented build.
This diagnostic does not establish the original two refusal causes or close
the twelve-cell cost qualification.

### Mixed-compiler N10/J100 and N100/J10 diagnostics (2026-12-04) {#p104-current-nym-blocked-retakes}

Two isolated native fixtures staged the repaired, uninstrumented daemon
(SHA-256 `51a60fe11d9f4f0c3a2d04ba5da011dc143d4fbf8fc2e68f1de7cfe6be5abb22`)
for the later grant projection. The fixture's `native_cohort.py` called
`native_fixture.DAEMON` for bootstrap and owner-reference installation; that
constant still pointed to the earlier binary (SHA-256
`b906d6c69c034f81bb069f9ae64f524d0bc7f1e8500e3c7b8227459795ded4c7`).
The staged repaired binary embeds Homebrew Rust 1.98 (`88d9e12ae`), because
its build pinned Cargo without setting `RUSTC`. They retained the pinned Rust
1.88 reader
(SHA-256 `f4924c098cd22097f980b4230f10e6ca0c97ddc9867f999b4ee2b23bf90f6863`)
as the preceding ten cells. Ordinary Messaging stored one remote recording per
provider and the fixture staged the exact V2 grantee index. The independent
collector checked authenticated Nym and journal depths, eight exact reads,
four I/O samples, two refusal cases and clean provider and guest shutdown.

| Cell | Cold (125 ms limit) | Warm (25 ms per sample) | I/O |
| --- | ---: | --- | --- |
| N10/J100 | 47.284 ms | 21.318, 19.750, 17.171 ms | Four passed |
| N100/J10 | 43.801 ms | 19.248, 17.924, 21.058 ms | Four passed |

Every I/O sample observed two output syncs and zero commits or SQLite
`xSync`. Both refusals left the output directory empty. The private
19-member manifests passed readback:

- `fed-crypto/p104-028-native-n10-j100-current-hpcdjy6h/scoped-evidence/manifest.sha256`,
  SHA-256 `84eaaf313fa9b94ecce44b25accece495d22fcd5bf3f9943fd0688e78d850347`.
- `fed-crypto/p104-028-native-n100-j10-current-p_c8rlqa/scoped-evidence/manifest.sha256`,
  SHA-256 `eb22ceffc13828fabf952258091d176ed064e59fe3596447de08ed47607734a3`.

All twelve cells have measurements on the same Rust 1.88 reader: nine met
both budgets and three exceeded a latency limit (P0/J1, P0/J10 and N10/J1).
The retakes mix fixture and reader revisions as well as compiler versions.
The repaired owner-reference installer was never invoked in their bootstrap.
They do not qualify the integrated Rust 1.88 path or prove the cause of the
earlier refusals.

### Rust 1.88 staged-binary retakes (2026-12-04) {#p104-rust188-owner-reference-refusals}

The exact repaired source was rebuilt with both Cargo and `RUSTC` explicitly
pinned to Rust 1.88. Its uninstrumented daemon embeds compiler commit
`6b00bc388` (binary SHA-256
`4485c1566b3b2953f2d5ac2f3803edca7a4c9e3735990c32172f071e311a09d8`).
The private compiler audit confirmed the prior stage as Rust 1.98 and the
reader as Rust 1.88. Its six-member manifest passed readback at
`fed-crypto/p104-028-rust188-stage-build-r0dkm8b9/scoped-evidence/manifest.sha256`
(SHA-256 `c32d0803d364b30a94f77115a724e6d5c49d76cbf9f96085ae3fff4d0e7bc902`).

Fresh N10/J100 and N100/J10 fixtures staged that Rust 1.88 binary but
stopped at `install-recording-reference` with
`p059-provider-device-recording-authority` before timing. A pin audit found
that the installer still ran in the earlier fixture binary, so these refusals
cannot be attributed to the Rust 1.88 product stage. Each provider reported
zero recording rows and shut down cleanly with its guest. The CLI maps
several local and remote causes to that one code. Their private 11-member
manifests passed readback:

- `fed-crypto/p104-028-native-n10-j100-rust188-6blkf0k8/scoped-refusal/manifest.sha256`,
  SHA-256 `85f8547c1ae09b5a98d747f0d2cefd517a6d1945c8d4dd9de7aa0a1c8d2fac91`.
- `fed-crypto/p104-028-native-n100-j10-rust188-3dezf7o0/scoped-refusal/manifest.sha256`,
  SHA-256 `ad5ef9bc9f09aa513106796bdbd46ec9a1cc318fd35b6a3f1182e478d259cd89`.

P104-028 stays open. The old fixture's refusal cause is unresolved.

### Native fixture pin and depth-helper audit (2026-12-04) {#p104-native-fixture-pin-audit}

A fresh N10/J100 run used one Rust 1.88 diagnostic daemon (SHA-256
`44d366bd0f45610d0d57500ad2e94bacf9e7928421a25ef1d8211935341979bc`)
from bootstrap through owner-reference installation. The local fixture removed
a second middleware resource root; with both roots present, the daemon had
refused duplicated factory bindings before the cryptographic path. Bounded
acceptance-only stderr capture showed a signed passport already in effect,
all five local signing guards true, a successful signature and a successful
scoped provider LIST. Installation succeeded. The provider then held the
ordinary recording, and the fixture completed its readback preparation.

The pinned depth helper (SHA-256
`e2af18d4b4011c449d485bac5f471113e9e9fd4e22aa12017779abd2db668b23`)
was built from the older `6d78c613` source. Its first authenticated depth
inspection returned `recording-integrity` against the newly prepared profile.
No timing or I/O sample followed. This is a mixed-revision helper failure;
it does not diagnose the current reader. The private ten-member pin-audit
manifest passed readback at
`fed-crypto/p104-028-native-n10-j100-single-root-fc5d95pz/scoped-evidence/manifest.sha256`
(SHA-256 `e79923e2a952544cc1f10c3d3bf14e4eb521ee3aacc27d32102a846df51cddc2`).
The next retake must build the depth helper against the same source and pin
that binary in the fixture before measuring all twelve cells. The product
signed-start fix has one native diagnostic success, not an integrated
qualification. Operational NTS remains a separate open gate under P104-005.

### Uniform Rust 1.88 Nym retakes (2026-12-04) {#p104-uniform-nym-retakes}

The acceptance depth helper was rebuilt from the same product source as the
Rust 1.88 daemon, with the current stopped-profile lease and grant reader.
Its acceptance-only source diff has SHA-256
`dfc647dda075af316bfee8ed35443e51d04c6e45dc471bed4e71b79e0bfda3ad`.
The private four-member helper-build manifest passed readback at
`fed-crypto/p104-028-current-depth-helper-abqljkfd/scoped-evidence/manifest.sha256`
(SHA-256 `9a1a97c4fa8bbf1f3c0796ccf062ddd8f5a8cb1149863c50efb70419ee02a949`).
The helper binary has SHA-256
`87dd1d5e50e7124023aadd9cf94329d477e2e7d226f1c095e523ae718f39cc33`.
The uninstrumented product daemon has SHA-256
`4485c1566b3b2953f2d5ac2f3803edca7a4c9e3735990c32172f071e311a09d8`;
the optimized Rust 1.88 reader retains SHA-256
`f4924c098cd22097f980b4230f10e6ca0c97ddc9867f999b4ee2b23bf90f6863`.
The finish command pins that daemon for owner-reference installation and
checks the same-source helper before measurement. A later source audit
found that the prepare command called the separate `native_n1.py`, which
booted the profiles with the earlier `b906d6c6…` daemon. These two fixture
results cover the current reader and depth helper with a mixed bootstrap.

Fresh N10/J100 and N100/J10 fixtures each stored one ordinary provider
recording. Authenticated inspection observed the requested Nym count and
journal depth before and after the acceptance-only padding. Each cell
returned the exact original bytes eight times, passed four latency and four
I/O samples, refused wrong passphrase and grant with no output, and shut down
the provider and guest cleanly. The local receive timings were:

| Cell | Cold (125 ms limit) | Warm (25 ms per sample) | I/O |
| --- | ---: | --- | --- |
| N10/J100 | 43.300 ms | 18.233, 18.200, 17.843 ms | Four passed |
| N100/J10 | 46.037 ms | 18.780, 20.738, 19.154 ms | Four passed |

Each I/O sample reported two output syncs and zero commits or SQLite `xSync`.
The private 31-member manifests passed readback:

- `fed-crypto/p104-028-native-n10-j100-current-helper-ry9yfckq/scoped-evidence/manifest.sha256`,
  SHA-256 `fc7f8ac504ffb4d020f28b995672c5f693419570a9a002384c9419c7451d1ece`.
- `fed-crypto/p104-028-native-n100-j10-current-helper-6_0qc1sd/scoped-evidence/manifest.sha256`,
  SHA-256 `9d0d8a60fcede4efa548e61fe765c626593f782e24637b667edac10bf27fe000`.

This resolves the fixture-version mismatch for these two cells. P104-028
remains open for a fresh uniform twelve-cell campaign, including the three
previous latency misses, and for production-family qualification.

### Uniform N10/J1 latency refusal (2026-12-04) {#p104-uniform-n10-j1-limit}

Two further fresh N10/J1 fixtures used the same Rust 1.88 product daemon,
acceptance helper and optimized reader pinned above. Each stored one ordinary
recording, confirmed ten authenticated Nyms and one journal record, returned
eight exact reads, passed all four I/O observations and both refusal controls,
and stopped the provider cleanly. The warm latency budget failed in both runs:

| Run | Cold local time | Warm local times | Budget result |
| --- | ---: | --- | --- |
| Uniform | 41.235 ms | 20.461, 362.527, 15.486 ms | Third sample failed |
| CPU comparison | 44.702 ms | 19.155, 118.604, 18.395 ms | Third sample failed |
| Per-read CPU probe | 44.868 ms | 22.180, 107.125, 17.975 ms | Third sample failed |

The first acceptance wrapper exited zero because it checked phase completion
but omitted the per-sample `budget-pass` values. Its retained scope reports
this harness defect and the actual latency refusal. The second wrapper added
an explicit final budget assertion and exited one after preserving all phases
and controls. Process-level `/usr/bin/time -l` reported 2.56 s real, 0.12 s
user and 0.05 s system for its timing process. That aggregate includes startup,
network waits and all four reads; it cannot assign the delay to one local read.
A third fresh run used an acceptance-only Rust 1.88 reader with `getrusage`
around each complete receive. Its third read spent 290.875 ms wall time, but
only 17.453 ms user and 2.909 ms system CPU. The independently measured local
part was 107.125 ms, so at least 86.763 ms of that part was non-CPU time.
The diagnostic binary was compiled from the product source plus the retained
acceptance depth-helper patch, this CPU probe and `nix/resource`. Its exact
source patches and build manifest are retained; it is not a qualifying reader.
This localizes the repeated miss away from CPU-heavy cryptography, but does
not yet distinguish local I/O waiting from process scheduling. Under
[D09](node:DEV-GUIDELINES.md#diagnostic-triggers-and-first-checks), the next
experiment must distinguish those two causes before changing implementation
or budget. A green rerun alone would not explain the repeated middle-sample
miss. P104-028 remains open.

The private scoped manifests passed member readback:

- `fed-crypto/p104-028-native-n10-j1-uniform-kvijm9kw/scoped-evidence/manifest.sha256`,
  28 members, SHA-256 `c872fb5aa3191b886651fcbda452b1fac290c935f9c4c8f9951378aec764456c`.
- `fed-crypto/p104-028-native-n10-j1-cpu-nn77m8a6/scoped-evidence/manifest.sha256`,
  30 members including process timing logs, SHA-256
  `c1fb501b65a39262e0d3140fe1ff73d8e0b9fb3d31fc6717438e6670396a7ac9`.
- `fed-crypto/p104-028-native-n10-j1-percall-117z_253/scoped-evidence/manifest.sha256`,
  30 members including per-read CPU observations, SHA-256
  `a3f46a4461bf5efb6eaad18bccf0292275c1892443d9fe8ab71fa3f8a48a3899`.
  The five-member diagnostic build manifest has SHA-256
  `bf32d7536b8e49e590cfbcb18a4bd2bfc31e89cfb58bccc98910b2879fce5bf7`.

### P104-028 receive-stage probes (2026-12-04) {#p104-n10-j1-stage-probes}

Six further fresh N10/J1 fixtures used the same Rust 1.88 product daemon,
current acceptance depth helper and optimized dependencies. Each completed
four timing and four I/O samples, returned the exact original bytes eight
times, refused the wrong passphrase and grant, and stopped the provider. The
first three fixtures used one diagnostic reader that logged each output
`sync_all()` *inside* the measured operation. All three passed. Their
second warm local samples were 18.289, 20.070 and 18.807 ms. In-call
logging can perturb the measurement. These passes are diagnostic.

The next reader buffered both sync durations in thread-local memory and
printed them only after the receive. Its second warm local sample failed at
209.391 ms against the 25 ms limit. The complete call used 371.949 ms wall
time, 18.172 ms user and 3.006 ms system CPU; its file and directory syncs
used 5.485 and 4.490 ms. At least 178 ms of its local interval is therefore
outside both measured sync calls and the entire call's CPU time. This is a
bound, not an attribution to a specific wait or scheduler event.

A further acceptance-only reader buffered nine stage durations. One
preparation attempt never reached the reader: Messaging retained an
`outcome-unknown` PUT through the fixture's 55-second writer-settle bound.
The next two fresh fixtures used a 120-second bound for that preparation
only, with the same reader and measurement limits. The first failed its
second and third warm samples at 27.403 and 27.211 ms; output publication
used 18.708 and 17.392 ms respectively, including file and directory syncs
of 18.032 and 16.755 ms. The second passed all samples (cold 42.541 ms;
warm 17.758, 15.997 and 19.450 ms). The passport-start wait was below
0.104 ms in both runs. These stage probes did not reproduce the larger
unaccounted interval, so they cannot assign its cause. An earlier setup
attempt used a provider run ID beyond the provider's 21-character limit;
it produced no profile or timing sample. The separate private eight-member
setup-refusal manifest at
`fed-crypto/p104-028-stage-setup-refusals-20261204/manifest.sha256`
passed readback (SHA-256
`8b9d9ada3430d9326ac31e4477278ed88d8d458465810c3ca1fc442e31372deb`).

These three reader variants provide diagnostic evidence. The six private
scoped manifests passed readback:

- `fed-crypto/p104-028-native-n10-j1-sync-1kmc965a/scoped-evidence/manifest.sha256`,
  30 members, SHA-256 `238776512349c7fe44d2903ea8c6cceeb736d7bbe44915abfd36379f2c79104e`;
- `fed-crypto/p104-028-native-n10-j1-sync2-q35ykxdu/scoped-evidence/manifest.sha256`,
  30 members, SHA-256 `93093b819e22de7e222ad4ca285ac1b449019e225c78d219c2f04bec00e78bd6`;
- `fed-crypto/p104-028-native-n10-j1-sync3-hd0ymdvh/scoped-evidence/manifest.sha256`,
  30 members, SHA-256 `97382647fd13ae14da0e8340a11182c474201869dfd5f506a4aed7ad1684ee16`;
- `fed-crypto/p104-028-native-n10-j1-buffered2-sz77ovrf/scoped-evidence/manifest.sha256`,
  34 members, SHA-256 `71ee14d284df99b0b92cb99511191cc97f7103b146c17bb4627bf848b48c2a7a`;
- `fed-crypto/p104-028-native-n10-j1-stage2-nmd2zzru/scoped-evidence/manifest.sha256`,
  35 members, SHA-256 `0dd3463940dae7f088a9559764019502e004325aadfdd025289d9445ee8e574c`;
- `fed-crypto/p104-028-native-n10-j1-stage3-lquz7g7f/scoped-evidence/manifest.sha256`,
  35 members, SHA-256 `5935c3ae4f3232e467314107512522332e4a1fb46918285e4a34f9b38bd06684`.

### P104-028 local authorization and TLS costs (2026-12-04) {#p104-agora-auth-costs}

One fresh N10/J1 fixture exercised the ordinary writer, a remote provider,
and the grantee with a staged V2 grant. The optimized Rust 1.88 diagnostic
reader buffered elapsed time and raw TCP time at nine non-overlapping
boundaries. It timed grant, Vault and unlock checks as nested spans.
Collection verified that the raw TCP time within the boundaries exactly
matched the total subtracted by the timing harness in every sample.

Four separate timing processes returned exact bytes in all 16 calls.
All four cold calls met 125 ms (41.092–45.352 ms). Eleven of the twelve
warm calls met 25 ms (17.720–24.065 ms). The second warm call in the
second process took 25.102 ms locally. Its local passport session and
fetch took 6.789 and 4.507 ms after TCP subtraction. Output publication
took 10.689 ms. Grant, Vault and lease rechecks together took 1.540 ms,
including rechecks already counted in the surrounding stages. Passport
start took 0.132 ms. The timing process observed 43 involuntary context
switches across that receive, which includes work before the timed
interval. The counters alone cannot establish the source of the delay.

Four independent I/O calls returned exact bytes, each with two output
syncs, zero journal commits and zero SQLite `xSync` calls. Wrong
passphrase and wrong grant revision produced no output. The provider
and guest stopped cleanly.

The trace accounts for the observed small miss. The earlier 209.391 ms
miss remains unattributed. Before making a change aimed at that stall,
capture a recurrence with matching thread wait evidence or compare
runs that differ in the suspected wait. The 25 ms limit and the full
twelve-cell run through the ordinary Rust 1.88 path remain P104-028
qualification criteria.

The private 43-member manifest at
`fed-crypto/p104-028-native-n10-j1-auth-8os21adx/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`a95f46deb66b008266a96aae86f36e15179851574b5f3455449218a165e9c044`).

### Uniform native Agora matrix progress (2026-12-04) {#p104-uniform-agora-matrix-progress}

The native fixture now calls the same entry point for prepare and finish.
Both verify the Rust 1.88 daemon from Node `69ebd28b7` with SHA-256
`4485c1566b3b2953f2d5ac2f3803edca7a4c9e3735990c32172f071e311a09d8`.
The ordinary Messaging writer also runs under that daemon. The pinned
reader and stopped-profile depth helper share that product baseline.
The Linux Agora provider retains its separate pin from Node `e84fcec74`.
The `agora-service` and `agora-core` sources match the client baseline.
The fixture checks the same sealed grant at inspection, measurement and
the end of the controls. Nym inspection opens the installed V2 grant.

Three fresh cases passed both limits. Each stored one ordinary provider
recording, returned eight exact readbacks, refused wrong passphrase and
wrong grant without output, and shut down the provider and VM cleanly.
All twelve I/O samples observed two output syncs, zero journal commits
and zero SQLite `xSync` calls.

| Cell | Cold local time | Warm local times |
| --- | ---: | --- |
| P0/J1 | 40.179 ms | 16.047, 16.738, 17.062 ms |
| P0/J10 | 40.854 ms | 17.275, 18.690, 17.735 ms |
| N10/J1 | 42.055 ms | 15.871, 19.231, 17.409 ms |

The private campaign readback at
`fed-crypto/p104-028-uniform-campaign-qrltpm1n/readback-vrmm2wva/manifest.sha256`
has SHA-256 `c1821a35af463b1590f162baa0ea10bf0fb531320ff50fe4d9fa79085558f3f8`.
It validates the three cell manifests and lists the nine remaining
dimensions. The campaign tool pins are in
`fed-crypto/p104-028-uniform-campaign-qrltpm1n/tools.sha256`
(SHA-256 `9dee348d5e9528ab454b08d13062971e6d2d7f2198faa5294d0865b1df2e9ae3`).

Three setups ended before the reader. The first P0/J1 doubled the resource
root and the writer refused duplicate factory bindings. A fresh setup
using the normal resource lookup then passed. N10/J10 and P0/J100 each
held an `outcome-unknown` job after four attempts and the existing
120-second fixture limit. Each retained its exact prepared bytes and
the possible-effect flag. Neither had a read sample. A separate earlier
instrumented setup observed a first-disclosure `policy-changed` response,
then a signed passport start 276 ms ahead of the local clock during
reconciliation. That start refusal explains that reconciliation attempt.
The first refusal and the two fresh setup stops still need attribution.
The retained source trace distinguishes these boundaries from latency.

The private setup collections passed readback:

- `fed-crypto/p104-028-uniform-campaign-qrltpm1n/setup-refusal/manifest.sha256`,
  SHA-256 `a5c34c539bedfff22e3c0c677b1b7861b4886f8f81ec2bdb982462bc6a8f5c77`.
- `fed-crypto/p104-028-uniform-campaign-qrltpm1n/writer-unsettled/manifest.sha256`,
  SHA-256 `fdc7dfaf5a1871b81e1e3f4c9d4c855c2f9a820e3b732380afb4e6000147ad85`.
- `fed-crypto/p104-028-uniform-campaign-qrltpm1n/participant-writer-unsettled/manifest.sha256`,
  SHA-256 `a825d63e57dbdf762d477b4b06ae92e58a37c15900b24d4f0e3d1dfb9f3b6273`.
- `fed-crypto/p104-028-uniform-campaign-qrltpm1n/prior-writer-guard/manifest.sha256`,
  SHA-256 `c3ae1c4dcd0566f0e20154016e63bae5dd311963dd08e8959972e52f80cc9f44`.

The earlier latency failures remain in the record. P104-028 requires the
complete uniform matrix. P104-006 also requires resolving the writer
preparation failures before the fresh qualification. The next controlled
writer check observes provider state before shutdown and distinguishes first
disclosure from reconciliation at the exact authorization boundary.

### Uniform Agora matrix at seven cells (2026-12-04) {#p104-uniform-agora-seven-cells}

Four more cells used the same daemon, reader, helper and provider pins
as the preceding three cells. The N1/J10 and N10/J10 inspectors
authenticated ten distinct journal records with the installed Nym V2
grant in place. The P0/J100 inspector authenticated one hundred
records with the Participant grant. Every cell passed both local
latency limits and the independent I/O checks. Each returned eight
exact readbacks, refused the wrong passphrase and grant without output,
and shut down the provider and guest cleanly.

| Cell | Cold local time | Warm local times |
| --- | ---: | --- |
| N1/J1 | 43.383 ms | 17.780, 15.468, 17.302 ms |
| N1/J10 | 42.872 ms | 16.059, 17.283, 16.722 ms |
| P0/J100 | 42.058 ms | 15.278, 14.604, 14.584 ms |
| N10/J10 | 43.050 ms | 16.336, 15.920, 17.162 ms |

The seven cells have 56 exact readbacks and 28 independent I/O
observations. Every I/O operation used two output syncs, zero journal
commits and zero SQLite `xSync` calls. The private readback at
`fed-crypto/p104-028-uniform-campaign-qrltpm1n/readback-d1zetzaz/manifest.sha256`
has SHA-256 `4e995548ef29eac6f5ca286e5411215ec5ce9b8ed1d1bf5c2cfe61087f4bfab4`.
It pins all seven independently checked cell manifests. N1/J100,
N10/J100 and all three N100 depths remain.

Two separate writer probes used an acceptance-only overlay at the
catalog, passport and submit boundaries. The N10/J10 and P0/J100 probes
each completed on the first attempt. Before/after provider reads
confirmed exactly one writer recording in each run. Both traces
contained zero refusal markers. No recipient measurement used these
writer instances. The private 14-member manifests passed readback:

- `fed-crypto/p104-028-uniform-n10-j10-6qrefzsb/probe-evidence/manifest.sha256`,
  SHA-256 `21933caf83776385a681f34031084e2eb92bfa06cf791ac5ca4322047478b46c`.
- `fed-crypto/p104-028-uniform-p0-j100-bbwv6gzo/probe-evidence/manifest.sha256`,
  SHA-256 `b0b934394eb97d69af3d7d86b677277bc3d628f28a05f7e4536f1be22c675612`.

The ordinary retakes of N10/J10 and P0/J100 also completed, and their
measurements are included above. The earlier unresolved write
outcomes remain evidence of separate setup failures. Their cause
remains unconfirmed. P104-006 and full P104-028 qualification are open.

### Uniform Agora matrix readback (2026-12-04) {#p104-uniform-agora-matrix-readback}

The full matrix used the same optimized Rust 1.88 reader, inspector,
fixture daemon and provider pins as the previous seven cells.
The Nym profiles held the indicated number of ordinary entries and the
inspector authenticated the selected scope's journal depth. The reader
used the installed grant and returned exact recording bytes.

| Cell | Cold local time | Warm local times |
| --- | ---: | --- |
| N1/J100 | 42.228 ms | 17.943, 15.138, 19.476 ms |
| N10/J100 | 54.475 ms | 20.586, 20.393, 19.255 ms |
| N100/J1 | 52.090 ms | 20.840, 21.758, 22.328 ms |
| N100/J10 | 44.738 ms | 20.308, 22.040, 27.186 ms |
| N100/J100 | 47.452 ms | 21.017, 21.629, 20.682 ms |

The original aggregate collector independently verified all twelve
cells. N100/J10 returned exact bytes, but the third warm sample took
27.186 ms against the 25 ms limit. The other 47 timing samples and all
48 I/O observations passed.

The eleven passing cells took 40.179–54.475 ms cold and
14.584–22.328 ms warm against the 125 ms and 25 ms limits. The readback contains 96 exact reads and
48 separate I/O observations. Each I/O observation recorded two output
syncs, zero journal commits and zero SQLite `xSync` calls. Each cell
refused the wrong passphrase and grant without output. All providers
and guests shut down cleanly.

The private aggregate manifest at
`fed-crypto/p104-028-uniform-campaign-qrltpm1n/readback-3kphmwhd/manifest.sha256`
passed readback (SHA-256
`29414b82d22acb8ff0eebb8c94b6b3a05439104e2a8f5d23cc7bcdc127a0cae8`).

The first N100/J10 attempt stopped before measurement. After 120
seconds Messaging held an `outcome-unknown` job with four attempts,
retained exact prepared bytes and a possible-effect marker. The
provider session ended cleanly. The provider observed zero recording
rows before and after the attempt. The private ten-member manifest at
`fed-crypto/p104-028-uniform-campaign-qrltpm1n/n100-j10-writer-unsettled-3ubivtas/manifest.sha256`
passed readback (SHA-256
`ecd8d64b10ee3b70fc511362ff2f96810da6c41ce3f03ad71985da043994a1bd`).
The ordinary retake wrote the recording on a fresh profile and supplied
the measured N100/J10 cell. The cause of the earlier writer stops remains
unconfirmed. Fresh joined P104-006/P104-028 qualification and
production admission remain open.

### N100/J10 passport-start timing (2026-12-04) {#p104-n100-j10-passport-start}

A fresh N100/J10 profile completed ordinary Messaging preparation, PUT
and exact grant readback at the pinned provider. Four separate processes
then read the same recording and installed grant in paired order. The
ordinary Rust 1.88 reader ran first and last. The two middle runs used
its previously pinned timing overlay from the same product source. The
stopped-profile inspector authenticated the 100 Nym entries and the ten
records in the selected journal scope.

The overlay attributed 300.562 ms of the 352.261 ms first local read and
202.159 ms of the 245.870 ms first local read to the passport-start stage.
The remaining local time in those samples was 51.698 and 43.711 ms.
The provider sets `valid/from` from its own issuance clock. The local
preflight waits for that signed start and rechecks authorization after
waking. These observations measure the wait in the two calls. A clock
comparison at both endpoints would be needed to bound UTC skew.

The ordinary binary exceeded the warm limit once at 169.024 ms and the
cold limit once at 201.403 ms. Those two samples lack stage attribution.
The earlier 27.186 ms warm overrun also remains unattributed. The
full-matrix result and the earlier unknown writer outcome are retained.
All 20 reads returned exact bytes. Independent I/O confirmed two output
syncs per read, zero commits and zero SQLite `xSync` calls. Both
wrong-input controls produced no output. The provider and guest shut
down cleanly. The 29-member private evidence collection at
`fed-crypto/p104-028-uniform-n100-j10-j0g9yvxw/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`23d0a90639fe397d86c34a08e15b3695249fea4354f9a4f71360abd0d11938d0`). The qualification gate remains open.

### N100/J10 host and provider clock brackets (2026-12-04) {#p104-agora-n100-clock-brackets}

One fresh isolated VFKit provider and native reader reproduced N100/J10
with an ordinary writer and exact V2 grant. The prior Rust 1.88 reader and
its acceptance overlay share product source `69ebd28b7`. The provider is
pinned at `e84fcec74`. The local reader is unchanged between its pinned
revision and this checkpoint. The later hosted writer change was
exercised separately in the [writer probe](#p104-writer-passport-digest-readback).

Before and after each reader process, an authenticated control exchange
carried a guest UTC sample. The host bracketed that exchange with UTC and
monotonic samples. All ten brackets placed the guest ahead of the host,
with endpoints from 79.895 to 80.249 ms and widths from 0.245 to
0.319 ms. Each bracket bounds the offset during its own exchange.
The observed offset is consistent with occasional waits when a
whole-second signed start at the provider lies in the host's future.

Two warm calls exceeded 25 ms. The acceptance overlay attributed
27.137 ms of one 50.004 ms call to signed passport-start waiting.
The local interval outside that stage was 22.867 ms. The ordinary
reader's 28.491 ms overrun remains unattributed. All four cold calls
and the other ten warm calls met the limits. The provider stored
one recording. Twenty reads returned the exact bytes. Four separate
I/O observations recorded two output syncs each, zero role-journal
commits and zero SQLite `xSync` calls. The provider and guest stopped cleanly.

The private evidence store retains both verified manifests under
`fed-crypto/p104-028-clock-bound-20261204`.

- `clock-evidence/manifest.sha256` covers 30 members.
  SHA-256 `d927927949ed6fb76d746cffda5b3342327c962e8eb2097763137e0fd9c01e24`.
- `scoped-evidence/manifest.sha256` covers 29 members.
  SHA-256 `c29241432ef3b14c9ac76e53cd1c7f2af0675436f467d489e45fa80e2bd0fa05`.

This diagnostic preserves the two timing misses. P104-028 qualification
and the separate operational NTS gate remain open.

### One enrollment read for the current grantee (2026-12-04) {#p104-agora-single-enrollment}

The stopped-profile grantee reader now uses one authenticated
installation to select the grant generation and sign the read session.
The operator retains the exclusive profile lease. The signed passport
window, provider admission and local grant checks before disclosure
still apply. Rust 1.88 passed 42 recording and provider-device tests.

A fresh isolated N100/J10 profile used the previous ordinary writer,
provider and authenticated depth inspector with the baseline and
candidate readers. The order was baseline, candidate, candidate,
baseline, followed by separate candidate I/O measurement. The provider
stored exactly one recording. All 20 reads returned the exact bytes.
Both readers passed every latency sample in this run.

| Reader | Cold samples | Warm range | Warm median |
| --- | ---: | ---: | ---: |
| Baseline | 44.088, 41.121 ms | 17.410–20.909 ms | 19.302 ms |
| Candidate | 43.537, 39.083 ms | 17.716–21.171 ms | 19.263 ms |

The ten clock brackets put the guest 8.167–8.513 ms behind the host.
The six warm samples per reader do not establish a latency improvement.
Four candidate I/O observations each recorded two output syncs, zero
journal commits and zero SQLite `xSync` calls. The provider and guest
stopped cleanly.

The private store retains the build and component evidence at
`fed-crypto/p104-028-single-enrollment-20261204/manifest.sha256`
(SHA-256 `14744d22852ce079bd86e0d2964d192fde6d7efa0f06b89a7b52d165af49f019`). A separate formatting manifest
(SHA-256 `9e604236f60e1fa63d2400c58f9be8049b1326aa826e0be684146df91d2bbbca`) records the call reflow after the candidate build.

The paired run at `fed-crypto/p104-028-enrollment-pair-20261204`
retains the 27-member readback manifest (SHA-256
`3cc76e4bf68bfd8df68dd98a5f56c03cb8b28f1bbf7144de9b0662fcda79873c`) and the 31-member clock manifest
(SHA-256 `4a5517674ac4b90ef97ef2ecb6af1a24548d0dcdeef774ec305a1992e7bb68c5`).
Earlier timing misses and the full P104-028 qualification gate remain open.

### Exact-reader Agora matrix checkpoint (2026-12-04) {#p104-agora-exact-reader-matrix}

Eleven of twelve cells passed on the ordinary Rust 1.88 reader and daemon
from Node `438cb18aa`, with contracts at Orbidocs `79459210`. The optimized
build used workspace `opt-level=1`, dependency `opt-level=3` and disabled
incremental compilation. The Agora and Messaging binaries retained their
separate source pins, `e84fcec74` and `f7d1456df`. The peer audit verified
unchanged family sources and the exercised Agora server paths. A separate
acceptance-only inspector checked the authenticated Vault and journal depth.

Each completed cell stored one ordinary recording and returned eight exact
reads. The eleven cells produced 88 exact reads and 44 separate I/O samples.
Each I/O sample recorded two output syncs, zero journal commits and zero
SQLite `xSync` calls. The largest cold and warm times were 47.590 ms and
21.769 ms against 125 ms and 25 ms respectively. All eleven providers shut
down cleanly. The independent readback verified 291 evidence members.

P0/J100 stopped after durable recording preparation, before any
acknowledged publication or read timing. After four attempts Messaging
retained the exact prepared bytes and the possible-effect marker. Provider inventory contained
zero recording rows before and after the attempts. The captured channel
session recorded zero timeouts and late results. The first submission's
response remains unattributed. The original profile and its evidence were
preserved for diagnosis.

The private acceptance archive retains these manifests.

- `fed-crypto/p104-028-matrix-438cb18-20261204/readback-1qpafgbx/manifest.sha256`
  with SHA-256 `aec5291dfda45128f3489eb2e21cb89aa4339dc4cdd86f38b3a086d5e9b58062`.
- `fed-crypto/p104-028-438-p0-j100-obj1lila/incomplete-evidence/manifest.sha256`
  with SHA-256 `ba4f059193498eba3d6c1155da5c9837f4523504b57f99eb32cbbe7e73ef644a`.
- `fed-crypto/p104-028-438-p0-j100-obj1lila/channel-counter-readback/manifest.sha256`
  with SHA-256 `43d0fcbd3290cb5e14db4b8be74f93f68e0344f395aca60c2c26efff1f368cba`.
- `fed-crypto/p104-028-matrix-438cb18-20261204/peer-baselines.sha256`
  with SHA-256 `902fbc3c4ae523258ab04aacd5f4b1eea0de8c7a6c13c1ab2a5f493d3bc7ca95`.

The earlier warm overrun remains recorded. Joined P104-006 and P104-028
qualification and the operational NTS gate remain open.

### P0/J100 writer retakes (2026-12-04) {#p104-p0-j100-writer-retakes}

Two P0/J100 profiles with the earlier pinned Messaging binary each ended
with four `outcome-unknown` attempts, retained prepared bytes and zero
provider recording rows. Both stopped before timing. A separately built
writer probe returned `stored` on its first submission in 395.691 ms
and stored one recording. The probe did not reproduce the first failure.

The freshly compiled ordinary Messaging binary from Node `438cb18aa`
also stored exactly one recording on a separate clean profile. The Rust
1.88 build used the same optimization settings as the probe. Its compiler
receipt records a fresh compilation, a distinct binary digest and absence
of the probe marker. An earlier shared-target cache hit had returned the
probe binary and ended at provider preflight, before starting a writer.

The ordinary retake returned eight exact reads. The cold read was 44.086 ms.
Warm reads were 16.345, 16.937 and 25.724 ms against a 25 ms limit. The four
I/O samples each used two output syncs, zero journal commits and zero
SQLite `xSync` calls. Both guest and provider shut down cleanly. The
first-disclosure failure on the earlier binary remains unattributed.
The ordinary retake changed the Messaging binary pin. The earlier uniform
matrix retains eleven measured cells, and the separate P0/J100 retake
exceeded the warm limit. Joined qualification and operational NTS remain
open.

The private acceptance archive retains these verified manifests.

- `fed-crypto/p104-028-438-p0-j100-mssxlshs/incomplete-evidence/manifest.sha256`
  with SHA-256 `7225fcd015637613803837d1b6546b7d3ad97cfd5f398734bfb83c1b3796abcf`.
- `fed-crypto/p104-028-matrix-438cb18-20261204/submit-diagnostic/scoped-evidence/manifest.sha256`
  with SHA-256 `b414fd0c710273ba3042092969261a87dd2547c56a80d8d48779a5fb1486400a`.
- `fed-crypto/p104-028-matrix-438cb18-20261204/current-ordinary-writer-fresh/manifest.sha256`
  with SHA-256 `046474cd8aa4bb2d47199a01ae0567ae064e4393b9d393a8d26a0af3c11e016e`.
- `fed-crypto/p104-028-matrix-438cb18-20261204/current-ordinary-writer-fresh/scoped-evidence/manifest.sha256`
  with SHA-256 `303c0f1447a6a88ed39359f7d897b70d24d8e500dbec98b962088de5b18340e1`.
- `fed-crypto/p104-028-438-p0-j100-ae9i8ynj/scoped-evidence/manifest.sha256`
  with SHA-256 `695166712f6e72f4e7233f8bd5cd3f308c0ada2b4b6f2b1ffe49d1e65b557bbf`.

### P0/J100 paired receive attribution (2026-12-04) {#p104-p0-j100-paired-attribution}

The current ordinary writer stored one recording on a fresh isolated
P0/J100 profile. The ordinary Rust 1.88 reader and a same-source timing
overlay used the same authenticated grant in ordinary, overlay, overlay,
ordinary order. All 20 reads returned the exact bytes. Sixteen timing
samples met their limits, with ordinary maxima of 43.865 ms cold and
24.408 ms warm. Four independent I/O samples each recorded two output
syncs, zero journal commits and zero SQLite `xSync` calls. The provider
and guest shut down cleanly.

Ten authenticated clock brackets placed the guest 158.517–158.952 ms
behind the host. The instrumented signed-start stage took at most
0.092 ms. The two output syncs accounted for 7.945–9.976 ms on the
instrumented warm reads, within the complete output publication stage.
The earlier 25.724 ms warm overrun did not recur. Its cost distribution
remains unknown. This paired diagnostic leaves both the warm budget
qualification and the operational NTS gate open.

The private acceptance archive retains the 40-member readback at
`fed-crypto/p104-028-p0-j100-current-stages-20261204/scoped-evidence/manifest.sha256`
(SHA-256 `24c99f9e23ef86ad4c87bc5b4a073428b5079af46222e024bc0db88934d865c0`) and the separate overlay build manifest
(SHA-256 `f85ffd24accf2005407b0f4fd09484913111161ca86964cc9673cf07e1f6ce4b`). The operator rechecked the evidence after
releasing the closed guest scratch disk.

### Uniform matrix with the current ordinary writer (2026-12-04) {#p104-agora-current-writer-matrix}

Eleven of twelve cells reached measurement on the ordinary Rust 1.88
writer, daemon and reader built from Node `438cb18aa`. The Agora provider
retained pin `e84fcec74`, with its exercised paths verified against the
reader revision. Every measured cell stored one ordinary recording and
returned eight exact reads. The independent readback verified 291 members,
88 exact reads and 44 separate I/O samples. Every I/O sample recorded two
output syncs, zero journal commits and zero SQLite `xSync` calls. All
measured providers and guests shut down cleanly.

Eight cells met both limits. All eleven cold reads met 125 ms and peaked
at 67.023 ms. Seven warm reads exceeded 25 ms, all in Nym cells with
100 journal records. P0/J100 met both limits. The clock brackets and
measurements establish this pattern for this run. They leave its cause
unresolved.

| Cell | Warm reads (ms) |
| --- | ---: |
| N1/J100 | 26.703, 32.077, 30.650 |
| N10/J100 | 35.020, 22.278, 24.331 |
| N100/J100 | 42.525, 58.463, 42.163 |

N10/J10 stopped after durable preparation, with four `outcome-unknown`
attempts, exact retained bytes, the possible-effect marker and zero
provider recording rows. Timings for this cell are missing. The captured
channel shutdown recorded zero timeouts and late results. The cause of
the first submission remains unresolved. Subsequent independent cells
resumed after two pre-admission stops at N10/J100. The first exhausted the
provider's preflight free-space requirement. The second timed out in one
`lsof` ownership observation. The harness retry treats an observation
timeout as pending within the existing readiness window; a positive result
still requires verified listener ownership. The original failed writer
fixture remains available for diagnosis.

The private acceptance archive retains these verified manifests.

- `fed-crypto/p104-028-current-writer-matrix-20261204/readback-q2jluxzg/manifest.sha256`
  with SHA-256 `84273ac82178178a1682d206711fc7d8bd00b3e74cdd6c20579423d333afd66b`.
- `fed-crypto/p104-028-438-n10-j10-qeuus0lw/incomplete-evidence/manifest.sha256`
  with SHA-256 `ccf20b1cf9151985a7d7a7a53a1c878a4b31a1ea001e7cfd053195d14463c10c`.
- `fed-crypto/p104-028-438-n10-j10-qeuus0lw/channel-counter-readback/manifest.sha256`
  with SHA-256 `110f8c3079d02c4bd28aa0e3aa793ddd27bae99e38104ebe2959ca64f2a6246a`.
- `fed-crypto/p104-028-438-n10-j100-ud6m7ls6/preflight-readback/manifest.sha256`
  with SHA-256 `1136a0c4125f04f2284045aee524fe859a7063c1ee4542cf501a7b5749901cb2`.
- `fed-crypto/p104-028-438-n10-j100-axkll79o/pre-admission-evidence/manifest.sha256`
  with SHA-256 `94cf06384313a6314ef5d1a3ebe10882c7a9935014e991617162568c82658167`.

P104-028, joined qualification and the operational NTS gate remain open.

### N1/J100 paired output publication timing (2026-12-04) {#p104-n1-j100-output-timing}

A fresh N1/J100 profile stored one recording through ordinary Messaging
and returned 20 exact reads. The ordinary reader and the previously pinned
same-source timing overlay used the same authenticated grant in paired
order. The ordinary timing samples met both limits. One instrumented warm
read took 25.993 ms, including 18.622 ms in durable output publication.
The two output syncs took 18.080 ms in that call, of which 10.579 ms was
parent-directory sync. Signed passport-start checking took 0.055 ms.
The provider guest lagged the host by approximately 158 ms in the clock
brackets. The other seven instrumented reads and all four independent
I/O samples passed. Each I/O sample recorded two output syncs, zero
journal commits and zero SQLite `xSync` calls. Shutdown was clean.

This records a concrete output I/O contribution in one diagnostic. Stage
attribution for the seven earlier ordinary matrix breaches remains open.
The private acceptance archive retains the verified
`fed-crypto/p104-028-n1-j100-current-stages-20261204/scoped-evidence/manifest.sha256`
with SHA-256 `881028dde865130f27086f5db757fdeeeed47f0f0f8c72c216c1d030d71af79a`. Readback passed again after the closed guest
scratch disk was released. The file and directory durability requirements,
latency budget and open operational NTS gate still apply.

### ORB durable publication control (2026-12-10) {#p104-orb-publication-control}

An isolated Rust 1.88.0 probe performed 32 file publications of 1,143
synthetic bytes on the migrated external APFS volume. Each publication
used a file sync before installing the name without overwrite, followed
by a parent-directory sync. All 32 byte checks passed. Median publication
time was 2.447 ms and the maximum was 7.742 ms. The two sync stages had
medians of 1.027 ms and 1.036 ms respectively. The private control at
`fed-crypto/p104-028-orb-sync-control-XgTW9Jgm/manifest.sha256` has SHA-256
`30e83d0e0c4d826274336d72c260f6c01d5e9dbf84750f17e5c093728a3fb6df`.

The control exercised local publication with no grant, provider operation
or key resolution. It gives a storage reference for this host and volume.
The ordinary receiver matrix still requires comparable FileVault-backed
profiles and the signature, time, network and output checks of P104-028.

### N100/J100 after volume migration (2026-12-10) {#p104-n100-j100-orb-retake}

A fresh FileVault-backed N100/J100 profile stored one recording with the
ordinary Messaging writer and returned an exact ordinary readback. An
independent inspector authenticated the 100 Nym entries and 100 journal
records. The timed reader stopped during startup because it lacked the
pinned middleware descriptors. It produced zero timing samples. The
provider and guest shut down cleanly. The verified refusal and writer
readback summary are retained under
`fed-crypto/p104-028-n100-j100-paired-20261210-v7teivns/writer-completed-reader-start-refused/manifest.sha256`
with SHA-256 `06995804a6ec0ac89b1d1807731982d7cdc8fbfeab62636d875ecb39c1ee5248`.

The next ordinary writer durably staged one entry and ended with four
`outcome-unknown` attempts and its possible-effect flag set. Independent
readback checked the staged entry digest. The provider reported zero
recordings at both observations. Channel shutdown reported zero timeouts
and late replies. This run produced no reader samples and leaves the
first submission unclassified. The private readback at
`fed-crypto/p104-028-n100-j100-paired-20261210-r3dzx89i/writer-unsettled-readback/manifest.sha256`
has SHA-256 `a7aa9b6d698006286fb06f072732e8f565248468882923d7b453d64b297e30a1`.
The verified profile and guest shutdown preceded deletion of that trial's
FileVault scratch.

The archived writer probe stopped before admission. Its resource check
found six changed schemas in the current checkout, and the archived
binary contained a development resource root on the former volume. The
provider held no admissions. The refused run is recorded at
`fed-crypto/p104-028-n100-j100-attribution-20261210-y5fcdcf0/before-admission-readback/manifest.sha256`
with SHA-256 `176f6a396d2d196a98cd1b2e16339a043c44003534248f08730d25a19bcdd92b`.

The fresh diagnostic build uses Node `77322f9b4`: Rust 1.88.0 for the
native writer, daemon and reader, and Rust 1.94.1 for the Linux arm64
provider. Both use the locked `release` profile with incremental builds
disabled. The earlier ordinary matrix used a different optimisation
profile. The Linux executable's ELF dependency comparison matched the
loader, shared libraries and symbol versions of the previously booted
provider. The build references and comparison are in
`fed-crypto/p104-028-provider-build-20261210.mfJeZcS7/pins.sha256`
with SHA-256 `2a8eed05babaa7d06a4db018f900422a378bd2c95206349403018f75b772fd70`.

In the first current-build launch, the guest refused the older ELF pin
before accepting an admission. The next launch reached four admitted
operations and stopped before the writer because the observer expected
SQLite schema 10 and the current store uses 11. Both refusals were
recorded before a timed read. The guest-pin manifest is
`fed-crypto/p104-028-77322f9-n100-j100-ydw6fmgu/guest-refusal-readback/manifest.sha256`
with SHA-256 `4166762c9779627723944549d957752dbf802ab1b468c7b1d475a4b71ac6f0d2`.
The observer refusal and clean shutdown are in
`fed-crypto/p104-028-77322f9-n100-j100-j_smkiwc/schema-refusal-readback/manifest.sha256`
with SHA-256 `562836b3047db504fcb858931925469f91831cb419a3c2e6cc9e823493a776ff`.

A fresh run used the same pin for the host and guest and the exact
schema 11 readback. The ordinary writer stored one 1,143-byte recording.
One ordinary grantee read and four reads in each of the separate timing
and I/O processes matched the original bytes. An independent inspector
authenticated 100 Nyms and 100 journal records. Cold local time was
58.954 ms. The three warm calls took 25.491, 23.633 and 27.500 ms against
25 ms. The two overruns have no stage attribution.

The LLDB transcript recorded two marked output syncs per read, both
`F_FULLFSYNC`, with zero journal commits, SQLite syncs or other sync
calls. The archived runner rejected those rows because it required two
`fsync` calls. Independent readback checked the raw counters against
the repository probe's file and directory markers and compared all
four I/O output files with the original. The retained manifest includes
both checker outcomes, the provider counts and the clean shutdown.
It is at `fed-crypto/p104-028-77322f9-n100-j100-jzqw0ai5/release-diagnostic-readback/manifest.sha256`
with SHA-256 `3659a004cbaabb35fa272b21ab7e8ba6091b0cc27687ab17d4a8c9c74516f492`.
This release diagnostic exceeded the warm limit. The earlier comparable
matrix and the joined qualification decision are unchanged.

A paired retake on the same release profile ran two ordinary timing
processes around two instrumented ones. The provider stored one
recording, and the ordinary read plus all sixteen timing reads
matched the original bytes. All four cold reads met 125 ms. Five of six
ordinary warm reads and all six instrumented warm reads exceeded 25 ms.

The guest clock led the host by 363.81–364.72 ms across the authenticated
clock brackets. In a 376.363 ms warm sample, the wait for the signed
`valid/from` took 340.160 ms. An ordinary warm read took 404.285 ms
without stage attribution. The other five instrumented warm reads
waited 0.079–0.190 ms for the passport and used 7.440–10.489 ms for
output sync. Four of those reads would fit 25 ms after subtracting their
observed sync time. The 49.357 ms read still took 41.058 ms after that
subtraction, including 17.743 ms in local session setup and 11.988 ms
in local fetch work. The budget includes both output syncs.

The independent paired I/O process timed out in LLDB before returning
any output. The orphaned reader was sampled in `open` and stopped.
Agora and the guest shut down cleanly. The paired scope and transcripts
are indexed by
`fed-crypto/p104-028-77322f9-n100-j100-2nyt_hr7/paired-diagnostic-readback/manifest.sha256`
with SHA-256 `67612ed480ab6619a8c3aab1d4221e83985c6d9749e85acbf0b24c305858153d`.
An independent launch control also timed out under LLDB with
`/dev/null` on stdin. The same local test executable returned exact
bytes when run directly. The control is recorded at
`fed-crypto/p104-028-current-stage-build-20261210.K04aIuQt/fifo-probe/control.sha256`
with SHA-256 `a6eb96615e4a0f02b6e43c1482484d6214218fd285ca7c980141e2665907d42c`. The host and guest clock observations cover this
run. The separate operational NTS requirement remains open.

The repaired observer starts libtest directly and attaches after its
startup marker. The reader receives its credential on a private stdin
pipe only after LLDB arms the breakpoints. A local control measured four
pairs of file and directory syncs. A missing breakpoint gave a refusal
with zero output and no surviving reader. The exact observer source and
controls are indexed by
`fed-crypto/p104-028-observer-controls-20261210.gxl8XPPy/verified-observer.sha256`
with SHA-256 `bd245d1d2cf9b4d0cd0902dc0459a91373bd59e75eee0870d12a0cf2af115f56`.

The first attached-observer retake stopped at a local API refusal before
any recording job or I/O sample. The verified refusal is indexed by
`fed-crypto/p104-028-77322f9-n100-j100-utt2cet1/before-observer-refusal/manifest.sha256`
with SHA-256 `e9d6c5ed0950b3cf0be9c598410541bbbbd8b323780838adcad88b5a4308d9b7`.
The fresh retake stored one recording and produced one exact ordinary
read and four exact independently observed I/O reads. Each had two
`F_FULLFSYNC` calls, zero journal commits and zero SQLite `xSync` calls.
Both provider and guest shut down cleanly. The readback is indexed by
`fed-crypto/p104-028-77322f9-n100-j100-icaqfcvi/attached-io-readback/manifest.sha256`
with SHA-256 `b9660720b1e49130cf06e7fecf14a074e97ede780129619fab37b30eb42202e5`.
This retake measured I/O. The paired warm timing overruns remain open.

#### Same-reader transport stage diagnostic (2026-12-10) {#p104-n100-j100-transport-work}

The Rust 1.88 release reader with the opt-in transport probe ran four
processes in control–probe–probe–control order against the same admitted
N100/J100 fixture. The provider stored one recording. The initial
ordinary read, all sixteen timing reads and all four independent I/O
reads matched the original bytes. Each I/O read made two Darwin
`F_FULLFSYNC` calls, zero journal commits and zero SQLite `xSync` calls.
The provider and guest shut down cleanly.

The two control cold reads passed 125 ms. Four of their six warm reads
exceeded 25 ms. One of the two probed cold reads and all six probed warm
reads exceeded their limits. Each probed read counted three TLS
establishments, two operation proofs, one passport response and two
operation responses. Across the six warm probe reads, those four stages
accounted for 3.063–4.264 ms of local wall time after subtracting socket
calls. TLS took 0.663–0.697 ms, operation proofs 1.439–2.653 ms, passport
response verification 0.872–0.906 ms and operation response decoding
0.038–0.059 ms. The same TLS stage took 20.102–20.659 ms in the two cold
probe reads.

The six probed warm reads spent 33.834–50.503 ms outside the four
measured stages and socket calls. That interval can include signed
passport-start waiting, local authorization, decryption, scheduling and
durable output. This probe records their combined remainder. The guest
clock led the host by 210.851–211.275 ms across ten valid brackets.
The diagnostic leaves the integrated latency budget and the operational
NTS gate open.

The checked 26-member collection, including the exact reader source
patch, samples, I/O controls and clock brackets, is indexed by
`fed-crypto/p104-028-77322f9-n100-j100-9my9487r/transport-work-readback/manifest.sha256`
with SHA-256 `605ca15dae0e5989c436c9741eea9be21295db6cbc10d887f66e7ac411f37b62`.

#### Combined receiver timing diagnostic (2026-12-10) {#p104-n100-j100-combined-timing}

A fresh N100/J100 fixture used the same pinned ordinary writer and
provider. The optimized Rust 1.88 reader used an acceptance overlay
on Node `a84e403a2` to collect the local and transport spans together
on the same samples. The opt-in flag was switched off for the two
control processes and the independent I/O process. Agora stored one
recording, 21 reads returned the exact original bytes, and provider
and guest both shut down cleanly. The four I/O samples each used two
`F_FULLFSYNC` calls, zero journal commits and zero SQLite `xSync` calls.

All sixteen timing reads met the local limits on this fixture. The two
control cold reads took 42.043 and 47.602 ms. The six warm control
reads took 20.040–23.140 ms, and the six warm probe reads took
18.644–22.192 ms. In the warm probes, instrumented thread CPU took
10.701–13.326 ms. The two output syncs took 7.627–11.695 ms combined.
The signed-start stage, including its initial authority check, took
0.063–0.086 ms. Opening the installed grantee key took 2.425–2.558 ms.
Time outside the eight top-level spans took 0.519–0.581 ms. The
subspans for the grant, vault and lease rechecks can overlap those
top-level spans.

Ten valid clock brackets placed the guest 73.283–73.669 ms behind
the host. The earlier volume-migration probes observed a guest ahead
of the host and warm overruns. This pass gives a same-sample breakdown
under a different clock relation. It leaves the earlier misses, the
full integrated matrix and the operational NTS gate open.

The checked 33-member collection contains the exact overlay, source
revision, compiler identity and readback. Its index is
`fed-crypto/p104-028-77322f9-n100-j100-yfiy5yki/combined-timing-readback/manifest.sha256`
with SHA-256 `3187736e88cbc0e964640c41cbced1e5174f3f0225abcfbfece33bc24ff859f1`.

#### Fresh matrix preflight (2026-12-10) {#p104-fresh-matrix-preflight}

The staged campaign verifies the ordinary reader, provider, writer and
attached I/O observer before boot. It uses one pinned build set across
the twelve cells. Participant cells export the accepted grant and use
the Participant inspector to verify the signed journal in the stopped
profile. Nym cells use the Nym inspector. The two paths use the
credentials required by their own inspector. The duration and I/O
limits are unchanged.

Five synthetic checks passed. They cover both inspector paths,
refusal of a substituted grant or an active Participant basis, and
rejection of duplicate cells, mixed reader pins, missing refusal
observations and false budget verdicts. The staged Participant cell
passed the launch-manifest check. The preflight started no profile or
guest and produced no new timing or I/O samples.

The 12-member preflight collection is indexed by
`fed-crypto/p104-028-fresh-matrix-20261210.lQnVXZ7I/preflight-readback/manifest.sha256`
with SHA-256 `03fc9517a75bcfaee2e29fcf50c874309fd567e4c9a8af6006fed15f66fea1fe`.

### Signed scope host readback (2026-12-10) {#p104-signed-scope-readback}

The process and library sources, results and executable digests are
indexed by
`fed-crypto/p104-004-signed-scope-20261210.2330gw3a/readback/manifest.sha256`
with SHA-256 `3e02869bfd5c79c0d915071962c7bc551977e651626b15736ebab83469158005`.
The process verdict for the changed intent relies on the subsequent
signed state observation and acceptance of the original intent.

### N10/J10 first submission diagnostic (2026-12-04) {#p104-n10-j10-first-submission}

A fresh N10/J10 profile used the pinned same-source writer probe. Its
first submission returned `stored` in 390.734 ms and the provider recorded
one write. The ordinary reader returned eight exact reads and passed all
four independent I/O samples. The first warm read took 53.135 ms, above
25 ms. Two authenticated brackets placed the guest 305.925–306.317 ms
ahead of the host. This reader run gathered no per-stage attribution.
The provider and guest stopped cleanly.

The earlier ordinary N10/J10 first response remains unknown. The probe
used a separate fresh trial and its result stays outside the ordinary
matrix. A prior attempt with a noncanonical executable path stopped in
fixture input validation before admission. The corrected trial used the
same pinned probe bytes through their canonical path.

The private acceptance archive retains these verified manifests.

- `fed-crypto/p104-028-n10-j10-submit-attribution-20261204/scoped-evidence/manifest.sha256`
  with SHA-256 `419b0095e9c1d0970056ed33f53754d35f88ff39910f1aef0f726147ee0d9abc`.
- `fed-crypto/p104-028-438-n10-j10-wdm6d9y9/scoped-evidence/manifest.sha256`
  with SHA-256 `38ed2c564746873055135b730b6eefb84d964148d09f593462a6083f3563d9cd`.
- `fed-crypto/p104-028-n10-j10-submit-attribution-20261204/noncanonical-path-evidence/manifest.sha256`
  with SHA-256 `1e9d5393750ff1dba0181a3b28c12a003a207fc26bfb5b4822f68fc7643a5378`.

### Retained recording passport preflight (2026-12-04) {#p104-retained-recording-passport-preflight}

The hosted first-disclosure and reconciliation routes now use the same
one-second bound on waiting for the verified passport's signed start as
the operator reader. They sample local caller and profile authority after
any wait. A first PUT still evaluates the current writer catalog and
recipient binding at the signing boundary. Reconciliation only issues a
GET of the prepared version and settles on identical bytes. Provider
transaction checks and the half-open passport interval still apply.

Rust 1.88 passed 39 recording tests, including the shared passport-start
traces and hosted attempt-class tests. Lean 4.19 checked all 12 start
traces and the recording disclosure model. The private component and
build manifest at `fed-crypto/p104-006-retained-passport.fpZQsDr8/manifest.sha256`
passed readback (SHA-256
`fce031a615467b823cfc540b3b01f12884955506a6ae1c82de71c61bc600b435`).

On fresh isolated profiles the rebuilt ordinary writer and pinned Agora
produced one recording row. An independent grantee retrieved and opened
all 1,143 original bytes, and the provider and guest stopped cleanly.
The private runtime manifest at
`fed-crypto/p104-028-uniform-p0-j1-e25jxmw9/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`a5bbb1728834d553e005ebd1c95498fae0637d94f768e6dcd60ef83181e32570`). This replay exercised
normal disclosure and readback. The run did not force a future passport
start or an ambiguous PUT. The first refusal in the earlier unknown
writer attempts is still unattributed. Integrated P104-006 qualification
and the separate P104-028 latency gate remain open.

### Writer passport digest across `valid/from` (2026-12-04) {#p104-writer-passport-digest-readback}

In a fresh isolated fixture, the Rust 1.88 writer probe used a controlled
first local sample 200.000 ms before the verified passport's signed
`valid/from`. After the preflight wait, the regular UTC and caller
authorization recheck sampled 690.756 ms after that boundary. Both
observations recorded the same full-passport SHA-256
`829515cd426733df86ffd4c87a8e72a9ff774a3318f2b082e53de7763f770e2a`.

The normal Agora provider recorded a change from zero to one recording
row. The independent grantee opened all 1,143 original bytes, verified by
size and digest. Messaging recorded 0 failed job attempts. The guest
and provider shut down cleanly. The clocks used by the provider and by the
client after the wait were ordinary fixture clocks. The controlled first
sample and trace were confined to the diagnostic build.

The private evidence manifest at
`fed-crypto/p104-028-uniform-p0-j1-7i4kq1sv/scripted-proof/manifest.sha256`
passed readback (SHA-256
`45a838536aaf352f693263b7b740357732d695abc3692f8992786cded8549046`).
An earlier scripted run reached the same write and exact readback with
time samples alone. Its manifest SHA-256 is `92b3dd391e61062690f63e12bb70c1f53a1f81cca7e157087b8a0745afdbaaad`.

The 600 ms guest adjustment yielded an already-current passport before
the successful write. The 1,050 ms adjustment was followed by four
retryable preparation attempts, zero prepared rows, zero writer
preflight samples and zero recording rows. The guests shut down
cleanly and their private manifests passed readback.

- `fed-crypto/p104-028-uniform-p0-j1-lz9ziyxl/clock-proof/manifest.sha256`
  with SHA-256 `0a5d30d1a6e7dd72e8a6bcb7d8779cbf8be5226d7976b75304618451d745a22b`.
- `fed-crypto/p104-028-uniform-p0-j1-1htr7ovf/clock-proof/manifest.sha256`
  with SHA-256 `2e25f06040401290b743ecef012d492d7e144f7be2333390839e7685e2df7d29`.

This diagnostic exercises normal first disclosure with a controlled
time sample and exact readback. The integrated P104-006 qualification
and operational NTS gate remain open.

### Private Vault concurrent write and delete (2026-12-04) {#p104-native-vault-write-serialization}

The pinned native Rust 1.88 Agora process admitted two separate
channel-bound requests for each race. Identical concurrent PUTs returned
one logical acceptance and charged the version once. Competing wrap
versions yielded one accepted set of exact bytes and one
`Conflict`. In the simultaneous PUT/delete case the delete won. The two
ordered controls proved both legal outcomes. An earlier PUT retained
visible v2 and the stale delete gave `Conflict`. An earlier delete
hid v1, and both PUT and old exact PUT replay gave `Conflict`.
The restored tombstone rejected GET and the version list was empty.
Independent SQLite and ordinary private TLS matched exact bytes and
unchanged charges before and after restart.

This fixture exercises the provider with schema-valid synthetic wrap
payloads. The native writer and receiver campaign retains its own gates.
The private 6-member manifest at
`fed-crypto/p104-m2-vault-serialization-20261204/run-attempt-20261204T002043Z/scoped-evidence/manifest.sha256`
passed readback (SHA-256
`85e4f48cb31e8146e511b5c16c3f853bb5c17cada9c905157eff9dad80242460`).
It links the verified 18-member source and binary manifest.

### Hosted private succession and Agora readback (2026-12-02) {#p104-private-hosted-readback}

A diagnostic pass and a fresh isolated pass used Node `f9a87d287` and
Orbidocs `6e9d5a11`. Each ran the ordinary daemon, Messaging worker and
independent Agora provider. Fresh B had the recovery phrase and an
independently furnished provider pin. It reviewed the private nym and
routing predecessors. The provider accepted the repair at version three
and B installed the repaired Vault. The stopped operator CLI activated
both exact successors at key index two under delegation generation
three. An unreviewed scope was refused. The running daemon published
version four.
The stopped renewal refused an inexact head, then moved the same device
pair to generation four. After Agora restarted, the exact renewal replay
preserved the sealed local registry bytes. The daemon resumed the
version-four receipt and published version five.

B and the independent replacement grantee recovered the byte-identical
historic recording. Their earlier devices were denied while their
original credentials were still in-window. The replacement grantee
discovered the recording without a copy of the original profile or
handoff pointer.

The private acceptance workspace retains
`fed-crypto/p104-private-hosted-readback/scoped-evidence/manifest.sha256`
with SHA-256 `e129c694a590260deff3b3dc9584ef4991b655c59023ee231e354c2c87ed8127` and 15 verified members. The deployed binary
digests, input pins and refusal outcomes are retained. The daemon used
the low-memory Linux dev build with Rust 1.94.1. The registry digest
observations cover the durable custody artifact. The hosted scope leaves
private live KEM use, the full theft scenario, production admission and
the optimized family budget to their respective gates.

### Combined protected-theft readback (2026-12-02) {#p104-combined-protected-theft}

A diagnostic pass and a fresh isolated pass on Node runtime
`f9a87d287` drove one sequence through the ordinary daemon, Messaging
worker and independent Agora process. A recorded one signed message,
hid the provider entry through the operator route, and filled the
ordinary quota of six snapshot versions. The next publication left the
provider version count unchanged.

Fresh B cut both delegates before reviewing the base. Old A had no
successful delete retry or historical read after provider restart,
during the original validity window. B selected exact version two
below authenticated head six. The owner repair consumed the separate
reserve to commit version seven, and its exact retry added no version.
B restored the recording with the owner-signed retention act. After
provider restart it reopened all 1,140 original bytes through the
recovered catalog in mode 0600.

The synthetic operator observations were supplied separately from A.
Missing protection withheld the participant successor and writer floor.
Changing the reason invalidated the approval. Installation alone left
activation withheld. After independent device enrollment at generation
three, the ordinary stopped CLI activated only the confirmed
`participant/dh` successor at index two. Both profiles had protected
operational custody and no persisted mnemonic.

The private acceptance workspace retains
`fed-crypto/p104-theft-combined-readback/scoped-evidence/manifest.sha256`
with SHA-256 `17f797227e28298670c6ebf0dfda6f721a5952284172fda88cda541183526795` and ten verified members.
This pass covers version-count exhaustion and exact replay through
ordinary entrances.

The separate fresh byte-limit pass stored five of twelve admitted
ordinary versions. The provider held 244,790 bytes of snapshot
ciphertext under the 262,144-byte budget. A's next staged capsule was
49,366 bytes, within the per-snapshot limit. The sum exceeded the
ordinary budget, the rejected attempt recorded no receipt, and the head
stayed at version five. Clean B cut both delegates and committed
version six from base two using the separate reserve. Exact replay
added no version. The owner restored the tombstone, reopened all 1,140
recording bytes after provider restart and activated index two after
enrollment.

The private acceptance workspace retains
`fed-crypto/p104-theft-byte-quota-readback/scoped-evidence/manifest.sha256`
with SHA-256 `72ebc88e80a6b328d57942d3dc233f076bfc705e3a1994f8517432bc9bbe5bcc` and ten verified members.
[Unreadable heads and already-issued passports](#p104-unreadable-head-and-issued-passport)
have separate test inputs. Platform protection evidence remains open.
The functional Linux build provides no optimized timing verdict.

### Unreadable provider head and issued passport (2026-12-02) {#p104-unreadable-head-and-issued-passport}

In an isolated federation on Node runtime `f9a87d287`, the ordinary
Agora process accepted a readable Vault capsule followed by a capsule
wrapped to a different recipient. A synthetic admitted writer provided
both capsules. Clean B cut the old pair. Its stopped review without an
incident cutoff reported the unreadable head and selected the earlier
exact capsule without changing the head. The theft review selected the
same base and reported the gap. B committed exactly one repair against
the attested head, replayed it and installed the Vault. The ordinary
daemon reported its exact installed identity and version.

An already-issued passport authorized PUT, LIST and GET before the
cut. After restart the same passport was still in-window. PUT, LIST,
GET and DELETE had no positive result. The provider head, entry count
and tombstone count were unchanged. B enrolled a new device pair at
generation three. The participant activation remained withheld with
`activation-candidate-missing`.

The private acceptance workspace retains
`fed-crypto/p104-theft-unreadable-readback/scoped-evidence/manifest.sha256`
with SHA-256 `9fd8cd73c64ee14d343ec50a7ab12c26d3a234877061a8c88ff8818b799b0542` and fourteen verified members. This run uses
the storage vector and a fixture writer for its controlled inputs.
The [ordinary Messaging and quota runs](#p104-combined-protected-theft)
cover the recording, reserve and tombstone transitions. A
[quota-limited run with later Vault restrictions](#p104-later-vault-restrictions-readback)
exercises the retention of those restrictions. The full joined
qualification and platform evidence remain open.

### Later Vault restrictions in a quota-limited repair (2026-12-02) {#p104-later-vault-restrictions-readback}

An isolated diagnostic and fresh pass on Node runtime `f9a87d287`
used a synthetic admitted writer and the ordinary Agora process. The
line held six ordinary versions and refused a seventh. Version two
was readable and carried two `Retired` states, omitted a subject from
version one and added a different active subject. Versions three
through six were opaque to the owner.

After the cut and restart, the same in-window passport produced no
positive PUT, LIST, GET or DELETE. The line head, entry count and
tombstone count were unchanged. B found version two in a read-only
review with no cutoff. The theft review selected version one using
the incident cutoff, reported four unreadable versions and listed
both observed retirements, the omitted subject and the later active
subject pending approval.

B committed the reserve repair as version seven against exact head
six. An exact replay added no version. The ordinary daemon read the
installed Vault and exported it through its normal X-Wing recovery
bundle capability with no persisted mnemonic. Opening that export
checked the exact restored set. Both retirements survived, the omitted
base subject was present and the later active subject was absent.
Registering the replacement device left the unproven participant
successor withheld.

The private acceptance workspace retains
`fed-crypto/p104-theft-monotonic-readback/scoped-evidence/manifest.sha256`
with SHA-256 `4f1e0ef9bdac2cf2f3f3fba3919740af844438e15c5c09c90d1f6356066cf1d9` and fourteen verified members. This run covers
authenticated Vault `Retired` states and the positive later-entry gate.
Signed key-agreement revocations and grant amendments have separate
criteria. The recording operations used a storage vector. A single
qualification with the ordinary Messaging path, tombstone restoration
and platform evidence remains open.

### Historical V1 recording evidence boundary (2026-12-03) {#p104-recording-v1-evidence}

The former V1 recorded-message writer emitted `dev-key-commitment` and
discarded the random content key. That entry cannot be opened from its stored
bytes. The V1 schema also permits
`x25519-hkdf-sha256+xchacha20-poly1305`, but the Node and Orbidocs review and
the owner's archive review found no corresponding writer, retained entry or
exact KDF/AAD contract. This finding does not prove that no such entry exists
elsewhere. The original Node writer commit `eb6ba9068` explicitly describes
X25519 wrapping as future work and emits only a digest of the discarded key.
P104-006 must report the known commitment as non-recoverable. If actual
recoverable V1 bytes surface, their exact contract and a preserved fixture
must precede any historical reader claim. A newly invented V1 fixture cannot
qualify recovery of historical bytes. The absent V1 evidence does not block
the separately versioned V2 recording qualification. The historical X25519
reader is conditional work, activated only if authentic bytes and their exact
KDF/AAD contract surface; it is not an unconditional P104-006 closure gate.

**Archive follow-up (2026-12-03).** The owner reports a search of a local
workstation and directories on a second private archive host without an
authentic V1 X25519 wrap.
The [Story-010 manifest](node:docs/evidence/messaging-onboarding/2026-10-16/candidate-manifest.json)
pins Node `6cb581de6`; that revision's Messaging writer explicitly stores
`SHA-256(key)` as `dev-key-commitment` and discards the content key. This
confirms non-recoverability for that known producer, not nonexistence of a
different V1 producer. Reopen the X25519 search only on a concrete lead such
as another branch, experimental client or pre-commit working copy. A candidate
must pair its writer code and exact KDF/AAD contract with a retained
`agora.vault.put` request or `vault_entries.entry_json` row from the same run.

**New-write refusal (2026-12-03).** Messaging no longer constructs a V1
`dev-key-commitment` entry. A current or pre-existing queued V1 job ends in
`vault.failed-terminal` with reason
`legacy-dev-key-commitment-unrecoverable`; message delivery stays best effort.
Both ordinary Agora HTTP PUT routes reject a new entry with that wrap as
`422 new-dev-key-commitment-write-refused`. Stored historical ciphertext and
the V1 schema remain available for validation and readback. This closes the
new-write refusal, not the historical recoverable V1 read: no authentic wrap
or KDF/AAD contract has surfaced. Rust 1.88 passed 212 Messaging library
tests and 241 Agora binary tests after the change.

**Inventory reconciliation (2026-12-03).** The Node crypto inventory now
classifies `dev-key-commitment` as a retired writer with historical entry
inspection only. Its X25519 alternative remains a schema-only option, not a
verified historical decryptor. The use-census control checks that the former
Messaging writer marker is absent and that the Messaging and Agora refusal
markers remain present. The current-source census validated 64 family records,
three active writer controls and one refused writer control. This static
control complements the runtime refusal tests above; it does not prove a
decryptor for a V1 X25519 wrap.

**V2 reply lineage checkpoint (2026-12-03, Node `f0ab314e2`).** An outbound
reply that inherits recording from a locally known V2 parent now retains the
signed V2 `vault/profile`, whether the parent is in the inbox or outbox. A V1
parent is not promoted implicitly. Malformed or conflicting local parent
projections refuse before a new queue write. All 217 Messaging library tests
passed on Rust 1.88; the ledger checks passed. This closes only the reply
profile selection defect. The strict Story-010 remote recording campaign and
the remaining P104-006 gates stay open.

### Maximum recording control at the host boundary (2026-12-03) {#p104-recording-host-size-boundary}

Node `21cddcb14` ran a Rust 1.88 daemon test with a well-formed
host-capability control with a 240,299-character base64url attachment,
representing 176 KiB of entry bytes. The entire request stayed below the
248 KiB control limit and reached the submit callback. One additional raw
byte exceeded the schema's encoded-entry bound and returned HTTP 422 before
the callback. This verifies the interaction of the control and schema limits
at the daemon ingress only. The test attachment was not a V2 recording and
the callback was a fixture; it does not prove a maximum-sized V2 PUT/GET
through the private TLS transport, provider quota, retained readback and
recipient opener. That separate M2 acceptance cell remains open. The
normal Agora process fixture currently sets its largest snapshot limit to
24 KiB; its existing results cannot be promoted to the 176 KiB cell.
All four daemon recording-endpoint tests passed on Rust 1.88.

### Near-maximum recording entry at the private provider (2026-12-03) {#p104-recording-provider-size-boundary}

Node `47b42366e` adds a separate normal Agora process fixture with an
independently admitted line, Vault partition, quota and private TLS limit.
It found the largest structurally valid V2 entry within three bytes of
176 KiB, accepted it through a signed passport operation over pinned TLS,
restarted the provider and recovered the exact bytes with a checked GET
digest. The next larger shaped entry received `capacity` and remained absent
after restart. The focused Rust 1.88 process test passed. The ciphertext in
this size probe is synthetic and cannot be opened with a recipient key.
The next checkpoint joins daemon preparation with this private provider and
the recipient opener. Messaging submission and authorized recipient retrieval
remain separate M2 acceptance obligations. The earlier 24 KiB fixture
continues to cover its existing behavioral matrix.

### Near-maximum recording seal and open (2026-12-03) {#p104-recording-codec-size-boundary}

Node `7c97db570` tests the real V2 codec at the same encoded-entry limit.
It prepared a recording with X-Wing and XChaCha20-Poly1305, selected the
private recipient slot and opened the original plaintext from an entry
within three bytes of 176 KiB. One more plaintext byte returned `Capacity`.
The focused Rust 1.88 test passed. This is a local codec result: it does not
show those exact bytes passing through Messaging and the remote provider.
The daemon-to-provider size cell is described below. Messaging submission,
authorized recipient retrieval, the normal profile and production admission
remain open.

### Near-maximum recording through the private provider (2026-12-03) {#p104-recording-joined-size-boundary}

Node `a5a23fbf2` updates the normal Agora process test. It derives a
participant's X-Wing recording key, verifies its scoped binding and prepares
an AEAD-openable V2 entry through the daemon write state. The entry is within
three bytes of 176 KiB. The daemon publication path submits the retained
exact bytes under a fresh private Vault passport over pinned TLS. After a
provider restart, authenticated GET returns the same encoded bytes and the
owner opens the original source bytes.
The next plaintext size is refused by the daemon codec; an independently
shaped entry just over the encoded limit receives provider `capacity` and
remains absent. The focused Rust 1.88 process test passed 1/1.

The source is based on the repository's example message envelope, whose
signature is a placeholder. This test proves recording custody and exact
transport; it does not qualify message authorship. Messaging's ordinary
submit path, authorized recipient list/get, and a fresh joined M2 campaign
remain open.

### Signed recording at the exact 176 KiB limit (2026-12-03) {#p104-recording-signed-exact-limit}

An isolated A and independent Agora accepted a signed `message-envelope.v1`
through the ordinary Messaging artifact acceptor and durable vault worker.
Its 132,425-byte body produced an `agora-vault-entry.v2` of exactly 180,224
bytes. The worker's stored digest matched the provider's encoded bytes.
After a provider restart, the owner listed the recording and opened the
original 133,548 canonical source bytes to a separate local directory;
the result was `recovery-only`. A second signed envelope with one more body
byte reached Messaging, then ended `failed-terminal` with
`recording-entry-too-large`. The provider still held exactly one entry.

The private 20-member diagnostic collection is
`fed-crypto/p104-m2-exact-limit-messaging-20261203/evidence/manifest.sha256`
(SHA-256 `0ad0eff7c5680749d791db71a62eb5df06b14edd11b979ebe572e3799a733482`).
It pins Node `a5a23fbf2`, Orbidocs `0687a3b8`, the scripts, and exact
Linux binary copies with their digests. The binaries predate the Node
test-only commits; this is an isolated diagnostic, not a clean-source
qualification.
A separate diagnostic below exercises an independent grantee at the same
limit. A fresh joined M2 campaign, provider replica retention and production
admission remain open.

### Independent grantee at the exact 176 KiB limit (2026-12-03) {#p104-recording-grantee-exact-limit}

A separate isolated A and Agora accepted a signed recording through ordinary
Messaging with a 131,119-byte body. The owner and independent grantee had
separate X-Wing wraps; the encoded V2 entry was exactly 180,224 bytes, and
the worker digest matched the one stored provider row. The grantee was not
a participant in the conversation and used its own read-only provider line.
It was refused before receiving the controlled encrypted pointer. After the
owner signed and transferred the grant, the grantee listed and opened the
original 132,242 canonical source bytes to its local output. An exact
pointer retry returned the same fact. Its result was `recovery-only`.

The private 15-member diagnostic collection is
`fed-crypto/p104-m2-exact-limit-grantee-20261203/evidence/manifest.sha256`
(SHA-256 `326eb4a9d2d3cf299184c9a4a871e756b62a8cf94d1ba6c09e3b9ca7caddbcbc`).
It pins the source heads and scripts and retains exact copies of the
pre-existing Linux binaries. This is an isolated diagnostic; a fresh
current-source campaign combining the incident, owner and grantee paths,
provider replica retention and production admission remains open.

### Exact-limit grantee device cut (2026-12-03) {#p104-recording-grantee-exact-cut}

A separate empty-profile run repeated ordinary Messaging storage of a signed
recording with two X-Wing wraps and exactly 180,224 encoded bytes. The grantee
outside the conversation first received a grant and controlled encrypted
pointer, then listed and opened the original 132,242 canonical source bytes
through its own read-only provider line. It published its private catalog,
and a clean replacement profile cut the old grantee device delegation,
reviewed version one, repaired version two, installed the catalog and
established generation three. After provider restart, the replacement
listed and opened the same source bytes with `recovery-only` custody. The
old device's still unexpired delegate was refused before local output.

The private 48-member diagnostic manifest is
`fed-crypto/p104-m2-exact-limit-grantee-cut-20261203/evidence/manifest.sha256`
(SHA-256 `4ddfe451764b0689a4127759be1d1abba9c062644a68e1ab4f05230d66bc485f`).
It includes three preserved harness setup failures, followed by the passing
fourth attempt. The entry and source bytes, checked readback, scripts, logs
and exact binary copies with their digests are retained; private profiles
are outside the manifest.
The Linux binaries predate the current source head, so the result remains a
diagnostic. It does not exercise owner B's stolen-device ceremony, provider
replica retention or production admission in one joined campaign.

### Exact-limit grantee cut on retained current-runtime binaries (2026-12-03) {#p104-recording-grantee-current-runtime}

A fresh empty-profile run repeated the exact-size grantee device-cut path
using separately retained, read-only copies of the three binaries from the
pinned Node `5a5468157` Linux build. The preflight compared the campaign Node head with
that build: changes in the three runtime crate files lie entirely in
`#[cfg(test)]` modules, and the other changed paths are the enumerated tests,
documentation and tools. The binary copies match the build receipt exactly.
This establishes runtime-source equivalence for these binaries; it is not a
fresh build of the campaign head.

Ordinary Messaging stored the signed two-wrap entry at exactly 180,224
encoded bytes. The independent grantee opened the original 132,242 source
bytes, then published its private catalog. Its clean replacement cut the
still unexpired old device, repaired version one to two, installed the
catalog, and opened the same source after provider restart. The old device
was refused before local output. The private 47-member manifest is
`fed-crypto/p104-m2-exact-limit-current-runtime-20261203/evidence/manifest.sha256`
(SHA-256 `a91b371a696b5cf508eb381de4cf30b9a66066197308be7ba54189b67b402228`).
It retains the exact binaries, build receipt, source-equivalence proof,
source and provider bytes, scripts, logs and readback. Owner B's stolen-A
ceremony, provider replica retention and production admission remain open.

### Retained-runtime complete-history A-to-B continuation (2026-12-03) {#p104-m2-retained-runtime-full}

A fresh empty-profile campaign used read-only copies of the three binaries
from the pinned Node `5a5468157` Linux build. The preflight checked their
receipt and enumerated the test-only source delta to campaign Node
`94b94a3fa`. Its first candidate stopped before recovery because the copied
harness contained an old offline mnemonic fixture. A separate clean run
created a new phrase and passed the full sequence.

A wrote a signed ordinary Messaging recording, granted an independent
recipient, hid the entry and filled the admitted line through version six.
Clean B cut both device delegates; after provider restart, old A received
HTTP 403 on a still unexpired DELETE. B selected authenticated base two,
repaired head seven and recovered the original 1,140 bytes. Participant
activation refused before B's enrollment, then admitted only the confirmed
index-two successor. An idempotent stopped-provider quota increase let B
publish catalog eight, store a distinct ordinary Messaging recording and
back up catalog nine. A clean replacement grantee recovered the same
historical bytes; its old device was refused before output.

The private 50-member collection is
`fed-crypto/p104-m2-current-runtime-full-20261203/scoped-evidence/manifest.sha256`
(SHA-256 `4316e3a8adb1504a59e758fec5897cbbc5145a4c7c02ade8e2a42571c07a437a`).
It retains the exact runtime and fixture helper binaries, receipt,
source-equivalence proof, scripts, selected result facts, logs and summary;
private profiles and plaintext are outside the scoped collection. The
operator's incident-protection observations were synthetic, the accepted
head blob was retained, and the joined HTTP old-A check covered DELETE.
Provider replica retention, the remaining private method matrix and
production admission therefore remain open. This is diagnostic evidence,
not full M2 qualification.

### Ordinary owner loss and successor activation (2026-12-03) {#p104-m2-ordinary-owner-loss}

A separate empty-profile run exercised the owner's `loss` ceremony with
no incident-protection attachments. The harness independently selected
version two and its exact digest from the provider's committed facts.
B verified the readable history from head six through version two and
replayed one reserved repair at version seven. B installed the repaired
Vault before enrollment, and the activation attempt at that point was refused.
After enrollment in generation three and provider restart, B activated
only participant key index two, published writer catalog eight, stored
a distinct recording through normal Messaging, and backed up catalog
nine. B and the replacement device of the independent grantee each
recovered the same 1,140 original bytes. After the provider restarted,
the still unexpired A delegate received HTTP 403 for DELETE.

The private 45-member collection is
`fed-crypto/p104-m2-loss-owner-20261203/scoped-evidence/manifest.sha256`
(SHA-256 `40a24690a998c8a4192ee1ce0ef83df5abff22ba1a9096fd722625e28903e1b3`).
The collector verified the exact binaries, reported facts and equality
of recovered content, and kept the plaintext and profiles outside the
collection. The initial candidate stopped before profile creation because
a copied harness import was missing. The completed run used retained
Node `5a5468157` binaries from before SQLite mode readback was added.
Qualification of protected theft, managed replicas, the joined private
method matrix and production admission remains open.

### Mutable M2 binary target audit (2026-12-03) {#p104-m2-mutable-binary-target-audit}

The earlier `p104-m2-current-full-20261203` diagnostic collection still
passes its manifest readback. Its pinned three runtime binary digests no
longer match the named mutable build target; that target now matches a later
build receipt. The collection does not include exact binary copies. This
observation does not change the recorded runtime result, but exact binary
readback from the named target is unavailable. The private four-member
`fed-crypto/p104-m2-mutable-target-audit-20261203/manifest.sha256` records
the two receipts and digest comparison (SHA-256
`011311f7d052ca0cbe41f420da5293fa98e3df9be5110c5f61bcf7ab05f16865`).

The four exact-limit diagnostics above now retain their exact runtime
binaries through copy-on-write snapshots and checked manifests. A fresh M2
qualification must retain exact binary copies outside mutable build cache,
together with source, build and campaign pins.

### Recording retention timing and capacity (2026-12-02) {#p104-recording-retention-timing}

An isolated diagnostic and a fresh pass on Node runtime `f9a87d287`
used the ordinary daemon, Messaging worker and independent Agora.
A recorded three signed messages and hid the stored entries. A clean
B cut the old delegates and recovered the older private catalog before
applying three distinct retention outcomes under the isolated
100-second recovery window.

The stopped B operator extended one deadline by 27 seconds and received
the authenticated restore response six seconds before the new deadline,
after the original deadline. The exact signed request reconciled after
provider restart. With its own enrolled device, B reopened all 1,140
original bytes through the normal owner reader and wrote them locally
in mode 0600.

The owner finalized a different recording before its deadline. The
ordinary provider worker finalized another at expiry. The stored entry
count fell from three to two to one and the partition charge fell from
23,392 to 19,676 to 15,968 bytes. Both terminal markers survived restart.
An owner restore had no positive effect for either terminal marker and
the historical reader produced no output for either recording.

The private acceptance workspace retains
`fed-crypto/p104-recording-retention-timing-readback/scoped-evidence/manifest.sha256`
with SHA-256 `fadc85e8477f381881773ec6e37fe745ae6cb45cefcb28a95b3db20f46c1966c`.
The thirteen verified members cover this hosted retention path. The
[expired PUT readback](#p104-expired-recording-put) exercises the retry
fence. Provider replica pruning and the broader platform and production
gates retain separate criteria.

### Current-source retention retake (2026-12-03) {#p104-current-retention}

A fresh empty-profile run used the same three Linux runtime binaries as the
[current-source complete-history retake](#p104-m2-current-retake). Node
`efe2c6e128` supplied their code; the later Node `8f03e2bfb` changed only
the implementation ledger. Ordinary Messaging stored three recordings at
independent Agora. A had no persisted mnemonic, hid the entries and filled
its ordinary line quota. Clean B cut both device delegations. After provider
restart, A's still-valid credential received HTTP 403 for DELETE. B repaired
the older private catalog from version two through reserved version seven.

Under the isolated 100-second recovery window, the owner extended one
deadline by 27 seconds and restored that recording five seconds before the
extended deadline, after the original deadline. It finalized a second entry
early. The provider worker finalized a third at expiry without an owner act.
The entry count fell 3 → 2 → 1 and partition charge fell 23,392 → 19,676 →
15,968 bytes. Both terminal markers survived restart and refused restore
and local open. After its own device enrollment, B recovered the original
1,140 bytes in mode 0600. Neither A nor B persisted the mnemonic.

The private 14-member collection at
`fed-crypto/p104-m2-current-retention-20261203/scoped-evidence/manifest.sha256`
has SHA-256
`aae39081155084c08da0d03cae05ef1d5415850320f2ea22717685e7c04e4bec`;
all members passed readback. Profiles, credentials and plaintext were
excluded. The first collection attempt expected an unrelated capacity
report, refused, and remains marked as `collection-attempt-1` without a
manifest. This result is a scoped diagnostic with synthetic incident
observations. Provider replica pruning, the complete M2 matrix and
production admission remain open.

### Recording preparation admission control (2026-12-03) {#p104-recording-preparation-admission}

A fresh isolated process run reused the three Linux binaries built from Node
`efe2c6e128` and pinned clean Node `801488215` and Orbidocs `91c60219`.
The same ordinary daemon and module-authenticated Messaging host capability
returned HTTP 422 for a deliberately malformed preparation request with the
correct protected acceptance pin. Removing the pin, changing only its root
digest, or changing only its federation ID each returned HTTP 403
`recording-acceptance-profile-required` before request parsing. Restoring the
original pin returned the same HTTP 422 parser control. The default-federation
refusal also has a Rust unit control. The first process candidate did not
isolate the federation ID from the wrong digest; its result was discarded and
the corrected run started from empty profiles.

The private six-member collection at
`fed-crypto/p104-m2-production-gate-20261203-v2/scoped-evidence/manifest.sha256`
has SHA-256
`db684413589ed671d122bafed84659fd21201a6e869be97ec23e3d080508c944`;
all six members passed independent checksum readback. Profiles, credentials
and process logs were excluded. This is a narrow negative control of the
normal preparation ingress in a non-default isolated federation, not a
production-profile campaign. It does not exercise a valid V2 preparation,
first disclosure, or all post-restore admission paths. The M2 production
gate and historical recoverable V1 evidence remain open.

A separate fresh process run selected `orbiplex-main` with a synthetic signed
root and a matching protected acceptance pin. The same normal Messaging host
preparation ingress returned HTTP 403
`recording-acceptance-profile-required`. Its private six-member collection at
`fed-crypto/p104-m2-default-selector-20261203/scoped-evidence/manifest.sha256`
has SHA-256
`f1cca61d6d2f57417c7e5c55b3613554f5a2de04552dacc57a1c3ba23866e1c4`;
all members passed readback. This confirms the default-federation refusal
branch on the current binaries. The signed pack and operator profile were
synthetic; a production deployment, valid prepared entry and post-restore
refusal matrix retain their own M2 criteria.

A third fresh run exercised a **valid, signed V2** request on the same
Linux binaries. Ordinary Messaging stored a baseline recording at independent
Agora; the module-authenticated host then prepared a distinct candidate.
Preparing the same source twice returned identical bytes without a provider
PUT. Removing the protected acceptance pin made valid PREPARE return HTTP 403
and first-disclosure SUBMIT return `withheld/policy-changed`. Both results
repeated after daemon restart with the pin still absent, with the provider
entry count unchanged at one. Restoring the pin admitted the same prepared
bytes; first disclosure stored a second entry. A separate read-only SQLite
check matched both distinct artifacts and each stored encoded byte string
to the digest recorded in its preparation result.

The private ten-member collection at
`fed-crypto/p104-m2-valid-ingress-20261203/scoped-evidence/manifest.sha256`
has SHA-256
`30dc9fa24eb976248c98098daea71d1b9f0ce8e9eff1b350a75b2ead599c156b`;
all ten members passed checksum readback. The exact provider database and
profiles are excluded; their read-only check is a scoped process
observation, not a portable database fixture. The second candidate was
submitted directly through the authenticated host capability, while the
baseline used the ordinary Messaging worker. Production-profile admission,
post-restore refusal and the full joined M2 matrix remain open.

### Expired recording PUT and shared recovery window (2026-12-02) {#p104-expired-recording-put}

An isolated diagnostic and a fresh pass on Node runtime `f9a87d287`
used the ordinary Agora process and a synthetic admitted holder for the
storage vector. The exact PUT returned its original acceptance while
the entry was visible and a conflict after delegated deletion.

The configured 30-second recovery window governed the recording and
older ordinary line blobs. Agora's sweep removed the entry and reduced
the partition charge from 6,350 bytes to the 4,096-byte terminal marker
reservation. The sweep removed five older snapshot blobs, preserved all
six acceptance metadata rows and kept head six. The
[owner-approved base readback](#p104-owner-base-after-expiry) exercised
retention of a separately approved older version.

On the restarted provider, the original still-valid passport could
LIST and received an empty page. GET returned `not-found`. Repeating
PUT for the same version and identical ciphertext with a new TLS
channel proof returned a typed `conflict`. The terminal marker revision,
entry count, partition charge and snapshot state agreed before and after.

The private acceptance workspace retains
`fed-crypto/p104-expired-put-readback/scoped-evidence/manifest.sha256`
with SHA-256 `0894da69812cb8b499f01f61cfbcab267f4931998a05a2896f6368531b9e34ca` and twelve verified members.
The [normal Messaging proof](#p104-recording-retention-timing) covers
owner extension, early finalization and byte-identical recovery. This
separate run exercises the provider retry fence after expiry.

### Owner-approved base after hosted expiry (2026-12-02) {#p104-owner-base-after-expiry}

An isolated diagnostic and fresh pass on Node runtime `f9a87d287`
used the normal daemon, Messaging worker and independent Agora. A wrote
one recording. The stopped dual-owner renewal pinned exact version two
as the recovery base and advanced the delegation to generation two.
Ordinary publication then advanced to version six and reached the
version limit.

After the 45-second recovery window and a restart, the provider held
ordinary blobs two and six and metadata for all six acceptances. The
other four blobs were absent. Version two was also the last version of
generation one. The Rust 1.88 store test separately exercised an owner
base inside a generation, where the base and generation tail differ.
All 32 recovery-line tests passed.

Clean B used an independently supplied root and provider pin. After
cutting the prior delegates, signed review selected the exact approved
version and digest. The review reported three unavailable newer
versions. B committed version seven in the separate owner reserve and
exact replay used the same slot. B installed the repaired Vault and
opened all 1,140 original recording bytes locally in mode 0600 after
its own enrollment and provider restart. The old device was refused
while its prior delegation would otherwise have been valid. Enrollment
left participant activation withheld with `activation-candidate-missing`.

The private acceptance workspace retains
`fed-crypto/p104-owner-base-expiry-readback/scoped-evidence/manifest.sha256`
with SHA-256 `daf2ed51ef151b649874c453d0b8be924aa271ac687ffdd60a2561f016606ec6` and fifteen verified members.
This covers retained owner-base readback, reserved repair and ordinary
historical recording recovery after actual pruning. Replica pruning and
production admission retain separate criteria.

### Two stopped devices and two provider receipts (2026-12-13) {#p104-hosted-receipt-checks}

A diagnostic deployment and a fresh deployment repeated the
[three-scope repair](#p104-hosted-entry-repair) with the same Linux
arm64 release binaries built from Node `6c8cb421e` and Orbidocs
`a457814e` pinned alongside it. Each deployment used new profiles
and a separate provider. A exhausted all six ordinary slots. The
next publication received HTTP 503. After the cut and restart,
Agora refused A's delete with HTTP 403 before its original expiry.
B repaired from version 2 against head 6. The owner replay after
restart and removal of both input files returned the same acceptance.
The reserve held a single repair at version 7.

After enrollment and the two private re-exports, the operator stopped
Agora and ran the [P059 check](059-participant-and-nym-key-role-derivation.md#revocation-storage-review)
in a fresh CLI process for each observation. The same four digests
covered the participant records from the archive and file, the nym
record from the archive and the routing record from the file.

| Stopped profile | Selected acceptance | Authority generation | Result per deployment |
|---|---|---|---|
| A, already cut | Last confirmed delegated operation, version 6 | 1 | All four absent |
| B, enrolled at generation 3 | Owner repair with the exact head at version 7 | 2 | All four present |

Asking A for the repair operation returned `revocation-publication-mismatch`.
Asking B for the predecessor as the repair head returned `repair-head-changed`.
Looking up the nym digest in the routing scope gave a verified absence.
The separate capsule reader agreed on all four records. The stopped
provider rows matched both operation IDs, heads, generations and
acceptance times. The participant, both private roles and the old
recording writer stayed inactive. R6 reproduced all 1140 bytes in
each run.

The private acceptance workspace retains
`fed-crypto/m1-cli-hosted-20261213/retained-receipts/manifest.sha256`
with 57 members and SHA-256
`560d48c3aedf6d3df2052561ad7c0a5d73940f7d5c1af94aa6264daeb24df8c3`.
Node `d11f02e98` adds `--receipt-checks` to
`tools/acceptance/fed-crypto/repair_input_readback.py`. Swapping the
two sets of CLI reports failed in both directions. The offline reader
compares reduced observations. Verification of signatures and decryption
took place during the deployments. Distribution to correspondents,
retry and acknowledgements remain open.

### Checking one stored revocation (2026-12-13) {#p104-revocation-storage}

Node `fb62a6f9e` added a [stopped-profile check](059-participant-and-nym-key-role-derivation.md#revocation-storage-review).
The owner can now check an exported record against the signed acceptance
and its exact ciphertext without trusting a list of records supplied
by the publisher. The operator retains the local journal and provider
pin. This procedure works offline after the device grant has expired.

Four checks ran through the CLI in fresh processes. One owner repair
confirmed participant, nym and routing records in the same head.
Ordinary publication confirmed a private record at version 5. Once
version 6 replaced the last confirmation, asking for the version 5
operation returned `revocation-publication-mismatch`.
A different scope or different bytes produced no match. A different
repair head and a request mixing selectors from both lanes were refused.

A separate check distinguished two encodings of the same signed body.
It also rejected an invalid sibling after a match. An agreement binding
never counted as a revocation. The first serial rerun missed two CLI
reports because the test runner prefixed the output with the test
name. After correcting the reader, the Rust 1.88 selection passed 113
tests with four ignored. The serial selection passed nine with one
ignored. Both parent cases explicitly ran the child marked ignored.

These were daemon tests using a fixture provider. The
[hosted repair](#p104-hosted-entry-repair) used a separate reader.
This local comparison gives no assurance of current provider retention,
delivery to correspondents or renewed live authority.

### Three-scope hosted repair (2026-12-13) {#p104-hosted-entry-repair}

A diagnostic deployment and a fresh deployment used clean Node
`017343129` and Orbidocs `ac9da602` with identical optimized Linux
arm64 binaries. Each had fresh profiles, keys and an isolated provider.
The owner profile stored no participant mnemonic. The operator supplied
the phrase for participant and owner actions. The
[private commands](059-participant-and-nym-key-role-derivation.md#revoking-private-agreements)
used the local passphrase.

A filled the six ordinary slots. The next publication returned HTTP 503.
With Agora stopped, A signed one participant revocation and one nym
revocation before the profile cut. After the cut A signed the routing
revocation and a second participant restriction effective one second
earlier. B received the latter two records as files. The nym export
remained on A. B revoked A's delegation. After the provider restarted,
A's delete request returned HTTP 403 before the original expiry.

B selected readable version 2 against readable head 6. Each input
source supplied one participant and one private record. Repeating the
files in a different order left the joint review intact. Using the
routing file under the nym scope returned `repair-entry-revocation`.
Dropping only the routing file after approval returned
`repair-review-changed`. Neither operation advanced the head.

One repair consumed the reserve. Removing both input files and
restarting Agora preserved the acceptance for version 7 on replay.
The stopped database showed six ordinary versions and one repair
with the same predecessor, operation, generation, timestamp and
ciphertext digest as the receipt. A separate process using the
pinned Node libraries verified the three bindings and the four signed
restrictions. Both earlier snapshots lacked the restrictions. Version
7 contained all four before and after B's enrollment.

Both private activation requests returned
`activation-entry-candidate-missing`. Participant activation and
use of the previous writer were also refused. B's two private exports
matched A byte for byte. R6 recovered the original 1140 bytes in a
local 0600 file.

The private acceptance workspace retains
`fed-crypto/m1-entry-hosted-20261213/retained-private/manifest.sha256`
with 52 members and SHA-256
`221cac4a8a1f7aa1041c0193afec9b940af3daffdc6f4dcdc7be09b4a2545279`.
Node `ea28009eb` adds `--private-entries` to
`tools/acceptance/fed-crypto/repair_input_readback.py`. Offline replay
compares redacted observations. It cannot verify the original signatures
again. Correspondent delivery, acknowledgements and retry remain open.

### Private entry revocation without a mnemonic (2026-12-13) {#p104-private-entry-revoke}

Node `0ab6c0776` exercised the [stopped-profile commands](059-participant-and-nym-key-role-derivation.md#revoking-private-agreements)
in a seven-process test. Four processes called the daemon CLI parser
for review and signing. After entry creation and before review, the
harness removed the stored mnemonic and its own copy.
The nym used journal discovery. Routing used a private binding file.
A foreign binding, wrong key, different content digest, future time
and a revocation request passed to review produced no signed export.
For each role a later retry preserved the receipt. The exported digest
matched and the record retained the original effective time. After
restart both R6 reads recovered the exact fixture bytes with `Revoked`
and both live receive operations refused the revoked key.

A separate custody test supplied indexed successors to an empty journal
for both scopes. Substituting the birth key failed. The verified signed
restriction for each successor survived readback and left its birth key
unrevoked. The older-base repair test also used the stopped operator's
signing path for the nym journal and the separate routing file.

The import harness stopped after both restrictions had been signed
and before publishing the retired Vault. On restart both still-active
entries already denied live receipt. Retrying the same sealed candidate
left one signed restriction per role. Both entries refused new management.
R6 recovered the original bytes with `Revoked`, then with `Retired` after
loss of the private journal.

The Rust 1.88 daemon slice on macOS with a temporary-directory alias
passed 116 cases with three ignored (archive CLI integration, interruption
child and the cost matrix). This includes all six legacy mailbox cases.
Daemon Clippy including tests passed on Rust 1.98 with warnings denied.

The CLI test used no remote service. These results cover local
issuance and handoff. Correspondent receipts and retry remain open.

### Private export after restart (2026-12-13) {#p104-private-revocation-export}

Node `fefc3f252` added [stopped-profile export](059-participant-and-nym-key-role-derivation.md#revoking-participant-agreement).
The participant test exercised the CLI through two additional processes
after signing. With no stored mnemonic, the initial export and its retry
matched the signed record byte for byte. The earlier unsigned hold
produced no file. The final restart still refused live use and retained
the R6 read. No provider or correspondent participated in this test.

Separate nym and routing cases verified the scheduled signature, moved
the effective time earlier and kept the old file unchanged on conflict.
A fresh path held the earlier record. The repair verifier accepted that
file under its own private anchor without journal input. The wrong scope,
wrong passphrase, in-profile destination and symlink were refused.

Rust 1.88 on macOS passed 59 daemon cases for role recovery, custody,
publication and restore with the measurement helper ignored. Under a
temporary-directory alias the overlapping profile suite passed 57 with
two ignored and the legacy mailbox suite passed all six. The Vault
library passed 16 tests. The light workspace gate and daemon Clippy
including tests with warnings denied passed on Rust 1.98.

This exercises local handoff only. Controlled distribution, retry and
independent acknowledgements remain open. The hosted repair below used
an operator-supplied file before the export command existed.

### Two offline revocations in a hosted repair (2026-12-13) {#p104-hosted-repair-inputs}

An isolated diagnostic and a fresh run used clean Node `a900804e5`
and Orbidocs `9564f9df` with the same Linux arm64 release binaries.
Both runs used new profiles and a separate Agora process. The first
setup attempt referenced an absent model directory. The next assumed
empty daemon scratch. The completed runs used default model placement
and kept the daemon's snapshot directory in the S027 inventory.

After six accepted versions an ordinary publication got HTTP 503 and
the provider still held six acceptances. With Agora stopped, A signed
a participant revocation and made a stopped profile cut. A then signed
a second revocation of the same key effective one second earlier.
B received the first record in the cut and the second in a private file.
After B cut the old delegation and Agora restarted, the still unexpired
device received HTTP 403 on delete.

B used the theft cutoff to select version 2. Both 2 and 6 were readable.
A separate reader using the Node libraries verified the provider replies,
opened both capsules and verified the original participant binding.
Neither capsule included either revocation. Reviews with no supplement,
each source alone and both together had four different digests.
Repeating a file produced the same review. A wrong cut digest was refused
with `repair-archive-journal`. Omitting either approved input returned
`repair-review-changed` before CAS. The count stayed at six.

Repair against head 6 used the reserve once. With the file removed and
Agora restarted, the approved request returned the same acceptance for
version 7. The cut files remained byte-identical. The reader verified
both signatures and exact record hashes in version 7 before and after
enrollment of B. The provider still held seven acceptances. Local R6
returned all 1,140 original bytes with mode `0600`. Live activation
returned `activation-candidate-missing` and the old writer request
returned `recording-writer-scope`.

The acceptance archive holds `fed-crypto/repair-inputs-20261213/retained`
with 36 entries and manifest SHA-256
`c4eb8c26b74289397a84bb937802c5848f747016f1af5ca2d1fac061b4cad72b`.
Node `94416d64e` added the offline comparison in
`tools/acceptance/fed-crypto/repair_input_readback.py`. It checks receipts,
counts, digests and refusals. The retained summaries omit the private
records required to repeat signature verification. This run covers
participant input processing. Correspondent delivery, hosted nym and
routing inputs, and joined qualification remain separate.

### Interrupted owner repair under full quota (2026-12-13) {#p104-interrupted-repair}

A diagnostic and a fresh isolated run repeated the
[two-input repair](#p104-hosted-repair-inputs) on new profiles.
Both used Node `9cb612b24`, Orbidocs `c14c9ff6` and the same Linux
arm64 release binaries built at Node `63c266a84`. After restart, Agora
refused A's delete request while its original term was still valid.
An ordinary publication had already exhausted the six-version quota.

B selected version 2 and presented two signed participant revocations,
one from a stopped profile cut and one from a private file. The provider
committed the repair against head 6. The test stopped the repair CLI before
it saved a receipt. The pending journal and the provider independently
identified the same operation. The test cannot establish when the first
reply reached the socket.

After restart and expiry of the first 300-second authorization,
B signed a new interval. The operation, predecessor, generation,
ciphertext and original acceptance time stayed fixed. The ordered history
still held six ordinary versions and one repair. A stopped read verified
the exact length and digest of version 7 in the reserved slot. Removing
the external file and restarting Agora again preserved the local receipt.
Before enrollment, B refused live activation with
`activation-candidate-missing`. Both signed records survived enrollment.
The old writer request failed with `recording-writer-scope`. After the
owner restored the hidden recording, R6 returned all 1,140 original
bytes with mode `0600`.

An earlier diagnostic reconciled the same kind of repair but could
not restore the recording. The admitted recording window was 300 seconds.
B resumed 14 seconds after the deletion deadline. The terminal marker
was `finalized` and no entry remained. The two complete runs allowed
1,200 seconds for recovery while keeping the control at 300 seconds.
These are test settings. [Recording retention](../60-solutions/008-agora/008-agora.md#recording-owner-retention)
runs independently of repair. Operators can retry immediately.

The private archive `fed-crypto/m1-cas-restart-20261213/retained-repair`
holds 60 files under manifest SHA-256
`d22946c2c79611ff5208eb429143644b978fe830b1f855d5888b065eb7c1edcd`.
`verify_collection.py` compares the three redacted observations using
the [Node reader](#p104-hosted-repair-inputs) in `--interrupted` mode.
Rechecking private signatures requires the original inputs. This test
does not qualify correspondent delivery or the full recovery campaign.

### Restrictions in an older-base repair (2026-12-13) {#p104-repair-revocations}

Node `a900804e5` implemented [additional signed revocations](059-participant-and-nym-key-role-derivation.md#provider-recovery-revocations)
in stopped review and repair. Previously the local journal was consulted
for successor issuance while an ordinary repair folded provider versions
alone. Both paths now preserve authenticated restrictions for the participant
and anchored Vault entries. The provider chain alone supplies coverage.

The older-base test with an unreadable head and no successor combined
a local nym revocation, a routing revocation from another profile and
an earlier signed participant revocation with the provider facts.
Dropping the supplement invalidated approval. The test read back the
exact records after repair and a lost reply. Installation kept the
participant revoked with no live basis. A separate stopped backup
test projected exactly the signed participant revocation from a verified
cut, preserved the cut digest and left B without an installed journal.
Birth alone yielded no restriction. Wrong operator, manifest, scope,
signer, record kind and oversized input were refused. Repeating an
identical file preserved the report.

Lean 4.19 checked ten selection traces and separate I2 lemmas on
retention, coverage and duplicate or reordered inputs. Rust 1.88 on
macOS passed the scoped publication, signer and role recovery run
(53 passed, one ignored), the overlapping profile recovery run
(57 passed, two ignored) and nine legacy mailbox and Agora regression
cases under a temporary-directory alias. Clippy with warnings denied
on Rust 1.98 and the light workspace gate passed.

These are component and integration checks. A file supplied by the
operator demonstrates input processing only. The
[hosted participant retake](#p104-hosted-repair-inputs) followed these
checks. Private distribution and independent correspondent receipts
remain open. The operational NTS gate is unchanged.

### Local hold before offline revocation (2026-12-13) {#p104-local-participant-hold}

Node `1f81e4bed` added a [stopped-profile hold](059-participant-and-nym-key-role-derivation.md#revoking-participant-agreement)
for a migrated participant's direct agreement key. A restart with the same
authenticated journal preserves the restriction. Only the signed facts
travel. A different profile cannot infer an unsigned hold from a snapshot.

The seven-process `participant_hold_survives_restart_until_offline_revocation`
test started with live receipt and write selection on a profile without a
stored mnemonic. The stopped CLI rejected an invalid identifier and a staged
slot without a binding. Two requests for the bound key committed one hold,
with identical signed facts in the export before and after. On restart
both live operations refused and R6 returned the original bytes. After the
offline signature, another restart preserved R6 with the revoked annotation.
Repeating the revocation returned the original signed bytes. Moving its
effective time earlier required the absent signing key.

`AgreementHistory.lean` proves idempotence, refusal across generations,
persistence under observation, isolation between keys and preservation of
local output. Rust 1.88 passed 44 identity tests with one ignored and checked
the daemon with tests. The final macOS library run with rustc 1.98,
three threads and Messaging passed 3,809 cases with 136 ignored and no
failures. The light workspace gate and Clippy on both packages passed.
The original test expected denial even for replay. The corrected test
distinguishes replay from issuance. Private delivery and acknowledgements
from correspondents remain open. Provider storage confirms neither.

The first library run used a working directory under a group-writable
volume root. Six operator-extension cases refused its ancestry. All 27
extension cases passed with a private temporary directory on FileVault.
The full FileVault repeat without Messaging had 3,807 passes, two S020
failures and 136 ignored cases. Both S020 cases passed after building
Messaging and setting `ORBIPLEX_TEST_MESSAGING_BIN`. A separate
regression run passed all six legacy mailbox cases with a temporary
directory alias and three Agora listener and replay cases.

### Hosted participant revocation and older-base repair (2026-12-02) {#p104-hosted-participant-revocation}

An isolated diagnostic and a fresh pass on Node runtime `406720b54`
used the ordinary daemon, Messaging worker and independent Agora.
A's normal writer stored the recording and published its private catalog
in version two. With both the daemon and Agora stopped, the operator
revoked the indexed participant agreement against an independently
retained signed binding. The wrong key index was refused, and repeating
the correct request returned the exact same signed record. Ordinary
publication carried it into version three after Agora restarted.

Clean B used an independent pin and selected version two as the base.
It committed a reserved repair against version three and replayed the
same receipt. An independent reader verified the exact signed revocation
in the authenticated version three before repair and in version four
after the provider restarted. After replacement enrollment, the
ordinary owner reader opened all 1,140 original bytes locally in mode 0600.
The previous device was refused within its original delegation window.
The live write floor stayed withheld and the participant activation
attempt returned `activation-candidate-missing`. Neither profile held a
persisted mnemonic.

The private acceptance workspace retains
`fed-crypto/p104-participant-revocation-hosted-readback/scoped-evidence/manifest.sha256`
with SHA-256 `53ff2ff647103de2dae9514b9d6e567c095ceedf8958a2d73e88613215bc7e34`
and eighteen verified members. Eight related Rust 1.88 tests passed.
The [combined restrictions readback](#p104-hosted-combined-restrictions)
joined the same revocation path with signed grant amendments.

### Combined signed recording restrictions and participant revocation (2026-12-02) {#p104-hosted-combined-restrictions}

An isolated diagnostic and a fresh pass on Node runtime `406720b54`
used the ordinary daemon, Messaging worker and independent Agora.
A's normal writer stored the original owner-and-grantee recording and
published its catalog in version two. The next two publications first
removed the original grantee and added another grantee, then
reintroduced the original grantee and revoked the owner's previous
`agora-vault` binding. The ordinary stopped command revoked the
separate indexed `participant/dh` binding while Agora was offline.
Normal publication then carried that signed restriction in version five.

Clean B cut the old delegation pair and selected version two under
an isolated protected-theft decision using synthetic custody evidence.
The review required both grants to be approved again and identified the
one roster to narrow. B committed reserved version six and obtained the
same receipt on replay. An independent reader verified the exact signed
participant revocation in version five and in version six after Agora
restarted. Replacement enrollment admitted historical reads. The
participant activation request returned `activation-candidate-missing`
because the repair carried no approved successor.

B then used the stopped writer ceremony to stage its own recording
authority. Before catalog confirmation, Messaging reported a retryable
state without preparing an external write. After provider confirmation
of version seven, it stored the new recording once. Provider readback
matched both recorded digests to the exact stored bytes. The old entry
kept two wraps and the new entry had one owner wrap. The old addressing
key's candidate was absent from the partition. B reopened the original
1,140 bytes and the new 1,155 bytes locally.

The private acceptance workspace retains
`fed-crypto/p104-signed-restrictions-combined-readback/scoped-evidence/manifest.sha256`
with SHA-256 `d1b98a74d358dc245483475647a84e1e92526019fa0bfad1deeccf89ceffbb01`
and eighteen verified members. Four Rust 1.88 writer-recovery tests passed.
This combined pass used readable versions. The
[physical head-blob-loss readback](#p104-accepted-head-payload-loss)
joins the same restrictions with an unavailable accepted head. The
remaining M2 qualification gates stay open.

### Accepted head after physical blob loss (2026-12-02) {#p104-accepted-head-payload-loss}

The first isolated run exposed two conflated checks. Agora refused an
owner's head observation when the accepted head's ciphertext was gone.
After correcting that store check, the clean B still rejected the
signed history readback because the current acceptance was marked
unavailable. The provider now preserves the exact acceptance as the
owner's repair predecessor during a cut with unused reserve. The
identity verifier treats payload availability as a property of content,
not as proof of acceptance. Exact snapshot bytes still need their
declared length and digest before opening.

The corrected diagnostic and a separate fresh run used the ordinary
daemon and Messaging worker with an independent Agora. A's normal
writer stored a recording for its owner and grantee. It published two
later signed roster changes and a separate offline `participant/dh`
revocation. The ordinary line filled its six-version quota; a seventh
ordinary write was refused without an effect. With Agora stopped, the
test removed only the ciphertext blob for accepted head six. The
acceptance, predecessor, digest, operation and clock remained intact.

Clean B cut A's delegates and received the signed head and catalog
with version six unavailable. It selected the readable version two
as its historical base, authenticated the signed revocation in version
five, retained one narrowing roster and required fresh approval for
both later grants. An attempted participant successor was refused
because the missing version made its history incomplete. B committed
one owner repair as version seven against the exact accepted head and
replayed the same receipt without another write. After provider restart
and replacement enrollment at generation three, B reopened the original
1,140 bytes locally with `recovery-only` custody. The old device was
refused before its original delegation expired. Participant activation
returned `activation-candidate-missing`. Both new and old recording
writer intents were refused; the normal Messaging worker stayed
`failed-retryable` without a prepared external effect. Agora retained
one original recording and seven accepted versions. Neither profile
had a stored mnemonic. The Rust 1.88 recovery-line run passed 33 tests.

The private acceptance workspace retains
`fed-crypto/p104-signed-restrictions-gap-readback/scoped-evidence/manifest.sha256`
with SHA-256 `dc07abcdf4bb8b1df1c7026bea7823a2c776f64da108f32660f7b4025ae954b5`
and fourteen verified members. The run pins Node base
`bd098afb36f42eafa739f3e59ad6653e39cf5fc2`, a source patch with
SHA-256 `c3d80e6f57f77d85b51aa7b2cd6f0a071585c6428276f968d21ae6c084d89f0f`
and the three exact Linux binaries. Node `3bdbbb8de` commits the tested
source change and ledger. The incident protection facts were
synthetic and the line was isolated. This result proves historical
readback and refusal in the measured fault, not production admission,
positive successor activation or all remaining M2 gates.

### Corrected Agora owner and grantee retake (2026-12-02) {#p104-corrected-agora-joined-retake}

A diagnostic and a separate fresh isolated run reused the ordinary Messaging
worker and independent Agora with the corrected Node `3bdbbb8de` binaries.
After A stopped, clean owner B and independent grantee C each restored their
own private line and enrolled a generation-three device. Following provider
restart, both used authenticated LIST and exact GET to open the same original
1,140 bytes into mode-0600 local files with `recovery-only` custody. C was
outside the conversation and recovered its pointer through its own provider
snapshot, without copying the old profile or pointer into the replacement.
Both old devices were refused before their delegations expired. The provider
registry was not edited during replacement.

The fresh private collection at
`fed-crypto/p104-m2-joined-current-head-fresh/scoped-evidence/manifest.sha256`
has SHA-256 `b0e9306fbaf145659cb4c4cd57d4498f67053c7afe96d873f965978b7a332807`.
Its four members passed checksum verification; the original local outputs
matched byte for byte and have SHA-256
`c6fec156e88b8a2f6b475d681683166821a080f8e11516e4ddf05d8dbab014c9`.
The run did not remove a head blob. It complements the separate
[physical blob-loss refusal](#p104-accepted-head-payload-loss) and does not
close the joint M2 fault matrix, positive activation with a complete
authenticated history, or production admission.

### Joined owner, grantee and tombstone readback (2026-12-02) {#p104-joined-retention-readback}

An isolated diagnostic and separate fresh pass combined three ordinary
owners: Messaging wrote the original recording through its worker,
independent Agora accepted it, and A used the local operator route to hide
that exact entry. An already authorized grantee with a retained pointer
received `recording-recipient` and no local file while the tombstone was
current. Unauthenticated, module-only, unknown-field and stale-revision
hide requests were refused. Exact hide retry returned the prior result.

Clean B cut A's device delegates, repaired its line, listed the hidden marker
and restored that entry with an offline owner act. The provider restarted;
exact restore retry returned the same signed outcome. B and the independent
grantee replacement each enrolled generation-three devices and reopened the
same 1,140 original bytes into mode-0600 local files with `recovery-only`
custody. Their output SHA-256 was
`8227ad9d350dda2fbab9c2050f28619ea6a5b2d8034bc4dc0e1b759ad9735cd2`.
The old owner and grantee devices were refused before delegation expiry.
The grantee replacement used its own recovered provider snapshot, without
copying the earlier profile or importing the pointer again.

The private collection
`fed-crypto/p104-m2-joined-retention-fresh/scoped-evidence/manifest.sha256`
has SHA-256 `3a15310966bacf7df7ecfe0bbabd611d430d5674f6c518b96db811e125a453e0`.
Five members passed checksum verification. The first composed diagnostic
stopped in a harness selector because the normal worker omits an explicit
version for its first entry; that selector was corrected before the successful
diagnostic and fresh pass. No product source changed in this slice. The fresh
case did not saturate the recovery line or remove an accepted head blob.
It does not qualify the remaining M2 matrix or production admission.

### Joined quota, tombstone and head-loss readback (2026-12-02) {#p104-joined-gap-readback}

A separate fresh isolated pass joined the ordinary Messaging worker, owner A,
independent grantee C and remote Agora in one history. The worker wrote the
original recording with both recoverable wraps. A hid that exact entry; C's
read received `recording-recipient` and created no local output. A then filled
the owner's six-version line. A seventh ordinary publication returned 503
without adding an acceptance. With Agora stopped, the fixture removed only
the ciphertext blob of accepted head six. The signed acceptance, predecessor,
digest and five older blobs remained.

Clean B cut A's delegates, observed head six as unavailable and selected the
readable version-two base. It committed owner repair seven against the exact
accepted head and installed the repaired Vault. B restored the tombstone by
an owner act. After provider restart and replacement enrollment, B and C's
separately recovered generation-three device opened identical 1,140 original
bytes into mode-0600 local files, each with `recovery-only` custody. Their
SHA-256 was
`53d27f5a76adabefe3754778aab8f8216d68673baf4b4ecc822d0088c333ab1f`.
The old owner and grantee reads were refused before their delegations expired.
B also received `recording-writer-scope` when it tried to activate A's old
signed writer admission. A's old delete attempt after the cut and restart
returned 503 without a positive effect; this response alone does not prove a
typed authorization refusal at provider admission.

The private collection
`fed-crypto/p104-m2-joined-gap-fresh/scoped-evidence/manifest.sha256` has
SHA-256 `b28ecac4e77db759105059cbf54bc59ae396a926b6a6a6d1f1a569d88f171213`.
Its five members passed checksum verification. The source and binary hashes
were pinned before the fresh run. The second diagnostic stopped at the operator rearm data-directory
ownership guard; an explicit in-container mount metadata preflight preceded
the successful next diagnostic and fresh pass. No product code changed
in this slice. This case did not inject a signed participant revocation or
later roster restriction; the [separate physical gap case](#p104-accepted-head-payload-loss)
covers those facts. The complete M2 fault matrix, direct authorization
refusals for every old-device operation and production admission remain open.

### Fresh signed-restriction head-loss retest (2026-12-02) {#p104-head-loss-retest-20261202}

A diagnostic and a separate fresh isolated pass repeated the full accepted-head
blob-loss case on the corrected Agora runtime. The ordinary Messaging worker
stored the original recording. A then published later recipient-roster facts and
an offline signed `participant/dh` revocation. Six ordinary versions filled the
owner line; the seventh ordinary write added no acceptance. With Agora stopped,
the fixture removed only the ciphertext blob for accepted head six. The signed
acceptance and five older blobs remained.

Clean B cut A's delegates, observed head six as unavailable and selected readable
version two. It authenticated the exact revocation in version five, retained one
narrowing roster fact and required fresh approval for two later grants. Incomplete
history refused participant successor issuance. One reserved owner CAS repaired
version seven against the exact accepted head; its retry returned the same receipt.
After provider restart and generation-three enrollment, B opened the original
1,140 bytes into a mode-0600 local file with `recovery-only` custody. The opened
bytes have SHA-256 `4b4421a41c918af8a1af1e2e46f7e794c5204b22a7ab5b6859dee36fc8c9606c`.
The old device was refused before its delegation expired. Participant activation
returned `activation-candidate-missing`; both the stale and replacement recording
writer intents returned `recording-writer-scope`, and the ordinary Messaging worker
created no new external effect.

A separate Rust 1.88 regression used an unexpired, signed old-device passport. The
Agora store denied PUT, LIST, version listing, GET and DELETE before and after a
store restart, without adding a Vault entry; new passport issuance was also
refused. All 33 Agora library tests passed. This proves store-level authorization
ordering; the old-device HTTP operation matrix is still open. The private
six-member collection at
`fed-crypto/p104-signed-restrictions-gap-retest-fresh/scoped-evidence/manifest.sha256`
has SHA-256 `6488c63393b7cf2622b46b7e8f7e292987a2fedfa930677a72b5e14748d8724f`.
The fresh run pinned the runtime binaries and fixture scripts beforehand. A
further test-only edit during the run added the post-restart and no-effect
assertions and was rerun; production runtime source did not change. The incident
protection facts remain synthetic. Positive activation with complete history,
the combined tombstone/grantee/revocation fault matrix, HTTP admission and
production qualification remain open.

### Joined grantee, tombstone and signed-restriction head-loss readback (2026-12-02) {#p104-fully-joined-m2-fault}

A diagnostic and a separate fresh isolated pass put the previously separate M2
faults in one ordinary provider history. Messaging stored a recording with owner
and independent grantee wraps. The grantee opened the exact original bytes through
its own read-only line. A hid the recording; the grantee's current read returned
`recording-recipient` without local output. A then published two signed roster
revisions, including one narrowing, and issued an offline signed
`participant/dh` revocation. Ordinary publication accepted versions five and six;
a seventh ordinary write added no acceptance. With Agora stopped, the fixture
removed only the ciphertext blob of accepted head six, retaining its signed
acceptance and all five older blobs.

Clean B cut A's delegates and, with synthetic incident-protection observations,
selected readable version two. It authenticated the exact revocation in version
five, identified one narrowing roster and required fresh approval for two later
grants. Incomplete history withheld the writer floor. B repaired head seven by
one reserved owner CAS, verified an exact retry, installed the repaired Vault and
restored A's tombstone by an owner act after provider restart. B and the
independent grantee replacement opened identical 1,140 original bytes into
mode-0600 local files with `recovery-only` custody. Their SHA-256 was
`c54b5b895ce82cde60e5fe57ed0c7c2381bc54bab631a28cb3a6f5b75ba6db12`.
The signed revocation was authenticated before and after repair. Participant
activation returned `activation-candidate-missing`, and B's stale writer intent
returned `recording-writer-scope`. The old grantee device was refused before its
delegation expired.

The private three-member collection at
`fed-crypto/p104-m2-joined-restrictions-gap-fresh/scoped-evidence/manifest.sha256`
has SHA-256 `dd631ec5a411983e92fb70ed5b459ed8329ec06b65627e7de0541728ac4aeabe`.
All checksums and a privacy scan passed. Its provenance pins the source scripts,
three runtime binaries, fixture signer and container image. Preliminary
fixture composition attempts remained diagnostic. The successful diagnostic
resumed from version four; the fresh pass repeated the full sequence from empty
profiles. The old A's post-cut DELETE returned HTTP 503 with no positive effect;
it does not establish a typed runtime authorization refusal. The store-level
five-action refusal remains separate evidence. A targeted Rust 1.88 process
test also passed all five old-passport operations (PUT, list, list-versions,
GET and delete) over the private TLS channel after provider restart. Each
received no complete response; the store-level assertions establish the
authorization refusal, while the transport result alone remains ambiguous.
Incident protection observations are synthetic. Direct HTTP admission for every
old-device operation and the remaining M2 production gates are open.

### Complete-history participant successor after A's cut (2026-12-02) {#p104-complete-history-successor}

A separate diagnostic and fresh isolated pass kept the accepted head blob. In
one ordinary history, Messaging stored a recording at independent Agora, an
authorized grantee opened it, A hid it, changed the recipient roster twice,
signed a `participant/dh` revocation while Agora was unavailable, and published
that fact before filling its six-version ordinary quota. Clean B cut A's
delegations and reviewed the complete authenticated history: head six was
readable, base two was selected, one roster narrowing was retained, and two
later positive grants still required approval. The review returned the exact
generation-one predecessor. B committed a reserved repair at version seven and
repeated the same repair without another version or capacity charge.

Activation before B enrolled its own device was refused. After enrollment and
provider restart, the stopped CLI activated only the index-two participant
successor against the confirmed version-seven head. B and an independent
grantee replacement each recovered the original 1,140 bytes into mode-0600
local files with `recovery-only` custody. The previous writer admission received
`recording-writer-history-conflict`; no new writer was installed. An old A DELETE
returned HTTP 503 with no positive effect, which does not establish a typed
HTTP admission denial.

The private four-file collection at
`fed-crypto/p104-m1-joined-complete-history-fresh/scoped-evidence/manifest.sha256`
has SHA-256 `48532282ee383c09c005b514781bbe93b7e60cde2ae174a50842ae410da566ec`.
All three selected members passed checksum verification and the path and
secret-string scan. The source scripts, three runtime binaries, fixture tools
and container image were pinned before the fresh run. The binary source ancestor
is Node `bd67432eb`; subsequent Node changes through this checkpoint affect
tests and documentation, not the production runtime used here. Protection
observations were synthetic. This scoped result establishes the positive
successor control with complete history. A new live write through the Agora
consumer, direct old-device HTTP admission, production protection evidence and
the remaining M1/M2 qualification gates stay open.

### First live Agora write after recovered successor (2026-12-02) {#p104-successor-live-agora-write}

The first diagnostic reached B's delegated publication but received an
unknown outcome after the owner line had spent its six admitted ordinary
versions. A proposed control with more room had accidentally changed an
unused admission helper: the actual owner line still admitted six. A corrected
control admitted eight ordinary versions and completed. This supports quota as
the reason for that particular refusal; a network-level `outcome-unknown`
alone did not establish the provider's internal refusal class. The lifetime
ordinary version budget remains a separate capacity decision before sustained
production use.

A separate fresh pass started with empty profiles and a readable accepted head.
It repeated the signed offline `participant/dh` revocation, roster restrictions,
delegated tombstone, A's cut, version-two base review and reserved repair seven.
B enrolled generation-three device keys, activated the index-two participant
successor only after confirmation and provider restart, then staged a replacement
recording writer. Its ordinary publication was accepted as version eight.
The normal Messaging worker stored a **new, distinct** recording at independent
Agora; B published the resulting catalog as version nine and opened the exact
1,158 source bytes into a mode-0600 local file. B and an independent grantee
replacement still opened the original 1,140 bytes with `recovery-only` custody.
The old writer intent remained refused by `recording-writer-history-conflict`.

The private four-file scoped collection at
`fed-crypto/p104-m2-successor-live-write-fresh/scoped-evidence/manifest.sha256`
has SHA-256 `3449a7a52fa91efeff9ae299dc7377b346f2206b04f22950dabeedab67d253a8`.
All three selected members passed checksum verification and the path and
secret-string scan. The Python and run scripts, three runtime binaries and
container image were pinned before execution. The local fixture helpers were
not independently pinned in this continuation, so this is not a formal
qualification recipe. The runtime binary source is Node `bd67432eb`;
later Node changes through this checkpoint affect only a process test and ledger
documents. The fresh script used a stale container cleanup label; its five
exactly labeled containers and network were inspected and removed after the
successful run. Protection observations remain synthetic. Direct HTTP admission
for all old-device operations, a renewed A-to-B quota campaign, production
protection and the remaining M1/M2 qualification gates remain open.

### Provider-local ordinary quota increase (2026-12-02) {#p104-ordinary-quota-increase}

The first successor live-write pass consumed all eight ordinary version slots.
Agora now has a stopped-provider `increase-capacity` action with a closed local
request, an immutable capacity fact and one SQLite transaction that charges
aggregate capacity and raises only the ordinary byte and version limits. The
OS-local operator lease is the authority for this action; neither a Vault
passport nor a line writer can call it through the network. The data head,
delegations and owner repair reserve remain unchanged. Exact replay returns
the first fact without a second charge, including after a later ordinary write.
Conflicting operation ids, stale limits, a decrease and exhausted aggregate
capacity refuse. Schema v8 stores install the v9 fact table on reopen.

The Lean model checks the quota transition, retry and unchanged authority.
Rust 1.88 passed the 36 recovery-line library tests, including a full-quota
write after increase, old-writer refusal after cut, budget refusal, restart and
v8-to-v9 migration; the Agora binary passed 240 tests. The isolated Agora
process test then exercised the stopped-provider command, exact replay and a
changed request under the same operation id. This is scoped component and
process evidence. The refreshed A→B continuation is recorded below. Physical
snapshot storage, a future provider aggregate-budget migration, direct
old-device HTTP admission and production qualification remain separate gates.

### Fresh capacity continuation (2026-12-02) {#p104-capacity-renewal-fresh}

A fresh, separately pinned A→B capacity continuation then passed after a
successful diagnostic run. Its first diagnostic candidate stopped on a fixture
mistake: it expected a second denial before consent even though the first
recording had already established the durable relationship. The corrected
candidate reran from empty profiles before the fresh run.

The fresh run pinned Node `7805abe93`, Orbidocs `223ff709`, 26 fixture files,
three Linux runtime binaries and the container image before execution. Only
Agora had changed since the daemon and Messaging binaries were built. B selected
readable base two, repaired at version seven, activated its index-two successor
after enrollment and published catalogs eight and nine. At the exhausted
ordinary limit of eight versions, the stopped provider accepted a local increase
to ten versions and 1,310,720 ordinary bytes. The one aggregate charge was
274,432 bytes; replaying the same operation returned the same fact without a
second charge. After provider and B restart, the ordinary Messaging worker
stored a different 1,158-byte recording. B published version ten and opened
its exact bytes into a mode-0600 file. B and the independent grantee replacement
also opened identical 1,140-byte historical content. The old writer intent
remained refused by `recording-writer-history-conflict`. The former A obtained
no positive DELETE result after the cut and provider restart; its HTTP 503 is
not evidence of a typed private-ingress denial.

The private minimized collection at
`fed-crypto/p104-m2-capacity-renewal-fresh/scoped-evidence/manifest.sha256`
has SHA-256 `7baee6858f21bbc2c9c8156d381308f55c0176ded0008a903f25d09e00992646`.
All four selected members passed checksum verification and the path and secret
string scan. The evidence collector's first version compared the contract's
base64url SHA-256 with local hex; a separate corrected collector completed after
the run and both collector hashes are recorded in the provenance. This run kept
the accepted head blob, used synthetic incident protection and did not prove
production admission or complete M2 qualification. Physical snapshot storage,
aggregate provider-budget migration, direct old-device HTTP admission and
production qualification remain separate gates.

### Typed private-ingress refusal after device cut (2026-12-02) {#p104-private-ingress-refusal}

The provider now returns a complete, reserved zero-length response over
the pinned private TLS connection when its ingress rejects a request
before the requested effect. The client reports `Denied`; incomplete
responses and failures after a possible effect still report
`OutcomeUnknown`. A Rust 1.88 process test cut A's delegates, restarted
the normal Agora service, and checked that A's still-valid passport
received `Denied` for PUT, LIST, version listing, GET and DELETE, as
well as for passport renewal. B selected an older readable Vault base,
repaired the accepted head and opened the historical snapshot. A later
retry with the old passport remained denied after a further provider
restart. The transport unit test also rejects a truncated two-length
refusal as an incomplete exchange. The local operator DELETE route maps
the typed private denial to HTTP 403; the
[fresh head-loss retake](#p104-typed-http-head-loss-retake) exercises that
route. The remaining M2 matrix is still open. This refusal is
TLS-authenticated only and is not portable evidence of provider state.

**Grantee refusal after provider restart (2026-12-03, Node `2fa80a834`).**
The same normal-Agora process test now cuts the independent grantee's
device, restarts the provider while the old passport is still valid, and
requires typed `Denied` for passport renewal, LIST and GET with that
credential. The replacement grantee then reads its retained older base
and repairs its line through the restarted provider. The focused offline
Linux run passed (1 test, Rust 1.94.1); this is a regression check, not
the remaining fresh M2 qualification or portable provider-state evidence.

**Recording route boundary (2026-12-03).** The daemon exposes
module-authenticated PREPARE and SUBMIT and an operator-authenticated DELETE.
PREPARE retains a local candidate; provider PUT first becomes possible at
SUBMIT. The separate [prepared-submit pass](#p104-prepared-submit-after-cut)
refused first disclosure from cut A, and the
[head-loss retake](#p104-typed-http-head-loss-retake) exercised the operator
DELETE route. Provider PUT, LIST, version listing, GET and DELETE use the
private Agora ingress, not additional daemon HTTP routes. The process test
covers those five operations and passport renewal after provider restart;
the remaining gate is one fresh joined M2 campaign at the installed surfaces.

### Fresh typed-HTTP head-loss retake (2026-12-02) {#p104-typed-http-head-loss-retake}

A separate fresh isolated run combined the private transport change with the
previously separate storage and authorization faults. Ordinary Messaging
stored one recording for its owner and an independent read-only grantee.
A hid it, published a narrowed roster and a signed participant key
revocation, then filled its six-version ordinary line. With Agora stopped,
the fixture removed only the ciphertext blob for accepted head six;
the signed acceptance and versions one through five remained. Clean B cut
both A delegations. After provider restart, A's local operator DELETE,
using its still-in-window passport, returned HTTP 403
`recording-delete-authority` without a positive delete result.

B reviewed head six as unreadable, selected version two as the content
base, authenticated the exact revocation from version five and kept one
roster narrowing. Two later positive grants remained pending approval.
One reserved owner CAS repaired head seven and retained the signed
revocation. The owner and independently enrolled grantee each opened
the same original 1,140 bytes into mode-0600 local files with
`recovery-only` custody; SHA-256 was
`13a7341e8b5020b6fdc276fe40ae34d5089fd247b55d4a28d1765e68dee73a3e`.
Participant activation returned `activation-candidate-missing`, and the
stale recording writer returned `recording-writer-scope` with no live
write. The old grantee device was also denied before its delegation
expired. All steps, including the HTTP refusal, passed in one run
from empty profiles at Node `f249541d0` and Orbidocs `c6d0b9f5`.

The private 13-member collection
`fed-crypto/p104-m2-typed-head-loss-v3-fresh/scoped-evidence/manifest.sha256`
has SHA-256 `c6cb4f88e6571b180ce782e043114cad6506d3a33033b301d51a3159f958185f`.
The first two diagnostic candidates exposed stale fixture expectations
for the ordinary version limit and the refusal class; both were corrected
before this fresh run. The incident-protection observations remain
synthetic. This result proves the joined isolated path and one local HTTP
DELETE refusal. A separate current-source process test in
`node:agora-service/tests/private_recovery_host.rs` checks the old,
still-valid passport against private TLS PUT, list, list-versions, GET,
delete and renewal after device cut and provider restart; each returns
the typed `Denied` result. That provider ingress matrix is covered at
the process boundary. Other daemon host routes and production admission
remain open.

### Local recording-submit denial provenance (2026-12-02) {#p104-recording-submit-denial}

The local V2 submit-result contract now reports a complete pre-effect
private provider refusal as `provider-denied`. Other transport or local
index failures remain `provider-unavailable`. Messaging records the
denial reason but keeps `outcome-unknown` after a prior ambiguous PUT;
the new refusal cannot settle that earlier possible effect. Targeted
Rust 1.88 endpoint and Messaging retry tests passed. The canonical
schema and Node mirror agree, and the Orbidocs schema validation passed.
This component result does not replace the hosted old-device matrix or
production admission.

### Current-source full head-loss retake (2026-12-02) {#p104-current-head-loss-retake}

A fresh isolated run from empty profiles repeated the complete joined path at
Node `576c794886` and Orbidocs `f191338f`. The daemon and Messaging binaries
were rebuilt from that Node revision with `CARGO_INCREMENTAL=0`; the Agora
binary had the same digest as the earlier successful run because its source
had not changed. The ordinary Messaging worker stored a recording for the owner
and an independent read-only grantee at remote Agora. A hid it, published a
narrowed roster and signed participant revocation, then filled the six-version
ordinary line. With Agora stopped, the fixture removed only the ciphertext
blob of accepted head six. Signed acceptance and versions one through five
remained readable.

Clean B cut both device delegations. After provider restart, A's still-valid
passport received HTTP 403 `recording-delete-authority` on the ordinary local
DELETE path. B saw head six as unreadable, selected version two as the data
base, carried the exact signed revocation from version five and one roster
narrowing, and left two later positive grants pending approval. One reserved
owner CAS repaired head seven. After another provider restart, owner and
independent grantee each recovered the same original 1,140 bytes into local
mode-0600 files with `recovery-only` custody. The source bytes have SHA-256
`0f757ab7bc401a2212a52080e584e63f39445ec9ef74116c95c189dc48e0923d`.
The old grantee device was denied before delegation expiry. B's attempted
participant activation returned `activation-candidate-missing`; its stale
recording writer returned `recording-writer-scope` without a new live write.

The private 13-member collection
`fed-crypto/p104-m2-head-loss-fixed-agora-20261202/scoped-evidence/manifest.sha256`
has SHA-256 `98e9587820814bf85c45540faadc8bd3a2c83b8016a74579165feb98f4ac5ba6`;
all 13 members passed readback. The incident-protection observations are
synthetic. This repeats the isolated recovery and live-refusal result on the
current source; it does not qualify production admission or the remaining
old-device HTTP matrix.

### Clean-source Agora head-loss continuation (2026-12-03) {#p104-clean-source-head-loss-continuation}

A new isolated run pinned Node `2fa80a834`, Orbidocs `363346f3`, the
container image, all 27 campaign files and three normal runtime binaries
built from that Node revision with `CARGO_INCREMENTAL=0` and dev debug
information disabled. Its first candidate stopped before the recovery
scenario because the copied `offline-fixture/owner.json` conflicted with
fresh participant creation. A separate candidate with an empty fixture
directory passed from new profiles; no state from the failed candidate was
reused.

Ordinary Messaging stored the owner-and-grantee recording at independent
Agora. A hid it, published a signed key revocation and filled the ordinary
line. The stopped-provider fault removed only the blob of accepted head six.
Clean B cut A's two delegates; after provider restart, A's still-valid
credential received the local operator DELETE 403. B selected readable base
two, carried the signed narrowing and revocation, repaired head seven and
opened the original 1,140 bytes. A separate grantee replacement opened the
same bytes through its own restored authority. The old writer and B's
unproved participant activation remained refused. The source bytes have
SHA-256 `4cd896703c3dac8cd32487cde3377e1b0d53d18b80957ec41a59b7799c3e0447`.

The private 13-member collection at
`fed-crypto/p104-m2-joined-current-retry-20261203/scoped-evidence/manifest.sha256`
has SHA-256 `32a791f58b64e17bf8a0ec87b335801b20ddf64a3db052160be8a7b24a7bbe11`.
All members passed independent checksum readback and the selected-file
privacy scan. This is a fresh current-source diagnostic with synthetic
incident-protection observations, not the complete M2 qualification,
production admission or a historical recoverable V1 fixture.

### Complete-history Agora successor and live write (2026-12-03) {#p104-complete-history-successor-live-write}

A separate isolated run pinned clean worktrees Node `900517d9e` and
Orbidocs `c0a87d95`, three normal Linux binaries built from Node
`2fa80a834` without incremental compilation, the container image and all
27 campaign inputs. The first attempts exposed fixture errors: Docker's
macOS bind-root UID mapping, noncanonical paths rejected by the source and
SQLite `NOFOLLOW` checks, an accidentally duplicated A daemon and the
ordinary line quota. Each correction was confined to the acceptance harness;
the successful run started from empty profiles with one A daemon and a
stopped-provider, idempotent quota increase before B's first new write.

Ordinary Messaging stored the original owner-and-grantee recording at an
independent Agora. A hid it and filled its six-version ordinary quota. B cut
both of A's delegates, selected readable base two, repaired head seven from
the reserved owner lane, confirmed its own device generation three and
activated only the participant successor at key index two. The provider
increased the owner's ordinary limit from six to ten versions and from 1 MiB
to 1.25 MiB. B published its successor writer catalog as version eight; its
ordinary Messaging worker stored a **different** recording and backed up
version nine. After provider restart, B and a clean, independent grantee
replacement each recovered the original 1,140 bytes into mode-0600 local
files; the original has SHA-256
`d463532f09f9c2d6861f844498db6e515a0e166ee011e3b9057ec5af093b5896`.
The old A credential received HTTP 403 for DELETE, its stopped-profile
remote read was refused, and the old grantee delegate was refused.

The private 19-member collection at
`fed-crypto/p104-m2-successor-quota-20261203/scoped-evidence/manifest.sha256`
has SHA-256 `58f0e8a8d053c3c940b48779b9a6fe2680a0527f5e8d595d604c93a448daff47`.
All members passed checksum readback and the selected-file secret scan;
profiles and credentials were excluded. This is a complete-history
**diagnostic** with synthetic incident-protection observations, not the
fresh M2 qualification or production admission. The separate head-loss
campaign above remains the negative live-activation result. No authentic
historical recoverable `agora-vault-entry.v1` X25519 wrap or KDF/AAD contract
has been located, so the historical V1 gate remains conditional.

### Agora exact PUT replay and retained bytes (2026-12-03) {#p104-agora-put-replay-retained-bytes}

A provider review found that an exact PUT retry checked only the stored
digest column. A damaged entry blob could therefore produce a positive
replay receipt, although a later GET would reject it. Agora now compares
the retained bytes with the retried attachment in the same writer
transaction before returning the original acceptance. A different digest
still conflicts; an exact digest with damaged bytes fails as corrupt.
The focused regression covers all three outcomes. With a canonical
acceptance `TMPDIR` on macOS, Rust 1.88 passed all 37 Agora library tests
and the normal private-provider recovery process test. This is a store
integrity correction, not a new historical V1 fixture or M2 qualification.

### Current-source M2 retake (2026-12-03) {#p104-m2-current-retake}

A fresh empty-profile run pinned Node `efe2c6e128` and Orbidocs
`bfb915c357`, including the exact PUT retry correction. The three Linux
runtime binaries were rebuilt offline with incremental compilation disabled
and Cargo `debuginfo=0`. Ordinary Messaging on A stored the first recording
at an independent Agora; the owner and an independent grantee recovered
identical original bytes. A then hid the recording and exhausted its
ordinary version quota. Clean B cut both device delegations. After provider
restart, A's still-valid credential received HTTP 403 for ordinary DELETE.
B reviewed the complete six-version history, repaired from version two
through reserved version seven, restored the recording and activated only
the confirmed participant successor at key index two. Ordinary Messaging
on B stored a distinct recording, with catalog versions eight and nine.
The original owner and a replacement grantee both recovered the same
1,140 bytes (SHA-256
`572a0adec65554e3d5f8bf5f1eca9de4d1d8fdc85d42337767aba415537dfc5b`).

The private 20-member collection at
`fed-crypto/p104-m2-current-full-20261203/scoped-evidence/manifest.sha256`
has SHA-256
`c2e094bb6a66b438ee8386e14adab361e2247e6788ec21f812d242d535222b48`.
All members passed readback; profiles and credentials were excluded.
This is a current-source **diagnostic** with synthetic incident-protection
observations. It does not combine the separate head-blob-loss case or
qualify the full M2 matrix or production admission. No authentic
historical recoverable V1 wrap or exact KDF/AAD contract was found.

### Fresh paired M2 current-source diagnostics (2026-12-03) {#p104-m2-fresh-paired-diagnostics}

Two separate empty-profile runs pinned Node `5a5468157` and Orbidocs
`2cdebfa4`, one offline Linux image and the same three runtime binaries.
Incremental Cargo compilation was disabled. The full-history cell used
ordinary Messaging on A and B, an independent Agora and a separate grantee.
After A hid the original recording and exhausted its ordinary quota, clean B
cut both device delegations. A still had an unexpired credential, but its
DELETE after provider restart returned HTTP 403. B repaired the history,
activated only the confirmed `participant/dh` successor at key index two,
published catalog versions eight and nine, and the replacement grantee
opened the original 1,140 bytes. The private 20-member collection is
`fed-crypto/p104-m2-qual-full-20261203/scoped-evidence/manifest.sha256`
(SHA-256 `222b11aaafbda8d22e1b95863673b5591b810a160f87e0db43c6334a24d888ca`).

The independently fresh head-loss cell kept the signed version-six head but
removed only its ciphertext blob. Clean B selected readable base two, carried
one signed narrowing fact and two later grants as pending, then repaired to
version seven. The historical owner and replacement grantee opened the exact
original, while the stale live writer was refused with
`recording-writer-scope` and participant activation returned
`activation-candidate-missing`. A's unexpired credential again received HTTP
403 after cut and provider restart. Its private 15-member collection is
`fed-crypto/p104-m2-qual-gap-20261203/scoped-evidence/manifest.sha256`
(SHA-256 `81eb81de96077b5862ae6dca66129a4176391b01922229324a142997d3c0b1ae`).
Both manifests passed independent member readback; profiles, credentials and
recovery bundles were excluded. These are fresh pinned **diagnostics** using
fixture incident-protection observations. Production-profile admission,
retention boundaries and the remaining M2 fault matrix still require their
own qualification. The missing authentic recoverable V1 X25519 wrap and
KDF/AAD contract remain a conditional historical gate.

### Fresh M2 admission and retention controls (2026-12-03) {#p104-m2-fresh-admission-retention}

Four additional empty-profile cells used the same exact Linux binaries as the
[paired recovery diagnostics](#p104-m2-fresh-paired-diagnostics). The runtime
source remains Node `5a5468157` and Orbidocs `2cdebfa4`; the intervening
commits `2a74b900f` and `3b2f60a1` changed only the two trackers. Each cell
verified its copied fixture files, binary hashes and source delta before and
after the run. The selected private manifests passed independent readback:

| Cell | Observed boundary | Selected manifest SHA-256 |
|---|---|---|
| `p104-m2-qual-prod-20261203` | In a non-default isolated federation, missing, wrong-root and wrong-federation pins returned HTTP 403 before parsing; the matching pin reached the HTTP 422 parser control. | `ed3d9e7aed8fa99271dfea51f11eee2cf04a91198e1f121f28c9887eb8753023` (10/10) |
| `p104-m2-qual-default-20261203` | `orbiplex-main` refused the normal PREPARE capability with HTTP 403 even under a matching protected pin. | `7ef6813326839cdcaf13e7ade7013602db79d25c163e87d75203cbe97bd330f2` (10/10) |
| `p104-m2-qual-valid-20261203` | A valid signed V2 preparation retried to identical bytes. Without the pin, PREPARE returned HTTP 403 and first-disclosure SUBMIT was withheld before and after restart, leaving one provider entry. Readmission stored the prepared second entry; a separate read-only SQLite check authenticated both exact encoded byte strings against their digests. | `31872c8e3606a95e9c031d62ae773064708c1c5e9651e8a694fa3c8dc3d71b7f` (13/13) |
| `p104-m2-qual-retention-20261203` | Three ordinary Messaging writes, no stored mnemonic on A or B, and a 100-second window: owner extension by 27 seconds, restore after the original deadline and six seconds before the extended one, early finalization, automatic expiry, terminal refusal after restart and exact 1,140-byte local readback. Entry count fell 3→2→1 and charge 23,392→19,676→15,968 bytes. | `cda6cb21ac8ea513261014081cfde9e70d26b8abe24edec763218ee9eb6edb49` (17/17) |

Each manifest is at
`fed-crypto/<cell>/scoped-evidence/manifest.sha256` in the private
acceptance namespace. Profiles, credentials and recovery bundles were not
selected. The retention launcher was corrected before the run to create its
own `TMPDIR`; its new hash is in that cell's input manifest. These scoped
results use synthetic incident-protection observations and a synthetic
signed root. They do not prove a deployed production profile, post-restore
admission across all paths, provider replica pruning or the complete M2
fault matrix. P104-004 and P104-006 remain in progress.

### Provider SQLite mode readback (2026-12-03) {#p104-provider-sqlite-mode-readback}

Agora now reads back foreign key enforcement, DELETE journal mode, FULL
synchronization and secure deletion before taking the private recovery database
into use. Both initialization and runtime reopen use the same check. A regression
test starts from a real reopened store and verifies refusal for each setting
independently. The Agora library passed all 38 tests on Rust 1.88.
This checkpoint covers the primary database connection. Managed backup and
replica disposition still requires inventory, deadlines and disposal readback
for those copies. See [S008](../60-solutions/008-agora/008-agora.md#private-vault-retention).

### Managed Agora copy model (2026-12-03) {#p104-managed-agora-copy-model}

[S008 defines the managed-copy design](../60-solutions/008-agora/008-agora.md#private-provider-managed-copy-disposition).
The Lean model in `node:identity/lean/ProviderCopyRetention.lean` checks
one exact copy from reservation through verified disposal. Pending removal
withholds historical readback, including across replay and restart. Quota
release requires durable absence for the exact copy, backend and removal
revision. The model assumes a current primary, serialized publication and
verified backend readback. Lean 4.19.0 checked all five theorems with only
standard axioms. The storage adapter, interruption tests and qualification of
actual copies were pending at the model checkpoint.

### Managed Agora copies through provider restart (2026-12-03) {#p104-managed-agora-copy-runtime}

Agora now binds an optional filesystem copy store to its primary inventory.
The stopped provider operator can retain an exact accepted line or Vault
version. The ordinary owner history reader can use a retained line copy
while the primary acceptance and authority remain current. A store test
removed the primary blob, read the exact bytes before the deadline and
withheld them at expiry. It verified that the protected owner base and head
survived. A failed quota update left disposal pending after the file had
gone. Restart verified absence and released its payload charge once.
Another test confirmed that one failed object did not block a later one.

The normal provider process stored three exact copies and retried without
an additional charge. An unavailable backend at recording finalization
left its copy present and charged. After the provider restarted with the
same enrolled backend, the sweeper verified absence and released only
that payload charge. The other recording copy and repaired line base
remained present. The terminal marker refused the old copy request and
ordinary GET returned no payload for the finalized recording.

Rust 1.88 passed 42 library and 3 process and vector tests. The private
six-member collection
`fed-crypto/p104-m2-managed-copies-20261203/scoped-evidence/manifest.sha256`
passed independent readback (SHA-256
`2c5012ed9e5ff47674e477f3fa93a06b255572184583ca28ead20246286be857`).
This establishes managed filesystem entry disposition on the tested host.
Physical media and external backups have separate custody. Vault GET still
uses the primary. The fully joined M2 campaign and production admission
remain open.

### Authorized Vault read from a managed copy (2026-12-03) {#p104-managed-vault-read}

The provider now accepts exact managed copy bytes on the ordinary Vault GET
path. It checks the current passport, grant, marker and primary acceptance
before using the enrolled store. A normal Agora process test damaged just the
accepted primary payload of recording version two. The successor owner and
replacement grantee read the exact bytes under their own current authority.
With the backend marker unavailable, the indexed owner read could not verify
the version chain and emitted no plaintext. It opened the exact source at
version three after the backend returned and Agora restarted. The terminal
marker still withheld a different finalized recording. Rust 1.88 passed
42 library and 3 process and vector tests. This is a focused process test.
The fresh joined campaign and production admission remain open.

### Joined Agora managed-copy recovery (2026-12-03) {#p104-m2-joined-managed-copy-recovery}

Two isolated campaigns used the same Linux build from Node `45996c4d0`
and Orbidocs `e2ea6f92`. Ordinary Messaging stored the original signed
recording, an independent grantee used its own passport, and the provider
enrolled exact ciphertext copies of the recording and line version two.
Each campaign damaged only the original recording payload in primary
Vault storage, preserving its acceptance and exact enrolled copy.

With a readable head six, clean B cut A, selected base two and committed
reserved repair seven. Activation was refused before enrollment. After
enrollment and provider restart, B activated index two and Messaging stored
a distinct recording and backed up catalog nine. B and the replacement
grantee independently reopened the original 1,140 bytes. Finalizing the
distinct recording with its copy backend unavailable left the copy pending
and charged. The enrolled backend returned after restart, verified its
absence and released exactly 5,446 payload bytes. B again opened the
original from its intact copy. The first attempt stopped on the operator
CLI's private-directory check during exact copy replay. The successful
retake used empty profiles and checked mount ownership before a replay.

In the head-gap campaign, the stopped provider lost only the accepted
line head-six blob and had no enrolled copy of that version. B reviewed
the gap, recovered from exact base two and committed reserved repair seven.
The provider retained only version one of the original recording. B and
the replacement grantee recovered identical 1,140-byte plaintext locally.
B was refused activation before and after enrollment, and both its stale
and fresh writer requests were refused. Old A's unexpired DELETE received
HTTP 403 after provider restart in both campaigns.

The private manifest for `fed-crypto/p104-m2-current-managed-retry-20261203/scoped-evidence`
verified 53 members (SHA-256 `bb6283090d926538b3b9df3f0e41406a3ba8bd5777f8cf8ed7a6e0c7b73f1aa7`).
The `fed-crypto/p104-m2-current-managed-head-gap-20261203/scoped-evidence`
manifest verified nine members and its dependency on the same retained
runtime (SHA-256 `6c01255e1caaf2f83824c5170028aa322db384f42de28f65f5d363b0b7a25ccd`).
These are ordinary-loss diagnostics. The
[joined old-device method matrix](#p104-agora-joined-old-passport) was
repeated separately. Protected theft, deployment replicas and production
admission remain open.

### Current-source Agora replacement reader and managed-copy readback (2026-12-04) {#p104-m2-current-custody-readback}

Two fresh isolated runs pinned Node `45e18ffcc`, Orbidocs `90dabbbc`
and the same three ordinary Linux binaries. The first run recovered
1,140 original bytes on B, activated index two after provider restart
and stored a distinct recording through Messaging. C2 installed the
repaired history and confirmed device generation three. Its subsequent
local read refused with `p059-provider-device-custody` and produced no
output. In the read-only, network-free remount control, both names for the
same profile reached the later catalog stage. That control neither
contacted the provider nor produced plaintext.

The second run added a Linux guest readiness check on the mounted
custody directory, enrollment file and lock before invoking the ordinary
CLI once. C2's first usable sample was the seventh, after an
`EACCES` observation. C2 then opened the same 1,140 bytes as B. The old
grantee was refused with an unexpired delegation after provider restart.
B had repaired head seven from base two, activated only the confirmed
index two and backed up catalog nine after the new recording. The
provider completed the pending deletion of the control copy after
restart, released exactly 5,446 charged bytes and B again opened the
original. The readiness check was confined to the fixture. The exact
cause of the first run's refusal remains unconfirmed.

The private evidence store contains these verified manifests and control:

- `fed-crypto/p104-m2-joined-custody-20261204/scoped-evidence/manifest.sha256`
  covers 53 members. SHA-256 `ae524dbe135d675334372b9fa67eaf08b366e62221b24ec8bc41bbe783cd4e8e`.
- `fed-crypto/p104-m2-joined-q3a58jdb/incomplete-first-pass/manifest.sha256`
  covers 10 members. SHA-256 `e9897a8a38d7de454d55fb27ad08bea4993ac93fc184c3407a97af4ff48222ce`.
- `fed-crypto/p104-m2-joined-q3a58jdb/read-only-custody-control.json`
  SHA-256 `b7851ee807489c05153254ae21c9a8398765a128c57cc36cc4b1bd180f2c3529`.

This joins the ordinary owner-loss, writer, grantee and managed-copy
paths on current source. Protected theft, deployment replicas and
production admission remain open.

### Automatic expiry of managed Agora copies (2026-12-03) {#p104-agora-managed-clock-expiry}

A fresh isolated run reused the exact binaries from the
[joined recovery diagnostic](#p104-m2-joined-managed-copy-recovery).
Owner B repaired the line, restored the recording and activated only index
two. B and the replacement grantee recovered the same 1,140 original bytes.
Ordinary Messaging then stored a distinct recording under B's authority.

The provider applied the same 300-second window to line version two and
the soft-deleted distinct recording. The line's window began at durable
acceptance of its successor. The recording's window began at delegated
soft delete. Each reached `removal-pending` in the second of its cutoff.
The provider had no access to the enrolled copy backend and retained the
85,075-byte copy charge. Once the same backend returned and the provider
restarted, it verified both removals and released 61,919 line bytes plus
5,446 recording bytes. A second restart preserved the remaining 17,710-byte
charge, exact protected versions six, seven and nine, and the original
recording. Re-enrollment of expired copies, late restore and local read of
the expired recording were refused.

The two-member manifest in
`fed-crypto/p104-m2-managed-clock-expiry-collector-20261203/scoped-evidence`
passed readback (SHA-256
`292937dc74c998158bdea3e8f5681520c25e95136dbbd21d7fbf49ec6988d827`).
The collector verified the campaign input manifest and both dependency
collections. This checkpoint covers the enrolled file backend. Physical
erasure, deployment replicas and production qualification remain open.

### Release retake of managed-copy expiry (2026-12-10) {#p104-agora-release-managed-copy-expiry}

A fresh isolated run used the ordinary optimized Linux arm64 Daemon,
Messaging and Agora binaries from Node `7841578ca` and Orbidocs
`e3626949`. From a clean profile B cut A, reserved-repaired the line and
restored the original recording. The same still-valid A credentials
received HTTP 403 after Agora restarted. B then activated only the
confirmed index-two successor. Ordinary Messaging accepted one distinct
recording, and both B and the replacement grantee recovered the same
1,140 original bytes.

The independently observed 300-second cutoffs for the copied old line
version and the copied, soft-deleted new recording both reached
`removal-pending` in the cutoff second while the enrolled copy directory
was unavailable. The 85,090-byte charge stayed reserved. After the same
filesystem backend returned and Agora restarted, both copies reached
`disposal-verified` and the charge fell by exactly 67,380 bytes. A second
restart left 17,710 bytes charged and preserved exact versions six, seven
and nine. Late restore and re-enrollment were refused. B reopened the
original and recovered the same bytes after disposal.

The six-member archive
`fed-crypto/p104-m2-release-managed-expiry-joined.fkCIHXLu/scoped-evidence`
passed SHA-256 readback
`8092aa8ce13e679f25fa73763e48b0b4ab79628f52add67da01d137c537229cd`.
All current test inputs and executables matched their raw pins. Four
historical provisioning files matched their earlier manifest after
reversing only their recorded volume path rewrites in memory.

A native Rust 1.88 regression paused the actual filesystem writer after
syncing the staged file. Expiry on a separate SQLite connection could
not begin while the writer held its transaction. The writer returned an
interruption with exact staged bytes still present. After expiry and
reopen, re-publication was denied. Both file names were absent after
disposal and the payload charge was released once. All 46 Agora library tests passed. The
three-member regression archive
`fed-crypto/p104-staged-copy-finalization.B6LpHk6d/retained-regression`
passed SHA-256 readback
`98747b9657c5af6d33921f8c75421cc897c47558a6b0723d34c0c0fa0b2f7b4c`.
This covers one enrolled filesystem backend and the interruption at its
local file boundary. Other deployment copies, physical erasure, and the
full isolated qualification retain their own gates.

### Joined Agora denial of A's unexpired passport (2026-12-03) {#p104-agora-joined-old-passport}

A fresh ordinary-loss run used the retained Linux runtime from Node
`45996c4d0` and Orbidocs `e2ea6f92`. The isolated client used the exact
original A enrollment and the existing private Vault client API against
the pinned provider. Ordinary Messaging stored a visible control recording on
head six before the seventh line publication ran out of ordinary quota.
That publication added no acceptance. The still-current A passport then
allowed `LIST`, `LIST-VERSIONS`, `GET` and exact replay of the accepted PUT.

B cut both delegates. With the same unexpired passport, Agora returned an
authenticated denial for PUT replay, listing, version listing, GET and
DELETE before and after the provider restarted. It refused a fresh renewal
request signed by the same device in both phases. Independent provider
readback found the recording unchanged and visible, with unchanged Vault
entries, tombstones, charges and line version count. The ordinary A HTTP
DELETE also returned 403 after restart. Clean B restored the original,
activated index two and stored a new recording. B and the replacement
grantee each recovered the same 1,140 original bytes.

The 18-member private manifest in
`fed-crypto/p104-m2-joined-passport-probe-20261203/scoped-evidence`
passed readback (SHA-256
`13aa0363fe89fea22f2f8930dc40da0cda11737f17c74dcd6a9c067e8b716048`).
The rejected setup candidates were kept separate. An earlier diagnostic
attempted to create the control after a quota refusal. The provider had
made no new acceptance, while the client retained a pending CAS and
received an unknown outcome. PREPARE remained withheld. The positive
control runs before that deliberate refusal. The handling of definitive
pre-effect quota refusals remains a separate P104-004 item.

This scope covers the exact ordinary old-device private method matrix.
Protected-theft evidence, a current optimized family measurement, deployment
replicas and production admission remain open.

### Ordered model for definitive CAS refusal (2026-12-03) {#p104-cas-before-effect-model}

The [joined old-device diagnostic](#p104-agora-joined-old-passport)
showed that a new delegated append refused at full quota can leave A
with an exact pending write and no conclusive reply. Keeping that write
pending preserves the P059 retry and authority rules.

Node `5c51639f2` extends `SnapshotPublication.lean` with the ordering for
a definitive refusal of the first exchange. The prepared intent and an
in-flight marker are durable before transmission. An authenticated
before-effect refusal bound to that attempt can retire the pending write
while preserving the last confirmed publication. Restart before durable
settlement retains the exact pending bytes. A later refusal cannot
settle an earlier exchange whose outcome was unknown. The preserved
publication can support a new recording only with independently fresh
proof for the exact head, scope, authority generation and local catalog.
A refusal never supplies a provider receipt for the attempted write.

Lean 4.19 checked five theorems and 24 executable guards. The model
assumes the provider has classified the refusal before any append and
that the client can authenticate the exact exchange and durably order
its journal updates. The pinned transport and P059 publication journal
own those obligations. The retained cause capsule, with manifest SHA-256
`5d1ac4f2cd7dfe354a090ebbc30c9fb19a8bf9241c3f05b00430766256b4d765`,
checks the six accepted versions and the pending unaccepted seventh write
against the positive pre-refusal control. Its three members are under
`fed-crypto/p104-cas-refusal-model-20261203/cause/scoped-evidence`.

Node `180746abd` now emits the existing pinned-TLS refusal for an
authenticated delegated append whose quota check stops a new acceptance.
Rust 1.88 passed the native provider-process test, all 42 Agora library
tests and the transport framing test. The process test observed typed
`Denied`, unchanged head and acceptance count, exact accepted replay at
quota and reserved owner repair. The four-member manifest in
`fed-crypto/p104-cas-refusal-model-20261203/provider/scoped-evidence`
passed readback (SHA-256
`1a13f435cfe40ad9e2837217d896cdde903ad21752ae9535b352c6a3a65e6f8c`).
Node `e84fcec74` implements the authenticated delegated journal and the
[P059 refusal result](059-participant-and-nym-key-role-derivation.md#device-local-publication-journal).
The first complete refusal survives process restart. A retry denial after
an unknown exchange preserves the pending request for exact reconciliation.
A fresh signed head with the wrong digest cannot reuse the previous catalog.
A valid fresh head can do so after definitive settlement. Losing local operator
authority after the durable marker emits no append and leaves the exact
pending bytes. The review replaced two head queries with one under the
journal lock. The initial Rust run passed 33 tests and refused a renewal
fixture that provided only one head observation. The corrected Rust 1.88
run passed all 34 daemon recovery tests and 22 adjacent tests. Lean 4.19
rechecked the publication and recovery-line models.

The four-member native test manifest in
`fed-crypto/p104-cas-refusal-model-20261203/daemon-journal/scoped-evidence`
passed readback (SHA-256
`4433af542e869cfb7ad0a8a68949165564e0edbd388e1800e82615ce14464497`).
The fresh installed retake used Node `e84fcec74`, Orbidocs `bf3b7f21`
and an independent Agora on Linux. Daemon and Agora were built with Rust
1.94.1 in the development profile. The retained Messaging binary's
dependency closure excluded the changed runtime packages. The first
attempt stopped when the harness tried to reuse the baseline worker
report path. The correction gave each recording its own report, and the
retake used new profiles and a separate isolated network.

Six delegated writes filled the ordinary version quota. Publishing after
the confirmed version six returned HTTP 503 with
`p059-provider-publication-refused`. After daemon restart, with the
provider's TLS port closed, `resume` returned the identical refusal.
The provider restarted, then ordinary Messaging prepared and stored a
different recording. Independent SQLite readback matched the exact
5,454-byte encoded entry to its staged digest. The version-six digest,
six acceptances, ordinary charges and two reserved cut entries stayed
equal. The profile had no stored mnemonic.

The private manifest at
`fed-crypto/p104-cas-refusal-model-20261203/ordinary-retake/scoped-evidence/manifest.sha256`
passed 17/17 checksum readback (SHA-256
`49d829461ff1d3821abe79f70eb3f045aba1833bace9fa4e2e759f1d0b4d12d9`).
It retains the exact daemon and Agora binaries, assembly and source
pins, and checked observations.

The separate installed negative control reused those exact binaries with
fresh profiles and an opaque TCP relay inside the isolated provider.
The relay passed the predecessor query and the complete first version-seven
request. It discarded the provider response after the request crossed the
fixture byte gate. A returned the closed HTTP 503 `outcome-unknown` with
`retry: resume`. After restart, a complete replay over the pinned TLS
connection returned the same local result. The authenticated journal
retained the same confirmed version-six frame and exact pending frame
without a pending receipt. Agora kept all six acceptances, the same head,
ordinary charges and unused repair reserve.

A fresh independent head query still reached Agora. The ordinary PREPARE
route returned `recording-preparation-unavailable`. Messaging accepted a
different signed envelope, but its first preparation attempt was retryable
and left zero prepared rows, possible submit effects and stored entries.
The relay observed encrypted wire lengths and EOF. The typed quota refusal
was verified separately in the provider control.

The private manifest at
`fed-crypto/p104-cas-unknown-replay-tmpfs-python-20261203/scoped-evidence/manifest.sha256`
passed 12/12 checksum readback (SHA-256
`00931e70152d08e66e56636b9928c0f482935365505419cfb0eea3857bde1f73`).
It retains the phase observations, three setup failure summaries, exact
sources and digests of the earlier retained runtime dependencies.
The optimized family budget and production qualification remain open.

### A recording across two accepted versions (2026-12-13) {#p104-006-recording-chain}

The [S008 vector](../../schemas/golden/p104-agora-vault-recording.v2.json)
adds three alternatives for version two. All fields of the original
fixture stayed identical. Python and libsodium produced the entries.
The [hosted test](node:agora-service/tests/private_recovery_host/recording_chain.rs)
independently derived the recipient key ID and wrap context, checked the
wrap and content AAD and opened each payload with the public X-Wing
Appendix C inputs. The fixture fixes the KEM answer and varies the wrap
nonce. It makes no claim about fresh encapsulation.

| Candidate | Provider effect | Daemon reader |
|---|---|---|
| Different plaintext, fresh content key, recomputed content digest and the correct predecessor | `conflict` | `Chain` before recipient decapsulation |
| Original content with a different predecessor digest | `conflict` | `Chain` before recipient decapsulation |
| Original content with a new wrap and the exact predecessor | Version two committed | Selected version two and returned the original bytes |

The same delegated writer sent both refused PUTs before the accepted
second version. After each refusal, GET reported absence and the stored
version count, tombstone count and byte charge stayed unchanged. After a
provider restart the original passport retrieved both exact versions
before any PUT replay. The retry returned the original acceptance and
left all three counters unchanged.

Node `74958f659` ran the local provider as a separate process on macOS
with Rust 1.88. The 46 library tests and all four `private_recovery_host`
cases passed. The chain case passed again in a separate process with
a new provider directory. The three Messaging `recording_v2` tests
and 30 recording harness tests passed. Regenerating both Matrix
fixtures from the shared first version reproduced their original bytes.
The [replay instructions](node:tools/acceptance/fed-crypto/README.md#checking-a-recording-across-versions-p104-006)
use vector SHA-256
`df5c5a9bb69745a689b36de92557f3c331f7b7e571158c02b36c65119d3a49ac`.
This checks the provider transport and daemon reader. The ordinary
Messaging worker and joined federation retain their own qualification.

### Provider content-anchor regression (2026-12-03) {#p104-m2-content-anchor-regression}

A focused Rust 1.88 provider-store test now accepts a second version that
changes only the recipient wrap, then refuses a third version with different
content. It checks both an unchanged `content/sha256` (invalid entry) and a
recomputed anchor for the substituted ciphertext (version conflict); neither
creates a third stored version. The exact-byte retry still refuses a damaged
retained blob. The complete Agora service library passed 37/37 tests with a
task-owned temporary directory after the default system temporary directory
could not open SQLite files under the sandbox. This is a local provider
regression, not an installed writer/reader or production-profile qualification.

### Fresh M2 post-restore admission (2026-12-03) {#p104-m2-postrestore-admission}

A separate empty-profile cell `p104-m2-qual-postrestore2-20261203` repeated the
complete-history A-to-B recovery on runtime Node `5a5468157` and Orbidocs
`2cdebfa4`. Its pinned input manifest checked the exact binaries, image,
fixture files and tracker-only source delta at Node `2f5fcae30` and Orbidocs
`f5715c80` before and after the run. B cut A, recovered the original recording,
activated only participant key index two, and stored a new recording through
ordinary Messaging. On that same restored B, a valid signed V2 PREPARE retried
to the same bytes. Removing B's protected admission pin gave HTTP 403 for
PREPARE and withheld first-disclosure SUBMIT without another provider entry,
both before and after daemon restart. Restoring the pin admitted the identical
prepared bytes. Independent read-only SQLite verification authenticated the
exact encoded bytes and distinct artifact IDs of all three provider entries;
the count moved from two to three only after readmission. Old A received HTTP
403 after cut and provider restart.

The selected private 14-member manifest is
`fed-crypto/p104-m2-qual-postrestore2-20261203/scoped-evidence/manifest.sha256`
(SHA-256 `88fb531991b580fb6004daea30d05cfe973e9efee407465ae9038690ee07b39e`);
independent readback passed 14/14. An earlier fresh candidate
`p104-m2-qual-postrestore-20261203` stopped during fixture setup because its
launcher had not created the offline phrase directory. Its log is retained
privately and contributes no product evidence. This successful cell still uses
synthetic incident-protection observations and a synthetic signed root; it
does not qualify deployed production admission, provider replica pruning or
the complete M2 fault matrix. P104-004 and P104-006 remain in progress.

### Agora post-cut authority regression (2026-12-03) {#p104-agora-post-cut-authority-regression}

Node `106ffed888` tightened the normal private-provider process test.
It now signs fresh old-device passport requests at two stages after B cuts A
and requires `TransportError::Denied`; the previously issued passport is
still within its validity interval. Old grantee LIST and GET likewise require
`Denied`, while its replacement device regains both operations. The pinned
offline Linux Rust 1.94.1 test passed 1/1. The private two-member manifest
`fed-crypto/p104-m2-review-grantee-20261203/evidence/manifest.sha256`
passed readback (SHA-256
`18f7a102424696b9fbf27d5039cba0f2e1485309965c5382ba44e8c036da2399`).
This process test covers the complete old-A private operation matrix. The
ordinary joined A-to-B host diagnostic still checks only old-A HTTP DELETE;
the production-profile M2 campaign remains open.

### Private Agora effect readback after device cut (2026-12-03) {#p104-agora-cut-effect-readback}

The normal Agora process refused the detached device's still-valid passport
for an unpublished V2 PUT, LIST, version listing, GET and a DELETE naming
the current visible version. A fresh passport request was also refused.
The same checks passed immediately after the cut and on the restarted
provider. A read-only SQLite query observed unchanged entry and tombstone
counts and usage. After replacement enrollment, the ordinary private
read returned the exact original version, and the proposed new version
was absent. The store test also denied a prepared and verified LIST
when the cut committed before the effect transaction.

Rust 1.88 passed 38 library and 3 process and vector tests. The six-member
private collection is
`fed-crypto/p104-m2-cut-effects-20261203/retained-provider-effect-test/manifest.sha256`
(SHA-256 `52feb6a46f32a7b8f278114cefa00d2ff236bfb61df18c7f90a9d1b271acfb07`).
The new check covers the private provider process and committed state.
The joined campaign with the ordinary daemon, production admission and
managed-copy retention remain open.

### Prepared first disclosure after device cut (2026-12-02) {#p104-prepared-submit-after-cut}

A separate fresh isolated run at Node `c33784641` and Orbidocs `e3be9464`
kept the recipient key active to isolate provider authority. Ordinary Messaging
first stored a different recording at remote Agora. The host then prepared
and retained the exact bytes of a second recording without publishing it.
Clean B cut A's still-valid device delegation and restarted the provider.
A's module-authenticated `agora.vault.submit-recording` with those retained
bytes returned HTTP 200 carrying `withheld` and `policy-changed`. The provider
Vault contained zero entries for the prepared artifact before and after the
attempt. The host's current writer-catalog check precedes first disclosure;
the cut generation cannot be used to publish the prepared bytes.

This test is distinct from the joined head-loss case above: its signed
participant revocation makes a later PREPARE return `blocked-owner-key`, so
that case checks the stronger local recipient refusal. The private
seven-member collection
`fed-crypto/p104-m2-stale-submit-policy-20261202/scoped-evidence/manifest.sha256`
has SHA-256 `6d29a693dd886fccc248fa76066d0241c1b5d3ba49d51f945230e4538d46ab3f`;
all seven members passed readback. The result is a host-level denial with no
accepted provider artifact, not a signed portable denial or production
qualification. The private Agora process test separately covers `Denied` for
all five old-passport Vault operations and renewal after a provider restart.

### Linux mailbox observer NTS-mode gate (2026-12-03) {#p104-mailbox-nts-mode-gate}

Node `0ba0d55ad` requires the root observer to verify that chrony's sole
configured `authdata -a` source is the admitted numeric address, uses NTS mode
and has usable cookies before accepting the authenticated `ntpdata` measurement
and the selected `tracking` source. The negative control rejects symmetric-key
mode even when `ntpdata` says `Authenticated: Yes`. Six parser and boundary
tests passed. A synthetic NTS-mode chronyc fixture published one bounded
observation in the pinned offline Linux image. An initial direct container
smoke failed because its temporary filesystem did not permit executing the
fixture script; the rerun with executable temporary storage passed. Neither
the fixture nor this parser proves upstream UTC accuracy. At this checkpoint
there is no admitted operational NTS source or chrony configuration for the
isolated federation, and no independently qualified UTC budget. The S023
operational-clock gate and P104-005 remain open. On 2026-12-03 the operator
confirmed that the isolated federation has neither an admitted NTS source nor
an installed chrony configuration. `ptbtime1.ptb.de` is a candidate for review;
the suggested 100 ms upstream UTC budget is an unverified planning assumption.
Before qualification, the operator must admit the actual synchronized numeric
source and independent UTC bound. Retain the effective chrony configuration
including its includes and active source files. Before and after the run,
capture `sources -a`, `authdata -a` with configured names (`-N`) and numeric
addresses (`-n`), `tracking`, `ntpdata` for the admitted address and observer
samples. Use the same installed runtime and Unix socket for these checks.
Authentication rows describe NTP sources. Effective configuration and
the source report are needed to check other clock inputs and local reference
modes. The synthetic source and its 5 ms budget remain test fixtures only.

**Observation source binding (2026-12-10, Node `95d322d5d`).** The observer
requires the authenticated measurement to name the admitted remote address
and withholds publication when chrony reports an NTS NAK. Seven parser and
boundary tests passed. The synthetic Matrix clock fixture published a bounded
root-owned observation inside an offline Linux container. A reported NTS NAK
and a mismatched measurement address each left its prior bytes intact.
The private technical archive retains
`fed-crypto/p104-mailbox-ntpdata-source-20261210/manifest.sha256`
(SHA-256 `fcb105129c2d9e49e608dbb97c0f8066a442b38913e472e575417ec2cbd81388`).
Operational NTS admission and its independently bounded UTC error remain open.

**Candidate-source review (2026-12-03).** The PTB time-server leaflet revised
on 2025-12-02 lists `ptbtime1.ptb.de` and describes NTS support. It does not
establish an independently qualified UTC error bound for this installation;
the proposed 100 ms remains an assumption. No UDP/123 measurement, installed
chrony observation or operational clock admission was made. Chrony 4.7 says
`minpoll 5` means 32 seconds and discourages intervals below 64 seconds for
public Internet servers. An operator candidate using `minpoll 6 maxpoll 6`
would poll every 64 seconds and stay below the observer's 120-second sample
age limit while polls succeed. A missed poll must fail closed until a new
authenticated sample arrives. The selected numeric NTP address must be
observed after NTS key exchange; it may differ from the NTS-KE hostname's
current DNS result. See the [PTB leaflet](https://www.ptb.de/cms/fileadmin/internet/fachabteilungen/abteilung_8/8.5_metrologische_informationstechnik/8.51/PTB-8.51-MB09-ZS-EN-V09.pdf)
and [chrony 4.7 manual](https://chrony-project.org/doc/4.7/chrony.conf.html).

### Installed late receive after epoch retirement (2026-12-03) {#p104-installed-mailbox-late-receive}

A fresh two-daemon run against stock Synapse 1.162.0 used a signed predecessor
epoch staged with a synthetic historical clock sample. The offline fixture
sealed one exact predecessor attempt and opened those same bytes through its
custody path while the epoch was valid. After the receive window elapsed, the
installed receiver accepted direct and four-fragment current-epoch control
traffic, then received the old attempt as a complete Matrix event. It recorded
one terminal refusal, zero new INAC admissions and zero peer-cache entries.
The predecessor's sealed capsule remained, but its local wrapping key was
absent. The read-only exporter verified content hashes and server signatures
for all six complete PDUs. The private six-member collection
`fed-crypto/p104-m4-late-control-20261203/scoped-evidence/manifest.sha256`
has SHA-256 `1228ea061edb37f48405b92b69fbc0e347e7ca05aeb794afaae39c1ca126fa77`;
all six members passed readback.

This is a scoped development diagnostic with synthetic historical staging and
synthetic chrony input. The predecessor control is a cryptographically valid
sealed payload, not a complete INAC frame. The observed refusal is the
installed receiver's terminal outcome; the harness does not expose a typed
retirement reason. Operational time, physical and backed-up erasure, signed
retirement queries, production signer mapping and fresh isolated qualification
remain open under P104-005.

### Installed retirement replacement after a failed send (2026-12-03) {#p104-installed-mailbox-retirement-rollover}

A separate two-daemon run against stock Synapse 1.162.0 retained one exact
generation-one send after a retryable Matrix failure. No Matrix event was
published at that point. The daemons stopped, and the harness waited until
the lower S023 clock bound passed the predecessor's real receive deadline.
After restart, the normal recovery route contacted the recipient through the
session-bound retirement control and retained one generation-two replacement
for the same transfer. Exactly one Matrix event reached the recipient; INAC
recorded one admission and the peer cache returned the original 35 bytes.
The first recovery response was retryable after the Matrix event and local
confirmation; the next recovery reconciled the same attempt as succeeded,
without a second event. A read-only exporter verified the complete PDU's
content hash and homeserver signature.

The private six-member collection at
`fed-crypto/p104-m4-rollover-20261203/scoped-evidence/manifest.sha256`
passed 6/6 checksum readback (SHA-256
`a4cd9e264c352e05f1faac6fafb5e9050ceac6402c1902fe682530321c1fc036`).
It retains the source patch, launcher with the disposable password redacted,
result, log and PDU observation. The signed peer reply bytes were not captured
separately. The first harness accepted `accepted` or `already-present` for its
single INAC record and wrote `accepted` into the summary without retaining the
record's actual status. The strict retake below resolves this one
measurement limit; the first collection remains historical evidence of its
own narrower observation.

A separate strict retake used the same unchanged source patch (SHA-256
`bed38682433c34a4c94ea8268a33eab00e97c97d3e9b02bae6b5fa148c04a082`)
and the same installed binaries. The first generation-one submission again
remained retryable without a Matrix event. After the real receive window and
S023 tolerance, two recovery calls retained exactly one generation-two
replacement for the same transfer. Exactly one Matrix event reached an INAC
record whose observed status was `accepted`; the peer cache returned the exact
35 bytes. The first recovery call was retryable after local confirmation,
and the second reconciled it to `succeeded`. The complete PDU passed the
homeserver content-hash and signature checks. The six-member private
collection at
`fed-crypto/p104-m4-rollover-admission-20261203/scoped-evidence/manifest.sha256`
passed 6/6 independent checksum readback (SHA-256
`6a5552610611b0fb66ee54d384ebc275ce612857ca74d4475a272d69ea07e64e`).
The signed peer reply bytes were not captured independently in either run.
Both are development diagnostics with synthetic chrony and a real elapsed
receive window. Operational NTS, physical and backed-up erasure, production
signer mapping and fresh isolated qualification remain open under P104-005.

### Installed retirement reply verified independently (2026-12-03) {#p104-installed-verified-peer-reply}

The [S023 diagnostic](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-installed-peer-reply)
used stock Synapse 1.162.0 and a freshly built A from Node `a1641dc7f` with
one acceptance-only capture point. B used the uninstrumented binary built at
Node `45996c4d0`. Only ledger and operator documentation changed between
those Node revisions. The campaign pinned Orbidocs `1158f4f9`.

Independent OpenSSL 3.6.4 verified both components of B's actual signed
`recipient-key-retired` reply using its roster-authorized key. The reply
echoed A's exact nonce, transfer and retained first attempt and named the
confirmed generation-two successor. Wrong domain, altered ML-DSA-87 and
altered Ed448 each failed verification. The live observation matched the
retained exchange byte for byte. One replacement and one Matrix event were
confirmed, the receiver's actual INAC status was `accepted`, and the peer
cache returned the original 35 bytes. The exact PDU passed Synapse content
hash and signature verification. An intermediate retryable result reconciled
to `succeeded` without a second event.

One synthetic time query timed out while the daemons were stopped in the
wait. The same fixture publisher resumed before the real receive window
and clock tolerance elapsed. Its recovery fact is retained with the proof.
The synthetic harness now logs and retries a refresh failure. The first
publication still gates startup, and a failed refresh leaves the previous
sample subject to the receiver's freshness cutoff. Three focused harness
tests passed, including a failed child followed by a fresh publication.
The six observer tests also passed.
The private manifest at
`fed-crypto/p104-m4-peer-reply-capture-20261203/real-reply-v1/scoped-evidence/manifest.sha256`
passed 20/20 checksum readback (SHA-256
`ffebfabfb58391a72a57da566d528f9382bb9c1074388b812be3ac7f4c766c18`).
It retains the signed exchange, public authority, exact daemon and
provisioner binaries, observed INAC result, signed PDU and instruments.
On 2026-12-04, a pinned offline replay used OpenSSL 3.6.4 and the
unchanged ceremony verifier from Node `a1641dc7f`. It reproduced the
verification report byte for byte, including all three negative controls.
All 20 original manifest entries passed readback. The replay also matched
the retained PDU digest and event ID to the accepted delivery. The
separate receipt is in the private acceptance archive at
`fed-crypto/p104-m4-peer-reply-capture-20261203/real-reply-v1/pinned-openssl-readback-20261204/manifest.sha256`
with SHA-256 `d5c5159b4084671429eac6c301d4784e351d762da1ef260a9e78e4cba0c29193`.

A separate offline audit loaded the pinned ceremony verifier from Git and
reproduced the OpenSSL report byte for byte. It independently recomputed
event IDs and content hashes and verified all 11 homeserver signatures in
the pinned Synapse 1.162.0 image with network disabled. One PDU matched the
delivery admitted by B. The remaining ten were the initial and final
exports of five events from the separate two-hour carrier trial. All 27
members of the three input manifests matched. A repeat readback on 2026-12-04
verified both signature components and reproduced the same results. The exact
reply digest is `sha256:2N51e_Qpn3Wplbm9bEbllQDw1ysDarN-od9_vGz0Oag`.
The two-member private collection is at
`fed-crypto/p104-005-matrix-offline-readback-20261204.CpzpaU1u/manifest.sha256`
(SHA-256 `d6272a3db5b163f9341bdefcefaa71dd11daf46f432ffe376b5799aaaee7c34e`).

Operational NTS with an independent UTC error bound, physical and backed-up
erasure, production signer mapping and fresh isolated qualification remain
open under P104-005.

### Legacy mailbox transition model (2026-12-04) {#p104-mailbox-legacy-transition-model}

The [AD Lean model](node:ad-host/lean/MatrixLegacyTransition.lean) covers
separate legacy-write and live-read cutoffs, durable closure across restart,
and reconciliation of already admitted work. The ordered dates and the
legacy publication-proof rule are parameters. Unknown or confirmed prior
effects permit observation. Repreparation under v2 needs a never-emitted
attempt or a verified no-effect fact, plus the same original work identity
and remaining authority. The local R6 decision stays local and ordinary
v2 continues under its existing checks.

Lean 4.19 checked 16 theorem declarations and the 30-case
[trace corpus](node:ad-host/lean/matrix-legacy-transition-traces.txt).
On 2026-12-10, the Rust AD decision replayed the same 30 traces.
An additional test used the S023 clock's upper bound at the write
cutoff and confirmed the phase before returning the refusal. All 132
AD Host tests passed on Rust 1.88 release. The compiled decision,
shared traces, both test outputs and executable digest are indexed by
`fed-crypto/p104-005-legacy-transition-20261210.4YBjIDTL/readback/manifest.sha256`
with SHA-256 `831331da623070e5869d1260382db054b922210d62373c3fa0ebef8bcd02d7c8`.
The [device-local store](node:ad-host/src/matrix_mailbox/legacy_transition/store.rs)
then exercised the same policy with real file commits and reopen. A route
lease serializes the fence update. The AEAD record binds the exact route,
both cutoffs and the publication policy. Reopen requires an existing
record and refuses an altered record or a different device key. An
interrupted authenticated closure can advance the saved fence, and a
staged regression is refused. Complete-directory rollback remains outside
the local authentication guarantee. The installed owner must provide a
device-local key and exclude the key and fence from profile restore.

The follow-up passed all 138 AD Host tests on Rust 1.88 release and the
same 30 Lean traces. The component evidence is indexed in the private
acceptance archive at
`fed-crypto/p104-005-legacy-fence-20261210.yJ855Jyr/readback/manifest.sha256`
with SHA-256 `ac4e55c49c5914d2a32f39a6a44a5acd4906b8781338ee236ff4aff812390458`.
The [dated sender composition](node:ad-host/src/matrix_mailbox.rs)
then exercised the regular AD delivery call with the real local fence
and a local Matrix sink. It used the admitted concrete room, rejected a
changed route or account, and withheld a send after the cutoff even
when the reopened clock regressed. The first fragment was retained
when the cutoff or loss of the bounded clock stopped the second. A
response lost after publication left one event and triggered neither
another send nor alias repair. All 143 AD Host tests passed on Rust
1.88 release, with the same 30 Lean traces. The component evidence is
indexed in the private acceptance archive at
`fed-crypto/p104-005-legacy-sender-20261210.RgEZEYAe/readback/manifest.sha256`
with SHA-256 `7855bcc21c33f537f2f2c4d8ccf5493cedb91f11c91ef20afe0088d41ab9bd5e`.

The [dated receive worker](node:ad-host/src/matrix_mailbox.rs) completed
both direct and fragmented reception after the legacy write cutoff.
It refused a later fragment before storage at the read cutoff and
denied a direct envelope before opening after restart and clock
regression. A change of time during opening stopped admission before
INAC and peer caching. Missing time, mismatched subscription or peer
scope and unavailable independent publication proof were covered.
The worker used a local Matrix sink and the real device-local fence.
All 150 AD Host tests passed on Rust 1.88 release with the same 30 Lean
traces. The component evidence is indexed in the private acceptance
archive at
`fed-crypto/p104-005-legacy-receiver-20261210.f1dN9Hjt/readback/manifest.sha256`
with SHA-256 `e53eb0be362ba177936e5b9b242aeac49fa490ec0b3b2e0557c19261fac69c67`.

The [daemon composition](node:daemon/src/ad_host_wiring/mailbox_legacy.rs)
then added explicit stopped-profile enrollment under the signed isolated
roster. Startup requires the exact configured endpoint, live Matrix
account and device, both directed peer routes and existing device-local
fences. It observes both deadlines before installing workers, including
for an idle room. Selecting v2 requires retained legacy write closure
and starts a separate read-only legacy subscription. The archive excludes
the pin, fences, key and partial fragments. Tests covered absent custody,
changed device, room or window, premature switching, regressed time and
actual profile cut and restore.

The follow-up passed 24 affected daemon tests, the separate archive
case, all 151 AD Host tests and 30 Lean traces. The daemon test crate used
`opt-level=0` with optimized dependencies. The archive and local carrier
checks used controlled time. Evidence is indexed in the private
acceptance archive at
`fed-crypto/p104-005-legacy-daemon-20261210.AfHDcNkw/readback/manifest.sha256`
with SHA-256 `275fc622a0299dd733ae0d3cadc8ecc20724d5e73d410e0f21321c3ce5f82bf4`.

The installed cutover diagnostic on 2026-12-10 used Node `d6f5124a8`
on two Linux ARM64 daemons and stock Synapse 1.162.0. Before the v1
write cutoff A published a direct envelope and one five-fragment
transfer while B's Matrix worker was disabled. After the write cutoff
a new v1 attempt failed permanently with zero Matrix events. The
restarted B accepted the two original envelopes through the read-only
tail and read back 32 and 12,288 exact bytes. A new v2 envelope in the
same window reached INAC and 37 exact peer-cache bytes. After the v1
read cutoff, B reopened and refused the same v1 content under a new
event ID with zero new INAC admissions or peer-cache entries.

A read-only export and a separate offline process using the pinned
stock image verified the event IDs, hashes and homeserver signatures
of all eight PDUs. The private technical collection is indexed at
`fed-crypto/p104-005-legacy-installed-20261210.TP2RgT55/readback/manifest.sha256`
with SHA-256 `8972693a61d252523198b90cf0602d57ea78d1054c16ca669859fcf31978e82f`.
The diagnostic used synthetic chrony observations with real elapsed
deadlines. Operational NTS, the supported carrier delivery minimum,
durable outbound reconciliation after process loss and fresh isolated
qualification remain open.

The selector review found that selecting v2 while removing the dated
profile flag could skip the retained fence. Startup now requires the
dated profile for either event type when legacy custody is present.
The check refuses an undated v2 selection both before and after the
v1 write cutoff. An ordinary v2 profile without legacy custody follows
its own admission path. Rust 1.88 passed 19 affected daemon tests and a
separate test of device-local custody exclusion across cut and restore.
The private technical collection is indexed at
`fed-crypto/p104-005-retained-profile-20261210.ncv7I9J8/readback/manifest.sha256`
with SHA-256 `b040755e8cab0b188662a1d6cd929133c41899b4c4f56f96346dfa850aaef492`.

#### Outbound attempt recovery across process loss {#p104-mailbox-outbound-attempt-recovery}

AD currently selects a runtime adapter by `MatrixMailbox` for both
wire profiles. Under the dated profile, keep the original local
admission provenance with the same AD work identity before it becomes
recoverable. A missing provenance on an older row or unavailable
history yields an observation-only decision. Existing v2 history can
only settle a matching original attempt. Selecting the v2 adapter at
startup supplies no fact about earlier carrier effects.

The Matrix sender durably prepares the ordered exact PUT batch under
that work and route. The route includes the isolated profile, pinned
homeserver, account/device, room and event type. A reservation commits
the possible-effect fact before the first PUT. A process recovering
that fact may observe the original effect. The absence of an event in
a bounded readback leaves the outcome unknown. A verified no-effect
fact must exclude partial and delayed application for the entire exact
batch. Only an authenticated complete empty or un-emitted journal, or
that independent no-effect fact, permits a new v2 preparation under
the original deadline, budget and current v2 authority. A confirmed
batch stays confirmed. Fresh ordinary v2 work follows its own gates.

Lean 4.19 checked nine new theorems and 18 attempt-recovery traces in
[the legacy transition model](node:ad-host/lean/MatrixLegacyTransition.lean),
alongside the original 30 cutoff traces. Three additional theorems
check the join required for local absence to grant retry eligibility.
A complete authenticated journal must belong to the exact route and
enrollment captured by AD at original admission. An empty replacement
journal on the same route leaves old work unclassified, as does a
static v1 profile with no enrollment identity. This restriction leaves
positive observation of the exact old PUT available. The runtime now
records the binding of an individual stage target at original
admission. It derives that local binding from the exact route policy
and its freshly enrolled device key. The old profile label is still
available for positive observation. The binding is private AD
metadata and does not change delivery identity or the wire envelope.

The AD provenance guard now records the host-selected transport
profile with first admission. A restarted dated v2 adapter keeps
interrupted v1 work and older unclassified rows pending before the
carrier and emission-budget debit. Resubmission preserves the
original profile and AD delivery ID. Independently admitted v2 work
produces one effect after reopen. The indirect object-store adapter
inherits this guard from its Matrix control transport. The SQLite
probe and all 212 AD, 151 AD Host and 19 related daemon tests passed
on Rust 1.88. The private technical collection is indexed at
`fed-crypto/p104-005-transport-profile-20261210.AIWACJpg/readback/manifest.sha256`
with SHA-256 `9bf7e322975534cab81521623941e3048ab5b73b37820f7d58fb151e0a461366`.
The dated v1 sender now commits an authenticated possible-effect
record together with the exact ordered PUT batch and transaction IDs.
It uses the exact HTTP PUT port and checks authority and time for each
event. A failed or partial batch remains observable after reopen. A
returned complete acknowledgement settles the original work. The
component loss-of-response control retained one event after reopen
and an explicit repeat attempt. Deleting a work row did not produce
an authenticated empty history. The indirect observation withheld
the object-store write. Rust 1.88 passed 153 AD Host, 39 Matrix
client and 19 related daemon tests plus one archive exclusion case.
The private technical collection is indexed at
`fed-crypto/p104-005-legacy-put-20261210.cuyCzUf8/readback/manifest.sha256`
with SHA-256 `2cd5b4a775c1bf5a07aa16b04a1f780b4aaf11dbced4cba1344f33b9bf792f01`.

The historical observer matches each original transaction through
the authenticated Matrix account and device, concrete room, event
type, sender and exact decoded content. It reads a bounded history
and settles only a complete batch. A v2 adapter can observe a
retained v1 profile through this separate read-only port before an
emission would be reserved. A missing event leaves the result
unknown. Component tests reopened with an unknown result, settled
the original one-event delivery when the fixture exposed it,
and reopened the durable acknowledgement without a repeat PUT.
The 153 AD Host, 40 Matrix client, 212 AD and 19 related daemon
tests passed. The private technical collection is indexed at
`fed-crypto/p104-005-carrier-observation-20261210.PJhO1VOX/readback/manifest.sha256`
with SHA-256 `84767c1412fb1e3bfbfe05ee8fbb987770c310f88dba4e27f54a46cac89b1b22`.

**Installed acknowledged-journal checkpoint (2026-12-10, Node
`12595d4e0`).** Six frozen and acknowledged v1 PUTs (one direct, five
fragments) matched stock Synapse 1.162.0 with B's reader disabled. The
original Matrix device saw all six transaction IDs in both client and
federation event formats. After write closure a new legacy write
created zero events. The restarted dated v2 profile admitted and
read back the exact 32- and 12,288-byte v1 artifacts, plus an
independent 37-byte v2 artifact. A replay after read closure and
restart created zero INAC admissions and zero peer-cache writes.
Offline verification checked all eight signed PDUs. Reconstruction
of their old JSON member order matched all six pre-cutoff raw PUT
lengths and digests. The private technical collection is indexed at
`fed-crypto/p104-005-journal-installed-20261210.lPxHzbHw/readback/manifest.sha256`
with SHA-256 `3a8d026c067d6d1ed73a1bfa3ac4296b6ba3fb0ea5647925ef0bbb2d09eafc85`.

**Installed process loss and observation (2026-12-10, Node
`1d52cbc5e`).** Two fresh two-daemon runs used separate stock Synapse
1.162.0 fixtures and the same pinned ARM64 Linux build. The harness
verified the exact durable PUT with no acknowledgement while the host
submission awaited the result, then killed A and confirmed that the
client lost its reply. The earlier attempts stopped before killing A
because the synchronous fixture had already reached the PUT timeout.

When Synapse committed, the dated v2 restart settled the original
transaction and durably recorded its event ID. The v1 receive tail
admitted the original 49 bytes through INAC and read back the exact peer
cache. There were zero replacement v1 or v2 events. The offline replay
verified the signature and content hash of the single original PDU.
Reconstruction in the v1 serializer's field order matched the raw PUT
hash recorded before the kill. The technical collection is indexed at
`fed-crypto/p104-005-loss-installed-20261210.K9PzSWbw/readback/manifest.sha256`
with SHA-256 `090d74b97b4a4e59732fe5f0b10f70fd0114ac727924e56f74d15ed481f2358f`.

When the relay dropped the PUT before forwarding it, two observations
left the same work pending and the same reservation without an
acknowledgement. That work had zero Matrix events, INAC admissions and
peer-cache writes. An independently admitted v2 operation produced
one signed PDU and exact readback of its 30 bytes. The technical
collection is indexed at
`fed-crypto/p104-005-unobserved-installed-20261210.2FUeSPL3/readback/manifest.sha256`
with SHA-256 `2981247a2d7b7d81762068c786ee225a161e147631de7e68d9dc81fd2d0744d1`.

These diagnostics used a synthetic clock and one homeserver per run.
They establish positive settlement and conservative handling of an
unobserved legacy effect across process loss.

**Verified local absence (2026-12-10).** A direct v1 admission bound to
its original journal can continue under v2 once the durable legacy
write fence closes and the authenticated index has no reservation for
the work. The absence check runs under the journal's writer lock. A
legacy reserver must check that same fence inside its transaction.
Consequently a reservation that already passed the fence becomes
visible before the reader can use absence. A later reservation is
refused. Re-enrollment or missing binding leaves only observation.
The outer object-store PUT has its own effect, so its indirect path
withholds promotion based on the Matrix journal.

The permitted case enters ordinary v2 recovery with the original
work, expiry and budget. Dated v1 and v2 share the upper limit on an
explicitly requested work lifetime. A previously admitted short
expiry is never extended. The pinned v2 epoch still applies its own
minimum horizon at preparation. The evidence assumes the original
device-local, non-portable journal and cannot establish completeness
against rollback of a complete same-key directory. Rust 1.88 passed
155 AD Host, 212 AD and 19 related daemon tests. A real cut and restore
excluded the device-local journal and custody.

**Installed original-admission retake (Node `0630aeb5a`).** Three
isolated pairs used the same pinned ARM64 Linux build and separate
stock Synapse 1.162.0 fixtures. The normal authenticated deferred AD
entry retained a v1 admission with no reservation. After v1 write
closure the same delivery produced its first and only v2 PUT. B
admitted and read back 43 exact bytes. Another restart retained one
v2 event, no legacy reservation and no legacy event. Independent
SQLite readback before closure and after settlement matched the work
and enrollment fingerprints and the exact expiry.

The committed-without-reply control still settled one original v1
PUT and read back 49 exact bytes. The unobserved reserved control
stayed pending across two checks, with zero replacement events and
zero receiver effects. Its separately admitted v2 operation read
back 30 exact bytes. All three signed PDUs passed independent offline
verification with the pinned stock image. The technical collection is
indexed at `fed-crypto/p104-005-original-journal-20261210.vGSN6Ubg/readback/manifest.sha256`
with SHA-256 `74b7d7551f96e8b200d42a72c5e393cd058288898d2ca16ca4e8a8eb60e13823`.

The fixture used synthetic time and one homeserver per run. Full
runtime replay of the attempt corpus, independent no-effect promotion
for an already reserved batch and operational NTS remain open.

#### Local stop after reservation and before first PUT (2026-12-11) {#p104-mailbox-local-before-put-settlement}

The dated v1 sender now returns a one-use permit from its committed
reservation. If the next local time or execution-authority check stops
the sender before the first carrier invocation, the holder seals that
fact against the exact route, work and committed ordered PUT batch.
Invoking the carrier consumes the permit. Restart cannot recreate it.
A failed settlement commit, a timeout from an invoked carrier and a
partial batch retain the possible-effect record.

After closing the legacy write fence, the ordinary v2 recovery decision
can read this fact under the same journal lock and with the original
admission binding. AD still checks the original deadline and remaining
budget before emission. This decision covers the direct Matrix batch.
The indirect path also requires disposition of its outer object-store
write. Existing exact acknowledgements remain terminal. The new
discriminator is distinct from the original acknowledgement arrays and
uses the existing authenticated settlement column.

Lean 4.19 checked four ordering lemmas plus the existing 30 cutoff and
18 attempt traces. Rust 1.88 passed 157 AD Host and 212 Artifact Delivery
library tests. A controlled cutoff after reservation and before the
first PUT survived journal reopen with zero legacy events and permitted
v2 recovery only for the original admission. A second control refused
to release a batch after one fragment reached the carrier. An aborted
settlement transaction reopened with the original possible-effect fact.

The four-member archive
`fed-crypto/p104-m4-local-stop.1OT8x83h/retained-regression`
passed SHA-256 readback
`779a46e7d1b5ef835d0d1d4ccb3f84b16851a236d4b05a1f8846ad3778a54c6c`.
This checkpoint covers the adapter and durable journal with a controlled
clock.

<a id="p104-mailbox-installed-before-first-put"></a>

**Installed release retake (2026-12-11).** Three isolated pairs ran the
same Linux arm64 release daemon from Node `18e2e299d` and Orbidocs
`69af876e`, built with Rust 1.94.1. Each pair used stock Synapse 1.162.0.
A process readback matched the exact executable on all six daemons.
Only the v1 sender in the first case loaded the one-shot pause probe.
The probe delayed the return after SQLite unlinked the reservation
journal. The normal clock observer and daemon then crossed the
configured legacy cutoff and committed `before-first-put` for the
exact reserved batch.

| Case | Result after switching to v2 and restarting |
| --- | --- |
| Local stop before first PUT | The legacy attempt produced zero events, INAC admissions and cache writes. The original delivery identity, admission binding and expiry survived. One v2 event reached INAC and yielded exactly 67 bytes. A second restart preserved that event, the exact cache bytes and the legacy settlement. |
| Invoked PUT withheld before reaching Synapse | Two observations kept the original work pending, with zero original or replacement events and zero INAC or cache effects for that work. An independent v2 operation produced one event and exactly 30 bytes. |
| Invoked PUT committed before response loss | Recovery observed one original v1 PUT and settled that batch. The v1 receive tail admitted exactly 49 bytes. Neither v1 nor v2 emitted a replacement. |

An offline replay on the pinned Synapse image independently recomputed
all three complete v10 PDU event IDs, content hashes and homeserver
signatures. The archive
`fed-crypto/p104-m4-installed-local-stop.xCJntJVE/retained-installed`
passed SHA-256 readback
`bc3ca2d39ac4ba6576f7956b205decf9d32b0f7184d1c741c7b173e9834fe930`.
This establishes these three installed recovery cases under the fixture
clock. Independent no-effect evidence after carrier invocation, full
corpus replay and operational NTS remain open.

#### Shared durable-journal traces (2026-12-11) {#p104-mailbox-durable-journal-traces}

Lean 4.19 and Rust 1.88 replayed the same 16 traces at the durable
boundary of a dated direct Matrix submission. Preparation remains in
memory until the sender commits the exact ordered batch together with
its possible-effect state. Lean projects that preparation to an
absent reservation and proves that the projection preserves the
recovery decision. The separate 18-trace model retains its abstract
preparation and authenticated carrier-proof cases.

The Rust replay uses the production SQLite journal and adapter.
A deferred foreign-key constraint lets the attempted update reach
`COMMIT` and verifies rollback. After reopen, a failed reservation
has no permit, and a failed acknowledgement or before-PUT settlement
preserves the possible-effect state. An existing acknowledgement
and a certified local stop each resist a conflicting later settlement.
The test compares exact transaction IDs, encoded content and
acknowledgements, checks the original enrollment and verifies zero
carrier calls from the recovery decision.

The complete native run passed 158 AD Host and 212 Artifact Delivery
library tests. Lean also checked the earlier 30 cutoff and 18 abstract
attempt traces. The five-member archive
`fed-crypto/p104-m4-journal-traces.hvm1Qr4w/retained-regression`
passed SHA-256 readback
`65e544b156109ed7751efb86292847e38a8178411e717e92daa16c372c50be53`.
The [installed retake](#p104-mailbox-installed-before-first-put) supplies
the carrier evidence separately. The abstract preparation and independent
proof cases still have their own correspondence and qualification work.
Operational NTS remains open.

#### Repeatable offline carrier readback (2026-12-11) {#p104-mailbox-offline-pdu-replay}

The [stock Synapse tool](node:tools/matrix-fixture/synapse/README.md)
shares the room-v10 checks with the live read-only exporter. The offline
command takes the expected event set and a separate server and key-document
pin. It requires a one-to-one match between the canonical PDU bytes and
the export receipts, then independently computes the event IDs and content
hashes and verifies every server signature.

An ordinary room event from a fresh isolated fixture passed export and
offline replay. The same pinned Synapse 1.162.0 tool replayed the 40
[release PDUs](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-optimized-carrier-retake)
and the three [installed cutover PDUs](#p104-mailbox-installed-before-first-put).
The prior manifests pinned the key documents. The delivery reports
supplied the expected event IDs. Seven offline refusals covered a wrong
key pin, absent expected event, duplicate JSON member, duplicate receipt,
absent PDU and changes to either content or signature. The command
refused these inputs with Python optimization enabled.

The nine-member collection
`fed-crypto/p104-pdu-replay.BOp1tD5M/retained-replay` passed SHA-256
readback `76c6be57c9c2bf5f00748b79973a5dc248d9b8b807b8e93a6de67ec60a78f47d`.
The original trials retain the exact peer-cache and INAC evidence.
Operational NTS and post-invocation no-effect qualification remain open.

### Retired event ingress (2026-12-03) {#p104-retired-mailbox-ingress}

The AD worker acknowledges a Matrix event after the local epoch store returns
`Retired`. The receiver has already refused opening the payload before INAC
and peer-cache effects. An unavailable clock, missing route, or unavailable
custody storage remains retryable.
Rust 1.88 passed all 129 `ad-host` unit tests, including the disposition
check. This is a local component result; installed late-receive
and signed retirement-query qualification remain open under P104-005.

### Unknown roster sender at Matrix ingress (2026-12-03) {#p104-unknown-mailbox-sender}

The receiver now distinguishes a sender absent from the admitted roster from
a temporarily unavailable route for a known sender. The first is a terminal
local refusal before clock selection, KEM, INAC or peer-cache effects; the
second remains pending for a fresh authority and time decision. The AD worker
acknowledges only the terminal case. Rust 1.88 passed all 130 `ad-host` unit
tests, including a valid but unenrolled outer sender and the worker disposition.
At this component checkpoint, installed Matrix delivery and the remaining M4
qualification gates were still open.

### Installed unknown roster sender refusal (2026-12-03) {#p104-installed-unknown-mailbox-sender}

A fresh two-daemon run against stock Synapse 1.162.0 delivered exact direct
26-byte and four-fragment 12,288-byte artifacts. It then sent the five earlier
wire and address refusals plus a valid `did:key` outer sender absent from the
signed roster. Every altered event received one terminal refusal with zero
additional INAC admissions and zero peer-cache entries. The read-only exporter
verified content hashes and server signatures for all 11 complete PDUs. The
private six-member collection
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-unknown-sender-v1/manifest.sha256`
has SHA-256 `349c271cd65c0d7cefd7a096e9ae22e210c884f7bc4405bc3b18e92bcfb1e0df`
and passed 6/6 readback. The run used synthetic chrony input and an
unoptimized daemon package build. Operational time, erasure, production
signer mapping, deadline disposition and fresh isolated qualification remain
open. The raw fixture credentials were excluded from the selected collection;
its disposable source directory remains until an active system reader releases
the files.

### Installed fragment deadline refusal (2026-12-03) {#p104-installed-mailbox-deadline}

The fragment buffer checks its persisted clock before classifying a
sender-supplied deadline. A clock regression remains retryable; an elapsed
deadline or one beyond local retention is terminal. Rust 1.88 passed all 130
`ad-host` unit tests. A fresh two-daemon run against stock Synapse 1.162.0
repeated exact direct 26-byte and four-fragment 12,288-byte readback. Eight
altered events, including both fragment deadline cases, each received one
terminal refusal with zero additional INAC admissions and zero peer-cache
entries. The exporter verified content hashes and server signatures for all
13 complete PDUs. The private six-member collection
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-deadline-refusals-v1/manifest.sha256`
has SHA-256 `63d225e0e4673f645ed39fede8f0f970f68badfe60318c5c0611bf8343cbc3a2`
and passed 6/6 readback. The run used synthetic chrony and an unoptimized
daemon package build. Operational-clock behavior, late receive after
retirement, the signed retirement query, erasure, production signer mapping
and fresh isolated qualification remain open.

### Installed pinned-room repair (2026-12-03) {#p104-installed-mailbox-room-repair}

A fresh two-daemon run against stock Synapse 1.162.0 used a rebuilt daemon
from Node `1f66584d6`. Its SHA-256 was
`2bbe4fb358b8e1a2e9337c3d4b370f5253d4bbeca41ac23e2a1c480bd51e2633`.
A left B's pinned receive room; B invited A again. A direct Matrix PUT under
that same account returned HTTP 403 while invited. The ordinary AD sender
then rejoined the pinned room and delivered one new 31-byte artifact. The
receiver recorded one `accepted` INAC admission and the exact peer-cache
bytes. The same run repeated direct 26-byte and four-fragment 12,288-byte
readback. The source branch uses the same retained JSON body and transaction
ID when retrying the failed PUT. The exporter verified content hashes and
server signatures for all six complete PDUs.

The private six-member collection at
`fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-room-repair-v1/manifest.sha256`
passed 6/6 readback. Its SHA-256 is
`651baf41720e09555a23a45fb1989ff4f0be9b0b4229489bca24c86614a422fd`.
It pins the harness patch and executable hashes, while excluding Synapse
credentials, signing key,
database and daemon profiles. An earlier exploratory run passed with an older
daemon; it is not the source of this checkpoint. This is a synthetic-chrony
development diagnostic with unoptimized dependencies, not formal M4
qualification. Late receive, signed retirement-query runtime, operational
time, erasure, production signer mapping and a fresh isolated campaign remain
open.

## Tracker criteria and diagnostic history

The entries retain dated results and acceptance criteria for the active
implementation rows. Qualifying results require the conditions named in the
corresponding row and full campaign.

### P104-004 criteria and diagnostic history {#p104-004-tracker-history}

#### Lost publication reply at delegation expiry (2026-12-17) {#p104-expired-publication}

The [publication model](node:identity/lean/SnapshotPublication.lean)
exhibits a pending delegated CAS across restart. One tick before expiry,
an authorized retry can recover the original receipt. At the deadline
the same grant no longer permits a send. A fresh observation of the
accepted head can witness the writer's exact catalog during the grant
without settling the durable publication.

The [daemon TLS test](node:daemon/src/identity_host/vault_recovery_bundle/publication/device/renewal/tests.rs)
loses the reply for version 5 after same-device renewal. It checks the
writer witness, then supplies the exclusive deadline to the credential
check. Reopening the journal denies retry and blocks renewal reconciliation
against either version 5 or its predecessor. Neither check sends a
request. This covers the local prerequisite of
[P059 renewal](059-participant-and-nym-key-role-derivation.md#provider-recovery-device-renewal).
That run exposed the unresolved owner case.

**Stopped owner settlement (2026-12-17, Node `4c81097fc`).** The
[P059 ceremony](059-participant-and-nym-key-role-derivation.md#provider-recovery-device-renewal)
now checks the signed provider time against the previous exclusive
deadline. The [settlement reader](node:daemon/src/identity_host/vault_recovery_bundle/publication/settlement.rs)
rechecks the original owner query and provider answer on reopen.
The exact accepted operation yields a historical observation without
a receipt. Its predecessor, even null, yields final no effect. Any
other head preserves the unresolved intent and blocks renewal.

Lean 4.19 checked the expiry, retry, receipt and approved-head rules
and the [provider decision](node:identity/lean/ProviderRenewal.lean).
The reviewed suite passed again with 47 daemon cases (one additional
child harness runs under its parent), 55 provider cases and one
transport case. A pinned loopback TLS fixture exercised stopped
renewal through the four head outcomes, including the same digest
and version under a different operation. The lost-reply test checked
early observations, a damaged answer and an impossible acceptance
at the deadline. The [SQLite check](node:agora-service/src/recovery_line/tests/admission_and_cas.rs)
reopened the provider after the owner's read alone advanced the clock
floor. It denied both a delayed initial write and an exact replay,
including rollback by one tick. These are complementary component
checks. They do not rerun the twelve deployments or qualify a clock.

**Local delegation check (2026-12-18).** The
[operator route](059-participant-and-nym-key-role-derivation.md#publishing-from-the-ordinary-daemon)
distinguishes a future grant, an expired grant and an unresolved
renewal before dispatch. The [device test](node:daemon/src/identity_host/vault_recovery_bundle/publication/device.rs)
used an active operator and sealed local credentials. Both `publish`
and `resume` reported HTTP 422 with `unavailable` and the specific reason
in all three cases. With a current grant the same journal returned
`empty`. The [response checks](node:daemon/src/endpoint_routes/identity.rs)
rejected local expiry as proof of `no-effect`. Only the stopped owner
ceremony can settle a pending write by provider observation.
This test exercises local admission and makes no claim about delivery
of an outstanding revocation.

#### Post-integration review (2026-12-17) {#p104-post-integration-review}

Node `06e9c426f` applies the [writer policy](node:storage-sqlite/src/writer.rs)
on each connection before the first transaction. Role history, the
provider clock and mailbox journals require effective FULL or stronger
synchronization and fullfsync on macOS. The provider also requires
DELETE and secure deletion. Admission and restart tests do not establish
physical persistence after power loss. Role journals require private
single-link files. Public V1 Vault pagination now normalizes old timestamps
to fixed-width UTC before using the time index.

Node `848e37a94` separates the [settlement decision](node:identity/src/recovery_line_record/settlement.rs)
from local I/O. The stopped ceremony exercises both prepared outcomes,
an observation one tick early and the sealed journal transition. The
[delegation model](node:identity/lean/ProviderDelegation.lean) checks expiry
against provider admission. The [renewal model](node:identity/lean/ProviderRenewal.lean)
owns the head fence. See [P059 publication](059-participant-and-nym-key-role-derivation.md#provider-recovery-authority)
for the no-effect result. The repair review exposes a successor refusal
and propagates storage failures.

Keep pure decisions in identity today. Extract `provider-recovery-client`
when a second host needs the same journal formats and reconciliation.
Share only deterministic decisions, bounded formats and typed outcomes.
Hosts retain TLS, unlocks, secret custody, clocks and durable effects.
Apply this boundary to [provider succession](#p104-provider-succession).
Dated records through Node `88114570d` remain accessible via the
[evidence index](node:docs/evidence/federation-cryptography/README.md).

#### Role history and Vault storage review (2026-12-18) {#p104-role-storage-review}

The [role journal](node:daemon/src/signer_integration/agreement/journal.rs)
writer restricts legacy owner-writable files with only additional read
bits to mode 0600 after checking the directory chain, owner, link count,
file type and descriptor identity. A read-only review leaves the profile
untouched. An oversized retained binding history withholds the successor.
A missing or unreadable required restriction still prevents repair.

The [settlement traces](node:identity/lean/snapshot-publication-settle-traces.txt)
include an acceptance at expiry and disagreement with a local predecessor.
The [Rust decision](node:identity/src/recovery_line_record/settlement.rs)
uses the same fixtures. See [P059](059-participant-and-nym-key-role-derivation.md#provider-recovery-authority)
for the operator response and retry contract.

The public V1 Agora Vault admits a durable writer before migration. On
reopen it counts malformed legacy timestamps and keeps those rows unchanged
while normalizing valid timestamps. The [DB10 inventory](node:docs/development/sqlite-opens.toml)
records direct SQLite opens in four host crates. A source marker cannot
establish effective settings or power-loss durability.

At Node `4d8bb5960`, local tests passed for the Agora binary (297),
identity (47), signer service (47), Schema Gate (217) and selected daemon
paths (192). One identity and three selected daemon cases were ignored.
Lean 4.19 and Rust agreed on all 12 settlement rows. An earlier parallel
repair test returned `Busy` once. The [publication lock](node:daemon/src/identity_host/vault_recovery_bundle/publication/journal.rs)
now releases ownership explicitly even with a duplicate descriptor open.
The regression and repair tests passed. The cause of the earlier refusal
remains unconfirmed. These checks do not renew runtime qualification.

#### Publishing a restriction after renewal (2026-12-18) {#p104-renewed-revocation}

After a separate diagnostic, a fresh participant revoked `participant/dh`
with Agora stopped and its device delegation expired. The owner exported
the signed bytes immediately. The receipt for version 2 covered a
snapshot without the restriction. On restart both `publish` and `resume`
returned HTTP 422 with `p059-provider-device-delegation-expired`.
Agora still attested to version 2. A mismatched renewal head failed.

The owner kept both device keys and explicitly approved the four Vault
operations. Renewal advanced authority from generation 1 to 2. A separate
ordinary publication added version 3 exactly once. After restarts the operator verified the
receipt and a separate history reader recovered the exact exported
revocation from Agora. The original recording opened under its distinct
`agora-vault` key. [Node observations](node:docs/evidence/federation-cryptography/2026-12-18-renewed-revocation.md)
cover one isolated deployment. [Correspondent adoption](#correspondent-adoption-receipt)
remains a separate decision for P104-013.

#### Story-010 recording on B (2026-12-17) {#p104-strict-vault-smoke}

P104-031 tracks the outstanding recording phase of the existing
[hard MVP](node:docs/MVP.md). The hosted [workspace workflow](node:.github/workflows/workspace.yml)
reports why it excludes the two-node `ad-smoke`. Neither hosted success
nor a historical commitment-only pass closes this phase. Supply
private V2 owner authority on B, submit through Messaging and the host,
require one stored entry at an independent Agora provider, then recover
the exact message after restart. A V1 commitment-only request must end
in `vault.failed-terminal` with zero new Vault writes. Retain the
pinned two-node results before claiming Story-010 and Alpha readiness.
Operational NTS qualification remains open under P104-005.

#### I2 when the revocation never left A (2026-12-17) {#p104-unpublished-revocation}

At Node `0a07c5126` the [history model](node:identity/lean/AgreementHistory.lean)
exhibited two histories with the same provider prefix. Even a fresh
answer about that prefix cannot tell B whether A revoked locally after
its last publication. Replay of bindings preserves an effective
revocation at a correspondent that did receive it.

The [local TLS pair](node:docs/evidence/federation-cryptography/2026-12-17-lost-revocation.md)
checked both the missing record and a published control. B accepted
the distinct index 2 successor in each. Index 1 stayed inactive.
After a further device cut and a process restart, R6 recovered the
original bytes with `RecoveryOnly` for the lost record and `Revoked`
for the delivered one. Live receive refused in both cases.
The [recording writer](#p104-uninformed-writer) checks the consequence
for an independently authorized correspondent.

#### Live delegations across two S027 restores (2026-12-17) {#p104-s027-device-pair}

Node `309909ca9` activated [separate S027 cuts](node:docs/evidence/federation-cryptography/2026-12-17-restored-devices.md)
for the owner and invited reader before either original delegation
expired. The manifests excluded both device pairs. On both replacements
ordinary publication and private open refused locally, first with
`p059-provider-device-not-prepared` and then with
`p059-provider-device-not-confirmed` after repeated preparation.
Neither check changed the provider's heads, versions or recording.
Both lines had spare ordinary capacity.

Each generation 2 cut preceded repair and admission of fresh keys.
After restart B held all four operations and C2 held LIST and GET.
B activated index 2 and published catalogs 4 and 5. The
[recording controls](#p104-s027-device-recording) used those same
profiles. This extends the [local custody tests](#p104-portable-live-devices)
through ordinary startup with the same provider. Provider succession
remains [separate](#p104-provider-succession).

**Local fixture review (2026-12-18).** A synthetic external
`ORBIPLEX_MODEL_ROOT` caused nine profile recovery failures. At Node
`8fc7b4c2f`, the [fixtures](node:daemon/src/profile_recovery.rs) bind
local model storage through configuration, including the layer in the
[trust review cut](node:daemon/src/profile_recovery/archive/restore/trust.rs).
With the variable unset, a literal external directory and a `{slot}`
template, each run passed 60 cases and skipped two. The external directory
stayed empty. The combined four-thread run passed 206 cases and skipped
the two child entry points and the separate CLI trial.
It included the [renewal check](node:daemon/src/identity_host/vault_recovery_bundle/publication/device/renewal/tests.rs)
that reads state and format under one lock after reopening. The cause
of the earlier `Busy` remains unconfirmed. These local runs leave
the deployment evidence above unchanged.

#### Exact retries in four stores (2026-12-17) {#p104-exact-retry}

Node `309909ca9` ran the [same five submissions](node:docs/evidence/federation-cryptography/2026-12-17-exact-retry.md)
through local P059 publication, provider CAS, private Vault PUT and
Messaging preparation. All twenty reads returned the first bytes.
Publication invoked its callback once. Reopening the line preserved
the original receipt and head even after a conflicting request.
The stores retain separate transactions and authority checks.

#### Driver order and restoration time (2026-12-18) {#p104-joined-order}

Node reader `050d845f7` checked the [December 16 series](#p104-recovery-series)
against the independent [driver and index pins](node:docs/evidence/federation-cryptography/2026-12-18-joined-order.md).
The driver ended diagnostics at 08:26:57 UTC and recorded all twelve
default profile replays before staging at 08:27:17. Fresh execution
started at 08:27:27 and ended at 12:26:38. These are the original
deployments. The observation adds no rooms or samples.

The six signed provider replies in each deployment agreed with the
restore summary. In the twelve fresh runs the owner saw 277–287 seconds
left at review and 273–285 at restoration. The final observation of B's
separate recording fell 2–10 seconds after expiry. Its display showed
zero remaining. The provider clock supplies these intervals. The
[mailbox observations](#p104-mailbox-series) still use fixture time.

The series covers the ordinary isolated path. The following controls
retain their own builds and inputs.

| Invariant | Additional observation | Limit |
| --- | --- | --- |
| I1 | An [in-flight request](#p104-i1-pending-read) and [still valid passports](#p104-joined-passports) failed after the cut. | The provider cannot revoke A's node identity. |
| I2 | [Loss of the head blob](#p104-same-build-head-loss) allowed R6 and blocked activation. The [lost revocation pair](#p104-unpublished-revocation) excluded the predecessor. | An unpublished restriction can remain unknown. |
| I3 | [Two epoch changes](#p104-i3-two-switches) preserved the effective floor through six reopens. | Synthetic time covers selection only. |
| I4 | [Outbound decisions](#p104-i4-outbound) and [interrupted submissions](#p104-006-interrupted-writer) separated a possible PUT from a confirmed effect. | A later refusal cannot settle a prior attempt. |
| I5 | [Retirement and restore](#p104-i5-retired-event) refused the original event without new peer data. | This establishes local denial. Physical erasure across copies remains open. |

The reader shares the signed page checks and exact JSON comparison
with the owner tools. The series reader owns the ordering of deployment
logs. A timestamp from those logs cannot authorize a provider operation.

P104-013 repeats the [series check](node:tools/acceptance/fed-crypto/README.md#replay-all-twelve-replacement-cells)
with `--require-default-pack`, `--index-sha256` and `--series-sha256`
on fresh inputs after cutover. P104-011 checks production admission
separately. Operational NTS and deployed retention remain open.

#### Recovery in twelve fresh federations (2026-12-16) {#p104-recovery-series}

The [combined series](node:docs/evidence/federation-cryptography/2026-12-16-joined-matrix.md)
at Node `2644ac95a` and Orbidocs `396f48fa` ran all twelve diagnostic
deployments before the first fresh one. Both phases used the same
optimized Linux arm64 daemon and services. The reader counted 24
federations, 24 directories and 48 separate service issuers.

Every fresh deployment cut both old devices at generation 2. At
generation 3 B could use all four Vault methods and C2 could list and
read. The old owner's DELETE returned HTTP 403. The ordinary append
returned HTTP 503 at capacity. B chose base 2 against head 6 and
committed repair 7. Exact retry consumed no additional reserve. B
activated index 2. C2 retained historical access only.

Reader `14787f407` checked each default pack against its activation,
including two root signatures. The default profile returned HTTP 403
on preparation and withheld submission without changing the row count.
The [recording measurements](#p104-recording-series) and
[mailbox observations](#p104-mailbox-series) use those same deployments.
The separate [lost head](#p104-same-build-head-loss) and
[interrupted repair](#p104-interrupted-successor) trials exercised
different outcomes. The [provider change](#p104-provider-succession)
remains unsupported in v1.

#### Earlier comparisons

[I1](#p104-i1-pending-read) matched 25 decisions through a provider restart. The
[default profile](#p104-default-recording-replay) withheld B's entry across
restart. The provider refused [both old devices](#p104-vault-windows) across
restart and succession. The [combined replay](#p104-replacement-matrix) bounded
the initial activation deadline in 24 deployments.
[Nym recovery](#p104-joined-nyms) preserved the selected history without
activating P059 on C2.

[All 21 binding traces](#p104-binding-writer) reached the recording writer.
Owner and writer share [one head decision](#p104-head-policy).
[Head loss](#p104-catalog-observations) and the [repeat on the joined
build](#p104-same-build-head-loss) preserved R6 and blocked the replacement
writer. B used the [base partition](#p104-owner-window-review) for
[owner history](#p104-joined-recording-history) in
[66d/f](#p104-joined-owner-window) and followed
[both cursors across restarts](#p104-owner-pages) before repair.

[Case recovery](#p104-hosted-case-recovery) from
[older bases](#p104-case-key-repair), [bundle](#p104-joined-bundle-candidate)
and [direct](#p104-joined-provider-export) pin adoption,
[private handoff](#p104-joined-warning) and
[receiver review](#p104-request-status) have separate results.
[69d/f](#p104-joined-request) matched B’s export to the receiver history.

#### Interrupted repair with a successor (2026-12-16) {#p104-interrupted-successor}

In [two complete-history runs](node:docs/evidence/federation-cryptography/2026-12-16-interrupted-successor.md)
B stopped without a receipt after Agora committed version 7. After
restart and expiry of the first 300-second authorization, B renewed
the same operation. OpenSSL verified both signed requests and the
provider receipt. The acceptance time and reserve charge stayed fixed.

B refused activation until enrollment. At generation 3 it activated
key index 2 and stored one new recording. B and the replacement
grantee recovered the original 1,140 bytes. B also recovered the
new 1,158 bytes. [Known revocations](#p104-interrupted-repair) and
[missing history](#p104-same-build-head-loss) still block activation.

#### Ordinary byte limit on the joined build (2026-12-16) {#p104-same-build-byte-limit}

The [two deployments](node:docs/evidence/federation-cryptography/2026-12-16-joined-byte-limit.md)
repeated the [December 2 case](#p104-combined-protected-theft) with
four ordinary version slots still free. In the fresh run A's 61,917
bytes exceeded the remaining 23,744. The ordinary head stayed at 6.
After the cut B repaired from base 2 using 74,080 reserved bytes.
Exact replay preserved head 7 and its charge. B and the replacement
grantee recovered the original 1,140 bytes. After activation and a
separate increase in ordinary capacity B stored and recovered another
1,158 bytes. The [missing head](#p104-same-build-head-loss) and the
timing series use separate deployments.

#### Loss of the latest snapshot on the joined build (2026-12-16) {#p104-same-build-head-loss}

In both [storage-loss deployments](node:docs/evidence/federation-cryptography/2026-12-16-joined-head-loss.md)
the provider retained the acceptance for 6 after losing its ciphertext.
B selected base 2 and committed repair 7 against 6, preserving the
revocation from 5. The incomplete review blocked participant activation
and writer installation. After restart the provider refused A's DELETE.
After B restored the marker, both B and C2 recovered all 1,140 bytes
via R6. Both store observations showed one unchanged entry and the
same charge per deployment. The intact-history timing series runs
separately.

#### In-window refusals at the joined provider (2026-12-16) {#p104-joined-passports}

The [hosted tests](node:docs/evidence/federation-cryptography/2026-12-16-joined-passports.md)
ran twice on the Agora binary from Node `2644ac95a` with Orbidocs
`396f48fa`. Each trial started with independent storage. The owner
and grantee each used a passport before the cut. The provider then
refused both old devices after the cut, after restart and after
succession. The shortest remaining validity after any batch was 98 s.
Entry counts, tombstone counts and charged bytes stayed unchanged.
[Expiry without a cut](#p104-passport-expiry) and the
[two-provider case](#p104-provider-scope) also passed. The service
tests ran separately from the replacement measurements.

#### P104-004 observations before the combined repeat (2026-12-16)

Both [N100/J100 repeats](#p104-provider-repeat) repaired a full line.
[Writer observations](#p104-catalog-authority) matched the delegations
before and after each cut. [Two providers](#p104-provider-scope) kept
separate lines across a cut.

Provider change is unsupported in v1
([P104-030](#p104-provider-succession)).
[An omitted nym](#p104-entry-continuity) remained ineligible after repair.
[Process exit](#p104-copy-process-exit) preserved the pending charge.

[Protected heads](#p104-managed-retention-basis) matched the owner history
in 24 runs. [S027](#p104-portable-live-devices) withheld both local leases
on B for owner and grantee. [I1](#p104-i1-pending-read) matched 25 provider
decisions across restart.

[Passport expiry](#p104-passport-expiry) preserved the delegation.
[I2](#p104-i2-final-authority) matched 11 decisions.
[R6 after the cut](#p104-i2-post-cut-r6) preserved three live refusals.

P104-013 owns [correspondent adoption](#correspondent-adoption-receipt).

#### Joined N100/J100 repeat (2026-12-16) {#p104-provider-repeat}

The [diagnostic and fresh runs](node:docs/evidence/federation-cryptography/2026-12-16-joined-provider.md)
used Node `771a05354` and Orbidocs `3b5b0ff9`. Each replaced the owner's
and grantee's devices at one provider. Repair advanced head 6 to 7 from
base 2 under full ordinary quota. The retry incurred no second charge.
The former device received HTTP 403 on DELETE. B activated successor
index 2. C2 recovered 100 signed records without live P059 authority.

B and C2 read all 1,140 original bytes. The default profile withheld
submission and left the row count unchanged. The admitted B worker
added one recording. All eight timed reads and eight separate Linux
I/O reads met their limits. The other eleven cases retain the
[previous matrix results](#p104-replacement-matrix).

The two runs verified fourteen signed Matrix events. Each reopened
both payloads with exact bytes. Four receiver refusals produced zero
INAC admissions and zero peer cache entries. The clock was a fixture.
Operational NTS and production admission remain open.

#### One phrase at two providers (2026-12-15) {#p104-provider-scope}

The [M1 report](node:docs/evidence/federation-cryptography/2026-12-15-provider-scope.md)
covers the [P059 enrollment rule](059-participant-and-nym-key-role-derivation.md#device-enrollment-and-explicit-publication).
At Node `c393e6771` a different provider CID could not replace an
enrollment by direct preparation, preparation with a bundle candidate
or restored preparation, even with matching evidence. A fresh profile
still needs independently confirmed evidence of the original provider.

The same synthetic participant derived separate lines at two local
Agora processes. Each refused the other's signed lookup on an
admitted line. Each returned its own version 1 at the same address
before and after restart. A cut at the first provider removed both
delegates there. The second kept its generation, delegates and scope.
The same second-provider passport still read its entry after both
providers restarted again.

#### Recovery provider succession (P104-030) {#p104-provider-succession}

**Changing providers is unsupported in v1.** M1 replaces a device at
one pinned provider. Existing data and rights stay there. Another
provider requires fresh admission, a separate line and reissued grants.
The same phrase derives different owner keys and a different line for
the new provider CID.

Loss or retirement of a sole provider can require succession even if
the deployment never needs a quorum. Use one transition model with
P104-029 for the move from one singleton set to another. The shared
model can be developed before quorum support. Define the owner's
evidence for the recoverable base and its limits when the old provider
cannot cooperate. Distinguish the old line's intended terminal state
from an observed cut. Never infer revocation, deletion or a complete
history from silence. Model interruption on each side of the switch
before implementing the transfer.

#### A readable head omits an anchored nym (2026-12-15) {#p104-entry-continuity}

At Node `bf8c93720` the [I2 scan](node:identity/lean/EntryCoverage.lean)
and the daemon agreed on [22 histories](node:identity/lean/entry-coverage-traces.txt).
Given a complete, authenticated catalog, the scan returns the first
acceptance of an uninterrupted entry. Versions before that acceptance
may omit it. The Rust replay uses scratch views of opened snapshots.

One [TLS scenario](node:daemon/src/identity_host/vault_recovery_bundle/publication/device/review/tests.rs)
checked [P059](059-participant-and-nym-key-role-derivation.md#provider-private-entry-successors)
with signed versions. The chosen base contained a nym absent from both
later versions, including the readable head. B recovered its original
anchor. Review reported `history-incomplete` and activation returned
`entry-candidate-missing`. At the same instant the original generation-one
key had no live authority and the successors of a different nym and a
routing subject both had it. Protection evidence came from the fixture.
This check concerns authority after repair.
[Missing head bytes](#p104-catalog-observations) have separate recovery evidence.

#### Passport expiry with the device still admitted (2026-12-15) {#p104-passport-expiry}

At Node `c7329e640` the [model](node:identity/lean/VaultPassport.lean)
and the SQLite test use an exclusive deadline. The provider admits LIST
one second earlier and refuses it at the deadline, including after reopen.
A fresh passport for the same holder and generation admits LIST then.

The [hosted check](node:docs/evidence/federation-cryptography/2026-12-15-vault-passport-expiry.md)
isolates expiry from the [device cut](#p104-vault-windows).
The original passport lost GET and PUT before restart, after restart
and after refresh. Replaying the expired issuance request initially
closed the connection. The client correctly reported an unknown outcome.
The provider now returns the [S008 refusal](../60-solutions/008-agora/008-agora.md#private-vault-passport)
for a definite denial. The fresh passport retrieved the exact entry
and admitted the previously refused PUT. This checks stored bytes.
The [joined recovery results](#p104-replacement-matrix) retain their
own executable pins and scope.

#### I2 at the final authority read (2026-12-15) {#p104-i2-final-authority}

At Node `7c1bc8da4` the [successor model](node:identity/lean/RecoverySuccessor.lean)
and the daemon agreed on [eleven decisions](node:identity/lean/recovery-activation-trace.txt).
The TLS fixture replayed the same device acceptance and repair head.
The final signed observation advanced the generation from 3 to 4
and removed both delegates. Before the original window expired, the
loaded participant role and the reloaded participant, nym and routing
roles all refused live use. The prior revocation remained recorded.
The [fixture report](node:docs/evidence/federation-cryptography/2026-12-15-successor-activation.md)
covers a successfully persisted local decision. The separate
[deployment replay](#p104-replacement-matrix) covers initial activation.

#### R6 after the device cut (2026-12-15) {#p104-i2-post-cut-r6}

At Node `1d5d21af5`, after the [same cut](#p104-i2-final-authority),
a new process opened the participant’s original test envelope on B
without a stored mnemonic or a running provider. The local result
carried `Revoked` and matched the original plaintext. Live receive
with the old key returned `Revoked`. The three successor leases still
refused live use before expiry. The [fixture report](node:docs/evidence/federation-cryptography/2026-12-15-successor-activation.md#local-participant-read-after-the-cut)
separates the P104-008 file read from the eleven I2 decisions.

#### I1 at the device cut and receipt retry (2026-12-15) {#p104-i1-pending-read}

At Node `742152080` the [provider model](node:identity/lean/ProviderDelegation.lean)
and the [Agora process](node:agora-service/tests/private_recovery_host.rs)
matched [25 decisions](node:identity/lean/provider-delegation-trace.txt).
The provider denied a GET signed before the cut and sent after it
on the same TLS connection. Both the delayed CAS and exact CAS retry
were denied before and after restart. Retrying the signed cut returned
the original generation and acceptance time. The owner remained cut
and the grantee read the exact first version throughout.

The [macOS report](node:docs/evidence/federation-cryptography/2026-12-15-vault-passport-windows.md#owner-cut-during-a-pending-get)
distinguishes loss of the reply at the caller from network failure.
The fresh local profile repeated the trace with the same executables.
The [Linux method checks](#p104-vault-windows) retain their earlier scope.

#### Default recording profile after import and restart (2026-12-15) {#p104-default-recording-replay}

At Node `d50d4856b` the [profile replay](node:docs/evidence/federation-cryptography/2026-12-15-replacement-outcomes.md#default-profile-control)
matched both refusal checkpoints to the persisted version-one
`orbiplex-main` state in each of the 24 deployments. All 48 default
and isolated root digests were distinct. Each synthetic default
profile refused PREPARE and withheld first disclosure for B's source
and entry after participant import and again after unlocked restart.
Vault rows stayed unchanged. Isolated B without the pin also refused.
After readmission the worker stored the prepared entry once.

Both reads of the [same matrix](#p104-replacement-matrix) agreed.
The daemon verified the default pack at activation. Replay checks
its retained state and receipts. The [old passport tests](#p104-vault-windows)
share the Linux provider binary and ran in separate processes.
Production deployment, replica coverage and operational NTS remain open.

#### Binding selection through the recording writer (2026-12-15) {#p104-binding-writer}

At Node `135151779` the [Lean model](node:identity/lean/BindingWrite.lean),
the signed history selector and the
[daemon writer](node:daemon/src/vault_recording/binding_traces.rs) used
the same [21 cases](node:identity/lean/binding-write-traces.txt).
The [shared test setup](node:identity/tests/support/binding_write.rs)
built signed histories with distinct keys for competing successors.
Six preparations selected the expected owner, basis and key. Each
reopened to the exact input. The writer returned eight unavailable,
five conflict and two revoked decisions before producing an entry.
Cases cover prepublication, the exact transition, loss of a durable
floor, rollback, expiry, effective revocation and both delivery orders
for competing successors.

The test supplies the durable clock and basis. It exercises
`prepare_current_recording` and `open_recording` locally. The
[joined deployments](#p104-joined-catalog) separately cover provider
effects, restart and replacement.

#### One provider head decision (2026-12-15) {#p104-head-policy}

Node `62b38c357` applies the
[S008 head policy](../60-solutions/008-agora/008-agora.md#recovery-head-policy)
through the same [reader](node:agora-recovery-transport/src/lib.rs) for
both owner recovery and delegated publication. Head, history and passport
requests share the pre-send size, provider and exact-byte check. Each
response keeps its own proof and effect rules. This change introduces
no new wire fields or durable state transitions.

The [identity tests](node:identity/src/recovery_line_record.rs) distinguished
a signed empty head from zero or extra answers. They refused duplicate
pins, an unsupported threshold, a foreign provider or signature and a
malformed singleton. The [host test](node:agora-service/tests/private_recovery_host.rs)
refused a different valid query and a mismatched pin. After the cut the
owner reconciled a repair whose response it had discarded. After restart
the new writer observed the repaired head.

Rust 1.88 passed 45 identity, seven transport, five hosted provider and
45 daemon bundle tests. Two ignored entries cover a Genesis file producer
and a child started by its parent. The light gate passed. Strict Clippy
reported diagnostics outside the change. These local runs leave joined
qualification open. P104-029 owns any move beyond one provider.

#### Paginated owner review after a cut (2026-12-14) {#p104-owner-pages}

[Diagnostic 67d2 and fresh deployment 67f](node:docs/evidence/federation-cryptography/2026-12-14-owner-pages.md)
used Node `d28ccda10`, reader `b84812465` and Orbidocs `6f48be89`.
After restart the provider denied A's DELETE before expiry. Clean B
used base 2 at head 6 to read two deletion markers and four PUTs,
one item per page. The provider restarted after the first page of
each series. All four version digests matched Messaging and the
accepted rewraps. Both reads left the repair reserve available.

B extended the first window and finalized the second entry. After
repair to 7 and restart, B restored the first recording with eight
seconds remaining. A further restart showed one terminal marker
and three surviving versions. The current owner had opened version 3
before loss. The selected base only authorized version 1. The
replacement grantee opened version 2. Both R6 outputs matched the
original 1,140 bytes. The earlier 67d stopped on an incorrect
expectation of version 3 for B and remains a partial diagnostic.

OpenSSL verified 13 signed requests and 13 signed replies per run.
All 24 changed-time controls failed signature verification. The
[page contract](../60-solutions/008-agora/008-agora.md#recording-owner-history)
gives an observation per transaction. Completeness here follows
from the known inputs and absence of concurrent writers. Public
lookup, P104-013 and production admission remain separate.

#### Joined review before repair and after expiry (2026-12-14) {#p104-joined-owner-window}

[Diagnostic 66d and fresh deployment 66f](node:docs/evidence/federation-cryptography/2026-12-14-joined-owner-window.md)
used Node `8652206f1`, reader `09940e0b9` and Orbidocs `329a8f0a`.
After restart the provider denied A's DELETE with HTTP 403 while the
old interval was still open. B located the owner partition in the
selected base 2. At head 6 the displayed windows had 287 and 286 seconds
left, respectively. Neither read consumed the repair reserve. The
marker and original PUT history matched across the repair to 7.
Both pages were complete in this single-entry fixture.

After restoration, the owner and grantee recovered the same 1,140 bytes.
B wrote one new recording. After its automatic disposal and restart
B saw `finalized` and zero seconds for that second entry. Both restore
and read were refused. The first entry remained readable. OpenSSL
verified both signature components on all twelve retention replies.

All eight C2 samples met their limits in this cell. Each deployment
verified seven Matrix PDUs and reopened 26 and 12,288 bytes after
restart. The fixture clock leaves operational NTS open. Production
admission and P104-013 remain separate.

#### Owner partition and window review (2026-12-14) {#p104-owner-window-review}

On Node `8652206f1`, a stopped B can locate the selected base's owner
partitions in `recordings/writer-review` before repair. The
[private window review](../60-solutions/008-agora/008-agora.md#recording-owner-retention)
uses the pinned provider's signed observation time for each page.
A hidden entry with one second remaining, expiry at the boundary and
early finalization returned 1, 0 and 0 seconds. Canonical encoding of
the nested page reproduced the exact signed bytes and continuation.
An attempted finalization through the review command produced no signed
file. Sixteen library tests and fourteen CLI tests passed.

The [previous deployments](#p104-joined-recording-history) used the
signed receipt command. Both archived pages gave 285 seconds by
subtracting `observed/at` from `recover/until`. The [next pair](#p104-joined-owner-window)
used B's selected partition before repair and verified complete pages.
[67d2/f](#p104-owner-pages) followed both continuations across restarts.

#### Installed owner history before restore (2026-12-14) {#p104-joined-recording-history}

[Diagnostic 64d and fresh deployment 64f](node:docs/evidence/federation-cryptography/2026-12-14-joined-recording-history.md)
used Node `f862a123c`, acceptance reader `f33bc5879` and Orbidocs
`7376dec6`. The stopped replacement inspected the hidden recording
after cutting A and before restoring it. The provider signed a marker
page, one history page and the restore result. OpenSSL checked both
components on all six retained replies. In each run the original entry
digest matched Messaging, the acceptance second fell within the PUT
trace and the generation-one device matched the original enrollment.
Here the same device recorded and hid the entry. The
[hosted check](#p104-recording-owner-history) covers distinct devices.

A's second DELETE received HTTP 403 after restart before the original
expiry. The owner and grantee recovered the same 1,140 bytes. One new
write brought the count to two. The C2 reader stayed within the limits
in all eight samples across both deployments. This checks one cell.

Each deployment also verified seven signed Matrix PDUs and reopened
the direct and fragmented inputs byte for byte after restart. The
[issuer checks](#p104-joined-warning) again observed revisions 1, 2
and 2. Operational NTS and production admission remain open. The
previous pair passed its original checks and was refused when the
new signed history was required.

#### Owner review of retained PUTs (2026-12-14) {#p104-recording-owner-history}

In Node `f862a123c`, the [owner history](../60-solutions/008-agora/008-agora.md#recording-owner-history)
returns the original writing device for each retained version. The
[provider process test](node:agora-service/tests/private_recovery_host/owner_history.rs)
read three exact PUT digests across three pages after restart and
device cut, including a hidden recording. The replacement delegate
could not request owner history. Its later deletion moved the marker
to generation three while the PUTs kept generation one. Finalization
left two versions with the same content digest.

The signed 16-row fixture used 13,349 of 16,384 bytes. The SQLite
seek after a fixed cursor used 68 VM instructions with both zero and
4,096 earlier rows. These counts describe the fixture. The Rust 1.88
checks passed 51 Agora library tests, five hosted tests, 44 identity
tests (one ignored), 217 Schema Gate tests and two daemon retention
tests. The hosted check used the transport client. The subsequent
[installed ceremony](#p104-joined-recording-history) used the stopped CLI.

#### One case key through two recovery paths (2026-12-14) {#p104-hosted-case-recovery}

[Diagnostic 59d2 and fresh run 59f](node:docs/evidence/federation-cryptography/2026-12-14-hosted-case-recovery.md)
used Node `087640a92` and Orbidocs `f1e0b448`. In each deployment the
S026 fixture bound a synthetic case with recovery disabled. A's operator
enabled recovery through the daemon. A restarted without a stored phrase,
published to the independent Agora provider and exported a local bundle.
Both source paths used `require`.

Two empty case stores received the same key independently. Provider B
used the phrase and an independent pin. After the cut it selected
readable version 2, repaired head 6 to 7 and installed the confirmed
head under `account`. Local B imported the bundle under `require` with
networking disabled. Each reported one `imported` entry. Both reopened
the expected public key and included that case in a fresh export after
restart. The first diagnostic stopped at a 403 on provider B without a
local operator binding. Both completed runs check that refusal before
establishing a new binding.

The [reader](node:tools/acceptance/fed-crypto/case_projection_readback.py)
checked both 18-file manifests and four cold exports. These runs
exercised complete provider history. The tests below cover a key present
only in the older base and replay after erasure. Case issuance and
joint qualification remain outside this result.

#### Case keys in an older repair base (2026-12-14) {#p104-case-key-repair}

Node `087640a92` checked [accounted installation](059-participant-and-nym-key-role-derivation.md#installing-the-repaired-local-vault)
in four daemon repair scenarios. Of the three source snapshots only
version one carried the opted-in case key. After a lost receipt and
repair replay, the projection had different sealed bytes. A stale
head stopped installation before case custody existed.
The current head yielded one `imported` outcome with the expected digest.
Reopening custody reproduced the original public key. Rebuilding the
missing `latest` pointer and repeating installation
each yielded `already-present`. After local erasure a further replay
yielded `erased-locally`. The Vault bytes stayed identical and the
operational Vault contained no recovery projection.

A separate daemon test prepared a provider publication with `require`
after removing the stored mnemonic. The signed readback supplied the
same case key to a fresh store. The [local bundle](#p104-local-provider-candidate)
test used the same [case fixture](node:daemon/src/identity_host/vault_recovery_bundle/case_fixture.rs)
across processes. Rust 1.88 passed 49 filtered daemon tests
(2 ignored) and 36 case-key service tests. The repair scenarios
used a test provider. The [joined deployments](#p104-joined-bundle-candidate)
did not establish a nonempty case projection at the deployed provider.

#### Deployed bundle transfer to B (2026-12-14) {#p104-joined-bundle-candidate}

The [stopped reader](059-participant-and-nym-key-role-derivation.md#vault-recovery-bundle-v2)
ran on Node `2b1832975` and Orbidocs `a86df7a6` in 57d and 57f. After
the second publication A exported a local bundle. B bootstrapped from
the phrase without mounting A. Its operator supplied the bundle and
the separately recorded capsule digest. Extraction reproduced the
provider export (4609 and 4607 bytes respectively) with mode 0600.
The reported generation 1 matched A. Interchanging the capsule and pin
digests failed at their respective checks without enrolling B.
Separate fingerprint and designated-copy approval prepared new keys.

In each deployment B recovered from version 2 after loss of the head
blob at version 6. The owner repair to version 7 was charged once.
A's DELETE returned 403. Only the confirmed successor at index 2
activated. B and C2 read the same 1140 bytes locally. The ordinary
worker stored one new recording. All four C2 samples per run met the
local budget. The [full matrix](#p104-native-receive-retake) has a
different scope.

The same pair verified 14 signed PDUs. Each restart recovered the
26-byte direct input and the 12288-byte fragmented input. OpenSSL
checked the roster and B's binding, epoch and revocation. Both clocks
were fixtures. The deployment exercised extraction. The separate
[local test](#p104-local-provider-candidate) covers case-key import,
and [direct transfer](#p104-joined-provider-export) covers loss without
a local bundle.

Node `df9c2fdd8` added the [paired reader and replay instructions](node:docs/evidence/federation-cryptography/2026-12-14-joined-bundle-candidate.md).
The two technical baselines under
`fed-crypto/transfer-pin-20261214/{57d,57f}/retained-joined` contain
112 manifest entries each. The fresh manifest SHA-256 is
`c757d37c2f975fc72b45aa7544dbec3ec5eb9a7eef9b2d49709ad74c9336ce94`.
The fresh preflight pins the diagnostic manifest. With bundle transfer
required, the reader rejected the older direct pair.

#### Provider candidate in a local bundle (2026-12-14) {#p104-local-provider-candidate}

Node `2b1832975` exercised the [P059 local bundle](059-participant-and-nym-key-role-derivation.md#vault-recovery-bundle-v2)
in separate daemon test processes. After removing the stored phrase,
A exported the same kinds of Vault and case data with and without a
provider enrollment. B recovered both across restart. The older payload
returned `pin-unavailable` on extraction. The new payload reproduced
the exact pin file including trailing whitespace, with mode 0600.
Neither import nor extraction enrolled B. The capsule fingerprint
failed as pin evidence. Independent confirmation prepared fresh keys.
A separate enrollment fixture retained generation 7 and accepted only
the original 32 KiB transfer when completing older metadata.

The filtered daemon run passed 112 tests with 4 ignored. Clippy for
the daemon and the light workspace gate passed. This checks local
recovery and the stopped CLI parser. The [joined runs](#p104-joined-provider-export)
used the provider export directly. The [deployed retake](#p104-joined-bundle-candidate)
subsequently covered transfer to B.

#### Joined enrollment from the provider (2026-12-14) {#p104-joined-provider-export}

On Node `a87326f75` and Orbidocs `cb8cb4cf`, two new isolated
deployments used [the installed exporter](#p104-provider-pin-export).
The stopped Agora produced the candidate twice before line admission.
Each pair matched its own operator bytes and fingerprint, including
the final newline in the digest. Neither export created the line
database. The two deployments used different providers and pins.

In each deployment A compared the fingerprint, C and C2 used designated
copies and B required both sources. All four refused conflicting inputs
before enrollment. Eight distinct device keys matched the two
[device cuts](#p104-joined-device-cuts). The provider refused the old
owner's DELETE after restart. With ordinary quota exhausted, repair
advanced head 6 to 7 from base 2. A retry incurred no second charge.

B and C2 each recovered all 1,140 original bytes. The worker stored one
new recording. Both managed copies expired under the 300-second policy.
All four local C2 reads per deployment met their limits. Independent
replay verified seven signed PDUs per deployment and both components of
B's three records. The direct and fragmented payloads reopened exactly
after restart (26 and 12,288 bytes).

Six additional Agora deployments repeated all three [address
cases](#p104-recovery-addresses) in a diagnostic and a fresh series.
B retained the address only for loss without a later confirmed rotation.
The six providers used distinct pins and the devices used 48 distinct
keys. All 18 local reads matched exactly. The theft cases used synthetic
protection observations.

The P104 recovery and mailbox owners retain two 111-file synthetic
baselines under `fed-crypto/ordinary-pin-20261214` for P104-013.
The fresh preflight pinned the diagnostic manifest. See the
[Node report](node:docs/evidence/federation-cryptography/2026-12-14-joined-provider-export.md)
for binary pins, timings, address manifests and replay instructions.

| Collection | Manifest SHA-256 |
| --- | --- |
| `56d/retained-joined` | `807dd3afdef049664b2663a519162e581975f57062b9ba8b1e91e62c95a8d1f0` |
| `56f/retained-joined` | `00c1fdc183dd1392c88825bd72d36a0bd6ffed9729e7bb4b48dd612eb0963c23` |

The operator comparison and provider drew on the same synthetic inputs.
Independent operator provenance, federation policy ingestion and provider
migration remain separate. The clock was a fixture. Operational NTS and
joined qualification remain open.

#### Stopped provider pin export (2026-12-14) {#p104-provider-pin-export}

**Transfer stability (Node `a87326f75`).** The first local test compared
two exports by the same binary. A comparison with sorted operator bytes
failed on `20c060574` when the dependency graph enabled JSON insertion
order. Sorting all object keys at export restored exact agreement.
All five host tests passed again. Readers still hash the original file.
The joined reader checks declared exports against the deployed binary,
the operator digest and all four enrollments. The 130 acceptance-tool
tests and replay of the preceding pair passed. That pair used the earlier
fixture producer.

On Node `20c060574` the [stopped Agora](../60-solutions/008-agora/008-agora.md#recovery-provider-host)
exported the same bytes twice before first admission. Its line database
remained absent. A separate daemon profile created a participant without
retaining the mnemonic. After shutdown the [device command](059-participant-and-nym-key-role-derivation.md#device-enrollment-and-explicit-publication)
refused a mismatched fingerprint, then adopted the exact stdout including
the final newline. The provider CID and digest matched. An existing device
refused replacement even with a matching designated copy for the new pin.

A different valid provider CID, invalid route, mismatched server name,
unrelated root, extra field or mismatched TLS key yielded no candidate.
Five provider tests, 26 device tests and one transport test passed on
Rust 1.88. The standalone receipt child was excluded. The Node light
gate and targeted Clippy 1.98 passed. Clippy 1.88 and 1.99 reported
existing diagnostics in other daemon code.

The host and participant ran locally. The test derived its comparison
digest from the candidate. It checks the handoff and leaves independent
provenance to the operator. The [earlier deployments](#p104-joined-pin-adoption)
used a fixture producer. The [joined retake](#p104-joined-provider-export)
used the ordinary export.

#### Previous recovery checks

[Both device cuts](#p104-joined-device-cuts)
repeated on the [updated provider](#p104-joined-signer-roster) and matched
the [enrolled keys](#p104-joined-pin-adoption) and the [signed deletion
markers](#p104-recording-restore-replay). [Both loss cases](#p104-recovery-addresses)
admitted only the confirmed successor. The [missing-head control](#p104-006-stopped-writer)
retained R6 and withheld live authority. [Joined discovery](#p104-joined-epoch-discovery)
preserved the sender journal.

**Operator approval of the provider pin (2026-12-13, Node `fec0f8b3a`).**
The [P059 enrollment](059-participant-and-nym-key-role-derivation.md#device-enrollment-and-explicit-publication)
tests exercised the stopped command with a fingerprint, a designated
copy and both together. Different bytes, a conflicting fingerprint and
a second name for the candidate stopped enrollment. The restored-device
test resumed an interrupted installation with both sources. A retry kept
the original decision. A legacy record retained its keys without gaining
an invented approval time. The device suite passed 26 tests with one
ignored. This checks local adoption. Independent provenance remains the
operator's responsibility. Federation policy ingestion, provider succession
and joined qualification are outside this result.

**Earlier qualification references (2026-12-13).**
[Both enrolled backends](#p104-joined-managed-disposition) kept the repair base
and released expired copies once. The [optimized joined retake](#p104-joined-c2)
repeated the [profile comparison](#p104-profile-comparison), refusal after
restart and repair under full quota.
[Three fresh deployments](#p104-006-stopped-writer) preserved the old-device
refusal and exact R6. Only a complete history admitted the successor. A
[local hold](#p104-local-participant-hold) preserves R6 before signing.
[Older-base repair](#p104-repair-revocations) retained
[both offline participant revocations](#p104-hosted-repair-inputs) in one
reserve write. The [three-scope retake](#p104-hosted-entry-repair) preserved
both [private revocations](#p104-private-entry-revoke) through enrollment and
reproduced the [exports](#p104-private-revocation-export) on B.
[Interrupted repair](#p104-interrupted-repair) reconciled after expiry without a
second acceptance. The [paired replay](#p104-paired-replay) checked the original
signed restoration. The [hosted receipt checks](#p104-hosted-receipt-checks)
matched all four digests against versions 6 and 7 on the two stopped devices.
P104-013 owns [P059 correspondent adoption](#correspondent-adoption-receipt).
The [mailbox advisory](#p104-mailbox-incident) leaves node succession separate.

**Delivery boundary (2026-12-13).** The 2026-11-30 review assigned
scoped delivery to the first live family. P104-004 covers local enforcement,
signed export and provider publication. P104-013 owns delivery, retry
and [adoption receipts](#correspondent-adoption-receipt) at the live
P059 consumers. These checks do not gate P104-004. Earlier reports of
missing correspondent receipts remain accurate for those runs.

**Prior tracker references through 2026-12-13.**
The [mailbox advisory](#p104-mailbox-incident) keeps node authority separate.
The installed provider preserved the cut and reconciled the reserved repair
after expiry with seven accepted versions. The
[paired current-source retake](#p104-agora-paired-current-1211) reproduced
old-A refusal after restart in both complete-history and missing-head cells;
only the former activated an indexed successor. The
[stock release retake](#p104-optimized-stock-recovery) confirmed reserve
repair, successor activation and independent owner and grantee recovery.
[Managed-copy expiry](#p104-agora-release-managed-copy-expiry) was repeated
on that build. The
[hosted writer conflict retake](#p104-hosted-competing-writer-bindings)
verified both orders, ordinary Messaging refusal after daemon and provider
restart, zero new Vault recordings and exact local R6 recovery. The
[current-source joined readback](#p104-agora-joined-current-restart) also
repeated B cut, reserve repair, protected-pin refusal across restart and
exact grantee recovery. The
[fresh old-A method matrix](#p104-agora-old-passport-current-1211) repeated
six denials after the cut and restart with unchanged Vault effects. The
[exact-size two-wrap retake](#p104-006-two-wrap-exact-limit) repeated cut,
repair and R6 with a larger signed recording. Joined qualification remains
open.

#### Scoped mailbox discovery (2026-12-13) {#p104-mailbox-discovery}

Node `1185a5afb` implemented the [S023 reference](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-advertised-epoch).
The [sender tests](node:daemon/src/ad_host_wiring/mailbox_send/tests/discovery.rs)
signed a scoped advertisement, passed it through egress and ingress, and
recovered the two exact records. Resolution left the issuer revision intact.
Only the private feed advanced it. The earlier epoch remained selected
before the successor boundary. Replaying the pair after a committed
revocation preserved that restriction.

The route still resolved without a sender signing key or journal and
recreated neither file. A missing feed configuration, wrong federation or
recipient, partial clock coverage, changed hint, invalid epoch proof with a
matching advertised digest, mixed pair or oversized input gave no result.
The initial absence check found a journal created by the test setup.
The retake removed it before resolution and checked both paths afterwards.

The incident advisory and discovery reuse the same four-field parser.
Discovery also verifies the signed advertisement and the paired records.
The sender retains the existing ordered admission and selection rules.
No new database effect or state transition was added.

On macOS, 83 daemon tests passed across mailbox wiring and profile
recovery, with two process fixtures ignored. All 99 AD mailbox tests
passed. Cargo type-checked the stopped command on Linux. These checks
covered the projection and resolver with a test clock. The
[installed handoff](#p104-installed-mailbox-handoff) followed separately.
Operational NTS and joined runtime qualification remain open.

#### Installed mailbox handoff (2026-12-13) {#p104-installed-mailbox-handoff}

Node `8f84023fb` added the [stopped recipient export](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-advertised-epoch).
The diagnostic and fresh deployment each returned both exact signed record
strings on the stopped sender. The journal and sidecars remained identical.
A changed reference, wrong binding and expired advertisement each produced
no pair. Both senders already had the corresponding private pin. This
covers discovery independently of adopting a new successor.

The fresh deployment pinned Node `32bf8f1f4` and Orbidocs `45e73bce`.
After the recipient committed a revocation and the source file disappeared,
export refused that retained fact specifically. Each deployment reopened
the original 26 and 12,288 bytes with one admission per payload. Each
refused two deliveries without a new admission or peer file. After sender
adoption, two denied writes emitted no Matrix events. The issuer report
retained revision two across a refused restart.

[Offline replay](node:docs/evidence/federation-cryptography/2026-12-13-mailbox-discovery.md)
verified both signed advertisements and two disjoint seven-PDU sets.
The fresh build also checks effective SQLite writer settings at open.
The macOS owner tests covered two connections and rollback before commit.
Temporary Linux storage and a fixture clock leave physical power loss,
operational NTS and joined qualification outside this evidence.

#### Competing writer bindings after reopening custody (2026-12-11) {#p104-competing-writer-bindings}

Write selection distinguishes an absent effective generation from a
different authenticated body at the retained generation. The 21 shared
Lean and Rust traces cover both arrival orders, the future successor
boundary, clock rollback and the current-authority prerequisite.

The recording writer test stages two signed X-Wing successors with
different keys for the same owner, predecessor and generation, in
both orders. Either successor can prepare an entry before the second
statement is observed. Once both effective bodies are known, the writer
returns a typed conflict before new preparation and withholds disclosure
of the retained entry.
It refuses a shorter catalog. The operator status reports `conflict`.
A fresh test process reopens the same sealed catalog without a mnemonic
and repeats the checks. The exact local write state matches its
pre-conflict digest after each refusal. Provider freshness is supplied
by the component fixture.

On Rust 1.88, 44 Identity, 20 Vault Recording, 3 expiry and 4 role
recovery tests passed. One Genesis emitter and one latency measurement
remained opt-in. The seven-member collection
`fed-crypto/p104-binding-conflict.UqkAjVZ7/retained-regression`
passed SHA-256 readback
`6fb87ae32abb21b0ba6e089a5e7e634da84656713e7da985ea332cf73aa57e0e`.
The joined provider and protected-theft qualification gates remain open.

#### Ordinary Agora and Messaging conflict in both orders (2026-12-11) {#p104-hosted-competing-writer-bindings}

A fresh isolated federation used the ordinary optimized Linux arm64 Daemon,
Messaging worker and independent Agora service from Node `a862f2c77` and
Orbidocs `15e8e0db`. Two independent profiles received signed successors
at one effective generation in the orders 2 then 3 and 3 then 2. In each
profile the first successor stored one new recording. After the second
successor was published, the ordinary Messaging worker accepted the signed
message for processing but returned `blocked-owner-key` before preparation.
The provider delegation remained valid. After restarting both the provider
and daemon, a new message received the same refusal.

Read-only inspection of the stopped Messaging and Agora SQLite stores
found no preparation, entry digest or possible provider effect for either
refused job. The provider retained exactly its original recording and the
single recording stored before conflict, with unchanged encoded-byte
digests through restart. With the daemon stopped, the owner opened the
original recording through local R6 recovery in both profiles. Each
1,182-byte output matched the original signed envelope byte for byte,
had mode `0600` and remained `recovery-only`. The two signed competing
bodies, run scripts, exact output bytes and independent readback are in the
37-member private collection
`fed-crypto/p104-agora-hosted-conflict.5Pljkva7/retained-hosted`.
Its manifest SHA-256 is
`9cc2dbef7512b16f43448b417492381716cd40875e582d0fa6b5acf3926080be`.
The source archive and three exact runtime binaries remain pinned beside
the collection. This is a scoped hosted diagnostic, not full M2
qualification. The protected-theft, full joined provider matrix and
production admission gates remain open.


#### Current-source joined Agora restart and R6 readback (2026-12-11) {#p104-agora-joined-current-restart}

The retained two-order conflict collection was rechecked: both `2→3` and
`3→2` still show `blocked-owner-key` after daemon and provider restart, no
preparation or digest on either refused job, no new Agora recording and exact
1,182-byte local R6 output in `recovery-only`. The original independent
SQLite check was made before private profiles were removed. The 37-member
manifest still passes with SHA-256
`9cc2dbef7512b16f43448b417492381716cd40875e582d0fa6b5acf3926080be`.

A separate fresh same-binary joined run on Node `a862f2c77` and Orbidocs
`15e8e0db` cut A, repaired the full ordinary quota from base two to head
seven, activated only B's index-two successor, and stored a new recording.
An old unexpired A DELETE returned HTTP 403 after provider restart. B and replacement grantee C2 read the original 1,140 bytes byte for byte;
C2 also read it under current admission without a stored mnemonic. Restored
B refused PREPARE and withheld SUBMIT without its protected pin before and
after restart; the provider recording count stayed one. After readmission,
exactly the same prepared entry was stored and the count became two. Read-only
SQLite matched its encoded digest to the worker receipt. A matching pin under
the default selector still yielded HTTP 403. The managed-copy disposal released
5,446 charged bytes after restart.

The 54-member selected private collection
`fed-crypto/p104-m1-m2-joined-current-mpxa2rjt/retained-joined/manifest.sha256`
passes retained-only readback with SHA-256
`09f3e14f6066475f8e0017285a9482ea07d5882e4f67e0c1c4502a38d5eff41f`.
The [Node audit](node:docs/audits/P104-004-006-AGORA-RESTART-READBACK-2026-12-11.md)
records the exact pins, the original store check and the limits. The first
copied harness failed a directory-name guard before provider effects; the fresh
replacement completed. Both rows remain in progress: this isolated diagnostic
does not qualify protected theft, provider replicas, production admission or
the full joined fault matrix.
A [separate exact-size two-wrap retake](#p104-006-two-wrap-exact-limit)
repeated the cut, older-base repair and owner/grantee R6 on the same pinned
runtime; it adds no production qualification claim.

#### Fresh current-source old-A method matrix (2026-12-11) {#p104-agora-old-passport-current-1211}

A fresh isolated continuation on the same pinned ordinary Node and independent
Agora binaries retained A's still-valid passport in an acceptance-only client.
Before B's cut, A replayed an exact PUT and performed list, list-versions and
GET. After the cut and again after provider restart, the old passport received
typed `Denied` for PUT, list, list-versions, GET, delete and renewal. Read-only
SQLite counts and fingerprints of Vault usage, entries and tombstones stayed
identical across both denial phases. Ordinary A HTTP DELETE returned 403 after
restart while its delegation was still within its validity interval.

In that run B repaired the older base and activated index two, then stored a
new recording. B and replacement grantee C2 each opened the original 1,140
bytes through R6. Restored B refused ordinary PREPARE and withheld SUBMIT
without the protected pin before and after restart, then submitted the exact
preparation after readmission. The selected 50-member private collection is
`fed-crypto/p104-m1-m2-old-passport-current-20261211/retained-matrix`;
its manifest SHA-256 is
`0ce1f5afcbb9872580ad165ffd6b564c9bad133e509ee9e2015ddd704a969007`.
Its retained-only verifier checks the six remote denials in both phases, the
unchanged provider effects, exact owner/grantee bytes, source signature with
OpenSSL and the retained report of exact encoded entry readback from stopped
provider SQLite. A first harness stopped on a
directory-name guard before provider admission; the fresh-namespace retake
completed. The [Node audit](node:docs/audits/P104-004-006-AGORA-RESTART-READBACK-2026-12-11.md)
records pins and limits. This is a scoped diagnostic, not full M1/M2
qualification.

#### Paired Agora complete-history and missing-head retake (2026-12-11) {#p104-agora-paired-current-1211}

Two fresh isolated cells used the same pinned ordinary Daemon, Messaging and
independent Agora runtime. The runtime crate, protocol, workspace manifest
and lockfile diff between its Node source `a862f2c77` and checked Node
`41963eb76` was empty. A copied first complete-history harness lacked the
required signed `vault/operations` field and stopped at B's succession; the
passing pair started again from empty profiles with the corrected input.

In the complete-history cell, the restarted provider denied A's still-valid
DELETE with HTTP 403. B repaired base two to head seven, activated only
participant key index two, then deliberately wrote one new recording. B and
the replacement grantee opened the original 1,140 bytes through local R6.
In the independent missing-head cell, accepted head six retained its signed
fact but lost its ciphertext blob. B repaired from readable base two to head
seven, carried a signed revocation and narrowed roster, and refused the stale
live writer and participant activation. A again received HTTP 403 after
provider restart. Read-only SQLite found only the original Vault entry, with
its original digest; the refused writer made no new recording. Both cells
passed store integrity checks. Independent canonicalization of each source
matched B's and the grantee's R6 bytes exactly, with local `recovery-only`
status and mode `0600`.

The selected 82-member private collection is
`fed-crypto/p104-agora-paired-current-20261211/retained-paired/manifest.sha256`,
SHA-256 `15a16c31a061af567895981b1a194bf2895544e385a2cbb9a6a2a6e583b07271`.
Its standalone verifier and manifest readback passed. The
[Node audit](node:docs/audits/P104-004-006-AGORA-RESTART-READBACK-2026-12-11.md)
records the phase boundary: B's later authorized write in the first cell is
separate from A's refusal. Fixture incident observations and the remaining
production and joined fault gates keep P104-004 and P104-006 in progress.

#### Delivery ledger and transport regression review (2026-12-12) {#p104-merge-review-1212}

Node `a2e3b8d8f` reconciles both branches' schema version 15 at version
16. One parent had mailbox outcomes, the other had retry scheduling.
The regression in `c7bc8bf82` opens each layout separately and checks the
original admission identifier or retry instant after migration. Existing
acceptance databases stay untouched.

The default Agora publisher, named relays and relay readbacks use the
Orbiplex TLS profile. A readback through an HTTPS proxy requires hybrid
TLS on both legs. Homeserver requests use the external HTTPS profile,
including exact attempts. The configured local HTTP exception requires
numeric loopback. Node `9e66d9544` maps supervised Agora wildcard binds
to loopback of the same address family for publication, the dashboard
and Seed Directory replay. The supervisor test checks both published
addresses and refusal of non-local HTTP destinations.

Daemon tests install the same TLS provider as the CLI in their own
process. The renewal test checks that the provider was queried before
interpreting the local decision, including the refusal case. On Rust
1.98 the daemon library passed 3,805 tests with 136 ignored. The four
in-process daemon integration targets passed all 265 tests, including
all 257 in `daemon_lifecycle`. Story-009 passed all six cases with PyNaCl.

The workspace sweep reported 12,269 passed, 184 ignored and 20 failed.
All failures came from a separate process, `launcher_contract`, opening
the daemon without the provider. Node `203ad01ec` shares the daemon test
fixture with the launcher and hosted Agora. The focused rerun passed
all 33 launcher contracts and both Story-005 cases. One formerly failing
launcher case and the hosted Agora case also passed in separate fresh
processes. The light gate, all-target Clippy with warnings denied and the
path check passed. At that checkpoint only focused tests had been
rerun after the launcher fix.

With the default macOS temporary directory, 39 provider tests and 12
mailbox tests failed because SQLite refuses symlinked ancestors. Node
`faf8c3460` resolves the test root before creating those fixtures. All
51 passed by name in a direct 84-test Cargo run with the original alias.
The provider still refuses an alias to the database itself.

On Rust 1.88 the selected crypto, identity, TLS, HTTP runtime, Matrix
client, AD host and delivery suites passed 597 tests. Four external
qualification cases were ignored. The checks include offered groups,
refusal of a classical-only relay through a proxy before HTTP dispatch,
and refusal to forward the service token on redirect. All 69 inventory
records passed validation and descriptor dispatch matched Rust and
Python. These are local regression checks. The installed retake below
retains its own revisions. Operational NTS and joint qualification
remain open.

**macOS follow-up (F-80 and F-81, 2026-12-12).** The operator's full
rerun passed all 33 launcher contracts and both Story-005 cases but
reported 12,312 passes and four failures in the daemon's
`mailbox_legacy` module. On the same pre-fix binary, two of six cases
passed with the default temporary directory and all six passed with
its physical path. Node `97c52ad0b` shares a test-only SQLite directory
fixture across Agora, AD host and the daemon. Only the ambient temporary
root is resolved. Database path checks and the gate environment are
unchanged. Both workspace runs below passed all six cases, including
enrollment without recreating lost state, changed device or room or
window and missing profile, idle-room read closure, and retaining the
legacy write closure when selecting v2.

Node `1178ad2ad` distinguishes a missing Agora service from a listener
that cannot serve local replay. Scheduled replay reports a configuration
error and all three Seed Directory lanes record the listener diagnosis
for a LAN address or `localhost`. An explicit HTTPS publication endpoint
does not enable these routes. The focused run passed 68 tests.

On macOS with Rust 1.98 and the default temporary directory, the first
full Rust run passed 12,288 tests with two timing failures. Whisper native
registration exceeded 500 ms on the admission path and the Memarium
fixture did not observe the Seed Directory revocation within seven seconds.
Both passed separately on the same binaries. Their cause remains unconfirmed.
The full `tools/check-workspace.sh` rerun on Node `72ca698ac` with
`RUST_TEST_THREADS=3` (default four) passed without changing deadlines.
Cargo's top-level results total 12,290 passed, zero failed and 184 ignored.
Including 27 nested child results gives 12,317 passes. All 257 daemon
lifecycle cases, 33 launcher contracts and both Story-005 cases passed.
These checks leave operational NTS and joint qualification open.

**Temporary files on macOS (2026-12-13).** The six mailbox cases and
three Agora cases passed under the default `/var` alias. Seed Directory
replay left a database, its manifest and an unused test federation root
in the temporary directory. Node `6c8cb421e` moved this test to the
shared SQLite fixture. All nine cases passed again under the alias and
the parent directory was empty on exit. The scheduler and workflow
module passed all 11 tests separately on Rust 1.88.

#### Post-merge Agora and Matrix retake (2026-12-11) {#p104-post-merge-retake-1211}

After integrating Node master `899a55ad4` and Orbidocs main `ae7ce70a`,
two fresh Agora cells and three fresh Matrix cells passed on the pinned
Node `17cd3c867` Linux arm64 release build and Orbidocs `0a82ce05`.
Both Agora cells refused old A with HTTP 403 after provider restart and
recovered exactly 1,140 original bytes through R6 for both B and the
replacement grantee. The complete-history cell permitted one authorized
successor write. The missing-head cell repaired from base two to head
seven, withheld activation and the stale writer, and retained only the
original recording.

The Matrix backlog case reopened exact direct and fragmented v1 and one
v2 payload. A late write produced zero events and replay after read closure
produced zero INAC admissions and cache entries. The committed PUT with a
lost response yielded one original v1 event and exact readback, with no
replacement event. The unobserved attempt remained pending through two
observations without carrier or receive effects. An independent v2 control
completed. Stock Synapse verified all ten PDU signatures and content hashes
offline. The S023 fixture clock was used throughout. Operational NTS
remains open under P104-005.

The 55-member private collection
`fed-crypto/merge-master-main-20261211/retained-merge-retake` passed retained-only
verification. Its manifest SHA-256 is
`7108c3141fa54f800ff6c1b48c79da22e0e5df99ef40dab01a7f9efbe47b9a3a`.
The [Node audit](node:docs/audits/P104-004-006-AGORA-RESTART-READBACK-2026-12-11.md)
records pins, checks and scope. The three tracker rows remain in progress.

#### Current Rust 1.88 grantee process regression (2026-12-11) {#p104-agora-current-grantee-process}

All three tests in the current Node Agora `private_recovery_host` process
binary passed on macOS arm64 with Rust 1.88.0 and an offline locked graph.
After the grantee's device cut and provider restart, its original still-valid
passport could neither renew nor LIST or GET. The replacement grantee repaired
its private history, obtained a new passport and reopened the original exact
recording bytes. The other cases covered an independent recipient vector and
a near-maximum recording across restart. The selected private 3-member
collection is `fed-crypto/p104-grantee-current-test-20261211/retained-grantee`;
its manifest SHA-256 is
`c7555707d53423bac2e4ae4d7611d756cb9a2d7f929ad2caab3d35d3f2d00e14`.
The [Node audit](node:docs/audits/P104-004-006-AGORA-RESTART-READBACK-2026-12-11.md)
separates this provider process regression from ordinary daemon coverage and
the still-open M1/M2 qualification.


<a id="p104-joined-current-receive-cost"></a>

**2026-12-10 joined current-grantee receive budget.** A fresh isolated
retake on Node `7841578ca` and Orbidocs `e3626949` used the same three
stock release executables as the functional retake below. Only the
separate `p104-agora-receive` example enabled the measurement feature.
After B repaired and reactivated the writer and C2 replaced the grantee
device, C2 recovered the original through R6. C2 then staged the same
signed grant twice and moved the stored mnemonic out of its profile.
The current reader used the ordinary passphrase and the enrolled
generation-three credential to read the same artifact from Agora.

The first sample in the new reader process took **44.329 ms** locally.
The next three took **13.250, 14.415 and 13.084 ms**. As in P104-028,
local time removes raw TCP connect, read and write intervals and keeps
TLS computation. The four results met the 125 ms first-read and 25 ms
warm limits. The earlier historical read had run before measurement and
the OS cache was left in place. An independent check recomputed all
four local durations and compared each mode-0600 result with the same
1,140 original bytes read by B and C2. The retake also repeated exact
prepared retry after readmission and HTTP 403 under the default
selector.

The 22-member private manifest at
`fed-crypto/p104-m1-m2-optimized-7841578ca.DkhpuyRw/paired-readback/manifest.sha256`
has SHA-256 `ef3b74e9b419b2cafda0dd7ad4a33050bf1a70e5e4ee236d874e58031b9a16b9`.
This covers one participant grantee after joined recovery. The twelve
P104-028 cells and their independent I/O measurements are separate.
Protected-theft platform evidence, deployment-replica disposition and
full isolated qualification remain open.

<a id="p104-optimized-stock-recovery"></a>

**2026-12-10 joined functional retake on a stock release build.**
Node `7841578ca` and Orbidocs `e3626949` used the same three ordinary
Linux arm64 executables for the isolated federation and the default
selector control. The locked Rust 1.94.1 build used release opt-level
3, 256 codegen units, one build job and disabled incremental output.

B cut the two delegates and repaired a full ordinary line from base two
to version seven. The restarted provider refused A's still-valid
DELETE with HTTP 403. The stopped daemon withheld activation before
enrollment and activated index two after confirmation and restart.
B published writer version eight and backed up catalog version nine.
The replacement grantee first recovered the original through R6.
With its own generation-three enrollment and the exact signed grant
staged twice, its ordinary passphrase-only read returned the same
1,140 bytes after the stored mnemonic was moved out of the profile.
Independent readback compared the current grantee file with the
historical grantee and owner files. The restored profile's pin control,
the exact prepared retry and the provider entry count of one to two
also repeated. The default selector returned HTTP 403 before PREPARE.

The 19-member private manifest at
`fed-crypto/p104-m1-m2-stock-release-7841578ca.z7CibBiQ/paired-readback/manifest.sha256`
has SHA-256 `29afcdeb85dec26c1b1dc470f019fb3e0ef8a194f41cc2d870d750b25a591dc5`.
Lean 4.19 checked the shared decision corpora and the Messaging restore
and recording models. Rust 1.88 passed 44 Identity tests, including
both shared-trace readers. The explicit Genesis file emitter was
ignored. Current-family timing, protected-theft platform evidence and
deployment-replica disposition are separate open qualification gates.

<a id="p104-current-joined-admission"></a>

**2026-12-10 same-build M1/M2 functional and admission readback.** Node `af5a9579c` and Orbidocs `f945b80f` ran a fresh
complete-history recovery and a separate default-selector control.
Both used the same Linux arm64 Daemon, Messaging and Agora binaries
from a pinned offline Rust 1.94.1 development build. An initial
launcher stopped during fresh setup because it had omitted its
offline fixture directory. The clean retake created its own directory.

A filled the ordinary six-version allowance. B cut both delegates.
After restart, the provider refused A's still-valid DELETE with HTTP 403.
B selected base two, repaired to seven using the reserve and restored
the hidden recording. The stopped daemon refused activation before
enrollment and activated only index two after provider restart and
confirmation. B published its successor writer at version eight and
backed up the newly recorded catalog at nine. B and the independently
enrolled replacement grantee recovered identical 1,140 original bytes.
The provider completed the pending deletion of a separate managed copy
after restart, released 5,446 charged bytes and preserved the original
copy for another exact read.

Restored B refused PREPARE and withheld SUBMIT without its admission
pin before and after restart. Readmission stored the exact prepared
version. SQLite readback increased the entry count from one to two
and independently recomputed the new ciphertext digest. The separate
`orbiplex-main` selector returned HTTP 403 for PREPARE even with a
matching protected pin on its synthetic signed root.

The private 22-member manifest
`fed-crypto/p104-m1-m2-joined-af5a9579c.cmh2XsiA/paired-readback/manifest.sha256`
has SHA-256 `c13ba50ca0196ee8246120e0c617883531688a8a83b17deb3ba50afad6daaa63`. The functional
retake leaves protected-theft platform evidence, deployment replica
disposition and the fresh joined optimized qualification open.

Three separate private Agora process tests passed on the same source.
They used the unexpired old-device passport for PUT, LIST, version
listing, GET and DELETE, with a separate renewal request. All six
operations refused before and after restart and left the effect counters
unchanged. The private supplement at
`fed-crypto/p104-m1-m2-joined-af5a9579c.cmh2XsiA/provider-verification/manifest.sha256`
has SHA-256 `8d3d9df7dc2261ec4b3f8f719522f0ce70494ca8806faa8a981a5be9799b06a6`.

**2026-12-10 installed head-loss and expired repair retry.** The isolated
Linux run used Node `d68f970ec` and Orbidocs `d2086693`. Agora retained the
acceptance for version 6 with its blob absent. B reviewed historical base
2, used the reserve for version 7 and restored A's recording tombstone.
After restart, the old A delegate received HTTP 403 while its original
interval still ran. B's stale write and the attempt to activate without a
successor were refused.

After the 300-second owner repair interval expired on Agora's clock, B
renewed the signed proof for the same operation, predecessor and stored
ciphertext. The restarted provider returned the original acceptance data
with a new signature. Read-only SQLite inspection confirmed seven
versions and head 7. The recovered owner and replacement grantee each
opened the same 1,140 original bytes with `recovery-only` custody. The
private 14-member manifest under
`fed-crypto/p104-q22-head-loss-20261210.p9vW9V8O/scoped-evidence/manifest.sha256`
has SHA-256 `8598712ab68ecaddbaa410130a54de4dcfeb75e7d53b1811d4ddf3f7d02873a0`.
The installed functional run leaves joined qualification open.

**2026-12-10 owner repair CAS (Q-22).** [S008's recovery-line
contract](../60-solutions/008-agora/008-agora.md#write-the-recovery-line)
requires a signed interval of at most 300 seconds for the first repair
effect. The provider can sign the original acceptance under the current
repair generation after expiry. A renewed ceremonial proof retains the
operation id, predecessor and exact prepared ciphertext. Historical
controls without an interval can reconcile an existing acceptance.

Node `24742b7e0` and `d68f970ec` passed 44 Identity, 45 Agora service, 60
scoped daemon and three real private Agora host tests on Rust 1.88.
The real host test recovered the older vault and reconciled the exact
repair after device cut and response loss. The daemon checkpoint includes
Matrix portability, P059 OpenAPI closure and a valid nym successor
fixture. The external development acceptance archive entry
`fed-crypto/p104-004-repair-window-20261210.L0tIMVw4/readback` has manifest
SHA-256 `753aaa507e0f26b04b3fd333355a3458616ca73ae735393bf9ce03da3c39e5ec`.
It records the wider daemon run's residual failures separately.
Joined qualification remains open.

**2026-12-10 authority review.** S008 binds Vault operations to both
owner signatures for successor and renewal. The provider caps and stores
the set with the new generation and checks it at passport issuance and
each Vault effect. The shared delegate predicate checks the role, holder,
generation and interval for both lanes. The joined gate remains open.
[Scoped successor and renewal](../60-solutions/008-agora/008-agora.md#recovery-device-successor).

**2026-12-10 signed scope through Agora.** In the ordinary process test,
a differing scope on a prepared successor left the signed authority
observation at the cut generation. Completing the original intent
preserved the approved scope across restart. A separate grantee needed
a new intent within its partition ceiling and received exactly
`list/get`. The library probe verified that renewal's narrowed scope
still governs both passport issue and use after reopening the store.
Rust 1.88 release passed the three host tests and the targeted renewal
test. The [nine-member readback index](#p104-signed-scope-readback)
records this M1 diagnostic. The joined gate remains open.

**2026-12-04 [current-source owner and grantee retake](#p104-m2-current-custody-readback).** B selected base two, committed reserved repair seven and activated index two only after enrollment and provider restart. The clean grantee replacement opened identical historical bytes.

**2026-12-04 [fresh stable-mount activation](#p104-agora-restored-exact-limit).** The isolated provider cut both still-valid predecessors, confirmed repaired head 8 and admitted generation 6. The fresh S027 profile activated Participant key index 3 and opened the original 1,140 bytes through local recovery.

**2026-12-04 [fresh activated B readmission](#p104-s027-fresh-recording-renewal).** The exact retained cut joined ordinary startup and recovery on a fresh FileVault destination with stable guest runtime and control identity.

**2026-12-04 [same-B readmission](#p104-s027-same-b-p059-readmission).** The exact restored profile cut both earlier delegations, repaired the line, installed and activated Participant key index 2 after provider restart and reopened the original recording. A's old delegation was already expired. Ordinary family work on this runtime remains open.

**2026-12-04 [same-B installed startup](#p104-s027-installed-empty-model-owner).** The isolated installed daemon resumed the exact ModelStore owner, started and stopped normally, and prepared the same local P059 device on repeat. The run ended before provider contact.

**2026-12-04 [empty ModelStore owner](#p104-s027-empty-model-owner).** The stopped operation validates the selected archive and replays one owner intent. Lean and the native component tests passed.

**2026-12-04 [archive recipient reenrollment](#p104-archive-recipient-reenrollment).** The stopped ceremony checks the original recipient CID against both the verified cut and the recovered phrase. Four focused tests passed, including repeated device preparation after interrupted publication. The installed retake above confirmed its local preparation.

**2026-12-04 [stopped-profile lease check](#p104-device-archive-quarantine).** The same-directory activation check reused the exclusive owner lease and passed 67 Rust tests. The same-B installed confirmation and enrollment remain open.

**2026-12-04 [same-B ModelStore startup boundary](#p104-device-archive-quarantine).** The activated image passed check-config and the ordinary no-network start refused the configured model root. The verified historical store is empty and needs its owner restore disposition. No Sealer key or P059 enrollment was produced.

**2026-12-04 [device archive quarantine](#p104-device-archive-quarantine).** The exact archive omitted the enrolled A delegation and B refused device confirmation under quarantine. A preserved its original provider authority and readback. The same B then prepared, selected and activated its S027 image. Stopped P059 confirmation still refused at the profile lease check.

**2026-12-03 definitive CAS refusal model.** The [Lean model](#p104-cas-before-effect-model) preserves an unresolved earlier exchange and requires fresh exact authority before reusing the confirmed predecessor. The provider process now returns typed denial at full ordinary quota and preserves accepted replay and owner repair. The daemon settlement, restart, exact replay and fresh prior-catalog native controls passed. The fresh installed retake returned the same definitive refusal with Agora offline after restart, then ordinary Messaging stored exact bytes at unchanged head six. A separate installed test retained the exact earlier unknown write after replay and withheld the ordinary recording despite an unchanged provider head. The optimized family budget remains open.

**2026-12-03 joined old-A passport.** The [private method matrix](#p104-agora-joined-old-passport) passed before and after provider restart with the same unexpired passport, six remote denials per phase and unchanged Vault effects. Ordinary B and the replacement grantee recovered exact bytes.

**2026-12-11 [current-source old-A matrix](#p104-agora-old-passport-current-1211).** The fresh private TLS continuation repeated six old-passport denials after the cut and provider restart with unchanged Vault effects. Ordinary B repaired the older base, activated index two and completed exact historical owner/grantee readback. Full M1 qualification remains open.

**2026-12-11 [current grantee process regression](#p104-agora-current-grantee-process).** Rust 1.88 passed all three Agora process tests. After grantee cut and provider restart, old LIST/GET and passport renewal were denied, while the replacement grantee read exact retained bytes. This is a provider boundary check; M1 qualification remains open.

**2026-12-03 automatic managed-copy expiry.** The [isolated provider-clock diagnostic](#p104-agora-managed-clock-expiry) observed both 300-second windows, zero quota release while disposal was pending, and verified release of 67,365 bytes after restart. External replicas and deployment qualification remain open.

**2026-12-03 joined managed-copy recovery.** On the [same pinned Linux build](#p104-m2-joined-managed-copy-recovery), readable history allowed index-two activation after repair and enrollment. Loss of the accepted head-six blob allowed exact base-two repair and local recovery while activation and both old and new writer requests were refused. Production gates remain open.

**2026-12-03 retained-runtime complete-history continuation.** The [fresh A-to-B diagnostic](#p104-m2-retained-runtime-full) cut A, repaired authenticated base two to head seven, withheld activation before enrollment and admitted only the confirmed index-two successor afterward. Exact runtime binaries and the source-equivalence proof are retained. Synthetic incident observations and production gates keep P104-004 in progress.

**2026-12-03 restored-B admission control.** The [fresh pinned cell](#p104-m2-postrestore-admission) refused PREPARE and first-disclosure SUBMIT without the protected pin on B before and after restart, then accepted the exact prepared bytes after readmission. Independent SQLite readback authenticated three stored encoded entries. Synthetic protection and remaining M2 gates keep qualification open.

**2026-12-03 fresh admission and retention controls.** Four [pinned cells](#p104-m2-fresh-admission-retention) checked missing/mismatched and default-root pin refusal, valid V2 first disclosure after readmission, and the 100-second restore/finalization window. Four selected manifests passed; synthetic incident protection and remaining production, replica and fault gates keep M2 open.

**2026-12-03 fresh paired M2 diagnostics.** The [two pinned cells](#p104-m2-fresh-paired-diagnostics) repeated complete-history successor activation and independent head-blob-loss recovery/live refusal on the same rebuilt binaries. Both private manifests passed; fixture incident protection and remaining production, retention and fault gates keep M2 open.

**2026-12-03 private-provider authority regression.** The [focused process test](#p104-agora-post-cut-authority-regression) requires typed denial for fresh old-A passport requests and stale grantee reads after cut; the joined host and production gates remain open.

**2026-12-03 post-PUT current-source retake.** The [fresh pass](#p104-m2-current-retake) admitted only B's index-two successor after confirmed repair and rearm; old A received HTTP 403 after provider restart. This diagnostic leaves head-loss and production gates separate.

**2026-12-03 complete-history successor.** The [fresh current-source diagnostic](#p104-complete-history-successor-live-write) activated only index two after B cut A, reserved repair and provider rearm; version-eight and -nine live writes succeeded after an idempotent ordinary quota increase. Synthetic incident protection and formal qualification remain open.

**2026-12-03 clean-source continuation.** The [fresh head-loss retake](#p104-clean-source-head-loss-continuation) repeated base-two repair, cut, old-A refusal and withheld activation on current Node; synthetic incident and production gates remain open.

**Prepared submit after device cut (2026-12-02).** The [fresh host pass](#p104-prepared-submit-after-cut) retained exact preparation before B cut A and returned `policy-changed` on A after provider restart, with no accepted Vault artifact. The separate private process test proves direct `Denied`; this host result does not qualify production.

**Current-source head-loss retake (2026-12-02).** The [full isolated run](#p104-current-head-loss-retake) repeated the base-two repair against accepted but unreadable head six, exact historical owner/grantee recovery and denial of old live authority at Node `576c794886`; the 13-member private manifest passed readback. Production admission and the residual family matrix remain open.

**Typed private ingress (2026-12-02).** The [process and transport result](#p104-private-ingress-refusal) returns a local denial for an old device after cut and restart while preserving unknown outcome for incomplete exchange. The [fresh joined head-loss retake](#p104-typed-http-head-loss-retake) passed one ordinary old-A HTTP DELETE refusal (403) after cut and restart, alongside B's base-two repair and historical owner/grantee readback. That joined daemon HTTP path covered only DELETE. A current private TLS provider process test returns typed `Denied` for old-passport PUT, list, list-versions, GET, delete and renewal after restart. Other host routes and production qualification remain open.

**Provider-local quota increase (2026-12-02).** The [component result](#p104-ordinary-quota-increase) raises ordinary limits under a stopped-provider local lease without changing authority or the head; 36 recovery-line tests and 240 Agora binary tests passed. The isolated provider process passed the command/replay/conflict test; the [fresh A-to-B capacity continuation](#p104-capacity-renewal-fresh) passed as scoped evidence; aggregate provider-budget migration remains open.

**First live successor write (2026-12-02).** The [fresh isolated pass](#p104-successor-live-agora-write) accepted B's replacement catalog, a distinct ordinary Messaging recording and its version-nine backup after confirmed index-two activation; exact owner readback passed. Direct old-device HTTP admission, aggregate provider-budget migration and production protection remain open.

**Complete-history successor (2026-12-02).** The [fresh isolated pass](#p104-complete-history-successor) activated B's index-two participant key after full history review, reserved repair, device enrollment and restart; activation before enrollment refused. The old writer received a history conflict. Production admission remains open.

**Fully joined M2 fault (2026-12-02).** The [fresh isolated case](#p104-fully-joined-m2-fault) retained exact signed revocation and narrowed roster facts across one missing accepted-head blob, older-base repair and a tombstone with an independent grantee. B recovered history locally while participant activation and stale writer admission refused. The old-A HTTP denial matrix and production admission remain open.

**Fresh head-loss retest (2026-12-02).** The [separate fresh pass](#p104-head-loss-retest-20261202) repeated the signed revocation, roster restrictions, older-base repair and stopped live writer. Rust 1.88 denied all five old-passport Vault actions before and after store restart; this is store-level evidence, not the HTTP matrix.

**Joined fault readback (2026-12-02).** The [fresh combined case](#p104-joined-gap-readback) exercised one owner and grantee recording history across a full line, missing accepted-head blob, older-base repair and stopped live writer. It did not inject the separate signed revocation or prove production admission.

**Accepted head after blob loss (2026-12-02).** The [fresh isolated readback](#p104-accepted-head-payload-loss) verified the signed acceptance of the missing head, a version-two R6 base, the exact version-five revocation and later roster restrictions. It refused successor issuance and participant activation after replacement enrollment. Rust 1.88 passed 33 recovery-line tests. The scoped evidence has fourteen checked members. Production admission and the remaining M2 gates remain open.

**Stopped participant revocation (2026-12-02).** The [P059 ceremony](059-participant-and-nym-key-role-derivation.md#revoking-participant-agreement) binds an independently retained signed binding to its recovered private index, commits the terminal restriction without live authority, and exports its exact signed bytes. The component run refused the wrong index and a future date, reused the earlier revocation on retry, and read it from the ordinary publication projection. Rust 1.88 passed nine agreement tests and 54 profile recovery tests, with two existing ignored cases. The private evidence manifest `fed-crypto/p104-participant-revocation-ceremony/scoped-evidence/manifest.sha256` has SHA-256 `64ec19023183f7398bd827ab1775c8f7e0d3ca73cf12ec2f255934f0c3fc55ce`. The [hosted readback](#p104-hosted-participant-revocation) exercised offline revocation, ordinary publication, exact carry-forward from a newer head into an older-base repair and historical recording recovery. The [owner-approved base readback](#p104-owner-base-after-expiry) exercised the retained base, reserved repair and withholding of live activation despite replacement enrollment. See [later Vault restrictions readback](#p104-later-vault-restrictions-readback) for exact installed state after reserve repair. See [unreadable-head and issued-passport readback](#p104-unreadable-head-and-issued-passport) for ordinary B review, repair, install and the separate device and participant activation results. See [combined protected-theft readback](#p104-combined-protected-theft) for fresh owner repair at the ordinary version limit and exact participant successor activation. See [fresh hosted readback](#p104-private-hosted-readback) for exact repair, activation, ordinary publication and renewal under separate processes.

**Scoped same-device renewal (2026-12-02, Node `f9a87d287`).** The stopped renewal fences the old private leases before the owner act and records the exact approved predecessor and target generation. A fresh same-device receipt makes the pending transfer durable before exposing the new credential. A pinned TLS fixture drops the renewal response and the response to the first accepted delegated CAS. Both entries withhold old-generation use. An observation at the unchanged predecessor withholds new-generation use. The exact accepted CAS and a fresh observation admit the surviving binding unchanged. A retirement during transfer and a later generation cut preserve their fences. Rust 1.88 passed 27 publication, 8 agreement and 4 role-recovery tests with one existing measurement ignored. Lean 4.19 checked the missing-publication and terminal-fence cases. The private acceptance workspace holds `fed-crypto/p104-private-renewal/component-evidence/manifest.sha256`, SHA-256 `68b2e919a0b2f518380fd8c4abbf84e0ec8575ba2f2114cf70686791b3131f15`. The renewal component fixture uses synthetic staged snapshot bytes with the real local signed entry projection. The integrated hosted qualification and production admission remain open.

**Scoped continuation through publication (2026-12-02, Node `40e4bc7cf`).** The [P059 publication path](059-participant-and-nym-key-role-derivation.md#provider-private-entry-successors) commits each exact active entry, anchor and signed revision in the sealed local provenance of its CAS. A pinned TLS fixture recovered the exact nym and routing leases from a fresh head observation after the provider committed a write and lost the reply. A receipt moved the head without extending the deadline. A retired entry stayed fenced, and an unrelated replacement head fenced the affected live scopes. The local seal test round-tripped 2,000 scope commitments within the journal bound. Rust 1.88 passed 27 publication, 8 agreement and 4 role-recovery tests with one existing measurement ignored. Lean 4.19 checked scope isolation and deadline preservation. The private acceptance workspace holds `fed-crypto/p104-private-continuation/component-evidence/manifest.sha256`, SHA-256 `695cdea6b03c2f2a60f9680c52745940cbed8257f4d94af0f98bf4a45d179503`. The current proof covers successive publications within the registered generation. The integrated hosted qualification and production admission remain open.

**Scoped private successor activation (2026-12-02, Node `69b163f26`).** The stopped [P059 ceremony](059-participant-and-nym-key-role-derivation.md#provider-private-entry-successors) checks the selected private entry against the exact v8 repair, installed anchor and current signed journal. TLS component tests activated a nym and a routing successor under the current replacement pair, refused a different scope and expired window, and fenced the windows on a different accepted head with no scoped evidence. Retirement persisted the selected role's boundary and signed original and indexed revocations before publication, while the other lease still admitted use. The operator-file path retained R6 after direct signed revocation. Rust 1.88 passed 26 publication, 8 agreement, 4 role-recovery, 3 role history and 6 profile recovery tests. Two existing auxiliary tests were ignored. Lean 4.19 checked the existing successor model. The private acceptance workspace holds `fed-crypto/p104-private-activation/component-evidence/manifest.sha256`, SHA-256 `392328de509aaa420362b4e9b2a916f6e97df916ad3cf07748469df93c4bfce4`. Continuing a private lease through ordinary later publications needs exact scoped provenance. A normal hosted first-family campaign and production enablement remain open.

**Indexed private R6 (2026-12-02, Node `e271d83ce`).** The [P059 signer path](059-participant-and-nym-key-role-derivation.md#provider-private-entry-successors) opens the operator's exact retained nym and routing envelopes after recording the independently scoped signed revisions. Before that observation both envelopes are refused. The same bytes open after local historical installation and daemon restart while live receipt remains unavailable. An effective signed revocation changes the nym's local status to `Revoked` and still permits R6. A different scope is refused and operator-file recovery leaves the journal unchanged. Rust 1.88 passed 4 role-recovery, 8 agreement and 26 provider-publication tests with one existing measurement ignored. Lean 4.19 checked the existing successor model. The private acceptance workspace holds `fed-crypto/p104-private-entry-r6/component-evidence/manifest.sha256`, SHA-256 `01544ea82a1b47dc081b0870813be91bcdfacdcff71121aa710951e16ce7b39f`. Independent live activation and ordinary hosted qualification remain open.

**Private entry issuance (2026-12-02, Node `dbc361b99`).** The stopped [P059 review](059-participant-and-nym-key-role-derivation.md#provider-private-entry-successors) checks the attested catalog, immutable entry anchor, exact indexed predecessor and, for protected theft, evidence for that scope. Repair seals only approved successors into the exact v8 CAS. In the TLS component probe, a nym and routing subject kept their anchors and each received a new key at index two. A protection file for another entry was refused. The retained-copy and lost-receipt paths round-tripped the exact candidates through local installation. The live basis remained withheld. Rust 1.88 passed 28 publication and review tests, 8 agreement tests and 3 role-recovery tests with one existing measurement ignored. Lean 4.19 checked the existing successor model. The private acceptance workspace holds `fed-crypto/p104-private-entry-issuance/component-evidence/manifest.sha256`, SHA-256 `38800f4797906091d5472f636530f190ad822aeece20bf35c11f010d3966af78`. Initial issuance requires historical catalog coverage with readable snapshots or verified retained copies. Independent live activation and the ordinary-provider campaign remain open.

**Private entry history through repair (2026-12-02, Node `a3f9b4dc4`).** The [P059 capsule](059-participant-and-nym-key-role-derivation.md#provider-recovery-owner-repair) carries later exact signed nym and routing bindings and revocations under the unchanged Vault anchor. A pinned TLS fixture recovered the old base, retained a later nym revocation and checked its exact bytes after reopening the installed Vault. The journal tests refused cross-scope records, preserved a valid sibling, kept the anchor outside the supplementary fact bound and withheld all installed live bases. Rust 1.88 passed 28 publication and review tests, 8 agreement tests and 3 role-recovery tests. One development measurement remained ignored. The private acceptance workspace holds `fed-crypto/p104-private-entry-history/component-evidence/manifest.sha256`, SHA-256 `6668f59f36bb88f19d53fe342f457e2e8b9f60869c9290db3367e860d8ad6462`. Indexed issuance and the independent activation of a private entry successor remain open.

**Private entry succession model (2026-12-02, Node `ca3c68c82`).** Lean 4.19 checked I2 for the same nym or routing scope, immutable first anchor, separate key and binding counters, entry-specific protection after theft, retirement and withheld authority before exact acceptance. Reversing the expected result for a cross-role successor failed. The private acceptance workspace holds `fed-crypto/p104-private-role-successor/manifest.sha256`, SHA-256 `a11d5e31dc28765451fccf38be4a9640153f21b89107b1c33defd5cfab0e683a`. The corresponding Rust and hosted successor tests remain open.

**Operator expiry warnings (2026-12-02, Node `8fa194b3f`).** The [P059 operator view](059-participant-and-nym-key-role-derivation.md#provider-credential-expiry) reads the participant binding, installed device delegation and recording owner binding from local protected state. A fresh ordinary daemon with no stored mnemonic refused anonymous access, reported the separate intervals, and delivered renewal notices while the independently pinned Agora was down. At expiry the delegation notice replaced its renewal notice. The scheduler ran again after restart and the same expiry notification remained in the operator inbox. Short scoped Vault passports are evaluated at issue or use. A signed-passport test checked expiry while the device delegation remained valid. Rust 1.88 passed 5 focused expiry and route tests, 10 scheduler tests, 26 publication tests, 8 writer authority tests, 3 role-recovery tests and 208 Schema Gate tests. One existing development measurement was ignored. The private acceptance workspace holds `fed-crypto/p104-expiry/component-evidence/manifest.sha256`, SHA-256 `6aa5f2c7e15445091aa3cabea93d4939349a5103971dc3383893fc02adb937db`, and `fed-crypto/p104-expiry-hosted-retake/hosted-evidence/manifest.sha256`, SHA-256 `71a998fe1a9f08a37ec45ff34f88506f017203667ccd1a7ab8db536a02ab537d`.

**Recording catalog renewal (2026-12-02, Node `5c5cbbc53`).** The stopped [P059 ceremony](059-participant-and-nym-key-role-derivation.md#provider-recording-writer-renewal) checks the exact same-device renewal and current provider observations. The approved and current snapshots must have the same catalog as sealed local custody. Transfer keeps the existing address book, binding floor and restrictions. It withholds writes until an exact publication in the new generation is confirmed. Rust 1.88 passed 8 catalog, 25 publication and 3 role-recovery tests, with one development measurement ignored. Lean 4.19 and Rust checked 9 shared traces. The private acceptance workspace holds `fed-crypto/p104-writer-renewal/component-evidence/manifest.sha256`, SHA-256 `0e04d2fa7b9c3527623b501efe0832b3e49cce91a2c41eb4175d98621a08d6e2`.

**Hosted participant binding renewal (2026-12-02, Node `0d0365d50`).** A fresh isolated federation used the ordinary daemon, stopped CLI and an independent pinned Agora. A participant created without storing its mnemonic published generation one. Renewal of the registered device pair left the participant basis withheld. The same-key revision explicitly refused changed approval and activation before publication. The daemon published version two from the exact predecessor. After Agora restarted, the stopped CLI confirmed binding generation two with the original KEM KeyId and index one. The private acceptance workspace holds `fed-crypto/p104-binding-renewal-hosted-retake/hosted-evidence/manifest.sha256`, SHA-256 `a3668b0e704b5db879067332d1a8068012908ea58ecbb7ff9e62a241f84cead9`.

**Participant binding renewal (2026-12-02, Node `0d0365d50`).** The stopped [P059 ceremony](059-participant-and-nym-key-role-derivation.md#provider-participant-binding-renewal) seals the exact approved predecessor and stages the signed same-key fact. It requires locally authenticated first issuance or prior confirmed activation. A clean profile with the original verified history and KEM key could not recreate either. Stage replay preserved the exact body. A changed approval and an effective revocation were refused. Confirmation requires the direct CAS successor, exact local and provider publication and fresh delegated authority. Rust 1.88 passed 25 publication, 2 online custody and 3 historical recovery tests, with one development measurement ignored. Lean 4.19 and Rust checked eight shared publication traces. The private acceptance workspace holds `fed-crypto/p104-binding-renewal/component-evidence/manifest.sha256`, SHA-256 `631d12f8ca9dd757ae794139ea9b5ed04b88cb80e839304ae2880f7f910f9bad`.

**Hosted renewal diagnostic (2026-12-02, Node `5ffac39a0`).** The stopped CLI and the independent pinned Agora reported the two-thirds threshold and the actual expiry. A mismatched head was refused with authority generation one unchanged. The same device adopted generation two and reconciled the same intent after provider restart. After reopening the daemon, ordinary publication resumed accepted version two and advanced it to version three. With the new passport the operator opened the exact 1,140 bytes of the earlier recording into a local `0600` file. The isolated run used Linux Rust 1.94.1. The private acceptance workspace holds `fed-crypto/p104-renewal-client-hosted/hosted-evidence/manifest.sha256`, SHA-256 `ab9672ba2a9b4ce15256dec2a8ffc029444d6aac414670ee5a6f65fb435bb307`.

**Stopped-device renewal (2026-12-02, Node `5ffac39a0`).** The [P059 ceremony](059-participant-and-nym-key-role-derivation.md#provider-recovery-device-renewal) checks the pinned device pair, interval and exact predecessor. It retains the signed intent before sending and withholds the local live role until its binding is separately confirmed. After a response is lost, the reopened profile resends the same bytes and installs the replacement only upon a fresh provider observation. An earlier confirmed CAS may anchor the next publication. A pending CAS from an older generation is refused. Rust 1.88 passed 24 publication and 3 role-recovery tests; one development measurement was intentionally skipped. Lean 4.19 checked the client staging and installation order. The private acceptance workspace holds `fed-crypto/p104-renewal-client/component-evidence/manifest.sha256`, SHA-256 `7505716b6be73293219e6b7a6e245befe35edfdb9678e40203e4acabc7de0636`. Expiry diagnostics were still open at this checkpoint.

**Provider renewal (2026-12-02, Node `d90f23ed4`).** The [S008 renewal](../60-solutions/008-agora/008-agora.md#recovery-device-renewal) checks both owner signatures, exact head, registered pair and authority generation. One SQLite transaction installs both validity bounds and keeps the approved head as owner base. A live pending cut wins precedence. Exact historical replay survives expiry, restart and a later cut. A changed intent conflicts. When quota is exhausted the provider retains the clock observation and both cut reserves. Rust 1.88 passed 32 provider, 44 Identity and 208 Schema Gate tests, with one pre-existing ignored Identity test. The provider cases include the private pinned hybrid TLS ingress. Lean and Rust agree on 22 shared cases; the changed boundary expectation was refused. The private acceptance workspace holds `fed-crypto/p104-provider-renewal/component-evidence/manifest.sha256`, SHA-256 `7c1d22519d92f8e199a85ba8f96d3dd582c2d1e931fe38e0ba7aee74b1a8b873`.

**Hosted protected-theft repair (2026-12-02, Node `c2462527a`).** The stopped ordinary CLI and independent Agora withheld the participant successor and writer floor without incident evidence. Changing the reason refused the approved repair and preserved head two. The checked decision advanced the head to version three. B had no A profile mounted. It refused activation before enrollment, then recovered the original 1,140 recording bytes and activated only index two after provider restart and generation-three enrollment. The old device was refused before its original delegation expired. The operator observations are synthetic. The private acceptance workspace holds `fed-crypto/p104-protected-theft-live-owner-root/hosted-evidence/manifest.sha256`, SHA-256 `53f666151c77139b15574d5b4f1bdb9519d4e4f67b258e0bce9edf19ab6817c2`.

**Protected-theft repair (2026-12-01, Node `c2462527a`).** The [P059 review](059-participant-and-nym-key-role-derivation.md#provider-recovery-base-review) binds the owner's private evidence to the exact participant, provider, cut generation and cutoff. It verifies the three digests for the root, binding signer and older copies. The private reviewed decision enters the exact repair approval digest. A missing decision withholds the successor and recording writer floor. A valid decision cannot fill a signed-history gap. In the TLS fixture the exact approved repair survives a lost response and activates only the confirmed successor. The review refused changed evidence and another provider scope. Rust 1.88 passed 22 publication tests after the compound TLS fixture's local accept wait was separated from its per-request timeout. Lean 4.19 checked the incident gate. The acceptance workspace holds `fed-crypto/p104-protected-theft-live/component-evidence/manifest.sha256` (SHA-256 `4eab09f7b66b90590949b2ce5dafbfbc5a9d6ae307898d898f9b2d64788032d7`). The ordinary protected-theft ceremony and joined corrupted-head scenario remain open.

**Hosted loss activation (2026-12-01, Node `fb79c61d9`).** A staged its first participant agreement, published it through the ordinary daemon and stored a recording at the pinned Agora using its Messaging capability. Clean B adopted its own provider pin, cut the old delegation and verified that the provider history contained the exact index-one binding and body digest. B refused first issuance and withheld activation after installing the repaired Vault. After installing generation three and restarting Agora, the stopped CLI activated only the index-two successor. B also recovered the original 1,140 recording bytes. Both profiles used explicit no-persistence passphrase setup without manual removal of a seed record. The acceptance workspace holds `fed-crypto/p104-offline-passphrase-setup/evidence/offline-passphrase-activation-diagnostic.json` (SHA-256 `e83c19973aff150b256c4272e0fce5c0036fe333df8880c0de8ff484329b2f37`, 30 verified members). The run covered declared loss and one owner. Protected theft, a corrupt head and the combined independent grantee campaign remain open.

**Stopped initial issuance (2026-12-01, Node `8e3d1edcc`).** The [P059 ceremony](059-participant-and-nym-key-role-derivation.md#staging-the-first-participant-agreement) signs the first `participant/dh` fact from the offline mnemonic and requires an authenticated empty birth journal. The journal stores the exact signed fact and withholds the birth basis in the same transaction. The sealed KEM slot can be recreated on exact retry without activating the binding. A restored profile with an empty journal refuses issuance. Rust 1.88 passed 14 agreement, recovery and review tests with one measurement ignored. Lean 4.19 checked the initial stage and exact retry. The acceptance workspace holds the scoped regression record `fed-crypto/p104-initial-binding/evidence/local-checks.json` (SHA-256 `5a4ca3a0b013c4686ca4cb0253fd86f851349d3c71b8b04199b5fe3bb12fc579`). The hosted publication and successor activation require a separate ordinary-process result.

**Integrated device cut and repair (2026-12-01, Node `410d547be`).** Ordinary A filled all six admitted version slots. An additional publication added no acceptance. Clean B adopted an independent pin and cut both delegates before their original expiry. After Agora restarted, the old A route returned HTTP 503 without a deletion receipt. B selected authenticated version two below head six and used the repair reserve to commit version seven. Exact replay charged no further version. B then installed the repaired Vault and enrolled its fresh pair at generation three with the startup registry unchanged. The acceptance archive holds `fed-crypto/p104-integrated-owner-retention/evidence/integrated-owner-retention-manifest.json` (SHA-256 `326b55f13fb6d04c838d4079994abb3d3d1780d697f95b234458549f455f0d79`, 42 verified members). The separate provider process proof covers pre-issued passports after cut. This diagnostic tested a new authorization attempt after cut and an older valid base under full quota. The joined corrupted-head and live binding-successor cases remain open.

**Hosted retention and retained recovery (2026-12-01, Node `59a501701`).** The ordinary Agora process removed ciphertext for versions 1–3 under a 75-second window, retained all four acceptances and preserved head 4. A provider-side read-only fixture captured exact encrypted versions 2 and 3 before expiry. Fresh B adopted the independent pin and cut both delegates. Without the copies B found no eligible base. With only version 2 it recovered the older base while the writer floor remained incomplete. It refused a changed version 3 and verified both exact copies against the signed catalog, then confirmed and replayed owner repair 5. Rust 1.88 passed 28 provider library tests and two process tests. The SQLite test interrupts a sweep, verifies rollback and then resumes in bounded batches. Lean 4.19 checked protecting the head, owner base and last version of a generation, the clock fence and the 24 shared line traces. Evidence is retained in `fed-crypto/p104-provider-history-live/provider-history-live-pinned-manifest.json` (SHA-256 `fbb9482f7e455f0b298536c8832df9a0dd85b5bb5a9ef3eb246485abce7f1409`, 42 members and eight binary hashes verified).

**Retained history after provider pruning (2026-12-01, Node `9f877d532`).** The stopped review and repair can use a private copy for an exact version on the current signed catalog. In the TLS fixture the provider still attested version 2 but no longer returned its bytes. B withheld succession without that version and refused a copy changed by one byte. Exact retained ciphertext passed provider-line authentication, restored the observed history and entered the existing owner repair and successor checks. The provider receipt and successor were checked through the same fixture after a lost reply. Rust 1.88 passed 15 daemon and 42 identity tests, with the separate Genesis export test ignored. Lean 4.19 and Rust agreed on ten base decisions. The acceptance archive holds `fed-crypto/p104-retained-gap/retained-gap-manifest.json` (SHA-256 `3edade804cbb942abb90d211e4cdb2278c5e53a6f5018b7f53989b83ac3ab202`, five members and two executable hashes verified).

**Replacement-device diagnostic (2026-12-01, Node `d86c3e6da`).** An empty profile with a separately adopted provider pin generated two fresh device keys and used the phrase to observe and cut the exact old delegation. Replaying the same cut returned the same receipt. The ordinary CLI reviewed version two, repaired it into version three and installed that exact Vault. After the provider operator rearmed the reserve for the approved head and added the new public descriptors to the startup registry, the provider issued generation three to B. The registry step exposes a gap in owner-authorized recovery: B cannot submit its verified replacement descriptors as part of the ceremony. The isolated campaign still needs to exercise the binding successor with a live consumer.

**Owner-authorized descriptor enrollment (2026-12-01, Node `ac2869a45`).** The stopped successor command now carries both canonical blocks at the signed role-specific CIDs. Agora verifies the blocks, retains them atomically with the new generation, resolves them only within that generation and clears them on cut. Provider-local rearm retains its exact-head and capacity checks. Rust 1.88 passed 70 library cases, two provider process cases and 14 daemon device cases, with one pre-existing ignored library case. The process fixture keeps both new descriptors out of the startup registry and checks wrong order, truncation, lost acceptance, restart, exact delegated CAS and later cut. Lean 4.19 checked the corresponding descriptor transitions and historical replay.

**Independent device ceremony diagnostic (2026-12-01, Node `5068b1e31`).** In a separate isolated topology, the ordinary stopped-profile CLI on clean B independently pinned Agora, cut A, selected and repaired the retained state, then installed its own fresh delegated pair. The provider operator performed the exact-head capacity rearm. Neither public key of B appeared in the provider startup registry, whose digest matched across the procedure. After provider restart the old device could not read the recording within its original validity interval. The private archive holds `fed-crypto/p104-m2-device-enrollment/regression-manifest.json` (SHA-256 `5b577d90d1bb3f875c8e089489a8eacfd546bebff532afc26cd9d1b0ea3138a2`).

**Scoped write selection (2026-11-30, Node `fd3bac30d`).** The shared binding verifier accepts the independently expected participant or nym as a Vault recipient and checks the exact X-Wing purpose, signed body and checked key. The stream rejects cross-purpose bindings and revocations in either arrival order. Thirteen common Lean/Rust traces exercise effective time, exact durable revision, expiry, revocation and the absent-basis refusal over the supported X-Wing stream. The ordinary Agora process fixture uses the selection in the recording writer, with the durable basis supplied by the fixture. Current-state installation after total loss, persistence of the family clock and revision, component re-use checks across families and the mailbox timing profile still require their owning gates.

**Device-local write floor (2026-11-30, Node `dc1337ba0`).** The Agora family now seals its effective clock and exact binding revisions before returning a local write decision. An expired effective successor observed for the first time on a refused write prevents a return to the older binding after reopen. Lean checks the expired-head property under an authenticated prefix and durable write. The local projection still requires an independently authorized current basis. Installation and activation from the provider after full history loss remain open.

**Exact device succession (2026-12-01, Node `9da43572e`).** [S008](../60-solutions/008-agora/008-agora.md#recovery-device-successor) returns the original challenge and historical acceptance for the committed owner intent after provider restart. An altered operation ID or head fails even with the same keys and validity. The stopped device checks the exact acceptance and then obtains a fresh observation of the matching current delegation. Ordinary confirmation can install only initial admission or acknowledge an already saved grant. Lean 4.19 checked the historical/current split. Rust 1.88 passed 27 Agora library tests, two Agora process tests and 12 daemon custody tests. The live binding activation and independent-provider ceremony remain separate gates.

**Monotonic retirement on the provider line (2026-12-01, Node `a8b3764e6`).** The review validates inner role custody before folding restrictions on the authenticated line. An older approved content base inherits later `Retired` even when their sealed revisions carry distinct inner snapshot IDs. Later active additions still require approval. Repair creates a new inner snapshot ID that supersedes the chosen content base while submitting against the exact outer provider head. Eight shared Lean/Rust traces and 16 daemon tests passed, including sealed snapshots over pinned TLS and replay after a lost response. Local operational installation and activation remained open at that checkpoint.

**Stopped Vault installation (2026-12-01, Node `b3d0babed`).** The [P059 ceremony](059-participant-and-nym-key-role-derivation.md#installing-the-repaired-local-vault) reopens the exact repair receipt, matches the current cut generation and pinned provider head, and installs the chosen content in the local passphrase-protected Vault. The review fixture rejects a stale head before writing custody, retains later `Retired` facts, and resumes the same sealed bytes after losing the `latest` projection. Lean 4.19 checked the local publication model. Rust 1.88 passed 24 recovery-bundle tests, 54 profile tests, five scoped case-recovery tests and the binary CLI ingress probe. The wider ADC set had one subprocess TLS setup failure and 25 ignored tests. The live binding gate and independent-provider operational campaign remained open.

**Participant agreement evidence in recovery (2026-12-01, Node `04536ecb8`).** P059 provider capsules v2 carry up to 128 bounded signed `participant/dh` observations without a mnemonic on the publisher. Repair folds authenticated facts across the reviewed line under the independently derived signer. A later revocation survives selecting the older Vault base and an invalid sibling record. The stopped installer records restrictions before publishing the local Vault, with the live basis withheld. Rust 1.88 passed 24 recovery-bundle, three role-recovery and two journal tests. Lean 4.19 checked historical import and the existing recovery traces. Ceremonial successor issuance and provider-confirmed activation remain open.

**Participant successor issuance after device loss (2026-12-01, Node `a5d64b3c7`).** The stopped review pins the exact predecessor body and reconstructs its distinct key index from the contiguous signed participant chain. Pending statements, incomplete evidence and an unconfirmed local successor block issuance. Owner repair carries the distinct signed successor in private capsule v3. The TLS fixture checks wrong-index refusal, loss of the CAS response, byte-exact replay and installation with the live basis withheld. Rust 1.88 passed 25 recovery-bundle, three role-recovery, two journal and 42 identity tests with two existing manual probes skipped. Lean 4.19 checked the agreement model and eight recovery-base traces. Orbidocs verified 2,483 schema mirror pairs. Protected-theft issuance, fresh provider-confirmed activation and the first family consumer remain open.

**Stopped participant successor activation (2026-12-01, Node `be6e0783c`).** The owner command reopens the exact repair and verifies the installed device acceptance, the current pinned head and the current delegate pair and generation. Local custody admits only the same effective, unrevoked signed body. Its initial window is capped at 60 seconds from the oldest checked observation and at the delegation expiry. The pinned TLS fixture verifies activation, read-back from sealed custody without a mnemonic, the exclusive deadline and permanent fencing upon observing a changed head. Rust 1.88 passed 25 recovery-bundle, three role-recovery, two journal, four identity-restore and 42 identity tests, with two manual probes skipped. Lean 4.19 checked the activation and history models plus eight recovery-base and 24 recovery-line traces. The first family's R7 refresh, protected-theft issuance and isolated qualification remain open.

**Delegated exact-head refresh (2026-12-01, Node `d34cd9875`).** An already activated participant can refresh the exact repair anchor without a mnemonic. The installed delegate requests a nonce-bound current head from the pinned provider. The response must match the private line, delegate generation, accepted head and the locally effective signed body. Runtime refuses an expired observation and a regressed clock. A signed changed head durably fences the authority, including for a loaded role. The pinned TLS fixture and the affected recovery, role, journal and restore groups passed 34 Rust 1.88 tests, with the existing cost probe skipped. Lean 4.19 checked the refresh and clock rules and the existing 8 recovery-base and 24 recovery-line traces. Advancing the anchor over a later publication and authorizing the separate Agora Vault recipient remain open.

**Exact publication provenance (2026-12-01, Node `62a2a8591`).** The ordinary P059 publisher seals the effective `participant/dh` binding revision against the exact signed CAS before first send. A verified receipt advances the local predecessor without extending the live window. A fresh attestation can match that exact staged CAS after a lost response and renew the same current binding. A changed head without corresponding provenance fences the old authority, including on acknowledgement while the previous window is still valid. The pinned TLS fixture exercised a lost reply, two consecutive publications, exact readback and both refusal paths. Rust 1.88 passed 27 recovery-bundle, three role-recovery, two journal, four identity-restore and 42 identity tests, with two manual tests excluded. Lean 4.19 checked advancement without renewal and fencing after unproven displacement. Agora Vault still owns its recipient bindings, authority and family qualification.

**2026-11-30 review.** The first live family owns operator ingress, closed decoder dispatch and scoped delivery of issued revocations. Online authorization and custody depend on P104-028. Node `fab950e03fc3` qualifies the private role-agreement port, historical file authorization, retained history and restore activation in the [P104-008 campaign](#xwing-role-recovery-qualification). Node `41c0d70ff` checks both closed record schemas, subject-scoped composite signatures and effective-time inputs. An independent Python/OpenSSL fixture covers both records and five invalid bindings. Rust 1.88 passed 29 identity tests with one unrelated skip. Lean 4.19 checks the restored-handle safety properties. The first live family (P104-005 or P104-006) owns activation after total history loss, its `select_write_binding` trace and its R7 evidence policy.

**2026-11-30 M1 authority contract.** [P059 provider recovery authority](059-participant-and-nym-key-role-derivation.md#provider-recovery-authority) and [S008 provider enforcement](../60-solutions/008-agora/008-agora.md#private-provider-authority) govern provider-backed history and device rights. Issue and renewal require durable confirmation. Revocation narrows local policy from its effective time and can be delivered to correspondents while publication waits. A fresh provider attestation may support activation of a confirmed successor after total history loss. Unavailable or conflicting attestations leave the handle recovery-only (`status-unavailable` or `status-conflict`). The provider sees ciphertext and version metadata. The verified Lean authority slice covers both delegation scopes, an unexpired stale credential, a staged effect across cut and restart, and an independent grantee. The [closed line controls](../60-solutions/008-agora/008-agora.md#private-recovery-line-records) cover signed CAS and receipt, head query and nonce-bound attestation. The CAS planner and Lean agree on 24 shared transitions, including exact replay, stale authority, competing predecessors and a repair at full ordinary capacity. The reviewed Rust 1.88 library run passed 77 Agora Core, 32 identity and 201 Schema Gate tests with one independent fixture writer ignored.

**SQLite effect boundary.** Eight Agora service library tests exercise signed CAS and head queries, concurrent writers, exact replay after reopen, rollback of both payload lanes, and owner repair with ordinary capacity and database pages fully committed. The 24 shared traces also pass through the verified control and SQLite transaction.

**Dual-owner cut ingress (2026-11-30).** Node `587761db0` verifies both ceremonial roles and the exact delegate pair using the closed [device-cut control](../../schemas/agora-recovery-device-cut.v1.schema.json). The provider samples its clock inside the write transaction and reserves pages separately for the challenge, cut and repair. Exact retries reconcile the cut after restart or challenge expiry. The scoped Rust 1.88 run passed 244 library tests (one existing ignored vector writer) and five legacy Vault binary checks. Lean checks challenge expiry and the impossibility of a second apply. SQLite exercises rollback, pin and deadline refusal, previously admitted lines and repair at the current page limit.

**Signed provider responses (2026-11-30).** Node `384ecb482` composes the committed SQLite facts with the dedicated response-signing port. The [device-cut response](../../schemas/agora-recovery-device-cut-response.v1.schema.json) matches the exact intent and phase. CAS receipts and nonce-bound head observations use their existing closed records. The reviewed run passed 246 Rust library tests (one existing ignored writer), five legacy Vault checks and both Lean models. The component tests withhold the reply on a failed storage transition or an unavailable or wrong-key signer, then reconcile the committed result after restart.

**Private owner lookup (2026-11-30).** Node `e3c682663` implements the [S008 first lookup](../60-solutions/008-agora/008-agora.md#recovery-authority-lookup). The component builds an exact cut solely from a provider-signed current generation and delegate pair, then verifies its receipt and the new authority after reopening SQLite. It refuses a wrong owner, expired deadline, replay under a fresh nonce and delayed intent. The reviewed run passed 248 Rust library tests with one existing ignored writer, five Vault checks, Lean and 2410 schema mirror comparisons.

**Provider-bound software recovery keys (2026-11-30).** Node `206ea6f31` derives the opaque line and two ceremonial signing keys from the BIP39 root and full binary CID of the pinned provider. The [independent vectors](../../schemas/golden/p059-provider-recovery-derivation.v1.json) cover five labelled outputs for each of two providers. The Agora test now starts B with the phrase and provider pin, derives its own owner keys, performs private lookup, cuts the registered pair and verifies its absence after reopen. The reviewed Rust run passed 95 library tests (three existing external-vector or writer cases ignored) and five Vault checks.

**Software provider signer custody (2026-11-30).** Node `c0cfd022a` implements the [S008 sealed response key](../60-solutions/008-agora/008-agora.md#recovery-provider-response-custody). The component reopens the persisted envelope against the original pin and opens the key only for an exact response operation. The reviewed run passed 16 library tests and five Vault checks, including wrong alias, changed audience, tampering and the phrase-to-cut sequence after reopening the provider. The fixture wraps with a policy-bound SealerEngine and an in-memory wrapping-key backend.

**Private control ingress (2026-11-30).** Node `6e8ffc062` implements the [S008 ingress](../60-solutions/008-agora/008-agora.md#recovery-private-ingress) for authority lookup, cut, head and CAS. The component resolves descriptors from installed material by SQLite pins and refuses altered or excessive snapshot bytes before the effect. A CAS with valid proof for a previously admitted writer is refused when a competing connection applies the cut while the descriptor is resolved. The reviewed run passed 17 library tests, five Vault checks, both Lean models and 2411 mirror comparisons.

**Private transport (2026-11-30).** Node `1e15153d8` implements the [S008 socket adapter](../60-solutions/008-agora/008-agora.md#recovery-private-transport). Both peers require the Orbiplex hybrid group and dedicated ALPN. The client checks the independently enrolled TLS leaf before sending and validates the signed records with the separate provider pin. A real loopback TCP test composes all four controls with the protected signer and SQLite. It refuses plaintext, classical-only TLS, wrong credentials or ALPN, an oversized frame, changed snapshot bytes and a stale writer after cut. A half-close withholds the CAS receipt after verified ingress. Exact retry after reopen confirms the original acceptance. The reviewed Rust 1.88 run passed 18 library tests, five Vault regressions and scoped Clippy. Both Lean models and 2411 mirror comparisons passed.

**Provider startup (2026-11-30).** Node `552b45f42` connects the [private socket to ordinary Agora startup](../60-solutions/008-agora/008-agora.md#recovery-provider-host). An explicit operator profile adopts separate owner-private credential, wrapping-key and service state directories. Startup checks the exact response pin, TLS private key and public descriptor registry, then opens the existing database with its installed budget. A fresh operator derives the two keys from the phrase and provider pin, reads the pair, performs the cut over the dedicated listener and reads a fresh observation after process restart. The tests also refuse missing state, overlapping directories, shared key material and a changed provider pin. The bounded-server regression confirms that a rejected private socket sends zero plaintext bytes and accepted connections count once. The reviewed Rust 1.88 run passed 18 library, 237 binary, one process-boundary and 14 bounded-server tests. The two Lean models and strict library Clippy passed.

**Private history readback (2026-11-30).** Node `6966778f0` implements the [S008 recovery catalog and fetch](../60-solutions/008-agora/008-agora.md#read-recovery-history). An owner query names the current authority and exact head. Catalog pages link across exact predecessor digests and preserve pruned-version facts. The pinned response signer binds each result to the exact query. The normal Agora process returned an older opaque payload after a device cut and restart. The Rust 1.88 review passed 19 Agora library, 240 binary, one process, 32 identity and 207 Schema Gate tests (one existing identity fixture writer ignored). The recovery-line Lean model checks the current anchors for history disclosure and still agrees on the 24 CAS traces.

**Indexed X-Wing derivation (2026-11-30).** Node `7faa18c80` implements the [P059 role, purpose and index table](059-participant-and-nym-key-role-derivation.md#indexed-xwing-derivation) with unchanged P104-008 keys at index 1 and a distinct ceremonial Vault recovery recipient. An independent Python generator reproduces 18 role-purpose-index vectors and the Vault recovery seed. Rust 1.88 passed 49 crypto and 32 identity library tests and the multi-process P104-008 recovery regression. The indexed material is available to the activation and export work.

**Vault recovery capsule and owner repair (2026-11-30).** Node `12297fdac` implements the [P059 capsule](059-participant-and-nym-key-role-derivation.md#vault-recovery-capsule-v1) for a verified provider line or a local bundle. The public recipient wraps a fresh, single-use content key. The opener binds provider content to the exact authenticated readback. Python/libsodium vectors freeze the context, key, authenticated framing and payload for both audiences. The ordinary Agora process campaign writes a private Vault with a retained nym, accepts a later capsule wrapped to a different recipient, cuts the existing device and restarts. The old delegation fails. The ceremony opens the earlier Vault from a verified fetch, rejects reusing the earlier version as the write predecessor and repairs against the current head. A second restart and exact retry reconcile the same repair after simulated receipt loss. Rust 1.88 passed 35 identity, 19 Agora library, 240 Agora binary and one ordinary-process test.

**Local recovery bundle v2 (2026-11-30).** Node `e73cc32d2` brings the [P059 public recipient and bundle profile](059-participant-and-nym-key-role-derivation.md#vault-recovery-bundle-v2) through the daemon's local export and import capabilities. Fresh provisioning and the existing passphrase ceremony enroll the private-to-host public pin. A restarted A with its stored mnemonic removed opens the Vault through the normal unlock and exports the latest snapshot and an opted-in case key. A fresh B refuses a missing or mismatched independent fingerprint, a replacement capsule and a wrong phrase before installing identity state. After import and a second process start, B opens the exact Vault plaintext and loads the restored case secret without a persisted mnemonic. A stopped-profile archive records the source pin as historical, and Identity restore omits that source record. Rust 1.88 passed both process campaigns, 8 bundle, 1 case policy, 53 profile recovery, 11 participant key, 3 identity-store and 208 Schema Gate tests.

**Shared private transport (2026-11-30).** Node `f78274049` shares the bounded TLS framing between the Agora endpoint and reusable client. The client verifies exact snapshot bytes before sending and accepts a receipt only when the pinned provider proof matches the submitted CAS. A different valid receipt leaves the outcome unknown. The Agora library, binary and private host probes passed 260 tests on optimized Rust 1.88, including wrong-receipt refusal and exact retry. Lean `SnapshotPublication` models staging and reconciling one durable intent.

**Durable publication owner (2026-11-30).** Node `2a7103010` adds the daemon journal, which retains the exact signed CAS and capsule before send. A seven-process loopback TLS probe exercises a lost response, competing preparation, an unrelated provider receipt, exact retry, refusal of a regressed head, acceptance of the next CAS and a mismatched receipt on disk. The checked Lean model covers the local predecessor condition and exact replay. A real stopped-profile cut and isolated restore exclude device-local custody. The profile recovery suite passed 54 tests on optimized Rust 1.88, with two existing probes ignored. Agora passed 260 tests including the ordinary provider process. Identity passed 35 tests with one external probe ignored.

**Device custody and explicit publication (2026-11-30, Node `6579dc7c8`).** The stopped-profile ceremony adopts an independently checked pin, generates two separate sealed device keys and confirms installation against a fresh observation from the pinned provider. The ordinary operator route requires loopback and authority for the current Vault participant. It projects the unlocked Vault and eligible case keys into an authenticated provider-line capsule and resumes from the exact journal. Focused tests separately verify device custody and signed delegation, route protection, a real Vault capsule exported after mnemonic removal, and exact transport retry. Optimized Rust 1.88 passed 78 daemon tests with two existing probes ignored, 208 Schema Gate tests and 10 custody-fence tests.

**Provider operator admission and reserve preparation (2026-11-30, Node `30fad16b8`).** The ordinary Agora binary admits a private line and prepares the next reserve with its existing stopped-provider lock. Exact rearm checks the current generation and repaired head, retains the previous repair, allocates the new capacity atomically and charges it once. The migration keeps prior repair bytes. The process probe runs both commands, protects against a running provider and wrong head, and verifies that a fresh authority read still reports the cut after rearm. Optimized Rust 1.88 passed 263 Agora tests and two scoped CAS planner tests. Lean RecoveryRearm and the existing 24 line traces passed.

**Post-cut successor installation (2026-11-30, Node `16cf81d53`).** The [S008 private successor control](../60-solutions/008-agora/008-agora.md#recovery-device-successor) ties both ceremonial proofs and the fresh challenge to the exact rearmed head, new pair and validity. Rearm reserves both phases before reporting readiness. Applying the control installs both device rights in one transaction and preserves the repaired base. The stopped-profile command checks a fresh match against the pinned provider before sealing the local grant. The scoped Agora suite passed 265 tests on optimized Rust 1.88, including exact recovery of the receipt after a restart, an injected rollback, exhausted ordinary capacity and a prior store's rearm migration. The Node run passed 63 daemon, 35 identity and 208 Schema Gate tests with three pre-existing opt-in tests skipped. The local command rejects a missing head, extra field or non-private request file. Lean 4.19 checked the successor transition with its reserved-capacity and current-time assumptions and reran the 24 shared CAS traces.

**Recovery-base review (2026-11-30, Node `702a5b0f8`).** The stopped-profile [P059 review ceremony](059-participant-and-nym-key-role-derivation.md#provider-recovery-base-review) requires a fresh cut view at the adopted pin. The holder inspects a signed descending catalog and opens snapshots only after matching their exact acceptance. The local report names the separate current head and selected content base. In the TLS fixture, ciphertext for another recipient becomes a gap. A later readable version exposes a retirement, a dropped subject and an addition awaiting approval. A different Vault ID cannot supply restrictions for the selected base. The Lean model and Rust comparator share eight traces. The focused optimized Rust 1.88 daemon suite passed 67 tests, with two existing opt-in probes skipped. The read-only review has no live authority, local installation or provider write effect.

**Approved owner repair (2026-11-30, Node `fe28f9cb3`).** The [P059 repair ceremony](059-participant-and-nym-key-role-derivation.md#provider-recovery-owner-repair) compares the exact cut view, provider head, content base and operator-approved report digest before staging an owner CAS. The new encrypted Vault preserves verified same-Vault retirements, including later-only retired entries. Later active additions stay outside the repaired base. The historical case projection is rewrapped to the fresh capsule key without changing the inner bytes or original validity. The private journal retains the exact signed control and capsule for the same approved retry after an uncertain response. The TLS fixture loses the first receipt, reopens the journal and reconciles the identical capsule against the current provider predecessor. It rejects a changed approval and preserves a later retirement absent in the base. The optimized Rust 1.88 run passed 67 daemon and 34 case custody tests with two existing opt-in daemon probes ignored. Lean checks the approval and exact-retry laws. The repair response confirms storage.

**Stopped-profile device cut (2026-11-30, Node `1032db01a`).** The [P059 cut ceremony](059-participant-and-nym-key-role-derivation.md#provider-recovery-device-cut) discovers the admitted pair through a fresh signed observation and asks the owner to approve both exact keys. The client stages the challenge-bound signed apply before sending. Exact local replay verifies the historical receipt. Replacing an unconfirmed expired act requires a fresh signed observation of the same earlier pair and a new operation ID. The TLS fixture refuses a changed pair before prepare, drops the first response, reopens the journal, confirms the original cut by exact replay and reads the new generation with no delegates. Optimized Rust 1.88 passed 69 daemon tests, with two existing opt-in probes ignored. Lean checks the retry, replacement and effect-time laws. The retirement of both references is atomic in the private line store.

**Private Vault passport issuance (2026-11-30, Node `a4059c6e3`).** The [P032/S008 profile](../60-solutions/008-agora/008-agora.md#private-vault-passport) issues and refreshes over the pinned private TLS listener after checking the durable cut generation, Vault holder, exact partition, time bounds and admitted operations. The client binds the response to the exact signed request. Provider-local binding is unique and its exact retry is free. Local token-only routes refuse the reserved private namespace. The reviewed Rust 1.88 run passed 509 tests, with one existing independent Genesis writer test ignored. The ordinary Agora process over pinned loopback TLS refused reissuance to the cut device while its earlier passport was still unexpired, issued to the installed successor after restart, and refused a response for another request nonce. Ordinary HTTP refused canonical and malformed references in the reserved namespace. Lean 4.19 checked the issuance model, the delegation model and the 24 recovery-line traces. Orbidocs verified 2,469 schema mirror pairs.

**Channel-bound Vault operation proof (2026-11-30, Node `6d8079222`).** The closed S008 operation record binds the exact passport digest, selector and PUT byte length and digest to the holder signature and a TLS exporter specific to one connection. Rust 1.88 passed 510 tests with one existing independent Genesis writer case ignored. A proof-checking dispatch over the production TLS codec received the exact attached fixture and refused the same proof on a second real connection. The ordinary Agora binary refuses artifact effects pending the shared authority and storage transaction. Lean 4.19 checked proof matching, denial after cut, and the existing 24 recovery-line traces.

**Transactional private Vault effects (2026-11-30, Node `a32d8c5f4`).** Agora checks the current generation, holder, grant and exclusive validity in the same SQLite immediate transaction as PUT, LIST, GET or DELETE. The ordinary process accepts v2 versions, returns the original exact retry after a later head, rejects changed content and wrong predecessors, keeps tombstones across restart and refuses writes past the separate Vault partition quota. A cut blocks all four operations from the still-unexpired passport even after restart. A competing SQLite connection cuts after proof verification and before the LIST effect. The installed successor reads the exact active version while the tombstoned entry remains hidden. Rust 1.88 passed 587 tests with the existing Genesis writer ignored. Lean 4.19 checked the version and authority models and 24 recovery-line traces, and Orbidocs verified 2,472 schema mirror pairs.

**Owner Vault retention (2026-11-30, Node `c399eb1f9`).** S008 accepts owner-signed marker catalog, restore, extension and early finalization. The pinned provider signs exact-request readback. Ordinary Agora refuses a delegate's retention act and an owner act for an obsolete revision. It restores the exact bytes, fences the old DELETE, removes finalized versions and reuses the released quota. A v4-to-v5 migration preserves the original deletion deadline for retry. The restarted SQLite store refuses restore at the exclusive deadline, expires the marker in the periodic sweep transition and preserves its terminal fence when the clock regresses. The provider schedules bounded expiry batches; disposal covers the primary managed database. Rust 1.88 passed 511 tests, with one independent Genesis writer ignored, and the focused migration retry passed. Lean 4.19 checked the retention and authority models and 24 recovery-line traces. Orbidocs verified 2,474 schema mirror pairs. Replica and backup disposition, grantee custody and private index installation (see P104-006), recording custody and recovery, routine renewal, a separate provider host, signed revocation and archive-source merge, operational Vault installation from the confirmed repair (historical recording catalog covered below in P104-006), live successor activation and family qualification remain open. Node publication remains with this row. P059 uses a typed AGPL service port beside the existing Apache `HostSigner` on one engine. Separate caller labels, domains and unlock capabilities guard local recovery, live receipt and binding management. Revoking the participant signing key disables live operations. An explicit operator recovery unlock can still open retained files. P104-025 supplies the second backend for reviewing a generic, purpose-bound decapsulation primitive on `HostSigner`. Such an extraction needs a separate owner grant, package file list and audit. The signer selects the authorized handle by subject, purpose, suite and generation. Exercise purpose refusal before any primitive is called. P104-007/026 run the cross-family checks with concrete session handles. Exercise recovery-only, current and revoked handles. Check identical input through operator-local and live paths, explicit local unlock, fresh activation and refusal of recovery output at live sinks. Qualify the common signer interface with X-Wing, including correct-key parity and locked, revoked, wrong-purpose and wrong-suite refusals. P104-025 integrates and exercises the P-384 backend through that interface. Preserve legacy X25519 DH callers. Identity verifies the two §7.7 record profiles against the expected subject; the consuming family selects the binding at write time. Exercise conflict, revocation before binding, cache and durable state loss, restart and the corresponding Lean/Rust traces. Resolve node publication (OQ2). Exercise direct delivery of each P059 binding only to the intended subject scope and verify its absence from discovery and advertisement projections. P037 and identity owners

### P104-028 criteria and diagnostic history {#p104-028-tracker-history}

#### P104-028 observations before the combined repeat (2026-12-16)

[Nine nym cells](#p104-joined-nyms) met both Linux budgets after
replacement. [Three joined participant depths](#p104-joined-io) passed
timing and I/O after succession. All 12 cells met both budgets on the
December 10 pins.

The [bounded guest retake](#p104-native-guest-clock) passed 12/12 after one
guest clock step. The [joined C2 retake](#p104-joined-c2) confirms one
participant series after succession. The
[December 13 retake](#p104-native-receive-retake) verified 108 exact reads
and passed I/O in all cells but missed three warm limits.

[First-read](#p104-passport-wait-attribution) and
[warm waits](#p104-scheduled-passport-waits) were measured separately.

#### Scheduled warm passport waits (2026-12-13) {#p104-scheduled-passport-waits}

A fresh N1/J1 diagnostic on Node `02950203c` and Orbidocs `9d772d00`
observed a signed-start wait on **each warm position** in different
processes. Each stopped grantee read requests its own passport under
[S008](../60-solutions/008-agora/008-agora.md#private-recording-client).
The provider sets the signed start from its whole-second clock. The
macOS reader waits on that passport and checks local authority again.
Only raw socket waits are outside the budget.

| Probe | Read in process | Local ms | Signed-start wait ms | Other local ms |
| --- | ---: | ---: | ---: | ---: |
| 5 | 4 | 421.283 | 390.263 | 31.021 |
| 6 | 3 | 412.697 | 383.808 | 28.889 |
| 7 | 2 | 376.131 | 348.645 | 27.486 |

Both parts independently exceeded 25 ms in all three samples. Values
are rounded separately. The other 21 instrumented warm reads had no
wait and took 17.279–22.651 ms. The two operation proofs together took
6.218–8.617 ms in the three affected samples and 1.888–5.539 ms in
the other 21. The aggregate child CPU counters cover a whole process.
They do not explain the extra work after waking. Four first reads also
missed 125 ms, including one uninstrumented control. The earlier
[native misses](#p104-native-receive-retake) remain unattributed.

Eight probe processes ran between two controls on the same Rust 1.88
release binary. Launch targets spanned the guest second in 125 ms steps.
Each process made four consecutive reads. The Linux guest led the host
by about 400 ms across 22 clock brackets. Neither clock was adjusted.
One recording yielded 45 exact reads including setup and four separate
I/O reads. Each I/O sample had two output syncs, no other syncs,
no commits and no SQLite `xSync`. Both refusal controls left no output.
An earlier profile stopped before timing after one exact setup read.
Moving the inspector's build copy out of module discovery let the same
inspector verify the same stopped profile. Its failed setup is retained
separately. The scheduled diagnostic stopped on direct warm wait evidence.

The [reader](node:tools/acceptance/fed-crypto/README.md#replay-signed-passport-waits-p104-006-and-p104-028)
at Node `aa1a0dbdd` confirmed seven timing misses and zero I/O misses.
It also reproduced the [two-probe comparison](#p104-passport-wait-attribution)
and the two ordinary matrix verdicts. The diagnostic changes neither
the joined qualification nor the operational NTS gate.

The private archive retains 45 members under
`fed-crypto/m2-passport-reuse-20261213/retained-wait/manifest.sha256`
with SHA-256 `e1ee7b99ae6652500946b3f2c3764f95865a3569c4bb0034f4327f227f1b3592`.
Verify that manifest and its indexed cell. Replay with campaign
`m2-passport-reuse-20261213`, eight probes and the following pins.
Exit 1 reports measured overruns.

- `preflight.json` — `ba6c0fe85355d5a5ccd0122468622e49ddad469e4ac0b19e448b809cf2d59777`
- `cells.sha256` — `5dd891930c4a589ef05cb7fb30ebcd102c9ae00c01e7e826dbece05f3ebfdc7e`

#### Signed passport wait attribution (2026-12-13) {#p104-passport-wait-attribution}

On Node `e139e3a94` and Orbidocs `a3f71ac0`, the opt-in
[receive instrument](node:tools/acceptance/fed-crypto/README.md#admitted-agora-receive-measurement)
counted actual waits for the signed start. Its interval includes wakeup
and excludes both authorization checks. It stays in the latency budget.
Both builds ran the same twelve start-window traces. Seven transport
tests, twenty recording tests and forty-four acceptance tool tests passed.

The diagnostic used the same host and compiler profiles as the
[native retake](#p104-native-receive-retake). Agora and Messaging matched
their previous binary digests. The daemon, reader and inspector were
repinned. Each fresh profile ran two instrumented processes between two
controls on one reader binary. Each process made four reads. A separate
I/O process followed. The last three profiles tested whether a warm
probe would spend more than 25 ms waiting.

| Nyms / records | Guest relative to host, approximate ms | Signed-start waits in probes (ms) | Warm misses in controls (ms) |
|---|---:|---|---|
| 1 / 1 | −195 | none | none |
| 10 / 100 | −277 | none | none |
| 100 / 100 | +399 | 242.209 | 420.928 |
| 1 / 1 | +49 | 42.092, 11.931 | 34.516 |
| 1 / 1 | +494 | none | 470.460 |
| 1 / 1 | −410 | none | none |

**The 242.209 ms wait alone exceeded the first-read limit.** The
same sample took 297.420 ms locally. The two shorter waits occurred on
first reads within budget. No warm probe waited. The three warm misses
in controls have no stage attribution. A leading guest alone does not
establish a wait. These measurements leave the three earlier warm
misses and the joined budget open.

Each writer stored one recording. All 126 reads matched (six setup,
96 timed and 24 independent I/O reads). Every I/O read showed two
output syncs, zero other syncs, zero commits and zero SQLite `xSync`.
All twelve refusal controls left no output. Sixty elapsed-time
brackets passed. The operational NTS gate remains open.

The private acceptance archive retains 30 files under
`fed-crypto/passport-wait-20261213/retained-wait/manifest.sha256`
with SHA-256 `f84074d437f3c5daf7035dd45ee9cd5e1344bb44be34db9f4c25d27be189d927`.
Check that manifest and the six cell manifests indexed by
`cells.sha256`. Run `python3 -IB replay.py` from the collection and
compare with `replay.txt` on the pinned checkout.

#### Native grantee with a single guest clock step (2026-12-13) {#p104-native-guest-clock}

On Node `017164b80` and Orbidocs `8fdee60d`, **12 of 12** fresh
cells passed the timing and I/O limits under a bounded relative
clock condition. This is a separate result from the [ordinary start
retake](#p104-native-receive-retake). That result remains 9 of 12.

The Apple M4 Max used macOS 27.2.1, Rust 1.88 release at optimization
level three, no incremental compilation and FileVault working storage.
Each trial started a separate Ubuntu arm64 guest with the same Agora
binary built with Rust 1.94.1. Before starting the provider, the guest
set its time once to the host reading plus half the guest round trip.
The initializer refused round trips above 10 ms or steps above two
seconds. It exited before the unprivileged provider started. No host
clock, passport window or authorization check changed.

**Diagnostic comparison.** The same binaries ran first with a step,
then with ordinary guest startup, using independent profiles. The
ordinary guests led the host by about 207 and 295 ms respectively.

| Grantee / records | Guest startup | First ms | Warm 1 | Warm 2 | Warm 3 |
|---|---|---:|---:|---:|---:|
| N10 / 10 | Aligned | 43.288 | 17.321 | 17.835 | 18.152 |
| N10 / 10 | Ordinary | 41.862 | 182.959 | 19.490 | 18.865 |
| Participant / 1 | Aligned | 42.612 | 15.573 | 18.053 | 18.875 |
| Participant / 1 | Ordinary | 325.967 | 20.228 | 19.556 | 17.988 |

The two ordinary misses remain recorded. Start phase also varied.
Only the [separate wait diagnostic](#p104-passport-wait-attribution)
measured time inside the passport wait itself.

**Fresh matrix.** All twelve cases ran once. A participant and nyms
in vaults of 1, 10 and 100 entries each used journal depths 1, 10 and
100. The largest observed absolute offset bound after alignment was
2.559 ms, rounded up. The reader required both ends of each interval
within ±10 ms after the step and around the timing and I/O series.
These observations cover the sampling instants. Operational S023 time
and the joined qualification remain open.

All 108 reads matched the writer, including 48 timed and 48 separate
I/O reads without a stored grantee mnemonic. Maximum local time was
58.306 ms on the first read and 23.635 ms warm against limits of
125 and 25 ms. Only raw TCP waits were deducted. N10/J10 took
42.026, 18.325, 17.242 and 18.849 ms. Every I/O read showed two
output syncs, no other syncs and zero commits or SQLite `xSync`.
All 24 refusal controls left no output.

**Replay.** The technical archive holds 39 files in
`fed-crypto/clock-alignment-20261213/retained-matrix`. Verify
`manifest.sha256` against
`645abc778678b2d030595968ea5905c69dfd7ae64031d9002e7ceb6c4bc64516`,
then the 16 manifests in `cells.sha256`. Follow `report.md` for the
four diagnostic and control cases. The [matrix reader](node:tools/acceptance/fed-crypto/README.md#replay-the-twelve-ordinary-agora-cells-p104-028)
at Node `2ae6fc4b8` reproduced the earlier result byte for byte
and returned exit code zero with these new SHA-256 pins.

- `preflight.json` — `453d0b11dd2fc481ce604e773f7f2e7ff48cbf46f51b9e678fab30e9bf725c34`
- `matrix-readback.json` — `b6df0053b6ed37c5e8d9d2e662b3b6e8b120929e5f909cb353ab896dffc94cbf`

#### Native ordinary grantee retake (2026-12-13) {#p104-native-receive-retake}

The [receipt reader](node:tools/acceptance/fed-crypto/agora_receive_budget.py)
reproduced the 12 passing cells on the December 10 pins. On Node
`98904ad7e` and Orbidocs `5803671a`, **9 of 12** fresh cells met
both budgets. The ordinary participant and nym grantee profiles used
no stored mnemonic at read time. The Apple M4 Max ran macOS 27.2.1
with FileVault working storage, Rust 1.88 release at optimization level
three and incremental compilation disabled. Each cell used a fresh
Linux arm64 Agora built with Rust 1.94.1. Only raw TCP connect, read
and write durations were subtracted.

All first reads met 125 ms (maximum 56.229 ms). Of 36 warm reads,
33 met 25 ms. All three misses occurred on the second warm read.

| Nyms / journal records | First (ms) | Warm 1 | Warm 2 | Warm 3 |
|---|---:|---:|---:|---:|
| 1 / 1 | 43.602 | 18.617 | 321.905 | 20.364 |
| 10 / 100 | 43.458 | 16.202 | 292.900 | 16.264 |
| 100 / 100 | 44.774 | 19.583 | 243.210 | 18.951 |
| 10 / 10 (comparison) | 56.229 | 19.402 | 17.921 | 19.352 |

The guest led the host by over 330 ms in the three affected cells.
All 48 clock brackets passed the elapsed-time check. No same-sample
span isolates [passport-start waiting](#p104-n100-j10-passport-start)
in these runs. Measure that stage on a separate diagnostic and keep
the full elapsed cost for the budget. Operational UTC remains open.

Each writer stored one recording. All 108 reads matched the original
bytes (12 setup, 48 timed and 48 independent I/O reads). Every I/O
sample showed two output syncs, no other syncs and zero commits or
SQLite `xSync` calls. All 24 wrong-grant and wrong-passphrase controls
refused without output. The isolated retake leaves the shared federation
and replacement-device timing gate open.

Two earlier N10/J10 setups stopped before timing. The first refused
device confirmation with zero recordings and an unresolved cause.
The second produced one recording and a successful ordinary read,
then the inspector found two module factories. Moving the build
source out of discovery let the same stopped inspector authenticate
ten nyms and one initial record. The two fresh diagnostic cases
exceeded a warm limit (P0/J1) and the first limit (N10/J10). They
remain separate from the twelve measured cells.

The private archive retains the 34-member collection at
`fed-crypto/joined-cost-20261213/retained-matrix/manifest.sha256`
with SHA-256 `5c8ce7e175a537f9e369eb3ca943e254114a881b6fa48e3928bcf75527bbcefb`.
Its index binds the 12 cell manifests and two diagnostic manifests.
The [replay command](node:tools/acceptance/fed-crypto/README.md#replay-the-twelve-ordinary-agora-cells-p104-028)
uses the following SHA-256 inputs and returns exit code 1.

- `preflight.json` — `0c9fb63bafad51937544b94cb51315b35556086f51ecc767f63b4327d8d5a115`
- `matrix-readback.json` — `9e8aa864810aa6a7ace2a755e672707ceb872002ade513a0e1406bf7129fa007`

**2026-12-10 [joined receive budget](#p104-joined-current-receive-cost).**
The release Linux participant-grantee path met all four local latency
limits after C2 succession and staging with the mnemonic absent at
read time. The 12-cell native timing and I/O results below retain
their own scope.

**2026-12-10 ordinary Agora matrix.** Node `d68f970ec` and Orbidocs
`d2086693` passed all 12 Participant and Nym cells in isolated profiles.
The ordinary native release binaries used Rust 1.88, with incremental
compilation disabled, on macOS arm64 with FileVault-backed working data.
A pinned Linux Agora with Rust 1.94.1 served the ordinary writer and
grantee. The admitted profiles had no stored mnemonic. The independent
readback checked 108 exact reads: 12 before measurement, 48 timed and
48 I/O-instrumented. The maxima were 44.893 ms cold against 125 ms and
23.244 ms warm against 25 ms. Each independent I/O sample incurred two
output syncs, zero non-output syncs, zero SQLite commits and zero
`xSync` calls. All 24 wrong-passphrase and wrong-grant controls refused
without output. All 48 authenticated guest-clock brackets passed.

An initial setup lacked the distribution descriptor. Replay on the same
profile with the explicit resource root confirmed the inspector fix.
Two later setups stopped before timing with an unknown writer outcome,
an exact retained preparation and zero recordings at Agora. Fresh
profiles completed those cells, each with one stored recording.
The cause of the two unknown outcomes remains open for P104-006.
This closes the isolated custody and cost gate. Joined P104-004/006
qualification and operational Matrix NTS remain open.

The private manifest
`fed-crypto/p104-028-current-pins-d68f970ec.Ysl1C2Ek/retained-matrix/manifest.sha256`
has SHA-256 `d863b0c22fde718cb77dca7a05f0bc1b5ae525476e154fa77ef15a77b9bda959`.
Its 12 members and the 12 individual cell manifests passed readback.

**2026-12-10 [volume migration retakes](#p104-n100-j100-orb-retake).**
The current release run stored exactly one recording and verified nine
byte-identical reads. Four I/O samples met the output-only sync budget
on independent readback. A paired retake reproduced warm overruns and
captured passport-start, file sync and other local costs. Its own I/O
process timed out before producing samples. The attached-observer retake
verified all four independent I/O samples. The earlier comparable
ordinary matrix remains at eight passing cells out of eleven.

**2026-12-10 [transport stage diagnostic](#p104-n100-j100-transport-work).**
Twenty-one exact readbacks and four independent I/O samples passed.
Four of six warm controls exceeded 25 ms. The four measured transport
stages together took 3.063–4.264 ms in warm probes. The remaining local
wall time was 33.834–50.503 ms. The comparable matrix and joined
qualification remain open.

**2026-12-10 [combined receiver timing](#p104-n100-j100-combined-timing).**
The same diagnostic reader passed all sixteen timing reads and four I/O
reads, with 21 exact reads in total. The six warm controls took
20.040–23.140 ms. The guest clock was behind the host and the signed-start
stage took less than 0.1 ms in the probes. The earlier misses and normal
matrix status are unchanged.

**2026-12-10 [fresh matrix preflight](#p104-fresh-matrix-preflight).**
The harness verified the shared build pins and staged a Participant
cell on ORB. Five synthetic harness checks passed. The full run still
requires the comparable native storage setup.

**2026-12-04 [paired N1/J100 publication timing](#p104-n1-j100-output-timing).** A 25.993 ms diagnostic warm read included 18.080 ms in two output syncs. All ordinary paired reads met the limits and the earlier matrix breaches remain unattributed.

**2026-12-04 [current ordinary writer matrix](#p104-agora-current-writer-matrix).** Eleven cells yielded 88 exact reads and 44 I/O samples. Eight met both latency limits; all seven warm misses occurred in Nym/J100 cells. N10/J10 stopped before timing with an unknown writer outcome and zero provider writes. Qualification remains open.

**2026-12-04 [paired P0/J100 attribution](#p104-p0-j100-paired-attribution).** A fresh ordinary writer and paired readers returned 20 exact reads. All samples passed, and the 25.724 ms overrun did not recur. The probe measured the signed-start stage and both output syncs separately. The prior miss and qualification remain open.

**2026-12-04 [P0/J100 retake](#p104-p0-j100-writer-retakes).** The fresh ordinary writer completed the functional path. Its third warm read took 25.724 ms against 25 ms. Four independent I/O samples passed. The new Messaging pin keeps this retake outside the earlier matrix.

**2026-12-04 [exact-reader checkpoint](#p104-agora-exact-reader-matrix).** Eleven measured cells passed both budgets with 88 exact reads and 44 I/O samples. P0/J100 stopped before timing after four unknown writer attempts. The incomplete fixture and earlier warm miss are retained.

**2026-12-04 [one enrollment read](#p104-agora-single-enrollment).** The current grantee uses one authenticated installation for grant selection and the provider session. Rust 1.88 passed 42 component tests. Both readers met all limits in a paired N100/J10 diagnostic. The full qualification remains open.

**2026-12-04 [paired clock brackets](#p104-agora-n100-clock-brackets).** All ten observations put the isolated guest about 80 ms ahead of the host. A 50.004 ms warm read spent 27.137 ms waiting for the signed passport start. A 28.491 ms ordinary read remains unattributed. Twenty exact reads and four I/O observations passed.

**2026-12-04 [N100/J10 passport-start timing](#p104-n100-j10-passport-start).** The overlay attributed 300.562 and 202.159 ms to signed passport-start waiting in two cold overruns. The ordinary reader also missed at 169.024 ms warm and 201.403 ms cold without stage attribution. Twenty exact reads and four I/O observations passed. The full qualification remains open.

**2026-12-04 [uniform matrix readback](#p104-uniform-agora-matrix-readback).** 11/12 combinations passed on the same Rust 1.88 builds. The readback checked 96 exact reads and 48 independent I/O observations. The earlier N100/J10 writer stopped before measurement. Full joined qualification and production admission remain open.

**2026-12-04 [seven uniform cells](#p104-uniform-agora-seven-cells).** N1/J1, N1/J10, P0/J100 and N10/J10 passed under the same pins as the first three. The private readback verifies 56 exact reads and 28 I/O samples. N1/J100, N10/J100 and the three N100 cases remain.

**2026-12-04 [uniform matrix](#p104-uniform-agora-matrix-progress).** P0/J1, P0/J10 and N10/J1 passed both budgets and exact readback on the same-source client and helper. The fixture now pins one ordinary daemon through bootstrap, write and grant installation. N10/J10 and P0/J100 ended during write preparation with unknown effects. Full matrix qualification remains open.

**2026-12-04 [local authorization and TLS costs](#p104-agora-auth-costs).** Four timing processes on one fresh N10/J1 fixture returned 16 exact reads and passed 11 of 12 warm samples. In the 25.102 ms miss, the local session and fetch cost 11.296 ms together and output publication cost 10.689 ms. Nested authorization rechecks took 1.540 ms. The four independent I/O reads and refusal controls passed. The larger stall did not recur. Budget and full qualification remain open.

**2026-12-04 [uniform N10/J1 latency refusal](#p104-uniform-n10-j1-limit).** Three fresh Rust 1.88 N10/J1 cells returned exact bytes and passed I/O and controls, but each failed its second warm latency sample (362.527, 118.604 and 107.125 ms). The first wrapper missed its explicit budget assertion; the next two refused correctly. An acceptance-only per-read probe found at least 86.763 ms of non-CPU local time in the third sample. D09 local I/O versus scheduling diagnosis is required before changing implementation or budget. The private 28- and two 30-member manifests passed readback.

**2026-12-04 [output-sync and receive-stage follow-up](#p104-n10-j1-stage-probes).** A buffered probe reproduced 209.391 ms local time with about 10 ms output sync and 21 ms process CPU. Stage probes showed one further small budget refusal and one pass, without reproducing the large stall. Six scoped manifests passed readback. Keep the 25 ms limit and P104-028 open; discriminate remaining local authorization reads from scheduling before full product qualification.

**2026-12-04 [uniform Nym retakes](#p104-uniform-nym-retakes).** N10/J100 and N100/J10 passed exact readback, all latency and I/O samples, refusal controls and clean shutdown with the current product daemon, same-source depth helper and optimized reader pinned to Rust 1.88. The full uniform twelve-cell campaign and prior latency misses remain open.

**2026-12-04 [fixture pin audit](#p104-native-fixture-pin-audit).** The fixture used its earlier daemon for bootstrap and owner-reference installation even when a repaired Rust 1.88 or 1.98 stage binary was staged. The Rust 1.88 diagnostic daemon passed installation with every recorded guard true, then an older depth helper refused the current profile before timing. None of these cells qualify the integrated path; rebuild the helper from the same source and repeat. The earlier fixture refusal cause remains unresolved.

**2026-12-04 [mixed-compiler blocked-cell diagnostics](#p104-current-nym-blocked-retakes).** N10/J100 and N100/J10 passed exact reads, timing and I/O samples, denial controls and shutdown with a Rust 1.98 stage and pinned Rust 1.88 reader. Twelve reader cells are measured; nine meet both budgets and three exceed latency limits. This does not close the Rust 1.88 integrated path.

**2026-12-04 [owner-reference signed-start boundary](#p104-owner-reference-signed-start).** Controlled native probes reproduced the pre-LIST signed-start refusal and verified the shared one-second wait on the stopped installer. The cause of the two original refusals remains unproven; fresh uninstrumented Nym retakes and the full cost matrix remain open.

**2026-12-04 [current-reader P0/J1 and P0/J10](#p104-current-p0-short-retakes).** Both returned exact bytes and met every I/O limit. One cold P0/J1 sample and the first warm P0/J10 sample exceeded their latency limits. This earlier checkpoint measured ten of twelve cells on the pinned reader. Seven met both budgets, three missed a latency limit, and two stopped before timing. The later blocked-cell retakes above completed the remaining measurements.

**2026-12-04 [current-reader P0/J100](#p104-current-p0-j100-retake).** The independently replayed Participant cell met both budgets with the same reader as the Nym probes.

**2026-12-04 [N10/J1 timing limit](#p104-n10-j1-warm-limit).** Two V2 warm samples exceeded 25 ms. Exact reads, both cold samples, independent I/O and both refusals passed.

**2026-12-04 [paired deep Nym timing](#p104-paired-deep-nym-read-projection).** N100/J100 and N10/J10 met the V2 latency and I/O limits on independently authenticated journal depths.

**2026-12-04 [paired N100/J1 timing](#p104-paired-nym-read-projection).** Six warm projected reads met 25 ms on the same reader, profile and provider. Exact readback, four I/O observations and two refusals passed. The wider matrix remains open.

**2026-12-04 [current nym read projection](#p104-current-nym-read-projection).** A new stage can avoid re-opening an unchanged Vault using a device-local projection protected by current operational custody.

**2026-12-04 [local read proof reuse](#p104-native-local-read-proof).** The paired local warm median fell from 30.622 to 27.663 ms. All six candidate warm reads exceeded 25 ms. The candidate passed four independent I/O samples and both refusal controls. A separate stage run reproduced two waits for the signed passport start. The full native matrix remains open.

**2026-12-04 [N100 native receive stages](#p104-native-n100-j1-stages).** A fresh provider run verified eight exact outputs. Each warm result exceeded 25 ms. Separate stage clocks identified the local costs of three provider exchanges, authenticated nym selection and durable output.

**2026-12-04 [N100 component costs](#p104-native-n100-j1-component-cost).** Isolated probes found about 0.09 ms difference in Vault decoding and a median of 0.305 ms for three exact sealed-byte comparisons.

**2026-12-04 [native N100/J1 exact readback](#p104-native-n100-j1-warm-budget).** The reader returned the exact bytes in all four latency and four independent I/O samples. The cold and I/O limits passed. All three warm reads exceeded 25 ms. Both refusal controls passed. The full native matrix remains open.

**2026-12-04 [native N1/J1 preflight retake](#p104-native-n1-j1-start-preflight).** The ordinary recording passed four latency and four independent I/O samples on the same optimized reader. The initial N100 preparation stopped at the stale-backup gate before any measured sample.

**2026-12-04 [P0/J100 preflight retake](#p104-p0-j100-passport-retake).** All four exact reads met the local timing limits. An I/O-only retake on the same fixture and executable passed four exact reads with no journal or SQLite syncs. The original observer timeout and both digests are retained. The complete native matrix remains open.

**2026-12-04 [local passport preflight](#p104-recording-passport-preflight).** The reader waits at most once for the signed start and rechecks authorization with a fresh clock sample. Twelve shared Lean/Rust traces and three focused daemon tests passed. The integrated matrix remains open.

**2026-12-04 [Participant depth retake](#p104-native-participant-j10-j100).** P0/J10 passed timing and I/O. P0/J100 exceeded one warm bound and yielded an incomplete I/O phase. A same-binary probe captured an authorizing not-yet-valid passport refusal. The complete native matrix remains open.

**2026-12-04 [Participant P0/J1 passed](#p104-native-participant-p0-j1).** A collector replay verified all four measurements, all four independent I/O samples and both same-build refusals. The complete matrix and the Nym warm passport refusal remain open.

**2026-12-04 [native passport predicate](#p104-native-n1-passport-predicate).** Four exact I/O samples and both refusal controls passed. The first warm timing was refused at the fetch-plan passport check. The authorizing time phase and full matrix remain open.

**2026-12-04 [exact N1 preparation](#p104-agora-native-first-disclosure).** Ordinary grant readback and the authenticated one-entry, one-record measurement preflight passed. The warm measurement remains open.

**2026-12-04 [current-grant lookup](#p104-028-native-current-grant-lookup).** Five focused tests passed on the pinned optimized build. Two new fixture preparations retained an unknown recording effect and supplied no grantee to time. The prior I/O result, warm limit and full matrix retain their separate status.

**2026-12-04 native N1 enrollment correction.** The [fresh readback](#p104-028-native-agora-n1-enrollment-barrier) passed four independent I/O observations with zero non-output syncs. One warm sample measured 25.517 ms against 25 ms. Both the warm budget and the full native matrix remain open.

**2026-12-03 native hosted N1.** The [ordinary native case](#p104-028-native-agora-n1-before-custody-fix) recovered the same 1,143 bytes for owner and grantee. Two measured warm reads exceeded budget, a fourth read refused authority, and all four independent LLDB samples identified four extra sync pairs.

**2026-12-03 native setup controls.** The [setup controls](#p104-028-native-agora-setup-controls) verified a fresh private host-to-guest challenge and pinned the native Messaging binary. Provider admission, ordinary native PUT and the native measurement matrix remain open.

**2026-12-03 integrated receive tools.** The [ordinary grantee instrumentation](#p104-028-integrated-receive-tooling) passed native transport, compile and observer tooling checks. The comparable native executable linked and the separate installed Linux N1 diagnostic passed four exact reads and two local controls. The native timing and I/O matrix remain open.

**Current-source Agora local budget (2026-12-02).** The [fresh optimized matrix](#p104-028-agora-current-source-budget) passed 12/12 cells, 48 timings and 48 independent I/O observations. It closes the local first-family cost comparison only; integrated provider and production gates remain open.

**Explicit no-persistence passphrase setup (2026-12-01, Node `fb79c61d9`).** The [local setup contract](059-participant-and-nym-key-role-derivation.md#staging-the-first-participant-agreement) protects both operational-root unlock paths with the supplied mnemonic in memory. An explicit false value keeps it out of persistent profile state and refuses an existing stored copy. The prior default still applies when the field is omitted. Rust 1.88 passed 43 affected tests and skipped one measurement. Fresh A and B finished the hosted loss diagnostic with protected roots and no seed records. See `fed-crypto/p104-offline-passphrase-setup/evidence/offline-passphrase-activation-diagnostic.json` (SHA-256 `e83c19973aff150b256c4272e0fce5c0036fe333df8880c0de8ff484329b2f37`).

**2026-11-30 M0.** The [verified Rust 1.88 optimized baseline](#p104-028-optimized-baseline) has 48 timings and 48 independent I/O observations. The recorded budget applies at the first consuming family's local boundary. Before enabling the first live family, specify the versioned, zeroizing online role record, archive disposition and `apply_identity` behavior. Migrate at unlock from a retained phrase or by one-time explicit operator input. Remove the mnemonic file after migration and exercise `LiveReceive` and `SelectForWrite`. Repeat the cold/warm matrix for the participant with 1/10/100 journal records and the nym with the same record counts at each of 1/10/100 vault entries. Use an optimized build (`--release` or `--config 'profile.dev.package."*".opt-level=3'`) in a separate target directory. Record the build profile and overrides, pin the compiler executable and check its identity in the measured artifact. Set the per-message latency budget from that optimized run. Count journal commits and file syncs in the same matrix. Use the [November 30 I/O counts](#p104-008-historical-review) as a baseline for commits and file syncs. Verify the latency and I/O budgets through the first live family. Bind any cache to unlock expiry and journal version, including concurrent revocation and clock rollback. Enable the family-specific caller only after these checks.

**Participant custody checkpoint (2026-12-01, Node `9f6be0834`).** The stopped P059 command stages indexed KEM seeds and separates this custody from the mnemonic and composite signing material. A profile with authenticated history retains only its exact inherited current body. A staged key on clean B admits historical recovery, while live receive and new write selection stay unavailable. The multi-process probe exercises all three signing refusals and a newer signed renewal without provider confirmation. Legacy journal counters lose their live basis on migration. Rust 1.88 passed three recovery tests, two journal tests, three derivation-vector tests and the device-local archive probe. Lean 4.19 checked migrated use and the exact inherited body. Independent successor confirmation and the family cost and unlock-lifetime gates remain open.

**Confirmed successor custody (2026-12-01, Node `be6e0783c`).** The stopped device command seals a body-specific authority window and the indexed R6 slots in the excluded local v2 record. The signer uses that record and the authenticated journal after reopening. The prior migration reader and local deny-by-default live caller policy are preserved. The first family's refresh, unlock-lifetime and per-message cost remain open.

**Delegated freshness checkpoint (2026-12-01, Node `d34cd9875`).** Local custody v3 retains the original admitted provider head. A live call refreshes outside the role locks. Final use is serialized with a durable fence under the protected journal's clock check. The first-family cost gate must measure the added custody read and lock.

**Publication continuity (2026-12-01, Node `62a2a8591`).** An acknowledgement advances the exact anchor without extending its lease. Renewal checks the local publication journal only when fresh provider evidence reports a changed head. Include that path in the first-family cost measurement.

**Live signer lease (2026-12-01, Node `9f116b4cc`).** `LiveReceive` and `SelectForWrite` admit and release results under the same finite unlock entry. An observed clock regression, monotonic expiry or eviction withholds the result. The signer also rechecks the owner public key and revocation. A live lease carries the public key and leaves ownership of the unlocked signing secret in the cache. Local R6 uses its independent unlock. Rust 1.88 passed 44 signer tests and three restart and recovery tests. Lean 4.19 checked the unlock transition. The acceptance archive manifest `fed-crypto/p104-live-agreement-lease/evidence/live-agreement-lease-manifest.json` has SHA-256 `d36b61398b05cf2f10e2e81f4135479e2076bf8ab189cd05c1e2b9b398ce02a5`.

**Participant Agora custody (2026-12-01, Node `4f4baa150`).** The stopped writer ceremony prepares an X-Wing slot for the effective participant binding. The versioned record carries only the packed KEM seed. Its sealed scope binds the local participant, provider, device delegation generation, CID and index. Whole-profile cut and restore omit the device-local area. Writer selection and capsule export read the separate catalog. A protected slot can survive an interrupted catalog stage and supplies possession only. Provider observation releases the local catalog lock for transport and compares the protected snapshot again under the lock before use or rotation. The preceding binary reproduces the failed concurrent catalog-change probe. The reviewed Rust 1.88 build passes 17 tests covering slot reopening, catalog changes, adapters and archive disposition. Lean 4.19 checks the staging and revalidation rules. The acceptance archive manifest `fed-crypto/p104-agora-recipient/evidence/agora-recipient-custody-manifest.json` has SHA-256 `5896604f29d964df91aba7c267402a88b727b45c8fe495252584945198aaad72`.

**Current Agora owner read (2026-12-01, Node `fc13222b0`).** The stopped profile owner uses `profile-recovery provider-device read-recording` with the ordinary passphrase. The protected isolated-profile admission is shared with the writer. The dedicated signer lease authenticates the retained operator. The local index, provider-confirmed catalog, effective binding and current scoped List/Get passport select the exact wrapped recording. The reader rechecks authority before KEM and before publishing the local file. The hosted diagnostic stored and reconciled a one-owner entry, stopped the profile, removed its stored mnemonic and restarted the provider. The command returned all 1,170 original bytes in mode 0600. A wrong passphrase, an extra request field and an absent isolation pin produced no output. The occupied output stayed byte-identical. Rust 1.88 passed 45 signer and 28 daemon tests. Lean 4.19 checked the local disclosure condition. The acceptance archive manifest `fed-crypto/p104-agora-current-read/evidence/current-owner-read-manifest.json` has SHA-256 `8688e6513c88efcb262f9a4f566023c7e5f6ab2d1c00d0efb5ca38ef91649528`.

**Current independent participant grantee (2026-12-01, Node `45a3f3feb`).** The stopped profile stages the authenticated encrypted pointer under the exact current device generation and private grant selector. The same import replay preserves the sealed bytes. Historical admission alone and a wrong grant revision produce no local file. After an independent Agora restart and removal of the local mnemonic, a grantee with its own read-only session opens the original 1140 bytes using the ordinary passphrase. The same staged grant fails after expiry while the device delegation is still valid. A native case checks the separate nym key, rejects a substituted index and withholds release after the Vault retires the entry. Rust 1.88 passed 30 daemon tests. Lean 4.19 checked displaced device, retired role and recalled grant refusals. The private acceptance archive retains `fed-crypto/p104-agora-current-grant/evidence/current-grantee-manifest.json`, SHA-256 `d5290e96695f515b4c1f5710d39a20e70fb91ebc2a08c0ebf2dae3448fc316f9`.

**Current independent nym grantee (2026-12-01, Node `45a3f3feb`).** The ordinary daemon minted two private nyms and exported one encrypted recovery bundle. The synthetic provisioning helper emitted only the selected binding and public descriptors. The normal writer wrapped one recording to the owner and selected nym. A distinct read-only device admitted the owner-signed encrypted pointer and listed the exact artifact. Selecting the other active nym refused without creating a current index. Exact staging replay preserved the device-sealed bytes. After an independent provider restart the intended nym opened the original 1140 bytes using the ordinary passphrase, with the mnemonic file moved out of the profile. After grant expiry the same attempt produced no output with the device delegation still valid. The private acceptance archive retains `fed-crypto/p104-agora-current-nym/evidence/current-nym-manifest.json`, SHA-256 `38166a2524acc950573aa462bf9d3b37b9a2a4d7a2bbaa5439cbb40f028ec8f2`. The fixture selects an already known artifact and role. At this 2026-12-01 checkpoint, optimized first-family latency and journal I/O remained open; the 2026-12-02 diagnostic subsequently met that local cost budget under its recorded pins. Fresh integrated qualification and production admission remain open. Node custody and first family owners

### P104-005 criteria and diagnostic history {#p104-005-tracker-history}

#### Mailbox on the shared build (2026-12-16) {#p104-mailbox-series}

Each of the twelve fresh [federations](#p104-recovery-series) used
a separate stock Synapse room. The reader verified 84 signed PDUs
against server keys observed before sending. Both direct and fragmented
reads after restart returned the original bytes, 26 and 12,288 per
room. Revocation and the restart control gave 24 refusals with zero
INAC admissions and zero peer cache entries. The separate diagnostic
series verified another 84 PDUs. All used fixture time. The
[stock room observation](#p104-stock-default-window) and operational
NTS remain separate gates.

#### Signed reply and replacement event (2026-12-16) {#p104-peer-route}

A [second read of the December 3 capture](#p104-installed-verified-peer-reply)
matched the signed reply to the replacement event. Both addresses,
the transfer and the generation-two recipient key agreed. The exact
inner payload matched A's replacement reference. The reader also checked
both signed epochs and the roster at the recorded publication time.

The export supplied the server key. The diagnostic reports one accepted
event and 35 bytes. The [December 15 pair](#p104-rollover-settlement)
separately covers the preflight key and exact restart reads. Neither
observation supplies operational NTS. The replay procedure and limits
are in `node:docs/evidence/federation-cryptography/2026-12-16-peer-route.md`.

#### P104-005 observations before the combined repeat (2026-12-16)

[Dated recovery](#p104-legacy-sender-recovery) matched 19 traces and the
[partial batch](#p104-legacy-prefix) stayed pending twice per deployment.
[Ordinary delivery](#p104-ordinary-settlement) matched ten signed PDUs to
four confirmed jobs across restarts. The
[N100/J100 repeat](#p104-provider-repeat) verified fourteen PDUs.

Both [rollover trials](#p104-rollover-settlement) settled on call two with
one event and an idle restart each.
[Matrix replay](#p104-joined-matrix-outcomes) separated 48 restart reads and
48 refusals. [I5](#p104-i5-retired-event) refused the same event after
retirement and two partial restores.

[I3](#p104-i3-two-switches) matched 14 consecutive selections across two
epoch changes. [Stock room](#p104-stock-default-window) passed the short
control and started the default window. [Nym deployments](#p104-joined-nyms)
verified 126 PDUs and both restart reads on the fixture clock.

[Six joined deployments](#p104-joined-io) verified 42 PDUs on the fixture
clock. [75d2/f](#p104-joined-catalog) verified fourteen PDUs and exact
restart reads. [Installed restore](#p104-installed-roster-restore) repeated
the [identity controls](#p104-default-roster-restore) with no new AD, INAC
or peer data.

[69d/f](#p104-joined-request) joined the
[68d/f receiver review](#p104-request-status) to
[66d/f](#p104-joined-owner-window) with the exact request. The
[64d/f pair](#p104-joined-recording-history),
[direct](#p104-joined-provider-export) and
[bundle](#p104-joined-bundle-candidate) tests supplement
[ordered replay](#p104-joined-event-order),
[signed rosters](#p104-joined-signer-roster) and
[issuer handoff](#p104-joined-warning). Operational S023 time and joined
runtime qualification remain open.

#### Interrupted legacy fragments on Synapse (2026-12-16) {#p104-legacy-prefix}

The [diagnostic and fresh run](node:docs/evidence/federation-cryptography/2026-12-16-matrix-prefix.md)
exercised the [first-response-loss trace](#p104-legacy-sender-recovery).
Both used Node `5b432d99c` with tools `fe7d610e7` on stock Synapse 1.162.0.
A reserved five v1 PUTs for 12,288 bytes. Synapse committed fragment zero
before A stopped without the response. After both daemons restarted on
v2, B held exactly that fragment. Two observations left the original
pending with no replacement send, INAC admission or peer cache entry.
An independent v2 job delivered exactly 26 bytes in each run.

Offline replay verified all four signed events and the predecessor
order in each room. Only the live reader saw the unsent fragments.
This covers an observed partial effect during the fixture clock window.
Operational NTS and independent proof of absence after invocation remain
open.

#### Dated sender recovery (2026-12-16) {#p104-legacy-sender-recovery}

Node `5b432d99c` replayed 19 shared traces through Lean and the
dated Rust sender. The adapter used a real SQLite journal, a controlled
clock and an in-memory Matrix sink. Each case reopened the journal
twice. For every PUT, the test compared its bytes and transaction ID
in order against the retained batch. The second reader had no carrier
history.

After write closure, an original admission with no reservation or a
committed stop before the first PUT could proceed to v2 preparation.
Without its original binding, the same local facts left it pending.
Once the carrier had been invoked, even a single fragment ruled out a
new send. A short observation and a complete observation whose commit
failed both left the effect unresolved. A complete committed observation
settled the batch, including after loss of the original acknowledgement.

The inputs live in `ad-host/lean/matrix-legacy-sender-traces.txt`. Lean
also rejected a control that credited a fragmented batch on a partial
receipt. The separate 18 abstract attempt cases include substitution
of prepared inputs that the sender never accepts separately. Matrix
supplies no independent proof of absence after invocation in this trial.
See the [installed Synapse run](#p104-mailbox-installed-before-first-put)
for the scope of the real carrier checks.

#### Ordinary Matrix settlement (2026-12-16) {#p104-ordinary-settlement}

The [diagnostic and fresh deployment](node:docs/evidence/federation-cryptography/2026-12-16-matrix-settlement.md)
used Node `37678dd42` with tools at `8ea2dae9c`. Each had one direct
event and four fragments. Offline replay verified both sets of signed
PDUs against the respective preflight keys. The exact sealed bytes
matched both sender confirmations per run. Every transaction ID and
content digest matched its frozen PUT.

After both daemons restarted, the two AD jobs still reported accepted
INAC observations. Each receiver read the original 26 and 12,288 bytes.
Recovery resumed zero jobs. The sender's confirmations, receiver reads
and room events stayed unchanged. This fixture-clock trial leaves
operational NTS open. The [stock room window](#p104-stock-default-window)
has a separate observation.

#### Matrix outcomes across twelve pairs (2026-12-15) {#p104-joined-matrix-outcomes}

At Node `5c0e3dd5f`, two [offline reads](node:docs/evidence/federation-cryptography/2026-12-15-replacement-outcomes.md#matrix-delivery)
agreed on all 24 deployments in the [replacement matrix](#p104-replacement-matrix).
Synapse verified 168 signed PDUs. The largest event content was 15,994
bytes against the joined route's 16,000-byte budget. The largest full
PDU was 16,644 bytes against the [S023 carrier limit](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-carrier-baseline).

Each receiver recovered both original artifacts after restart (26 and
12,288 bytes). Distinct revoked deliveries before and after restart gave
48 refusals overall, with zero INAC admissions and zero peer-cache entries
for those inputs. The harness measured the effects at runtime. Replay
matched the recorded digests and sizes to the inputs. These runs used the
fixture clock. The [stock retention window](#p104-stock-default-window)
and operational NTS remain separate.

#### One signed event across epoch retirement (2026-12-15) {#p104-i5-retired-event}

Node `7a6f63c0c` ran the [I5 receiver test](node:ad-host/src/matrix_mailbox_v2/inbound/tests/retired_epoch.rs)
in five child processes. Each ingress started with a fresh INAC test
bridge and an empty peer cache. The receiver handled the same direct
Matrix content at the original synthetic active time before the
independent KEM check in each reading process.

| Process | Observed outcome |
| --- | --- |
| Receive | One admission. Canonical INAC frame and stored artifact bytes matched the original. |
| Retire | At the receive deadline the software store removed the local wrapping record. The retained capsule was byte-identical to the earlier copy. |
| Restart | `Retired` with the original durable state. The independent KEM check needed no clock. |
| Restore capsule | `FenceUnavailable` with only the pre-admission capsule. |
| Restore both records | `FenceUnavailable` with exact copies of the capsule and wrapping record, without the device fence. |

All three refused reads left the bridge untouched and the peer content
directory empty. The repeat observed local wrapping-record absence at
`2026-12-15T18:07:48.313582Z`. The time is the observation on the test
host. The epoch deadline was synthetic. The 192 AD library tests and
28 Lean epoch cases passed. This [software custody check](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-epoch-custody-and-restore)
uses selected local records. The [installed profile restore](#p104-installed-roster-restore)
has its own evidence. Physical erasure across copies, host-off deadlines
and operational NTS remain open.

#### Two sender epoch changes on one journal (2026-12-15) {#p104-i3-two-switches}

At Node `cb08dfc20` both [Lean checks](node:ad-host/lean/README.md#i3-through-two-consecutive-epoch-changes)
and the [AD sender test](node:ad-host/src/matrix_mailbox_epoch/tests/issuer_traces/cutover.rs)
agreed on the [same 14 rows](node:ad-host/lean/mailbox-cutover-trace.txt).
The trace SHA-256 was
`2245a8957ede3789360ce1d70dd18288b828beec829c8bb38c3403ea1f75e213`.
Both signed successors stayed pending through the last second before
their conservative start. The nine allowed selections included equal-time
retries. Five eligible candidates met a clock regression, including one
on the same key and one repeated after reopening the journal. Each
refusal preserved the earlier committed time, generation and reference.

A premature successor at second 3899 failed the issuer check in a
disposable trace. Allowing a same-key clock rollback failed the floor
check in a second control. The [S023 test](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-live-issuer-evidence)
uses synthetic time, real signature verification and six database
reopens in one process. It covers selection before an external effect.
The carrier observation and operational NTS remain separate.

#### Sender settlement after retirement (2026-12-15) {#p104-rollover-settlement}

The [December 3 event replay](node:docs/evidence/federation-cryptography/2026-12-15-rollover.md)
at Node `949c4ae60` matched all three replacement references to the
sealed bytes. The homeserver timestamps fell 11.754 to 12.264 seconds
after the earliest retry. Each replay used the archived server keys.
After volume migration both ordinary archives matched five of six
files directly. Reversing three path prefixes in each redacted launcher
in memory reproduced both original hashes. The separate peer reply
capture matched all twenty files directly.

The [December 3 runs](#p104-installed-mailbox-retirement-rollover)
observed sender success on the second recovery call. The earlier harness
could stop as soon as the receiver returned the bytes. A retryable
delivery on A could therefore pass the same check.

At Node `6a5f7811b` the [two-daemon trial](node:tools/acceptance/fed-crypto/README.md#two-daemon-matrix-mailbox-diagnostic)
requires both A's `succeeded` and B's `accepted` with exact bytes.
It compares the delivery ID, expiry, idempotency key and transfer,
checks the confirmed second attempt against the Matrix event and
requires an idle recovery pass after both daemons restart again.

The first launcher had a 40-minute timeout. We stopped it before
replacement and corrected the launcher. The fixture sets the transition
six minutes beyond the upper clock bound. After the 3,600-second receive
grace, [A waits for its lower bound](node:ad-host/src/matrix_mailbox_v2/sender.rs)
to reach the old deadline before asking B for a signed refusal. With
two 300-second margins this takes 76 minutes from provisioning. The
harness adds ten seconds before restarting the daemons.

The [December 15 diagnostic](node:docs/evidence/federation-cryptography/2026-12-15-rollover.md#december-15-sender-settlement)
used Linux release binaries from `0ecd66c84`. The first recovery call
confirmed one replacement while A still reported `failed-retryable`.
The second settled the delivery with the same single Matrix event.
The signed PDU matched the preflight key. After another restart A
recovered zero deliveries and B read the same 35 bytes. The
[signed peer reply](#p104-installed-verified-peer-reply) has separate
evidence.

The [fresh deployment](node:docs/evidence/federation-cryptography/2026-12-15-rollover.md#fresh-repeat-and-joint-replay)
settled on call two as well. On December 16 the reader verified both
13,194-byte PDUs against independent preflight keys. Each run had one
event, an idle second restart and an exact 35-byte read on B. The
ten-file collection pins the two rooms and the common build.
Operational NTS remains open.

#### Stock room default window (2026-12-15 to 2026-12-17) {#p104-stock-default-window}

The [Node observer](node:docs/evidence/federation-cryptography/2026-12-15-stock-window.md)
at `cbad6898f` verified the seven source PDUs from 77if and sent five
positive bodies in a new private room. The 20-second control checked
point GET and paginated history before and after a Synapse restart and
at the end. Both signed exports matched outside unsigned fields. The
reader refused this control for the default window.

The separate [S023 observation](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-stock-default-window)
started with five matching reads by both paths and a verified initial
export. At 86,400.126 seconds the observer restarted Synapse with PostgreSQL
and its volume unchanged. On December 17 the final read started
172,800.101 seconds after the last PUT acknowledgement. Both paths
returned all five exact events at all three checkpoints. The two
signed exports verified against preflight keys. All five canonical
PDUs matched byte for byte.

The [report and replay](node:docs/evidence/federation-cryptography/2026-12-15-stock-window.md)
cover the default E + W in one private room. A deployed route still
needs its own retention commitment. Operational NTS remains open.

#### Installed receiver after profile restore (2026-12-15) {#p104-installed-roster-restore}

The [installed comparison](node:tools/acceptance/fed-crypto/README.md#same-build-comparison-for-p104-013)
ran twice in development (72d, 72d2) and with fresh profiles at Node
`baec3328c` (72f). All six restores used the same five executables built
from `049c71299` on macOS arm64 with Rust 1.88, dev, incremental off.
Each arm used a fresh signed test root.

The first diagnostic stopped before activation. Story-010 assumed the cut
included every inspected path. A separate copy held 258 of 261 paths.
The receiver check now requires exactly three device-local exclusions,
the admission directory, pin and signed roster. Other callers still
require an exact match. Both fresh cuts held 260 members.
Each passed system encryption verification, replay, activation and local
operator binding. The runner checked the digests of the manifest,
selected image, candidate marker and activation, plus the restored node ID.
Neither the payload nor the active runtime inherited the local admission.

After explicit reimport, each profile requested v2 on both sides of
an ordinary restart with the same node ID and Messaging ready.

- The isolated profile reached the later Linux clock prerequisite on macOS.
  In 72d2 and 72f it also started with the worker off and logged a new
  `matrix_mailbox_fixture_roster_verified` event.
- The synthetic `orbiplex-main` profile refused its own valid roster
  both times and refused the exact isolated pin and roster on a third
  start. All three stopped at the non-default federation requirement.
- Each of the five failed starts per pair preserved every row across six
  AD and INAC tables, including one restored admission. The peer artifact
  directory stayed empty. This measures durable state before and after
  startup. The [joined transport run](#p104-joined-request) used other pins.

The acceptance archive holds reports, executable hashes and readback
conditions under `fed-crypto/installed-restore-20261215/retained-restore`.
The SHA-256 of `manifest.sha256` is
`1211f1803fbfa545f3f1e6d51425a974bd93be66bf2fc76db8b144fbadec0ab3`.
Repeat both arms after P104-013. Operational NTS and joined runtime
qualification remain open.

#### Default root after identity restore (2026-12-15) {#p104-default-roster-restore}

Node `049c71299` ran two [S023 startup controls](node:tools/acceptance/fed-crypto/README.md#same-build-comparison-for-p104-013)
in one macOS daemon test binary built with Rust 1.88. Both enabled v2 and
requested isolated admission. Both reached the specific refusal requiring
a verified non-default root, before worker startup.

- A signed test root for `orbiplex-main` matched the local pin. AD verified
  the roster and selected the directed route within its validity window.
  The daemon still refused enrollment.
- A real stopped backup and Identity restore supplied the node key and
  contract for a separate startup profile. The test reintroduced the exact
  private pin and roster accepted for that node under an isolated root.
  The daemon refused them before and after an ordinary reopen.
  That reopen loaded the same node ID and preserved both files.

Both controls passed again when run by name. The broader mailbox and
profile recovery run passed 89 tests and skipped two harness cases.
This complements the [installed comparison](#p104-profile-comparison).
The controls cover startup with restored identity members. The separate
[installed restore](#p104-installed-roster-restore) observes durable AD,
INAC and peer state. Operational S023 time remains open.

#### Joined review of the exported request (2026-12-15) {#p104-joined-request}

The diagnostic 69d and fresh 69f carried B's actual private export from
Agora recovery to the isolated Matrix deployment. The receiver checked
the exact 697-byte request against its own enrolled epoch. After the
receiver admitted the independent issuer restriction and its feed was
removed, its revision was 2 while the correspondent still reported 1 for
the warning. Each side went from 1 to 2 on its own admission and retained
2 across reopening or refused restart. Neither hint granted authority.
The exchange proves no causal link to issuance and supplies no adoption
receipt.

In each run seven signed PDUs verified. After restart the 26-byte and
12,288-byte payloads matched exactly. Two receiver refusals added no INAC
admissions or peer writes. Two sender refusals added no events. Both
device cuts held. After provider restart A's DELETE returned 403 within
the old validity interval. B reviewed base 2 at head 6, repaired to 7 and
restored the first recording. Owner and replacement grantee recovered
the same 1,140 bytes. After disposal and restart the second recording
had zero seconds left. All eight replacement-reader samples across the
pair met their limits.

The [Node report](node:docs/evidence/federation-cryptography/2026-12-15-joined-request.md)
pins the manifests and the replay requiring `--require-issuer-request`.
The clock remains a fixture. Operational NTS, the P104-013 rerun and
production admission remain open.

#### Receiver review of the request (2026-12-15) {#p104-request-status}

Node `24614fc92` added the [stopped receiver check](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-incident-handoff).
In 68d and the fresh 68f a private fixture request selected one enrolled
epoch at revision 1 without a restriction. After separate admission of the
signed fact and removal of the feed file, revision 2 matched its signed
body digest and effective time. Reopening after restart returned the same
result. A warning, a foreign federation or one missing reference refused
the entire request at each step.

Each deployment verified seven signed PDUs and read back 26 and 12,288
bytes after restart. Two receiver refusals added no INAC admissions or
peer cache entries. Two sender refusals added no events. The
[Node report](node:docs/evidence/federation-cryptography/2026-12-15-receiver-request.md)
pins both collections. The synthetic request establishes local inspection
only. [69d/f](#p104-joined-request) repeated the [joined handoff](#p104-joined-warning)
with the actual export. The 66d/f archives passed the prior scope and
refused the added issuer-request requirement.
Operational NTS and P104-013 receipts remain open.

#### Earlier observations

**Evidence through 2026-12-14.** The [signer retake](#p104-joined-signer-roster)
verified both fixture rosters and B's three records in each deployment.
The [installed handoff](#p104-installed-mailbox-handoff)
tested [epoch discovery](#p104-mailbox-discovery) on two isolated deployments.
The [pin adoption](#p104-joined-pin-adoption) and [managed copy](#p104-joined-managed-disposition)
runs verified seven PDUs each and exact restart reads with the fixture
clock. The [optimized joined retake](#p104-joined-c2) verified seven PDUs
and repeated the [populated profile refusals](#p104-profile-comparison)
without roster admission. The receiver retained the original peer bytes.
See also [stolen node readback](#p104-mailbox-incident) and
[post-merge regressions](#p104-merge-review-1212).

The [optimized carrier retake](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-optimized-carrier-retake)
measured regular delivery and verified receiver refusal across restart.
The [installed retake](#p104-mailbox-installed-before-first-put) covered
the original-journal cutover and distinguished a local stop before PUT,
an unobserved invocation and an observed original effect.
The [paired replay](#p104-paired-replay) verified both seven-event sets.
The [installed observer controls](#p104-joined-clock-inputs) cover startup
and readback only.

#### Joined event order and trial inputs (2026-12-14) {#p104-joined-event-order}

The [checkout reader](node:tools/acceptance/fed-crypto/matrix_handoff_readback.py)
followed the signed predecessor chains in six isolated rooms. Each room
held the direct send, four fragments, the first refusal and the refusal
after restart. All 42 PDU sizes agreed with the Synapse replay. Both
original read lengths and all four input digests matched the fixture.
The largest complete fragment PDU measured 16,644 bytes.

The [replay report](node:docs/evidence/federation-cryptography/2026-12-14-joined-event-order.md)
records five discrepancies the earlier comparison missed on modified
copies. The linear room history belongs to this trial. At P104-013
recheck the same inputs and phase order against the new event set.
This offline check adds no deployments or operational clock evidence.

#### Joined mailbox signer verification (2026-12-14) {#p104-joined-signer-roster}

Both deployments repeated the [device cuts](#p104-joined-device-cuts)
with the [indexed catalog](#p104-recording-catalog-seeks). Each retained
the exact signed roster shared by the two nodes. The
[checkout reader](node:tools/acceptance/fed-crypto/matrix_roster_readback.py)
checked its issuer against the adopted pack and its digest against the
admission pins before and after restart. Each pair of node keys was fresh.

OpenSSL verified B's binding, epoch and revocation under its admitted
composite descriptor in each run. The signed advertisement and seven
verified PDUs per run covered four transfers. After restart both
originals reopened exactly (26 and 12,288 bytes). Ten altered copies
per deployment failed readback, including each signature component
in isolation. The earlier digest-only pair still supports its original
checks and fails mandatory roster verification.

On each provider A's DELETE returned HTTP 403 after restart. B repaired
the full line once. B and C2 recovered the same 1,140 bytes and the
replacement writer added one recording. The two local C2 series met
their limits. They do not repeat the full P104-028 matrix.

The [Node report](node:docs/evidence/federation-cryptography/2026-12-14-joined-signer-roster.md)
pins the two 110-member collections and the strict replay command. PDU
times fell within the roster intervals under the fixture clock.
Operational NTS and joined runtime qualification remain open.

#### Joined clock inputs (2026-12-13) {#p104-joined-clock-inputs}

The [joined launcher and readers](node:tools/acceptance/fed-crypto/README.md#joined-clock-inputs)
now distinguish the default fixture from an explicitly selected
installed observer. Previously the launcher refused the latter before
it could inspect the observation. In installed mode the parent records
hashes of the two publications bracketing the worker. Replay checks the declared
source in both deployments and rejects repeated sample hashes.
The [Linux time contract](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-bounded-linux-clock)
still requires independent source admission and clock evidence.

Network-isolated Linux controls used synthetic samples only. Without a
feed the parent refused startup. With a separate sample it reached the
unprivileged worker's deliberate missing-issuer refusal without writing
to the feed. A fixture directory prevented an installed start. A
non-executable scratch mount stopped the fixture's chronyc program.
The normal container layout passed both controls. The parent report
test used a substitute worker. No installed-clock carrier run took place.

The 95 acceptance tool tests and seven observer tests passed. Offline
replay still accepted the [earlier C2](#p104-joined-c2) and
[managed copy](#p104-joined-managed-disposition) pairs as fixtures.
Requiring installed time rejected the earlier pair. The next installed
run needs new deployments and separately retained observations.
Operational NTS and joined qualification remain open.

#### From a protected theft review to local issuer readback (2026-12-14) {#p104-joined-warning}

In 61d and 61f the operator took a single epoch reference from verified
Matrix discovery to the stopped P059 replacement fixture. Each deployment
used Node `5268f8b6b`, acceptance tools `dc512e6e5` and Orbidocs `d429ccd2`.
B reviewed head 6 with base 2 both without and with that route. Only the
advisory changed. B checked the same review digest before the owner
repair advanced the head to 7. The two private exports matched the
files read by the fixture operator byte for byte. The full review stayed
on the recovery side.

The correspondent read the exact warning before its own issuer feed.
Revision 1 had no restriction, even though the recipient had already
admitted the revocation. After independent admission at the correspondent,
revision 2 retained the signed digest and effective time through feed
removal and refused startup. Each deployment verified seven signed PDUs
and reopened both originals after restart. Two receiver refusals added
nothing to INAC or the peer cache. Two sender refusals added no events.

The [Node report](node:docs/evidence/federation-cryptography/2026-12-14-joined-warning.md)
pins the two 119-member collections and the required replay options.
This extends the [separate controls](#p104-mailbox-scoped-warning) to one
controlled file exchange per deployment. The issuer fixture signed its
input independently before the review. Issuance in response to a request,
remote delivery, [portable adoption receipts](#correspondent-adoption-receipt)
and node succession remain open. Both deployments used the fixture clock.

#### One warning and the local issuer history (2026-12-14) {#p104-mailbox-scoped-warning}

Node `5268f8b6b` implements [single-route export and local comparison](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-incident-handoff).
The two controls used different inputs.

- On macOS, the CLI projected both kinds of handoff from the retained
  [theft advisory](#p104-mailbox-incident) in reconstructed review envelopes
  for both theft classes. All four outputs matched the prior Matrix scope.
  Ten refusals returned no output. With 32 correspondents and 16 references
  per route, reversing the input order preserved the selected warning bytes.
  Empty and over-limit lists failed. All 34 mailbox tests passed before and
  after the change on Rust 1.88. The two-epoch test selected only the
  requested epoch, with a null restriction before admission and the signed
  digest and effective time after admission.
- Two installed Linux arm64 daemons used a synthetic theft review over
  their own issued epoch. The stopped correspondent checked a warning
  before and after refused startup. Both scoped readbacks matched revision
  2 of the full history and the signed restriction. An issuer request,
  a foreign federation and a changed epoch digest each failed with empty
  output on both reads. The sender refused two submissions and emitted
  zero new events after adoption. Each receiver refusal produced zero
  matching INAC admissions and zero peer-cache entries. The reopened
  receiver read the original 26 and 12,288 bytes exactly. Independent
  Synapse replay verified all seven PDU IDs, content hashes and signatures
  under the preflight keys. The signed chain covered four transfers.

The Linux run used Rust 1.94.1, the development profile with workspace
optimization and debug info disabled, and the fixture clock. A separate
Linux test compilation ended with SIGKILL under memory pressure. With one
Cargo job and 256 code generation units for the daemon tests, both incident
tests and the full 34-test mailbox group passed. The private acceptance
collection
`fed-crypto/mailbox-advisory-20261214/retained-warning/manifest.sha256`
has 26 entries and SHA-256
`69dc0fee187b60f9a016ee87ab12e54994aba8bbc09a0e24639ad249a4e3ab2a`.
The retained readers and Synapse replay reproduced their results byte for
byte. Neither control demonstrates delivery between operators or a
[correspondent receipt](#correspondent-adoption-receipt). Joined qualification,
operational NTS and P104-013 succession remain open.

#### Stolen node and correspondent adoption (2026-12-13) {#p104-mailbox-incident}

Node `52d7d277c` separates the [P059 theft advisory](059-participant-and-nym-key-role-derivation.md#provider-recovery-base-review)
from [S023 issuer adoption](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-incident-handoff).
Without an authorized signature the request remains pending. Provider
delegations can be cut while the node key can still sign messages and
publish epochs. Node succession remains with P104-013.

The targeted macOS run passed 86 daemon tests with two ignored helpers
and 99 AD tests. A staged update did not appear in the stopped report.
The verified future revocation did appear after admission, even after
the private handoff and mailbox signer had been removed. Substituting
the Matrix device refused readback. These tests exercise local projections
and the existing admission rules. They do not prove operator delivery.

**Installed diagnostic.** Both cells used the same Linux arm64 daemon
from Node `52d7d277c` with Rust 1.94.1. The first compilation stopped on
SIGKILL. The repeat used one job and daemon optimization level 1 in the
release profile. The first Matrix run stopped in the report reader after
the receiver controls. Harness `51168c810` checks the suite inside the
binding descriptor against the top-level revocation suite before waiting
for the epoch. Only the harness and its regression test changed. The fresh
run used new profiles and a new isolated Synapse 1.162.0 instance.

- The direct and fragmented deliveries admitted and recovered exactly
  26 and 12,288 bytes. Before the sender received the restriction, the
  running receiver rejected one event and the reopened receiver rejected
  another after removal of its update file. Both produced zero matching
  INAC admissions and zero peer-cache entries. The sender then admitted
  the signed restriction and refused two submissions with zero new
  Matrix events. The stopped report at revision 2 matched the exact
  binding, epoch, signed body and effective time both before and after the
  refused startup. Offline readback checked all seven event IDs, hashes
  and server signatures under the preflight verification keys.
- The independent Agora cell replayed that exact route and epoch as
  operator hints. Both theft classes prepared the same pending handoffs.
  Missing targets remained explicit. Plain loss with targets, a caller's
  assertion of adoption and a malformed epoch digest were refused. The
  protected-theft decision digest was unchanged with or without the hints.
  After the cut and restart the provider denied A's delete with HTTP 403
  before the previous delegation's expiry. B repaired head 6 from base 2
  at version 7 with the ordinary quota full, restored the recording and
  activated key index 2 only after readmission. B and the replacement grantee each recovered the same 1,140
  bytes through R6. Only the authorized new writer added a recording.

The private acceptance collection
`fed-crypto/f61-mailbox-incident-20261213/retained-issuer/manifest.sha256`
has 40 entries and SHA-256
`87f8efa7f367f9bac6bd1dfdd8915be71a37efde988bc93cd030f60a020c2953`.
Both offline verifiers reproduced the retained results byte for byte.
The cells do not establish a shared physical device, actual delivery of
operator warnings or portable receipts. The clock was synthetic.
Operational NTS, joined qualification and node succession remain open.

**2026-12-11 post-merge retake.** The three fresh installed cutover cells
passed signed PDU verification and exact readback after restart. Operational
NTS remains open. See the [common retake](#p104-post-merge-retake-1211).

**2026-12-11 [repeatable offline carrier readback](#p104-mailbox-offline-pdu-replay).**
The shared v10 verifier replayed 43 retained PDUs and one fresh stock
export and refused seven invalid inputs. Use it for the carrier readback
when repeating the installed campaign after P104-013.

**2026-12-11 [shared durable-journal traces](#p104-mailbox-durable-journal-traces).**
Lean and the production Rust store and adapter agreed on 16 durable
cases, including acknowledgement conflicts, old enrollment and
SQLite rollback. Rust checked exact retained bytes after reopen.

**2026-12-11 [installed stop and outcome controls](#p104-mailbox-installed-before-first-put).**
The ordinary release daemon resumed the proven before-PUT stop once
under v2 and recovered exact bytes after restart. An invoked but
unobserved PUT stayed pending, while a committed original settled by
observation. All three complete PDUs passed independent verification.

**2026-12-10 [optimized carrier retake](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-optimized-carrier-retake).**
The ordinary release daemon returned exact direct, fragmented and
pinned-room repair artifacts. All 40 complete v10 PDUs passed independent
readback. The adjacent 20,661/20,662-byte boundary and process CPU are
recorded in S023. Live receiver revocation and reopen each yielded zero
admissions and zero peer writes. The operational NTS gate remains open.

**2026-12-10 [observer source binding](#p104-mailbox-nts-mode-gate).** A synthetic Linux observer accepted the admitted address and withheld an NTS NAK and a mismatched authenticated measurement. Operational NTS remains open.

**2026-12-04 [offline verification](#p104-installed-verified-peer-reply).** OpenSSL 3.6.4 verified both components of B's signed reply, with three negative controls. The pinned Synapse image verified 11 signed PDUs. One matched B's `accepted` INAC delivery with exact 35-byte cache readback. The other ten came from the separate five-event carrier trial. All 27 input manifest entries matched. The installed diagnostic used synthetic chrony. Operational NTS with an independently qualified UTC error bound remains open.

**2026-12-04 [stock Matrix carrier readback](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-stock-carrier-readback).** One direct v2 event and four fragments retained their IDs and exact bodies across Synapse restart and through the 7,200-second observation. The independently supported deployed-route minimum and operational NTS remain open.

**2026-12-04 [legacy transition model](#p104-mailbox-legacy-transition-model).** Lean checked 30 cases for dated write and read boundaries, restart, observation-only retry and verified-no-effect eligibility under v2. Rust replay, device-local fence reopening and component checks at the regular AD write and receive paths passed on 2026-12-10. Daemon composition and profile archive checks passed. The installed dated cutoff diagnostic recovered both v1 envelopes, carried one v2 envelope and proved zero effects for late v1 operations. Durable outbound reconciliation, operational NTS and fresh runtime qualification remain open.

**2026-12-10 [outbound attempt recovery](#p104-mailbox-outbound-attempt-recovery).** Lean checked 18 attempt traces and the exact original-journal prerequisite. Installed trials continued an original unreserved admission once on v2, settled one committed legacy PUT after process loss and kept a separate reserved attempt pending across two checks without a replacement. Independent no-effect promotion for reserved work and operational qualification remain open.

**2026-12-04 archive verification.** The [pinned offline replay](#p104-installed-verified-peer-reply) reproduced the OpenSSL report byte for byte and verified the 20-member collection and separate replay receipt. Operational NTS with an independent UTC error bound remains open.

**2026-12-03 installed peer retirement reply.** The [independent OpenSSL readback](#p104-installed-verified-peer-reply) verified both of B's signature components, matched the exact query and checked three refusals. One confirmed successor, one signed Matrix PDU, actual INAC `accepted` and the exact 35-byte cache readback passed. The private manifest verified 20 members. Operational NTS, erasure, production mapping and fresh isolated qualification remain open.

**2026-12-03 NTS-mode observer gate.** Node `0ba0d55ad` now refuses symmetric-key chrony authentication at the root observer; [six tests and one synthetic Linux smoke](#p104-mailbox-nts-mode-gate) passed. There is still no admitted operational NTS source, chrony deployment or independently qualified UTC budget.

**2026-12-03 strict retirement retake.** The [separate two-daemon run](#p104-installed-mailbox-retirement-rollover) observed `accepted` in the actual INAC record, one generation-two replacement, one Matrix event and exact 35-byte peer-cache readback. Its six-member private manifest passed readback (SHA-256 `6a5552610611b0fb66ee54d384ebc275ce612857ca74d4475a272d69ea07e64e`). That diagnostic used synthetic chrony and its retained evidence omitted the reply bytes.

**2026-12-03 installed retirement replacement.** The [two-daemon diagnostic](#p104-installed-mailbox-retirement-rollover) retained one failed generation-one attempt, waited through the real receive window, then used the normal recovery route to publish one generation-two replacement for the same transfer. One Matrix event, one INAC admission and exact 35-byte peer readback passed. The first recovery returned retryable after the event; the next reconciled the exact attempt without duplication. [Installed late-receive diagnostic](#p104-installed-mailbox-late-receive), [installed deadline retake](#p104-installed-mailbox-deadline), [installed unknown-sender retake](#p104-installed-unknown-mailbox-sender), [retired-event component check](#p104-retired-mailbox-ingress) and [unknown-sender component check](#p104-unknown-mailbox-sender).

**Post-restart peer readiness (2026-12-02).** The [S023 focused retake](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-current-source-receiver-retake) captured a typed false-ready refusal from the persisted status snapshot, then checked the live supervisor and reached `accepted`/`connected` after the same mailbox/restart sequence. The same daemon binaries preserved direct and fragmented delivery, two pre-INAC receiver refusals with zero effects, and 7/7 verified signed PDUs. Private refusal and success manifests have SHA-256 `c86211a4675e55aa12ef3f01087361095b767554dbb999b665bb3393bec3262f` and `166494dbd6cc38c056d0bb183640cb469670f4703596da4c03f9dd77e4960d27`. This is a harness readiness repair, not operational qualification.

**Installed wire refusal retake (2026-12-02 UTC, Node `bd3df5e4c`).** The [S023 diagnostic](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-installed-wire-refusals) first exposed an immutable inner-sender mismatch left pending in the inbox. The corrected two-daemon stock-Synapse run retained exact direct and four-fragment readback. Unknown suite, inner sender mismatch and ciphertext authentication failure each caused one terminal refusal with zero new INAC admissions and zero peer-cache indexes. All eight complete signed PDUs passed exporter checks. The six-member private manifest `fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-wire-refusals-v1/manifest.sha256` passed 6/6 readback (SHA-256 `4d4ec87c7915393aad16675a7ebf314dc226c81f98bde950b539950c36b69a47`). Synthetic time, mixed dev optimization, the remaining route/deadline refusal cases, erasure, production mapping and fresh qualification remain open.

**Installed outer-address retake (2026-12-02 UTC).** The [S023 diagnostic](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-installed-wire-refusals) exercised both direct and fragment events with immutable outer-recipient mismatch on the rebuilt daemon. Both were terminal with zero additional INAC admissions and peer-cache indexes; the three earlier wire refusals and two exact positive deliveries still passed. Rust 1.88 passed 129/129 AD host tests, and all 10 complete signed PDUs passed exporter checks. The six-member private manifest `fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-route-refusals-v1/manifest.sha256` passed 6/6 readback (SHA-256 `d87cf51b0996ce506725d9a03919ef8989f1debb73fc1c203e5bd23e8dfacdda`). The run used synthetic chrony and a low-memory development build. Unknown sender routes, deadline disposition, operational time, erasure, production mapping and fresh qualification remain open.

**Current-source combined diagnostic (2026-12-02).** The [S023 full retake](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-current-source-receiver-retake) passed 17 carrier probes, exact 20,661/20,662-byte boundary, live and reopened receiver refusals, live sender refusals and startup denial, with eleven verified signed PDUs. Its five-member private manifest is `fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-all-controls-v1/manifest.sha256` (SHA-256 `6ad776db2e65d54953e9c400bb3b5fb665cd938059cd7b3c6b035d124669b673`). The diagnostic uses synthetic chrony and an unoptimized daemon; remaining refusal matrix, operational clock/erasure and fresh qualification remain open.

**Current-source live receiver retake (2026-12-02).** The [S023 retake](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-current-source-receiver-retake) passed direct and four-fragment delivery, exact peer readback, live and reopened receiver refusal with zero INAC and peer-cache effects, and verification of seven signed PDUs. The private five-member manifest is `fed-crypto/p104-mailbox-m4-two-daemon/evidence/current-source-live-receiver-v1/manifest.sha256` (SHA-256 `6a95aaad1a810690f741aaf4806941bcf64c41f8516a22397578b605d0dda35f`). The synthetic clock, unoptimized daemon, remaining refusal matrix, operational erasure and fresh qualification remain open.

**Installed issuer revision and carrier boundary (2026-12-02, Node `e9beb4c0d`, harness `8d96de806`).** [S023](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-live-issuer-evidence) records 17 probes on two installed daemons and stock Synapse 1.162.0. The direct 20,661-byte artifact reached the 61,440-byte content cap; the 20,662-byte artifact used three events. Both reached exact peer readback and authenticated sender settlement. The signed export checked 11 full PDUs up to 62,090 bytes. Live and reopened receiver refusals again caused zero INAC admissions and zero peer-cache writes; sender refusals and startup denial emitted no Matrix events. One homeserver and the synthetic clock input define the diagnostic scope.

**Envelope component (2026-12-01, Node `ad3b866b1`).** The [S023 reader and first-attempt sealer](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-wire-profile) agree with the independent byte vector and open fresh signed attempts through real software epoch custody. The reader refuses a foreign sender, mismatched fragment transfer, expired route, malformed canonical JSON and altered ciphertext. The sender refuses an insufficient work horizon or encoded size limit before signing. Homebrew rustc 1.98 passed 96 AD host tests and two existing wire-vector tests on macOS. Rust 1.94.1 passed three targeted codec tests on Linux. Lean checked 28 epoch and 25 retry traces. The acceptance workspace holds `fed-crypto/p104-mailbox-m4-wire/wire-component-manifest.json` (SHA-256 `f13c7f08875eab7bbdcda3f9d166a0b4d90f2904ed1864c9acbf529073ea0763`). That run operates at the complete-envelope interface.

**Carrier component (2026-12-01, Node `7e0ea6900`).** The closed direct and fragment shapes enter the same authenticated reader. The SQLite buffer preserves separate attempts of one transfer across database reopen, refuses a conflicting manifest or digest, and enforces size, quota and expiry before completion. Exact event retry has stable Matrix transaction IDs bound to the content. On macOS Homebrew rustc 1.98 passed 99 AD host and 39 Matrix client tests. Linux Rust 1.94.1 passed three carrier tests. Lean checked 28 epoch and 25 retry traces. The acceptance workspace holds `fed-crypto/p104-mailbox-m4-carrier/carrier-component-manifest.json` (SHA-256 `8a407936752dd895a0ca0caee51f2cfa3eadc833a9192f6d5b00f14c02e9f98d`).

**Receive component (2026-12-01, Node `e8b70d2ff`).** Both carrier forms pass a verified sender and a validated push with explicit authorization to the shared INAC bridge. Changed AEAD, missing authority, retired custody and signed response frames cause zero bridge calls and zero peer cache writes. An injected bridge refusal leaves the cache empty. The canonical INAC schema now matches the three passport modes already described in S023. Pinned macOS rustc 1.88 passed 104 AD host, 39 Matrix client, 18 INAC core and 208 Schema Gate tests plus two wire vectors. Linux passed 46 Matrix-related tests with two opt-in clock probes skipped. Lean checked 28 epoch and 25 retry traces. The acceptance workspace holds `fed-crypto/p104-mailbox-m4-inbound/inbound-component-manifest.json` (SHA-256 `0a19e709f561c289a7833bbcc7f75a0d1c6d6b8d39bd29ba6f0d8be28c0efa85`). That component uses an injected INAC bridge.

**Durable account reception (2026-12-01, Node `e52cecc84`).** The [mailbox inbox](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#durable-mailbox-reception) reuses the Matrix client workers and selects the mailbox event type for backfill. A local HTTP fixture observed a limited sync, history fetch and resumption from the persisted cursor after the client and database were reopened. Exact pending bytes, gap revisions and acknowledgements survive restart. Queue exhaustion holds the checkpoint until the same batch can commit. Pinned macOS rustc 1.88 passed 191 AD and Matrix tests, with one homeserver test skipped. Linux passed 15 Matrix v2 tests. The 10 shared Lean/Rust inbox traces agree, and Lean reran 28 epoch and 25 retry traces. The acceptance workspace holds `fed-crypto/p104-mailbox-m4-inbox/inbox-component-manifest.json` (SHA-256 `9a84695bd4e101cd6cf65fe473a9dc7aca382842e37ff004e659631fbf0298c0`).

**Admission effect fence (2026-12-01, Node `797fd362f`).** The [S023 custody record](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-retirement-and-bounded-retry) orders possible INAC calls and epoch retirement under the same device-local lease. Retirement between authentication and admission causes zero bridge calls. Loss of the reply stays possible after reopen and does not issue a second push. Terminal outcomes require correlation before changing the fact. Prior time-only records and a missing store cannot attest to absence. Full records still admit replay readback and terminal confirmation. Pinned macOS rustc 1.88 passed 144 tests. Linux passed 58 with two clock observer probes skipped. Six Lean/Rust local retirement traces agree, and Lean reran 25 retry, 28 epoch and 10 inbox traces. The acceptance workspace holds `fed-crypto/p104-mailbox-m4-effects/admission-effect-component-manifest.json` (SHA-256 `a74aed50dfe5d91b556c65b901caddc980fd5e9202d03e16ccebde8d50096999`).

**Isolated daemon receiver (2026-12-01, Node `5d47440f8`).** The [daemon receive composition](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#durable-mailbox-reception) requires the explicit isolated profile, private receive pin and admitted epoch custody. A loopback Matrix fixture with a deterministic clock and an injected INAC bridge observed wrong-device and wrong-route refusal, exact cache bytes, and resumption from the durable cursor. The consumer retained an uncertain admission across restart and did not call the bridge again. Temporary fragment-buffer capacity also preserves the pending row. macOS rustc 1.88 passed 6 daemon mailbox, 117 AD host and 39 Matrix client tests. Linux rustc 1.94.1 checked the daemon and passed 19 Matrix v2 tests. Lean checked 28 epoch, 10 inbox and 25 retry traces. The acceptance workspace holds `fed-crypto/p104-mailbox-m4-daemon/daemon-receive-component-manifest.json` (SHA-256 `66d4ad0c3c7544e0af9d4a5224149b0437b811119f5010c734e1e95caf6ec941`).

**Sender work and epoch floor (2026-12-01, Node `ec6fed16f`).** A timing-aware local test adapter exercises the normal AD submission and recovery route. An explicitly requested longer lifetime requires a durable ledger and opt-in for every resolved target. P055 readback and recovery retain the first accepted expiry, while each invocation has a separate bound. SQLite sender selection requires the exact retained epoch or a verified continuation. It preserves the clock observation when there is no eligible epoch and remembers an effective revocation of the retained epoch. Rust and Lean run ten shared write-floor traces. macOS rustc 1.88 passed 429 library tests with one Genesis producer opt-in. Linux rustc 1.94.1 passed 31 targeted tests with two clock process probes opt-in. Both builds checked the daemon. The acceptance workspace holds `fed-crypto/p104-mailbox-m4-send-work/sender-work-component-manifest.json` (SHA-256 `e80f58a57a70a4699b361881780aea396af83a057e2fe4956185d7f9b56c2be2`).

**Isolated prepared sender checkpoint (2026-12-01, Node `089807ee2`).** The [S023 outbound adapter](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-first-send) rejects insufficient effective work lifetime before durable AD acceptance. Through the configured daemon adapter and ordinary AD submit and recovery, a loopback Matrix HTTP fixture exercised single events and fragments, a lost PUT response, refusal to follow a repair to a foreign room, exact transaction ID and body replay after reopening sender and AD storage, and successful repair to the pinned room. The AD host component rejects a changed frame or a corrupted persisted PUT. On macOS with Rust 1.88.0, 7 daemon adapter tests and 369 library tests passed. On isolated Linux with Rust 1.94.1, 66 selected tests and daemon `cargo check` passed, with two clock process tests ignored. Lean checked 73 existing mailbox traces. The acceptance archive manifest is `fed-crypto/p104-mailbox-m4-outbound/daemon-outbound-component-manifest.json` (SHA-256 `6bde3f621836963645d6c19fd1c42a376847c6ed7fb9c01c8331cd24d8990f6d`).

**Isolated retirement control checkpoint (2026-12-01, Node `99f9ccf4d`).** The [S023 responder](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-retirement-and-bounded-retry) authorizes the established session's directed peer before looking up durable evidence. After reopening the actual recipient custody, a session-port fixture obtained a signed refusal only for an exact retired attempt with continuous coverage and no INAC call. Live, accepted and indeterminate attempts, foreign sessions, a replayed challenge, a forged successor and an exhausted query budget refused. The control added no INAC admissions. Rust 1.88.0 passed 376 tests on macOS, including eight isolated daemon mailbox tests. Rust 1.94.1 passed 65 Linux mailbox tests with two clock process cases ignored. Lean checked 25 existing retry traces. The acceptance archive manifest is `fed-crypto/p104-mailbox-m4-retirement-control/retirement-control-component-manifest.json` (SHA-256 `872fc5095a3b1601f78972aea3d3970b1309ec736f4cdae269cd6e0f08b1b24e`).

**Isolated replacement checkpoint (2026-12-01, Node `4deec78ba`).** The ordinary AD recovery path reopened an ambiguous Matrix write, requested exact retirement through a session-port fixture, and sent one replacement to the independently selected epoch under the original transfer. A second lost Matrix response and room repair reused the same replacement transaction ID and bytes. Separate SQLite readback covered session loss before commit, changed frame, denied local authority, the shorter remaining replacement lifetime and exact replay through reopening. The peer-runtime test refused response handoff and commit after worker removal. Rust 1.88.0 passed 379 macOS tests including nine daemon mailbox cases. Rust 1.94.1 passed 66 selected Linux tests and the daemon library check, with two clock process cases ignored. Lean checked 25 existing retry traces. The acceptance archive manifest is `fed-crypto/p104-mailbox-m4-replacement/replacement-component-manifest.json` (SHA-256 `7ad33830a236e2a5292ddd645fd2fb962314f84fcde1ddfcb84daae060206e9d`).

**Acknowledged transport settlement (2026-12-01, Node `e6d2c47da`).** The ordinary AD path records a complete Matrix batch, reopens with its original attempt and work horizon, and reads the exact authenticated INAC outcome without another PUT or an emission reservation. The loopback HTTP and established-session fixtures exercised a mismatched reply, a due observation after restart, and one replacement after a separately signed retirement refusal. A pending observation preserves a success already earned by an alternative target. Rust 1.88.0 passed 383 macOS tests including 11 daemon mailbox cases. Rust 1.94.1 passed 70 selected Linux tests and the daemon library check, with two clock process cases ignored. Lean checked 25 existing retry traces. The acceptance archive manifest is `fed-crypto/p104-mailbox-m4-settlement/settlement-component-manifest.json` (SHA-256 `8a481376edaf5398f71f5ecf7d52818b0aff92acbe8a9db5329c061f4e85d3b3`).

**Exact admission recovery (2026-12-01, Node `354d39400`).** Standard AD commits the exact mailbox receipt with the terminal admission after INAC authorization. The receiver reconciles a covered possible attempt without a second Push, preserves a different current cache entry, and repairs missing bytes from an accepted frame while its epoch remains usable. Established-session fixture readback settles the exact receipt after key retirement. Rust 1.88.0 passed 407 macOS tests including 11 daemon mailbox cases. Rust 1.94.1 passed 69 selected Linux tests and the daemon library check, with two clock process cases ignored. Lean checked eight shared recovery and 25 existing retry traces. The acceptance archive manifest is `fed-crypto/p104-mailbox-m4-reconciliation/reconciliation-component-manifest.json` (SHA-256 `54dacfbfafb8080cf493f046a9316ea03129a4ea6c609774ca6d52edee5ef6a1`). A separate stock Synapse smoke using two independent Matrix accounts matched a repeated PUT and exact recipient GET.

**Installed startup diagnostic (2026-12-01, Node `fcb6ccb17`).** The [S023 two-daemon startup case](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-two-daemon-startup) provisions and enrolls two installed Linux daemons against stock Synapse. Same-build checks exercised startup refusal without private roster adoption and before the send epoch. A separate missing-carrier control passed the authenticated middleware and Schema Gate checks via a configured `route/ref`. The fixture clock used synthetic chrony input. The first direct delivery reached the AD acceptor after INAC and produced a terminal rejection with zero matching peer cache entries due to a test contract mismatch. Node `8693b94a3` switched the fixture to the shared acceptor invocation contract and both local inputs passed on the installed daemon.

**Live issuer model (2026-12-01, Node `aaa8b5852`).** The [S023 issuer admission model](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-live-issuer-evidence) checks 22 ordered-effect traces in Lean 4.19. It models future admission, exact replay, retained revocation, same-generation conflict, a changed revision during send, and loss of the durable basis. A separate write floor still owns time rollback.

**Live sender facts (2026-12-01, Node `88c7a7147`).** The [S023 sender owner](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-live-issuer-evidence) records authenticated narrowing facts and conflicts in the existing route journal and checks the current cut before each PUT. Linux passed 69 Matrix tests with two process clock cases ignored. Five native daemon sender tests passed. One loopback carrier published the signed revocation after the first fragment and saw no further PUTs, including through restart after source removal and a static-pin downgrade attempt. Both installed prepublication controls ran and the live sender persisted the exact first epoch. The installed sender later refused two ordinary submissions with a new revocation, including after removing its source. The sender journal retained the revoked floor. The installed restart stopped before sender selection at a private receive directory on the Docker bind mount. The [S023 diagnostic](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-live-issuer-evidence) records the failure and the independent ownership probe.

**Live receiver facts (2026-12-01, Node `8bb19b114`).** The [S023 receiver owner](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-live-issuer-evidence) reuses the signed-fact verifier with a separate inbox-scoped journal. A revocation joins the live receive cut even when successor custody is unavailable. The daemon test observed a valid admission, a refusal during live adoption, successor retention after staging, and a second refusal after source removal and restart. Both refusals preceded INAC and peer writes. Rust 1.88 passed 13 native daemon and 128 AD host tests. Linux Rust 1.94.1 passed 69 selected Matrix tests with two clock process probes opt-in and checked the daemon and provisioner.

**Shared issuer traces (2026-12-01, Node `e9beb4c0d`).** The [S023 write-floor owner](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-live-issuer-evidence) checks the selected issuer revision transactionally. A stale cut preserves observed time and cannot select a key or emit a PUT. All 22 shared rows agree in Lean and Rust through signed statements and actual SQLite selection, including lost basis, reopened conflict, exact proof replay and the UTC boundary. Rust 1.88 passed 129 AD host tests and 13 daemon mailbox tests. Linux Rust 1.94.1 passed 70 selected Matrix tests with two clock process probes opt-in and checked the daemon.

**Installed live replay (2026-12-01, Node `8bb19b114`).** The [S023 replay](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-live-issuer-evidence) used native Linux profile storage. Two installed daemons completed direct and four-fragment delivery on stock Synapse 1.162.0. B refused both after live revocation and after source removal and restart, with zero INAC admissions and zero peer-cache writes per case. A refused two ordinary submissions and refused sender admission on restart, with zero new Matrix events. The stock exporter verified seven full signed PDUs. It used the observer fixture and one homeserver. A separate repeat on the new revision gate, the carrier boundary and the remaining qualification controls stay open.

**Two-daemon delivery diagnostic (2026-12-01, Node harness `8693b94a3`).** [S023 delivery evidence](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-two-daemon-delivery) records accepted direct and four-fragment deliveries on stock Synapse 1.162.0, exact peer cache bytes, authenticated sender settlement and five verified complete signed PDUs. The synthetic time fixture and diagnostic build limit this checkpoint. Node `8ec488d80` separately checked that the receiver refuses authenticated revocations before key access or INAC and retains its denial floor across reopening. Rust 1.88 passed 126 AD host unit tests. Linux Rust 1.94.1 passed 67 Matrix tests with two clock process cases ignored and checked the daemon binary. The [deployed receiver replay](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-two-daemon-delivery) at Node harness `dcd936071` repeated both accepted carriers and routed one additional sealed event to a receiver with an effective preloaded revocation. The receiver refused it with zero matching INAC admissions and peer cache entries. The stock exporter verified all six full PDUs. At that earlier checkpoint, live-state ingestion in the deployed federation, the remaining refusal matrix, carrier boundary, operational clock and fresh qualification remained open.

**Pinned-room repair (2026-12-03).** The [fresh two-daemon retake](#p104-installed-mailbox-room-repair) observed a 403 for an invited, non-joined sender and then one accepted 31-byte artifact after ordinary room repair. Six signed PDUs passed exporter checks; the `651baf41720e` private manifest passed readback. The synthetic-clock diagnostic does not close late receive, operational time, erasure, production mapping or fresh qualification.

**Installed fragment deadlines (2026-12-03).** The [fresh two-daemon retake](#p104-installed-mailbox-deadline) retained exact direct and four-fragment readback while both elapsed and beyond-retention fragment deadlines joined six earlier terminal refusals with zero additional INAC/cache effects. All 13 signed PDUs passed exporter checks. The synthetic-clock diagnostic resolves the installed deadline disposition only; late receive, operational time, erasure, production mapping and fresh qualification remain open. Where P104-018 selects time-dependent secret retirement, model the order of delivery and retirement before Rust implementation and compare the same traces. Wire P104-018 into both daemon-installed Matrix paths. Freeze authenticated header, KDF context and nonce handling with a cross-reader vector. Run the §3.2 local-recipient check after direct delivery and after chunk reassembly. Exercise two nodes through send → Matrix event/chunks → open → INAC → peer artifact readback. Cover sender/recipient mismatch, `sender-unauthenticated`, unknown suite, retired key, revocation during send, and retry after room repair. Cryptographic refusal causes zero INAC admissions or peer artifact writes. Measure complete encoded events and exercise the existing bounded chunk store, dated v1 read, pending delivery at cutover, retirement and operator recovery per §4. Expire v1 items where AD controls retention. S023, AD host and daemon signer integration owners

### P104-006 criteria and diagnostic history {#p104-006-tracker-history}

#### A recording writer without the revocation (2026-12-17) {#p104-uninformed-writer}

At Node `0a07c5126` the [shared corpus](node:identity/lean/binding-write-traces.txt)
grew from 21 to 25 cases. The Lean model, Rust selector and local
Agora writer agreed on all decisions. Seven entries opened to the
exact input. Preparation refused ten cases for unavailable authority
or bindings, five for conflict and three for revocation.
B without a basis refused in both histories, whether A performed
the [unpublished act](#p104-unpublished-revocation) or did nothing.
A correspondent retaining its own basis could still prepare a wrap.
The same signed restriction delivered to that correspondent blocked
preparation even after replay of both bindings. This trial covered
local selection and opening. It made no provider PUT.

#### Recording access after S027 activation (2026-12-17) {#p104-s027-device-recording}

In the [two-profile restore](#p104-s027-device-pair), both new devices
read the original 1,140 bytes into local R6 files after provider restart.
The old devices were refused during their original validity intervals.
The replacement Messaging worker stored a second recording and recovered
all 1,158 bytes.

One owner DELETE selector returned 404 before index installation and 503
after installation while B lacked a confirmed grant. The 503 alone is
ambiguous. A separate open reported the missing confirmation and a signed
observation confirmed the cut. The provider stored no tombstone until
the enrolled B repeated the selector after both historical reads. That
request returned 200 and created one tombstone.

#### Recording retries (2026-12-17) {#p104-recording-exact-retry}

In the [shared local tests](#p104-exact-retry), changing a recipient hint
and recomputing the digest at the same artifact version produced a PUT
conflict. The first acceptance time and single charge survived both
retries. Messaging returned the installed preparation to the competing
worker after reopen. The external effect is covered separately by the
[deployment series](#p104-recording-series).

#### Recording on the shared build (2026-12-16) {#p104-recording-series}

In all twelve fresh [deployments](#p104-recovery-series) B restored
the deleted recording before the review window closed. B and C2
recovered the same 1,140 bytes. After activation B stored and recovered
one new 1,158-byte recording. The [measurement table and replay](node:docs/evidence/federation-cryptography/2026-12-16-joined-matrix.md)
cover the participant, one, ten and one hundred nym entries, each at
three journal depths. All 48 local timings and all 48 separate I/O
observations met the limits. Maxima were 54.039498 ms cold and
22.111585 ms warm. Earlier native measurements retain their own scope.

The [middle version](#p104-middle-version) and the
[grant review after repair](#p104-grant-succession) ran separately.
Replaying the series checks the isolated profiles only. It adds no
evidence for a historical v1 wrap or production admission.

#### Later grants with a working replacement writer (2026-12-16) {#p104-grant-succession}

In [two complete-history runs](node:docs/evidence/federation-cryptography/2026-12-16-grants-after-repair.md)
B selected base 2 at head 6. The owner had removed the original
recipient, added another, then listed both. B required fresh approval
for both and activated the successor after repair and enrollment.
The new recording had one wrap and the owner recovered all 1,158
bytes. Both recipients' binding and grant intervals still covered
the new catalog acceptance. The original recipient's replacement
recovered the 1,140 earlier bytes. The [missing head](#p104-same-build-head-loss)
blocked the writer in a separate trial.

#### Recipient on version 2 only (2026-12-16) {#p104-middle-version}

In the [two accepted deployments](node:docs/evidence/federation-cryptography/2026-12-16-middle-version.md),
Messaging stored one owner wrap before the first grant. The owner
approved one additional recipient for version 2 and none for version 3.
After restart both retries reconciled without a fourth version. The
read grant issued after version 3 covered through version 2. The
recipient opened version 2 and the owner opened version 3. Both R6
files matched all 1,140 signed bytes. The [December 14 trial](#p104-006-rewrap-review)
had also included the recipient in version 1. The new deployments
check the grant ceiling. Version 3 lay outside the recipient's grant.

#### Address rotation during a pending job (2026-12-16) {#p104-recording-rotation}

In the [diagnostic and fresh trials](node:docs/evidence/federation-cryptography/2026-12-16-recording-rotation.md),
Agora accepted the first entry before Messaging deferred the job.
Repeating rotation returned generation two both times. The durable
preparation retained its exact bytes. After restart the worker
confirmed that job by GET without repeating the PUT. A second
message used the new address. The owner and grantee each recovered
45,122 original bytes. The owner recovered 1,135 bytes from the new
message. Each provider held two entries for the two jobs.

The [provider checks](#p104-joined-passports) covered all sixteen
wrap counts in each deployment. After restart, 136 recipient reads
per deployment matched the original payloads. Competing deletion and
extension produced both durable outcomes across the two trials.

#### P104-006 observations before the combined repeat (2026-12-16)

Both [N100/J100 repeats](#p104-provider-repeat) preserved R6 and added one
recording each. [All 78 catalog decisions](#p104-catalog-authority) matched
their exact deadlines. [Two providers](#p104-provider-scope) returned
distinct version-one bytes at the same address.

[Competing writes](#p104-recording-write-races) preserved the accepted wrap
or deletion across restart. [Retention](#p104-retention-races) matched all
12 Lean cases. [Public v1 pages](#p104-public-vault-pages) continued after
deletion and restart.

[Two partitions](#p104-recording-partitions) retained independent versions
at one address. [Two filesystems](#p104-copy-process-exit) preserved the
retained pair. [Managed copies](#p104-managed-retention-basis) released both
expired payloads once.

[I4](#p104-i4-outbound) matched 25 outbound worker decisions across store
reopens. [I1](#p104-i1-pending-read) matched 25 decisions through a provider
restart. The [default profile](#p104-default-recording-replay) withheld B's
entry across restart.

The provider separately refused [both old devices](#p104-vault-windows) and
[expired passports](#p104-passport-expiry). The
[combined replay](#p104-replacement-matrix) checked independence across all
24 deployments. [Service identities](#p104-joined-identities) were distinct
across 24 deployments.

[C2 nym reads](#p104-joined-nyms) passed across 18 deployments.
[C2 participant reads](#p104-joined-io) passed at J1, J10 and J100.
[75d2/f](#p104-joined-catalog) separated four initial PUTs from B’s
preparation.

[69d/f](#p104-joined-request) repeated owner and grantee R6 after repair.
[67d2/f](#p104-owner-pages) verified selective restore and separate version
rights after [66d/f](#p104-joined-owner-window) checked
[owner review](#p104-owner-window-review) across repair and expiry.
[Original PUT history](#p104-joined-recording-history),
[distinct devices](#p104-recording-owner-history),
[bundle transfer](#p104-joined-bundle-candidate) and
[approved rewrap](#p104-006-rewrap-review) have separate evidence.

[Three observed PUTs](#p104-catalog-observations) left
[older submissions](#p104-recording-catalog-start) unresolved. Keep
[warm waits](#p104-scheduled-passport-waits) separate.

#### Recoverable recordings under competing writes (2026-12-15) {#p104-recording-write-races}

Node `8d2b4c892` extended the [December 4 race](#p104-native-vault-write-serialization)
with two independently openable extensions of the
[same first version](#p104-006-recording-chain). The
[S008 fixture](../../schemas/golden/p104-agora-vault-recording.v2.json)
now includes `another-wrap`. Removing that candidate recovers the
three original alternatives. The new file has SHA-256
`721f34904563f16f565e7d50d64895fc8d69e9cbe10b45fc4d0b7bc365e02063`.

Each [case](node:agora-service/tests/private_recovery_host/recording_chain/races.rs)
started a separate provider. Concurrent identical PUTs of version one
returned the same acceptance and charged 6,350 bytes once. Each pair
below produced one acceptance and one conflict. With the original
passport after restart, GET preceded every retry.

| Competing operations | Diagnostic winner | Fresh winner |
|---|---|---|
| Two different wraps for version two | `another-wrap` | `wrap-only` |
| Extend before deleting the old head | `another-wrap` | `another-wrap` |
| Delete before extending the old head | Delete | Delete |
| Concurrent extension and deletion | Delete | `another-wrap` |

A successful extension charged 12,748 bytes in total. The reader
matched both stored entries byte for byte and opened the original
payload through the winning wrap. Exact retries of both live versions
returned their original receipts. A successful delete left one marker
and the 6,350-byte charge. Both GETs returned `NotFound`, both PUTs
conflicted and a repeated delete returned the original result.
Replay preserved all three counters in every case.

The [replay](node:tools/acceptance/fed-crypto/README.md#checking-a-recording-across-versions-p104-006)
uses a start barrier and separate connections. Either concurrent
order is valid. These are local provider and reader results. The
joined writer has a separate qualification. On macOS with Rust 1.88,
360 Agora and 226 Messaging tests passed. All 195 Python harness tests
passed and both derived Matrix fixtures reproduced byte for byte.

#### Competing Vault retention decisions (2026-12-15) {#p104-retention-races}

Node `b9b7c3e8b` compared [12 rows](node:identity/lean/vault-retention-races.txt)
between [Lean 4.19](node:identity/lean/VaultRetention.lean) and the
[provider store](node:agora-service/src/recovery_line/tests/retention_races.rs).
Each row started with one charged, hidden recording at revision 1.
The owner signed two distinct requests for each ordered pair of
restore, extension and finalization. The first acted one second before
expiry. In three further rows the sweep ran first at the deadline.

Two SQLite connections shared each database. While the first writer
held its transaction, the second could neither apply the competing
request nor sweep. After commit all 12 competitors returned conflict.
The store reopened and matched the expected marker, payload and charge
at 36 checkpoints. The original deadline preserved all three extensions.
At the extended deadline each sweep advanced revision 2 to terminal
revision 3 and released only the payload charge. The three extensions
then lost receipt replay, while the six latest restore and finalization
results still verified with their original decision time.

The [S008 check](../60-solutions/008-agora/008-agora.md#private-vault-retention)
uses a seeded marker, signed controls and a deterministic provider clock.
It covers local transactions and reopens. The [hosted copy trial](#p104-copy-process-exit)
covers separate provider processes. The fresh macOS Rust 1.88 run passed
all 358 Agora service tests. Lean rejected an altered first outcome.

#### Outbound recording decisions after reopen (2026-12-15) {#p104-i4-outbound}

Node `00d0234c5` ran the [same ten traces](node:messaging-core/lean/README.md#shared-outbound-i4-traces)
through Lean 4.19 and the [Messaging worker](node:messaging-service/src/recording_v2/tests/traces.rs).
All 25 decisions matched after reopening SQLite at each step. The
worker sent eight first disclosures and nine reconciliation requests
to a loopback host. Eight steps emitted nothing. A separate connection
checked the preparation and possible-effect flag before each reply.

An unavailable reply followed by a pre-PUT stop during reconciliation
kept the earlier effect possible. Lean rejected a control that instead
expected the withheld state. Historical and missing outbox rows barred
both newly selected and already selected work. Expiry released the retry
payload and preserved the original digest and any uncertain effect.

This [S027 comparison](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#vault-recording-retry)
starts after preparation. The [installed worker timeout](#p104-006-host-timeout)
and [provider readback](#p104-replacement-matrix) have separate evidence.

#### Old Vault passports across device replacement (2026-12-15) {#p104-vault-windows}

At Node `6bd01255a` the [process suite](node:agora-service/tests/private_recovery_host.rs)
checked generation 1 owner and grantee passports immediately after
the cut, after provider restart and after generation 3 installation.
Both passports were inside their signed windows. Each run recorded
18 owner and 12 grantee denials, including fresh issuance requests.
The source partition's entry count, tombstone count and charged bytes
did not change during the probes. The replacement owner and grantee
opened the original message at versions 3 and 2 respectively.

The [report](node:docs/evidence/federation-cryptography/2026-12-15-vault-passport-windows.md) records
the diagnostic and fresh observations. Both Linux runs used the
provider executable from the [replacement matrix](#p104-replacement-matrix)
in separate processes. The earlier deployments retain their measured
scope. Production admission and operational NTS remain open.

#### Federation identities across the matrix (2026-12-15) {#p104-joined-identities}

At Node `5332f3e84` the [identity comparison](node:docs/evidence/federation-cryptography/2026-12-15-replacement-outcomes.md#federation-identities)
checked all 276 pairs from the [same deployments](#p104-replacement-matrix).
All 24 federation IDs and all 24 Seed Directory node IDs were distinct.
The directory endorsers and mailbox roster issuers were 48 distinct
participants. None signed another deployment's root pack. One other
participant signed all 24 packs, each of which required four signatures.
The result covers service identities in the fixture. P104-013 must
revisit the signer comparison with the cut-over identity profile.

#### Cross-cell replay after grantee replacement (2026-12-15) {#p104-replacement-matrix}

The [matrix reader](node:tools/acceptance/fed-crypto/joined_matrix.py)
rechecked the [participant](#p104-joined-io) and [nym](#p104-joined-nyms)
collections together. The [index](node:docs/evidence/federation-cryptography/2026-12-15-replacement-matrix.json)
has SHA-256 `62b4ed51628c1a3c6de2dcb2e7307bac8c28c7318400e7affa56f6239be608f5`.
Each role retains its own source revisions and depth inspector.
All 24 deployments matched the common daemon, services, timing reader,
I/O probe, Matrix binary manifest and images.

All 276 pairwise comparisons passed the independence checks. The 18
nym histories had distinct digests. The 96 local timings and 96 Linux
I/O observations passed. The slowest first read took 42.517418 ms and
the slowest warm read took 22.064499 ms. Each read returned the original
1,140 bytes. Replay verified 168 Matrix PDUs under the fixture clock.
These counts cover the same retained deployments as the two reports.
Operational NTS remains open.

The [six recovery outcomes](node:docs/evidence/federation-cryptography/2026-12-15-replacement-outcomes.md)
separate R6, restored access, both cuts, full-quota repair, recording
restoration and participant activation. The initial P059 deadline
fell 60–61 seconds after the installation sample and 42–48 seconds
after B's SUBMIT admission. These guest observations bound the time
of the provider check. The writer used its own authority observation.
The updated reader refused 96 inconsistent deadline controls and
also accepted the earlier 50d/f pair. Device protection used fixture
inputs. The observations cannot establish platform protection.

P104-013 must [repeat the matrix](node:tools/acceptance/fed-crypto/README.md#replay-all-twelve-replacement-cells)
on new diagnostic and fresh deployments after identifier cut-over.
This comparison grants no live authority or production admission.

#### Public ciphertext pages in the legacy store (2026-12-15) {#p104-public-vault-pages}

The [S008 public route](../60-solutions/008-agora/008-agora.md#agora-vault)
previously stopped at ten matches. The
[HTTP test](node:agora-service/tests/private_recovery_host/public_vault.rs)
first reproduced that cutoff on Node `c97c11529`. On `1ebda2987`, the
ordinary service opened a pre-migration store with 12 live entries and
one deleted entry under the same address and timestamp. The first page
returned ten. After deleting the last returned entry and restarting the
service, the original cursor returned the two remaining entries. Repeating
each page with unchanged state returned identical results. Together the
two pages matched the original 12 ciphertext entries exactly once, with
no partition labels. A replacement PUT invalidated the old position in
the separate store test.

The [SQLite checks](node:agora-service/src/public_vault_page.rs) ran
the actual statements at 13, 4109 and 8205 rows, first adding 4096
tombstones and then 4096 live entries ahead of the same continuation.
At each depth the position, first page and continuation used 15, 87 and
170 SQLite VM steps respectively. All used index searches, without a
full scan or temporary sort. These counts exclude the one-time migration.

All 357 Agora service tests passed on macOS with Rust 1.88, including
the [private v2 separation trial](#p104-recording-partitions). The v1
fixtures exercise ciphertext retrieval only. Their development commitments
remain unrecoverable. A policy for public disclosure of private v2
recordings remains open.

#### Two owner partitions at one recording address (2026-12-15) {#p104-recording-partitions}

Node `d73cd87d2` extended the [wrap-only chain trial](#p104-006-recording-chain).
The [hosted test](node:agora-service/tests/private_recovery_host/recording_chain.rs)
supplied one opaque artifact address to two independent owner partitions
on one local Agora provider. It chose the address at the storage boundary.
The trial makes no claim about collisions in address derivation.

After the first PUT, the second passport saw `NotFound` for version one.
Its owner then stored a different recording there. The first owner added
a wrap-only second version. After process restart both original passports
read their exact bytes and acceptance digests over TLS before any retry.

| Owner partition | GET after restart | Local read |
|---|---|---|
| First | Versions 1 and 2 | Version 2 opened the original vector payload |
| Second | Its own version 1 and `NotFound` for 2 | Version 1 opened the independent message byte for byte |

With the same second GET and an empty private recipient index, the reader
returned `NoRecipient` before decapsulation. The public v1 lookup returned
no entries before or after restart. Each owner retried its latest PUT and
received the original acceptance. Version counts stayed at two and one,
with no tombstones and unchanged byte charges in both partitions.

The macOS Rust 1.88 offline run passed all 353 Agora service tests.
All six `private_recovery_host` cases passed again on the pinned revision
with new stores. This checks private v2 reads and separation from v1.
A paginated public v2 projection remains outside this result. The
[deployed owner and grantee reads](#p104-replacement-matrix) have their
own evidence.

#### Managed copy retry across process exit (2026-12-15) {#p104-copy-process-exit}

Node `1467fc901` and Orbidocs `d8de8b51` used the
[two-filesystem procedure](node:agora-service/README.md#managed-ciphertext-copies)
on macOS arm64 with Rust 1.88. The primary lived on external APFS.
The copies used a temporary directory on internal FileVault. A control
pointing both stores at the same filesystem failed the device check.

The [store regression](node:agora-service/src/recovery_line/tests/copy_publication.rs)
first observed SQLite contention during staged publication. An exact
retry in a child replaced the stage with a different inode and exited
after file sync, before publication, without unwinding. The parent
reacquired the directory lease and read one reserved charge. Expiry
made the copy pending. A late retry failed before publication. Disposal
removed the stage and left the 4,096-byte metadata charge unchanged
through another reopen and sweep.

The [hosted trial](node:agora-service/tests/private_recovery_host.rs)
ran separately. The owner could not read through damaged primary version
two while the copy marker was absent. After its return and provider
restart the owner read the exact source at version three. A different,
finalized recording returned `not-found` with no attachment. After
shutdown and a refused operator retry, the directory still contained
exactly the two retained ciphertexts, marker and lock. The charge
remained lower by exactly the finalized payload length.

Both checks passed again with fresh stores in the 357-test Agora run.
These are process and filesystem observations on one host. The enrolled
device remained mounted. Other replica types, mount identity changes,
physical erasure and production admission remain outside this result.

#### Managed copies matched to the owner's accepted history (2026-12-15) {#p104-managed-retention-basis}

The [retention replay](node:docs/evidence/federation-cryptography/2026-12-15-managed-retention.md)
checked all 24 [replacement deployments](#p104-replacement-matrix) at
Node `f51dbbc18`. Acceptance of version 3 started the 300-second
window for version 2. The protected last head of the old generation
(6) and the owner base (7) matched their pre-disposal digests across
two restarts. The cut history stops at 7. The copy observer verified
the later head (9) against its own acceptance row.

The provider kept the charge while the enrolled backend was unavailable.
After its return, the first restart released both expired payloads once
and the second preserved the remaining 17,710-byte charge. The restored
recording remained readable. All 48 controls with a shifted timer or a
different protected head failed the new comparison. The observations
cover the [S008 filesystem adapter](../60-solutions/008-agora/008-agora.md#private-provider-managed-copy-disposition).
Other deployment replicas and physical erasure remain open.

#### Nym reads after replacing C (2026-12-15) {#p104-joined-nyms}

The [nine diagnostic and fresh pairs](node:docs/evidence/federation-cryptography/2026-12-15-joined-nyms.md)
used Node `ea06ea805`, Orbidocs `899f6780` and 18 isolated roots.
Reader `bf4de5e57` verifies the pins and observations for 1, 10 and
100 active nyms at each of the three journal depths. C published the
selected nym's birth binding and 0, 9 or 99 signed future renewals.
The digest of the ordered records matched on C and C2 before and
after measurement. Only C had the live P059 basis.

After the cut, C2 recovered all 1,140 original bytes through R6.
The independent current grant reader used the authorized pointer and
the active vault entry. All 72 local timings met the 125/25 ms limits.
All 72 independent Linux I/O reads synchronized the output and parent
once each without a journal commit, SQLite write commit attempt or
xSync inside the window. The [participant pairs](#p104-joined-io)
complete the other three cells on separate pins.

In every deployment the restarted provider refused A's unexpired
DELETE, B repaired from base two and activated index two, and the
worker stored one new recording. Replay verified 108 composite
retention responses and 126 Matrix PDUs. Both payloads matched after
each restart. Operational NTS, production admission and the P104-013
rerun remain open. The Linux results leave earlier native measurements
unchanged.

#### Participant reads after replacing C (2026-12-15) {#p104-joined-io}

Three diagnostic and fresh pairs ran on Node `fc0d85233` and Orbidocs
`b99a0542` with six independent federation roots. The
[report and replay commands](node:docs/evidence/federation-cryptography/2026-12-15-joined-io.md)
pin all six collections. Reader `4a9f390ac` checks the inspector, timing
reader and separate Linux I/O executable. The earlier joined bootstrap
used a nym and did not establish the zero-nym dimension.

C imported an empty sealed vault. C2 recovered all 1,140 original bytes
after succession. With the mnemonic file outside the guest mounts, a
separate operator fixture supplied the phrase to stage and inspect 1,
10 or 100 signed participant records. The inspector checked generation
one, future renewals, no live basis and no online role slot before and
after measurement. This establishes read cost with that history supplied.

All 24 local timings met the 125/25 ms limits. All 24 independent I/O
reads synchronized the output and parent once each. No journal commit,
SQLite write commit attempt or xSync occurred inside a read. Each
instrumented process also synchronized two directories outside the
windows. These are guest observations. The nine joined nym cells and
the earlier native timing misses remain separate.

Every restarted provider refused A's DELETE (403). B repaired from
base two under the reserved quota and activated key index two. Replay
verified 42 Matrix PDUs and both payloads after each restart. The
fixture clock leaves operational NTS open. Production admission and the
P104-013 rerun remain open.

#### Recording catalog times across a device cut (2026-12-16) {#p104-catalog-authority}

[Reader f8997789e](node:docs/evidence/federation-cryptography/2026-12-16-recording-chronology.md)
matched A's SUBMIT to generation 1 and B's separate PREPARE and
SUBMIT to generation 3 across the [24 deployments](#p104-replacement-matrix)
and [two N100/J100 repeats](#p104-provider-repeat). Each deadline
matched the [S008 rule](../60-solutions/008-agora/008-agora.md#recording-writer-catalog).
Shortening each interval separately by one second produced 78 refusals.
Four A observations shared a second with acceptance of version 2.
The logs record the daemon's verified times on a shared guest clock.
They cannot independently establish the provider signature or explain
the [nine earlier jobs](#p104-recording-catalog-start).

#### First submissions in two joined deployments (2026-12-15) {#p104-joined-catalog}

The diagnostic 75d2 and fresh 75f used Node `4dfc8937f` and Orbidocs
`0cea7ea8` with independent roots and profiles. The
[report and replay command](node:docs/evidence/federation-cryptography/2026-12-15-joined-catalog.md)
pin both 123-file collections. The initial 75d observer stopped on
a catalog observation during B's PREPARE. The corrected observer
accepted preparation alone and rejected an inserted PUT. Both complete
deployments started from scratch.

In each deployment A and B committed one recording apiece with zero
deferrals. The four initial SUBMIT samples fell inside their verified
intervals. Reader `135151779` also checked B's separate preparation
between A's indexing and B's admission after restart. The two readers
agreed on both reports. The guest supplied a common clock. The nine
[earlier outcomes](#p104-recording-catalog-start) remain unresolved.

After restart the provider denied A's unexpired DELETE (403).
B reviewed base 2 at head 6, repaired to 7 and activated index 2.
B and C2 recovered all 1,140 original bytes and B read all 1,158 new
bytes. Eight replacement samples met the cold and warm limits. The
complete joined cost matrix remains open.

Each deployment also verified seven signed Matrix PDUs and recovered
the exact 26-byte and 12,288-byte payloads after restart. The two
receiver refusals in each added no INAC admissions or peer writes.
The two sender refusals added no events. Clock and device protection
used fixtures. Operational S023 time, P104-013 replay and P104-011
production admission remain open.

#### Recording catalog observations across recovery (2026-12-15) {#p104-catalog-observations}

Two isolated Linux arm64 deployments used the same release binaries.
The build used Rust 1.94.1 with 256 codegen units and incremental builds
off. The source at `c72bfce44` plus the retained patch matched the runtime
inputs at Node `e491e926e`. The latter supplied the readers. The daemon
SHA-256 was
`3e73390f21308bb0ccd4126372bbad419404b7262cc93a1b2bf7d14667c1f0f0`.
Orbidocs was `3084dc43`.

The [trace reader](node:tools/acceptance/fed-crypto/recording_trace.py)
checked the sample used for SUBMIT between the worker's preparation
and catalog confirmation. It excluded earlier PREPARE observations.
Each worker logged one call containing the provider's receipt of the
request, verification, PUT commit and reply. The worker then recorded
acceptance and local indexing. In each case the observer saw pending,
`outcome-unknown` and stored with zero deferrals. The stopped Messaging
receipt and scoped version one at the provider matched exactly.

| Deployment and writer | Initial local sample after verified start | PUTs | Exact local reads |
| --- | ---: | ---: | --- |
| Complete history, A | 937,981,926 ns | 1 | Owner B and replacement grantee C2, 1,140 bytes each |
| Complete history, B | 305,840,174 ns | 1 | B, 1,158 bytes |
| Missing head blob, A | 971,029,880 ns | 1 | B and C2, 1,140 bytes each |

In both deployments the restarted provider refused A's DELETE with
HTTP 403 while the old delegation was still within its time interval.
With complete history, B activated index two. Removing its local
admission withheld disclosure before and after unlocked restart.
Readmission returned the same preparation and left the count at one.
Only ordinary Messaging added the second recording.

In the other deployment the stopped fixture removed the blob for
head 6 and kept its acceptance and blobs 1–5. Repair used base 2 and
published version 7 with the exact revocation seen at version 5.
Two later grants stayed pending. B reported
`activation-candidate-missing` and `recording-writer-scope`, installed
no new writer and added no recording. The owner and grantee retained
R6 access after restoration.

All twelve substitutions of another job's catalog or provider events
failed replay. The guest clock was shared and no call had to wait.
These samples describe the daemon's decision after signature verification.
They cannot independently prove provider time or explain the
[earlier unresolved submissions](#p104-recording-catalog-start).
The previous [joined pair](#p104-joined-request) still passes its original
replay and fails the additional timing requirement. New joined runs
declare `catalog-observations` in both preflights and require
`--require-catalog-observations` on [replay](node:tools/acceptance/fed-crypto/joined_replay.py).
Joined qualification and operational NTS remain open.

The private technical collection
`fed-crypto/recording-observation-20261215/retained-observation/manifest.sha256`
has 50 members and SHA-256
`8666153d8940fe5433c45f861874d7400ad67d0e1126ea0cab3d3c64c94513c1`.

#### Signed catalog start and unresolved writes (2026-12-15) {#p104-recording-catalog-start}

Two read-only passes over the retained December 4 profiles agreed on
nine unresolved Messaging jobs, including their SQLite WAL state.
After the same sequence of accepted local sealer operations through
the published binding, the next matching event was a device read
30.83–31.71 seconds later in six profiles. In three it was a recording
read within 11 ms. These are elapsed times between filtered log events.
They do not identify a request or measure time spent in the provider.

The [N10/J10](#p104-n10-j10-first-submission) case and both
[P0/J100](#p104-p0-j100-writer-retakes) cases belong to the first group.
Their three original manifests verified. Each recorded four deferrals
and zero recording rows at both inventory checks. Neither the signed
observation time nor the first reply or provider ingress survives in
those traces. The [first submissions](#p104-006-first-submit) remain
unresolved. No new PUT follows from this readback.

Node `7688f7b9b` implements the [S008 catalog check](../60-solutions/008-agora/008-agora.md#recording-writer-catalog).
The signed observation must fall inside the delegation. Its use ends
at the earlier of delegation expiry and 60 seconds after observation.
The writer and passport reader share one wait of at most one second
inside the original timing rules. The writer releases the journal,
checks the same installed writer and publication again, samples UTC
and lets the caller reopen the catalog. No deadline moves.

With a signed head after a lost CAS reply, a controlled local clock
47 ms behind succeeded exactly at the start. Waking 1 ms early,
losing authority or encountering a busy journal each prevented use.
[Lean](node:identity/lean/VaultPassport.lean) checked the authorization
condition and 15 shared traces. Rust 1.88 passed 72 scoped daemon
tests with one child entry point ignored by the parent runner.
All 58 Python recording checks passed. This diagnostic leaves joined
qualification and the separate S023 operational clock gate open.
A fresh deployment must correlate the signed observation and local
decision with provider ingress, reply and both durable stores.

The private diagnostic collection
`fed-crypto/first-disclosure-20261215/retained-stages/manifest.sha256`
has three members and SHA-256
`d3d8b8f008cb55a7cdc1be47884929a7eb5e15c20d2cd6976f217777c1651e57`.

#### Operator approval for recording history (2026-12-14) {#p104-006-rewrap-review}

Node `1805f5571` connects the [S008 stopped participant ceremony](../60-solutions/008-agora/008-agora.md#operator-recording-rewrap)
to the existing rewrap and exact readback decisions in
`identity/lean/RecordingDisclosure.lean`. The operator approves an
accepted predecessor and a subset of the current thread roster. A
matching staged operation permits only reconciliation. The original
content block stays fixed. Grant issuance and pointer delivery remain
separate. An unindexed later head still prevents a fresh approval.

Before the lock change, one concurrent run missed the expected
generation refusal and another returned `Custody` on catalog confirmation.
The old assertion did not report the first error. A separate duplicate
descriptor test reproduced delayed unlock on ordinary file close.
It does not establish which process, if any, held a duplicate in those
runs. The writer now uses `custody-fence::OwnerLock` and the read path
releases its shared lock explicitly. Rust 1.88 passed 83 scoped tests
with two ignored in each of a serial and three parallel repeats. The
test now holds a duplicate through owner drop and requires immediate
reopening while preserving contention before drop.

**Stopped owner and independent grantee.** The first diagnostic stopped
in the harness. It named two different requests by recipient count.
After switching to the request digest, 62d2 completed the scenario.
Fresh deployment 62f used Node `1805f5571`, Orbidocs `50761a67` and
the same three Linux arm64 executables with new profiles.

Ordinary Messaging stored version 1. The participant owner approved
the current grantee for version 2 and an empty additional set for
version 3. Duplicate selection and reuse of the approval with a changed
selection both failed before a second row appeared. After Agora restarted,
both exact retries returned their accepted versions. The stopped store
still held three linked versions with two, two and one wraps respectively.
All three carried the same encrypted content block. This checks durable
results. It does not count HTTP requests.

The owner opened version 3. The independent grantee had an empty catalog
and could not open the recording without its pointer. After a separate
grant and exact pointer retry, the catalog showed a version 2 ceiling.
The grantee opened version 2. Both mode-0600 files matched all
1,140 original bytes under recovery-only custody. The private collection
`fed-crypto/operator-rewrap-20261214/retained-rewrap/manifest.sha256`
has 24 members and SHA-256
`ad8e8e96f3854676d54f8dfca909c155e3c8644d7f457cb0d31f0a2f3aac830f`.
This participant test leaves nym ownership and public lookup outside
its scope.

#### Recording checks before the bundle retake (2026-12-14) {#p104-pre-bundle-recordings}

[Indexed reads](#p104-recording-catalog-seeks) preserved the authorized
prefix and v1 separation. In each deployment,
[both worker traces](#p104-recording-restore-replay) matched the signed
restoration after the [downtime](#p104-recording-queue-expiry) and
[concurrent preparation](#p104-recording-staging) changes.
B and C2 recovered the original with
[exported provider pins](#p104-joined-provider-export), on the
[updated catalog](#p104-joined-signer-roster) and in the
[device cut retake](#p104-joined-device-cuts),
[joined epoch runs](#p104-joined-epoch-discovery) and
[three address cases](#p104-recovery-addresses).

**Earlier qualification references (2026-12-13).**
[After delegated expiry](#p104-joined-managed-disposition) both providers
refused restoration and retained exact R6 for the original. The
[joined Linux participant](#p104-joined-c2) met all four limits in both
[replayed collections](#p104-paired-replay). The
[native retake](#p104-native-receive-retake) met both budgets in 9/12 cells and
the [aligned guest series](#p104-native-guest-clock) in 12/12. The
[wait diagnostic](#p104-passport-wait-attribution) attributed a separate
first-read overrun. The [scheduled N1/J1 diagnostic](#p104-scheduled-passport-waits)
measured three warm waits above 25 ms. In the [shared federation run](#p104-joined-federation) the
separate [default selector](#p104-profile-comparison) withheld the first version
later stored by the admitted worker.
[Stopped-store checks](#p104-006-stopped-writer) matched five original versions
and eight local reads, including ordinary submission after B's readmission. The
[installed Messaging trial](#p104-006-installed-size-matrix) reproduced all 16
wrap counts, adjacent refusals and exact R6 after restart. The
[hosted chain check](#p104-006-recording-chain) accepted only the wrap change.
Neither [interrupted worker](#p104-006-interrupted-writer) repeated PUT after
restart. The [installed timeout pair](#p104-006-host-timeout) retained the
[first submission class](#p104-006-first-submit) in both cases. Only an exact
GET settled the job. The two earlier unsettled writes still lack ingress
evidence.

#### Private recording catalog seeks (2026-12-14) {#p104-recording-catalog-seeks}

On Node `00f25c22c` the
[provider tests](node:agora-service/src/recovery_line/vault_entries/catalog/tests.rs)
open the migrated store and page past version one. The owner sees
versions two and three. The grantee sees only two. Adding 4096 earlier
artifacts with grants and 4096 superseded grants at the selected address
left the measured statement costs unchanged on Rust 1.88 with bundled
SQLite. The newest grant lookup took 27 and 84 VM steps respectively.
The version range took 39 and 31. Exact metadata took 29 for both.
Seeking the selected address from just below it took 69 and 75.
The checks require indexed searches without a sort. Counts cover these
statements only. A general LIST can still examine intervening invisible
addresses. Writer times are diagnostic.

The [restart test](node:agora-service/tests/private_recovery_host/recording_chain.rs)
read both exact private versions after restart. Before and after restart
the v1 HTTP lookup for that id returned an empty list. All 349 Agora
service tests passed. This establishes
the separation of the two stores. Public disclosure of v2 recordings
requires a separate decision. Joined qualification remains open.

#### Recording staging budget and concurrent refusal (2026-12-14) {#p104-recording-staging}

Node `6d420b96d` tested S027 staging with 63 active preparations after
upgrading schema 19. Each held a two-byte UTF-8 sample. Adding 4096
terminal or other-origin jobs raised the old byte sum from 707 to 32451 SQLite VM
steps. The old plan scanned the jobs table. The indexed V2 query took
817 and 818 steps with the same data, below the 2000-step test limit.
Exactly 32 MiB including the request fit. One more byte was refused.
The cap covers active retry data in one origin, independent of physical
database size. Separate synthetic admission samples held the writer lock
for 3.63 and 2.33 ms through commit. They do not measure upload time.

A second store handle committed a preparation before the first worker
reported a size refusal. The old code closed that job. The corrected
transaction preserved the exact bytes for retry after restart. In the
reverse order a terminal refusal barred installation. Lean 4.19 checked
`preparedSurvivesSizeRefusal` and the eleven existing recording laws.
Rust 1.88 passed 37 core and 225 service tests, including twelve focused
checks. This local result leaves the external provider gates open.

#### Recording admission after downtime (2026-12-13) {#p104-recording-queue-expiry}

Two regressions reproduced before Node `531793838`. After restart, 64
elapsed jobs waiting for the owner key cost the first new recording its
slot. When earlier restore origins filled the maintenance batch, the
worker still selected a current job past its deadline.

[S027](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#vault-recording-retry)
now applies expiry inside admission and checks the deadline independently
at work selection. The restart tests covered 63 and 64 active slots, exact
outbound confirmation, an untouched historical origin and rollback at the
30-day boundary. An expired possible PUT retained its digest, first issue
and unknown outcome without keeping a retry payload. Lean 4.19 checked
the three expiry laws in `VaultRecording.lean`. Rust 1.88 passed 37 core
and 224 service tests including the eleven focused recording checks.

After upgrading schema 19, the SQLite probe held 63 elapsed slots fixed
and added 4096 terminal or other-origin rows. Expiry selection took
1636 and 1637 VM steps respectively against a limit below 2500. Insert
with the capacity check took 387 and 388 against a limit below 1000.
Both used `idx_recording_jobs_origin` without a scan or sort. A separate
synthetic admission held the writer lock through commit for 2.23 and
3.09 ms respectively. These samples exclude message projection setup
and provider I/O. They establish no end-to-end latency budget.

#### Recording restoration across the device cut (2026-12-14) {#p104-recording-restore-replay}

The [Node reader](node:tools/acceptance/fed-crypto/joined_replay.py)
at `a60fb76e4` rechecked both [retained deployments](#p104-joined-device-cuts).
In each deployment the two signed markers named the Vault key retired
in A's cut. Its digest matched A's enrollment. The original recording
stayed at version one through retention revisions one and two. The
provider committed and replied within each worker call. A indexed
the first recording before deletion. After the cut and repair, the
reader observed the signed restoration, B's installation and B's next
write in that order.

The [replay record](node:docs/evidence/federation-cryptography/2026-12-14-joined-device-cuts.md)
distinguishes microsecond logs on a shared guest clock from whole
seconds in the provider records. Equal seconds cannot order events.
Swapping A's writer and Vault fingerprints throughout enrollment and
cut observations failed against the unchanged signed markers in both
copies. The reader also refused missing worker stages, an unconfirmed reply
and reversed job timelines. The [interruption controls](#p104-006-first-submit)
remained separate. No new runtime or operational clock claim follows
from this replay.

#### Device cuts on both recovery lines (2026-12-14) {#p104-joined-device-cuts}

The diagnostic and fresh deployments repeated the [joined epoch
run](#p104-joined-epoch-discovery) with the updated Messaging worker.
In each deployment ten read-only observations matched both retired
delegates and their replacements to eight distinct public key IDs from
[four stopped enrollments](#p104-joined-pin-adoption). Each observation
read both slots and the accepted version chain in one transaction.

**Owner.** Generation two removed A's writer and Vault access keys.
Both slots remained empty across provider restart, A's refused DELETE
(HTTP 403) and repair. Ordinary quota was full at head six. B repaired
from protected version two to head seven without changing the prior
digest chain. Repeating the repair incurred no further charge. At head
seven the daemon refused activation before device installation and
accepted agreement key index two after B took generation three.
The observations cover the delegation term. The [passport
retake](#p104-agora-old-passport-current-1211) checks passport validity
separately.

**Grantee.** Both slots stayed empty from C's cut through repair from
head one to two. At generation three C2 obtained only list and get.
B obtained all four operations on its own line. Both recovered the
original 1,140 bytes via R6. B's ordinary worker stored one new
recording. Each C2 series met the first and warm read budgets.

**Mailbox.** Seven verified PDUs per deployment matched the signed
epoch advertisement. The direct and fragmented artifacts reopened
after restart with exactly 26 and 12,288 bytes. The two deployments
used distinct lines, device keys and signed federation packs. They
used a fixture clock. Operational NTS and joined qualification remain
open.

The [Node record](node:docs/evidence/federation-cryptography/2026-12-14-joined-device-cuts.md)
pins the build, replay and two 108-member collections under
`fed-crypto/m1-cut-20261214`. Reader `08d159976` adds
`--require-device-cuts`. The fresh manifest pins the diagnostic.
Its SHA-256 is
`ee8a9af18b8b96402f1dd62d1d552b4e6158cde781322ac4b16dd592f4e20c49`.

#### Joined epoch discovery and Matrix delivery (2026-12-13) {#p104-joined-epoch-discovery}

Both deployments repeated [provider enrollment](#p104-joined-pin-adoption)
and the [stopped handoff](#p104-installed-mailbox-handoff) under one
signed federation pack per deployment. The checkout reader verified
the recipient advertisement and recomputed both references from the
exact epoch and binding. The sender already held an independent pin.
Resolving the advertisement preserved the sender journal. After
revocation the recipient refused another export.

**Delivery.** Offline Synapse replay verified all seven PDUs per run.
The reader matched each event by PDU digest and reassembled four
fragments. Four distinct transfers carried the advertised recipient
key on the expected route. The two accepted artifacts reopened after
restart with the original 26 and 12,288 bytes. Both receiver refusals
left zero INAC admissions and zero peer cache entries. Two ordinary
sender refusals after adoption added zero events. The issuer history
matched the expected revision and effective time across refused restart.

**Recovery.** In each deployment A received HTTP 403 after cut and
restart. B repaired head six from base two at full ordinary quota and
activated index two. B and C2 recovered the original 1,140 bytes. B
stored one new recording. Both C2 series met the 125/25 ms limits.
These isolated results use a fixture clock. Operational NTS, remote
discovery of an unknown epoch and joined qualification remain open.

**Replay.** The [Node record](node:docs/evidence/federation-cryptography/2026-12-13-joined-epoch-discovery.md)
pins the build, commands and collections under
`fed-crypto/m4-joined-20261213`. With reader `8e0b56225` require
`--require-managed-copies`, `--require-pin-adoption` and
`--require-epoch-discovery`. The fresh manifest pins the diagnostic.
Its SHA-256 is
`2f3311830766273b7c50ddf9477ca17984e9029b47310916432596b9072cdeaa`.

#### Operator pin adoption across device replacement (2026-12-13) {#p104-joined-pin-adoption}

The diagnostic and fresh [joined deployments](#p104-joined-managed-disposition)
repeated [P059 enrollment](059-participant-and-nym-key-role-derivation.md#device-enrollment-and-explicit-publication)
on four stopped profiles each. Before any profile candidate existed the
operator fixture recorded the provider response key, endpoint and leaf.
Each profile refused both a conflicting copy and a conflicting fingerprint
without creating an enrollment. A then confirmed by fingerprint, C and C2
by designated copy and B by both. Repeating preparation after confirmation
preserved the source, timestamp, pin digest and both device keys. All 16
key digests were distinct. The fixture establishes agreement on exact
bytes. Independent provenance after theft remains an operator decision.

**Effects.** Both runs denied A's DELETE after cut and restart. Under full
ordinary quota B repaired head six from base two and activated index two.
B and C2 recovered the original 1,140 bytes. B stored one new recording.
The managed copies expired as scheduled. Both C2 series met the
125/25 ms limits.
Synapse replay verified seven PDUs per run. Both receivers reproduced
the original 26 and 12,288 bytes after restart. The clock was a fixture.
Operational NTS and joined qualification remain open.

**Replay.** The [Node record](node:docs/evidence/federation-cryptography/2026-12-13-joined-pin-adoption.md)
lists the build pins, timings and commands for both collections under
`fed-crypto/m1-joined-20261213`. The fresh run bound the diagnostic
manifest. Require both `--require-managed-copies` and
`--require-pin-adoption` with reader `955b14310`. The fresh manifest
SHA-256 is
`dbaef9989e6e30c140d876f37e33952d9ea6eb72d65cdb1b90953a5590933335`.

#### Recording addresses across recovery (2026-12-13) {#p104-recovery-addresses}

Three fresh isolated deployments checked the P059 addressing rule through
the S008 writer. B retained the base address after declared loss. A later
confirmed rotation required a fresh address distinct from both earlier
addresses. Protected theft also required a fresh address. Only the theft
case supplied synthetic protection observations.

The owner and replacement grantee recovered the original in every case.
The [Node report](node:docs/evidence/federation-cryptography/2026-12-13-recording-addresses.md)
links reader `9338b3cca` to the stock runtime `46a874c85`.
The [joined campaign](#p104-joined-c2) and physical custody assumptions
have separate evidence.

#### Joined managed copy disposition (2026-12-13) {#p104-joined-managed-disposition}

The [C2 scenario](#p104-joined-c2) ran twice with the
[S008 filesystem adapter](../60-solutions/008-agora/008-agora.md#private-provider-managed-copy-disposition).
The diagnostic and fresh deployments had distinct roots, providers,
backend markers, recordings and Matrix event sets. Within each run
the two families shared the pack, directory and daemon. The release
runtime came from Node `46a874c85`, the harness from `263cf504f` and
the contracts from Orbidocs `0c03c59f`. Linux arm64 used Rust 1.94.1,
optimization level 3, 256 codegen units and no incremental compilation.
Only the separate receive example enabled timing.

**Recovery and expiry.** The old device's unexpired passport received
HTTP 403 on DELETE after cut and restart. Under full ordinary quota B
repaired head six from base two. Replaying version seven consumed no
second reservation. Only index two activated. OpenSSL verified both
components of each signed hide and restore result. B and replacement
grantee C2 each recovered A's original 1,140 bytes. B also wrote one
distinct recording and hid it by delegation.

The provider's ordinary clock governed two 300-second windows. Line
version two aged from acceptance of version three. B's recording aged
from the delegated hide. The provider alone wrote its database. Each
diagnostic sample opened a read-only SQLite connection with
`query_only` and read one transaction snapshot. Four host observations
independently tracked hashes of names and bytes on the mounted backend,
including a separate check for an empty lock file.

| Backend charge (bytes) | Before expiry | Removal pending | Restart 1 | Restart 2 | Released once |
|---|---:|---:|---:|---:|---:|
| Diagnostic | 85,075 | 85,075 | 17,710 | 17,710 | 67,365 |
| Fresh | 85,088 | 85,088 | 17,710 | 17,710 | 67,378 |

With the backend marker unavailable, both primaries expired while
their copies remained present and charged. Restoring the marker and
restarting completed both removals. The second restart preserved
the same single payload and three 4,096-byte metadata charges. Neither
copy could re-enter inventory. Restore and open refused the expired
recording. Versions six, seven and nine remained protected. The
original recording retained both copies and B reproduced the source
under R6 after finalization.

**Family checks.** C2's first local read and three warm reads stayed
inside the 125/25 ms limits in each run. Fresh times were 40.137,
11.333, 12.089 and 12.692 ms. This one Linux participant does not
resolve the [native timing misses](#p104-native-receive-retake).
Offline Synapse replay verified all seven PDUs in each deployment.
The direct and fragmented artifacts reopened after restart with the
exact original 26 and 12,288 bytes. Both runs used the S023 clock
fixture and simulated platform protection.

**Replay.** Each collection has 86 members under
`fed-crypto/profile-disposition-20261213/<run>/retained-joined`.
Use the [checkout reader](node:tools/acceptance/fed-crypto/README.md#joined-recovery-and-carrier-replay)
with `--require-managed-copies`. The fresh preflight binds the
diagnostic manifest. The earlier C2 pair still passes its original
comparison and fails this stricter one. All pins below are SHA-256.

- Daemon
  `e9a47f26d7db94223b92cbb5188da92982f80f770d8c18ee27802c62ab4ef1cd`
- Replacement reader
  `19cf57efd4e94763109bbfaedb1e50279c856291ad2400ab27acb82dd5348049`
- Diagnostic `34d` preflight
  `ce942bcb5d56c5745e1dc6b5e92ed74aa56cb2c5e0d9315528b3cf700a941c9d`
- Diagnostic `34d` manifest
  `149e829b66035e3e3ad190414a990c3ef3d258c41f2619d2530ec35c6c4998a9`
- Fresh `35f` preflight
  `2dc3289e8441d53a91e96770382eac304fbe9c159c843709dc84041e293557e4`
- Fresh `35f` manifest
  `772b5287bfcdcfb02554b3e5f9d4dfd113ad19849c85b057ed5288b8ad24f44e`

The retained failure record excludes an observer that misclassified
the empty lock (`33d`) and a stale preflight reference (`34f`). A
serial build recovered from the four-job container memory limit.
The disposition result covers the enrolled filesystem. Other replicas,
physical erasure and power-loss durability are outside this observation.
Operational NTS, deployment protection, P104-013 replay and full
isolated qualification remain open.

#### Joined grantee after replacement (2026-12-13) {#p104-joined-c2}

The diagnostic and fresh retake each used one signed pack, one
endorsed directory and the same daemon bytes across Agora and Matrix.
Each run created fresh profiles, a new pack and a separate provider.
The release executables came from Node `ee5d30f4d` with Orbidocs
`291c0e79`. Linux arm64 Rust 1.94.1 used optimization level 3,
256 codegen units, one job and no incremental compilation.
The [comparison reader](node:tools/acceptance/fed-crypto/profile_comparison.py)
came from `701a3f5ca`. Only the separate receive example enabled
measurement. The daemon SHA-256 was
`086d53e91d5accbeca53078466ae976f1f0b91cd860ad8fca51aa405b5287599`.

**Recovery.** In both runs A's unexpired DELETE returned HTTP 403 after
the cut and provider restart. Six ordinary versions filled the line.
The next ordinary write had no effect. B repaired head six from base
two and replayed version seven without another charge. Only index two
activated. OpenSSL verified both composite retention replies covering
the same hidden and restored entry. B and replacement grantee C2 each
opened all 1,140 original bytes under R6. The former grantee device
was refused before expiry. The default selector and B without admission
withheld first disclosure before and after restart. Readmission let the
ordinary worker add exactly one new entry. B recovered all 1,158 new
bytes from it.

**Current grant.** C2 staged revision one twice. The fixture moved
the stored mnemonic outside the guest mounts and checked its absence
from the profile on both sides of the run. A new process then read
the first recording four times, with OS caches intact after historical
recovery. Every mode-0600 output matched the producer. The reader also
checked the original entry digest. Wrong passphrase and wrong grant
each left an empty directory.

| Local ms | First | Warm 1 | Warm 2 | Warm 3 |
|---|---:|---:|---:|---:|
| Limit | 125 | 25 | 25 | 25 |
| Diagnostic | 38.274 | 15.014 | 14.293 | 12.918 |
| Fresh | 38.686 | 14.114 | 14.490 | 13.821 |

Only raw socket intervals were subtracted. These results cover one
Linux participant after succession. They leave the three warm misses
in the [native matrix](#p104-native-receive-retake) unresolved. The
Linux reader did not measure independent I/O.

**Mailbox.** The two runs had disjoint sets of seven PDUs. Offline
Synapse replay verified the server signatures and content hashes.
Both populated profiles refused startup without roster admission.
After restart the direct and fragmented artifacts matched the original
26 and 12,288 bytes. Both receiver refusals left zero INAC admissions
and zero peer files. The two sender refusals produced no new events.

**Replay.** Each private collection holds 84 files under
`fed-crypto/<run>/retained-joined`. Verify `manifest.sha256`, run
`python3 -B verify.py` and follow the signature checks in `report.md`.
The [joined readback](node:tools/acceptance/fed-crypto/README.md#joined-p104-diagnostic-federation)
takes independent pins for the pack, daemon and replacement reader.

- `joined-c2-20261213` manifest
  `3e8c3ad843a84a231731913f9d3692468c4d55009b1b656b39cf68ccd2e129d4`
- `joined-c2-fresh-20261213` preflight, 31 hashes
  `f11205efa484ad39187e5f59356e3ec9fa07aeba8a2e783d706cc45b2d21939e`
- `joined-c2-fresh-20261213` manifest
  `7b45c2a563b72a766f5ee123d3d6e64385024b69eeb4369f59234e03620ac0e0`

Clock and device protection were fixtures. Operational NTS, deployment
protection, replica disposition, post-cutover replay and full isolated
qualification remain open.

#### Joint offline replay for P104-013 (2026-12-13) {#p104-paired-replay}

Node `8042d2ad8` added a [two-deployment reader](node:tools/acceptance/fed-crypto/README.md#joined-recovery-and-carrier-replay).
It replayed the [diagnostic and fresh C2 collections](#p104-joined-c2)
above using checkout code. The fresh manifest pins the diagnostic
manifest through its preflight. Both sets of 84 files matched. The
runs used the same build and distinct federation packs, provider keys,
homeserver keys, recording sources and Matrix event IDs.

**Signed inputs.** In each run OpenSSL 3.6.4 checked four signatures on
the federation pack and one on the directory endorsement. It also checked
both ML-DSA-87 and Ed448 on each of the provider's two retention replies.
The hidden and restored markers named A's original first version and
advanced its retention revision from one to two before the deadline.
Stock Synapse 1.162.0 rederived seven event IDs per run from the exported
PDUs and checked content hashes and server signatures offline.

**Runtime observations.** The reader matched the old device's HTTP 403
on DELETE after restart, the ordinary quota refusal, repair of head six
from base two and activation of key index two at version seven. It checked
the original 1,140-byte owner and grantee reads against the source digest,
the replacement timings and the single new recording. Matrix readback
matched the retained 26-byte and 12,288-byte artifacts after restart.
These checks compare saved results. They cannot reconstruct private
profiles, rerun INAC or establish operational time.

**Controls.** Substituting either component on either retention reply
was refused, as were cross-run root and directory signatures. A valid
export paired with its own keys failed against the other run's observed
event IDs. A different preflight key was refused independently. Normal
and optimized Python produced identical report bytes. The private
collection `fed-crypto/joined-replay-20261213/retained` has six entries
under manifest SHA-256
`9de09779a3f8a4c484ceb7c2623e448debaef36bffef4784dbdf8507687270f2`.

At P104-013 repeat the deployments with new identifiers and independently
admitted pins. Review the root signature and clock profiles before replay.
This comparison used a fixture clock and leaves qualification open.

#### Shared federation and fresh profiles (2026-12-13) {#p104-joined-federation}

The diagnostic and a fresh functional run each used one signed pack
and one endorsed Seed Directory for both families. The second run
created a new federation, directory, issuer, provider and profiles.
Its [comparison reader](node:tools/acceptance/fed-crypto/profile_comparison.py)
matched the raw pack digest and daemon pin. Both runs used Linux arm64
binaries from Node `93d65749e`, Orbidocs `c86aa797`, Rust 1.94.1 release,
256 codegen units, daemon optimization level 1 and incremental compilation
disabled. The fixture provisioner came from `4f0badf8b`. The fresh
harness and reader pin was `113157ee5`. The daemon SHA-256 was
`f3b45d7408f745c498a42a2c93deb495691ff53c453ad9a6b58b3a54453407a9`.

**Federation.** Five durable records (the directory, A, B, C and C2)
matched the same version-two pack before and after the Matrix exercise.
Both mailbox nodes retained that pack and the roster pin across restart.
OpenSSL verified the four pack signatures and the directory endorsement.
The owner and both mailbox nodes queried the directory. Both mailbox
nodes repeated the query after restart. Each received an empty offer
catalog. This establishes reachability only. The families used separate
node identities and shared an isolated network namespace. The pinned
TLS provider ran separately.

**Recovery and recording.** After the cut and provider restart,
A's unexpired delegated DELETE returned HTTP 403. Six ordinary
versions filled the allocation. An extra write returned HTTP 503
without an effect. B repaired from base two to version seven and
replayed the repair without another charge. OpenSSL verified both
signature components on each of the provider's two retention replies.
The hidden and restored revisions referred to the same original entry
of the v2 recording. B and replacement grantee C2 each recovered all
1,140 original bytes. Only the complete history with the fixture
protection decision admitted the tested successor (index two,
authority generation three).

The separate `orbiplex-main` control and B without the admission pin
refused PREPARE and withheld the same first submission before and after
unlocked restart. Readmission left the single stored recording unchanged.
The ordinary worker then added exactly one entry. The stopped-store
readback matched the preparation and all 1,158 new bytes.

**Mailbox.** Synapse 1.162.0 carried seven signed events per run.
Offline replay verified both disjoint sets. Both populated profiles
refused startup without roster admission. The receiver reopened the
original direct and fragmented artifacts (26 and 12,288 bytes) with
the same INAC decisions. Both revoked deliveries produced zero INAC
admissions and zero peer files. The sender retained the issuer decision
across a refused restart and produced no new events on either refusal.

**Readback.** The private acceptance archive retains the following
SHA-256 pins. Run `verify.py` in each collection after checking the
manifest. Its report gives the independent signature checks.

- Diagnostic, 75 files in
  `fed-crypto/joined-root-20261213/retained-joined/manifest.sha256`,
  `6051a004b53cb0db56db3c5a5a682bf41e3ba783b1403aab68235da416342215`.
- Fresh inputs, 21 hashes in the second collection's `preflight.json`,
  `f2567543e667fb2fe9423e6ab4471bb1f93a29777b0cba1884cbbcbb6ba0f818`.
- Fresh run, 77 files in
  `fed-crypto/joined-retake-20261213/retained-joined/manifest.sha256`,
  `4c3549a71417de738a502060a740c1f0c2d0518343ff722222bc67258d9ee8a7`.

The clock and protection evidence were fixtures. Operational S023 time,
deployment protection, replica disposition, joined cost samples and
post-cutover replay remain open. The functional comparison confers
no production admission or historical X25519 wrap compatibility.

#### Same-build profile comparison (2026-12-13) {#p104-profile-comparison}

Two separate isolated deployments ran the same Linux arm64 daemon
from Node `f93707205` with Orbidocs `8deaa0d1`. Rust 1.94.1 used the
release profile with 256 codegen units, daemon optimization level 1
and incremental compilation disabled. This comparison checks behavior.
The deployments had separate roots and used synthetic incident data.

**Agora.** The independent provider refused the unexpired A delegate's
DELETE after restart (HTTP 403). With six ordinary versions charged,
B repaired from base two to seven, restored the recording and activated
index two. B and replacement grantee C2 each recovered the original
1,140 bytes. After local authorization, B prepared a new signed
message for the ordinary Messaging worker.

The [default selector control](node:tools/acceptance/fed-crypto/recording_profile_control.py)
at `47f16a26c` ran after import of the same participant into a separate
`orbiplex-main` profile. The daemon had a signed test root and a
matching private pin. Both immediately after import and after unlocked
restart it refused the actual PREPARE with HTTP 403 and withheld the
prepared first disclosure with `policy-changed`. It also refused a
separate message addressed to its own node after local membership
authorization. The provider's recording rows remained unchanged.

Restored B returned the same refusals without its admission pin, before
and after restart. Restoring the pin returned the same preparation.
Ordinary Messaging then added exactly one entry. The stopped readback
matched the compared source and version digests and recovered the exact
1,158 new bytes. Each profile kept its original federation binding.

**Matrix.** Harness `674cf336c` ran two ordinary daemons with Synapse
1.162.0. Both populated profiles refused startup when isolated signer
roster admission was removed. After reopening with admission restored,
the receiver again refused the revoked route. Each refusal left zero
matching INAC admissions and zero peer files. The two original admissions
and both peer files (26 and 12,288 bytes) still matched exactly. The sender
retained the signed issuer decision across its refused restart.

The [comparison](node:tools/acceptance/fed-crypto/profile_comparison.py)
at `1955c5d0f` matched both installations to the daemon pin and the
accepted and refused events to the offline replay of all seven PDUs.
The private collection
`fed-crypto/m2-profile-20261213/retained-profiles/manifest.sha256`
has 49 members and SHA-256
`d319e3c95c8d9df431e4a6cfc002fa24237cd12dfa655ee09cd7cf39c7bc2d8e`.
The clock was a fixture.
Operational NTS, deployment protection, replica disposition, production
admission and qualification in one isolated federation remain open.

#### First-version receipts across owner recovery (2026-12-13) {#p104-006-stopped-writer}

Three separate Linux arm64 deployments used the same daemon, Messaging
worker and private Agora built from Node `51168c810`. The test pin is
`98e0f68df` with Orbidocs `a7e6ca8f`. Rust 1.94.1 used the release profile
with 256 codegen units, daemon optimization level 1 and incremental
compilation disabled. These runs measure functional outcomes only.

The [stopped readback](node:tools/acceptance/fed-crypto/recording_job_readback.py)
matches one Messaging job and its receipt to the provider, recovery
line, owner partition, opaque artifact and original version. It recomputes
the entry digest and content commitment. Each local read must name the
same artifact and return the exact signed input in a separate mode-0600
file. The grantee uses its own partition and the owner's source line.

| Fresh profiles | After cutting A and restarting the provider | Original R6 | New recordings by B |
|---|---|---|---|
| Complete history | A's unexpired DELETE returned HTTP 403. Only successor index two activated. | B and C2 each read 1,140 bytes | One, with 1,158 exact bytes on local readback |
| Missing head blob | A's DELETE returned HTTP 403. The repair retained the signed revocation from version five. Activation and writer installation stayed closed. | B and C2 each read 1,140 bytes | Zero |
| Complete history with B admission interrupted | A's DELETE returned HTTP 403. B lost its local recording pin after PREPARE. | B and C2 each read 1,140 bytes | One after readmission, with 1,158 exact bytes on local readback |

Each owner repaired from base two at head six to version seven and
restored the hidden recording. In the last run, PREPARE returned HTTP 403
and first-disclosure SUBMIT returned `withheld` with `policy-changed`
both before and after B restarted and unlocked. Restoring the pin
returned the identical preparation. The provider still had one entry.
Only the subsequent ordinary worker submission took the count to two.
All five original versions across the three deployments matched the
provider's PUT commits, accepted replies and local indexing. Eight
independent local files matched the corresponding signed sources.

The live [job observer](node:tools/acceptance/fed-crypto/recording_job_observer.py)
saw B move from absent through pending and `outcome-unknown` to stored
with zero deferrals. Messaging marks a possible effect before invoking
SUBMIT. The two earlier M0 setups had four deferrals each. Rechecking
their retained preparations verified both 5,426-byte entries, their
two wraps each and the content commitments. Neither archive records
the original ingress. The cause of those unsettled writes remains open.

The private collection
`fed-crypto/m2-writer-20261213/retained-writer/manifest.sha256`
has 63 members and SHA-256
`5e41566c4dd06d66df583645a6bad20dc17294e1b084a531c1f64572a7e1eb1f`.
It records both fixture preflight refusals before the fresh runs.
Incident protection observations were synthetic. Deployment protection,
replica disposition, production admission and joined qualification
remain open.

**Prior tracker references through 2026-12-11.**
[Agora transport and provider regressions](#p104-merge-review-1212). The
[paired current-source retake](#p104-agora-paired-current-1211) checked
unchanged original Vault entry after stale-writer refusal under missing head
and exact owner/grantee R6 in both cells. The
[stock release retake](#p104-optimized-stock-recovery) verified both writers
and the exact retry after readmission. The
[timed retake](#p104-joined-current-receive-cost) recovered identical bytes
and met all four local participant-grantee latency limits.
[Managed-copy expiry](#p104-agora-release-managed-copy-expiry) preserved
exact owner recovery across restart. The
[hosted writer conflict retake](#p104-hosted-competing-writer-bindings)
withheld preparation and provider writes in both orders through restart, then
recovered the original exact bytes through R6. The
[current-source joined readback](#p104-agora-joined-current-restart) refused
restored B without its pin before and after restart, kept the provider count
unchanged until readmission, and recovered the original exactly for B and
replacement grantee C2. The
[fresh old-A method matrix](#p104-agora-old-passport-current-1211) denied six
still-valid A passport operations after cut and restart while preserving
exact B/C2 R6. A
[signed current-source size retake](#p104-006-signed-current-size) reopened a
near-limit entry after provider restart. The
[adjacent signed size check](#p104-006-signed-exact-limit) accepted the exact
180,224-byte limit and refused the next source byte without a provider write.
A [same-pin two-wrap retake](#p104-006-two-wrap-exact-limit) accepted an
exact-limit signed entry for owner and grantee and opened it through R6 after
cut and restart. The [adjacent two-wrap check](#p104-006-two-wrap-adjacent)
refused a signed source one byte larger before any new provider effect.
Earlier spontaneous writer outcomes and full qualification remain open.

**2026-12-11 post-merge retake.** The fresh full-history and missing-head
cells verified provider restart refusal and byte-exact owner and grantee
R6. The missing-head cell made zero new Vault recordings. See the
[common retake](#p104-post-merge-retake-1211).

**2026-12-11 writer-state observation.** Two earlier M0 setup attempts
retained exact prepared entries but ended `outcome-unknown` after four
attempts, while the stopped provider had zero recording rows. The former
observer reported only a timeout; these facts do not establish where the
first disclosure stopped. Node `05e5c3ecc` adds a bounded, read-only
[Messaging job observer](node:tools/acceptance/fed-crypto/recording_job_observer.py)
that preserves state transitions and attempt counts without prepared bytes or
artifact identifiers. Its six focused tests passed. A fresh joined M2 run
must capture this observation together with matching daemon and provider
traces before claiming the earlier outcome is explained.

Node `c6528e0fd` emits bounded daemon debug stages for disclosure preparation,
provider PUT, exact readback and durable local indexing. Transport denial,
unknown outcome and invalid response have distinct classes. Twenty focused
Rust 1.88 tests passed. Node `8847269ea` adds provider ingress, verification,
transaction and response stages on a dedicated opt-in log target; 46 provider
tests, one filter test and the binary build passed. A stage before transport
does not prove a provider effect, while an absent commit stage does not prove
the absence of one. A fresh joined run with one job in flight, the independent
provider row and the Messaging receipt is required to discriminate a fresh
failure. A successful fresh run alone cannot explain the earlier timeout or
qualify the writer.

**2026-12-11 current-source writer trace.** On Node `8847269eaa`, the
ordinary Messaging acceptor and worker, Daemon and independent Agora ran from
one pinned optimized Linux arm64 build. One signed synthetic message reached
one committed provider PUT, one durable provider entry and a `stored` Messaging
receipt with the same exact-entry digest. The read-only job observer saw
`absent → pending → outcome-unknown → stored` with zero deferrals; its
`attempt_count` is a deferral counter, not a count of successful PUTs. The
selected 24-member private collection
`fed-crypto/p104-m2-writer-trace-current-20261211/retained-writer` passed
retained-only verification; its manifest SHA-256 is
`c88a367f429fe44842a25bc3b53119673c0ee71f7f5af86cb00449146d4df2e8`.
The first copied harness refused before provider effects due to a mismatched
daemon-command guard; the passing run used a fresh profile. A read-only
postcheck corrected the counter interpretation without repeating PUT. This
successful writer trace does not explain the earlier four-deferral timeout.
The [Node audit](node:docs/audits/P104-004-006-AGORA-RESTART-READBACK-2026-12-11.md)
records pins and scope. The joined M1/M2 fault matrix and production gates
remain open, so P104-006 stays in progress.

#### Signed current-source near-limit retake (2026-12-11) {#p104-006-signed-current-size}

On Node `a862f2c77`, ordinary Messaging accepted one signed 133,408-byte
source and stored a 180,037-byte V2 entry at the independent Agora,
187 bytes below the entry limit. A read-only continuation restarted
the provider and opened the same exact source through R6 in
`recovery-only` mode, without another PUT. An independent OpenSSL check verified the sender
signature, and SQLite readback found one new provider recording and no
retry for this job. The private 22-member manifest
`fed-crypto/p104-m2-signed-full.mdzs4i8f/retained-signed-full/manifest.sha256`
passed with SHA-256
`1acfffbf7cf4f5cc5b5c2720ba24deaeea45760c4b1a3a361197a01b2d707b5d`.
The [Node audit](node:docs/audits/P104-006-SIGNED-NEAR-LIMIT-2026-12-11.md)
records the exact scope. This one-owner-wrap size case does not cover
an independent grantee, next-byte refusal, production admission or the
full joined M2 matrix.

#### Signed recording size by recipient count (2026-12-13) {#p104-006-signed-size-matrix}

On Node `63c266a84` the [hosted recording test](node:agora-service/tests/private_recovery_host/recording_size.rs)
exercised every V2 recipient count from the owner alone through the owner
and fifteen grantees. Each recipient had a distinct verified agreement.
The owner signed the grant set for each shared thread. Messaging Core
verified each signed source, including the refused ones.

The table reports bytes. Source counts the whole canonical envelope with
an inline body of repeated ASCII letters. PREPARE counts the successful
response. SUBMIT counts the larger of first disclosure and reconciliation.
The local limit is 253,952 bytes. Each accepted source produced 180,224
entry bytes. At each width, increasing the body by one byte and signing
again returned `Capacity` before submission. A repeated preparation of
the fitting source returned the same wire value.

| Wraps | Source | PREPARE response | SUBMIT |
|---:|---:|---:|---:|
| 1 | 133,548 | 240,781 | 240,782 |
| 2 | 132,242 | 240,791 | 240,792 |
| 3 | 130,935 | 240,801 | 240,802 |
| 4 | 129,629 | 240,811 | 240,812 |
| 5 | 128,322 | 240,821 | 240,822 |
| 6 | 127,016 | 240,831 | 240,832 |
| 7 | 125,709 | 240,841 | 240,842 |
| 8 | 124,403 | 240,851 | 240,852 |
| 9 | 123,096 | 240,861 | 240,862 |
| 10 | 121,790 | 240,872 | 240,873 |
| 11 | 120,483 | 240,882 | 240,883 |
| 12 | 119,177 | 240,892 | 240,893 |
| 13 | 117,870 | 240,902 | 240,903 |
| 14 | 116,564 | 240,912 | 240,913 |
| 15 | 115,257 | 240,922 | 240,923 |
| 16 | 113,951 | 240,932 | 240,933 |

Both Schema Gate directions admitted the local request, response and
submission controls. The daemon write API sent the entries to a separate
Agora process over the private channel. The fixture reserved a spare slot
so the provider could reject an oversized attachment independently of
aggregate quota. After restart the provider retained sixteen entries and
zero tombstones. The rejected artifact was absent. All sixteen reads
matched the prepared bytes. All 136 recipient openings matched the exact
signed sources, using the test's retained private slots.

The Rust 1.88 three-test host suite and a clean-commit rerun of
`private_provider_retains_and_opens_near_maximum_recording_across_restart`
produced identical sizes. Separate tests exercised the Messaging and
daemon limits and the 64 KiB `body_limit_for` default on Agora's HTTP
`agora.vault.put` and `agora.vault.get` POST routes. Private V2
attachments use their own transport limit.
This fixture runs the daemon API in process. Installed worker evidence
started with [one](#p104-006-signed-exact-limit) and
[two](#p104-006-two-wrap-exact-limit) wraps. The following trial covers
the whole table.

#### Installed worker after host timeout (2026-12-13) {#p104-006-host-timeout}

The [first submission class](#p104-006-first-submit) alone cannot settle
a job. Node `46a874c85` and Orbidocs `29b7c84a` supplied the baseline.
One diagnostic pair and a fresh pair ran on the same three Linux arm64
release executables. Each isolated profile sent a distinct signed source
through Messaging. Each prepared version had two wraps and 180224 bytes.

We paused only A’s daemon. Its worker remained running until it persisted
`submit-unavailable`, one deferral, `effect_possible` and the preparation
in `outcome-unknown`. This was later than the [previous interruption](#p104-006-interrupted-writer).
Stopped-store comparisons and ordered operation traces gave the following
results after restarting A and the provider.

| Pause point | Pause in ms (diagnostic / fresh) | PUTs before / after restart | Single reconciliation GET | Final worker state |
| --- | --- | --- | --- | --- |
| After admission, before PUT | 4978 / 4972 | 0 / 0 | `not-found` | `outcome-unknown`, two deferrals, identical preparation |
| After PUT acceptance, before indexing | 4878 / 4888 | 1 / 0 | exact original | `stored`, one deferral, preparation cleared |

Only the second case resumed the paused daemon before restart to let
indexing finish. Both states retained the first issue. In each stored
case the owner and the independent grantee recovered the signed source
byte for byte under R6 in separate mode-0600 files. Their later list and
GET operations were counted separately. No recovery ran for an absent
original. The pauses measure the interval to observing the deferral,
not normal service latency.

The initial fixture paused at admission for both outcomes. Releasing it
after timeout did not guarantee PUT. One candidate stopped at the catalog
stage with an absent original and no index. The revised fixture waited
for observed acceptance in the stored case. The collection records that
rejected candidate and excludes a separate interrupted run.

The private collection
`fed-crypto/m2-host-restart-20261213/retained-host/manifest.sha256`
has 64 members and SHA-256
`c39f1f5635d6918a4eea02922d4dfb643c9c799f720df1271a35d1de71043b08`.
The [checkout reader](node:tools/acceptance/fed-crypto/recording_interruption.py)
verified both collections, including source signatures with OpenSSL
3.6.4, and refused the opposite cut for each. Replay uses projections
after disposal of the private stores. These single-job controls cannot
attribute the [two earlier unsettled writes](#p104-006-stopped-writer).
Joint qualification and operational NTS remain open.

#### First unresolved submission at the Messaging boundary (2026-12-13) {#p104-006-first-submit}

The two [M0 setups](#p104-006-stopped-writer) retained the preparation
and the final job state. Neither retained the first host reply or an
ingress trace. Four deferrals and zero visible provider rows are
insufficient to attribute either outcome.

Messaging schema 20 keeps the first unresolved disclosure class with
the preparation, independently of `last_error`. The [worker tests](node:messaging-service/src/recording_v2/tests.rs)
used a local host fixture. A definitive stop before PUT left that class
empty. Four subsequent first disclosures exercised a dropped reply, a
policy refusal, an invalid reply and a receipt for different bytes.
In each case reopening the store preserved the class. Later readbacks
included a denial and a different digest. Only an exact receipt settled
the job. Migration from schema 19 kept the earlier observation absent
even after another readback. The diagnostic has no authorizing effect.

Rust 1.88 passed all 220 Messaging tests. The 32 Python recording tests
included agreement between the live and stopped readers, redaction
and refusal of changed or unrecognized observations across restart.
These checks cover the local boundary. A future ordinary deployment
must retain the corresponding daemon stages and provider ingress
alongside the two stores to distinguish transport from adoption.

#### Interrupted first disclosure across restart (2026-12-13) {#p104-006-interrupted-writer}

The isolated I4 trial reused the three Linux arm64 release executables
from the [size matrix](#p104-006-installed-size-matrix) at Node `63c266a84`.
The [stopped reader](node:tools/acceptance/fed-crypto/recording_job_readback.py)
at `db7fdd356` compared the two stores before and after restart against
one signed source and one admitted partition per case. A full diagnostic
pair preceded the fresh pair. Every deployment started with new profiles,
one job, two wraps and a 180,224-byte prepared entry.

After Messaging durably marked a possible effect, the fixture held a local
SQLite writer transaction without modifying rows. In the early case it
also paused A's daemon at the marker. In the late case it waited for the
daemon to index Agora's accepted reply. The fixture restarted A's private
container without a graceful shutdown, stopped Agora, copied both stopped
stores and reopened the provider and writer. Both initial jobs had zero
deferrals, a retained preparation and no receipt.

| Fresh interruption | Before restart | Reconciliation | Final observation |
|---|---|---|---|
| Before provider PUT | No recording | One GET returned `not-found` | Two deferrals, identical preparation, `outcome-unknown`, reader exit 3 |
| After provider commit and daemon indexing, before Messaging receipt | One exact version | One GET returned the same bytes | One deferral, durable receipt, pruned preparation, `stored`, reader exit 0 |

Neither resumed trace contained a PUT. The reader checked the same
decision generation, provider artifact and entry digest across restart.
In the committed case, after another provider restart, owner and grantee
recovered the exact signed source in separate mode-0600 files under R6.
The grantee needed its private pointer. Deferrals count worker outcomes.
The provider trace independently counts operations.

The private collection
`fed-crypto/m2-disclosure-20261213/retained-restart/manifest.sha256`
has 46 members and SHA-256
`476b8ff5b7557d5ee65362c2aa4427632413aa72b17d627dcaf179d74fbf928d`.
Replay verified the projections, entry commitments and four source
signatures with OpenSSL 3.6.4. The stopped-store comparisons ran before
disposal of the private databases. This establishes the two controlled
restart cases. The two [earlier timeouts](#p104-006-stopped-writer)
lack original ingress traces and still have no attribution. Joint
qualification and operational NTS remain open.

#### Installed Messaging size matrix (2026-12-13) {#p104-006-installed-size-matrix}

The ordinary Linux arm64 daemon, Messaging service and independent Agora
from Node `63c266a84` ran on Rust 1.94.1 in release mode with 256 codegen
units. The contract pin was Orbidocs `d6eece95`. Each width used a fresh
private network, provider store, owner and receiver profiles. The full
diagnostic ran before a second series using the same executable hashes.
The private snapshot limit was 1 MiB. The recording limit stayed at
176 KiB. The signed writer admission with fifteen grantees took
208,195 bytes.

Both series reproduced each source length in the [table above](#p104-006-signed-size-matrix).
Both signed messages reached the ordinary Messaging artifact acceptor.
They used distinct equal-length IDs in the same thread. Appending one
ASCII byte to the inline body changed the length, digests and signature.
The provider restarted after the two jobs settled and before local reads.

| Observation | Diagnostic | Fresh |
|---|---:|---:|
| Widths from one through sixteen | 16 | 16 |
| Source signatures independently checked with OpenSSL 3.6.4 | 32 | 32 |
| Stored first versions of exactly 180,224 bytes | 16 | 16 |
| Committed PUTs in provider traces | 16 | 16 |
| Terminal `recording-entry-too-large` refusals | 16 | 16 |
| Exact owner reads through R6 | 16 | 16 |
| Grantee refusals before pointer import | 15 | 15 |
| Exact grantee reads through R6 after import | 15 | 15 |

For each width the [stopped readback](node:tools/acceptance/fed-crypto/README.md)
at Node `a694fb988` checked two jobs and exactly one provider version.
The accepted receipt matched the scoped artifact, digest and content
commitment. The larger source had neither a preparation nor a receipt.
Each local output was a separate mode-`0600` file, byte-identical to
the signed source, with `recovery-only` status. At shared widths one
non-conversation grantee used its own admitted partition and encrypted
pointer. The earlier component trial exercised all 136 recipient slots.

The private collection
`fed-crypto/m2-worker-20261213/retained-size/manifest.sha256`
has SHA-256
`f3114a87417c0a9d63581f4ef459b500347bad123066f9ac23bf83d58986e477`.
Its verifier checks the 444 members, source signatures, commitments, trace
counts, readback digests and executable hashes. The stopped database
comparison ran before removing the disposable profiles. This qualifies
the isolated size boundary. The combined incident campaign, unresolved
earlier disclosures and production admission remain separate.

#### Signed exact-entry boundary (2026-12-11) {#p104-006-signed-exact-limit}

On the ordinary Node `a862f2c77` Daemon, Messaging worker and independent
Agora, a signed 133,548-byte source stored a V2 entry of exactly 180,224
bytes, the configured entry limit. An otherwise equivalent signed source
of 133,549 bytes ended `failed-terminal` with
`recording-entry-too-large`, no entry digest and no possible provider
effect. The stopped provider still had only its initial control and the
accepted entry. Read-only SQLite matched the accepted digest to the
worker receipt, and OpenSSL independently verified both signatures.
The owner opened the accepted source byte-identically through R6 before
and after restarting the provider and owner container, with mode `0600`
and `recovery-only` status.

The 18-member private collection
`fed-crypto/p104-m2-size-boundary.ijjc410l/retained-boundary/manifest.sha256`
passed with SHA-256
`647d7b5aa9934aa0955f9cbc4dc12eb9c0c506a6acd859c6b57310ca4d2c78af`.
The [Node audit](node:docs/audits/P104-006-EXACT-SIGNED-ENTRY-LIMIT-2026-12-11.md)
records the final harness assertion error and the separate read-only
completion. This is a scoped one-owner-wrap diagnostic. Grantee,
production-admission and full joined M2 qualification remain open.

#### Signed two-wrap entry at the exact limit (2026-12-11) {#p104-006-two-wrap-exact-limit}

A fresh isolated run on the same Node `a862f2c77` Daemon, Messaging worker
and independent Agora accepted a signed 132,242-byte source as a V2 entry
with two distinct recipient hints and exactly 180,224 encoded bytes. The
read-only provider check matched the exact entry digest before the harness
deliberately damaged the primary blob. OpenSSL independently verified the
source signature. The original owner and an independent grantee opened the
exact source through R6 after B cut A, repaired the older base, activated
only index two and restarted the provider. Replacement grantee C2's result
was `recovery-only`, mode `0600`; old A's unexpired DELETE remained HTTP 403.

The 41-member private collection
`fed-crypto/p104-m2-two-wrap-limit-current-20261211-r4/retained-two-wrap/manifest.sha256`
passed independent retained-only verification with SHA-256
`7a4de8a86707f68ebf7e5b660a24c151fd0befefb0b9559462fbdf7ba5149f98`.
The [Node audit](node:docs/audits/P104-006-TWO-WRAP-EXACT-LIMIT-2026-12-11.md)
records the three preliminary fixture outcomes and the selected clean run.
This closes a same-pin two-wrap exact-size diagnostic. The two-wrap next-byte
refusal, production admission and complete joined M2 qualification remain
open.

#### Signed two-wrap adjacent refusal (2026-12-11) {#p104-006-two-wrap-adjacent}

On the same pinned Node `a862f2c77` runtime, ordinary Messaging accepted
two signed sources into its durable worker. The 132,242-byte source stored
an exact-limit 180,224-byte V2 entry with two distinct wraps. The source
one byte larger ended `failed-terminal` with `recording-entry-too-large`,
no entry digest and no possible provider effect. A stopped read-only SQLite
check found the one accepted entry with unchanged exact bytes and digest.
OpenSSL independently verified both signatures. The 35-member private
collection
`fed-crypto/p104-m2-two-wrap-adjacent-20261211/retained-adjacent/manifest.sha256`
passed retained-only verification with SHA-256
`902cb696fcbcd1cf9d637d7e999c581f8dba0379313020d33ec2bbb5adc52c0c`.
The [Node audit](node:docs/audits/P104-006-TWO-WRAP-ADJACENT-2026-12-11.md)
records the exact effect boundary. This is a scoped size diagnostic; M2
qualification remains open.

**2026-12-11 [current-source joined Agora readback](#p104-agora-joined-current-restart).** Both hosted conflict orders retain post-restart refusal, zero new recording writes and exact R6 output. A fresh same-binary B recovery and protected-pin control reproduced the refusal, one unchanged provider row before readmission and exact owner/grantee bytes; full qualification remains open.

**2026-12-11 [current-source old-A matrix](#p104-agora-old-passport-current-1211).** The same unexpired A passport lost PUT, list, list-versions, GET, delete and renewal after B's cut and provider restart; provider Vault effects stayed unchanged. B and C2 opened the original 1,140 bytes exactly through R6. The private method client is an acceptance overlay; full M2 qualification remains open.

**2026-12-11 [current grantee process regression](#p104-agora-current-grantee-process).** The old grantee passport was still valid at the cut but could not LIST or GET after provider restart. The replacement grantee opened the exact retained message. This Rust process test leaves ordinary daemon and full M2 qualification separate.

**2026-12-11 [competing writer bindings](#p104-competing-writer-bindings).**
Both arrival orders and a fresh process refused new preparation and
disclosure of the already prepared bytes. The local operator status
reported the conflict from the sealed writer catalog. The
[ordinary hosted continuation](#p104-hosted-competing-writer-bindings)
repeated both orders through Messaging and independent Agora. It refused
new preparation and provider recording writes after conflict and restart while
the owner recovered the original exact bytes through R6.

**2026-12-10 [stock release functional retake](#p104-optimized-stock-recovery).**
Following historical recovery, the replacement grantee staged the
exact signed grant and read the original 1,140 bytes through its
active enrollment with only the ordinary passphrase. The same build
preserved the prepared retry and refused PREPARE under the default
selector. The [fresh timed retake](#p104-joined-current-receive-cost)
met the local receive budget for all four replacement-participant reads.

**2026-12-10 [same-build admission readback](#p104-current-joined-admission).**
Current ordinary Messaging recorded under A and the activated B. B
and the replacement grantee opened the original recording. On the same
build, restored B refused PREPARE and SUBMIT without the pin across
restart and stored the exact preparation after readmission. The
default-selector control refused PREPARE. Optimized
joined qualification remains open.

**2026-12-10 ordinary first submission before PUT.** Both runs used the
same real Agora. The controlled relay forwarded the first TLS connection
and closed the second before forwarding any bytes. The old ordinary
Messaging worker preserved the exact preparation in `outcome-unknown`
after two attempts with zero provider recordings. The patched daemon
confirmed a stop before PUT. Messaging rearmed the exact preparation
and the next ordinary call stored one recording. Independent SQLite
readback recomputed the stored digest and matched the original
prepared entry. The 217 Messaging tests cover the lost-reply path
and the Lean model checks the exact-preparation, work-origin and
attempt-class boundaries. The patched Daemon and Messaging builds
used Rust 1.94.1 on Linux arm64 with development opt-level 0 and
incremental compilation disabled.

The private comparison
`fed-crypto/p104-006-before-put-patched-9omew4ky/retained-comparison/manifest.sha256`
has SHA-256 `8d55f682e620bb4d898df80ea342d07ffce39b3da98c33448e81d26a1ef98d68`. The two
earlier spontaneous unsettled setups are still unattributed. The
controlled diagnostic leaves joined qualification open.

**2026-12-10 [current release writer and grantee](#p104-n100-j100-orb-retake).**
The provider recorded exactly one new entry and the ordinary grantee
returned its exact bytes. Independent timing and I/O readbacks returned
the same bytes. The two warm overruns keep the P104-028 gate open.

**2026-12-10 recording review.** Schema Gate checks that the first
recipient outcome is a wrapped owner at both prepare-result and submit
boundaries. Persisted V1 decisions keep their owner-first order. The
joined gate still depends on P104-028.

**2026-12-04 [N10/J10 first submission diagnostic](#p104-n10-j10-first-submission).** The probe observed `stored` on its first submission, one provider write and eight exact reads. The earlier ordinary response remains unknown and the separate latency sample exceeded its limit.

**2026-12-04 [current ordinary writer matrix](#p104-agora-current-writer-matrix).** Eleven fresh fixtures each stored one recording and verified eight exact reads. N10/J10 retained its prepared bytes and possible-effect marker after four unknown attempts, with zero remote recording rows.

**2026-12-04 [fresh ordinary P0/J100 writer](#p104-p0-j100-writer-retakes).** Messaging built from the pinned reader revision recorded one provider write and eight exact reads. The earlier binary twice left unknown outcomes with zero writes. The separate warm latency limit was exceeded.

**2026-12-04 [ordinary writer during the exact-reader matrix](#p104-agora-exact-reader-matrix).** Eleven profiles each stored one recording and verified eight exact reads. The P0/J100 fixture instead retained an unknown first effect with zero remote recording rows. Its evidence is preserved for diagnosis.

**2026-12-04 [current-source writer and replacement reader](#p104-m2-current-custody-readback).** Ordinary Messaging stored a new recording after B recovered from base two. Independent B and C2 readbacks matched all 1,140 original bytes. The provider verified one pending control copy removal and released 5,446 bytes. The previous C2 refusal and the fresh 53-member manifest are retained.

**2026-12-04 [exact passport across the signed start](#p104-writer-passport-digest-readback).** A controlled first sample fell 200.000 ms before the signed start. The actual resample fell 690.756 ms after it and recorded the same SHA-256 of the validated passport. The ordinary provider added one recording and the grantee opened 1,143 exact bytes. The result uses an isolated functional probe. Integrated qualification remains open.

**2026-12-04 [hosted passport preflight](#p104-retained-recording-passport-preflight).** The writer and reconciler share the bounded signed-start wait and resample caller authority. Reconciliation stays GET-only. The rebuilt ordinary writer added one provider row and an independent fresh grantee opened all 1,143 bytes. Rust 1.88 passed 39 recording tests and Lean checked 12 shared traces. A forced future start and a lost-PUT reply were outside this runtime replay.

**2026-12-04 [further writer replay](#p104-uniform-agora-matrix-readback).** The first N100/J10 write remained outcome-unknown after four attempts. The provider recorded zero recording rows before and after the trial. The exact prepared bytes and possible-effect marker remained in Messaging. A separate ordinary retake completed before the measured read. The prior refusal still needs attribution.

**2026-12-04 [writer retakes](#p104-uniform-agora-seven-cells).** The two instrumented setups and the separate ordinary retakes of P0/J100 and N10/J10 completed. Each instrumented run added one recording at the provider with no refusal marker. The earlier unknown PUTs remain unresolved historical setup failures.

**2026-12-04 [uniform native writer](#p104-uniform-agora-matrix-progress).** Three fresh recordings completed through ordinary Messaging and the provider with exact grantee readback. Two further fixture writes remained outcome-unknown after four attempts. Preserve their prepared bytes and diagnose first disclosure and reconciliation before fresh qualification.

**2026-12-04 [exact 176 KiB through the fresh S027 profile](#p104-agora-restored-exact-limit).** The ordinary worker stored 180,224 bytes with two wraps. The owner and independent C2 opened the identical 132,242 bytes. C2 needed its sealed pointer, and one extra plaintext byte was refused before any provider effect. Full M2 qualification remains open.

**2026-12-04 [same-key owner binding renewal](#p104-agora-owner-binding-renewal).** The stopped ceremony matches the exact predecessor and extends the owner key interval. Eleven Rust 1.88 tests and the Lean 4.19 time and authority model passed. The installed repetition is recorded above.

**2026-12-04 [restored B and independent grantee](#p104-s027-joined-grantee).** B published head 6 and the signed post-effective envelope stored two wraps. After provider restart an independently enrolled reader listed and opened the exact 1,224 bytes. A fresh device cut the still-unexpired delegates, repaired and recovered the pointer, and read the same bytes. The old device produced no output. Pre-effective and no-pointer refusals remained without a grant or output, respectively.

**2026-12-04 [new recipient evidence](#p104-recording-new-recipient).** The stopped ceremony can admit a new signed history with an exact grant on a confirmed head. Ten writer-authority tests passed.

**2026-12-04 [published roster and same-job retry](#p104-s027-fresh-recording-renewal).** Freshly restored B confirmed head 5 and the original no-effect job stored one entry. Ordinary owner read returned exact bytes. Independent readback verified the job and provider digest; joined grantee and qualification gates remain open.

**2026-12-04 [explicit roster review and staging](#p104-recording-roster-staging).** The stopped ceremony accepts a complete successor proposal on an exact catalog head. The installed readmission retake hit an inode change and refused in the daemon's S027 preflight. That earlier attempt stopped before ordinary publication.

**2026-12-04 [expired roster after same-B restart](#p104-s027-same-b-expired-recording-roster).** Ordinary Messaging admitted the exact envelope and the provider confirmed head 4. Seven attempts and a direct PREPARE left the job retryable without a prepared candidate or PUT. This witnessed a durable job with no provider effect.

**2026-12-04 [historical read after same-B readmission](#p104-s027-same-b-p059-readmission).** The restored runtime ran the historical LIST and open against the independently checked provider copy after restart. Recovery matched all 1,140 bytes of the earlier recording.

**2026-12-04 [recording-passport preflight](#p104-recording-passport-preflight).** All three operator read paths use the same signed-window transition before their first LIST or GET. Fresh authorization and the usual provider checks still gate each operation.

**2026-12-04 [Participant exact readback](#p104-native-participant-p0-j1).** The separately admitted grantee recovered the original 1,143 bytes through ordinary Messaging and the provider. That Participant receive cell passed the P104-028 budget.

**2026-12-04 [private Vault serialization](#p104-native-vault-write-serialization).** The native provider serialized identical and competing PUTs and both PUT/delete orders. Readback before and after restart confirmed exact bytes, the tombstone and quota.

**2026-12-04 [observed native first disclosure](#p104-agora-native-first-disclosure).** Messaging returned stored once and the independent provider observed one new writer recording row. The separately admitted grantee recovered the exact 1,143 bytes. Earlier unknown effects retain their unresolved status.

**2026-12-04 native preparation.** Two [isolated preparations](#p104-028-native-current-grant-lookup) preserved exact forthcoming recording bytes through unknown PUT results and read-only reconciliation. Neither supplied a completed grantee fixture. The latest warm-budget candidate is unmeasured.

**2026-12-03 ordinary recording after quota refusal.** The [fresh installed retake](#p104-cas-before-effect-model) stored exact prepared bytes through ordinary Messaging after daemon and Agora restarts. The prior confirmed head, ordinary charges and repair reserve remained unchanged. The separate earlier-unknown control withheld PREPARE and produced zero possible submit effects. The optimized family budget and production qualification remain open.

**2026-12-03 joined old-A passport.** The [private method matrix](#p104-agora-joined-old-passport) passed before and after provider restart with the same unexpired passport, six remote denials per phase and unchanged Vault effects. Ordinary B and the replacement grantee recovered exact bytes.

**2026-12-03 automatic managed-copy expiry.** The [isolated provider-clock diagnostic](#p104-agora-managed-clock-expiry) observed both 300-second windows, zero quota release while disposal was pending, and verified release of 67,365 bytes after restart. External replicas and deployment qualification remain open.

**2026-12-03 joined managed-copy recovery.** Two [isolated campaigns](#p104-m2-joined-managed-copy-recovery) recovered exact owner and grantee recordings despite primary payload damage. The readable-head run also stored a new recording, resumed its copy disposal after restart and kept the original readable. The head-gap run withheld live effects. Both private manifests passed readback. Remaining deployment and qualification gates stay open.

**2026-12-03 authorized managed Vault read.** The [normal provider process test](#p104-managed-vault-read) recovered exact accepted ciphertext for current owner and grantee after primary payload damage; the indexed read withheld output with the backend missing and recovered after restart. Fresh joined and production gates remain open.

**2026-12-03 retained-runtime full continuation.** The [fresh joined diagnostic](#p104-m2-retained-runtime-full) recovered the same historical 1,140 bytes for owner B and replacement grantee after A was cut, then stored a new ordinary Messaging recording under B. The 50-member private manifest passed; synthetic incident protection, the remaining old-A HTTP methods, replica and production gates keep M2 open.

**2026-12-03 retained current-runtime exact-limit pass.** The [fresh isolated grantee cut](#p104-recording-grantee-current-runtime) used retained read-only binaries matching a pinned build and an enumerated test-only source delta. Signed ordinary Messaging storage, exact 176 KiB, clean grantee replacement and old-device refusal passed. The private 47-member manifest passed; owner-B theft, replica and production gates remain open.

**2026-12-03 binary-retention audit.** The [private audit](#p104-m2-mutable-binary-target-audit) found that an earlier M2 diagnostic manifest passes, but the named mutable target no longer matches its pinned runtime digests and contains later binaries. Exact copies are now retained for the three exact-limit diagnostics; a fresh M2 qualification must pin and retain its own binaries.

**2026-12-03 exact-limit grantee device cut.** The [fresh empty-profile diagnostic](#p104-recording-grantee-exact-cut) repaired the grantee private catalog after cutting its old device, then recovered the same 132,242 source bytes on a clean replacement after provider restart. The still unexpired old delegate was refused before output. The 48-member private manifest passed; pre-existing Linux binaries and the separate owner theft and production gates keep M2 open.

**2026-12-03 independent grantee at exact limit.** The [isolated ordinary Messaging run](#p104-recording-grantee-exact-limit) stored a signed 176 KiB V2 entry with two X-Wing wraps. A grantee outside the conversation was refused before controlled pointer transfer, then used its own read-only provider line to list and open the exact 132,242 source bytes. Pointer retry was idempotent. The private 15-member manifest passed; pre-existing Linux binaries make this diagnostic, and clean-source incident, replica and production gates remain open.

**2026-12-03 signed exact-limit diagnostic.** The [isolated ordinary Messaging run](#p104-recording-signed-exact-limit) accepted a signed source and stored exactly 176 KiB at the independent provider. Owner list/open after provider restart recovered the exact source; one more body byte ended failed-terminal before a new provider row. The 20-member private manifest passed readback. Pinned Linux binaries predate the Node test-only commits, so a fresh clean-source joined campaign remains open; the separate grantee diagnostic at this size is linked above.

**2026-12-03 joined daemon/provider size boundary (Node `a5a23fbf2`).** The [focused process test](#p104-recording-joined-size-boundary) prepares an AEAD-openable near-176 KiB V2 entry through the daemon write state, publishes the retained bytes over pinned private TLS, then authenticates GET and opens the exact source after provider restart. The next plaintext size and a separate over-limit entry are refused. Its source message has a placeholder signature; this focused test alone does not cover ordinary Messaging. Authorized recipient list/get and fresh M2 qualification remain open.

**2026-12-03 codec size boundary.** The [focused daemon codec test](#p104-recording-codec-size-boundary) at Node `7c97db570` opens a real near-176 KiB V2 recording and refuses the next plaintext size; the later signed diagnostic covers the owner Messaging path, while independent recipient retrieval remains open.

**2026-12-03 provider size boundary.** The [focused normal Agora process test](#p104-recording-provider-size-boundary) at Node `47b42366e` passes pinned private TLS PUT, post-restart digest-checked GET and over-limit refusal for a structurally valid but synthetically encrypted V2 entry within three bytes of 176 KiB. The subsequent joined daemon/provider cell covers a real openable entry.

**2026-12-03 host size boundary.** The [maximum encoded control test](#p104-recording-host-size-boundary) passes all four touched daemon endpoint tests at Node `21cddcb14`; this proves daemon ingress only.

**2026-12-03 content-anchor regression.** The [provider store test](#p104-m2-content-anchor-regression) rejects substituted content even with a recomputed anchor while accepting a wrap-only successor; 37 Agora service library tests pass. Installed and production M2 gates remain open.

**2026-12-03 restored-B admission control.** The [fresh pinned cell](#p104-m2-postrestore-admission) refused PREPARE and first-disclosure SUBMIT without the protected pin on B before and after restart, then accepted the exact prepared bytes after readmission. Independent SQLite readback authenticated three stored encoded entries. Synthetic protection and remaining M2 gates keep qualification open.

**2026-12-03 fresh admission and retention controls.** Four [pinned cells](#p104-m2-fresh-admission-retention) checked missing/mismatched and default-root pin refusal, valid V2 first disclosure after readmission, and the 100-second restore/finalization window. Four selected manifests passed; synthetic incident protection and remaining production, replica and fault gates keep M2 open.

**2026-12-03 fresh paired M2 diagnostics.** The [two pinned cells](#p104-m2-fresh-paired-diagnostics) repeated complete-history successor activation and independent head-blob-loss recovery/live refusal on the same rebuilt binaries. Both private manifests passed; fixture incident protection and remaining production, retention and fault gates keep M2 open.

**2026-12-03 private-provider authority regression.** The [normal process test](#p104-agora-post-cut-authority-regression) passed the complete old-A private operation matrix with fresh passport refusal and exact stale-grantee LIST/GET denial. The ordinary joined host and production gates remain open.

**2026-12-03 preparation admission control.** The [fresh normal-host controls](#p104-recording-preparation-admission) refused missing, wrong-root and wrong-federation acceptance pins before parsing and a matching pin under `orbiplex-main`. A separate signed V2 candidate was refused at PREPARE and first-disclosure SUBMIT without the pin, before and after restart, then stored exactly after readmission; the provider count and both encoded digests were checked. These scoped results do not qualify a production deployment or complete M2.

**2026-12-03 same-runtime retention retake.** The [fresh hosted pass](#p104-current-retention) repeated owner extension and exact restore, early finalization, automatic expiry, capacity release and old-A HTTP 403 after cut/restart on the current runtime binaries. Its 14-member private manifest passed; synthetic incident observations and the full M2 matrix remain open.

**2026-12-03 post-PUT current-source retake.** The [fresh pass](#p104-m2-current-retake) exercised ordinary Messaging on A and B plus independent grantee recovery; its private 20-member manifest passed readback. The full M2 matrix remains open; the historical V1 X25519 reader is conditional on authentic bytes and their exact contract.

**2026-12-03 exact replay integrity.** The [provider store correction](#p104-agora-put-replay-retained-bytes) refuses a positive retry receipt if the retained entry blob differs from the original attachment; 37 Agora library tests and the normal private-provider recovery process test passed. This does not close M2; historical V1 X25519 reading remains conditional on authentic bytes and their exact contract.

**2026-12-03 complete-history successor.** The [fresh current-source diagnostic](#p104-complete-history-successor-live-write) exercised ordinary Messaging both before and after B succession, independent owner/grantee readback, and refusal of old A and grantee credentials. The 19-member private collection is checked; formal M2 and production admission remain open; historical V1 X25519 reading is conditional on authentic bytes and their contract.

**2026-12-03 clean-source continuation.** The [fresh recording retake](#p104-clean-source-head-loss-continuation) repeated exact owner/grantee readback after base-two repair and old-A operator DELETE refusal on current Node. This remains diagnostic, not full M2 qualification.

**2026-12-03 legacy boundary.** [New V1 write refusal](#p104-recording-v1-evidence) closes the ordinary `dev-key-commitment` writer and both Agora HTTP PUT routes; an authentic historical recoverable V1 fixture and KDF/AAD contract remain unavailable.

**Current-source local read budget (2026-12-02).** The [fresh P104-028 matrix](#p104-028-agora-current-source-budget) passed the scoped grantee receiver budget. Provider LIST/GET was fixture data; integrated and production qualification remain open.

**Prepared submit after device cut (2026-12-02).** The [fresh host pass](#p104-prepared-submit-after-cut) retained exact preparation before B cut A and returned `policy-changed` on A after provider restart, with no accepted Vault artifact. The separate private process test proves direct `Denied`; this host result does not qualify production.

**Current-source head-loss retake (2026-12-02).** The [full isolated run](#p104-current-head-loss-retake) repeated the base-two repair against accepted but unreadable head six, exact historical owner/grantee recovery and denial of old live authority at Node `576c794886`; the 13-member private manifest passed readback. Production admission and the residual family matrix remain open.

**Local submit denial provenance (2026-12-02).** The [component result](#p104-recording-submit-denial) distinguishes a complete pre-effect provider refusal from an unavailable transport while retaining an earlier unknown PUT.

**Old-passport private refusal (2026-12-02).** The [process retake](#p104-private-ingress-refusal) covers PUT, LIST, version listing, GET and DELETE with the still-valid old passport after cut and restart. The [fresh joined head-loss retake](#p104-typed-http-head-loss-retake) exercised the local operator DELETE route and received 403 before expiry of A's passport. The [route audit](#p104-private-ingress-refusal) distinguishes the private provider operations from the daemon's three recording routes; the fresh joined M2 gate remains open.

**Fresh capacity continuation (2026-12-02).** The [isolated pass](#p104-capacity-renewal-fresh) took B past the old eight-version limit with a stopped-provider local increase, then stored a second distinct ordinary Messaging recording, published version ten and opened exact bytes locally. Historical owner/grantee R6 remained intact; the HTTP 503, synthetic protection and production gates remain open.

**First new recording after successor activation (2026-12-02).** The [fresh isolated pass](#p104-successor-live-agora-write) stored a distinct 1,158-byte recording through the ordinary B Messaging worker, backed it up as line version nine and opened exact bytes locally. This is scoped implementation evidence, not M2 qualification.

**Complete-history owner and grantee readback (2026-12-02).** The [fresh isolated pass](#p104-complete-history-successor) recovered identical original bytes for B and the independent grantee after B's positive participant successor activation. Both outputs remained historical `recovery-only`; production admission and the full M2 refusal matrix remain open.

**Fully joined M2 fault (2026-12-02).** The [fresh isolated case](#p104-fully-joined-m2-fault) combined the ordinary Messaging recording, independent grantee, hide/restore, signed later restrictions, offline revocation, exhausted line, missing accepted-head blob and exact owner/grantee R6 readback. The old-A DELETE still returned 503 without a typed admission result.

**Fresh head-loss retest (2026-12-02).** The [separate fresh pass](#p104-head-loss-retest-20261202) reopened the original recording on B from readable version two after the accepted head-six blob was lost, while old and replacement live writer intents were refused. The store proves the all-action old-passport refusal; a targeted Rust 1.88 private-channel process regression now covers all five actions after restart without a complete response. HTTP admission remains open.

**Joined fault readback (2026-12-02).** The [fresh combined case](#p104-joined-gap-readback) joined ordinary Messaging, delegated hide, grantee refusal, full owner quota, one missing accepted-head blob, owner repair and tombstone restoration, and exact owner/grantee local recovery. Old A delete returned 503 without positive effect, so direct authorization refusal for every private operation remains open. The [fresh joined retention readback](#p104-joined-retention-readback) combined ordinary Messaging, delegated hide, grantee refusal while hidden, owner restoration after device cut, and exact owner/grantee recovery after restart. The line quota and missing-head fault were not injected in that run. The [fresh corrected Agora retake](#p104-corrected-agora-joined-retake) repeated the ordinary owner and independent-grantee historical read on Node `3bdbbb8de`; both clean replacement profiles opened the same 1,140 bytes and both old devices were refused. This positive run did not inject a missing blob or qualify the remaining M2 matrix. The [physical head-blob-loss readback](#p104-accepted-head-payload-loss) reopened the original 1,140 recording bytes after repair, provider restart and replacement enrollment. Both recording writer intents and the ordinary Messaging worker were refused before an external effect; the old stored recording remained exact. This isolated fault does not close the remaining M2 gates. The [combined restrictions readback](#p104-hosted-combined-restrictions) recovered the original recording and verified that the replacement write used one owner wrap after two changed grants were withheld. The [owner-approved base readback](#p104-owner-base-after-expiry) recovered the original Messaging recording after the newer ordinary snapshots were pruned and B repaired the line. The [expired PUT readback](#p104-expired-recording-put) checked a typed conflict under the same still-valid passport after restart, with no new stored entry or charge. The [recording retention timing readback](#p104-recording-retention-timing) exercised owner extension, near-deadline restoration, early finalization, automatic expiry and charged-byte release using ordinary Messaging and Agora. The [later Vault restrictions readback](#p104-later-vault-restrictions-readback) repeated the issued-passport probe at the ordinary version limit. The [issued-passport probe](#p104-unreadable-head-and-issued-passport) checked all four operations after the cut and restart. The [combined protected-theft readback](#p104-combined-protected-theft) exercised the ordinary Messaging worker, owner retention and exact historical recovery in the same version-limited incident. The [fresh hosted readback](#p104-private-hosted-readback) repeated owner and independent-grantee recovery through the ordinary Messaging worker while exercising scoped private succession and renewal.

**Hosted writer renewal (2026-12-02, Node `5c5cbbc53`).** After routine device renewal, both the old catalog and the newly staged catalog withheld preparation until a matching CAS in generation two. The ordinary daemon published version three and the provider restarted. Readback reconciled the prior committed PUT. A separate pending preparation retained its exact bytes and address. The ordinary Messaging worker stored a new recording, and the same device reopened 1,140 earlier and 1,155 new bytes exactly. The private acceptance workspace holds `fed-crypto/p104-writer-renewal-hosted-final/hosted-evidence/manifest.sha256`, SHA-256 `7980eab7d99c34dcd5c9c5d57ced43e153b2a43c9a3115014cc1421d48c38fc1`.

**Joined owner and grantee recovery (2026-12-02, Node daemon and provider `c2462527a`).** The ordinary Messaging acceptor and worker stored one `agora-vault-entry.v2` at independent Agora. Two independent replacement profiles restored their own P059 lines, enrolled fresh generation-three devices and used authenticated LIST and exact GET after the provider restarted. Both returned the original 1,140 bytes in private files. Each earlier device was refused before its delegation expired. The grantee was outside the conversation and the replacement loaded the original encrypted pointer through its own provider snapshot. The [S008 checkpoint](../60-solutions/008-agora/008-agora.md#joined-recording-recovery-diagnostic) records the historical diagnostic scope.

**Delegated hide and owner recovery (2026-12-01, Node `410d547be`).** Through [the local operator route](../60-solutions/008-agora/008-agora.md#delegated-recording-deletion), A hid the exact entry created through ordinary Messaging preparation and submit. Exact retry returned the original tombstone result. The ordinary listener rejected unauthenticated and module-only requests, unknown fields and a stale visibility revision. After cut and full-quota repair, stopped B used its owner authority to list the marker, restore it at revision two and verify the same signed outcome after provider restart. B opened 1,140 original bytes using its private retained catalog and new device keys. Old A could not obtain the historical entry during its original validity window. Rust 1.88 passed 17 route-authorization and six operator-lifecycle tests. The archive `fed-crypto/p104-integrated-owner-retention/evidence/integrated-owner-retention-manifest.json` (SHA-256 `326b55f13fb6d04c838d4079994abb3d3d1780d697f95b234458549f455f0d79`) retains this isolated owner diagnostic. It provides the owner path for a future joint campaign with independent grantee recovery and successor activation.

**Stopped owner retention (2026-12-01, Node `373d94cb1`).** The [ordinary ceremony](../60-solutions/008-agora/008-agora.md#recording-owner-retention) stages a private exact signed act before disclosure and verifies the provider's signed response on the pinned line and partition. The isolated Linux run obtained a signed empty page, restarted the independent provider, replayed the same bytes and refused malformed and different intents locally. One Rust 1.88 staging test and both native provider process cases passed. The process recovery case exercises a populated tombstone, extension, restoration, exact restore replay, finalization and rejection of the old PUT. The acceptance archive `fed-crypto/p104-retention-operator/evidence/retention-operator-manifest.json` retains 26 checked members, SHA-256 `a68b02b8a8e3e5983700e11acc4637e5edc0495cae30b293e14e1063782e5f3c`. Restoration through the stopped command in the integrated post-cut campaign remains open.

**2026-12-01 scoped nym retake.** The [ordinary hosted grantee retake](#p104-028-agora-hosted-retake) confirms exact current readback and expiry denial at the independent provider on the updated Node.

**Writer after actual provider pruning (2026-12-01, Node `59a501701`).** The P104-004 process campaign selected archived version 2 with head 4, kept the original recording and preserved the restrictions from the recovered later version. B reviewed two grants for separate approval. An ordinary Messaging job had no staged disclosure before acceptance of catalog 6 after repair 5. The same job stored the new recording under a new address. Exact provider readback showed a two-wrap historical entry and a one-wrap new entry. B opened 1,140 original and 1,155 new bytes. The separately established authority path for an unrecoverable gap, optimized family cost and fresh integrated qualification remain open.

**Writer history continuity (2026-12-01, Node `9f877d532`).** The P104-004 TLS diagnostic left the recording writer floor incomplete while version 2 lacked readable bytes. The exact independent copy recovered the facts at the same accepted head and completed the review. Existing repair and current-catalog checks still govern writer activation. A provider with missing acceptance or unresolved conflicting ciphertext confers no new write right. Integrated writer qualification after this recovery and optimized family cost remain open.

**Address rotation after a lost PUT (2026-12-01, Node `0425e7927`).** The ordinary Messaging worker submitted a 62,318-byte entry. The isolated relay withheld the response after independent SQLite readback confirmed durable acceptance. The stopped owner ceremony rejected the older catalog operation, staged the rotation against confirmed catalog version 2 and returned the same address generation on exact retry. After both daemon and Agora restarted, the worker reconciled the retained preparation before publication of version 3. The provider returned the exact entry once. Each readback connection carried at most 14,277 encrypted client bytes, and the original row stayed unchanged. After the provider accepted catalog version 3, a new worker job used the rotated address. The old candidate for the same message was absent from both provider storage and public lookup. The owner recovered exactly 45,119 and 1,157 original bytes. This run used the same enrolled profile and retained local preparation. The corrected harness resumed from the independently recorded cut. Pinned native Rust 1.88 passed 16 daemon tests and Lean 4.19 checked RecordingDisclosure, SnapshotPublication and RecordingPolicy. The acceptance archive holds `fed-crypto/p104-m2-ambiguous-rotation/ambiguous-rotation-manifest.json` (SHA-256 `76c6558dbce336c19a40254821add73b8f84f7389ec712c0348c9ad21e72ff4e`, 31 members and four Linux binary hashes verified).

**Provider operations readback (2026-12-01, Node `0425e7927`).** On the pinned Rust 1.88 optimized native build, the independent wrap vector and the fixture-driven real Agora process test both passed. After restart the cut device received no authorization for private PUT, LIST, GET, delete or passport renewal while its old passport was still within its validity interval. The replacement owner restored the tombstoned bytes, replayed the same receipt and recovered quota by finalizing a separate deletion. The cut grantee lost access and the replacement grantee read with its own passport. The acceptance archive holds `fed-crypto/p104-m2-provider-operations-readback/provider-operations-manifest.json` (SHA-256 `be4db38522aa050543585e4abfc48fcba7cda4890b76fb60b75694a9baa48699`, two native binary hashes verified). Independent reestablishment after a gap, optimized family cost and fresh qualification remain open.

**Later roster repair diagnostic (2026-12-01, Node `6256ef9ce`).** B selected content from version 2 at observed head 4. The verified chain removed the original grantee, then reintroduced it beside another grantee. The stopped review reported both grants for owner approval. The exact owner repair preserved authenticated key revocations and appended a narrowing policy. Repair CAS version 5 replayed the same receipt. Before provider acceptance of successor catalog 6 the queued recording had no possible effect. Normal Messaging then stored one owner wrap. Independent Agora readback found exactly two ciphertexts with matching digests and two historical wraps versus one new wrap. B opened 1,140 original and 1,155 new bytes. The repair time fences evaluation of a previous policy after a clock rollback. A later address-key commitment differing in a base partition forces a fresh key. Pinned Rust 1.88 (`6b00bc388`, verified in both test executables) passed 16 daemon tests and one identity policy test. Lean 4.19 checked RecordingPolicy, RecordingDisclosure and RecoveryBase. The acceptance archive holds `fed-crypto/p104-m2-writer-restrictions-final/writer-restrictions-manifest.json` (SHA-256 `7fac855becfcd2e5eac201b870bedac89146166cd1d794d44c30f42c32ca31e8`, 37 members and four binary hashes verified). Independent reestablishment after a gap, combined ambiguous PUT and rotation, production cost and fresh qualification remain open.

**Replacement writer diagnostic (2026-12-01, Node `6e40199e0`).** A completely fresh owner profile opened its original 1,140 bytes with generation-three device credentials. The stopped ceremony issued a distinct indexed Agora recipient from repaired version 3 and preserved the signed record on replay. The real Messaging worker held a new queue item without a prepared entry or possible effect until the provider accepted catalog version 4. The same job then stored the recording under a rotated address. The owner reopened exactly 1,155 bytes. Independent provider SQLite readback matched the two stored ciphertext digests. The old device's address for the same future message was absent. Public lookup respected private storage for both addresses. An exact parent mismatch refused the first CAS in the focused TLS test. The focused run passed 12 tests. Its retained executable identifies Homebrew Rust 1.98.0 (`88d9e12ae`), correcting the Rust 1.88 attribution in the original manifest. The archive retains `writer-replacement-compiler-readback.json` (SHA-256 `715a2476d12e1cb49a76eb80ac4cd8b67eeacf4dc9eda52e84d1d22b8ff8ca20`) beside the original manifest. Lean 4.19 checked the replacement and publication gates. The diagnostic manifest in the acceptance archive is `fed-crypto/p104-m2-writer-replacement/writer-replacement-manifest.json` (SHA-256 `b460230398903061dd9f57dbfadbf4cc870d0ce96d427135e57e91d7fcb51e14`, 29 members and four binary hashes verified). Rotation with an outstanding ambiguous PUT, production cost and fresh qualification remain open.

**Participant writer catalog (2026-12-01, Node `064a1c00e`).** The stopped ceremony matches the pinned provider and installed owner Vault reference, verifies the phrase-derived participant signing descriptor and indexed `agora-vault` key IDs, and admits the owner-signed scoped roster with checked grantee records. Binding histories are shared across threads of the same provider. An exact retry is idempotent and a second thread cannot drop a known revocation. The ordinary P059 capsule v4 transports the private catalog for review and recovery. No local grant window is exported. Rust 1.88 passed the writer-catalog tests and the scoped recovery-bundle, provider-device and recording-submit filters. Lean 4.19 checked the later authorization rule across historical receipt, restaging, lease expiry and device cut. A fresh exact-CAS witness, nym owner custody, and the authenticated prepare and first PUT remain open.

**Writer catalog currency (2026-12-01, Node `80e55fd6d`).** The publisher seals the exact JCS catalog digest against the signed delegated CAS before sending. A fresh nonce-bound head confirms that staged operation even after a lost CAS response. The custody reader compares the catalog again after the query. A changed head or catalog, a future or expired observation, and refusal of the old delegate withhold the witness. The pinned TLS fixture and local restaging test passed with Rust 1.88. The earlier participant-only seal format remains readable. Catalog currency supplies one input to the live writer. Post-loss successor and policy admission, nym owner custody, authenticated prepare and first PUT still need to consume the relevant evidence.

**Adopted binding and effective preparation (2026-12-01, Node `7ef3aa1f9`).** The stopped initial enrollment adopts the exact effective participant binding under the first enrolled delegation. The sealed adoption stays device-local. A mismatched generation and a recovered catalog alone withhold preparation. The daemon writer resolves the owner key and index through the adopted floor, verifies the thread's effective signed roster and prepares exact custody bytes. A new roster takes effect at its signed time, an expired effective head fences its predecessor, and clock regression withholds use. The Rust probe exercised initial wraps, byte-exact preparation retry, skipping an unconsumed revision through the full verified chain, scope and expiry refusals and a restaged catalog after the cut. The Lean model covers independent adoption and timed roster selection. Live Messaging ingress and first PUT, production gating, nym owner custody and activation of the confirmed successor on a replacement remain pending.

**Private recording addresses (2026-12-01, Node `0d5a78189`).** The daemon derives each new artifact address from the signed message ID and the enrolled private partition key. The encrypted P059 v5 payload carries the key and binds its commitment to the exact staged CAS. An approved loss repair preserves the address key from the selected base. Theft or unknown-incident repair rotates it before staging. The pinned TLS tests exercised exact retry after a lost reply and stopped installation of the repaired key. Restaging on B preserves the confirmed address and grants no live adoption. A retained recording preparation keeps its original address and bytes across rotation. Rust 1.88 passed 28 recovery-bundle, 3 recording-custody, 4 submit and 3 role-recovery tests with one manual measurement ignored. Lean 4.19 checked RecordingDisclosure, RecordingPolicy and BindingWrite. The normal Messaging path to preparation and first PUT remains open.

**Read-only reconciliation (2026-12-01, Node `55d79bcf8`).** The shared provider client keeps a missing exact version in the unknown-effect path even with an otherwise admissible first disclosure. Only an explicit first-disclosure attempt can issue a PUT. The test against the normal Agora process signed one client GET and zero PUTs in the missing-version case. An exact accepted version still reconciled after authority changed. Both private provider integration tests and the RecordingDisclosure Lean model passed.

**Isolated host routes (2026-12-01, Node `d86c3e6da`).** The ordinary module dispatcher and current supervised channel route PREPARE and SUBMIT to the daemon recording owner. New effects require an owner-private device pin matching the exact loaded signed non-default federation root. The default federation and copied profiles without the pin deny preparation and first disclosure. Preparation authenticates the signed V2 message, the current Messaging authority, the expected local participant and the unique installed owner partition for the signed thread. A first PUT requires the exact retained decision, fresh catalog, current roster and bindings at signing. Reconcile retains its GET-only behavior. Focused Rust 1.88 tests passed for the daemon recording (20) and recovery (28) filters, the real Agora provider (2) and the Messaging worker (3). Lean checked the first-PUT time and authority rules. These tests exercise separate boundaries. The integrated isolated campaign, successor adoption on B and production enablement remain open.

**Independent-host diagnostic (2026-12-01, Node `d86c3e6da`).** Two isolated Linux containers with separate interfaces ran the ordinary daemon, its supervised Messaging service and a remote Agora with an independently pinned provider and signed isolated federation root. The daemon confirmed the device, installed its scoped reference and published the signed writer catalog. A diagnostic caller using the current Messaging module credential submitted a signed envelope to normal PREPARE. Missing consent and a modified envelope were refused. Repeated PREPARE preserved the address and bytes. Reconciliation withheld an absent version, the explicit first PUT was accepted, and reconciliation returned its exact digest. The provider accepted a second publication carrying the historical owner index. After stopping A, the normal R6 CLI recovered all 1140 canonical signed bytes into a separate private output. The private acceptance archive holds `fed-crypto/p104-m2-isolated-host-diagnostic/evidence/diagnostic-manifest.json` (SHA-256 `74039a93cc6b1a53fac63fed626691ec6620285a4b711623bc6776d702ce1637`). The diagnostic used Rust 1.94.1 and an unoptimized Linux daemon. The Messaging queue, clean B and grantee readback, optimized cost and fresh qualification remain open.

**Replacement-owner readback diagnostic (2026-12-01, Node `d86c3e6da`).** On the same Linux build, fresh B restored the exact repaired Vault and the historical owner catalog, authenticated with its own generation-three device, and recovered the original 1140 bytes through scoped version listing and exact GET. The old device could not read the recording before or after the provider restart, while its original validity interval still held. The operator supplied the known recording selector. The provider operator performed the exact-head reserve rearm and manually enrolled the two public device descriptors. The private acceptance archive holds `fed-crypto/p104-m2-isolated-host-diagnostic/evidence/clean-b-assisted-manifest.json` (SHA-256 `65c2a980b0543307e902e50c4bf7bb527e4a6e0c2df98fca140889d6eff955c2`). Owner-driven descriptor enrollment, selector discovery, the grantee and stale-grant controls, the actual Messaging queue, the optimized budget and fresh qualification remain open.

**Replacement readback regression (2026-12-01, Node `ac2869a45`).** The ordinary Agora process accepted new device descriptors carried by the dual-owner request and opened the accepted recording after a provider restart. The clean-profile CLI campaign with selector discovery, the grantee and stale-grant controls, the actual Messaging queue, the optimized budget and fresh qualification remain open.

**Clean owner recovery diagnostic (2026-12-01, Node `5068b1e31`).** With A stopped, B found the selector through the ordinary `list-recordings` CLI while the remote provider was stopped. After its separately verified device succession and a provider restart, B used that same selector for private LIST and exact GET and recovered all 1140 canonical bytes to a separate private file. The recording entered the host through a diagnostic caller with the current Messaging module credential. This Linux dev diagnostic used Rust 1.94.1. Sixteen focused native cases passed on Rust 1.88. The private archive holds `fed-crypto/p104-m2-recording-catalog/evidence/clean-b-owner-manifest.json` (SHA-256 `5065235ffaee94603e42391484a678c232697a20cd7f9aedc99ea8adaa61e624`).

**Independent grantee recovery diagnostic (2026-12-01, Node `5068b1e31`).** The owner stored one recording with an owner wrap and an independently authorized additional wrap. A separate read-only grantee outside the conversation had no local selector and could not open the recording until it imported the sealed pointer. The ordinary CLI reopened the exact grant on retry and returned the same capsule bytes. After the original grantee published its private catalog, a clean replacement cut the old delegation, repaired the selected snapshot, and enrolled two new device keys at generation three. Following an Agora restart with an unchanged bootstrap registry, it discovered the selector through the recovered catalog and opened the original 1140 bytes. The old device was refused within the validity interval of its previous delegation. The grantee used its own line, provider pin and partition and obtained source authority context through controlled exchange. The private archive holds `fed-crypto/p104-m2-grantee-device/evidence/grantee-replacement-manifest.json` (SHA-256 `141fc372cc94d7cc5fdc83e9a71994794147d6625b68407b490ce96094ee8704`).

**Supervised Messaging diagnostic (2026-12-01, Node `b793dccd3`).** A ready host-configured Messaging worker received 403 before preparation because the channel checked independent package admission. The two recording calls now reuse the exact current launch and session proof for the configured executor, with the existing signed package guard for independently registered instances. Sensorium's caller proof explicitly admits its three existing operations. The ordinary worker reopened its previous queue item, settled it and recorded a fresh signed test message at the remote Agora. The stopped profile recovered the exact 1161 canonical bytes. With the isolated federation pin withheld, Messaging still accepted the message and the worker staged no recording and marked no possible external effect. Rust 1.88 passed 27 focused cases across the registry, worker and daemon. The private archive holds `fed-crypto/p104-m2-messaging-channel/channel-diagnostic-manifest.json` (SHA-256 `6a4e538cd858af1a29e4b0efdfdbeb35e0f55b269d3ce56ed8e747dd448a4b57`). The Linux diagnostic used the real Messaging acceptor and the supervised worker.

**Ambiguous real PUT diagnostic (2026-12-01, Node `b793dccd3`).** Two runs used the normal supervised worker and the independent private Agora process. In each run an independent SQLite read observed the exact committed entry before a TLS relay withheld the first response record. The worker retained the original exact preparation with a possible effect. The same provider row survived restart. The restarted worker fetched and acknowledged the exact existing version. The largest client transmission during reconciliation was 14277 encrypted bytes, below either original PUT body of 53232 or 53260 bytes. Each run returned the original canonical message bytes. In one run the operator withheld the isolated profile pin during reconciliation. The old recording settled, while a new accepted message staged no recording and marked no possible effect. A harness retry showed that a local attempt counter can advance during channel startup without a second provider PUT body. Rust 1.88 passed four focused cases including retained exact bytes across rotation in the component fixture. Lean 4.19 checked RecordingDisclosure. The private archive holds `fed-crypto/p104-m2-ambiguous-put/ambiguous-put-manifest.json` (SHA-256 `0bbe36d3385434927c47e13113655f7bb09ab671b4b987661067e1f63a2a89f1`). Live-write adoption after loss, the full stale-device operation matrix, a combined run across real address rotation, the optimized cost gate and fresh qualification remain open.

**Current recipient selection (2026-11-30, Node `fd3bac30d`).** [S008](../60-solutions/008-agora/008-agora.md#current-recording-recipient-bindings) requires the same verified current binding path for preparation and rewrap. The process probe verifies the old wrap before prepublished succession, the distinct new CID at its effective time and the same new CID with a simulated rollback of the clock. It also checks partial grantee selection, the missing owner basis and category-5 refusal, then carries the prepared entry through ordinary PUT/GET. Rust 1.88 passed 253 tests across identity, Schema Gate, the Agora process and historical daemon custody with two existing explicit skips. Lean 4.19 checked both agreement models. The fixture supplies the protected basis and recipient decision. The private decision and index, dispatcher admission and clean-profile runtime campaign remain open.

**Protected write projection (2026-11-30, Node `dc1337ba0`).** Both prepare and rewrap use the scoped [S008 write projection](../60-solutions/008-agora/008-agora.md#current-recording-recipient-bindings). The ordinary Agora process fixture reopens the sealed state and uses the successor to rewrap the stored content. It recovers the original bytes with the rederived successor and refuses a stale prefix, damaged state, and duplicate recipient scope. Real profile capture and restore exclude the local state. Rust 1.88 passed 252 tests with two existing explicit skips, and both Lean agreement models passed. The fixture supplies current recipient authority. Private grant and index installation, Messaging dispatcher admission and clean-profile qualification remain open.

**Owner-signed forward roster (2026-11-30, Node `dcbc46d47`).** [S008](../60-solutions/008-agora/008-agora.md#forward-recording-recipient-policy) admits a closed complete roster by exact owner, provider, partition and thread. The writer seals the policy revision and selects only current signed grantees. An untouched scope defaults to the owner; after observing a roster, absence or a stale revision withholds preparation. The real Agora process fixture confirms exact storage before withdrawal, then exercises expiration, earlier withdrawal, restart-safe refusal of an older roster, exact reconciliation and the historical recipient read. Rust 1.88 passed 250 tests with one existing ignored fixture. Lean checked roster succession. The fixture supplies the signed policy and independent authority. Installation from provider-confirmed recovery, private index and prepared-intent custody, effect-time reauthorization and Messaging module ingress remain open.

**Exact intent and disclosure-time authority (2026-11-30, Node `4c8892b71`).** [S008](../60-solutions/008-agora/008-agora.md#exact-recording-disclosure) records the exact preparation reference, source and entry digests, policy revision and wrap slots privately before releasing ciphertext to the retry owner. Submit matches the retained intent before provider I/O and checks current signed roster and actual wrapped bindings on the authenticated PUT connection. The ordinary Agora process fixture refuses changed bytes and a late loss of authority before signing. A newer submit clock fences a cached witness. A fresh withdrawal blocks an unsent entry and remains effective against an older witness. An exact older acceptance still acknowledges the prior PUT. Rust 1.88 passed 250 tests with one existing explicit skip. Lean checked readback and disclosure ordering. The fixture supplies independent current authority. Provider-confirmed recovery installation, private index delivery and authenticated Messaging capability dispatch remain open.

**Historical owner recovery (2026-11-30, Node `2c8c99534`).** The [S008 historical catalog](../60-solutions/008-agora/008-agora.md#recoverable-owner-recordings) retains the owner slot only after exact first-version acceptance. The Agora process fixture forces a local custody failure after the PUT and reconciles by exact GET without another write. A new local profile installs the slot from a confirmed P059 capsule and uses a fresh passport after device cut to retrieve and open the original recording with its rederived key. Wrong participant, unreadable head and wrong key are refused. Rust 1.88 passed both process tests and 14 scoped daemon tests. Lean 4.19 checked the acknowledgment prerequisite. The fixture drives capsule installation explicitly. Capability dispatch, signed forward policy installation, grantee slot delivery, version selection and catalog retirement remain open.

**Scoped version selection (2026-11-30, Node `d018d9e44`).** The [S008 historical reader](../60-solutions/008-agora/008-agora.md#opening-visible-recording-chain) lists one artifact within the verified passport partition, checks the exact GET results against the catalog and opens the highest visible indexed wrap after verifying the complete anchored chain. The Agora process fixture reads v3 as the owner and v2 as an independently restored grantee with a surviving prefix grant. It refuses the wrong access partition and missing index before provider I/O. Rust 1.88 passed 5 scoped record tests, 27 Agora store tests, the daemon readback test and both process tests. Lean 4.19 checked readback equality and visibility change. The fixture supplies the per-version recipient slots. Signed distribution and recovery of those slots, the operator entry and the Messaging dispatcher remain open.

**Sealed grantee pointer (2026-11-30, Node `7098cb3ef`).** The [S008 pointer](../60-solutions/008-agora/008-agora.md#recording-read-pointer) requires exact positive provider acceptance before the ceremonial owner signs the private slot and seals it to the checked grantee recovery recipient. The real Agora process fixture retains those exact encrypted bytes before device loss, then uses a freshly issued grantee passport and the phrase to open v2 after restart. Wrong owner, partition, phrase, ciphertext and version commitment are refused. A retained pointer yields no recording after recall, and the positive-confirmation API refuses a recall command before I/O. Both process tests, 40 identity tests, 208 Schema Gate tests and the Lean grant/recall guards passed. The identity suite has one existing qualification-only ignored test. The fixture uses an explicit protected archive for the pointer. Normal distribution, P059 snapshot installation, the operator entry and Messaging dispatch remain open.

**Confirmed grantee snapshot (2026-11-30, Node `7477c2582`).** The [S008 historical projection](../60-solutions/008-agora/008-agora.md#recording-read-pointer) retains the exact pointer and checked Vault reference in the cumulative P059 snapshot. The ordinary exporter preserves them without a stored phrase. The Agora process fixture removes the original grantee profile after the provider confirms the snapshot. A clean profile authenticates the selected readback, installs the historical catalog, repairs the line and obtains its own successor passport after the provider restarts. It uses the recovered reference and signed slot to open v2. Exact retry is idempotent and changed capsule bytes, locator and partition are refused. The restored catalog alone cannot open a device session. Two process tests and 14 capsule tests passed on Rust 1.88. Lean 4.19 checked the existing grant and recall guards again. Operator admission and distribution, owner rewrap slot retention and Messaging dispatch remain open.

**Exact owner rewrap and successor slots (2026-11-30, Node `62da97595`).** The [S008 owner catalog](../60-solutions/008-agora/008-agora.md#recoverable-owner-recordings) retains exact accepted successor slots under the original content anchor. The component stages exact bytes for an independently approved predecessor and checks that approval again before disclosure. In the real Agora process a changed approval never signed a PUT. A local catalog failure after acceptance was reconciled by one exact GET without another PUT. The clean owner profile reconstructed the catalog from the confirmed P059 capsule, obtained a new passport after cut and restart, and selected version 2 without an injected slot. A subsequent accepted rewrap selected version 3. Agora refused version 65 and shares the reader limits for new entries. Rust 1.88 passed 374 Agora tests and 15 scoped daemon tests. Lean 4.19 checked the approval and exact readback laws, and 2,483 schema mirrors matched. The fixture supplies independent approval and drives catalog installation. Operator admission and distribution, reconciliation of a provider head outside the owner catalog, and authenticated Messaging dispatch remain open.

**Catalog installation in the owner repair (2026-11-30, Node `32318b7eb`).** The stopped-profile repair now verifies and persists the exact provider receipt before merging the approved base catalog from the accepted capsule. The repair probe loses the initial response, reopens the journal, rejects a different approval, and then forces a local catalog failure after exact receipt persistence. The next invocation merges the selected historical facts without another append. The test checks that the later base contributes no positive recording access facts. A separate proof test refuses a valid receipt for a different signed write carrying the same capsule bytes. Rust 1.88 passed 14 scoped daemon tests, 41 identity tests and both Agora process tests. One pre-existing independent Genesis writer test was ignored. Lean 4.19 checked the existing exact-acceptance and durable-custody laws, and 2,483 schema mirrors matched. The probe exercises the repair completion path with a pinned TLS fixture and the Agora process tests cover the existing reader. The complete operator entry, distribution and authenticated Messaging path remain open.

**Stopped-profile operator reader (2026-11-30, Node `6e388be6d`).** The [S008 command](../60-solutions/008-agora/008-agora.md#operator-recording-recovery) accepts closed owner and grant selectors, verifies the profile owner and mnemonic, and resolves a historical catalog entry under the current device passport. A nym seed comes from the exact locally confirmed repair and a retained retired seed remains usable with the historical annotation. The command uses the V2 decoder and writes original bytes to a new private file outside the profile. Rust 1.88 passed 16 daemon custody tests, a binary refusal before ordinary startup and both tests of the Agora provider process. The repair probe verified the accepted nym seed and refused a changed repair head. Lean 4.19 checked the recording and agreement models and 2,483 schema mirrors matched. The provider process probe covers the existing owner and grantee readers. The complete CLI run against an independent provider, recovered owner reference document, normal pointer distribution and authenticated Messaging dispatch remain open.

**Recoverable owner Vault reference (2026-11-30, Node `d2164be51`).** The [S008 owner-reference ingress](../60-solutions/008-agora/008-agora.md#operator-owner-reference) preserves the validated document under the exact provider and partition after a scoped owner passport and authenticated LIST. Against the normal Agora process, exact replay retained one value, a changed document conflicted, foreign scope and read-only access were refused, and the cut device lost the ability to reinstall it. The clean B catalog carried the original document unchanged from a confirmed P059 capsule. The new passport and recovered document opened version 2. Older owner anchors keep their read path. Rust 1.88 passed both provider process tests, 16 custody tests and the binary test covering both private CLI request refusals. Lean 4.19 checked RecordingDisclosure and RecoveryLine, and 2,483 schema mirrors matched. The full positive CLI campaign against an independent provider, normal pointer distribution, and authenticated Messaging dispatch remain open.

**Controlled pointer import (2026-11-30, Node `34ad7c9fe`).** The [S008 import](../60-solutions/008-agora/008-agora.md#operator-pointer-import) reads the original encrypted attachment and a separate private operator request. It checks the adopted provider, source line and signing descriptor, grantee reference, artifact and exact grant stamp before retaining the original bytes. The daemon test imports under a prepared pin before device confirmation, refuses different stamps and non-private files, and packages the same ciphertext for P059 recovery. The Agora process refuses a foreign line and resealed conflicting capsule, then carries the exact import through cut, restart, the new grantee passport and version 2 readback. Rust 1.88 passed 16 custody tests, both Agora process tests and the binary test of malformed CLI requests. Lean 4.19 checked RecordingDisclosure and 2,483 schema mirrors matched.

**Grant readback (2026-11-30, Node `638121fbb`).** Identity and the pinned TLS client now verify a fresh read-only inspection against the exact earlier signed grant. The focused signed-time and private Agora process tests cover elapsed submission deadline, missing or different fact, revocation, replacement and the current exact fact.

**Owner handoff (2026-12-01, Node `24c019398`).** The stopped-profile [owner command](../60-solutions/008-agora/008-agora.md#operator-pointer-share) stages the exact signed grant and grantee wrap for a verified accepted entry. A fresh provider observation precedes new disclosure. The local journal commits the first sealed capsule before private output and recovers its exact bytes on retry. Revocation blocks further output while the same previously exported file can still be acknowledged.

**Exact host preparation (2026-12-01, Node `de2d6a367`).** The sealed writer projection now returns the same retained preparation after reopen, equivalent JSON encoding and address-key rotation. An active artifact rejects a different signed source. Withdrawal refuses re-disclosure. The owner journal releases the extra encrypted bytes after exact provider acceptance and durable historical indexing, while the exact Messaging copy still supports reconciliation.

**Authenticated submit readback (2026-12-01, Node `0a08444cb`).** The host-local Messaging route resolves the exact preparation in the current owner's private catalog and requests a fresh scoped passport from the pinned provider. Only an exact GET plus durable historical indexing returns stored. An unmatched preparation, an absent object or caller loss withholds the result, with no PUT from this route. The full independent-provider CLI campaign and live PREPARE and first disclosure remain open. Specify v2 for both the closed vault schema and the recording `vault/profile` pinned by `message-envelope.v1`. Wire the Messaging writer/retry worker, both Schema Gate boundaries, Agora PUT/GET and an authorized recipient reader. Freeze per-recipient KEM, §3.2 context, nonce and AEAD vectors for `x25519-mlkem768-hkdf-sha256+xchacha20-poly1305@v1`. Recover original bytes for two authorized recipients, refuse a substituted wrap, and check public metadata. Run the §3.2 local-recipient check through the authorized reader with the same opaque hint. Cover ambiguous PUT/restart, explicit non-recoverability of `dev-key-commitment`, and refusal of new writes using that wrap outside an isolated diagnostic profile. Admit a historical recoverable V1 read only after retained bytes and their exact KDF/AAD contract are available; a synthetic wrap is not historical evidence. See the [V1 evidence boundary](#p104-recording-v1-evidence). Bound recipients by the encoded host-capability request and Agora's `body_limit_for`.

**V2 codec checkpoint (2026-11-30, Node `5457b4a7c`).** The daemon codec seals exact payload bytes once, derives the opaque scoped address and wraps for independently selected X-Wing descriptors. The reader authenticates exact first and head digests and every predecessor before running KEM for the highest locally indexed slot. Normal Agora PUT/GET and restart preserved the exact fixture. The reconstructed participant opened the newest wrap and the nym opened its authorized preceding version. Both openings used owner-authorized retrieval at that checkpoint. The same hint and shared secret with a different expected CID refuses, as does a substituted wrap on the newest version. An undeclared recipient field fails Schema Gate before KEM. Python/libsodium reproduced the [golden bytes](../../schemas/golden/p104-agora-vault-recording.v2.json) and Rust opened them with the Appendix C X-Wing seed. Rust 1.88 passed 345 tests. Messaging outbox, current binding selection at the custody boundary, private slot distribution, the signed recording profile, v1 recovery and full host-capability bounds remain open.

**Private grantee retrieval (2026-11-30, Node `6a55bf283`).** [S008](../60-solutions/008-agora/008-agora.md#private-vault-grants) defines a source-owner-signed grant for one artifact and an exact version prefix. The real Agora process admitted a separate read-only line, refused the wrong digest and a delegate-signed act, and returned the original receipt on exact retry. After restart the independent recipient used its own passport to retrieve the first version and opened the original bytes with its phrase-derived key and fixture slot. The other artifact and the ungranted successor version were unavailable. Recall suppressed both LIST and GET under an unexpired passport. A subsequent grant could only follow the recall stamp. After a separate grantee cut and provider restart the old passport still failed. A freshly reconstructed ceremonial owner installed new grantee device keys and obtained a new passport for the surviving grant. A v5-to-v6 SQLite test proved expiry and recall cannot expose the older grant. The final Rust 1.88 run passed 513 tests with one existing writer fixture ignored. Lean 4.19 checked separate cut and recall, and 2,477 schema mirrors matched. The fixture injects slot anchors directly and the stopped operator provisions the independent partition. Private encrypted index distribution, fresh-profile local installation and the complete Messaging path remain open.

**Prepared Messaging retry (2026-11-30, Node `c50e3e9e6`).** [S027](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#vault-recording-retry) owns the signed V2 profile and closed preparation and submit controls. Accepted inbound or exact outbound admission enqueues one job. SQLite retains the ciphertext and decision before a submit, then persists a possible effect before the transport call. The HTTP fixture loses the reply, reopens Messaging, observes a later policy refusal and mismatched digest, and settles only on matching positive readback. The original bytes and decision survive every step. Restored jobs are history-only. Expiry releases the retry payload and retains evidence of the possible effect. The encoded-size probe accepts the 176 KiB raw entry boundary and refuses the next byte. Rust 1.88 passed 463 tests across Messaging, protocol and Schema Gate. Lean 4.19 checked the exact-effect and restore laws and 2,481 schema mirrors matched. The test substitutes the daemon-owned capability responses. Production capability handlers, current binding selection, private index distribution, remote provider qualification and legacy recoverable V1 stay open.

**Checked recording provider client (2026-11-30, Node `5591bb1b5`).** [S008](../60-solutions/008-agora/008-agora.md#private-recording-client) binds an imported private Vault reference to the enrolled provider and renews the passport with the separate device delegate from its sealed record. The client matches the signed operation to the request, checks each response against the exact selector and verifies a GET attachment against its digest. The normal Agora process accepts an exact first disclosure and returns the original acceptance to a later GET-based reconciliation. A different stored digest, a wrong kind and a policy change before signing cannot produce a PUT. A separate pinned TLS dispatch returns malformed readback and the transport preserves the unknown outcome. The sealed-device test exercises a fixture grant and refuses a different provider. Rust 1.88 passed 515 tests across Agora, identity and Schema Gate with one existing writer test ignored, plus the focused daemon custody test. The process probe reran after the kind check. The production capability still needs the private decision and index, dispatcher admission, and the fresh-profile end-to-end gate. S027/Messaging producer, S008 store and recipient custody owners

## Implementation Tracker

The [joined campaign](#p104-joined-order) used the accepted ordinary
P104-028 baseline and pinned family limits. All twelve cells, including
N10/J10, passed timing and I/O checks on the isolated Linux build.
Repeat the matrix on the cutover build under P104-013.

P104-009 records a superseded decision.
Closing an implementation row requires its stated evidence.

| ID | Task | Status | Depends on | Acceptance / owners |
| --- | --- | --- | --- | --- |
| P104-001 | Inventory deployed crypto uses and their migration owners | done (2026-11-29, inventory baseline) | — | For each wire family identify producer, reader, algorithm field or implicit choice, preimage/KDF, key source, custody, retention and wave. For every NFC use trace direct selections, helper callers and non-Rust equivalents. Classify each operation per §4. Link each live signed or wire use to an owned migration and wave, with dated permission for any continuing legacy writes. Record the retained verification path for historical uses, the persistence/rebuild cost for local-only digests, and the admission rule for validation-only comparisons. Compare canonical schemas and mirrored families with Rust/Python dispatch and actual writer defaults. Include plain vs wrapped Ed25519, Agora commitments, P013 key offers, sealed nym exchanges and the TLS endpoints of §7.5. A new or unmapped supported suite fails the inventory comparison; an allowed but unwritten profile is labelled as such. Record a migration row or explicit owner, exposure and revisit condition for each uncovered family. Identify vector sources and check regulatory dates against IR 8547. **Evidence (2026-11-29).** The start gate is recorded in Node `b0fde93be` and the checked exporter in `c8ac8ccf17b3`. Node `7249b6433` maps 35 reader/writer families, custody, retention, projection and migration ownership. The [use audit](node:docs/development/CRYPTO-USE-AUDIT.md) records direct NFC selections, wrapper consumers, the Python equivalents and the replay implications. The pinned Rust 1.88 run found 134 Node source selector lines and 146 schema candidates, including 140 byte-identical canonical matches. It records six differences with owners and checks four active writer defaults against their admitted schema choices. Rust and Python descriptor dispatch agree. The controls refuse an unknown suite and a wrong use. Seven query tests and all 2,400 declared mirror pairs pass. P104-022 owns the active Agora v1 optional field discrepancy. This baseline records the current legacy exposure. Each rollout owner dates any permission to continue legacy writes and the live cutoff under R6 before activating the new contract. Historical readers retain their original signed bytes and authority rules. P104-011 owns convergence and end-of-support evidence. Node crypto and family owners |
| P104-002 | Hybrid TLS by construction | done (2026-11-29, hybrid baseline) | — | [Agora and Matrix transport regressions](#p104-merge-review-1212). Node `0646f31d556a` carries the approved local reqwest 0.12.28 patch. Rust 1.88 observed group, cipher, protocol and handshake kind on both HTTPS responses over one pooled connection and matched them to the server for X25519MLKEM768 and X25519. The 0.13.2 lock entry is identical. The fresh http-runtime run passed 16 tests. Node `d42158ab43148` gives both native Peer WSS endpoints the explicit AWS-LC TLS 1.3 profile and checks the same negotiation values on both live carrier transcripts. A classical-only handshake fails before the protected hello guard. The fresh network and policy run passed 29 tests. Node `12e6b3df7` wires the external HTTPS profile into Matrix, bounded fetch and attestation webhooks. The fresh Rust 1.88 run passed 138 tests, including classical X25519 through the ordinary fetch entry, redirect refusal, two CONNECT-tunneled HTTP/2 replies matched to the origin TLS state, and full versus resumed TLS on separate sockets. Response admission refuses absent evidence. Node `74170abac` requires TLS 1.3 and X25519MLKEM768 at the Room WSS clients, the two rustls evidence terminators, the Caddy template and Agora CLI. The fresh run passed 38 Rust tests and a separate-process Room publication. Caddy 2.11.9 negotiated the hybrid group and forwarded the request. A classical-only client failed before a backend request. The broader P070 Phase 6A and 6B diagnostics reached protected application admission, then failed at the Sensorium host-projection and schema boundaries respectively. Node `f3d179e17` applies source-specific profiles to Seed Directory reads, publishes and periodic refresh. Federation HTTPS is hybrid-only. Configured external HTTPS may use X25519. The pinned-leaf check runs in WebPKI verification before HTTP dispatch. Both async and blocking clients refuse a wrong pin without server-side HTTP bytes. A redirect to another origin never opens the destination connection. The fresh run passed 17 Rust tests and the ordinary daemon binary check. Node `1c6fa8d66` installs AWS-LC before the shipped process clients are built and rejects a previously claimed process provider. Two ordinary daemons connected in separate cold HTTPS-first and peer-first trials. Both endpoint traces agree on X25519MLKEM768, TLS 1.3, AES-256-GCM and a full handshake. The cold HTTPS probe reached the TLS certificate boundary and rejected its untrusted leaf before HTTP. A separate external route run supplies successful X25519 fallback. The ordinary listener refused the classical-only client in TLS. The fresh pass includes 97 Rust and 10 Python tests, Cargo checks on eight process targets, and normal/build graphs. At that checkpoint some graphs still compiled the shared reqwest 0.12 ring fallback. The audited processes selected AWS-LC before reaching it. The [branch review](#fed-crypto-review-20261129) removed the reqwest 0.12 ring fallback from the workspace feature graph and exercised source rotation and refusal of remote plaintext. The [2026-11-29 follow-up](#fed-crypto-followup-20261129) exercised pooled node-candidate reads, publication conflicts and explicit admission of local grant status endpoints. Tauri’s unmodified reqwest 0.13.2 is target-specific on iOS/Android for dev-mobile HTTP. SMTP uses the process provider with group observation deferred. P104-015 owns durable floors, the full cipher and private mTLS policy. In each executable that constructs TLS clients or listeners, establish the intended provider before first use and surface an incompatible process default. Replace the ignored installation result in `network`. At client construction apply the route profile before a request goes out. A permitted external fallback is offered in the same TLS 1.3 handshake. Observe group, cipher suite, protocol and handshake kind on the response's actual TLS connection. Move Seed Directory certificate pins into the connection verifier. Inventory external SMTP under attestation-service as group unobserved, with provider audit now and negotiation observation when SMTP inherits the profile or the transport exposes that evidence before AUTH. Audit normal Cargo feature edges, including reqwest `rustls-tls` and the explicit rustls `ring` feature in `bounded-http-fetch-host`. Verify that no shipped executable enables `ring` as its rustls provider. In separate fresh processes, exercise HTTPS-first and peer-first, both WSS endpoints and the Room and HTTPS routes in the implementation map. Observe the negotiated group on the actual connection; refuse a classical-only Orbiplex route, and record a permitted classical external fallback. Composition roots and TLS termination owners |
| P104-003 | Implement and qualify X-Wing for `x25519-mlkem768@v1` | done (2026-11-29, L0) | P104-001 (start slice); OQ8 backend ADR | Implement the accepted private L0 sender on Rust 1.88. The provider migration landed in Node `662844a4fa56`. The Node `c867cd11d` implementation and qualification for this row are recorded in [§3.1](#xwing-freeze). P104-008 still owns ordinary role recovery before suite freeze. The [Rust 1.88 regression and interoperability results](#xwing-freeze) cover the existing Node paths and diagnostic X-Wing adapter. Repeat the KEM tests through the production Node entry points. Count one recipient DH and one combiner call on success. Exercise the §3.1 Wycheproof low-order and noncanonical controls on both KEM paths. For each sender low-order case require one recipient DH, zero combiner calls and `kem-malformed`. Check the actual X25519 result in constant time before combining on both paths. Reproduce the full bytes, exchange fresh ciphertexts and repeat decapsulation after reloading the 32-byte seed. Verify malformed inputs and the §3.2 cross-reader AEAD vector. Run the [shared envelope matrix and fixed-AAD control](#envelope-implicit-rejection) with Appendix C's first vector. Match the expected fallback hybrid secret and all four decapsulation/HKDF/AEAD call counts. Both single-bit mutations must return the same public `content-auth-failed`. When integrating the production sender and receiver, verify that the daemon still resolves one `x25519-dalek 3.0.0` and repeat the legacy vectors. Review the ML-KEM pin, cross-check the component with `aws-lc-rs` and retain FIPS 203, RFC 7748 and legacy X25519/KDF vectors. Publish the primitive evidence for P104-008. **2026-11-29 scope correction.** The retained L0 result closes X-Wing byte interoperability. P104-027 carries the outstanding FIPS 203 KAT and reproducible AWS-LC component cross-check before the corresponding envelope-suite freeze. **2026-11-29 follow-up.** The [retained component and X-Wing results](#mlkem-component-qualification) discharge the transferred criteria. Node crypto owner |
| P104-012 | Composite signature mechanism | done (2026-11-29, L0) | P104-001 (start slice); OQ8 backend ADR | Implement §7.2 as a byte-oriented operation in `crypto` with a supplied 68-byte signing CID. Use the caller's family preimage and a fixed expected CID in the primitive vectors. Wire local key selection and descriptor verification through P104-020 and the signer backend once P104-016 supplies the descriptor; keep legacy raw and `apply_domain_wrap` algorithms verifiable. Qualify the component backends (OQ8) with seed/public vectors, Rust–Python cross-verification and refusal of a changed CID, domain, component or signature length. Keep reserved-domain refusals on the generic signer. Crypto and P037 owners |
| P104-016 | Key descriptor contract | done (2026-11-29, public contract) | P104-003; P104-012 | Rust checkpoint (2026-11-29, Node `f4ed677ba15c`) admits V1–V4 through both delivery profiles, exercises malformed components at their own CIDs, and checks the exact X-Wing SPKI mapping. The fresh Rust 1.88 run passed 600 tests across the touched crates and standalone helper. The cross-reader checkpoint (Node `e8df0447721b`) exercised V1–V4, the 13 identifier refusals, the two input profiles and a shared set of 16 component mutations at their own CIDs. The second run covered the same 597 workspace tests and 35 ceremony Python tests. The first count of 600 also included three standalone helper tests. The Python suite covered the ceremony reader, including the normal descriptor command. Node `d4537b62aa73` closes the DID outcome checks. Both readers reproduce the two signing DID documents and refuse V3 and V4 as signing subjects under both delivery profiles. P108 v1.0 is frozen locally. The [branch review](#fed-crypto-review-20261129) reproduced the frozen bytes and exercised the enrollment schema reference. Freeze the two-field schema, four-entry registry and both delivery profiles of §7.6. Match the four entries' component bytes, JCS blocks, CIDs and DID results in Rust and Python. Exercise signing-versus-envelope use refusals with matching CIDs. Session additions and equal-layout envelope-versus-session controls belong to P104-007/026. For [MLKEM1024-P384](#mlkem1024-p384), start from the published 1,665-byte `p384-key-agreement-descriptor.public-key-hex` in P108 V4. Decode the 1,568-byte ML-KEM key followed by the 97-byte SEC1 point and reproduce the canonical block and agreement CID. Check the expected-CID mismatch for a component swap and the DID refusal `NOT_A_SIGNING_KEY`. Supply V4's agreement CID to P104-004 and P104-025. P104-025 checks seed-to-public-key parity, signer integration and recovery. Reuse `json-utils` strict parsing and `canonical-json` JcsV1. Validate use, component order and lengths, and the FIPS 203 encapsulation-key check. Share §7.6 / P108 §4.5 positive and negative vectors across Rust and Python. At a matching descriptor CID, reject Ed448 identity, other small-order and mixed-order points in the signing reader. Through both §7.6 delivery profiles, accept P108 V3 at its published CID and refuse the same ML-KEM key and V3 X25519 share with bit 255 set at the alias's own CID. With that ML-KEM key, accept the canonical encoding of 4 and refuse p and p+4, each at its own CID. At the agreement reader, reject compressed P-384 points, infinity, coordinates outside the field and off-curve points. Verify descriptor → JCS → SHA-512 → CIDv1 (`raw`, `sha2-512`) → canonical `orbiplex:key:` text with Rust/Python vectors. Reject duplicate fields, invalid points, noncanonical base64url/varints and foreign codecs/hashes per §7.6. Test the explicit SPKI import mapping, including refusal to relabel RFC 10073 keys. Retain the historical Ed25519 reader and reject a descriptor alias for the same key (R4). Identity and crypto owners |
| P104-017 | `did:obx` method specification and resolver | done (2026-11-29, offline resolver) | P104-016; P108-003 | [P108](108-did-obx-method.md) holds the local v1.0 snapshot. Node `d4537b62aa73` supplies the Rust and ceremony CLI implementations. The fresh run includes V1–V4, match and refusal ordering, metadata, both pinned contexts, fragment handling and S1 against the checked key on both readers. The [branch review](#fed-crypto-review-20261129) exercised resolution and dereferencing failures in both readers against the dated DID Resolution result model. The [follow-up](#fed-crypto-followup-20261129) checked all three dereferencing diagnostics through the CLI. Live callers and cut-over remain owned by P104-013. Implement its parser and deterministic DID document generation. Reproduce the public descriptor, resolver and signature vectors from P108 in Rust and Python, including the SLH-DSA and ML-KEM public keys and signature S1 through the production readers. Test a supplied descriptor, a wrong CID, a key-agreement descriptor (`NOT_A_SIGNING_KEY`) and each refusal vector; a signing verification method requires all components. The public parser accepts a canonical CID without fetching or claiming live authority. Freeze syntax for P104-013; registration is P104-021. Identity owner |
| P104-021 | `did:obx` registration | todo | P104-017; P108-002; P108-003 | Open a pull request to `w3c/did-extensions` with P108's `registry-entry.json`, pointing at the publicly retrievable v1.0 snapshot after integration to main and with the authorized registrant's attestation, and record its link and outcome here. Attempted on its own timeline; it blocks no other row. Identity owner |
| P104-020 | Composite signed record profile | done (2026-11-29, Genesis fixture scope) | P104-012; P104-016 | Node `85f2d18c8750` publishes [the signed corpus](../../schemas/golden/p104-genesis-signatures.v1.json) and verifies enrollment at Schema Gate ingress. Rust 1.88 verifies fresh OpenSSL 3.6.4 enrollment, root and C1 records. The ordinary Python CLI verifies fresh Rust records using OpenSSL. The run pins both corpora, the toolchain and the tested tree. It checks exact preimages, binary CID context, same-CID dual roles, a user-suite C1 consent, wrong invitation or signer, class substitution, changed payload, missing components, duplicates and ASCII order under permutation. Root authorizers and C1 consents are reported separately. The [branch review](#fed-crypto-review-20261129) repeated the two-way exchange and checked the canonical family preimage before Guardian unlock. The P105 owner retains enrollment eligibility, roster and quorum. P105-005 and P105-014 own production pack and size evidence. |
| P104-004 | Key agreement and provider-backed recovery authority | in-progress (2026-12-18, [joined order](#p104-joined-order) checked) | P104-003; P104-016; P104-020 | [Twelve deployments](#p104-recovery-series) repaired at capacity and [S027 replacements](#p104-s027-device-pair) required new grants. The [predecessor stayed inactive](#p104-unpublished-revocation) even when the revocation was lost. [Provider changes](#p104-provider-succession) remain unsupported in v1. See [expired CAS](#p104-expired-publication), [publication after renewal](#p104-renewed-revocation), [durability](#p104-post-integration-review) and [role storage](#p104-role-storage-review). P037 and identity owners retain the [criteria and history](#p104-004-tracker-history). |
| P104-029 | Recovery provider quorum and reconfiguration | todo | P104-004 | Revisit when a second independent trust domain or higher availability is required. Specify authorized membership, threshold and transition between sets before allowing more than one provider. Model conflicting heads, replay across membership epochs, loss during handover and the overlap needed to preserve cuts and revocations. Qualify through both P059 readers with independent providers. P059 and S008 owners. |
| P104-030 | Recovery provider succession | todo | P104-004, P104-029 (shared transition model) | [Provider loss or retirement](#p104-provider-succession) triggers this work. Specify an owner-authorized move of one line, including an unavailable or untrusted old provider. Define the copied base, cutover, old line disposition, reissued delegations and grants, preserved cuts and revocations. Model interrupted handover in Lean before Rust. Qualify through both P059 readers with a stopped old provider and a fresh B. P059 and S008 owners. |
| P104-018 | Mailbox v2 security design | done (2026-12-02, isolated v2 design; runtime gates under P104-005) | — | **Software epoch custody (2026-12-01, Node `6c6007d0d`).** The S023 software backend persists a separately wrapped random X-Wing seed and flushes the terminal fence before deleting its wrapping authority. Four processes opened, retired, restarted and refused the retained capsule in a clean restored directory. An interrupted deletion resumed without the clock. A linked wrapping record refused deletion and kept retirement in force. Local wrapping records were observed absent at 15:14:10.533640 UTC on macOS and 15:14:17.132901010 UTC on Linux. The decisions used synthetic epoch time. These observations cover local records and do not establish physical, offline or backup erasure. Homebrew rustc 1.98 passed 93 AD plus 10 custody-fence tests on macOS, with a successful fresh process repeat. Rust 1.94.1 passed 11 custody tests on Linux. Lean checked 28 epoch and 25 retry traces. The acceptance workspace holds `fed-crypto/p104-mailbox-m3-software-keys/software-epoch-test-manifest.json` (SHA-256 `f8f49e92af3ca711963b43a134c7bb4849f368a75238aab03d57b4631a7b79f9`). Device provisioning, daemon worker integration, the deployed time source and deadline-backed erasure remain open. **Bounded Linux clock (2026-12-01, Node `5c946c38a`).** The [S023 adapter](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-bounded-linux-clock) separates the privileged chrony observer from the unprivileged reader. It checks upstream authentication status, reference freshness, boot identity and the combined UTC error budget. On macOS Homebrew rustc 1.98 passed 87 library tests. On Linux rustc 1.94.1 passed the same 87 tests. Both opt-in Linux cases passed separately with real processes and a synthetic chronyc report. An unauthenticated update published no replacement, and the same reader refused the remaining sample after expiry. Four Python parser tests and 28 Lean epoch traces passed. The acceptance workspace holds `fed-crypto/p104-mailbox-m3-clock/clock-test-manifest.json` (SHA-256 `0286edb117b8d9c76de8d042849201c3e0a2521a272e7340edf4dc713052615e`). Operational NTS time-source qualification, daemon worker composition and physical key erasure remain open. **Local receive fence (2026-12-01, Node `7b4813d39`).** The [S023 custody store](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-local-receive-fence) checks the exact signed pair, serializes key effects with a durable fence update, and retries authenticated retirement after restart. A second time sample can withhold opening after the write. A retired slot can resume erasure without a clock sample. Homebrew rustc 1.98 passed 84 AD host and 10 custody-fence tests on macOS. The daemon test made and restored a real portable profile cut without the device-local custody tree. Its first attempt inherited a separate model store from the shell. The same binary passed after that variable was removed. Lean checked 28 epoch and 25 retry traces, including four commit cases that also ran through the Rust filesystem boundary. The acceptance workspace holds `fed-crypto/p104-mailbox-m3-custody/receive-custody-test-manifest.json` (SHA-256 `7edde02e1975540f95fea1ba1d6eb15377d36e2d526a4888fb3b37bdaeaececd`). Device key backend, independently bounded runtime clock, erasure and worker integration remain open. **Bounded-time decision (2026-12-01, Node `f96e0ff38`).** The [S023 timing check](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-time-profile) selects using the lower bound and measures the original absolute work deadline from the upper bound. A receiver fence from a different signed epoch cannot authorize opening even when the CID and generation match. The receiver proposes a fence update before key use and refuses a missing or regressed live fence. Homebrew rustc 1.98 passed 79 AD host tests on macOS and repeated eight epoch cases on the clean revision. Lean checked 24 epoch and 25 retry traces, including 11 bounded-clock cases shared with Rust. The acceptance workspace holds `fed-crypto/p104-mailbox-m3-timing/timing-test-manifest.json` (SHA-256 `ab233740551c515b5e689e6300883f47dcde31b586b5c16a1121b69c51dd2ca4`). The runtime clock, serialized fence commit and worker effects remain open. **Signed epoch pair (2026-12-01, Node `3e54db34c`).** [S023](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#signed-mailbox-epoch-record) now defines the closed signed epoch and binds its exact agreement record, recipient, generation, timing and both retirement digests. The verifier reuses P104 readers and accepts immediate succession only across the exact boundary with fresh ML-KEM and X25519 components. On Rust 1.88, 420 library tests passed with three opt-in tests ignored. Both earlier wire vectors and a repeat of all five epoch cases passed. Lean reran 22 epoch and 25 retry traces. The runtime clock, key custody qualification and worker effects remain open. **Daemon admission (2026-12-01, Node `ad948b2bd`).** [S023](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#isolated-mailbox-signer-admission) has an explicit startup request bound to an active non-default root, a protected artifact pin and an already provisioned local node. Three trials through startup or its loader passed twice. A real portable cut excluded the valid source pin and roster. Restored bytes refused the requested admission, and the archive verifier rejected case aliases. Rust 1.88 passed 54 profile recovery tests, two opt-in probes stayed ignored, and all six shared fixture and identity custody regressions passed. The bounded clock source, epoch backend qualification and live v2 carrier and INAC checks remain open. **Isolated signer admission (2026-12-01, Node `d6285db5b`).** [S023](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#isolated-mailbox-signer-admission) defines the closed root-authorized roster, independent local byte pin, exact directed federation route and bounded window. The reader checks the designated sovereign subject and its existing threshold before selecting both P108 signing descriptors. Rust 1.88 passed 71 AD host tests and 208 Schema Gate tests, with four roster cases repeated. That run covered the AD library boundary. **Epoch custody (2026-12-01, Node `23203e0cc`).** [S023](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-epoch-custody-and-restore) records portable profile exclusion and two fresh macOS development trials. A retained CryptoKit representation reopened the original capsule on the same device. The permanently tagged key fixture could not be created in the development signing context. All 54 ordinary profile recovery tests passed on Rust 1.88 and two opt-in probes stayed ignored. A focused repeat confirmed the real cut, restore and case-alias refusal. The release-like persistent backend and timed erasure with the host shut down remain unqualified. **Signed retirement (2026-12-01, Node `84493173b`).** [S023's retry contract](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-retirement-and-bounded-retry) separates a retired key from durable evidence about INAC. Two closed schemas and a recipient-signed vector bind the existing attempt, fresh challenge and exact current successor. All 25 Lean traces passed. Node reserves both mailbox domains. The WSS control and ordinary worker, clock authority, physical erasure and design acceptance remain open. **Wire profile (2026-12-01, Node `7c6f9ff16`).** The [S023 draft](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-wire-profile) defines one authenticated byte string for the direct and fragmented forms. The OpenSSL writer and Rust reader agreed on the candidate transcript. Both shapes preserved its exact bytes on pinned Synapse. Admission of the runtime reader and signed refusal, the clock source and erasure remain open. **Timing and live carrier (2026-12-01, Node `a341e88a8`).** [S023](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-time-profile) records the first candidate bounds, 22 shared Lean traces and the runtime comparison of stock Synapse with an explicit expiry policy. The runtime source of bounded time, backend erasure and S023 design acceptance remain open. **Epoch model (2026-12-01, Node `2d6074c99`).** [The S023 model](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-epoch-model) passed 13 shared traces for the future-effective write boundary, sender retry horizon, read grace, interrupted deletion, clock rollback and stale restore. An inverted expected result was rejected. The copy model keeps application refusal independent of cryptographic erasure. Production timings, the signed wire profile and qualified backend behaviour remain open. **Carrier baseline (2026-12-01).** The [S023 probe](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-carrier-baseline) confirms the 65,536-byte full canonical PDU cap of the pinned Synapse image and disabled event retention in the generated fixture configuration. The AD content limit and local retention have separate owners. The parser preflight preceded the separate live carrier probe. **Design acceptance (2026-12-02).** The [S023 decision](../60-solutions/023-artifact-delivery/023-artifact-delivery.md#mailbox-v2-design-decision) adopts random recipient epoch keys, E/W/T/R timing, a transferable composite sender proof over recipient and complete INAC-frame digest, exact direct/fragment bytes, bounded retirement retry and a device-local fence. It maps the signer, AD sealer/reader, custody, backup exclusion and INAC owners. The recipient-compromise exposure bound is conditional on destruction of every recoverable key copy; software custody promises best effort and reports observed deletion, not bounded forward secrecy. The Lean epoch model applies under its stated clock, storage and erasure assumptions. Operational time authority, a supported homeserver delivery minimum, deadline-backed physical/offline erasure, production node identity mapping and fresh two-daemon qualification remain P104-005/P104-013 gates. S023 and Node crypto owners |
| P104-019 | Capacity budget for composite-signed artifacts | todo | P104-020; P105-014 (signed fixtures); P105-006 (root admission) | Reconcile the [byte calculation](#root-pack-byte-budget) with P105-014's measured pack lengths for root-only, dual-role and mixed rosters. Qualify the [P105 boundary fixtures](105-swarm-genesis-founding-ceremony.md#pack-size-acceptance) through strict assembly and verification, non-bundled daemon startup, public archive recovery and startup of the restored profile. Require identical bytes and raw pin through acceptance, a size-specific refusal one byte over the limit, and preservation of the prior pack, version floor and recovery head. Retain separate depth and duplicate-member refusals. Check Schema Gate and any P025/AD carrier used, including reference resolution. Record supported composition and field bounds in P105/P107 under D24. Genesis and daemon owners. Count nested P024-014 and P076-050 records once in the signed draft. Use the [SJ10 composition](076-federation-identity-and-network-selector/service-evidence-integration.md#limits) to measure SE10 withdrawal reserve and replacement with P105-014 separately from P076-051 detached limits. Deliver whole-pack measurements for [RC10](105-swarm-genesis-founding-ceremony/root-pack-integration.md#budgets) on the full composition before D9, independently of other artifact families. |
| P104-028 | Online P059 custody and per-message cost | done (2026-12-10, isolated ordinary Agora custody and cost) | P104-008; P104-004 (private P059 custody tranche) | The [December 16 Linux series](#p104-recording-series) met both budgets. The [December 13 native retake](#p104-native-receive-retake) missed three warm limits. Node custody and first family owners retain the [criteria and history](#p104-028-tracker-history). |
| P104-005 | AD Matrix mailbox v2 | in-progress (2026-12-18, [series order](#p104-joined-order) checked, operational NTS open) | P104-003; P104-004; P104-018; P104-028 | [Twelve fresh rooms](#p104-mailbox-series) supplied 84 signed PDUs and 24 exact restart reads. The [stock room](#p104-stock-default-window) retained all five events through E + W (48 hours). Deployed retention and operational NTS remain open. S023, AD host and daemon signer owners retain the [criteria and history](#p104-005-tracker-history). |
| P104-006 | Agora vault key wrap v2 | in-progress (2026-12-18, [restoration times](#p104-joined-order) checked) | P104-003; P104-004; P104-028 | The [twelve deployments](#p104-recording-series) met both local budgets and the [25 writer cases](#p104-uninformed-writer) distinguish missing authority from missing evidence. [Both restored readers](#p104-s027-device-recording) opened the original recording after enrollment. S027, S008 and recipient custody owners retain the [criteria and history](#p104-006-tracker-history). |
| P104-032 | DB10 writer admission inventory | in-progress (2026-12-18) | P104-004, P104-006 | The [storage review](#p104-role-storage-review) records 69 direct opens, including 43 requiring owner review. Classify indirect admission and residual writers, test effective settings and refusal before effects, and keep the [inventory check](node:tools/check_sqlite_opens.py) current. Storage and host owners. |
| P104-031 | Story-010 strict V2 recording on B | todo | P104-006 (V2 authority and writer) | [Two-node smoke](#p104-strict-vault-smoke) with private V2 authority, exact remote readback and the V1 refusal. S027 and S008 owners. |
| P104-007 | Baseline peer session v2 (3DH X25519 and ML-KEM-768) | todo | P104-003; P104-004 | Start with a P014 schedule review covering static and ephemeral roles, ML-KEM direction, transcript, key confirmation and protection after later long-term key compromise. Qualify the reviewed baseline under P014. For any required static descriptor, publish an independent Rust/Python fixture and add the reviewed suite to P108 v1.x. Vector its derivation, public bytes and CID through generation and backup restore. Use a matching-CID equal-layout cross-family control when layouts coincide. Refuse envelope-key substitution, a reused static component at import, and a binding for another purpose. Freeze the signed hello/ack, selected profile and static suite, binding selection, ML-KEM direction and key confirmation after review of the 3DH/ML-KEM schedule. Update `protocol`, Schema Gate, `network` and the signer adapter together. Publish independently checked vectors for both peers covering the three ordered DH terms, ML-KEM contribution, signed transcript and confirmation, session ID and tx/rx keys. Exercise signed offers, observed direct-carrier groups and modified transcripts through the normal peer entries. Round-trip an encrypted session frame in both directions, cover a probe-only path and preserve v1 within its dated window. P104-013 owns the first composite-signed peer-message after identity cut-over. `network/tests/network_boundary.rs` and ordinary daemon/peer-runtime paths are acceptance entry points. P014, protocol, crypto and peer-runtime owners |
| P104-008 | PQ participant, nym and routing role keys | done (2026-11-29, historical role recovery) | P104-004 (private P059 custody tranche); P104-012 | **2026-11-30 [historical qualification](#p104-008-historical-review).** File recovery and live receipt use a harness-supplied decoder and an explicitly authorized test caller. The first live family owns operator ingress and a closed decoder registry. P104-028 gates production activation. **2026-11-29 qualification.** Node `fab950e03fc3` passed the [historical recovery campaign](#xwing-role-recovery-qualification). **2026-11-29 scoped derivation and renewal.** Node `796223f67` reproduces the three X-Wing descriptors against independent role vectors, checks same-key renewal and models terminal revocation and loss of history in Lean. The crypto and identity library run passed 77 tests with three external-peer skips. **2026-11-29 owner decision.** Test activation after restart with preserved durable history. On a clean profile, require a successful local read using the independently delivered original binding, refusal of live operations and refusal to issue or renew. P104-004 owns post-loss activation with the first live family. **2026-11-29 participant derivation.** Node `f878546c047b` reproduced the P059 packed seed, full X-Wing public descriptor block and CID for the historical 12-word fixture. The independent generator uses Python BIP39/HKDF and the pinned BoringSSL peer. The identity library passed 27 tests, with one unrelated peer test skipped. This checkpoint covers derivation. Signer authorization and opening a retained ciphertext after daemon restart require separate evidence. The Genesis derivation slice is qualified in Node `257028450743`. Rust 1.88 and Python agree on the full 32-, 57- and 96-byte expansions from synthetic BIP39 material. The Guardian path generates 24 words, restores the same public key and refuses the historical 12-word participant phrase. The 12-word participant still restores its original identifier. The fresh scoped run passed 88 Rust and 41 Python tests. Retain the pre-backup binding as the independent expected key. The operator-local read leaves an unknown handle recovery-only and remains available after a known revocation, with a trace annotation. Network receive and new writes check current authority separately. Pin §7.3 sources, salt, full versioned labels and output lengths. Reproduce P059's 32-byte packed participant X-Wing seed in Rust and an independent implementation. Restore the phrase and each applicable backed-up role through its ordinary reader. After restart verify the original public key, descriptor CID and successful opening of a pre-backup fixture. Refuse a wrong seed or missing material and an all-zero X25519 result on the restored signer path. Record the [role recovery evidence](#xwing-freeze) alongside P104-003's interoperability results before suite freeze. Preserve legacy derivation vectors, the 12-word participant import, 24-word Guardian derivation from 256 bits shared with P105-014 (R5), and refusal of 12 words for a Guardian. Exercise nym/routing vault export and import with bindings signed by the respective scope's identity. A restored participant, nym or routing role has its X-Wing binding only. Exercise node identity through profile archive restore. P059, vault and profile recovery owners |
| P104-013 | Identifier cut-over | todo | P104-007; P104-008; P104-016; P104-017; P104-020 | Cut the live consumers over together. Extend `participant-id-core`, scoped identity constructors, stored identities and versioned readers. Trace today's `network::sign_signal_marker_envelope_v1`, peer-message and advertisement sign/verify pairs. Exercise their composite profiles over a real v2 peer session through the first authorized application message at the remote consumer. Keep v1 fixtures on their own wire profiles. Check carried descriptors in root packs and in contract fixtures for decision bundles, accession and enrollment. The receiving owners demonstrate their live readers at P104-011. Exercise mixed-suite `node-succession.v2` under R4 through the P014 prepare, operator import and accept paths, including persisted v1 decisions, expiry, cutoff and separate endpoint evidence/pins. Exercise P025 retrieval of immutable descriptors and the R7 family defaults for missing, conflicting, older and revoked status, including replay after restart. Keep P059 nym and routing identifiers in separate distribution scopes. Qualify controlled delivery, offline retry and [correspondent adoption of P059 revocations](#correspondent-adoption-receipt) through live write selection after restart. With the cut-over identifiers and independently admitted provider and peers, rerun the [joined Agora owner and grantee recovery](#p104-optimized-stock-recovery) and the [installed Matrix cutoff and restart cases](#p104-mailbox-installed-before-first-put). Run the [offline carrier replay](#p104-mailbox-offline-pdu-replay) against the new event set and retain exact artifact readback and the zero-effect refusals. Repeat the [profile comparison](#p104-profile-comparison) with the [same-build checker](node:tools/acceptance/fed-crypto/profile_comparison.py) using the independently pinned candidate daemon digest and `--joined-root-digest` for the [shared pack and directory](#p104-joined-federation). Repeat the [full replacement matrix](#p104-replacement-matrix) with new [driver and index pins](#p104-joined-order). Repeat the [paired replay](#p104-paired-replay) over the new diagnostic and fresh collections with the candidate build and new signature profile. Recheck the [four sends and their order](#p104-joined-event-order) in each isolated room. Coordinate with P014, P034, P025 and identity owners. With P014 and P025-013 check live registration, rejection and withdrawal of the exact composite service scope. Supply signed advertisement inputs for SJ01 independently of live qualification. Check [private F2F cutover](#f2f-cutover) with pending V1 work. Refuse legacy admission even when P024-F2F-002 is unavailable. |
| P104-014 | Key-agreement policy levels | todo | P104-002; P104-004; P104-007 | The host resolves controlled-node declarations and federation floors for the authenticated subject and surface. Supply the agreed minimum to transport/session selection. Test `default`, `prefer-cat5` and `require-cat5` with both suite bindings present, missing category-5 support, a concurrent raised floor and a reconnect. With two valid node bindings, verify that the policy selects the stronger native offer under `prefer-cat5` and `require-cat5`. An unavailable required TLS group makes the listener policy unsatisfiable. A 768 result under the required minimum yields `kem-policy-unsatisfied`. Exercise refusal before protected traffic at P104-007 peer admission. P104-015 and P104-026 qualify successful category-5 TLS and session exchanges on their own paths. Host policy and peer admission owners |
| P104-027 | Retain independent ML-KEM component evidence | done (2026-11-29, component qualification) | P104-001 (start slice); OQ8 backend ADR | For each deployed parameter set, pin the NIST ACVP FIPS 203 test source, revision, file digest and applicable redistribution terms. Exercise key generation, encapsulation, decapsulation and implicit rejection against the expected bytes. Retain the RustCrypto ↔ AWS-LC component harness, locked versions, commands and fresh two-way exchanges. Record limitations of provider APIs and distinguish test-vector agreement from module certification. The 768 result gates §3.1, the 1024 result gates §3.3. The [2026-11-29 branch review](#fed-crypto-review-20261129) archived and repeated the existing 768 diagnostic. **2026-11-29 acceptance.** The [component campaign](#mlkem-component-qualification) qualified both parameter sets independently of native hybrid integration, with 80/80 ACVP cases per set and four fresh peer exchanges. Descriptor bytes and CIDs remain available under P104-016. Node crypto owner |
| P104-025 | Native MLKEM1024-P384 primitive, signer and recovery | todo | P104-001 (L0); P104-004 and P104-016 (integration) | The RustCrypto prototype (`ml-kem 0.3.4`, `p384 0.14.0`) ↔ `@noble/post-quantum 0.7.1` passed 10/10 CFRG B.3 vectors, P108 V4 and two-way decapsulation. Start L0 vectors after P104-001. Use P104-004 and P104-016 for integrated qualification. Repeat through Node on Rust 1.88 with the [§3.3 pins and acceptance cases](#mlkem1024-p384). Match complete PQ-first `pk`, `ct` and the CG `ss` for B.3 and V4 (seed `00..1f`, coins `00..4f`), then exchange fresh ciphertexts. Derive the V4 descriptor CID from the regenerated public key and match P104-016's public fixture. Exercise the accepted private L0 adapter through encapsulation and decapsulation. Apply the [scalar and SEC1 regressions](#p384-adapter-regressions). Decode each new scalar and admitted point once, match the full secrets for `x = 0` and `x = 2`, and count one peer ECDH and one CG call per success, zero of each on scalar or SEC1 refusal. Run the [shared envelope matrix and fixed-AAD control](#envelope-implicit-rejection) with P108 V4. Match the expected fallback hybrid secret and all four decapsulation/HKDF/AEAD call counts. Both single-bit mutations must return the same public `content-auth-failed`. Exercise correct and refused operations through the P104-004 signer. Restore the packed node agreement seed through the ordinary backup reader, reproduce the same public key and CID, and open a pre-backup envelope through §3.2. Native freeze requires this evidence, P104-016's PQ-first descriptor and P104-027's ML-KEM-1024 component result. Node crypto, signer and profile recovery owners |
| P104-026 | Category-5 peer session v2 | todo | P104-007; P104-014; P104-025 (P-384/ML-KEM components and signer support) | Start with a category-5 P014 schedule review covering static and ephemeral roles, ML-KEM direction, transcript, key confirmation and protection after later long-term key compromise. Qualify the reviewed category-5 profile under P014. For any required static descriptor, publish an independent Rust/Python fixture and add the reviewed suite to P108 v1.x. Vector its derivation and recovered CID. Use a matching-CID equal-layout cross-family control when layouts coincide. Exercise scalar rejection during provisioning and restore. Refuse envelope-key substitution, component reuse at import and wrong-purpose bindings. Reuse the P104-007 handshake and the validated P-384 and ML-KEM components from P104-025. Specify the static and ephemeral key roles, three DH terms and their order, encapsulation direction, signed suite offers, selected suite and agreement key references, transcript and key confirmation. Review the session schedule independently of §3.3 and publish cross-implementation vectors of both peers’ ordered DH terms, ML-KEM contribution, transcript, confirmation, session ID and directional keys. Through the signer and both peer entry points, exchange encrypted frames in both directions and reject a changed key reference, share, selected suite or transcript. Under a required category-5 session floor, a 768-only offer refuses before any session is admitted. Qualify the session on an admitted carrier under its own floor. P014, protocol, crypto, signer and peer-runtime owners |
| P104-015 | TLS profiles | todo | P104-002; P104-013; P104-014 | Apply §7.5 at each actual terminator: TLS 1.3 on peer links, zero early data, profile-specific group, certificate authentication and AEAD, including the external-only fallback. On both peer paths verify the durable profile pin at admission and retain independent endpoint-certificate checks. Exercise restart, a stronger concurrent pin and a resumed connection with insufficient evidence. For private mTLS, provision separate client and server credentials, require both identities and test wrong or missing client credentials. `private-cat5` stays unavailable until the required group, ML-DSA-87 handshake and trust path work end to end. While the group is unavailable, verify refusal at startup for a TLS listener that requires category 5. Qualifying the group requires a real TLS connection in RFC 10024 P-384-first order. Check negotiated properties and no protected traffic on refusal, with the peer-admission model traces. Network, termination and host persistence owners |
| P104-009 | ~~Composite signature profile~~ | superseded | P104-001 | Replaced on 2026-11-29 by P104-012: no external gate; suites as in §7 instead of ML-DSA-65 + Ed25519 with an SLH-DSA co-signature |
| P104-010 | Contact PSI exposure bound | todo | — | Document what a recorder obtains from PSI evaluate and subsequent token lookup. Exercise both HTTP routes against the sidecar, verify live elements and tokens are absent from retained bodies, logs and exports on success and refusal, and specify limits for any retained metadata that Orbiplex controls. Link the P058-028 / S025 result for paired audit rows, expiry, restart and restore when available. Keep that acceptance open until exercised. P058-027 owns candidate completeness. PQ PSI remains research. S025 owner |
| P104-022 | Version Agora and Seed Directory query attestations | todo | P104-001; P104-020; P104-013 | The P104-001 audit found that Orbidocs v1 declares optional `query/filter/include-flagged` while the active Node writer and Schema Gate project neither that member nor its digest contribution. Resolve the v1 readback contract before making a v2 compatibility claim. Publish and mirror the [§4.1](#query-attestation-digests) v2 schemas. Exercise Schema Gate, live producers and an independent reader. Pin both projections and digests, including NFC/NFD pairs, insignificant JSON layout, Agora page filtering and ID order. Check 64-byte SHA-512, canonical base64url, v2 references and refusal of mismatched metadata or v1 downgrade. Through the v2 Seed Directory selector verify both signature components and the expected directory on the signed response. Refuse a wrong signer, changed digest or partial proof. Verify archived v1 results, signatures and references. Preserve v1 record ID/signature vectors. S008/P035 and S031/P054 owners Use P054-14 / SE06 for a signed directory answer on both aliases. Match the node descriptor from the P024-014 passport. Supply signed v2 inputs for SJ06 independently of P104-013 live tests. |
| P104-023 | Migrate Agora record addresses and author signatures to JcsV1 | todo | P104-001; P104-020; P104-013; P104-024 | Publish the [§4.2](#agora-record-canonicalization) v2 schema and independent vectors. Check both projections for `record/policy`, envelope and resource-reference extensions, nested content and nym proof, and each exclusion. Pin equal v1 and distinct v2 preimages and IDs for NFC/NFD inputs. Exercise the composite signer and expected-author verifier through sign, admit, store, fetch and replay. With covered fields held fixed, changing proof bytes leaves the address stable. Refuse a relabelled envelope, a wrong-profile signature on a correctly addressed record, an unauthorized key, a missing component or an invalid delegation. Test encoded limits and both custody-decision admission paths with P104-024 vectors. Verify archived direct, delegated and nym v1 signatures after cutoff. Restore a v1 store, publish a v2 reply and same-author revision citing the v1 ID, restart and rebuild. Check that both record versions retain their 43-character SHA-256 digest suffix in links, receipts, query references, SSE resume and Matrix replay. P035/S008 and Node Agora owners |
| P104-024 | Freeze the shared Agora organization custody decision v2 | todo | P104-001; P104-020; P105-005; P106-002 | With P076-042 publish one [§4.3](#agora-custody-decision) schema and independent fixture set for the custody rule and record it authorizes. Pin v1 NFC and v2 JCS bytes for both target digest and quorum signatures. Resolve the supplied rule from the accepted P105-005/P106-002 signed fixture and use a frozen author envelope. In the threshold profile, verify a valid threshold and refuse a missing Agora rule, another org or purpose, an out-of-scope topic, an over-limit delegation, record ID in place of target digest, changed decision member, unauthorized or repeated signer, below-floor suite, or unsupported record/decision version pair. Check the full 64-byte v2 SHA-512 target against the frozen projection. Refuse a SHA-256 target in v2 and retain a verifying v1 SHA-256 decision. Changing the author proof must change the v2 target while preserving the record ID. Attaching the decision or changing any of the three relay stamps must preserve both. Supply these vectors to P104-023 and P076-042. Agora authority, root custody and ceremony owners |
| P104-011 | Convergence review and closeout | todo | P104-002; P104-005; P104-006; P104-007; P104-008; P104-010; P104-013; P104-015; P104-019; P104-020; P104-022; P104-023; P104-025; P104-026; P104-027; P104-028 | Inventory accounts for every `now`-wave row against its own target (hybrid confidentiality, required signature suite, canonicalization profile or explicit legacy permission); signatures and identifiers accepted through the handoffs in Next Actions; dated legacy windows and the three R6 outcomes demonstrated for an old `data-dir`, a pre-migration backup, a pending delivery and a historical signature after cutoff. Show live refusal, historical verification and authorized local recovery with retained keys. Link consumer evidence for the R7 defaults or the family-specific outcomes. Record Lean/Rust trace results and runtime evidence for the assumptions with the owning rows. Reconcile the P104-001 inventory against each producer, normal consumer and legacy outcome, including non-recoverable commitments. Reconcile every NFC use under §4 across all families. Cite writer/reader evidence for the current wave, the owning task for a later wave, or historical verification vectors for a read-only family. Continuing legacy writes require dated permission. Justify local-only digests and validation-only comparisons. Unclassified uses block closure. Check production admission separately from the [isolated series](#p104-joined-order). Check the relevant Node ledger slices against their actual owners and results. Record the reuse decision or owner and revisit condition at each stage close; residual v1 exposure stated. Node crypto owner |

P104-001 and the diagnostic part of P104-002 start now. No row claims
compliance with a regulatory deadline.
