# Proposal 110: Federation Bootstrap Without Public DNS

Status: **Proposed (Draft)**

Date: **2026-12-13**

Based on:
- `doc/project/10-challenges/091-predictable-operator-configuration.md`
- `doc/project/30-stories/story-001-swarm-node-onboarding.md`
- `doc/project/40-proposals/014-node-transport-and-discovery-mvp.md`
- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`
- `doc/project/40-proposals/104-post-quantum-cryptographic-migration.md`

## Executive Summary

Can a fresh node reach its official Seed Directory and read a published
rumor on Agora after the directory changes IP, with public DNS disabled?
Test OpenDHT as an optional carrier of signed address records. Keep
the directory as the source of service discovery. Test WSS separately.
An independent [document read](#document-retrieval) exercises the signed
P105 index and retrieves normative texts through Agora or Artifact Delivery.

This experiment is outside P104-011, hard MVP and alpha release gates.
It changes no runtime or schema. Grouping directory URLs in revised v1
[P076-046](076-federation-identity-and-network-selector.md#distributed-bootstrap)
has independent value and proceeds even if the experiment fails.
The [P105-005 route tests](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#routes)
cover direct HTTPS only. Keep both discovery fields out of revised v1.

## Context and Problem Statement

A signed hostname alone leaves bootstrap dependent on a resolver.
Start with the HTTPS Seed Directory to reach the catalog. Support a WSS
seed peer as a separate entry point. A service ID alone cannot open a
socket when its passport gives only a hostname. For the first downstream
read, carry the relay's signed IPs through
[P025-012](025-seed-directory-as-capability-catalog.md#service-route-hints).
No per-service DHT registration is required.

## Proposed Model {#distributed-endpoint-discovery}

The proposed [P076-047 entry](076-federation-identity-and-network-selector.md#distributed-bootstrap-methods)
fixes one expected directory node, an ordered set of HTTPS endpoints
and each endpoint's permitted discovery methods. A peer keeps one URL.
Derive `role` from the entry, never from a network reply:

| Proposed P076-047 field | Role in the lookup | Result consumer |
| --- | --- | --- |
| `seed-directory-bootstrap[].endpoints[].endpoint` | `seed-directory` | HTTPS client for the selected directory |
| `bootstrap-seed-peers[].endpoint-url` | `seed-peer` | WSS dialer for the selected peer |

The node signs its own address changes. Treat the distributed hash
table (DHT) as an untrusted source of candidates. Anyone may submit
bytes at a bucket. Verify each claim independently.
[P105](105-swarm-genesis-founding-ceremony.md) supplies a pinned genesis
digest stable across verified successor packs. Two federations can use
the same federation ID. With unverified continuity, leave this method
off. Never learn the root, expected identity or first overlay contacts
from the lookup being attempted.

**Candidate derivation for the experiment.** Reuse JCS and SHA-512
from [P104 §7.6](104-post-quantum-cryptographic-migration.md#key-descriptors).
`genesis` is unpadded base64url of the 32-byte P105 genesis pack digest.
`node` is the canonical, case-sensitive `node:did:obx:u…` from
[P104 §7.3](104-post-quantum-cryptographic-migration.md#73-keys-and-identifiers).

```text
scope = ["orbiplex/endpoint-discovery/v1", genesis, role, node]
lookup = SHA2-512(UTF8(JCS(scope)))
opendht_key = first 20 bytes of lookup
```

Pass those bytes directly, without hashing the hex string, as an
[OpenDHT InfoHash](https://github.com/savoirfairelinux/opendht/blob/master/include/opendht/infohash.h).
The short index only selects a bucket. Check the full scope even on a
cache hit. The node ID already commits to its public descriptor. Keep
mutable locations outside the [P108 DID document](108-did-obx-method.md).
A key change needs P014 succession and an authorized change of the
expected identity. A newer advertisement cannot perform either operation.

**Stable across renames.** The node's signing identity comes from its
descriptor. DNS names are mutable aliases. Do not mix the hostname,
URL, address, certificate, network profile, endpoint order or current
pack digest into either key derivation. Genesis pins the original file,
including any initial names, once. Always reuse that immutable lineage
pin across successor packs. Replacing a DNS alias changes the authorized
route data and TLS checks. It leaves the node ID, lookup key and stored
sequence history intact. No key announcement is needed in the pack.

**OD01 lookup examples.** Use the synthetic digest bytes `00` through
`1f` in order and prefix the [P108 V1](108-did-obx-method.md#10-test-vectors)
DID with `node:`. These examples test derivation only.

| Role | JCS bytes | Raw OpenDHT key shown in hex |
| --- | ---: | --- |
| `seed-directory` | 205 | `cce6305ce7f6fe37740f869cddf8d7a4de78c6f8` |
| `seed-peer` | 200 | `dc74292410767b38cb5730225a00be4c1ed5288d` |

**One signed fact across carriers.** With P104-013, define a versioned
profile of the [P014 advertisement](014-node-transport-and-discovery-mvp.md#2-discovery-baseline).
Bind the full scope, federation selector, advertisement ID, sequence,
issue and expiry times and a bounded set of exact logical URLs with
their permitted IPv4/IPv6 addresses. Require a match to the selected
URL and role before use. Carry the public descriptor for offline
verification. Match its CID to the expected node and verify both
`mldsa87+ed448@v1` components under
[P104 §7.2](104-post-quantum-cryptographic-migration.md#72-composite-records).
P014 owns the signed projection and signing domain. Store the same
verified bytes across carriers. Keep OpenDHT metadata outside the
signature. Leave the existing Ed25519/CBOR profile of
`node-advertisement.v1` unchanged. The catalog can reuse the projection
for an HTTPS service with a separate capability binding. Only the two
roles above have a DHT key in this experiment.

### Service routes in the catalog {#service-route-vector}

For P025-012 use a separate sequence per (genesis, serving node,
capability ID). All directories and clients track the same stream across
aliases, passport renewals and replacements. Keep its high-water mark
and conflicts separate from the P025 registration sequence and both
bootstrap roles. Recheck the current passport before using any route.
Use the same address, validity, conflict and restart checks below.

Candidate OD01 vector for the service profile. Use the same genesis
and node as above. Sign `M` with the serving node under the P104 §7.2
domain `orbiplex/service-route/v1`. The proof is outside `M`.

```text
service = ["orbiplex/service-route/v1", genesis, node, "agora.relay"]
M = UTF8(JCS([service, passport_id, passport_digest, endpoint,
              addresses, sequence, issued, expires]))
