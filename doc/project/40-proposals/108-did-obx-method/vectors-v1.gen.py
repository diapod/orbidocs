#!/usr/bin/env python3
"""Generate did:obx v1 test vectors (P108).

Inputs are fixed byte sequences, so every run produces the same keys,
descriptors, CIDs, DIDs and DID documents. Component public keys come from
OpenSSL (>= 3.5: ML-DSA, SLH-DSA, ML-KEM from seeds; Ed448 and X25519 from
PKCS#8 built here). V4 uses OpenSSL for deterministic ML-KEM-1024 and
P-384 ECDH. Python computes the hybrid combiner, canonical blocks, digests,
CIDs and DID documents with its standard library.

Usage: python3 -I vectors-v1.gen.py OPENSSL_BIN OUT_JSON
"""
import base64
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

OPENSSL = sys.argv[1]
OUT = Path(sys.argv[2])
work_dir = tempfile.TemporaryDirectory(prefix="obx-vectors-")
WORK = Path(work_dir.name)

DOMAIN_TAG = "orbiplex/key-descriptor/v1"
NS = "https://docs.orbiplex.ai/ns/did-obx#"
CID_PREFIX = bytes([0x01, 0x55, 0x13, 0x40])  # CIDv1, raw, sha2-512, 64 bytes
CONTEXTS = ["https://www.w3.org/ns/did/v1.1",
            "https://docs.orbiplex.ai/ns/did-obx/v1"]

# SPKI DER prefixes (algorithm identifier without parameters + BIT STRING).
SPKI = {
    "ML-DSA-87": bytes.fromhex("30820a32300b0609608648016503040313" "03820a2100"),
    "SLH-DSA-SHA2-256s": bytes.fromhex("3050300b0609608648016503040318" "034100"),
    "ML-KEM-768": bytes.fromhex("308204b2300b0609608648016503040402" "038204a100"),
    "ML-KEM-1024": bytes.fromhex("30820632300b0609608648016503040403" "0382062100"),
    "P-384": bytes.fromhex("3076301006072a8648ce3d020106052b81040022" "036200"),
    "ED448": bytes.fromhex("3043300506032b6571" "033a00"),
    "X25519": bytes.fromhex("302a300506032b656e" "032100"),
}
PKCS8 = {
    "ED448": bytes.fromhex("3047020100300506032b6571043b0439"),
    "X25519": bytes.fromhex("302e020100300506032b656e04220420"),
    "P-384": bytes.fromhex("304e020100301006072a8648ce3d020106052b81040022"
                            "043730350201010430"),
}


def seq(start: int, n: int) -> bytes:
    return bytes((start + i) & 0xFF for i in range(n))


def b64u(b: bytes) -> str:
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")


def run(*args: str, stdin: bytes | None = None) -> bytes:
    return subprocess.run([OPENSSL, *args], input=stdin, check=True,
                          capture_output=True).stdout


def spki_raw(alg: str, der: bytes) -> bytes:
    prefix = SPKI[alg]
    if not der.startswith(prefix):
        raise SystemExit(f"unexpected SPKI prefix for {alg}: {der[:24].hex()}")
    return der[len(prefix):]


def pub_from_seed(alg: str, seed: bytes) -> tuple[bytes, Path]:
    key = WORK / f"{alg}-{seed[:2].hex()}.pem"
    run("genpkey", "-algorithm", alg, "-pkeyopt", f"hexseed:{seed.hex()}",
        "-out", str(key))
    return spki_raw(alg, run("pkey", "-in", str(key), "-pubout",
                             "-outform", "DER")), key


def pub_from_pkcs8(alg: str, secret: bytes) -> tuple[bytes, Path]:
    key = WORK / f"{alg}-{secret[:2].hex()}.der"
    key.write_bytes(PKCS8[alg] + secret)
    return spki_raw(alg, run("pkey", "-inform", "DER", "-in", str(key),
                             "-pubout", "-outform", "DER")), key


def jcs(value) -> str:
    # Sufficient for this profile: ASCII strings, objects and arrays only.
    text = json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True)
    assert text.isascii()
    return text


