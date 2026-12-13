# Proposal 108: The `did:obx` DID Method

Status: **Proposed**. Date: **2026-11-29**. Specification version: **v1.0**,
frozen locally with the four-suite key descriptor contract (P104-016).
Publication and registration have their own tracker rows.

The specification text is licensed under CC-BY-4.0. See the
[P108 package licensing](108-did-obx-method/LICENSING.md) for the exact
scope and terms for each integration file.

**Dependencies on P104.** On 2026-11-29 the project owner accepted R1–R7
in the [P104 review decision record](104-post-quantum-cryptographic-migration.md#review-decisions-r1-r7).
This method uses R2 for signature context and ordering (§7), R3 for descriptor
use and key-agreement binding (§§4.3 and 5.2), R4 for continuity from a
historical `did:key` (§5.3), and R7 for application status (§8.8). R1 puts
application context in the envelope. On the same date the owner selected
X-Wing (draft-11) for `x25519-mlkem768@v1`. P104-003 owns full KEM interoperability and
P104-008 owns role recovery and P104-027 owns retained ML-KEM component
evidence before the corresponding envelope-suite freeze.
[P104 §3.1](104-post-quantum-cryptographic-migration.md#31-kem-contract)
The owner also selected CFRG `MLKEM1024-P384` for native
`p384-mlkem1024@v1`. P104-016 freezes the agreement descriptor encoding
in §4.3 using V4’s published public key. P104-025 regenerates the same
bytes from the packed seed and qualifies the native KEM.
[P104, MLKEM1024-P384](104-post-quantum-cryptographic-migration.md#mlkem1024-p384)

Based on:

- [P104 §7.6: Key descriptors and key identifiers](104-post-quantum-cryptographic-migration.md#key-descriptors),
  [§7.2: Composite records](104-post-quantum-cryptographic-migration.md#72-composite-records)
  and [§7.7: Key-agreement binding](104-post-quantum-cryptographic-migration.md#key-agreement-binding)
- [Node identity layering memo](../20-memos/node-identity-layering-and-upgrade-path.md)
- External: [DID Core v1.1](https://www.w3.org/TR/did-1.1/) (Candidate
  Recommendation Snapshot, 2026-03-05),
  [Controlled Identifiers v1.0](https://www.w3.org/TR/cid-1.0/) (W3C
  Recommendation, 2025-05-15),
  [DID Resolution v1](https://www.w3.org/TR/2026/CRD-did-resolution-1.0-20261128/) (Candidate
  Recommendation Draft, 2026-11-28),
  [RFC 8785](https://www.rfc-editor.org/rfc/rfc8785) (JCS),
  [CID](https://specs.ipfs.tech/cid/),
  [multicodec table](https://github.com/multiformats/multicodec/blob/master/table.csv),
  [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) (ML-DSA),
  [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final) (SLH-DSA),
  [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) (ML-KEM),
  [RFC 8032](https://www.rfc-editor.org/rfc/rfc8032) (EdDSA),
  [RFC 4648](https://www.rfc-editor.org/rfc/rfc4648),
  [RFC 5234](https://www.rfc-editor.org/rfc/rfc5234) and
  [RFC 7405](https://www.rfc-editor.org/rfc/rfc7405) (ABNF),
  [RFC 7493](https://www.rfc-editor.org/rfc/rfc7493) (I-JSON),
  [RFC 3552](https://www.rfc-editor.org/rfc/rfc3552),
  [RFC 6973](https://www.rfc-editor.org/rfc/rfc6973) and
  [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457)

Companion files in `108-did-obx-method/`:

| File | Content |
| --- | --- |
| [`vectors-v1.json`](108-did-obx-method/vectors-v1.json) | Test vectors (section 10) |
| [`vectors-v1.gen.py`](108-did-obx-method/vectors-v1.gen.py) | The generator that produced them |
| [`did-obx-v1.jsonld`](108-did-obx-method/did-obx-v1.jsonld) | JSON-LD context (section 6.4) |
| [`registry-entry.json`](108-did-obx-method/registry-entry.json) | Draft W3C DID Extensions entry (section 11) |
| [`jsonld-check.mjs`](108-did-obx-method/jsonld-check.mjs) and [`jsonld-check.rb`](108-did-obx-method/jsonld-check.rb) | JSON-LD processor checks (section 6.4, P108-001) |

## Executive Summary

`did:obx` is a static, self-certifying DID method for Orbiplex signing keys.
A DID names one immutable key descriptor: a suite id and the suite's public
key. The descriptor is canonicalized with JCS (RFC 8785) and hashed with
SHA-512 into a CIDv1.

- **Identifier.** `did:obx:` is followed by the canonical base64url text of
  a 68-byte CID. Every DID has exactly 100 characters, is case-sensitive and
  has one text form.
- **No registry.** Create is local. Read obtains the descriptor from any
  source, checks it against the DID and derives the DID document
  deterministically. Update and Deactivate are not supported: a new key gives
  a new DID, and permission status lives in separately signed documents.
- **Post-quantum composites.** Version 1 admits two signing suites: ML-DSA-87
  with Ed448, and ML-DSA-87 with SLH-DSA-SHA2-256s. The DID document has one
  verification method of a new type, `OrbiplexKeyDescriptor`, which carries
  the whole descriptor. A verifier must therefore check every component. Two
  separate verification methods would let it check only one.
- **Signing keys only.** Key-agreement descriptors share the identifier format
  but are not DID subjects. They are named by `orbiplex:key:` identifiers and
  authorized by the subject's key-agreement binding (P104 §7.7).
- **Name.** `obx` replaces the working name `opx`. A screen on 2026-11-29
  found `did:opx` used as an invalid near-miss of the registered `did:op`
  method in that method's own tests. It also found several software marks
  and tokens named OPX.
- **Evidence.** The vectors cover four descriptors, one proof-of-control
  signature and 21 identifier and resolution refusal cases. Section 10
  records the cross-checks and the remaining qualification work.
- **Registration.** The method goes to W3C DID Extensions after the freeze
  (P104-021). Section 11 holds the draft entry.

## Context and Problem Statement

An ML-DSA-87 public key has 2,592 bytes. `did:key` carries the raw key, so a
post-quantum `did:key` would run to several kilobytes. Orbiplex therefore
names keys by the digest of an immutable descriptor, and the descriptor
travels separately ([P104 §7.6](104-post-quantum-cryptographic-migration.md#key-descriptors)).
Orbiplex protocols and libraries keep DIDs as their interface. That needs a
narrow DID method over the same digest, defined well enough for an outside
implementer.

**Fact.** DID Core v1.1, section "Methods", requires a method specification to
define:

- the method name and the generation, sensitivity and normalization of the
  method-specific identifier;
- authorization for every operation, Create and Resolve, and what constitutes
  Update and Deactivate, or a statement that they are impossible;
- Security Considerations that follow RFC 3552 and document eavesdropping,
  replay, message insertion, deletion, modification, denial of service,
  amplification and man-in-the-middle attacks;
- Privacy Considerations that discuss the applicable subsections of RFC 6973
  §5.

P104 compares existing methods (`did:peer:4`, `did:vh`, `did:webvh`,
`did:scid`). None fixes SHA-512, a post-quantum composite and a static,
registry-free document at once. `did:peer:4` is the closest construction
pattern; swapping its SHA-256 would break conformance with it. This document
is written to be read without P104, which stays the design record.

### Name screen (2026-11-29)

**Facts:**

1. The `w3c/did-extensions` repository listed 282 method files. Neither `opx`
   nor `obx` was among them. `op` (Ocean Protocol) and `orb` (TrustBloc)
   were.
2. Ocean Protocol's tests use `did:opx:` as an example of an invalid
   `did:op` DID:
   [`ddo.js` identity tests](https://github.com/oceanprotocol/ddo.js/blob/main/src/test/unit/identity.test.ts)
   list it among DIDs that must fail, and
   [`squid-py` tests](https://github.com/shekhar-shubhendu/squid-py/blob/master/tests/test_did.py)
   expect a `ValueError` for it.
3. Trademark aggregators list several live OPX marks for software: US
   Class 9 registrations (for example Green Lambda Corp., Reg. No. 4937673),
   a Class 9 and 42 mark held by OPX P.L.L.C., and the UK filing
   UK00004412725 for "OpXOS" by OpX Software Limited (filed 2026-07-07).
   Cryptocurrency tokens use the ticker OPX.
4. For OBX, the same sources show a Class 35 mark of Oslo Børs ASA
   (Reg. No. 5705933, business services), the OB-X synthesizer mark (Class 9),
   dead Class 9 filings and an unlisted gaming token. No OBX mark for
   software or digital identity was found. Web and GitHub code searches found
   no use of `did:obx`.
5. Edit distance to registered names: `opx` is one edit from `op`; `orx` is
   one edit from `orb` and `trx`. No registered name is within one edit of
   `obx`.

**Inference.** `obx` keeps the O…X shape and takes B from the "orb" root of
Orbiplex. It carries a lower collision risk than `opx`. The screen relied on
aggregators and search engines, not on official registers. It is not legal
clearance.

## Proposed Model / Decision: the specification

Sections 1–11 form the method specification. The key words MUST, MUST NOT,
SHOULD, SHOULD NOT and MAY are to be interpreted as described in BCP 14
(RFC 2119, RFC 8174) when, and only when, they appear in all capitals.

### 1. Terminology and notation

| Term | Meaning |
| --- | --- |
| Descriptor | A JSON object naming a suite and its public key (section 4.1) |
| Block | The canonical UTF-8 bytes that are hashed (section 4.2) |
| CID | The 68-byte CIDv1 over the block (section 3.1) |
| Suite | A closed registry entry that fixes the key format, permitted use and cryptographic mechanism (section 4.3) |
| Descriptor source | Anything that supplies a block or descriptor: the caller, a cache, a peer, a catalogue or a document |
| Verification context | The verifier's own expectation of which keys are authorized for an operation |

Notation:

- `||` concatenates byte strings, or text strings when both sides are text.
- `UTF8(s)` and `ASCII(s)` are the encodings of the text `s`.
- `BASE64URL(b)` is base64url of RFC 4648 §5 without padding.
- `JCS(v)` is the canonical serialization of RFC 8785.
- `0xNN` is one byte.

### 2. Method name

The method name is `obx`. A DID of this method begins with `did:obx:`. The
name stands for Orbiplex and satisfies the `method-name` rule of DID Core
(lowercase ASCII letters and digits).

### 3. Method-specific identifier

#### 3.1 Generation

```text
block     = UTF8(JCS(["orbiplex/key-descriptor/v1", descriptor]))
digest    = SHA2-512(block)
cid_bytes = 0x01 || 0x55 || 0x13 || 0x40 || digest
did       = "did:obx:u" || BASE64URL(cid_bytes)
```

| Element | Value | Meaning |
| --- | --- | --- |
| Multibase prefix | `u` | Base64url without padding |
| CID version | `0x01` | CIDv1 |
| Content codec | `0x55` | `raw`: the exact block bytes |
| Hash function | `0x13` | `sha2-512` |
| Digest length | `0x40` | 64 bytes |
| Digest | 64 bytes | SHA-512 of the block |

**Fact.** The [CID specification](https://specs.ipfs.tech/cid/) defines the
CIDv1 layout as unsigned varints. The multicodec table assigns `0x55` to
`raw` (permanent) and `0x13` to `sha2-512`. Each value above fits in one
byte. A CID here implies no IPFS publication.

#### 3.2 Syntax

ABNF per RFC 5234, with the case-sensitive strings of RFC 7405:

```abnf
obx-did      = %s"did:obx:" obx-key-cid
obx-key-cid  = %s"uAVUTQ" 85b64url-char b64url-final
b64url-char  = ALPHA / DIGIT / "-" / "_"
b64url-final = %s"A" / %s"E" / %s"I" / %s"M" / %s"Q" / %s"U" / %s"Y" /
               %s"c" / %s"g" / %s"k" / %s"o" / %s"s" / %s"w" /
               "0" / "4" / "8"
```

- `uAVUTQ` encodes the fixed prefix bytes `01 55 13 40` and the top bits of
  the first digest byte.
- `b64url-final` carries the last four bits of the digest followed by two
  zero bits ([RFC 4648 §3.5](https://www.rfc-editor.org/rfc/rfc4648.html#section-3.5)).
- Every `did:obx` DID therefore has exactly 100 characters. All of them are
  DID Core `idchar` characters. There are no colons and no percent-encoding.

#### 3.3 Sensitivity and normalization

The method-specific identifier is case-sensitive and has exactly one valid
text form. Resolvers and verifiers MUST compare DIDs as exact byte strings.
They MUST NOT case-fold, re-encode or accept another multibase form as a
`did:obx` DID. A tool MAY convert another multibase form of the same CID before
it constructs a DID. The converted text then has to pass section 3.4.

#### 3.4 Parsing

A parser MUST refuse an identifier unless all of the following hold:

1. it begins with the exact prefix `did:obx:u`, and the rest uses only the
   base64url alphabet, with no `=`, whitespace or other characters;
2. the decoded bytes re-encode to exactly the same text, which rules out
   non-zero unused bits in the last character;
3. the decoded value has exactly 68 bytes: version `0x01`, codec `0x55`,
   hash `0x13`, length `0x40`, all as minimal one-byte varints, then a
   64-byte digest and no trailing bytes.

A parser reports any other version, codec or hash function as unsupported.
That multihash can name other functions admits none of them. A parsed DID
proves only well-formedness: parsing never fetches anything and confers no
authority.

#### 3.5 Equivalent forms

For a signing descriptor, the same CID appears in three forms that map one to one:

| Form | Example | Use |
| --- | --- | --- |
| Binary CID | 68 bytes | Signature context (section 7) |
| Key identifier | `orbiplex:key:uAVUTQ…` (105 characters) | Orbiplex records (`key/id`) |
| DID | `did:obx:uAVUTQ…` (100 characters) | DID interfaces |

A key-agreement descriptor uses the binary CID and the `orbiplex:key:`
form. Presenting it as a DID subject gives the §5.2 refusal.

Orbiplex also uses role-prefixed identifiers such as `node:did:obx:u…` and
`participant:did:obx:u…`. They are application identifiers, not DIDs. The
part after the role prefix is the DID.

#### 3.6 DID URLs

- The only fragment with a defined target is the literal `key`. It
  identifies the single verification method (section 6).
- A `did:obx` DID URL has no path or query. A path, a query or a malformed
  fragment yields `INVALID_DID_URL`.
- This method defines no DID parameters and no services.

### 4. Key descriptor

#### 4.1 Schema

A descriptor is a JSON object with exactly two members:

```json
{"suite": "mldsa87+ed448@v1",
 "public-key": "<BASE64URL of the suite's public-key bytes>"}
```

- `suite` is exactly one id from the registry in section 4.3, never an alias.
- `public-key` is base64url without padding over the suite's public-key
  bytes. It carries no multibase prefix: the schema fixes the encoding.
- Unknown members are refused. Duplicate member names are refused while
  parsing, before the object becomes a map that could hide them (I-JSON,
  RFC 7493).
- The descriptor holds no name, endpoint, role, permission or time.
- No defaults are added, no suite names normalized and no keys repaired.

The domain tag `"orbiplex/key-descriptor/v1"` versions the schema.

The [structural ingress schema](../../schemas/key-descriptor.v1.schema.json)
admits a non-empty printable ASCII suite token without spaces and a
non-empty string in the unpadded base64url alphabet. Registry membership,
suite use and canonical decoding are checked after a CID match. This
allows resolution to report a matching future suite as unsupported.

#### 4.2 Canonical block

The block is the UTF-8 form of the two-element array
`["orbiplex/key-descriptor/v1", descriptor]` serialized by JCS (RFC 8785).
Every value in this schema is an ASCII string, so the block has no
whitespace, orders the members `public-key`, `suite`, and escapes nothing:

```text
["orbiplex/key-descriptor/v1",{"public-key":"l5K87C8k…","suite":"mldsa87+ed448@v1"}]
```

In Orbiplex this serialization is the named profile
`orbiplex-canonical-json-jcs-v1`.

#### 4.3 Suite registry, version 1.0

| Suite | Use | Public key, in order | Bytes | base64url characters | `did:obx` subject |
| --- | --- | --- | ---: | ---: | --- |
| `mldsa87+ed448@v1` | Signing | ML-DSA-87 key, then Ed448 key | 2,649 | 3,532 | Yes |
| `mldsa87+slhdsa-sha2-256s@v1` | Signing | ML-DSA-87 key, then SLH-DSA-SHA2-256s `PK.seed ‖ PK.root` | 2,656 | 3,542 | Yes |
| `x25519-mlkem768@v1` | Envelope KEM | X-Wing (ML-KEM-768 encapsulation key, then X25519 public key) | 1,216 | 1,622 | No |
| `p384-mlkem1024@v1` | Envelope KEM | MLKEM1024-P384 (ML-KEM-1024 encapsulation key, then uncompressed P-384 point) | 1,665 | 2,220 | No |

For the two envelope entries v1.0 freezes the public descriptor bytes, their
validation, canonical blocks and CIDs. X-Wing uses draft-11. MLKEM1024-P384
uses the concrete suite in draft-04 and the CG framework in draft-12.
Native KEM, signer and recovery evidence follows the gates for
[X-Wing](104-post-quantum-cryptographic-migration.md#xwing-freeze) and
[MLKEM1024-P384](104-post-quantum-cryptographic-migration.md#mlkem1024-p384),
including P104-027's component evidence for each parameter set.

Each entry fixes the components, their order and lengths, their validation and
their permitted use. Section 7 defines the mechanism for signing suites.
Components are concatenated without markers or length fields, which the fixed
lengths make unambiguous.

- **The suite selects the mechanism.** A verifier applies only the rules of
  the named suite. An algorithm is never inferred from a key length, and a
  matching byte layout never licenses another mechanism.
- **Byte layout reference.** For `mldsa87+ed448@v1` the concatenation is the
  public-key encoding of [RFC 10073 §4.1](https://www.rfc-editor.org/rfc/rfc10073.html).
  The signature mechanism is the one of section 7, not that RFC's
  `id-MLDSA87-Ed448-SHAKE256`.
- **Key-agreement suites** are listed because they share the descriptor and
  identifier format. Section 5.2 refuses them as DID subjects.
- **Native P-384 order.** `public-key` encodes the 1,568-byte ML-KEM key
  followed by the 97-byte SEC 1 point. The suite fixes this single parse.
  The P-384-first order belongs to the TLS group `SecP384r1MLKEM1024`.
  Reordering the same components changes the descriptor block, its CID
  and the `key/id` that the subject signs in its key-agreement binding.
  A verifier MUST NOT retry with swapped components or translate a signed
  reference to the other CID. [CFRG concrete draft-04 §4.3](https://www.ietf.org/archive/id/draft-irtf-cfrg-concrete-hybrid-kems-04.html#section-4.3),
  [CG framework draft-12 §5.5](https://www.ietf.org/archive/id/draft-irtf-cfrg-hybrid-kems-12.html#section-5.5)
  and [RFC 10024 §4](https://www.rfc-editor.org/rfc/rfc10024.html#section-4).
- **Additions.** A later version may add suites under the same schema tag.
  P104-007 and P104-026 own any session additions in a P108 v1.x revision
  after schedule review. Version 1.0 reserves no session suite ids.
  A resolver that does not know a suite reports it as unsupported
  (section 5.6).

#### 4.4 Component encodings

| Algorithm | Encoding | Bytes |
| --- | --- | ---: |
| ML-DSA-87 | `pkEncode(ρ, t1)`, FIPS 204 Algorithm 22 | 2,592 |
| SLH-DSA-SHA2-256s | `PK.seed ‖ PK.root`, FIPS 205 | 64 |
| Ed448 | Encoded point, RFC 8032 §5.2.2 | 57 |
| ML-KEM-768 | Encapsulation key, FIPS 203 | 1,184 |
| ML-KEM-1024 | Encapsulation key, FIPS 203 | 1,568 |
| X25519 | u-coordinate, RFC 7748 | 32 |
| P-384 | Uncompressed point, SEC 1 | 97 |

"Raw" means the encoding the standard defines, never whatever a library
exports under that name. SPKI is an import format only: an import adapter
maps an exact algorithm identifier to the one suite it denotes and builds the
canonical descriptor. The X-Wing mapping uses OID `1.3.6.1.4.1.62253.25722`,
absent parameters and the raw public key in an octet-aligned BIT STRING
([X-Wing draft-11 §5.8](https://www.ietf.org/archive/id/draft-connolly-cfrg-xwing-kem-11.html#section-5.8)).
An identifier that denotes another algorithm, such as
`id-MLDSA87-Ed448-SHAKE256`, is never relabelled.

#### 4.5 Validation

Validate in this order before any use of the key:

1. the suite is in the registry and its use matches the expected use;
2. strict base64url decoding with the canonical form confirmed;
3. the exact byte length of the suite;
4. decoding of each component under its algorithm's rules. For Ed448 the
   decoder follows RFC 8032 §5.2.3: it refuses non-canonical coordinates and
   encodings that recover no point, and the low seven bits of the last byte
   MUST be zero. For ML-KEM it applies the encapsulation-key check of
   FIPS 203 §7.2. For the X25519 envelope descriptor, interpret the final 32 octets
   as an unsigned little-endian u-coordinate. Bit 255 (the high bit of
   the last octet) MUST be clear and `u < 2^255 − 19`. Check these
   conditions on the received octets. An agreement-key reader MUST reject
   an alias even if the block matches its supplied CID. It MUST NOT mask,
   reduce or re-encode the coordinate to accept the descriptor under
   either CID. For the P-384 envelope descriptor require the uncompressed SEC 1 encoding
   `0x04 ‖ x ‖ y`, with each coordinate a 48-byte big-endian field
   element. Reject the point at infinity, out-of-field coordinates and
   points off the curve;
5. for the Ed448 signing component apply the P104 §7.6 subgroup rule to
   the decoded point `A`. Require `A ≠ O` and `[L]A = O`, where `O` is
   the identity and `L` is the Ed448 prime subgroup order. Reject identity,
   other small-order points and mixed-order points;
6. signature verification uses that same validated representation.

A valid encoding proves no possession of the private key.

At the raw X-Wing KEM boundary, P104 §3.1 applies RFC 7748 input decoding
to both `pk_X` and `ct_X`. The combiner binds the original share bytes.
The KEM reports `kem-malformed` if X25519 returns an all-zero shared
secret during encapsulation or decapsulation. DID resolution
stops at the suite-use check for an agreement key and returns
`INVALID_DID` / `NOT_A_SIGNING_KEY` (section 5.2).

#### 4.6 Delivery

A descriptor reaches a resolver in one of two ways, and each source states
which one it uses:

- **Bytes by CID.** The source returns the exact block. The resolver hashes
  the bytes, compares the CID, then checks that the bytes are the canonical
  block of a valid descriptor.
- **JSON value.** A document embeds the descriptor. The resolver parses it
  strictly against the schema of section 4.1, rebuilds the canonical block
  and computes the CID. A value that fails parsing or the schema yields no
  block and is discarded.

Key validation (section 4.5) follows the CID match in both cases.

Resolvers MUST enforce the version 1 input limit of 4,096 bytes before
hashing or parsing a candidate. After a CID match, refuse a canonical block
larger than the largest encoding supported by the resolver in either
delivery profile.
The largest of the four v1.0 canonical blocks occupies 3,628 bytes
(`mldsa87+slhdsa-sha2-256s@v1`).

### 5. Operations

#### 5.1 Create

1. Generate the key material of a signing suite.
2. Build the descriptor and the canonical block.
3. Compute the CID and the DID (section 3.1).

Create writes to no registry and needs no authorization. Anyone holding a
public key can compute its DID, so the existence of a DID proves no control.
The DID controller is whoever holds every private component of the key.

#### 5.2 Read (resolve)

Input: a DID and DID resolution options.

1. Parse the DID (section 3.4). On failure return `INVALID_DID`.
2. Obtain candidates from the resolver's descriptor sources, which MAY include
   material the caller supplies. The method mandates no network source.
3. For each candidate, apply section 4.6. Discard a JSON value that yields
   no block and any candidate whose CID differs from the DID. A discarded
   candidate does not end resolution.
4. If no candidate matches, return `NOT_FOUND`.
5. Validate the matching block (section 4.5):
   - a suite unknown to the resolver: `FEATURE_NOT_SUPPORTED`, refined as
     `UNSUPPORTED_SUITE`;
   - a key-agreement suite: `INVALID_DID`, refined as `NOT_A_SIGNING_KEY`;
   - a block that is not canonical, or a descriptor that breaks the schema
     or holds an invalid key: `INVALID_DID`, refined as
     `INVALID_KEY_DESCRIPTOR`.

   A matching CID commits to the block, so these outcomes are permanent for
   that DID.
6. Build the DID document (section 6.1).

Output:

- `didResolutionMetadata` with `contentType` `application/did`;
- the DID document;
- empty `didDocumentMetadata`. The document has no version history, and
  `deactivated` is never present.

Authenticity of the response follows from step 3: the resolver recomputes the
CID itself and trusts no source. A resolver that returns a document without
recomputing the CID does not conform.

Resolution options:

- `accept` other than `application/did` yields `REPRESENTATION_NOT_SUPPORTED`.
- `versionId` and `versionTime` yield `FEATURE_NOT_SUPPORTED`.

#### 5.3 Update

Not supported. A DID document never changes. A new key gives a new
descriptor and a new DID. Applications that need continuity across keys link
the two identities in their own signed documents. A historical Ed25519
`did:key` keeps its original interpretation. For the transition to a
composite node key, P104-013 specifies a proposed `node-succession.v2` with
proofs from the predecessor and successor. Consumers verify the proofs
and apply the local succession decision. [P014](014-node-transport-and-discovery-mvp.md)
and [P104 §7.6, rule 12](104-post-quantum-cryptographic-migration.md#key-descriptors).

#### 5.4 Deactivate

Not supported. Revocation, compromise and permission status live in
separately signed status documents that the consuming application evaluates
under its own freshness rules. Section 8.8 discusses the consequence.

#### 5.5 DID URL dereferencing

First validate the URL syntax, then resolve its bare DID with the supplied
options. If resolution fails, report `DEREFERENCING_ERROR_RESOLUTION_ERROR`
with the underlying resolution error, as specified in
[DID Resolution §5.1.2](https://www.w3.org/TR/2026/CRD-did-resolution-1.0-20261128/#resolve-the-did).
After successful resolution the bare DID dereferences to its document. The literal URL
`did:obx:<cid>#key` dereferences to the verification method of section 6.1.
For any other syntactically valid fragment, this method selects
`DEREFERENCING_ERROR_FAILED` with the local reason `NOT_FOUND`. At this
point the DID document has already been found.

The Orbiplex CLI represents dereferencing errors as JSON objects with an
`error` member. An invalid URL uses `https://www.w3.org/ns/did#INVALID_DID_URL`.
A resolution failure uses `DEREFERENCING_ERROR_RESOLUTION_ERROR` and includes
the resolution problem object in `cause`. An unknown fragment uses
`DEREFERENCING_ERROR_FAILED` and includes `"reason": "NOT_FOUND"`.
This JSON binding belongs to the CLI. The error identifiers follow
[DID Resolution §§5.1 and 5.6](https://www.w3.org/TR/2026/CRD-did-resolution-1.0-20261128/#dereferencing-errors).

#### 5.6 Errors

On resolution failure, `didDocument` is null and `didDocumentMetadata`
is empty. The `error` member of `didResolutionMetadata` contains the RFC 9457 problem details.
A method-specific error sets `type` to the refinement URL and `refines`
to the generic DID Resolution type.

| Refinement `type` | Refines | Condition |
| --- | --- | --- |
| `https://docs.orbiplex.ai/ns/did-obx#NOT_A_SIGNING_KEY` | `https://www.w3.org/ns/did#INVALID_DID` | The CID names a key-agreement descriptor |
| `https://docs.orbiplex.ai/ns/did-obx#INVALID_KEY_DESCRIPTOR` | `https://www.w3.org/ns/did#INVALID_DID` | The matching block is not canonical, breaks the schema or holds an invalid key |
| `https://docs.orbiplex.ai/ns/did-obx#UNSUPPORTED_SUITE` | `https://www.w3.org/ns/did#FEATURE_NOT_SUPPORTED` | The suite is unknown to this resolver |

Other resolution failures use the generic types `INVALID_DID`,
`NOT_FOUND`, `REPRESENTATION_NOT_SUPPORTED` and
`FEATURE_NOT_SUPPORTED`.

### 6. DID document

#### 6.1 Construction

For a DID `D` whose matching descriptor `desc` names a signing suite, the
DID document is exactly:

```text
{
  "@context": ["https://www.w3.org/ns/did/v1.1",
               "https://docs.orbiplex.ai/ns/did-obx/v1"],
  "id": "D",
  "verificationMethod": [{
    "id": "D#key",
    "type": "OrbiplexKeyDescriptor",
    "controller": "D",
    "keyDescriptor": desc
  }],
  "authentication": ["D#key"],
  "assertionMethod": ["D#key"],
  "capabilityInvocation": ["D#key"],
  "capabilityDelegation": ["D#key"]
}
```

- `desc` is the validated descriptor as a JSON object with its two members.
- A resolver MUST NOT add, remove or change members: no services,
  `alsoKnownAs`, `controller` or extra verification methods. Mutable data
  such as endpoints and delegations lives in other signed documents.
- Two conforming resolvers produce documents with equal JCS serializations.
  The vectors pin their SHA-256 values.

#### 6.2 Verification method type `OrbiplexKeyDescriptor`

| Property | Requirement |
| --- | --- |
| `id` | `D#key` |
| `type` | `OrbiplexKeyDescriptor` |
| `controller` | `D` |
| `keyDescriptor` | The descriptor of section 4.1, as a JSON value |

A consumer of a verification method of this type MUST rebuild the canonical
block from `keyDescriptor`, recompute the CID and compare it with the DID in
`id` before using the key. It MUST verify signatures as section 7 specifies,
which requires every component.

#### 6.3 Verification relationships

The single method appears under `authentication`, `assertionMethod`,
`capabilityInvocation` and `capabilityDelegation`, following the `did:key`
precedent. These entries state only that the DID subject controls the key.
They grant no permission in any Orbiplex protocol: permissions come from
separately signed documents that the verifier accepts on its own terms.
`keyAgreement` never appears.

#### 6.4 JSON-LD context

P108-002 owns publication at `https://docs.orbiplex.ai/ns/did-obx/v1`. Its
exact content is the companion file `did-obx-v1.jsonld`. The SHA-256 of that
versioned file, UTF-8 with a final newline, is
`21b897ec094491d5fa335484d53b1b4091079014491e1c9f319cdf980df11c57`.

```json
{
  "@context": {
    "@protected": true,
    "OrbiplexKeyDescriptor": {
      "@id": "https://docs.orbiplex.ai/ns/did-obx#OrbiplexKeyDescriptor",
      "@context": {
        "@protected": true,
        "id": "@id",
        "type": "@type",
        "controller": {
          "@id": "https://w3id.org/security#controller",
          "@type": "@id"
        },
        "keyDescriptor": {
          "@id": "https://docs.orbiplex.ai/ns/did-obx#keyDescriptor",
          "@type": "@json"
        }
      }
    }
  }
}
```

- The type-scoped context follows the pattern of `JsonWebKey` in the DID
  v1.1 context, where `publicKeyJwk` is also a JSON literal (`@json`).
  **Fact.** The `JsonWebKey` definition in
  [`w3c/did` `context/v1.1rc1`](https://github.com/w3c/did/blob/main/context/v1.1rc1)
  uses `@protected`, redefines `id`, `type` and `controller` identically, and
  types `publicKeyJwk` as `@json`.
- As a JSON literal, the descriptor keeps its exact JSON value under JSON-LD
  processing. JSON-LD 1.1 canonicalizes JSON literals with JCS when it
  converts them to RDF.
- Implementations MUST use the embedded copy and MUST NOT fetch the context
  at run time.

**Processor evidence (P108-001, 2026-11-29).** Two independent JSON-LD 1.1
processors handled the V1 and V2 documents offline: jsonld.js 9.0.0 (in safe
mode) and the Ruby `json-ld` gem 3.3.2. A document loader served only the
two contexts. Both processors produced the same results:

- **Expansion.** No term was dropped. The method type and `keyDescriptor`
  expand to the IRIs above, `controller` and the four relationships expand
  to the `https://w3id.org/security#` IRIs, and `keyDescriptor` is a JSON
  literal equal to the descriptor.
- **RDF.** Both processors produce the same eight N-Quads statements. The
  descriptor becomes an `rdf:JSON` literal whose lexical form is the JCS
  form of the descriptor.
- **Protected terms.** Our identical redefinitions of `id`, `type` and
  `controller` raise no error. Redefining `OrbiplexKeyDescriptor` or
  `controller` in a later context, or `keyDescriptor` in a protected context
  embedded in the method, raises `protected term redefinition`.
- **Shadowing.** `keyDescriptor` is defined only in the type-scoped context,
  as `publicKeyJwk` is in the DID context. A later top-level or unprotected
  embedded definition is therefore legal but never reaches the method node,
  where the protected definition applies.
- **Compaction.** Compaction round-trips to the same expanded form. It
  renders `verificationMethod` as a single object rather than a
  one-element array, because the DID v1.1 context gives that term no `@set`
  container. Nothing else differs. Consumers that compare documents use the
  form of section 6.1, never a compacted one.

**Fact (2026-11-29).** `https://www.w3.org/ns/did/v1.1` served no context:
w3.org answered "300 Multiple Choices" and offered
`/ns/did-vocab/v1.1rc1.jsonld`. That file and `context/v1.1rc1` in `w3c/did`
are byte-identical (SHA-256
`ea216ecc1cb02cd39b693dba2250141e270ba0bf95890be107dd9a9e8e43de85`), and
the checks used it for the DID v1.1 URL. Implementations bundle the DID
context as well as this one. The scripts `jsonld-check.mjs` and
`jsonld-check.rb` reproduce the checks.

#### 6.5 Example

Vector V1 (section 10), with the public key abbreviated:

```json
{
  "@context": ["https://www.w3.org/ns/did/v1.1",
               "https://docs.orbiplex.ai/ns/did-obx/v1"],
  "id": "did:obx:uAVUTQH7S069c_rF91QIJFvlK9fKZvrBus_XnglamQXXsazjdZx1WUHMs3cDvFVrlPVGmklUVwoqAi7VLGOAYGhe8Syc",
  "verificationMethod": [{
    "id": "did:obx:uAVUTQH7S069c_rF91QIJFvlK9fKZvrBus_XnglamQXXsazjdZx1WUHMs3cDvFVrlPVGmklUVwoqAi7VLGOAYGhe8Syc#key",
    "type": "OrbiplexKeyDescriptor",
    "controller": "did:obx:uAVUTQH7S069c_rF91QIJFvlK9fKZvrBus_XnglamQXXsazjdZx1WUHMs3cDvFVrlPVGmklUVwoqAi7VLGOAYGhe8Syc",
    "keyDescriptor": {"suite": "mldsa87+ed448@v1",
                      "public-key": "l5K87C8kMGhqgvzPPC9f9mXn…"}
  }],
  "authentication": ["did:obx:uAVUTQH7S069c_rF91QIJFvlK9fKZvrBus_XnglamQXXsazjdZx1WUHMs3cDvFVrlPVGmklUVwoqAi7VLGOAYGhe8Syc#key"],
  "assertionMethod": ["did:obx:uAVUTQH7S069c_rF91QIJFvlK9fKZvrBus_XnglamQXXsazjdZx1WUHMs3cDvFVrlPVGmklUVwoqAi7VLGOAYGhe8Syc#key"],
  "capabilityInvocation": ["did:obx:uAVUTQH7S069c_rF91QIJFvlK9fKZvrBus_XnglamQXXsazjdZx1WUHMs3cDvFVrlPVGmklUVwoqAi7VLGOAYGhe8Syc#key"],
  "capabilityDelegation": ["did:obx:uAVUTQH7S069c_rF91QIJFvlK9fKZvrBus_XnglamQXXsazjdZx1WUHMs3cDvFVrlPVGmklUVwoqAi7VLGOAYGhe8Syc#key"]
}
```

The media type is `application/did` (DID Core v1.1, appendix E.1).

### 7. Signatures and proof of control

This section defines how an `OrbiplexKeyDescriptor` verifies a signature. It
restates the composite byte contract of
[P104 §7.2](104-post-quantum-cryptographic-migration.md#72-composite-records).
The two texts change together, and vector S1 detects drift between them.

1. **Record.** A signature is the object
   `{"suite": …, "key/id": …, <component fields>}`. `key/id` is
   `orbiplex:key:` followed by the CID text of the signer's DID. The component
   fields are `mldsa87` and `ed448`, or `mldsa87` and `slhdsa-sha2-256s`.
2. **Message and domain.** The protocol that uses the signature supplies the
   exact message bytes `M` and a non-empty printable ASCII signing domain.
   This method defines neither.
3. **Context string**, the same for every component:

   ```text
   ctx = ASCII("orbiplex/sig/v1:" || suite || ":" || domain) || 0x00 || cid_bytes
   ```

   `cid_bytes` is the 68-byte binary CID of the signer. A domain whose
   context would exceed 255 bytes is refused when the protocol defines it.
4. **Components.** Each component signs `M` with `ctx` in its pure form:
   ML-DSA-87 per FIPS 204 (not HashML-DSA), SLH-DSA-SHA2-256s per FIPS 205
   (not HashSLH-DSA) and Ed448 per RFC 8032 (not Ed448ph). Encodings:
   ML-DSA-87 4,627 bytes, SLH-DSA-SHA2-256s 29,792 bytes, Ed448 114 bytes,
   each as canonical base64url without padding.
5. **Verification.** Refuse duplicate member names, unknown or missing
   fields, wrong decoded lengths and non-canonical encodings before any
   cryptographic check. Then every component MUST verify. There is no
   fallback to a single algorithm and no alternative mechanism.
6. **Expected key.** The verifier takes the authorized keys from its
   verification context. `key/id` only selects among them. The record's
   suite MUST equal the descriptor's suite.
7. **Several signatures.** Within each evidence class, order records by
   the ASCII bytes of their full `key/id` and refuse a duplicate within
   that class. In the Orbiplex root pack, bare root authorizations come
   first, followed by wrapped C1 consents. One signer fulfilling both
   duties supplies one record in each domain. Only the bare authorization
   can count toward a root quorum. [P105 §7](105-swarm-genesis-founding-ceremony.md#custody-consent)

**Proof of control** is a signature by the DID's key over a message bound to
a fresh challenge or to a connection transcript, under the protocol's own
domain. Sending a descriptor proves nothing.

**Fact (2026-11-29).** Some libraries sign ML-DSA only with an empty context;
`aws-lc-rs` 1.18.1 is one (P104 §7.2). Such a backend cannot produce or
verify these signatures.

### 8. Security Considerations

This section follows RFC 3552 and covers the attacks DID Core v1.1 requires
method specifications to document.

#### 8.1 What is protected and how

| Data | Protection | Mechanism |
| --- | --- | --- |
| Binding of a DID to its key and suite | Integrity | SHA-512 inside the CID; the resolver recomputes it |
| DID document | Integrity, derived | Deterministic function of the verified block |
| Signatures | Authenticity | Every component of the composite (section 7) |
| Descriptors and DID documents | None needed | Public data; no confidentiality |

The method has no endpoints, no registry and no update channel. All of its
security reduces to the collision and second-preimage resistance of SHA-512,
correct parsing, and the security of the composite signatures.

#### 8.2 Eavesdropping

Descriptors and DID documents are public. An observer of resolution traffic
learns which DIDs a party resolves; section 9 covers this. No secret is ever
part of a descriptor, a DID or a DID document.

#### 8.3 Replay

Replaying a descriptor is harmless: it is immutable and self-verifying.
Replaying a signature is a protocol concern. Section 7 binds each signature
to the suite, a protocol domain and the signer's CID. Protocols bind freshness
through challenges or transcripts. A static document cannot be rolled back
because it never changes.

#### 8.4 Message insertion, deletion and modification

- **Modification** of a block changes its hash, and the resolver discards it.
- **Insertion** of foreign candidates is discarded the same way. A resolver
  that consults several sources continues after a candidate without a matching
  CID. After a CID match, a refusal applies to the immutable descriptor.
- **Deletion** or withholding of a descriptor leads to `NOT_FOUND`: a denial
  of service, never a substitution. Self-contained artifacts SHOULD carry the
  descriptors they need, so verification does not depend on any catalogue.

#### 8.5 Denial of service and amplification

- Candidates are refused above the size limit (section 4.6) before hashing
  or parsing. Hashing 4 KiB and decoding a key cost microseconds.
- A DID document takes about 4.6 KB in JCS form, derived from a
  100-character DID. A public resolver service that answers unauthenticated
  requests therefore amplifies by roughly 46 times, and SHOULD rate-limit.
- The method mandates no network lookup. A resolver that queries remote
  sources SHOULD bound fan-out, time and retries.
- Verification costs for the version 1 suites are moderate. **Speculation.**
  Signing with SLH-DSA-SHA2-256s takes on the order of a second. It falls on
  the signer and suits rare acts only.

#### 8.6 Man-in-the-middle

A man in the middle between a resolver and its sources cannot substitute a
key for a known DID. It can substitute the DID itself wherever the DID
travels over an unauthenticated channel. The binding of a DID to a person,
node or role therefore has to come from a source the verifier already trusts:
an accepted root, a delegation or another signed statement. A matching digest
proves only that the data is consistent.

#### 8.7 Unique assignment and endpoint authentication

No authority assigns `did:obx` DIDs. Uniqueness follows from the collision
resistance of SHA-512 over a canonical block with one encoding per suite.
Two parties obtain the same DID only by holding the same public key. The
method defines no endpoints. Descriptor sources need no authentication,
because their output is verified by hash.

#### 8.8 Key compromise and the absence of deactivation

The method cannot signal compromise: the DID document stays valid forever.
This is the main residual risk. Consumers MUST NOT treat successful
resolution as current authorization. They evaluate signed status, rotation
and succession documents under their own freshness rules. Under the P104
R7 defaults, the consuming family refuses new operations requiring current
authority when status is missing, conflicting or rolled back. The highest
accepted version and statement identity, conflicts and known revocations
survive restart. A known revocation applies from its effective time. Historical authorization is
evaluated against evidence for the time of the act. [P104 §7.6](104-post-quantum-cryptographic-migration.md#key-descriptors)

#### 8.9 Cryptographic assumptions and residual risks

- **Composite hedge.** A forgery requires breaking both components: ML-DSA
  and Ed448, or ML-DSA and SLH-DSA. The strong suite pairs two post-quantum
  families, and SLH-DSA rests on hash security alone.
- **Hash.** **Inference.** Generic quantum attacks do not threaten SHA-512
  here: Grover's algorithm leaves on the order of 2^256 work for a second
  preimage.
- **Implementation errors** are the likelier failure: accepting non-canonical
  encodings or invalid Ed448 points, skipping a component, or using a backend
  that ignores the context string. Mitigations are the strict validation of
  section 4.5, the refusal vectors and backend qualification with
  cross-implementation vectors (P104-012).
- **Hedged and deterministic signing.** Verifiers accept both. Deterministic
  ML-DSA signing appears in the vectors only for reproducibility.
- **Side channels** in signers are outside this method. Signer implementations
  are responsible for constant-time operation and key isolation.

#### 8.10 Downgrade and algorithm agility

The suite is inside the hashed block, so an attacker cannot relabel a key.
Verifiers never try another mechanism after a failure and never infer an
algorithm from a length. Which suites a verifier accepts for an operation is
its own policy. Adding a suite changes no existing DID.

#### 8.11 Secret material

Seeds and private keys never appear in descriptors, DIDs or DID documents.
The seeds in `vectors-v1.json` are public test values and MUST NOT be used
for real keys.

#### 8.12 Signatures on DID documents and JSON-LD processing

DID documents carry no signature: their integrity follows from the CID and
the deterministic construction. JSON-LD consumers use the embedded context
(section 6.4). A context fetched at run time could change term definitions,
for example to drop the JSON-literal typing of `keyDescriptor`.

### 9. Privacy Considerations

This section discusses the subsections of RFC 6973 §5 that apply.

- **Surveillance.** Resolving through a third-party catalogue or resolver
  reveals interest in a DID. Prefer descriptors supplied with the artifact
  or by the peer, and local caches. The method requires no third party.
- **Stored data compromise.** Resolvers store only public descriptors.
- **Unsolicited traffic.** DID documents contain no service endpoints and
  give no address to contact.
- **Misattribution.** The existence of a DID, or a copy of its descriptor,
  proves no control. Only a fresh signature does, and the domain in the
  signature context binds it to a protocol purpose.
- **Correlation.** A DID is a stable identifier, and every use of the same key
  can be linked. Parties that need unlinkability use separate keys, and
  therefore separate DIDs, per context. In Orbiplex, nyms and routing
  identities keep separate descriptors and distribution scopes. No public
  catalogue may become a map from a participant to its pseudonyms.
- **Identification.** A descriptor holds no name. Identification comes from
  other documents that mention the DID.
- **Secondary use.** Published descriptors can be harvested and linked across
  contexts. Catalogues SHOULD publish only what their protocol requires.
- **Disclosure.** Nothing beyond the public key and suite is disclosed.
- **Exclusion.** No deactivation exists, and copies of public descriptors
  persist in caches and artifacts. **Inference.** In some jurisdictions a
  public key linked to a person may count as personal data. Subjects
  therefore cannot rely on erasing a published DID, and should choose
  per-context keys before publishing one.

### 10. Test vectors

`vectors-v1.json` (SHA-256
`936e6ca80acc478fd166db14d817fc0e3da10fe86c76f2f461d3f332407f62af`) holds
the vectors. The script `vectors-v1.gen.py` produced them with OpenSSL 3.6.4.
All inputs are fixed byte sequences, so every run yields the same file. The
v1.0 file pins the four descriptor entries frozen under P104-016.

| Id | Content | Expected result |
| --- | --- | --- |
| V1 | `mldsa87+ed448@v1`: ML-DSA-87 seed `00…1f`, Ed448 secret `20…58` | Resolves |
| V2 | `mldsa87+slhdsa-sha2-256s@v1`: ML-DSA-87 seed `60…7f`, SLH-DSA seed `80…df` (`SK.seed ‖ SK.prf ‖ PK.seed`) | Resolves |
| V3 | Synthetic `x25519-mlkem768@v1` descriptor from ML-KEM-768 `d ‖ z` = `00…3f` and X25519 secret `40…5f` | `INVALID_DID` / `NOT_A_SIGNING_KEY` |
| V4 | Native `p384-mlkem1024@v1` descriptor from seed `00…1f` and KEM vector with encapsulation randomness `00…4f` | `INVALID_DID` / `NOT_A_SIGNING_KEY` for the valid agreement descriptor |
| S1 | V1 signature over a fixed message, domain `did-obx-test-vector.v1`, 124-byte context | Valid; refused if one CID byte changes |
| 13 identifier refusals | Other multibase forms, padding, non-zero unused bits, truncation, trailing byte, foreign codec, hash or version, non-minimal varint, uppercase method, case-folded identifier, whitespace | `INVALID_DID` |
| 8 resolution refusals | Wrong candidate, duplicate member, unknown field, missing candidate | `NOT_FOUND` |
| | Non-canonical block, invalid Ed448 point, wrong key length | `INVALID_DID` / `INVALID_KEY_DESCRIPTOR` |
| | Unknown suite | `FEATURE_NOT_SUPPORTED` / `UNSUPPORTED_SUITE` |

V3 constructs its two public components separately to pin the descriptor
bytes, CID and resolver refusal. X-Wing key generation starts from one
32-byte secret. P104-003 tests that derivation and the complete encapsulation
and decapsulation against the full-suite vectors. [X-Wing draft-11, Appendix C](https://www.ietf.org/archive/id/draft-connolly-cfrg-xwing-kem-11.html#appendix-C)

The published V1–V4 cover all four v1.0 entries. Both readers test an
envelope descriptor at a signing boundary and a signing descriptor at
an envelope boundary with the candidate's own matching CID.

V4 gives P104-016 the exact native public-key bytes and CID to reproduce.
Its `p384-key-agreement-descriptor.kem-vector` uses consecutive octets
of encapsulation randomness, with `00…1f` for ML-KEM and
`20…4f` for the ephemeral P-384 scalar. P104-025 checks the complete
ciphertext and shared secret against this vector and the CFRG suite vectors
before freezing the KEM. [CFRG Appendix B.3](https://www.ietf.org/archive/id/draft-irtf-cfrg-concrete-hybrid-kems-04.html#appendix-B.3)

Selected values:

| Vector | Value |
| --- | --- |
| V1 DID | `did:obx:uAVUTQH7S069c_rF91QIJFvlK9fKZvrBus_XnglamQXXsazjdZx1WUHMs3cDvFVrlPVGmklUVwoqAi7VLGOAYGhe8Syc` |
| V1 block SHA-256 | `823d3d89e2cc05b4f40a1801f88d527d5d943523d303b89d83ee12496aa3753c` |
| V1 DID document, SHA-256 of JCS | `794ae1bd18cfb5eba6b32cd8f3503b4822cec71d8b79c40a9653404c5b200bc9` |
| V2 DID | `did:obx:uAVUTQFPq7ebTxXN6nnTAgDZuGMuDP4nIfzU-fgRRLTxoX8kwE-_BnaYJ-HMhDXvAaZ6NLkAHu-8ou3HAUR3DTZqQbDo` |
| V2 block SHA-256 | `8e8c21473691a53358574e6ae38e69a4c6fa497013ac3839382d351ceed66af8` |
| V2 DID document, SHA-256 of JCS | `f947d89bd6d2cfbf1c95a165054f0d9857fdef413e8b6541ac08349de623c288` |
| V3 CID text | `uAVUTQEv76nqqomPLD8cXKOzGKVNkfV8YZGZO2w-PT9uUwdNBcdlk3NjvwNWkVVAUMEX75klSuwFCy-Imj2dAH5mo_-o` |
| V4 CID text | `uAVUTQPT6myDJmonondzfHkWjvguuNJMYrFSmd3d9THcWJr4ZcVZj9vuQUsgD6T0e19SJ_b9JEXzpdRPR-0wq4FeuZdE` |

**Cross-checks (2026-11-29).**

| Value | Independent check | Result |
| --- | --- | --- |
| ML-DSA-87 public keys (V1, V2) | `aws-lc-rs` 1.18.1 `PqdsaKeyPair::from_seed` | Equal |
| X25519 public key (V3) | `aws-lc-rs` 1.18.1 | Equal |
| Ed448 public key (V1) | A separate implementation of RFC 8032 §5.2.5 in Python | Equal |
| Descriptor blocks, digests and CIDs (V1–V4), signing DID documents (V1 and V2) | Node and the Python ceremony reader | All reproduce the frozen bytes. Both readers return the agreement-key refusal for V3 and V4. |
| Native public key, ciphertext, shared secret and descriptor CID (V4) | A second diagnostic used Python `ecdsa` for P-384 and shared the generator's OpenSSL ML-KEM backend | Equal. The P104-025 RustCrypto and Noble prototype also matched V4. Node native qualification remains open. |
| Identifier refusals | A reference parser and the ABNF of section 3.2 | All refused; positives accepted |
| S1 signature | OpenSSL 3.6.4 and the P104-012 Rust backend | The deterministic ML-DSA and contextual Ed448 component bytes match S1. The checked Rust and Python readers verify the complete record. |
| SLH-DSA public key (V2) | OpenSSL 3.6.4 and the P104-012 Rust backend | The Rust signer restores the published key from the three seed components. |
| ML-KEM-768 public key (V3) | The generator derives this synthetic component with OpenSSL. Both descriptor readers admit its published bytes. | P104-027 owns independent ML-KEM component evidence. |

### 11. Registration

Draft entry for `methods/obx.json` in
[`w3c/did-extensions`](https://github.com/w3c/did-extensions), kept as
`registry-entry.json`:

```json
{
  "name": "obx",
  "status": "registered",
  "verifiableDataRegistry": "Ledger-independent: content-addressed key descriptors",
  "contactName": "Paweł Wilk",
  "contactEmail": "pw@gnu.org",
  "contactWebsite": "https://orbiplex.ai/",
  "specification": "https://github.com/diapod/orbidocs/blob/<commit>/doc/project/40-proposals/108-did-obx-method.md"
}
```

- The specification URL pins a commit, which protects the content's
  integrity, as the registry prefers.
- `verifiableDataRegistry` follows the `did:key` entry's
  "Ledger-independent" wording.
- The registry checklist (DID syntax, CRUD operations, Security
  Considerations, Privacy Considerations) maps to sections 3, 5, 8 and 9.

The separate term submissions under D10 use these definitions and the
complete [versioned context](108-did-obx-method/did-obx-v1.jsonld) from §6.4.

| Term and IRI | Kind | Definition |
| --- | --- | --- |
| `OrbiplexKeyDescriptor` · `https://docs.orbiplex.ai/ns/did-obx#OrbiplexKeyDescriptor` | DID verification method type | One composite signing key with a suite and public component bytes authenticated by the DID's descriptor CID. Every signing component must verify. |
| `keyDescriptor` · `https://docs.orbiplex.ai/ns/did-obx#keyDescriptor` | Type-scoped DID document property | JSON literal carrying the two-field descriptor. A verifier reconstructs the canonical block and compares its CID to the expected DID. |

## Trade-offs

### Decision record

| Decision | Status | Options considered | Consequences |
| --- | --- | --- | --- |
| D1. Method name `obx` | Selected under the project owner's delegation and accepted, 2026-11-29; replaces `opx` (P104 §7.6) | `opx`, `obx`, `orx`, others | Avoids the `did:op` near-miss and the crowded OPX field. Only documents needed renaming: Node code never used the name |
| D2. One verification method of type `OrbiplexKeyDescriptor` carrying the descriptor | Accepted by the project owner, 2026-11-29 | `Multikey` (no multicodec for the composites); one method per component (breaks AND semantics) | Generic DID libraries need an extension to use the key. The composite stays one unit |
| D3. Signing suites only as DID subjects | Accepted by the project owner with D2, 2026-11-29 | Admitting key-agreement descriptors with `keyAgreement` | A key-agreement key cannot pose as a subject. Its subject and purpose come from P104 §7.7 |
| D4. Static method without Update or Deactivate | Accepted by the project owner, 2026-11-29 | A history log with rotation, as in `did:vh` or `did:webvh` | Simple and registry-free. Status and continuity live in application documents (section 8.8) |
| D5. One text form and a fixed-prefix ABNF | Accepted by the project owner, 2026-11-29 | Accepting several multibase forms | No aliases in signed data. Case-sensitive storage required |
| D6. Four verification relationships | Accepted by the project owner, 2026-11-29 | `authentication` and `assertionMethod` only | Follows `did:key`. The relationships grant no Orbiplex permission (section 6.3) |
| D7. Namespace `https://docs.orbiplex.ai/ns/did-obx` for context and error types | Accepted by the project owner, 2026-11-29 | `w3id.org` redirect | The documentation owner maintains the URI and published bytes under P108-002 |
| D8. Signature mechanism restated in section 7 | Accepted by the project owner, 2026-11-29 | Normative reference to P104 only | External readers get a complete text. Vector S1 guards against drift |
| D9. Four descriptor suites in v1.0 | Accepted by the project owner, 2026-11-29 | Freeze six entries including the two provisional session suites, or delay the whole registry until P014 reviews the session schedule | Session additions follow P104-007/026 in v1.x. Existing blocks and CIDs are independent of those additions |
| D10. Register extension terms separately (OQ2) | Selected, 2026-11-29 | Keep the extension terms solely in the method-local vocabulary | Prepare the definitions and full versioned JSON-LD context for `OrbiplexKeyDescriptor` and `keyDescriptor`. The documentation owner retains the namespace and the identity owner tracks the two term entries separately from `obx` |
| D11. Use dated DID Resolution v1 results (OQ4) | Selected, 2026-11-29 | Use the v0.3 model cited by DID Core v1.1, or follow the unversioned editor’s draft | Sections 5.4–5.6 pin the v1 result model and error types from the dated draft. DID Core supplies the document model. Recheck §5 at P104-021 and reopen D11 if W3C changes or removes the dereferencing feature marked at risk |
| D12. Registry IP posture (OQ5) | Accepted by the project owner, 2026-11-29 | Make an additional project-wide royalty-free patent commitment | The authorized registrant personally confirms the required statement in P104-021. A separate patent commitment requires a rights-holder decision. Revisit before the first external implementation and by P104-021 at the latest |

The [DID Extensions registration policy](https://www.w3.org/TR/2026/NOTE-did-extensions-20261110/#the-registration-process)
asks the method registrant to affirm, to the best of their knowledge, that
the submission respects third-party rights. A known concern requires
written authorization from the rights holder under F/RAND terms.

### Further trade-offs

- **Opaque descriptor in JSON-LD.** Typing `keyDescriptor` as `@json` keeps
  the exact value but hides the components from RDF reasoning. Graph queries
  over components are not a goal.
- **Long DIDs.** At 100 characters, a DID is longer than `did:key` for
  Ed25519 (56). It is far shorter than the multi-kilobyte alternative and
  fixed in length.
- **No generic interoperability yet.** No Data Integrity cryptosuite or
  JOSE/COSE algorithm is defined for the composites. Outside Orbiplex, the
  method gives verifiable key resolution but no standard proof format
  (Open Question 3).

## Failure Modes and Mitigations

| Failure | Effect | Mitigation |
| --- | --- | --- |
| A resolver accepts a non-canonical identifier or block | Aliases for one key; signed data that compares unequal | Strict parser (section 3.4), canonical check (section 4.6), refusal vectors |
| A verifier checks one component | Forgery after a single-algorithm break | One verification method; section 7 requires every component |
| A backend signs with an empty context | Signatures that no conforming verifier accepts | Backend qualification under P104-012; vector S1 |
| A remote context replaces the embedded one | Changed term semantics | Embedded copy with its SHA-256; no run-time fetch |
| The namespace domain lapses | Dangling IRIs in documents and error types | Stable URI maintenance in P108-002 and an embedded context |
| A descriptor is withheld | `NOT_FOUND` | Self-contained artifacts carry descriptors; several sources |
| A compromised key cannot be deactivated | A valid document for a compromised key | Application status and freshness rules; succession (section 8.8) |
| A key-agreement descriptor is used as a subject | Confusion of key purposes | `NOT_A_SIGNING_KEY` in V3 and V4 |
| Sections 7 and P104 §7.2 drift apart | Two incompatible contracts | Change both together; vector S1 in both test suites |
| The registry rejects the name or the entry | Registration delayed | Name screen recorded; the method works unregistered |

## Open Questions

OQ1 and OQ2 are recorded in D7 and D10. OQ4 and OQ5 are recorded in D11
and D12. The remaining questions retain their original numbering.

- **OQ3. External proof format.** Should a Data Integrity cryptosuite or a COSE
   or JOSE profile for the composites follow, for use in Verifiable
   Credentials?

- **OQ6. Resolver interface.** Should resolver drivers, for example for public
   universal resolvers, accept caller-supplied descriptors through a named
   resolution option?

## Next Actions

1. Publish the context and error anchors under P108-002. Prepare the two
   D10 term submissions on their own registration track.
2. In P104-021, pin the publicly retrievable v1.0 snapshot commit after
   integration to `main` and obtain the authorized registrant's attestation
   before submission.
3. Before the pull request, check whether `https://www.w3.org/ns/did/v1.1`
   serves a final context. If its bytes differ from `v1.1rc1`, rerun the
   P108-001 scripts.

## Implementation Tracker

| ID | Task | Status | Depends on | Acceptance / owners |
| --- | --- | --- | --- | --- |
| P108-001 | JSON-LD context validation | done (2026-11-29) | — | Expand and compact the V1 and V2 documents with two independent JSON-LD 1.1 processors, using the embedded context and no network access. `keyDescriptor` expands to a JSON literal equal to the descriptor. Protected terms raise no error with the DID v1.1 context. **Evidence:** jsonld.js 9.0.0 (35/35 checks) and Ruby `json-ld` 3.3.2 (40/40), with identical N-Quads, run against DID context `v1.1rc1`; findings and scripts in section 6.4. Rerun if the final DID v1.1 context differs. Identity owner |
| P108-002 | Namespace and context publication | todo | D7 | Serve `did-obx-v1.jsonld` at the chosen URL as `application/ld+json`. The served bytes match the SHA-256 in section 6.4, and each error type of section 5.6 has a stable anchor. Documentation owner |
| P108-003 | Specification v1.0 | done (2026-11-29, local snapshot) | P104-016; P108-001; [P108 package licensing](108-did-obx-method/LICENSING.md) | The original local v1.0 snapshot is Orbidocs `441096b5` and Node `d4537b62aa73`. Orbidocs `45ce70eb` records the DID Resolution correction and package digests. The first branch review pinned the local method text at `291bd72c433671d8302410db2c235eec36431391`, with reader changes at Node `ce30e805427f`. The [branch review](104-post-quantum-cryptographic-migration.md#fed-crypto-review-20261129) repeated both readers and regenerated the context-checked publication package. The [follow-up review](104-post-quantum-cryptographic-migration.md#fed-crypto-followup-20261129) pins the revised §5.5–5.6 and D11 text at Orbidocs `f4d6a72f6e74d7454881d628683a262e38cd53a1`. Node `683ec1e4bb75` supplies the matching Rust and Python diagnostics. The holder approved the package grants in the linked licensing map. Both readers agree on the published document JCS digests and refusal types. The generator changed only the vector corpus version marker. The §7 signature ordering matches P104 R2, with root authorizations before C1 consents and full ASCII key ID order per class. The offline JSON-LD processors again agree byte for byte. Freeze field names and vectors for all four registry entries with P104-016. Check their CIDs, signing-versus-envelope use refusals and DID results in both readers. Reproduce the public bytes, descriptor CIDs and `NOT_A_SIGNING_KEY` results for V3 (1,216 bytes) and V4 (1,665 bytes in ML-KEM-first order). P104-016 depends on P104-003's X-Wing primitive and byte interoperability evidence. For V4 it takes the published `public-key-hex` as input. P104-025 regenerates that key from its seed and matches the frozen descriptor CID for native P-384 qualification. Share the §4.5 vectors with P104-016 and run them on matching-CID candidates with Rust and Python. Refuse the Ed448 identity, small-order and mixed-order keys at signing-descriptor validation. For the agreement-key reader, exercise both §4.6 inputs: accept V3 at its published CID and refuse its high-bit alias at the alias's own CID. With the same ML-KEM key, accept canonical 4 and refuse p and p+4 at their respective CIDs (p = 2^255 − 19). At agreement-key validation refuse compressed P-384 points, infinity, coordinates outside the field and off-curve points. Verify §7 ordering against R2, mark the specification v1.0 and record the local snapshot for P104-021. Leave the registry entry's public SHA as a placeholder until the public commit can be retrieved. Identity owner |