```

Use the unpadded base64url SHA-512 digest of the complete signed
passport encoded with JcsV1, exact `scope.endpoint`, an ordered IP
list and Unix seconds. Apply the sequence rule below using `issued`
as the issue time. Use the route only while `issued <= now < expires`
and its passport binding is current. A new binding needs a higher
route sequence.
The serialization fixture substitutes digest bytes `00` through `3f`,
uses `passport:capability:relay-1`, `https://relay.orbiplex.example`,
`["127.0.0.1"]`, sequence 7 and times 100 and 200. Expect 375 bytes
and the following SHA-512 hex digest (join the lines):

```text
6d2e170edeed2c89ddd02bf2f5997d177e8c7e370403c34d051f1a27ec4ecf82
1f9e4f2098e970039dbf191f4fdef9edbda26bc198915ea4750b1a4483f7f644
```

This byte fixture supplies no authority. For verification pair the
route with a real signed test passport and recompute its digest. Only
the catalog carries this route. Never derive a DHT key from `service`.

### Several networks, one publication

Resolve every network name through the signed P076-047 table. Use
its exact native OpenDHT network ID and independent literal contacts
for both publishing and reading. Keep connectivity and storage separate.
Disable the method if the adapter cannot enforce the selected ID.
Publish identical signed bytes at the same key on each authorized
network. Per-URL lists constrain route use. Every published copy exposes
**all** URLs and addresses to that network. Require publisher consent
for that disclosure. Withhold an ineligible copy. Never sign different
subsets at the same sequence. An outage of one network must not suppress
refresh on the others. Profile names alone do not demonstrate independent
infrastructure.

## Trade-offs