def descriptor(suite: str, public_key: bytes) -> dict:
    return {"suite": suite, "public-key": b64u(public_key)}


def cid_of_block(block: bytes) -> bytes:
    return CID_PREFIX + hashlib.sha512(block).digest()


def identifiers(block: bytes) -> dict:
    cid = cid_of_block(block)
    text = "u" + b64u(cid)
    return {
        "block-sha256": hashlib.sha256(block).hexdigest(),
        "digest-sha512": cid[4:].hex(),
        "cid-bytes": cid.hex(),
        "cid-text": text,
        "key-id": "orbiplex:key:" + text,
        "did": "did:obx:" + text,
    }


def did_document(did: str, desc: dict) -> dict:
    vm = did + "#key"
    return {
        "@context": CONTEXTS,
        "id": did,
        "verificationMethod": [{
            "id": vm,
            "type": "OrbiplexKeyDescriptor",
            "controller": did,
            "keyDescriptor": desc,
        }],
        "authentication": [vm],
        "assertionMethod": [vm],
        "capabilityInvocation": [vm],
        "capabilityDelegation": [vm],
    }


def positive(name: str, suite: str, components: list, use: str) -> dict:
    public_key = b"".join(c["public-key-bytes"] for c in components)
    desc = descriptor(suite, public_key)
    block = jcs([DOMAIN_TAG, desc]).encode("ascii")
    ids = identifiers(block)
    vec = {
        "name": name,
        "suite": suite,
        "suite-use": use,
        "components": [{k: v for k, v in c.items() if k != "public-key-bytes"}
                       for c in components],
        "public-key-length": len(public_key),
        "public-key-hex": public_key.hex(),
        "descriptor": desc,
        "block": block.decode("ascii"),
        **ids,
    }
    if use == "signing":
        doc = did_document(ids["did"], desc)
        vec["did-document"] = doc
        vec["did-document-jcs-sha256"] = hashlib.sha256(
            jcs(doc).encode("ascii")).hexdigest()
        vec["expected"] = "resolves"
    else:
        vec["expected"] = {"error": "https://www.w3.org/ns/did#INVALID_DID",
                           "refined": NS + "NOT_A_SIGNING_KEY"}
    return vec


# --- V1: mldsa87+ed448@v1 (participant and node identity suite) ----------
mldsa_seed_1 = seq(0x00, 32)
ed448_secret = seq(0x20, 57)
mldsa_pk_1, mldsa_key_1 = pub_from_seed("ML-DSA-87", mldsa_seed_1)
ed448_pk, ed448_key = pub_from_pkcs8("ED448", ed448_secret)
assert len(mldsa_pk_1) == 2592 and len(ed448_pk) == 57
assert ed448_pk[-1] & 0x7F == 0
v1 = positive("v1-mldsa87-ed448", "mldsa87+ed448@v1", [
    {"algorithm": "ML-DSA-87", "seed-hex": mldsa_seed_1.hex(),
     "public-key-sha256": hashlib.sha256(mldsa_pk_1).hexdigest(),
     "public-key-bytes": mldsa_pk_1},
    {"algorithm": "Ed448", "secret-hex": ed448_secret.hex(),
     "public-key-hex": ed448_pk.hex(), "public-key-bytes": ed448_pk},
], "signing")

# --- V2: mldsa87+slhdsa-sha2-256s@v1 (Guardian suite) --------------------
mldsa_seed_2 = seq(0x60, 32)
slh_seed = seq(0x80, 96)  # SK.seed || SK.prf || PK.seed
mldsa_pk_2, _ = pub_from_seed("ML-DSA-87", mldsa_seed_2)
slh_pk, _ = pub_from_seed("SLH-DSA-SHA2-256s", slh_seed)
assert len(slh_pk) == 64 and slh_pk[:32] == slh_seed[64:]
v2 = positive("v2-mldsa87-slhdsa-sha2-256s", "mldsa87+slhdsa-sha2-256s@v1", [
    {"algorithm": "ML-DSA-87", "seed-hex": mldsa_seed_2.hex(),
     "public-key-sha256": hashlib.sha256(mldsa_pk_2).hexdigest(),
     "public-key-bytes": mldsa_pk_2},
    {"algorithm": "SLH-DSA-SHA2-256s",
     "seed-hex": slh_seed.hex(), "seed-layout": "SK.seed || SK.prf || PK.seed",
     "public-key-hex": slh_pk.hex(), "public-key-bytes": slh_pk},
], "signing")

# --- V3: x25519-mlkem768@v1 (key agreement; not a did:obx subject) -------
mlkem_seed = seq(0x00, 64)  # d || z
x25519_secret = seq(0x40, 32)
mlkem_pk, _ = pub_from_seed("ML-KEM-768", mlkem_seed)
x25519_pk, _ = pub_from_pkcs8("X25519", x25519_secret)
assert len(mlkem_pk) == 1184 and len(x25519_pk) == 32
v3 = positive("v3-x25519-mlkem768-key-agreement", "x25519-mlkem768@v1", [
    {"algorithm": "ML-KEM-768", "seed-hex": mlkem_seed.hex(),
     "seed-layout": "d || z",
     "public-key-sha256": hashlib.sha256(mlkem_pk).hexdigest(),
     "public-key-bytes": mlkem_pk},
    {"algorithm": "X25519", "secret-hex": x25519_secret.hex(),
     "public-key-hex": x25519_pk.hex(), "public-key-bytes": x25519_pk},
], "key-agreement")

# --- V4: native MLKEM1024-P384 (concrete-hybrid-kems-04, CG) ------------
packed_seed = seq(0, 32)
encap_randomness = seq(0, 80)
expanded = hashlib.shake_256(packed_seed).digest(112)
ek_pq, dk_pq = pub_from_seed("ML-KEM-1024", expanded[:64])
ek_t, dk_t = pub_from_pkcs8("P-384", expanded[64:])
ct_t, _ = pub_from_pkcs8("P-384", encap_randomness[32:])
# Both 48-byte scalars in this public fixture are in [1, n-1].
ss_file = WORK / "v4-mlkem-secret.bin"
ct_pq = run("pkeyutl", "-encap", "-inkey", str(dk_pq),
            "-pkeyopt", f"hexikme:{encap_randomness[:32].hex()}", "-secret", str(ss_file))
ss_pq = ss_file.read_bytes()
ephemeral_pub = WORK / "v4-ephemeral.der"
ephemeral_pub.write_bytes(SPKI["P-384"] + ct_t)
ss_t = run("pkeyutl", "-derive", "-keyform", "DER", "-inkey", str(dk_t),
           "-peerform", "DER", "-peerkey", str(ephemeral_pub))
assert len(ek_pq) == len(ct_pq) == 1568 and len(ek_t) == len(ct_t) == 97
assert len(ss_pq) == 32 and len(ss_t) == 48
ss = hashlib.sha3_256(ss_pq + ss_t + ct_t + ek_t + b"MLKEM1024-P384").digest()
v4 = positive("v4-mlkem1024-p384-key-agreement", "p384-mlkem1024@v1", [
    {"algorithm": "ML-KEM-1024", "public-key-sha256": hashlib.sha256(ek_pq).hexdigest(),
     "public-key-bytes": ek_pq},
    {"algorithm": "P-384", "public-key-hex": ek_t.hex(), "public-key-bytes": ek_t},
], "key-agreement")
v4["kem-vector"] = {
    "seed-hex": packed_seed.hex(),
    "encapsulation-randomness-hex": encap_randomness.hex(),
    "public-key-sha256": hashlib.sha256(ek_pq + ek_t).hexdigest(),
    "ciphertext-hex": (ct_pq + ct_t).hex(),
    "ciphertext-sha256": hashlib.sha256(ct_pq + ct_t).hexdigest(),
    "shared-secret-hex": ss.hex(),
}

# --- Proof-of-control signature vector over V1 ---------------------------
cid_1 = bytes.fromhex(v1["cid-bytes"])
domain = "did-obx-test-vector.v1"
ctx = (f"orbiplex/sig/v1:{v1['suite']}:{domain}".encode("ascii")
       + b"\x00" + cid_1)