Try [OpenDHT](https://github.com/savoirfairelinux/opendht) first. Its ordinary
`put` and `get` can carry application bytes. Its
[64 KiB value limit](https://github.com/savoirfairelinux/opendht/blob/master/include/opendht/value.h)
makes a single value plausible. The node public key and signatures alone
take 2,649 + 4,627 + 114 = 7,390 raw bytes. Measure the encoded value and
actual transfer. Native `putSigned` cannot replace the Orbiplex verifier.
[Pkarr](https://github.com/pubky/pkarr/blob/main/docs/introduction.md)
uses Ed25519 and a [BEP 44](https://www.bittorrent.org/beps/bep_0044.html)
budget of about 1,000 bytes. Reconsider it only for a separately bound
hint. [libp2p Kademlia](https://github.com/libp2p/specs/blob/master/kad-dht/README.md)
allows application record validation. Revisit it if operating an Orbiplex
overlay warrants its bootstrap and maintenance costs. Neither alternative
requires changing the DID method.

## Failure Modes and Mitigations

| Failure | Required behavior |
| --- | --- |
| Unrelated values exhaust a read budget | Keep the highest authenticated sequence observed so far. Report the cutoff. An unseen update remains possible. |
| A newer authentic record has expired or its addresses are locally excluded | Persist the new sequence. Withhold the unusable routes and reject every older copy, including cached ones. |
| Overlay omits a newer value | Enforce persistent sequence and expiry. Even a complete read cannot prove freshness beyond what was observed. |
| Wrong network or unreachable contacts | Reject a mismatched binding. Skip an unavailable network within budget. Never join a default public overlay. |
| One network cannot receive the entire URL set | Withhold publication there. Do not fork the signed history or silently disclose a subset. |
| Address or identity changes | Recheck the URL against current authorization and verify the service on a fresh connection. A route update cannot change authority. |

## Open Questions

- Does the integrated adapter preserve the configured network ID at
  both bounds and keep two overlays separate in operation? A configurable
  ID alone cannot demonstrate isolation.
- Can it transfer the maximum signed record within the agreed budgets
  on supported targets?
- Which contact diversity, refresh interval and read limits are viable
  for a real deployment? Keep public operation out of the first trial.

## Next Actions

Freeze the vectors, then run the isolated trial. A negative result
stops carrier integration. A positive result permits review of a
separate pack revision under P076-047. Neither result changes P108.

## Implementation Recommendations

**Reuse first.** The Node workspace manifests and lock at `0380d211a`
list none of the three DHT clients. Check the upstream OpenDHT Rust
binding against the required binary operations before adding a dependency.
Confine native code, network membership, republishing and cancellation to
an optional adapter. Pass a verified overlay configuration, binary key, public
bytes and I/O limits. Use throwaway DHT identities if needed. Keep all Orbiplex
private keys with the [signer](037-generic-signing-service.md).

1. Reuse P104-016/017 for the descriptor and expected DID, P104-020 for
   the composite record and P014 for the signed projection. Extend the
   advertisement ingress and egress owners in `network/src/lib.rs` with
   strict parsing and Schema Gate at both edges. Exercise both directions
   with the same vectors. Do not fork the codec for the DHT.

2. Reuse P014's durable sequence handling. Keep one allocator per
   publisher and preserve the v1 stream. Track each (genesis, node,
   role) independently across carriers, networks and aliases. Use the
   separate capability scope above for service routes. Make two decisions
   in order.

    **Record the sequence.** Require complete, structurally valid bytes,
    the expected scope and signing identity, both valid signatures and
    an issue time at or before `now`. Partial, malformed, foreign,
    unauthenticated or future-dated records cannot advance the floor.
    Persist the highest sequence and the digest of its complete signed
    payload, excluding randomized proofs, before testing usability.
    Even a record first seen after expiry or blocked by local policy
    raises the floor if newer. Distinct digests at the floor quarantine
    the stream across restarts, even if only one payload is usable.
    Only a higher authenticated, non-future record supersedes the
    conflict. Identical repeats can add provenance without changing
    the floor. Expiry and local policy changes never lower it.

    **Select a route.** Consider only the unconflicted record at the
    floor. Require a bounded lifetime, current authority and
    `advertised-at <= now < expires-at`. For bootstrap intersect its
    signed URLs with those allowed by the effective pack on the
    network of observation. Ignore well-formed unknown URLs individually.
    Apply local address policy before dialing. If nothing qualifies,
    this stream supplies no route. Never reuse a lower sequence from
    another network, cache or pooled connection. A later policy change
    can make the current record usable while it remains valid.

    On a time, candidate, byte or verification cutoff, apply both steps
    to records already verified, including cached evidence. Report the
    cutoff, counts, durable floor and route decision separately. Reserve
    time to connect within the total budget. Try another permitted
    method or report isolation if necessary. Stop on cancellation or
    withdrawal.

3. Share a pure route decision across clients. Given verified policy,
   logical URL, expected subject, scoped evidence, time and budget,
   return bounded socket candidates with expiry and evidence references
   or a typed refusal. Recheck on retries and connection reuse. Discard
   pooled connections on route replacement, expiry or withdrawal. Keep
   [P056](056-orbiplex-tls-trust-policy.md) verification tied to the
   original URL. Never take a TLS name, trust root or pin from the DHT.
   Reject out-of-policy addresses and redirects before following them.
   A DHT hit alone triggers no probe. Require an operator-authorized
   bootstrap to a configured target under bounded egress policy.
   Enforce [P043](043-node-address-attestation-fallback.md) for WSS.

4. Default off. Authorize lookup and publication separately. A public
   address record and even a lookup can disclose an association with a
   federation. Publish only a reviewed public endpoint set, never private
   routes, participant or nym material, mailbox hints or credentials.
   If a signed advertisement contains excluded data, withhold it intact.
   Stop refresh on withdrawal. Copies may outlive local removal.

## Acceptance Criteria

### First experiment {#opendht-acceptance}

Run publisher and reader as independent processes with separate
stores on a real isolated OpenDHT overlay. Give them a trusted fixture
for the P076-047 name, network ID and contact table.
Use only those literal IP and port pairs to join. Require independently
reachable peers without the target, public DNS or a directory. This trial
needs no production pack. Disable automatic public bootstrap and egress
outside the test network.
Use synthetic identities and isolated addresses. Start with only trusted
scope and policy fixtures, no current target IP, shared store, cached
descriptor or directory access. Pin library version, value type, TTL,
refresh and budgets for time, candidates, bytes, signature checks and
retries before running. Use distinct value IDs for competing publications.
OpenDHT order, native sequence and retention have no application authority.
Run both roles, starting with the directory. Test the same label with
a different local network ID. Refuse the remap before I/O. Show that
two overlays with IDs `1` and `4294967295` have separate state and
traffic. Confirm each ID survives the binding unchanged and that an
unrepresentable ID never selects the public network.

| Case | Observable result |
| --- | --- |
| OD01 · Derive | Independent Rust and Python vectors agree on scope bytes, full digest, raw OpenDHT key, signed preimage and verification outcome. Changing the genesis digest, role or node changes the lookup. The same node can serve both roles without cross-routing or suppressing either sequence history. Changing DNS aliases, endpoint order or network profile in the same lineage preserves both full digest and lookup key. Reproduce the [catalog vector](#service-route-vector) and verify a separately signed service route. Reject a swapped capability. Withhold a route with a mismatched passport or at expiry equality. Apply OD03 to the service sequence too. Neither a changed alias nor a replacement passport resets its sequence. No service lookup key is produced. |
| OD02 · Publish and move | Publish a maximum-size profile fixture at sequence 1. The other process retrieves the exact bytes with ordinary `get` and verifies offline. Change the address at sequence 2 under the same key. The reader selects 2 with unchanged trust inputs. Record encoded size, readback and expiry. A successful `put` alone fails this case. |
| OD03 · Competing values | Start with usable sequence 1. A foreign scope, wrong role or descriptor, malformed URL, missing signature component, tampered high sequence or future issuance leaves the floor at 1. In separate runs first see authentic 2 at expiry equality, after expiry or with all addresses locally denied. Each raises the floor to 2 with no usable route, even while 1 remains valid. Two authenticated payloads at 2 conflict in either order, even when one is expired. |
| OD04 · Restart | Restart publisher and reader. Repeat OD03's unusable cases with 1 cached and replayed from another network. Retain floor 2 and reject 1 without dialing. Lifting a local restriction can admit still-current 2. A duplicate cannot renew expiry or clear a conflict across restart. A usable 3 restores routing through the P014 update path. |
| OD05 · Failure and exposure | Withhold replies, exceed each budget and interrupt refresh. Surround a valid record with invalid values. Cut the read after verification, including midway through a higher record. Use only a route at the observed floor, report partial results and retain the floor after restart. A complete authenticated but expired higher record before cutoff suppresses the older route. Cut before any valid record with an empty cache and get no route. A conflict observed before cutoff still quarantines. Republishing cannot extend signed expiry. Withdrawal stops subsequent puts. Observe zero automatic probes, no excluded bytes on egress, no public bootstrap and no DHT traffic with discovery disabled. |

Run OD01–05 diagnostically before any evidence campaign. If an intact
maximum-profile record cannot round-trip within budget, record that
negative result and revisit the carrier. Do not drop a signature, fetch
a missing descriptor silently or add fragmentation to pass the trial.

### Bootstrap without public DNS {#dns-independent-bootstrap}

**Integrate the directory first.** After
[P076-047](076-federation-identity-and-network-selector.md#distributed-bootstrap-methods),
pass the verified URL and admitted socket addresses to the existing
Seed Directory client builders. Reuse `HttpClientBuilder::resolve_to_addrs`
in `http-runtime` where applicable (see the model package installer's
`source.rs`). Scope overrides to one service and policy. Prove the actual
remote socket for hostname and literal-IP URLs. A host override alone
may not handle a literal. If necessary supply the destination at the
connector. Apply this boundary to revocation reads and Agora as well.
Avoid a global DNS hook. Check configured pins during TLS, before sending
HTTP bytes. Keep certificate verification, SNI where applicable, HTTP
authority, scheme, port and path intact. For WSS pass admitted addresses
to `network::connect_peer_stream` instead of resolving the host again.
Keep the existing TLS and P014 peer handshake.

Use the [P054 source](054-user-maintained-federated-seed-directory.md#directory-source-identity)
as the unit of selection and quorum. Feed its endpoints to a single
bounded plan under [P076-047](076-federation-identity-and-network-selector.md#distributed-bootstrap-methods).
Reserve time and attempts for the DHT phase when enabled. Bound each
DNS, socket, TLS, proof and overlay attempt within the shared deadline.
Attempt a given (URL, IP, port) only once per pass regardless of how it
was found. Close the failed connection. Rebuild the request against the
next authorized URL with its own TLS constraints. Replay only eligible
discovery reads, never writes or credentials across origins.

**Live acceptance in an isolated network.** Use the normal daemon with a
verified pack and lineage, locally available trust material and explicit
operator consent. Use unresolvable test names for directory, relay and
peer. Obtain all initial overlay IDs and literal contacts from the
verified pack, with no operator address file. Empty the route, DNS
and application caches. Exclude hosts-file mappings, proxies and shared
connections. Deny external egress and trace resolver calls, DHT keys and
actual destinations without retaining credentials or message bodies.
The DNS-free run allows only `opendht` for the tested bootstrap entries.
Require zero DNS attempts throughout, including overlay join, certificate
and revocation checks. The WSS case runs independently. No WSS connection
is a prerequisite for the directory and relay cases.

Before OD08, register an independently hosted official relay with its
service route and publish one synthetic rumor through the ordinary
explicit public publication flow. Give the reader the topic and normal
read credentials, with the expected record ID held by the test. Require
a fresh topic read on each run. Keep the private Whisper source out of
the test output, directory and overlay.

| Case | Observable result |
| --- | --- |
| OD07 · Directory | From a cold start verify the enabled directory's scope and inline official endorsement under the active root. Resolve its IP through OpenDHT, connect over HTTPS and query `GET /cap?capability=agora.relay` requesting [§4.1 v2](104-post-quantum-cryptographic-migration.md#query-attestation-digests). Verify the expected directory signature, request, body, validity and projection height. Reject a wrong signer, altered result, missing proof, revoked endorsement or disabled entry. |
| OD08 · Useful read | Use only the [P025-012 catalog result](025-seed-directory-as-capability-catalog.md#service-route-hints) for the relay address. Verify its passport, official endorsement, current revocation status and signed IP binding. Under ordinary read authorization, fetch an explicitly published [P013](013-whisper-social-signal-exchange.md#message-classes) `public-gossip` record through the [P035 topic API](035-agora-topic-addressed-record-relay.md). Match its expected ID and verify [author and record](104-post-quantum-cryptographic-migration.md#agora-record-canonicalization). A page receipt alone fails. No DHT lookup for Agora and no preset relay IP. Missing or mismatched route, unauthorized read and invalid author proof must not yield a verified record. |
| OD09 · Move | Withdraw the old directory IP, publish a higher sequence and repeat OD07–08 after restart with DNS still off. Observe a fresh connection to the new IP and the same verified record with identical pack bytes, node identity and trust inputs. No Guardian action. Replay the old route and prove no rollback. Repeat with a fresh reader to exclude dependence on the old directory. |
| OD10 · Failure and fallback | Separately allow `dns` then `opendht` and force DNS failure. Observe ordered fallback with no successful DNS resolution. With the overlay unreachable, use only another permitted method or entry (including an authorized literal IP), otherwise report isolation within budget. Check no lookup for disabled sources, no cached route after suspension, no TLS downgrade or pin bypass and no HTTP bytes on a wrong certificate or pin. |
| OD06 · Independent WSS | Start with discovery enabled and no request. Observe no automatic WSS dial from a self-only claim. Explicitly request one bounded connection to a pinned seed under P043. Restart and require a new request before dialing again. With DNS off verify the expected peer over fresh WSS sessions before and after a signed IP move and restart. Refuse a changed port or path and quarantined collisions before dial. Reject the wrong peer or lowered floor before application traffic. |

### Directory failover and quorum {#directory-failover}

Run the following cases separately from the DNS-free baseline. Use two
HTTPS names A and B on one directory D and two isolated OpenDHT networks
X and Y. Initially both URLs allow both networks. Use the signed contacts
for each overlay and a controlled local DNS responder. Observe resolver,
connection and verification order and the final P054 source set.
Require a signed response from the expected directory on each route.
Use separate passes to observe alternatives after a successful read.
Do not fan out a successful request merely to count observations.

| Case | Observable result |
| --- | --- |
| OD11 · DNS first | A succeeds, so neither B nor either DHT is queried for this read. Then make A fail and B succeed, including a verified empty response. Observe A then B and zero DHT reads. |
| OD12 · Route refusal | Exhaust both DNS routes for each of missing name, connect timeout or refusal, wrong TLS identity, pin mismatch, missing or invalid signed response and wrong directory signer. Observe both names before X, then a different signed IP and fresh successful verification of D. Reject failed replies before cache or quorum. Send no HTTP bytes on failed TLS. A revoked mandate or suspended directory permits no retry via another alias or network. |
| OD13 · Independent overlays | With both DNS routes down, obtain the same full record and key independently from X and Y. Then isolate X and succeed through Y. Fetch at most once per network per pass. On restart reject an older Y copy after a newer X copy. Equal-sequence conflicting payloads observed across networks quarantine the claim. With neither network usable, end within budget without adding a resolver. Repeat with A allowing only X and B only Y. Inspect both entire copies. X cannot route B, even from cache, and Y cannot route A. Withdraw consent to disclose B on X and observe no further publication there, while Y continues. |
| OD14 · One vote | Run [P054-14](054-user-maintained-federated-seed-directory.md#directory-source-identity) through the real client. Repeat matching observations from D through both names and overlays. D alone cannot meet a two-source quorum or a weight threshold above its configured weight. A second eligible directory E can supply the missing observation. Repeat on D with the embedded directory enabled at a different address. Preserve verified revocations across retries. |
| OD15 · Rename | Switch A to already authorized B without a new pack. Then replace A with C in an authorized successor, refresh the signed URL set at a higher sequence and reconnect over C with its own valid TLS identity. Require unchanged node ID, lookup digest, raw key, weight and source count. With the same signed {B,C} record, the old {A,B} pack still admits B and excludes only C. The successor excludes retired A even from cache. Reject a modified C without a valid signature, a malformed record and replay of the earlier sequence after restart. An authenticated disjoint URL set supplies no route. |

Prove the whole path diagnostically before a fresh qualification run.
OD07–09 cover the chosen directory and relay, not every service or public
overlay availability. They do not qualify Matrix replication, certificate
issuance or initial distribution of the trusted pack.

### Normative documents without public DNS {#document-retrieval}

Reuse the [cold-start isolation and tracing](#dns-independent-bootstrap)
from OD07. Apply the [P105 §8.3 verifier](105-swarm-genesis-founding-ceremony.md#dns-independent-documents)
on an ordinary node. Keep the pack and its trust inputs fixed. Start
without a cached index or texts. Allow no DNS attempts, including during
verification and rendering. The DHT carries only bootstrap address records.
Keep document names, digests, index entries and bodies out of DHT queries
and publications.

| Case | Observable result |
| --- | --- |
| OD16 · Directory and Agora | Reach the official directory as in OD07. Obtain the signed index through the proposed P105-011 org-act entry. Verify it before resolving the named relay as in OD08. With no preset relay IP or peer connection, read the charter and one language of the constitution by exact record ID. Match the expected bytes and anchored bundles. A substituted index must cause zero document requests. |
| OD17 · Artifact Delivery | In a separate run disable the directory, relay and web mirrors. Supply the signed index through authorized AD from a peer on an explicitly established authenticated session over a pinned literal IP. Request the same records from the indexed peer. Observe fresh `inac-direct` delivery and the same verified bytes as OD16. A local cache hit or receipt alone fails. No automatic WSS seed dial. |
| OD18 · Loss of a source | Keep the directory available and return a relay miss or a corrupt copy. Observe refusal of that copy and successful fallback to the independently authorized peer. Then withdraw peer authority and repeat with empty caches. Report the text unavailable within budget without a DNS query, credential forwarding or a change of trust. |

These runs qualify the two document paths separately from the rumor and
WSS seed experiments. Apply [DR01–04](105-swarm-genesis-founding-ceremony.md#document-retrieval-acceptance)
to the shared verifier before live qualification.

## Implementation Tracker {#discovery-tracker}

| ID | Task | Status | Depends on | Acceptance / owners |
| --- | --- | --- | --- | --- |
| P110-001 | Specify [distributed discovery](#distributed-endpoint-discovery) vectors with P014 | todo | P104-016, P104-017, P104-020 | OD01. Pin both offline network ID bounds and the literal-contact fixture with P076 and the service-route projection, sequence scope and passport vectors with P025. Pin the multi-URL advertisement profile, byte and route limits, signing domain, alias-independent lookup mapping and refusal vectors with the P104-013 advertisement owner. Fixtures suffice before live cut-over. |
| P110-002 | Test an isolated OpenDHT carrier | todo | P110-001 | [OD02–05](#opendht-acceptance). Network and identity owners report full-size transfer, address change, conflicts, durable advancement on unusable records, restart, bounded partial reads, network separation at both ID bounds and disclosure checks. Record a go/no-go for live integration. |
| P110-004 | Bootstrap an official HTTPS Seed Directory first | deferred | P110-002 positive result, P076-047, P104-013, P104-015, P104-022 | [OD07, OD10](#dns-independent-bootstrap). Daemon and directory client owners prove cold discovery, signed query verification, bounded fallback and isolated failure. No live WSS dependency. |
| P110-005 | Read a published rumor without public DNS | deferred | P110-004, P025-012, P104-023 | [OD08–09](#dns-independent-bootstrap). Directory and Agora owners prove authorized readback before and after a directory move with the same pack and no relay lookup in the DHT. |
| P110-006 | Exercise directory failover across names and networks | deferred | P110-004, P054-14 | [OD11–15](#directory-failover). Network and directory owners verify DNS-first order, independent fallback after address or service authentication failure, shared freshness, one vote and stable keys across renames. |
| P110-003 | Integrate optional WSS seed discovery independently | deferred | P110-002 positive result, P076-047, P104-013, P104-015 | [OD06, OD10](#dns-independent-bootstrap). Daemon and network owners demonstrate no automatic dial on startup or restart, a fresh operator request for each bounded connection, authenticated reconnection after a move and refusals. |
| P110-007 | Retrieve normative documents without public DNS | deferred | P110-004, P025-012, P104-023, P105-011, P105-018 | [OD16–18](#document-retrieval). Directory, Agora and AD owners demonstrate independent index and text delivery, bounded fallback and refusal through the [P105 verifier](105-swarm-genesis-founding-ceremony.md#dns-independent-documents). The isolated peer case can run before directory integration. |