assert len(ctx) <= 255
message = b"did:obx v1 proof-of-control test message"
msg_file = WORK / "msg.bin"
msg_file.write_bytes(message)
sig_mldsa = run("pkeyutl", "-sign", "-rawin", "-inkey", str(mldsa_key_1),
                "-in", str(msg_file), "-pkeyopt", "deterministic:1",
                "-pkeyopt", f"hexcontext-string:{ctx.hex()}")
sig_ed448 = run("pkeyutl", "-sign", "-rawin", "-keyform", "DER",
                "-inkey", str(ed448_key), "-in", str(msg_file),
                "-pkeyopt", "instance:Ed448",
                "-pkeyopt", f"hexcontext-string:{ctx.hex()}")
assert len(sig_mldsa) == 4627 and len(sig_ed448) == 114
signature = {
    "name": "s1-proof-of-control-v1",
    "did": v1["did"],
    "verification-method": v1["did"] + "#key",
    "domain": domain,
    "message-hex": message.hex(),
    "context-hex": ctx.hex(),
    "context-length": len(ctx),
    "record": {"suite": v1["suite"], "key/id": v1["key-id"],
               "mldsa87": b64u(sig_mldsa), "ed448": b64u(sig_ed448)},
    "note": "ML-DSA-87 signed with the deterministic variant (FIPS 204, "
            "rnd = 0^32) for reproducibility; verifiers accept hedged "
            "signatures too. Ed448 is deterministic.",
    "expected": "valid",
}

# --- Negative identifier vectors -----------------------------------------
cid_text = v1["cid-text"]
alphabet = ("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
            "0123456789-_")
last = cid_text[-1]
nonzero_tail = alphabet[alphabet.index(last) | 0x01]
digest_1 = cid_1[4:]
b32 = base64.b32encode(cid_1).decode("ascii").rstrip("=").lower()
B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
n = int.from_bytes(cid_1, "big")
b58 = ""
while n:
    n, r = divmod(n, 58)
    b58 = B58[r] + b58
pad = "=" * (-len(b64u(cid_1)) % 4)
invalid = "https://www.w3.org/ns/did#INVALID_DID"
negative_ids = [
    ("base58btc-form", "did:obx:z" + b58, "multibase prefix other than u"),
    ("base32-form", "did:obx:b" + b32, "multibase prefix other than u"),
    ("padded", "did:obx:" + cid_text + pad, "base64url padding"),
    ("nonzero-unused-bits", "did:obx:" + cid_text[:-1] + nonzero_tail,
     "text differs from the canonical re-encoding"),
    ("truncated", "did:obx:" + cid_text[:-4], "wrong length"),
    ("trailing-byte", "did:obx:u" + b64u(cid_1 + b"\x00"), "trailing bytes"),
    ("codec-dag-cbor", "did:obx:u" + b64u(bytes([1, 0x71, 0x13, 0x40]) + digest_1),
     "content codec other than raw (0x55)"),
    ("hash-sha2-256", "did:obx:u" + b64u(bytes([1, 0x55, 0x12, 0x20]) + digest_1[:32]),
     "hash function other than sha2-512"),
    ("non-minimal-varint", "did:obx:u" + b64u(bytes([1, 0xD5, 0x00, 0x13, 0x40]) + digest_1),
     "non-minimal varint for the codec"),
    ("cid-version-0", "did:obx:u" + b64u(bytes([0, 0x55, 0x13, 0x40]) + digest_1),
     "CID version other than 1"),
    ("uppercase-method", "did:OBX:" + cid_text, "method name must be lowercase"),
    ("case-folded-id", "did:obx:" + cid_text.lower(),
     "identifier is case-sensitive; folding changes the bytes"),
    ("whitespace", "did:obx:" + cid_text + " ", "character outside idchar"),
]
negative_identifiers = [
    {"name": name, "did": did, "reason": reason, "expected": {"error": invalid}}
    for name, did, reason in negative_ids
]

# --- Negative resolution vectors -----------------------------------------
not_found = "https://www.w3.org/ns/did#NOT_FOUND"
dup = ('["orbiplex/key-descriptor/v1",{"public-key":"%s","suite":"%s",'
       '"suite":"%s"}]' % (v1["descriptor"]["public-key"], v1["suite"],
                           v1["suite"]))
extra = jcs([DOMAIN_TAG, {**v1["descriptor"], "label": "node-a"}])
spaced = json.dumps([DOMAIN_TAG, v1["descriptor"]]).encode("ascii")
bad_ed = bytearray(ed448_pk)
bad_ed[-1] |= 0x01
bad_desc = descriptor(v1["suite"], mldsa_pk_1 + bytes(bad_ed))
bad_block = jcs([DOMAIN_TAG, bad_desc]).encode("ascii")
short_desc = descriptor(v1["suite"], mldsa_pk_1 + ed448_pk[:-1])
short_block = jcs([DOMAIN_TAG, short_desc]).encode("ascii")
unknown_desc = descriptor("mldsa87+ed25519@v1", mldsa_pk_1 + ed448_pk[:32])
unknown_block = jcs([DOMAIN_TAG, unknown_desc]).encode("ascii")
negative_resolution = [
    {"name": "descriptor-for-another-did", "did": v1["did"],
     "candidate": {"delivery": "bytes-by-cid", "block": v2["block"]},
     "reason": "candidate hash differs from the DID; discarded",
     "expected": {"error": not_found}},
    {"name": "duplicate-member", "did": v1["did"],
     "candidate": {"delivery": "json-value", "text": dup},
     "reason": "duplicate member name refused before map construction",
     "expected": {"error": not_found}},
    {"name": "unknown-field", "did": v1["did"],
     "candidate": {"delivery": "json-value", "text": extra},
     "reason": "closed schema; candidate refused",
     "expected": {"error": not_found}},
    {"name": "non-canonical-bytes-by-cid",
     "did": "did:obx:u" + b64u(cid_of_block(spaced)),
     "candidate": {"delivery": "bytes-by-cid", "block": spaced.decode("ascii")},
     "reason": "hash matches but the block is not canonical JCS",
     "expected": {"error": invalid, "refined": NS + "INVALID_KEY_DESCRIPTOR"}},
    {"name": "ed448-low-bits-set",
     "did": "did:obx:u" + b64u(cid_of_block(bad_block)),
     "candidate": {"delivery": "bytes-by-cid", "block": bad_block.decode("ascii")},
     "reason": "Ed448 public key with a non-zero low bit in the last byte",
     "expected": {"error": invalid, "refined": NS + "INVALID_KEY_DESCRIPTOR"}},
    {"name": "wrong-key-length",
     "did": "did:obx:u" + b64u(cid_of_block(short_block)),
     "candidate": {"delivery": "bytes-by-cid", "block": short_block.decode("ascii")},
     "reason": "public key one byte short of 2,649",
     "expected": {"error": invalid, "refined": NS + "INVALID_KEY_DESCRIPTOR"}},
    {"name": "unknown-suite",
     "did": "did:obx:u" + b64u(cid_of_block(unknown_block)),
     "candidate": {"delivery": "bytes-by-cid", "block": unknown_block.decode("ascii")},
     "reason": "suite outside the resolver's registry",
     "expected": {"error": "https://www.w3.org/ns/did#FEATURE_NOT_SUPPORTED",
                  "refined": NS + "UNSUPPORTED_SUITE"}},
    {"name": "no-candidate", "did": v1["did"], "candidate": None,
     "reason": "no source returned the descriptor",
     "expected": {"error": not_found}},
]

out = {
    "spec": "P108 did:obx method, vectors v1",
    "status": "provisional until P104-016 freezes the descriptor schema",
    "generator": {"script": "vectors-v1.gen.py",
                  "openssl": run("version").decode().strip()},
    "positive": [v1, v2],
    "key-agreement-descriptor": v3,
    "p384-key-agreement-descriptor": v4,
    "signature": signature,
    "negative-identifiers": negative_identifiers,
    "negative-resolution": negative_resolution,
}
OUT.write_text(json.dumps(out, indent=2, ensure_ascii=True) + "\n")
print(json.dumps({k: v1[k] for k in ("did", "block-sha256",
                                     "did-document-jcs-sha256")}, indent=2))
print(v2["did"], v3["did"], sep="\n")
