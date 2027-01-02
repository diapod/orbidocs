# Proposal 076: Federation Identity and Network Selector

Based on:

- `doc/normative/40-constitution/en/CONSTITUTION.en.md`
- `doc/normative/50-constitutional-ops/en/FEDERATION-MEMBERSHIP-AND-QUORUM.en.md`
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`
- `doc/project/40-proposals/069-corpus.md`
- `doc/project/40-proposals/070-room-primitive.md`
- `doc/project/40-proposals/074-multi-node-federation-harness-and-trace-explorer.md`
- `doc/project/40-proposals/075-matrix-homeserver-runtime-profile.md`
- `doc/project/60-solutions/021-agora-authority/021-agora-authority.md`
- `doc/project/60-solutions/031-seed-directory/031-seed-directory.md`
- `doc/project/60-solutions/036-room/036-room.md`

Promoted to:

- `doc/project/60-solutions/041-federation-root/041-federation-root.md`

Related configuration work (proposed):

[Proposal 091: File-backed Configuration and Explainable Composition](091-file-backed-configuration-and-explainable-composition.md).
P091 requires federation-root-derived runtime values to remain explicit domain
derivations in configuration explanations, not ordinary late file overrides.
Root identity, issuer authority and restart-only activation remain governed here.
P091-001a/004/010/015 must preserve those boundaries during source migration.

## Status

`promoted`

## Date

2026-07-01

## Executive Summary

Orbiplex already uses `federation_id` as a data field (Seed Directory trust
entries, Corpus taxonomy artifacts) and already has a Room exposure ladder that
assumes federations are countable, distinguishable things (`federation-local`
vs `cross-federation/global`). None of that is grounded in one concrete answer
to "what, operationally, is a federation."

This proposal promotes `federation_id` from descriptive metadata on individual
trust-registry entries to a **node-wide network selector**, in the sense that
`mainnet`/`testnet` are network selectors in existing distributed-ledger
systems: a value resolved once, before the node does anything else, that
determines which root trust and which default services apply.

The central rule is:

```text
A federation is a separate operational identity: separate data-dir, separate
root trust, separate default services. Cooperation across federations is a
property of what participants explicitly do together (a room, a query, a
gossip promotion) — never an automatic consequence of running the same
software.
```

Unconfigured nodes default to `orbiplex-main`, the reference public network. An
operator who wants full structural isolation (for example, a company or a
closed group of friends whose top-level attestation keys must never mix with
the public network) configures a distinct `federation_id`, backed by its own
`data-dir` and its own root trust file. This proposal deliberately narrows
"federation" to that operational sense, and leaves broader cross-federation
cooperation to the separate, lighter `alliance` concept.

[P102](102-community-brand-and-naming-layers.md) names this intended first public
federation and its community **Emergat**, with primary domain `emergat.org`.
The public name does not replace `federation_id = orbiplex-main`, confer trust
through DNS/WebPKI or close the production activation gate P076-004. Other
federations using Orbiplex do not acquire that name automatically.

This root trust file is also the boundary between Orbiplex authority and
ordinary transport compatibility. Public WebPKI can protect an HTTPS/WSS
connection to a public endpoint, but it is not the source of federation
authority. A node accepts Seed Directory authority, top-level attestation roots,
service roots, and bootstrap peers because they are present in or derived from
the signed `federation-root.v1` pack and local policy, not merely because an
endpoint presents a certificate chaining to a public browser CA. A private or
self-signed federation root is valid when it is explicit, scoped to the
federation, signed/accepted, and auditable.

## Context and Problem Statement

`federation_id` already appears in the documentation and in code, in two
places, neither of which defines it as a node identity:

- `seed-directory-trust.v1` (Proposal 054) carries `federation_id` as an
  optional field on *individual trusted-directory entries* — descriptive
  metadata about which federation a given directory claims to serve, not a
  property of the node consulting that registry.
- `daemon/src/config.rs` implements exactly that: `federation_id` lives on
  `DaemonSeedDirectoryTrustConfig`, one field among several on one trust-registry
  row.
- Corpus taxonomy artifacts (Proposal 069) carry a `federation/id` field
  (distinct from that same artifact's own `taxonomy/id`, for example
  `"taxonomy/id": "orbiplex.core"` alongside `"federation/id": "orbiplex"`)
  identifying which federation owns/signs a taxonomy, again as a property of
  one artifact, not of the node.

Meanwhile, Room (Proposal 070 / Solution 036) already has a policy axis that
presumes federations are first-class, countable things: room TTL policy
distinguishes `federation-local` rooms from `cross-federation/global` rooms.
That distinction is meaningless without a concrete answer to "which federation
is *this* room, or *this* node, actually in."

The practical trigger for this proposal was a Matrix homeserver profile
discussion (Proposal 075): without a clear definition, "federation" risked
quietly becoming "whatever Matrix's own homeserver-to-homeserver federation
protocol provides" — importing a transport's trust model into a concept that
must remain transport-independent (see Proposal 075's Authority Boundary rule,
which this proposal extends one level up: a carrier must not become an
authority, and neither should a specific federation's infrastructure become
*the* definition of federation for everyone else).

A second, independent trigger is operational: an organization (a company, a
closed group) wants to run Orbiplex entirely on its own root of trust, with a
structural guarantee — not a configuration convention — that its data can never
mix with the public default network.

## Goals

- Define `federation_id` as a node-wide, pre-runtime network selector,
  analogous to a chain id (`mainnet`/`testnet`/custom) in existing distributed
  systems.
- Default to `orbiplex-main` when unconfigured, so a zero-config node safely
  joins the reference public network.
- Bind federation identity, root trust keys, and Seed Directory bootstrap state
  to one `data-dir`-scoped root-config file, merged into runtime config at
  startup.
- Guarantee structural (filesystem-level) non-leakage between differently
  configured federations — no shared mutable state across two `data-dir`s.
- Preserve cross-federation cooperation as an explicit, higher-layer concept
  realized by Room/Whisper/Corpus, not eliminate it or fold it back into node
  identity.
- Reuse existing primitives — Agora Authority's organization root and custody
  modes, `key-delegation.v1`, Seed Directory's trust-tier model — rather than
  inventing a parallel trust mechanism.

## Non-Goals

- Not a redefinition of Room's existing `federation-local` /
  `cross-federation/global` exposure vocabulary. Those terms are correct; this
  proposal gives them a concrete node-level referent.
- Not a full specification of the lighter, cross-cutting cooperation concept
  named `alliance` in this proposal. `Alliance` is the vocabulary for explicit
  cross-federation cooperation; its minimal policy contract is frozen in
  Proposal 079 (`alliance-policy.v1`) and runtime enforcement is tracked there.
- Not a reputation or ranking system for federations.
- Not a requirement that every deployment explicitly configure a federation —
  the unconfigured `orbiplex-main` default path must stay safe and zero-config.
- Not a global registry or arbitration authority for `federation_id` strings;
  identifiers remain self-declared, consistent with Seed Directory's own
  anti-monopoly stance ("must not become one global source of truth").
- Not a live migration or merge tool for moving a running node between
  federations.
- Not the governance charter for the `orbiplex-main` root itself. This proposal
  selects an org-kind threshold root as the required shape, but concrete
  custodian selection, rotation ceremony, appeal path, and production signer
  roster remain governance artifacts rather than schema mechanics.

## Proposed Model

### 1. Federation as a Network Selector

`federation_id` becomes one node-wide configuration value, resolved before any
other subsystem starts:

- Default: `orbiplex-main` — the reference public network, inferred when no
  federation is explicitly configured.
- Alternative: any operator-chosen string (for example `acme-org`), resolved
  only from an explicit root-config file (section 3) — never inferred, never
  guessed from environment.
- A `federation_id` is self-declared data, not a globally arbitrated registry
  entry. Two unrelated operators may pick the same string; implementations
  distinguish them by explicit local pinning of root-pack digest and root keys,
  not by first-seen string ownership.

### 2. `data-dir` as the Isolation Boundary

A running node instance is bound to exactly one federation for the full
lifetime of that `data-dir`.

- Changing federation means pointing at a different `--data-dir`, not a runtime
  toggle or a config hot-reload.
- No code path may share mutable state — identity keys, Room projections, Agora
  authority cache, Seed Directory trust registry, capability passports — across
  two `data-dir`s.
- This is not a new isolation primitive. One-daemon-one-`data-dir` already
  implies this; this proposal makes federation scope explicitly co-located with
  it, so isolation is a structural property of "which directory did you point
  at," not an accident of careful configuration.

**Operating in more than one federation is switching, never concurrent use.**
An operator who genuinely needs both — for example, participating in the
public `orbiplex-main` network and running a closed corporate federation —
runs two entirely separate `data-dir`s, each with its own root config, its own
`peer_discovery.seeds[]` / `network.seed_directory[]` /
`network.seed_directory_trust[]` / `identity.sovereign_participant_ids[]`, and
its own local storage. The
operator switches which one is active by choosing which `data-dir` to start the
daemon against. There is no mode where one running node instance is
simultaneously a member of two federations; that would reopen exactly the
leakage risk this proposal exists to close.

### 3. Root Config File (Federation Pack, Local Form)

A `data-dir`-scoped file, merged into runtime configuration at startup the same
way other config overlays already are (for example the model-runtime catalog
override pattern), carries the fields below. This is now a real, checkable
artifact rather than a pseudo-block:
[`doc/schemas/federation-root.v1.schema.json`](../../schemas/federation-root.v1.schema.json),
with a positive example at
[`doc/schemas/examples/orbiplex-main.federation-root.json`](../../schemas/examples/orbiplex-main.federation-root.json)
and negative fixtures for
[missing custody](../../schemas/examples/invalid/org-without-custody.federation-root.json),
[missing signatures](../../schemas/examples/invalid/unsigned.federation-root.json)
and an [unknown field](../../schemas/examples/invalid/unknown-field.federation-root.json).
Field names are snake_case throughout,
deliberately matching `seed-directory-trust.v1` rather than the `noun/attribute`
convention of signed inter-node wire messages (`node-advertisement.v1`,
Corpus taxonomy records) — see the schema's own top-level `description` and
the resolved field-naming decision below. Shape, in outline:

```text
federation-root.v1 {
  schema                  # const "federation-root.v1"
  federation_id
  pack_version            # monotonic; a loader rejects a lower pack_version
                          #   than the last one accepted for this federation_id
  issued_at?
  attestation_roots[]     # this federation's OWN canonical top-level anchor(s).
                          # kind: participant — { id (participant:did:key),
                          #   purposes[]? (informational only, see below),
                          #   valid_from?, valid_until? }, feeding
                          #   identity.sovereign_participant_ids[].
                          # kind: org — adds required custody_mode
                          #   (any-authorized | threshold) and custody_policy_ref.
                          #   Loaded through identity.sovereign_subject_refs[]
                          #   (P076-011), not silently projected into the
                          #   participant-only compatibility list. NOT a copy of
                          #   any relay's Agora authority_roots[].
  custody_policies[]      # optional, self-contained org custody rules referenced
                          #   by attestation_roots[].custody_policy_ref. MVP
                          #   exactly one federation-root rule; P076-033 adds
                          #   explicit paired capability-issuance/revocation rules,
                          #   mode=any-authorized|threshold, and authorized
                          #   participant/key signer sets.
  bootstrap_seed_peers[]  # this federation's static WSS seed peers (Proposal 014's
                          #   "mandatory first bootstrap layer"), matching
                          #   DaemonSeedPeerConfig field-for-field (one endpoint_url
                          #   per entry, no priority/enabled — richer multi-endpoint
                          #   peers would need that struct enriched first)
  seed_directory_bootstrap[]
                          # this federation's own canonical default trusted
                          #   directories; each entry fans out to BOTH
                          #   network.seed_directory[] and
                          #   network.seed_directory_trust[] at load time — the
                          #   latter's federation_id is filled from this pack's
                          #   own federation_id, not repeated per entry.
                          #   Each entry MUST carry explicit enabled=true|false;
                          #   there is no implicit admission default.
                          #   Optional inline endorsement? is the sole
                          #   bootstrap official-status proof; endorsement_refs[]
                          #   remain metadata only.
  policy_ref?
  endorsement_refs[]?
  signatures[]            # required; "self-signed by the pack's own root" is
                          #   valid, "unsigned" is not
}
```

`purposes[]` on an `attestation_roots[]` entry mirrors
`AgoraAuthorityRootConfig.purposes`. The generalized
`identity.sovereign_subject_refs[]` surface preserves this metadata; the older
`identity.sovereign_participant_ids[]` remains only a participant-id compatibility
projection and intentionally cannot carry per-root purpose metadata. Per-root
`valid_from`/`valid_until` live on each `attestation_roots[]` entry, not the whole
pack, mirroring `AgoraAuthorityRootConfig` exactly — different roots in one pack
may rotate on independent schedules. Agora configures assurance and namespace
selection per relay (Solution 021). In the proposed revision the signed scope
of an org's Agora authority belongs to its optional custody rule (§6).
Listing an org in `attestation_roots[]`, including its `purposes[]` metadata,
confers no Agora authority by itself.

This is the concrete, local shape of the "federation pack" already named
(but not specified) in Proposal 054. This proposal defines its file shape and
load-time binding; it does not introduce a new kind of trust artifact.

Loading the current format resolves, and where present overrides, four existing
daemon configuration surfaces: `peer_discovery.seeds[]` (static WSS bootstrap
peers, Proposal 014), `network.seed_directory[]` and `network.seed_directory_trust[]`
(Seed Directory query targets and trust tiers, Proposal 054), and
`identity.sovereign_participant_ids[]` (the root/sovereign issuer list consumed
by capability-passport-chain verification, Seed Directory admission, and
Artifact Delivery bindings). The current root schema rejects unknown fields.
P076-042 adds a projection from the revised pack into Agora's effective
organization policy.

**Runtime surface.** `identity.sovereign_subject_refs[]` is the canonical runtime
projection for federation attestation roots. It accepts both `participant` and
`org` roots with optional custody metadata, while
`identity.sovereign_participant_ids[]` remains the narrower participant-only
compatibility projection. The loader validates this shape at startup; an
org-kind root without `custody_mode`/`custody_policy_ref`, or a participant root
with custody metadata, is rejected rather than silently coerced.

The projection is a federation authority set, not a claim that every node owns
every participant root key. Local readiness and local signing intersect the
participant-root projection with signing keys actually present in that node's
data directory. At least one local intersection is required when participant
roots are configured; absence fails closed. Remote root keys remain verification
authority only and must never be copied to a node merely to satisfy readiness.

For production-trust packs, runtime verification now goes beyond schema shape:
the daemon canonicalizes the payload excluding `signatures[]`, verifies Ed25519
signatures, requires participant roots to be self-signed by the corresponding
participant key, and evaluates org roots against self-contained
`custody_policies[]` rules for `purpose = federation-root`. It rejects any valid
signature that neither of those accounts for, and any custody rule that lists
the key embedded in its own `org/id` (P076-041). The schema catches
local shape errors such as `kind`/`id` prefix mismatch and multiple custody rules
per policy; parity between `attestation_roots[].custody_mode` and the referenced
policy rule mode remains a runtime invariant because portable JSON Schema cannot
express that cross-array reference cleanly. Runtime threshold evaluation counts
unique authorized signing keys, not real-world people, orgs, or custody seats;
governance process must ensure that the signer roster maps to actually separate
Key Guardians.

The bundled `orbiplex-main` pack is a dev-bootstrap hard-MVP fixture gated by
`federation.allow_bundled_fixture_root`. The daemon default is fail-closed
(`false`): a node without an explicit data-dir `federation-root.v1.json` refuses
to start. Enabling the bundled fixture is an explicit local operator choice for
development/demo bootstrap only, and the fixture bypass is pinned to the raw pack
digest so a same-shape but byte-different bundled payload cannot inherit the
bypass. Explicit data-dir packs always require real signatures.

`attestation_roots[]` is **not** the same list as Agora Authority's own
`authority_roots[]` (Solution 021, `AgoraAuthorityRootConfig`). Agora Authority's
roots are deliberately narrower and more local: each entry is scoped to specific
Agora topic-namespace prefixes (`namespaces[]` is required and non-empty), and
Solution 021 is explicit that this configuration is local relay policy, not a
public federation contract that other relays must honor. This proposal's
`attestation_roots[]` answers a different, more foundational question — "what is
this federation's own top-level anchor" — and is meant to be canonical for every
node that joins the federation (via distribution defaults or a corporate root
file), not a per-relay variant.

Seed Directory uses the federation root in its sovereign-issuer policy
(Proposal 054 §4). For a root-listed org, P076-042 makes the signed
`agora-authority` rule the basis for Agora's adoption of the org in a
reserved namespace. Local relay policy may narrow the topics it serves
within the signed scope. A root without that rule remains a valid root
and supplies no authority for that org's Agora acts.

Absent file: the node runs as `orbiplex-main` under distribution defaults
(section 4) — the distributed software package itself populates these four
surfaces for `orbiplex-main`, so a zero-config node is not merely "safe", it is
actually able to discover peers and directories out of the box. Present file:
it is authoritative for that `data-dir` and **replaces**, not merges with, the
distribution defaults for these four surfaces — this is precisely how a closed
deployment (for example a corporate installation) locally overrides the public
`orbiplex-main` values with its own. A parse, signature, or custody-threshold
failure fails the node closed rather than falling back to `orbiplex-main`
defaults — falling back silently would quietly weaken exactly the isolation
guarantee an operator configured this file to get.

#### Grouped directory endpoints in revised v1 {#distributed-bootstrap}

**Proposed decision P076-046 (2026-12-13).** Include grouping in the
single revised `federation-root.v1` before the first production freeze
under [P105](105-swarm-genesis-founding-ceremony.md) D9/D20. A directory
can offer several HTTPS routes even if there is never a DHT. Replace
today's flat `seed_directory_bootstrap[].endpoint` with an ordered,
`endpoints[]` of 1–8 distinct routes per directory, including singletons.
Apply the [common URL and attempt bounds](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#routes).
WSS keeps one `endpoint-url` per peer. Neither `discovery` nor
`discovery-networks` belongs to this revision. The current closed schema
does not yet admit the revised shape.

Illustrative revised v1 excerpt with an abbreviated ID:

```json
{
  "seed-directory-bootstrap": [{
    "node-id": "node:did:obx:u...directory",
    "trust-level": "community",
    "weight": 2,
    "enabled": true,
    "endpoints": [
      {"endpoint": "https://directory-a.orbiplex.example"},
      {"endpoint": "https://directory-b.orbiplex.example"}
    ]
  }]
}
```

**One source.** Keep the required `node-id`, enabled state, passport
where present, endorsement, tier, weight and policy references on the
directory. Each route owns its URL and optional TLS pin. Require the
same authorized scope for every route. Reject repeated directory IDs,
duplicate URLs, conflicting bindings, flat or mixed forms and per-route
authority overrides. Apply [P054-14](054-user-maintained-federated-seed-directory.md#directory-source-identity)
before counting evidence. The
[service evidence cutover](#service-evidence-cutover)
owns official status under the revised identity profile.
The example yields at most one matching
observation of weight two, even on the directory's own host.

**Direct selection.** Try eligible DNS names in signed order, then
permitted literal IPs. Apply the failure and authority rules below.
In revised v1 stop there. A DNS name identifies a route for TLS and
HTTP. Switching between authorized names leaves the service identity
and trust policy intact. Adding or retiring a URL requires the usual
root procedure. Recheck cached plans against the effective URL set.

#### Discovery in a later pack version {#distributed-bootstrap-methods}

**P076-047, deferred.** After a positive
[P110-002 trial](110-dns-independent-federation-bootstrap.md#discovery-tracker),
review a separate version and migration plan for distributed discovery.
Keep the v1 grouping and add signed per-route methods for HTTPS and
per-peer methods for WSS. Never reinterpret a frozen v1 pack.

Illustrative excerpt with abbreviated IDs. Both names serve the same
directory. Each can use either of two OpenDHT networks. The loopback
contacts below stand in for isolated test peers only. The WSS peer uses
OpenDHT alone. This community example makes no official claim. Official
use also requires verified scope and inline endorsement.

```json
{
  "discovery-networks": [
    {"name": "orbiplex", "network-id": 17,
     "contacts": [{"ip": "127.0.0.1", "port": 4222}]},
    {"name": "emergat", "network-id": 23,
     "contacts": [{"ip": "127.0.0.1", "port": 4223}]}
  ],
  "seed-directory-bootstrap": [{
    "node-id": "node:did:obx:u...directory",
    "trust-level": "community",
    "weight": 2,
    "enabled": true,
    "endpoints": [
      {
        "endpoint": "https://directory-a.orbiplex.example",
        "discovery": [
          {"method": "dns"},
          {"method": "opendht", "network": "orbiplex"},
          {"method": "opendht", "network": "emergat"}
        ]
      },
      {
        "endpoint": "https://directory-b.orbiplex.example",
        "discovery": [
          {"method": "dns"},
          {"method": "opendht", "network": "orbiplex"},
          {"method": "opendht", "network": "emergat"}
        ]
      }
    ]
  }],
  "bootstrap-seed-peers": [{
    "node-id": "node:did:obx:u...peer",
    "endpoint-url": "wss://seed.orbiplex.example/peer",
    "discovery": [{"method": "opendht", "network": "orbiplex"}]
  }]
}
```

**First contacts.** The overlay operator supplies its native OpenDHT
network ID and independently reachable literal IP and port pairs.
Guardians review them with the signed pack. The federation distributes
that pack with its continuity evidence. A fresh reader with a trusted
genesis pin and permission to join needs no local contact list, target
address, directory or public DNS to reach those peers. Changing the
binding or contact list requires a signed pack update.

Bind each unique name to a distinct integer `network-id` in the
inclusive range `1..4294967295`. Reserve zero for the public network
and reject it in this profile. Require a bounded, nonempty list of
distinct (literal IP, port) pairs with ports in 1–65535 and at least
one peer independent of the target. During offline review and loading
reject invalid IDs, duplicate names or IDs, missing contacts and
unknown references without consulting an adapter.

Publisher and reader must use the exact signed ID. Reject a conflicting
local mapping before I/O. If the adapter cannot represent the ID, skip
that network without truncation or substitution. The ID selects a
network and grants no authority over records. Disable implicit public
bootstrap. Local policy may exclude networks or contacts and must
authorize lookup and publication separately. Skip unavailable networks
without remapping.

**Methods.** An absent list preserves ordinary DNS or literal IP handling.
A present list must be nonempty. `dns` requires a hostname and `ip` a
literal IP. Permit at most one direct method per endpoint, before any
`opendht` entries. Each `opendht` entry names a signed `network` profile,
unique within that endpoint. Only this method takes a network. Reject
unknown methods, extra fields, duplicate method/network pairs and
incompatible URLs before I/O. Use HTTPS for directories and WSS for peers.

A network list limits which routes the reader can use. It provides
no confidentiality. Each network receives the whole signed URL set or
nothing, subject to [publisher consent](110-dns-independent-federation-bootstrap.md#several-networks-one-publication).
Derive the [P110 key](110-dns-independent-federation-bootstrap.md#distributed-endpoint-discovery)
once from genesis, role and node ID. A rename updates signed routes at
the same key. Never store or reissue the derived key in the pack.

#### Directory selection across versions

For each eligible directory apply these phases within one bounded
operation. Skip disabled or suspended sources before any lookup.
Step 2 applies only to P076-047.

1. Try all eligible DNS names in signed endpoint order until one returns
   a verified answer. Try permitted literal IP routes next. Do not start
   a DHT lookup while a direct route is still eligible in this phase.
2. On exhaustion, try authorized OpenDHT routes in endpoint order and
   then list order within each endpoint. Resolve each network at most
   once for this scope per operation. Verify the complete signed record
   before projecting the exact URLs authorized for that network by the
   active pack. Ignore an unknown well-formed URL without losing a
   shared authorized one. With DNS excluded start at the first remaining
   phase. Never add implicit DNS.
3. On missing DNS data, timeout, connection failure, TLS identity or pin
   mismatch, or failed cryptographic proof of the answering directory,
   reject that attempt and continue. Discard its unverified result. Use
   a fresh connection and repeat every check for the next candidate.
   A verified empty answer ends the search for that directory.
4. An invalid root stops bootstrap. A disabled source, withdrawn
   authority or failed required passport or endorsement check excludes
   that directory for this use. No alternate route can restore authority.
   Preserve verified revocations and conflicts. On exhaustion let P054
   apply its policy across eligible directories or report isolation.

**Authority.** Within each route only the socket IP may vary. Keep that
URL's port, path, TLS name, HTTP authority and pin fixed. A WSS result
cannot route HTTPS. Changing the base policy requires a new signed pack
and restart. Honor [P107 effective-root decisions](107-guardian-powers.md#72-effective-root)
where enabled. A signed IP move under an unchanged policy requires
neither a pack change nor a Guardian intervention. Configuring a
discovery method grants no standing consent to dial a self-only WSS
claim. Apply [P043](043-node-address-attestation-fallback.md) per request.

The profile covers first contact. The [directory catalog](025-seed-directory-as-capability-catalog.md#service-route-hints)
can supply later service routes. Do not copy all public services into
the pack or DHT. Leave `presentation.homepage` and trust roots unchanged.

#### Federation presentation metadata (planned)

[P102](102-community-brand-and-naming-layers.md#101-federation-presentation-from-root-configuration)
requires a federation name and allows a tagline, description and logo in root
configuration. This is presentation data, separate from `federation_id`, trust,
membership and operational readiness. Proposed for the single revised
`federation-root.v1` before D9. The current closed reader rejects it.

```json
{
  "presentation": {
    "name": "Emergat",
    "homepage": "https://emergat.org/",
    "visibility": "public",
    "default-locale": "en",
    "locales": {
      "en": {
        "tagline": "Agency emerges from participation.",
        "description": "The first public federation built with Orbiplex, and its community of participants and operators."
      },
      "pl": {
        "tagline": "Sprawczość wyłania się z uczestnictwa.",
        "description": "Pierwsza publiczna federacja korzystająca z Orbipleksu oraz jej społeczność uczestników i operatorów."
      }
    }
  }
}
```

The block is optional. When present require `name` (1–128 UTF-8 bytes).
Allow an HTTPS homepage (1–2048 ASCII bytes). Require `locales` and
`default-locale` together or omit both. Admit 1–32 BCP 47 keys of at
most 35 ASCII bytes, unique ignoring case. The default names one key
exactly. Each entry has a tagline (1–256 UTF-8 bytes), a description
(1–2048) or both. Count decoded bytes under the
[P105-005 text profile](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#presentation).
Resolve each text by UI locale, base language, then default. Omit
missing text. Only these texts and the name admit Unicode.
No HTML, remote style assets, implicit URL fetching or model-generated fallback.
The homepage is an address only, never a bootstrap or official-service proof.

**Optional logo.** A federation may set one `presentation.logo` for all locales.
The following value encodes a transparent one-pixel test image. The federation
supplies its own artwork at authoring time.

```json
{
  "media-type": "image/png",
  "data-base64url": "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAAC0lEQVR4nGNgAAIAAAUAAXpeqz8AAAAASUVORK5CYII"
}
```

The first profile accepts exactly these two fields. Use the existing canonical
unpadded base64url convention for bytes in JSON. Proposed limits are 32 KiB of
PNG bytes (43,691 encoded characters) and 256 pixels per side. Check encoded
length before decoding, require exact re-encoding, and include the encoded value
in the whole-pack budget. The root signatures already cover both fields.

Authors can keep a scalable SVG master and export a small transparent PNG
before signing. A single static raster keeps every node's rendering contract
small. SVG processing rules vary with the embedding context
([SVG 2 §2.3](https://www.w3.org/TR/SVG2/conform.html#processing-modes)).
For the first profile, export a non-interlaced 8-bit RGB or RGBA PNG with only
`IHDR`, `IDAT` and `IEND` chunks. This excludes animation and embedded metadata.
On admission, check dimensions before raster allocation, use a bounded PNG
decoder to verify the complete image, and reject trailing bytes. A malformed
logo refuses the candidate pack through normal root admission. Omitting the
field is valid.

`visibility` is the closed enum `public | restricted`, defaulting to restricted;
only explicit `public` admits the text and logo to an unauthenticated initial shell.
Restricted metadata follows existing authorized
private-view guards. Authentication alone must not substitute for the applicable
read admission. A verified signature does not make configuration public.

Reuse root schema admission, canonical signing, pack-version monotonicity,
startup activation and existing config inspection. The presentation block is
covered by the root's signatures. Project only its admitted fields through a
small read-only DTO bound to the active federation/root revision. Ordinary P091
file overlays must not impersonate this root-derived metadata. Updating it follows
root authoring/signing and the existing restart-only activation rule; it does not
rotate trust keys or confer new rights. UI applies locale selection and rendering
without receiving the complete root pack, key/roster details or operator paths.
For an admitted logo the UI can render an `<img>` using a same-origin image
route bound to the active root revision. Apply the same read admission to a
direct image request, return `image/png` with `nosniff` and `no-store`, and
refuse stale revisions. This works offline with `img-src 'self'`.

Coordinate P076-BRAND-001 with P105-005 under D9. Update the closed
schema, `FederationRootPack` loader, ceremony and fixtures together.
Keep historical bytes as evidence. Refuse obsolete shapes at revised
ingress. Extend the existing tooling and read projection without adding
a brand service, second store or alternate unsigned root loader. Do not silently
ignore unknown fields or rewrite historical packs to make them pass.

**Revision of 2026-11-29 ([P105](105-swarm-genesis-founding-ceremony.md) D9).**
No production federation exists, so the version change above lands as an
in-place revision of `federation-root.v1` that freezes with the first
production pack. It carries the P105, P106 and P107 fields, hyphen-case names
and composite signature suites (P104 §7). Earlier development packs stay in
history unchanged and are no longer admitted; the bundled fixture is replaced
under a new pinned digest. After the freeze, any change needs a new version
with the compatibility path described above.

#### Nymosium policy references (design frozen) {#nymosium-policies}

**Separate [revision 2 candidate](076-federation-identity-and-network-selector/nymosium-policy-references.md#revision-2).**
DOK-05/06 would require the complete P112-001 r4 view. Check the
authorized profile independently of both supplied references and
preserve the accepted version across restore. For the
[proposed transition](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-switch)
verify one signed change under prior authority. In J require
both A1 and A2 under the full J1 already pinned by M/1.
Before D1 require [all prior r1 positions and space for D2](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-before-change).
Before D1 verify the separate r2 mandate for the
[predecessor Guardians](105-swarm-genesis-founding-ceremony.md#nymosium-file).
After assembly require their ordinary quorum in a single
selection round. Require the [full comparison](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-file)
for every non-Genesis r2 step, including skipped activations
on first startup and restore. Verify one key per site for its
full set of duties. An ordinary node can check the chain
offline, subject to its floor and known disputes. A complete
set binds the file during reconciliation even if all offices
missed startup. Reuse an intact first set for the same file.
With [one lost site](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-exclusion)
an ordinary quorum of that position's predecessor circle may
complete only the historical link. Under [F016](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-evidence)
report partial rival support without reopening the established
file. Suspend on a different accepted pin or full rival set.
Equal payloads do not make raw digests interchangeable.
At the boundary
retire the previous grant signing key. Require the current P015
administrative cut, with the new key admitted only by the
successor. Defer migration if an old route could keep issuing.
Carry a [staged grant](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-staged)
unchanged only within current authority. For [recovery](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery)
check whether the signed pins themselves prevent admission
even with full Guardian approval. An admissible approved pack
remains in the chain even if a verifier missed it. Neither
case restores the old signing right. Only the current key with
explicit [late skip authority](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-skip)
in its own issuance target may close a fully elapsed r2 epoch.
On migration count from the binding end of the old authority.
Settle pending commands and prove the next position empty in
the complete order even if service never stopped. The cause
does not affect the decision. Prove the final head for each
earlier key that could sign, or its exclusion
if it never could. The [same key](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return)
may resume under its live mandate with an intact order, exclusive
signing and every pending command accounted for. Under r2 require
[independently confirmed append](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-command)
for a grant, skip or stop. In Alpha eligibility keeps the
registry under a distinct key, independently of grant signing.
If separation fails require a separate operator. The issuer
keeps its own copy and reports every mismatch. Only the complete
order can settle an interrupted command. An authentic conflict
suspends even without confirmation. Keep one confirmed entry
for matching terms and links. If only the registry is offline,
allow scheduled cuts solely on proof of uninterrupted exclusive
control and an unchanged, complete order. Withhold affected
cuts for an unresolved stop even after its command ID closes.
The r1 contract below remains in force. It cannot admit r4.

[P076-048 revision 1](076-federation-identity-and-network-selector/nymosium-policy-references.md#revision-1)
freezes the design of [four top-level references](076-federation-identity-and-network-selector/nymosium-policy-references.md#references)
for P105-005. [P105-019](105-swarm-genesis-founding-ceremony.md#nymosium-measurements)
owns the offline measurements before D9.
Reserve `identity/continuity-policy-ref`, `nym/issuance-policy-ref`,
`nym/accountability-policy-ref` and `sanction/review-policy-ref`.
The key fixes the purpose. Each value carries only `schema`, `id`,
`revision` and `digest`. Authenticate the continuity, issuance and
accountability configurations and the P113 review mandate through
the [signed pack](076-federation-identity-and-network-selector/nymosium-policy-references.md#authority).
Keep the targets and proofs in the offline verification material.
No participant bindings, case evidence or status slots enter the root.

Outside Alpha an unconfigured federation can omit the whole set.
[Retirement](076-federation-identity-and-network-selector/nymosium-policy-references.md#transitions)
requires a separate authorized transition. Reject partial configuration.
Unresolved policy cannot enable accountable publication.
The [Alpha profile](112-nymosium.md#alpha-gate) requires all four.
No directory listing, endorsement, Guardian intervention or generic
extension can substitute for a mandate. The review policy states how
serious decisions are confirmed, challenged and allowed to lapse.
Alpha requires independent confirmation and appeal. A pack cannot
grant a disclosure power the governing procedure has not authorized.

Require the policies to resolve the [P112 control boundaries](112-nymosium.md#independence).
Bind the [role matrix](112-nymosium.md#knowledge-matrix), exceptions
and cutoffs together in the accountability policy. Check the same
revision and digest in the review mandate. Compare both against the
[independently admitted view](076-federation-identity-and-network-selector/nymosium-policy-references.md#view).
Even two matching pins cannot authorize a different r3 matrix.
Pin the X1 destination-proof verification key and purpose in the
accountability policy. Neither eligibility nor storage can appoint it.
Require explicit operators for eligibility, issuance, threshold custody
and private execution including the projection. Record control,
administrative access, backup jurisdictions and the review and
withdrawal procedure. Pin separate custody for finding references
and adjudicator digests. Separate control of the selector and projection
including recovery. Bind evidence to the roster revision. Only the
selector can map positions to people. Never query case owners.

Declare the effect visible to eligibility, status cadence, sealed
pool lifetime, enrollment seed rotation, participant and X1 locator
derivation, dispatch grant cutoff, notice route and independent
standing verifier. Pin the [two confirmation clocks](113-federation-accountability-policies-and-delegated-sanction-authority.md#confirmation-clock)
and ensure the exclusion cutoff covers the full window.
For Alpha pin [P112-001 revision 3](112-nymosium/alpha-baseline.md#revision-3)
with Use/context, its issuance and current-act confirmation deadlines
and [V3 and V4](112-nymosium.md#view-exceptions).
Reject mismatched mandates and incomplete disclosures under N01.
Verify that recovery supplies no case data to eligibility and no
participant ID to case owners. Use role and policy references only.

Separate controllers for the four principal roles. The execution
operator runs the executor and projection on separate access paths.
Enforce the additional P112 exclusions, including selector independence.
Check every recovery and emergency configuration.
Reject a jurisdiction able to recover a quorum or a roster that cannot
supply independent confirmation and appeal after all exclusions.
Recheck on changes. Offline validation covers the declarations and
evidence supplied. Operational independence needs separate verification.

Distinguish authority to execute a remedy from any authority to disclose
identity. Pin the protected intake routes, fallback reviewer, status
schedule, maximum delay, notice deadlines and oversight safeguards.
Do not place subject or case identifiers in the pack. An unconfigured
identity release path stays unavailable. Alpha permits no identifying
deposit or release. The transient X1 check remains subject to r3.

The fourth digest authenticates the [P113 mandate](113-federation-accountability-policies-and-delegated-sanction-authority.md#mandate).
That document pins the first policy digest and a purpose-specific
`sanction-policy` signing rule. Reuse the organization custody verifier
under a separate versioned contract. The rule lives in the mandate,
outside `custody_policies[]`. It creates no attestation root, Guardian
power or right to decide a case. Validate the entire chain offline.
The loader selects an admitted Responsibility validator by version.
An unsupported mandatory rule blocks activation.

Use the [P113-001 AP01–AP02 vectors](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#offline)
as inputs to P076-048. At import authenticate the pack before
trusting any reference. Resolve the mandate and payload by their
pins. Verify approval of the proposed body and detached signatures
over the body with its approval proof. Keep the proposed body
independent of its own proof and enclosing digests. Check the same
policy decisions at P105 review, loading and consumption.
In J verify the [reviewed procedure](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#decisions) in the pinned
policy body. Check the exclusive I2 issuance bound independently
of its duration, protected replies, veto continuity, appeal capacity
and publication limits. Check the [service mandate](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#due-service),
three-attempt minimum, independent roles, advocate replacement
and protected rehearing. Verify [bounded I2 reservations](113-federation-accountability-policies-and-delegated-sanction-authority.md#counting).
Require verified endpoint acceptance committed strictly before the
act decided at the current T. Missing warning permits a later finding
to qualify. Require marker erasure at T + 44 days even if the count
falls to zero. Only a fresh eligible finding may reserve again.
Check AP02 rows 8–9 on successors. Preserve live deadlines and
reject overlap between consecutive 30-day counting windows for
I2 reservations, including across a pack change.
Check personal receipt for appeal separately.
No fifth pack reference or case record.

Alpha requires fixed mode. Changing the policy then requires a valid
successor pack. Later [delegated revisions](113-federation-accountability-policies-and-delegated-sanction-authority.md#revisions)
can change only parameters within the pinned mandate. A valid pack
signature alone cannot loosen a previously binding amendment procedure.

#### Guardian authority for successor packs (planned) {#guardian-root-signing-policy}

P076-044 contributes the signing fields to the
[P105-005 custody inventory](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#custody)
before the first production freeze (P105 D9). The current
loader described above derives required signers from every attestation root.
In the revised pack, the federation appoints its root signers explicitly.
Two signed top-level members govern the **next** pack:

| Member | Contract |
| :--- | :--- |
| `guardian/root-signing-policy-ref` | Required. Resolve exactly one `policy/ref` in this pack's custody policies and its unique `federation-root` rule. That rule supplies the Guardian roster, signature suite and ordinary threshold. A missing, ambiguous or unusable reference invalidates the pack. |
| `guardian/root-signing-warm-up` | Optional closed object. All four members are required: exclusive UTC cutoff `until`, positive integer `min-signers`, `witness-key-id` (P104 signing descriptor CID) and nonnegative integer `max-clock-error-seconds`. The threshold applies to the same roster and suite, must meet P105 C4 and the charter floor, and cannot exceed the ordinary threshold. Absence selects the ordinary rule. |

Example fragment for a federation whose referenced policy requires all three
Guardians for ordinary succession (witness CID abbreviated):

```json
{
  "guardian/root-signing-policy-ref": "policy:founding-circle",
  "guardian/root-signing-warm-up": {
    "until": "2027-04-01T00:00:00Z",
    "min-signers": 2,
    "witness-key-id": "orbiplex:key:uAVUTQ...",
    "max-clock-error-seconds": 1
  }
}
```

At Genesis every appointed Guardian signs the same draft. For an ordinary
successor the verifier resolves the signing rule in the authenticated
**predecessor**. Its rule authorizes the transition. A change of circle or
signing rule also requires acceptance under the candidate's ordinary rule.
[P105 §7](105-swarm-genesis-founding-ceremony.md#continuity) owns rotation,
incoming holder consent and the charter's exceptional continuity paths.
The founding window starts only at Genesis. A successor may carry the same
window for the unchanged signing rule, narrow it or omit it. It cannot reopen
or extend it, lower its threshold or transfer it to a replacement rule.
Carrying the window forward preserves its witness and clock-error bound.

The attestation roster continues to authorize official-service endorsements.
[P076-049](#service-evidence-cutover) carries this authority into the new
identity profile. Listing or removing a sovereign subject creates
no pack-signing seat, signature requirement or veto. Appointing a Guardian
confers no personal right to endorse. A federation may explicitly use the
same organization in both roles. The founding threshold applies only to pack
succession. Both members and the selected root rule are reserved to signed
packs, outside P107 interventions and its general warm-up overrides.

##### Detached time receipt for the founding quorum {#root-signing-time-receipt}

The authenticated predecessor appoints one time witness independent of the
signing circle and fixes the permitted clock error. Reject a witness key
that also holds a seat in that circle. The federation chooses an independent
operator and relies on its clock to report UTC honestly within the bound.
The witness signs the time at which it observed the **digest of the complete
assembled successor**.
It can work from the digest alone and must decline if its clock cannot meet
the bound. The node verifies Guardian authority and counts signatures itself.

The proposed `federation-root-time-receipt.v1` is a separate, closed artifact.
It contains `schema`, `federation-id`, `previous-pack-digest`, `pack-digest`,
`observed-at` (UTC) and `proof`. Use P105's `sha256:` pack digest over the
exact file including all signatures. For `proof`, reuse the [P104 §7.2 record](104-post-quantum-cryptographic-migration.md#72-composite-records)
and verifier: sign the P105 ASCII-profile JCS bytes of the receipt with only
`proof` removed, under domain `federation-root-time-receipt.v1`. Carry the
public witness descriptor alongside the receipt if needed for offline use.
Recompute its CID and verify the proof against the predecessor's pin and the
descriptor's signing suite. Store the receipt alongside the pack. Collecting
it leaves the payload digest and the assembled-pack digest unchanged.

On the signature path, a candidate meeting the ordinary quorum needs no
receipt. To use the founding quorum, check the federation, predecessor and
assembled-pack digests, verify the witness proof, and require
`observed-at + max-clock-error-seconds < until`, using both policy values
from the predecessor. Equality, overflow, missing material or an invalid
receipt leaves the ordinary quorum in force. Never substitute the candidate's
`issued-at`, receipt arrival or the replay clock. Keep the receipt and its
verification material with the accepted transition for offline replay.
Reuse the clock-bound convention from [P103 §6](103-electum-decision-and-voting-substrate.md#ballots)
and the [P105 assembly digest](105-swarm-genesis-founding-ceremony.md#assembly).

#### Federation-specific component configuration (planned) {#federation-component-extensions}

In the revised root, a federation may publish configuration for its own
components in one optional `extensions` block. For example, Emergat can
include this fragment in the pack selected by `orbiplex-main`:

```json
{
  "extensions": {
    "namespace": "emergat",
    "values": {
      "emergat/custom-key": "local-calendar"
    }
  }
}
```

The federation chooses its 1–64 byte ASCII namespace explicitly. Each key in `values`
has exactly the form `<namespace>/<local-name>`. Each part matches
`[a-z0-9]+(?:-[a-z0-9]+)*` in full. The loader checks the
prefix against the signed `namespace`. A display-name or domain change leaves
these keys usable. Two federations may choose the same slug: a component reads
its exact key only from the verified active federation and pack revision.

Reuse the ceremony and loader's canonical JSON, size limits, signatures and
restart-only activation. They preserve every extension value, including
values for components absent from the node. A component validates the value
against its own contract before use. Unknown top-level fields still fail
admission. A custom key cannot override a standard field, grant a capability
or cause a component to be loaded. Pack authors include only data suitable
for distribution to every holder of the pack.

### 4. Distribution Defaults (`orbiplex-main`)

**Current state, verified in code.** Today all four surfaces default to empty
or inert: `peer_discovery.seeds` (`DaemonPeerDiscoveryConfig::default()`),
`network.seed_directory`, and `network.seed_directory_trust` (both
`DaemonNetworkConfig::default()`) all default to `Vec::new()`
(`daemon/src/config.rs`), and
`identity.sovereign_participant_ids` ships exactly one hardcoded placeholder
(`daemon/src/config.rs:341`) whose matching private key does not appear
anywhere else in the codebase — it functions as schema filler, not a working
root of trust. A fresh, unconfigured node cannot discover any peer or directory
today. This proposal changes that default from "safe but inert" to "safe and
actually able to join `orbiplex-main`."

The reference public federation ships as a signed default pack bundled with
the distributed software:

- Only the *verification key(s)* for this default pack are embedded/pinned in
  distributed code.
- Pack *content* (bootstrap directory list, thresholds, endorsements) can be
  updated by shipping a newer signed pack without re-baking a new binary for
  routine changes, using `key-delegation.v1` so the cold root key is rarely
  touched.
- Root custody for `orbiplex-main` SHOULD be `threshold`, not
  `any-authorized`, per the high-stakes-mechanism guardrails in
  `DEV-GUIDELINES.md` (multisig/threshold review, appeal path, audit trace).
  The selected shape is an org-kind threshold root, with `2-of-3` as the
  required minimum unless the governance charter chooses a stricter
  threshold. The production ceremony shape is frozen at this level: threshold
  root pack digest, detached multi-signature collection, deterministic
  assembly, verification before publication, rotation overlap, and appeal path
  reference. `DIA-ROOT-001` is adopted as the `orbiplex-main` root charter at
  version `0.1.0`; concrete custodian names, concrete signing keys, and the
  signed production pack remain activation deliverables and block treating
  `orbiplex-main` as production-trustworthy until documented and published.
- Federation-root custodian identities SHOULD be dedicated operational
  identities used only for root-pack approval, rotation, and recovery
  ceremonies. They SHOULD live in separate custodian `data-dir`s rather than in
  the same `data-dir` as the same person's ordinary participant/node activity.
  The reason is structural privacy and audit separation: `signatures[].key_public`
  and custody-policy authorized signer sets are public, stable correlation
  handles. Reusing a day-to-day participant identity would link root governance
  participation with unrelated Orbiplex activity by construction. Dedicated
  custodian identities remain accountable without making ordinary activity
  correlateable through the federation root.

### 5. Federation vs. Group

"Federation" in this proposal is deliberately narrow: an operational,
`data-dir`-scoped identity, one per running node instance.

Cross-federation cooperation — a Room whose membership spans participants
configured under different `federation_id`s, a Whisper public-gossip
promotion, a Corpus deliberation that solicits bids beyond one federation — is
a property of what participants deliberately do *together*, realized at the
Room/Whisper/Corpus layer. It is never a silent consequence of a node
belonging to two federations at once, because under this model it cannot: a
node has exactly one `federation_id`.

This grounds, without changing, Solution 036's existing Room exposure tiers:

- `federation-local` — bounded to participants who share the acting node's
  configured `federation_id`.
- `cross-federation/global` — a room whose membership is not bounded that way.

The lighter, cross-cutting concept is named `alliance`. An `alliance` is an
explicit cooperation relationship across federation boundaries, distinct from
both "federation" (this proposal's `data-dir`-scoped network selector) and Seed
Directory's already-used "community" trust tier. Proposal 079 defines the
minimal `alliance-policy.v1` contract: unilateral policy halves, stable member
subject pins rather than root-pack digest pins, scope intersection, explicit
denials, local-only publication, and the invariant that an alliance is only an
input to local admission, never a substitute for artifact or service-authority
verification.

### 6. Sovereign Operator Identity and Official-Service Endorsement

**Scope of the examples.** The snake-case contracts here describe
the deployed v1 family. For the proposed composite cutover use
[P076-049](#service-evidence-cutover). Preserve v1 verification for
historical evidence. Listing a subject alone grants no v2 service
mandate.

Infrastructure capability profiles (`network-ledger`, `seed-directory`,
`offer-catalog`) carried a *sovereign operator* notion that was previously
deployment-local and vague (Proposal 025 §2/§4/§6). This proposal grounds that
notion in the federation root, and moves the federation vouch off the
`capability-passport.v1` (which stays a capability *scope* artifact) onto a
dedicated endorsement artifact:

> **Sovereign operator.** A sovereign operator of federation `F` is an identity
> present in the *active* `federation-root.v1` `identity.sovereign_subject_refs[]`
> for `F` (equivalently: one of `F`'s `attestation_roots[]`). It is defined by
> the sovereign *subject*, not by a raw signing key.

The subject-not-key distinction is what keeps threshold custody intact:

- a **participant** sovereign subject can vouch with its single key;
- an **org** sovereign subject inherits its `custody_mode`/`custody_policy_ref`,
  so vouching "as the org" MUST satisfy the same `federation-root` custody
  threshold. The revised `custody-mode` therefore equals `threshold`
  for an org attestor. Holding a seat grants no personal sovereign
  authority (consistent with Open Questions §Resolved 2:
  threshold is M-of-N unique keys, not M-of-N people).

Custodian keys may attest or authorize a separate operator identity through an
explicit binding or endorsement artifact, but they MUST NOT be converted,
promoted, or derived into a full operator identity. Operator identities remain
separately generated, separately revocable subjects. If tooling is added for
this boundary, prefer explicit flows such as `custodian-identity-init`,
`custodian-key-import`, `custodian-key-rotate`, and
`custodian-attest-operator`; do not hide the transition inside root ceremony
signing.

An **official service** is one a federation vouches for cryptographically, not
only by address. Reachability and endorsement stay stratified (Proposal 014:
address evidence is not capability authorization):

- the **address** stays a rotatable pointer (`seed_directory_bootstrap[]` here,
  or `node-address-attestation.v1`);
- the **endorsement** is a single `federation-service-endorsement.v1` artifact
  (below), signed by the federation's sovereign(s). It is deliberately *not* the
  service's operational `capability-passport.v1`: the passport carries capability
  *scope*, the endorsement carries the *federation vouch*. A single-issuer
  `capability-passport.v1` never confers official status on its own.

The endorsement carries a `signatures[]` array; the sovereign subject kind only
sets how many co-signers are required — participant = 1, org = its custody
threshold (see below).

Because signers are checked against the *active* pack, key rotation is free
revocation: when a new `pack_version` drops a subject, an endorsement whose
signer set no longer meets the requirement silently lapses. Verifiers therefore
MUST re-check signer membership on every use and MUST NOT cache an endorsement
decision across pack updates.

An official-service pointer in `federation-root.v1` (a `seed_directory_bootstrap[]`
entry, or an offer-catalog recommended by a seed directory) that is labelled
or consumed as **official** MUST have a resolvable sovereign endorsement. If the
endorsement is missing or invalid, official loading/official use fails closed.
Community/address-only pointers MAY still load as advisory unendorsed pointers,
but they MUST NOT inherit official status by address, naming, or placement in a
bootstrap list. The endorsement contract and verifier rule are defined below.

For `seed_directory_bootstrap[]`, "resolvable" means the entry carries an
optional inline `endorsement` artifact that verifies against the active
`federation-root.v1` at load time. `endorsement_refs[]` MAY remain as
audit/discovery metadata, but it is not sufficient for bootstrap official
status because a reference cannot be resolved before the referenced directory is
trusted.

#### Sovereign subjects are governance-authored, not signature-derived

Membership of `identity.sovereign_subject_refs[]` is authored in the pack's
`attestation_roots[]` and only then signed; it is not derived from who signed.
In the current loader, every signature must tie back to an
attestation root or its custody policy, with no stranger signatures. Ceremony
tooling enforces it in `--strict` assembly and verification, and the daemon
loader enforces it at startup (P076-041). The [planned successor rule](#guardian-root-signing-policy)
changes that signature check while preserving the explicit endorsement roster. Signing a
pack never by itself confers standing sovereign-operator authority. A custodian
of an org root is a fraction of that org's authority, not an independent
sovereign subject, unless the pack also lists that identity as its own
`participant`-kind root. This keeps the sovereign-operator roster a deliberate
governance decision, immune to "signer creep".

One endorsement shape serves both subject kinds: the **same**
`federation-service-endorsement.v1` artifact, with a `signatures[]` array of
length 1..M. Subject kind only sets the required signer count:

- **participant subject →** one signature (`M = 1`) — not a different artifact,
  just the single-signer case;
- **org subject →** threshold co-signatures (`signatures[]` meeting the org's
  `federation-root` custody policy); no single Guardian can vouch officially.

#### Collective org action: decide, then co-sign

Key Guardians are the people entrusted with the federation root-pack signing
keys. They can sign for an org subject under its custody policy without a
shared or composed private key. Holding a key does not appoint its holder
as a founder or community representative. Two layers stay separate:

1. **Deciding is governance.** The federation's charter (for `orbiplex-main`,
   `DIA-ROOT-001`) fixes who decides each act within its scope and by what majority.
   When a vote is needed it runs under
   [Electum (P103)](103-electum-decision-and-voting-substrate.md). Its result is
   a decision record, not authority.
2. **Signing is custody.** The org performs a decided act by publishing an
   artifact whose `signatures[]` satisfy the custody rule for that act's
   purpose in the active root. Each Guardian signs the same canonical payload,
   with `signatures` omitted, using the dedicated custodian key listed in the
   roster at the latest root ceremony. The legacy format sorts independent
   signatures by `key_public`. In the revised root pack, assembly places bare
   quorum signatures first, followed by wrapped C1 consents. Each class sorts
   by the ASCII bytes of the signing `key/id` text. A key acting in both
   capacities may appear once per class. Only its bare signature can count
   toward quorum. See [P104 R2](104-post-quantum-cryptographic-migration.md#review-decisions-r1-r7).

For signature verification, majority and unanimity count authorized keys. A separate
governance mandate determines who decides; satisfying the signing threshold does not prove a vote.
With `N` authorized keys, majority is `threshold/min_signers = floor(N/2) + 1`
and unanimity is `N`. `any-authorized` lets any one authorized key act; it fits
fail-safe acts such as revocation (`DIA-ROOT-001` §8). `orbiplex-main` needs at
least `2-of-3` for `federation-root` custody (`DIA-ROOT-001` §3).

Today `federation-root` custody covers root packs and official-service
endorsements (above), while `capability-issuance` and `capability-revocation`
cover limited Messaging grants (P076-033). No purpose substitutes for another.
A new class of org act requires an explicit schema revision. P105-005,
P076-045, P106-002 and P107-001 contribute to the same pre-production revision.
[P105-016](105-swarm-genesis-founding-ceremony/root-pack-integration.md#resolution)
distinguishes org-scoped purposes from a single federation-wide rule
and checks both in the same signed pack. P107 assigns `electorate` to
community gates on Guardian acts, circle rotation and selection. P103-002
tracks the separate designation of an inter-federation snapshot issuer.
See the [purpose inventory and tracker owners](105-swarm-genesis-founding-ceremony.md#custody-purpose-revision).

The signing keys are the dedicated custodian identities (P076-013), never
ordinary participant keys or nyms. Rotation replaces them in a new root pack
(`DIA-ROOT-001` §7); the org identifier does not change.

**Decision: multisig over attributable custodian keys, not a composed org
key.**

- *Shamir secret sharing* is rejected. Each signing reconstructs the whole key
  on one machine, restoring the single-key compromise point that threshold
  custody exists to remove. The signature cannot show who approved. A roster
  change needs resharing, and old shares stay usable until the key changes.
- *FROST/DKG threshold Schnorr* ([RFC 9591](https://www.rfc-editor.org/rfc/rfc9591))
  avoids reconstruction but yields one signature that hides the signer set, so
  attribution needs a separate transcript. It also needs interactive rounds and
  resharing on rotation. It stays deferred. If adopted later, a FROST group key
  may appear as one authorized key inside a custody rule; it never becomes the
  org identifier.
- Binding the org identifier to any key, composed or not, would turn every
  roster rotation into an identity change. A keyless identifier with a
  rotatable custody policy keeps identity and authority apart.

Cost: `signatures[]` grows with the threshold, and custodian keys are public
correlation handles. Dedicated custodian identities (P076-013) bound that cost.

#### Keyless identifiers for federation-root orgs

An org that holds a federation root has no private key of its own. Its
`org:did:key` is a nothing-up-my-sleeve (NUMS) Ed25519 point, derived before
the genesis root draft is authored:

```text
# inputs: printable ASCII, no NUL bytes
# suite:  RFC 9380 edwards25519_XMD:SHA-512_ELL2_RO_
# encode: RFC 8032 point encoding
DST    = "ORBIPLEX-ORG-ID-V01-CS01-with-edwards25519_XMD:SHA-512_ELL2_RO_"
msg    = federation_id || 0x00 || genesis_ceremony_id
P      = hash_to_curve(msg, DST)
org_id = "org:did:key:" || multibase_base58btc(0xed01 || encode(P))
```

- **Verifiable.** Anyone can recompute the identifier from public inputs.
  Nobody knows the discrete logarithm of `P`, so nobody can sign with the
  embedded key. Cofactor clearing in the `_RO_` suite yields a prime-order
  point, which is a valid Ed25519 public key.
- **Stable.** `genesis_ceremony_id` names the ceremony that first published
  the root, and rotation ceremonies keep it, so the identifier survives roster
  changes. It also separates deployments that reuse the same `federation_id`
  string (Resolved 2026-07-01, item 5).
- **Classical only.** A cryptographically relevant quantum computer could
  compute the discrete logarithm of any Ed25519 point. That changes nothing
  while the invariant below holds, because no custody rule lists the embedded
  key ([P104](104-post-quantum-cryptographic-migration.md)).
- **Recorded outside the pack for now.** `federation-root.v1` is closed and has
  no ceremony ID field. The genesis manifest and public transcript supply
  the derivation inputs today. Under P105-005 the pack signs both
  `federation-id` and `genesis-ceremony-id`. Require equality with the
  ceremony inputs before derivation. P076-040 owns the production check.

**Target invariant: the key embedded in a federation-root org identifier is
never authority.** Org authority comes only from the custody rule for the act's
purpose, and no custody rule may list the key embedded in its own `org/id` as a
signer.

Current state:

- No verifier accepts the embedded key on its own. The root loader, the
  endorsement verifier and the Agora resolver evaluate org authority only
  through custody rules.
- The daemon loader rejects a root whose custody rule, for any purpose, lists
  the embedded key as a bare key or as a participant id (P076-041). Endorsement
  and alliance-half verification resolve org signers from the loaded root, so
  they inherit the rule.
- Ceremony tooling does not check it yet (P076-040): it can still author and
  assemble such a pack, which the daemon then refuses. Ceremony smoke tests
  reuse one key as both org identifier and custodian.
- Agora selects an `org-custody-policy.v1` artifact by `custody_policy_ref`
  from its local `agora_service.authority_policy` registry. The active root
  does not supply this policy. The resolver counts any listed key, including
  the key embedded in `org/id`. Threshold mode verifies an inline
  `org-custody-decision.v1`. Ceremony tooling has no decision assembler.
  P076-042 owns the transition to root custody rules.

A deployment whose root lists the embedded key fails closed at startup. Its
Guardians must sign a new pack with a higher `pack_version` that drops that
seat, first adding a Guardian if the threshold would otherwise become
unreachable.

Keyed orgs created on a Node remain a separate class: the console
`Create Organization` flow generates an org key, and the `recovery-org` signing
purpose uses it to sign `recovery.envelope.v1`. The single-key organization
profile of [P038 §5](038-key-roles-and-key-use-taxonomy.md#5-organization-key)
covers only this class. Such an org must not hold a federation root. Runtime
verifiers cannot tell the two classes apart from the identifier alone, so the
invariant rests on custody rules, not on identifier shape.

#### Agora decisions under root custody (P076-042) {#agora-root-custody-decision}

In the revised root, P105-005 defines the signed, optional
`agora-authority` rule and its fixtures. P106-002 checks coexistence
with the software and conformance purposes. For a root-listed org, resolve
at most one such rule in the org's referenced custody policy. Absence gives
no authorization for an Agora act on behalf of that org. A conflicting
local custody policy blocks startup, including a local grant absent from
the active root. If local rules assign different rosters or TTLs to
different topic patterns, merging them may broaden a grant. Treat that
case as a conflict. Other custody purposes confer only their own permissions.

Both Agora admission paths enforce the signed topic namespace and any
delegation TTL. With a configured TTL, require a valid delegation expiry
within the limit measured from the record's `authored/at`. Verify the
required delegation in both modes. Under `any-authorized`, check the
record signer against the rule. Under `threshold`, verify the assembled
decision against the rule's minimum number of distinct authorized keys.

[P104-024](104-post-quantum-cryptographic-migration.md#implementation-tracker)
freezes one `org-custody-decision.v2` contract for the root-rule transition
and the canonicalization change. Its quorum signs both the identity of the
governing rule (`org/id`, purpose `agora-authority`) and the digest of the
specific Agora record being authorized. The verifier resolves that rule in
the accepted root for the decision. The ceremony and both admission paths
consume the same [P104 §4.3 target projection](104-post-quantum-cryptographic-migration.md#agora-custody-decision).
To compute `target/record_digest`, omit the top-level `relay/received-at`,
`relay/id` and `relay/hops`, and the decision at
`signature` → `key/delegation` → `org/custody_decision`. Keep `record/id`,
the author proof and the remaining delegation. Hash the JcsV1 bytes with
SHA-512 and encode as `sha512:` plus unpadded base64url. The quorum signs
the JcsV1 decision with its top-level `signatures` field omitted under
the §7.2 signature domain `org-custody-decision.v2` of P104.

Keep historical v1 decisions on their original policy and byte contracts.
Verify the record target and quorum signatures with their deployed NFC
projections under the applicable historical authority. A v1 replay grants
no new admission under a v2 root rule.

#### Service evidence at the identity cutover (P076-049) {#service-evidence-cutover}

**Design frozen at project level, revision 3, 2026-12-17.**
The [service evidence baseline](076-federation-identity-and-network-selector/service-evidence-baseline.md#revision-3)
defines F-01–F-07 and the acceptance criteria for
[SE01–SE10](076-federation-identity-and-network-selector/service-evidence-baseline.md#acceptance)
and [OA01–OA10](076-federation-identity-and-network-selector/organization-service-decisions.md#acceptance).
Keep the [P105-005 common shape](105-swarm-genesis-founding-ceremony/root-pack-baseline.md#routes)
unchanged. P076-051 integrates the following additions for P105-016
to verify before D9.

- [P024-014](024-capability-passports-and-network-ledger-delegation.md#service-scope)
  supplies `capability-passport.v3` for the new node and its scope.
  The service v2 proofs use separate P104 domains and exact
  `node:did:obx` identities. A matching URL cannot bridge identities.
- [Service mandates](076-federation-identity-and-network-selector/service-evidence-baseline.md#mandates)
  select eligible attestors per capability. For each action resolve
  the [Guardian requirement](107-guardian-powers.md#service-powers)
  and any [organization vote](#org-service-decisions) independently.
  Neither supplies service signatures. A power to change attestation
  roots cannot substitute for any of them. `purposes` stays informational.
- Require the participant's own descriptor and signature or the
  endorsing org's ordinary `federation-root` threshold. Withdrawal
  uses the same subject and the configured single-key or threshold
  rule. Only suspension is provisional. Neither C1 nor the pack's
  founding threshold supplies a vote or reduces custody.
- For official bootstrap include `scope-proof` and `endorsement`
  on the directory. Carry `federation-service-endorsement-revocations`
  at pack level. Admit the claim once per directory and re-evaluate
  current use through S041, including withdrawal and suspension across
  all aliases. Never downgrade a malformed pack. Apply the
  [SE08 replay rule](076-federation-identity-and-network-selector/service-evidence-baseline.md#lifecycle)
  so expiry and detached withdrawal cannot strand a new reader at
  an older head. Pack withdrawals remain part of the signed history.

[P076-050](076-federation-identity-and-network-selector/service-evidence-implementation.md) defines the verifier.
[P076-051 candidate 2](076-federation-identity-and-network-selector/service-evidence-integration.md#handoff)
joins it to the ceremony, recovery and directory owners. Verify
withdrawals and Guardian interventions independently. Use
[one evaluation](076-federation-identity-and-network-selector/service-evidence-integration.md#evaluation)
across all ranges needed by a vote. On restore authenticate
[prior admission](076-federation-identity-and-network-selector/service-evidence-integration.md#admission-proof)
before applying later evidence.
Apply the [attestor window](076-federation-identity-and-network-selector/service-evidence-baseline.md#attestor-time)
`[valid-from, valid-until)` to the individual service attestor.
Verify each act at its signed time and each inclusion with continuous
authority across handoffs. Recheck present use at trusted `now`.
An expired appointment cannot invalidate a previously verified
withdrawal or undo historical admission. This design revision leaves
the deployed v1 reader unchanged.

#### Organization votes on services (P076-052) {#org-service-decisions}

The [revision 3 contract](076-federation-identity-and-network-selector/organization-service-decisions.md#rules)
lets an org in `attestation-roots` require a member or council ballot
for a specific service and action. The federation signs those rules in
`organization/powers`. A `direct` mandate needs no Guardian ballot.
It still requires the org ballot if configured. Keep the signer rule
separate. Fifteen members can vote and two representatives can sign.
Require both approvals if the mandate also selects `guardian`.

[P076-050](076-federation-identity-and-network-selector/service-evidence-implementation.md#requirements)
derives the roles and rules from the trusted base and act. Check
the org target against that act and the Guardian target against
the corresponding P107 intervention. P103-019 verifies each org
electorate and tally against the pack's roster, instance, witness
and timing rules.
P076-052 binds the org decision to the act. P107-014 owns the
Guardian intervention. Each approval has its own entry in the signed
`decision-refs` object. Use [OA01–OA10](076-federation-identity-and-network-selector/organization-service-decisions.md#acceptance)
for the combined path. Registry-based membership stays deferred.
The historical family below has no such extension.

#### `federation-service-endorsement.v1` (the single endorsement artifact)

A thin artifact — the `signatures[]` shape of `federation-root.v1`, a distinct
domain — by which a federation's sovereign(s) vouch for an official service. One
artifact serves both subject kinds: `signatures[]` of length 1 for a participant
subject, `M`-of-N for an org subject. It stays separate from the service's
operational `capability-passport.v1`: the passport carries *scope*, the
endorsement carries *the federation's vouch*.

Minimal contract sketch:

- binds `federation_id`, service `node_id`, `capability_id`
  (`seed-directory` | `offer-catalog` | ...), `issued_at`, `expires_at`,
  optional `policy_ref`, optional `revocation_ref` (where endorsement
  revocations are expected to appear), and an `endorsement_id`;
- names the **endorsing sovereign subject** in `endorser_subject_ref`
  (`(participant|org):did:key:...`), which MUST be present in the verifier's
  active `identity.sovereign_subject_refs[]`. The artifact names the subject
  explicitly rather than inferring it from the signers, so the verifier knows
  *which* custody policy applies even with several org roots or overlapping keys;
- `signatures[]` — one `{key_public, value}` per co-signer, each over
  `federation-service-endorsement.v1\x00 || canonical JSON/JCS payload_without_signatures`
  (domain separator distinct from `federation-root.v1`, so a root-pack signature
  can never be replayed as an endorsement, or vice versa);
- `additionalProperties: false`; unknown top-level fields rejected.

Verifier acceptance:

1. each signature verifies over the canonical payload;
2. resolve `endorser_subject_ref` in the active `identity.sovereign_subject_refs[]`
   (else reject). If the subject is `kind = participant`, its own key MUST be the
   sole signer. If the subject is `kind = org`, the signatures MUST satisfy *that
   org's* `federation-root` custody policy — the custodian keys sign *on behalf
   of* the org and are **not** themselves sovereign subjects (this is exactly why
   the artifact names the subject rather than inferring authority from the
   signers, preserving "governance-authored, not signature-derived"). The local
   `endorsement-multiplicity` policy (below) may raise the bar. Rotation that
   removes the subject, or drops its satisfying signer set below the requirement,
   lapses the endorsement (re-check on every use, no cross-pack caching);
3. `capability_id`/`node_id` match the service being consumed, `expires_at` is
   in the future, and `endorsement_id` is not revoked.

The [planned P058 alias writer](058-contact-catalog.md#federation-contact-alias)
uses this exact-capability check. Federation custody governs who may endorse
the service. A separately authenticated allocation policy selected by the
active federation configuration governs which writer and receipt proof the
client accepts. The endorsement signers' threshold does not set a threshold
for individual alias reservations.

For [P058-024 / S025](../60-solutions/025-contact-catalog/025-contact-catalog.md#alias-allocation-authority)
that policy also authenticates the required witness rule (separate operator
and key custody in the pilot), checkpoint freshness limits, the
[S025 clock parameters](../60-solutions/025-contact-catalog/025-contact-catalog.md#alias-service-clock)
(maximum tick gap and membership freshness), and the predecessor cutoff
(log sequence and checkpoint digest) on a writer change. Fence the old key
for new mutations. A successor imports the
verified state, including lease revisions, the witnessed service clock and
lease window baselines or paused credit, membership suspensions, holds and
disputed names, and refreshes proofs
without reallocating names. Readers verify the new policy before use.
Exercise an endpoint-only move, a writer/key change and a stale old-key reply
at the same generation. A Seed Directory may distribute or, if separately
mandated, witness opaque checkpoints. Neither role confers power to allocate.
This planned integration is qualified under P058-024; the existing
official-service endorsement and root bootstrap keep their original scope.

#### Endorsement acquisition is source-agnostic

The endorsement is a self-verifying artifact, so **where a consumer got it
carries no authority**. A consumer verifying an official service MAY rely on
whichever copy is available:

1. a **locally cached** endorsement (obtained earlier, still unexpired),
2. the **Seed Directory** read surface (`GET /cap*` `endorsement` field,
   Proposal 025 §3),
3. the **serving node itself** — the existing
   `capability-advertisement.v1` `capabilities_presented[].endorsements[]`
   slot already carries "federation or issuer endorsement artifacts" over the
   post-handshake capability exchange (Proposal 014 §4), so the service can
   present its own proof without any directory round-trip.

Verification is **identical regardless of source**: resolve
`endorser_subject_ref` in the consumer's *active* root, check signer set,
expiry, and revocation. Provenance never substitutes for verification, and a
copy from a "more trusted" source grants nothing extra — freshness, revocation,
and the active root are the only discriminators.

**Single-exchange verification (no connect-time round-trips).** The normal
path is: the client connects, and the P014 session baseline already delivers
everything in one capability exchange — `capabilities_presented[]` carries the
`passport` *and* `endorsements[]` in the same message. From there,
official-status verification is **pure local computation**: the active
federation root (loaded from the `data-dir`), the local revocation view
(background-polled per Proposal 025 §5, bounded staleness by design), and the
clock. A consumer MUST NOT need a live Seed Directory query to decide official
status at connect time — the directory is discovery and revocation *feed*, not
per-connection authority. Service nodes SHOULD therefore include their current
endorsement in every capability advertisement for their official capabilities
(the P076-023 cache keeps it at hand).

#### Endorsement multiplicity policy (verifier-local)

A consuming node (and a Seed Directory at registration) MAY require *more* than
the subject-kind default through a local `endorsement-multiplicity` policy:

- `subject-default` — participant subject = 1, org subject = its custody
  threshold (the §6 default);
- `mirror-root-threshold` — require the federation root's own custody threshold
  regardless of subject kind;
- `explicit-N` — require at least `N` distinct sovereign co-signers.

Policy raises, never lowers, the bar. On the v1 path a service whose available
endorsement does not meet the effective requirement downgrades to an unendorsed
community pointer. The [combined path](#service-evidence-cutover)
requires separate authorization for a community query.

Multiplicity counts **signers within the named `endorser_subject_ref`**, not
distinct sovereign subjects: a participant subject always yields exactly one
accepted signer, so `explicit-N` with `N > 1` deliberately makes
participant-endorsed services unacceptable under that local policy. A future
policy that requires vouches from several *distinct* sovereigns would count
distinct valid endorsement artifacts (one per subject), not signatures inside
one artifact; that is out of scope for v1.

## Relationship to Existing Proposals

- **Proposal 054 / Solution 031 (Seed Directory).** This proposal elevates
  `federation_id` from a per-trust-entry tag to a node-wide selector, and gives
  concrete shape to the "federation pack" / "distribution defaults" language
  already present there. Seed Directory's own trust-tier model
  (personal/community/federation-endorsed) is unchanged; a federation's
  bootstrap directory list is what a fresh node under that federation starts
  from.
- **Solution 021 (Agora Authority).** Reused for its custody-mode pattern
  (`any-authorized`/`threshold`, `AgoraAuthorityRootConfig`) and
  `key-delegation.v1`; this proposal adds no new key-authority mechanism. Agora
  Authority's own `authority_roots[]` remain a distinct, narrower, per-relay,
  namespace-scoped configuration — explicitly local policy, not a federation-wide
  contract (Solution 021: "MUST NOT be used as a policy input by other relays").
  For a root-listed org, the revised pack supplies the explicit custody rule
  described in [§6](#agora-root-custody-decision). Relays retain their local
  assurance and routing decisions within that signed scope.
- **Proposal 070 / Solution 036 (Room).** Grounds the existing
  `federation-local` / `cross-federation/global` exposure tiers in a concrete
  node-level definition without changing them.
- **Proposal 074 (Multi-Node Federation Harness).** Can pin distinct,
  structurally isolated `federation-root.v1` files per test node — a
  "testnet"-style harness federation, distinct from `orbiplex-main`, instead of
  ad hoc per-test configuration.
- **Proposal 014 (Node Transport and Discovery MVP).** `peer_discovery.seeds[]`
  is exactly P014's static seed peer list, "the mandatory first bootstrap layer."
  This proposal's distribution defaults are what let that layer be non-empty
  for `orbiplex-main` out of the box, instead of requiring every fresh node to
  be told about a first peer manually.
- **Proposal 075 (Matrix Homeserver Runtime Profile).** P075's "Matrix as an
  Inter-Federation Carrier" profile is Matrix used as an optional carrier for
  moving federation-relevant data between two Orbiplex federations. Matrix's
  own homeserver-to-homeserver federation protocol is not what this proposal
  means by federation and must not become a stand-in definition for it — the
  same carrier-is-not-authority rule P075 already applies to Room/Agora/AD,
  applied one level up to the concept of federation itself.
- **Proposal 069 (Corpus).** Taxonomy artifacts already carry `federation/id`
  identifying the owning/signing federation for a namespace. This proposal's
  node-level `federation_id` is what a node uses to decide whether it treats an
  artifact's asserted `federation/id` as its own or as an explicitly recognized
  foreign one. Field-naming convention differs today (`federation/id` in
  taxonomy fixtures vs. `federation_id` in Seed Directory config) is deliberate:
  config/runtime registry artifacts use `federation_id`, while wire/domain
  artifacts may keep `federation/id`.
- **`federation_unavailable` crisis detector** (daemon configuration). Already
  monitors peer/Seed Directory reachability. Should be read as monitoring
  reachability of the node's *configured* federation's infrastructure
  specifically, which this proposal makes an explicit, named thing rather than
  an implicit global assumption.
- **Proposal 036 (Memarium).** The Community memory space's
  `ReplicationScope::Federated` (documented, not yet implemented) resolves
  against this proposal's `federation_id`: replication is bounded to peers
  sharing the local node's federation, a hard ceiling that a cross-federation
  alliance must not widen. Sharing Community-space knowledge
  across a federation boundary remains the existing explicit
  Community-to-Public promotion (Memarium section 3.3), riding Agora's
  federation-agnostic substrate — never an implicit consequence of shared
  Room/group membership.

## Data Contracts

- `federation-root.v1` (new) — the `data-dir`-scoped root config file:
  `federation_id`, `attestation_roots[]` (participant or org + custody mode),
  optional self-contained `custody_policies[]`,
  `bootstrap_seed_peers[]`, `seed_directory_bootstrap[]`, `signatures[]`,
  optional `policy_ref`/`endorsement_refs[]`. `seed_directory_bootstrap[]`
  entries require explicit `enabled` and may carry inline `endorsement`, the MVP
  official-status proof; `endorsement_refs[]` remain non-authoritative metadata.
  Schema:
  [`doc/schemas/federation-root.v1.schema.json`](../../schemas/federation-root.v1.schema.json);
  example: [`doc/schemas/examples/orbiplex-main.federation-root.json`](../../schemas/examples/orbiplex-main.federation-root.json);
  negative examples include an
  [unsigned pack](../../schemas/examples/invalid/unsigned.federation-root.json)
  and an [invalid inline endorsement](../../schemas/examples/invalid/bad-inline-endorsement.federation-root.json).
- `seed-directory-trust.v1` (existing, Proposal 054) — unchanged; a
  federation's bootstrap list populates this registry on first run.
- Reused unchanged: `capability-authorization-policy.v1`, `key-delegation.v1`,
  and the Agora Authority organization-root configuration shape.
- `federation-service-endorsement.v1` (new, §6) — the sole official-service
  *endorsement* artifact: a thin multi-signature (1..M) vouch naming the
  endorsing sovereign subject (`endorser_subject_ref`) and the endorsed
  `node_id`/`capability_id`.
- `capability-passport.v1` (existing, Proposals 024/025) — unchanged, used only
  for capability *scope*/advertisement; it never confers official status (§6).

## Failure Modes and Guardrails

| Failure | Risk | Mitigation |
|---|---|---|
| Root-config file missing/unreadable | Node silently runs under wrong trust | Fail closed by default: refuse to start unless the operator explicitly enables the bundled dev fixture. |
| Root-config file present but signature/custody threshold not met | Unauthorized root trust accepted | Fail closed at startup, not a degraded-mode warning. |
| Two `data-dir`s point at overlapping storage (for example a shared object-store path) | Cross-federation data leakage | Detect and refuse at startup; never silently merge. |
| Bundled `orbiplex-main` fixture enabled in production | Node relies on a bootstrap fixture rather than production root custody | Treat `federation.allow_bundled_fixture_root = true` as development/demo-only; production deployments provide an explicit signed data-dir pack. |
| Bundled fixture bytes differ from the pinned digest | A modified fixture inherits the invalid-signature bypass | Refuse the bypass and validate signatures normally, which currently rejects the fixture signature. |
| Legacy data-dir state has the same `pack_version` but no `pack_digest` | First post-upgrade load could pin the currently present pack bytes | Accept as a one-time migration caveat for pre-digest state only; after migration, same-version digest swaps are rejected. |
| Local attacker can write `federation-root.state.v1.json` | Anti-rollback state can be edited down | State guard is an operational guard against honest mistakes, not tamper-proof storage. Signature/custody verification remains the trust boundary; protect `data-dir` with host filesystem controls. |
| Operator assumes changing `federation_id` in a running config reloads trust | Stale keys/directories remain active | `federation_id` changes require a new `data-dir`; document and enforce that a live config reload MUST NOT silently accept a `federation_id` change. |
| Root custodian reuses an ordinary participant identity or ordinary node `data-dir` | Public root signatures become a correlation handle for unrelated Orbiplex activity | Use dedicated root-custodian participant identities and separate custodian `data-dir`s for federation-root ceremonies; do not use nyms, ordinary operator identities, or day-to-day participant keys as root custodians. |
| An "official" `seed-directory`/`offer-catalog` is trusted from its address alone, with no resolvable sovereign endorsement | Address authority is mistaken for federation authority; a swapped pointer inherits "official" trust | Fail closed for pointers labelled or consumed as official unless a valid `federation-service-endorsement.v1` resolves (endorsing subject ∈ active `sovereign_subject_refs[]`; participant = its key, org = custody met). Community/address-only pointers may load as advisory, but never as official (§6). |
| A sovereign subject is rotated out but its previously issued service passports keep being honored | Stale endorsement outlives the federation's trust in that key | Verifiers resolve issuer against the *active* pack on every use and MUST NOT cache an endorsement decision across `pack_version` updates; rotation lapses endorsement for free (§6). |

## Open Questions

Resolved at the design layer on 2026-10-16 (opened 2026-10-12):

1. **Limited Messaging grants without sovereign admission.** The
   [accepted decision record](076-limited-messaging-grants-decision.md) separates
   beneficiary, delegate signer and active-root anchor. It adopts one signed,
   bounded Messaging issuance edge, an explicit online status authority for
   300-second revocation observations, request-specific receive/INAC consent and
   separate org issuance/withdrawal custody purposes. Participant and delegate
   remain outside the sovereign roster; identity creation, binding, setup and
   retry grant no sovereign standing. P032 signing-key delegation is not a
   substitute for this issuance proof. P076-028..034 track vertical implementation
   and qualification; design adoption does not establish runtime support or
   release readiness. General-purpose ordinary-user issuance, multi-user Nodes
   and onward delegation remain outside the adopted scope.

Resolved 2026-07-03:

1. **Seed Directory bootstrap TLS pin rollout and rotation.**
   `seed_directory_bootstrap[].tls_certificate_sha256` is a strict root-pack
   field. Because `federation-root.v1` uses `additionalProperties: false`,
   adding, removing, or changing this field in a published pack is a root-pack
   migration and MUST use a higher `pack_version` plus a coordinated loader and
   fixture rollout. MVP uses one active leaf-certificate pin per Seed Directory
   endpoint. Certificate rotation is therefore a new signed root pack followed
   by daemon restart; multi-pin grace windows are a future extension, not part
   of the current contract.

Resolved 2026-07-02:

1. **Bootstrap endorsement delivery and the "official" label for
   `seed_directory_bootstrap[]` entries.** Official bootstrap status is derived
   from an inline optional `endorsement` artifact on the bootstrap entry. The
   entry is official only when that `federation-service-endorsement.v1` artifact
   is present and verifies against the active `federation-root.v1`; otherwise
   it loads only as a community/advisory pointer. `endorsement_refs[]` may
   remain as audit/discovery metadata, but it is not sufficient for bootstrap
   official status because references cannot be resolved before the referenced
   directory is trusted. MVP does not add a separate `official` flag; official
   status is derived from the verified endorsement artifact to avoid redundant
   state and flag/artifact inconsistency.

Resolved 2026-07-01:

1. The lighter, cross-cutting cooperation concept is named `alliance`.
2. `orbiplex-main` uses an org-kind threshold root; `2-of-3` is the required
   minimum (amended 2026-07-03 from the earlier `3-of-5` initial target), and
   the governance charter may choose a stricter threshold.
   Concrete custodian names, rotation ceremony, appeal path, and production
   signer roster remain governance deliverables, not schema questions. Runtime
   custody modes are exactly `any-authorized` and `threshold`; `threshold` means
   M-of-N unique authorized signing keys, not M-of-N people/orgs.
3. `federation-root.v1` uses `federation_id` (snake_case), deliberately matching
   its closest sibling artifact `seed-directory-trust.v1`. Config/runtime
   registry artifacts use `federation_id`; wire/domain artifacts such as Corpus
   taxonomy records may keep `federation/id`.
4. ~~Should a node ever hold root-config files for more than one federation and
   switch which is "active" without a full `data-dir` change, or should "one
   federation per `data-dir`, no exceptions" remain absolute?~~ **Resolved:**
   "one federation per `data-dir`, no exceptions" is absolute. An operator
   needing more than one federation (for example public + corporate) runs one
   `data-dir` per federation and switches which is active by choosing which to
   start the daemon against; a running instance is never concurrently a member
   of two federations. See section 2.
5. `federation_id` collisions are handled by explicit local pinning of the root
   pack digest and root keys. The string is not a global ownership claim, and
   first-seen-wins is not a trust rule.
6. Runtime should add `identity.sovereign_subject_refs[]` now, preserving
   `identity.sovereign_participant_ids[]` as the narrower participant-only
   compatibility projection. This lets an org-kind `orbiplex-main` threshold
   root be represented from the start instead of shipping a participant-only
   root that must be semantically migrated later.

Resolved 2026-07-02:

1. `federation-root.v1` activation is restart-only. A bounded hot reload is not
   part of the current contract.
2. `seed_directory_bootstrap[].enabled` is explicit in every root pack entry.
   There is no hidden default admission for federation-endorsed directories.
3. `orbiplex-main` freezes the threshold-root model and ceremony shape
   (digest, detached signatures, deterministic assembly, verification, rotation
   overlap, and appeal reference), while concrete signer roster, concrete keys,
   final custody threshold at or above the `2-of-3` minimum, and final
   appeal body remain governance deliverables.
4. Official-service pointers fail closed without a resolvable
   `federation-service-endorsement.v1`. Community/address-only pointers may
   load as advisory unendorsed pointers, but not as official.

### Mandate to endorse an artifact field definition {#artifact-definition-mandate}

Under [P085-047](085-operator-sovereign-extensibility-and-experiment-packages.md#p085-047),
authorized issuance of the federation's own definition and endorsement of an
external publisher's definition both admit the exact schema federation-wide.
Every participant node and every service handling the target family/version in
that federation must honor either decision. Endorsement preserves the external
publisher's identity. Local admission remains available independently.

P076-045 must freeze how the active trust configuration identifies an
authorized subject among `attestation_roots[]`, its purpose, scope and
signing threshold, and the evidence an offline verifier needs for validity
and withdrawal. A roster entry alone, a matching slug or an endorsement for
a public service cannot authorize schema issuance or endorsement.

Implement P076-045 against the P105-005 org custody rule collection. Use the
referenced org policy's optional `artifact-schema-endorsement` rule for the
declared family/version scope. Count distinct eligible signing keys under
that rule. Supply the verified offline decisions and signed packs with and
without the rule to [P105-017](105-swarm-genesis-founding-ceremony.md#artifact-schema-mandate-acceptance).
[RC02](105-swarm-genesis-founding-ceremony/root-pack-integration.md#acceptance)
requires both P105-017 variants before the D9 freeze.

## Implementation Tracker

Status values: `todo`, `in-progress`, `partial`, `done`, `deferred`.

| ID | Item | Status | Notes |
|---|---|---|---|
| P076-001 | Define `federation-root.v1` schema | done | `doc/schemas/federation-root.v1.schema.json` is accepted; covers exactly `peer_discovery.seeds[]`, `network.seed_directory[]`, `network.seed_directory_trust[]`, `identity.sovereign_subject_refs[]`, the participant-only compatibility projection `identity.sovereign_participant_ids[]`, plus `federation_id`, `pack_version`, attestation-root/custody refs, self-contained `custody_policies[]`, explicit `seed_directory_bootstrap[].enabled`, optional inline `seed_directory_bootstrap[].endorsement` as the bootstrap official-status proof, and optional `seed_directory_bootstrap[].tls_certificate_sha256` for transport pinning; `additionalProperties: false` at every level; `kind` constrains attestation-root id prefixes; custody policy v1 requires one `federation-root` rule and P076-033 adds an explicit paired issuance/revocation policy; `tls_certificate_sha256` and `key_public` patterns matched to the real runtime formats (base64url digest, bare multibase fingerprint); wired into `scripts/validate-json-schemas.sh` (`*.federation-root.json` mapping, next to `*.seed-directory-trust.json`); `make validate-schemas` passes. Positive examples now cover participant-root, org-threshold, and inline bootstrap endorsement shapes; negative schema-shape fixtures cover missing custody, unsigned/unknown fields, bad inline endorsement shape, forbidden redundant `official`, missing `enabled`, and malformed Seed Directory TLS pins; signature-validity, referenced-policy mode parity, endorsement verification, custody-threshold failures, including threshold-not-met, and TLS pin transport enforcement are covered by node runtime tests because JSON Schema cannot express cryptographic truth, clean cross-array references, or live transport evidence. The org-threshold example is mirrored into `node/protocol/contracts` and exercised by `schema-gate/tests/federation_root_contracts.rs`. |
| P076-002 | Promote `federation_id` from per-entry tag to node-wide config | done | Node runtime now has a node-wide `federation.federation_id` config surface and includes it in the daemon config snapshot. Config-selected non-default federation ids must match the loaded `federation-root.v1`, so `federation_id` is no longer only an attribute of individual Seed Directory trust entries. |
| P076-003 | Load `federation-root.v1` from `data-dir` at daemon startup | done | Node startup now schema-gates and loads `<data-dir>/federation-root.v1.json` when present. If no explicit file exists, startup fails closed unless the local operator explicitly enables the bundled `orbiplex-main` dev fixture. Accepted packs project seed peers, Seed Directory bootstrap/trust, and sovereign identity roots into daemon config. Explicit data-dir packs require real Ed25519 signatures over canonical payloads, participant roots must be self-signed, org roots are evaluated against self-contained `custody_policies[]`, inline bootstrap endorsements are verified against the active root before a Seed Directory is projected as `federation-endorsed`, invalid inline endorsements fail closed for the whole root pack, and the loader fails closed on schema/semantic/signature/custody errors plus state downgrade/mismatch. Bootstrap entries without inline endorsement remain advisory/community, never official. |
| P076-004 | Ship a signed `orbiplex-main` default federation pack | partial | Node ships a bundled `orbiplex-main` federation-root fixture that exercises the runtime path and populates the four surfaces, but it is not trusted by default. Treat it as a development/demo bootstrap fixture, not production root authority, until the adopted root charter is activated through named Key Guardians, concrete keys, final signer roster, and a signed production pack. The charter is now an adopted initial implementing act: `doc/normative/50-constitutional-ops/en/ORBIPLEX-MAIN-ROOT-CHARTER.en.md` (`DIA-ROOT-001`, 0.1.0, with a PL twin); roster/keys remain deliberately unfilled until the activation ceremony. The threshold-root ceremony shape is frozen in this proposal, but the production roster and signed pack remain governance-authored activation work. |
| P076-005 | Add a startup guard against overlapping `data-dir`/storage paths | done | Node writes a local `federation-root.state.v1.json` under the selected `data-dir` and rejects startup if the stored federation differs, if the root digest changes unexpectedly, or if the accepted `pack_version` would roll back. This preserves the "one federation per `data-dir`" invariant. The state file is an operational guard, not tamper-proof storage against a local actor who can write the data-dir. |
| P076-006 | Cross-reference Room's `federation-local`/`cross-federation` exposure docs with this proposal's node-level definition | done | Solution 036 now explicitly grounds Room `federation-local`, `cross-federation`, and `global` exposure in the active `federation_id` selected from `federation-root.v1`, while preserving Room's carrier-neutral boundary. |
| P076-007 | Update Proposal 075's "Federated Homeserver Deployment" framing | done | Renamed to "Matrix as an Inter-Federation Carrier"; Executive Summary and Non-Goals now state explicitly that Matrix's homeserver-to-homeserver federation protocol is a separate mechanism from Orbiplex's own federation identity, and that adopting it is not a goal. |
| P076-010 | Ground Memarium's `ReplicationScope::Federated` in `federation_id` | done | Proposal 036 section 3.1/3.2 now defines `Federated` as bounded to peers sharing the node's `federation_id`, and section 3.3 states that cross-federation Community sharing is the existing explicit Community-to-Public promotion, never implicit group/Room membership. |
| P076-011 | Add an org-kind sovereign root surface (`identity.sovereign_subject_refs[]`) | done | Node config now has `identity.sovereign_subject_refs[]` with participant/org kind, optional custody metadata, purpose refs, and a participant-only compatibility projection into `identity.sovereign_participant_ids[]`. Org entries are representable and validated for custody metadata; org federation-root signature evaluation is implemented through self-contained `custody_policies[]` rather than being a config-shape blocker. |
| P076-012 | Verify federation-root signatures and custody policies at startup | done | The daemon canonicalizes the federation-root payload without `signatures[]`, verifies Ed25519 signatures, requires participant roots to have a matching self-signature, evaluates org roots with `any-authorized` or `threshold` custody rules for `purpose = federation-root`, counts threshold over unique authorized keys, rejects empty/missing explicit packs by default, pins/migrates the data-dir state digest, and keeps the bundled `orbiplex-main` fixture behind explicit `federation.allow_bundled_fixture_root = true` plus a raw-digest-pinned bypass so production deployments require an explicit signed data-dir pack. |
| P076-013 | Document root custodian operational separation | done | Production federation-root custodians should use dedicated participant identities and separate custodian `data-dir`s for root-pack approval, rotation, and recovery ceremony work. Public `signatures[].key_public` values and custody-policy signer sets are stable correlation handles, so ordinary participant identities, ordinary node data-dirs, and nyms must not be reused as federation-root custodians when privacy separation matters. Node-side ceremony tooling documents this operational guardrail. |
| P076-014 | Provide hard-MVP federation-root ceremony tooling | done | Node-side tooling can derive public ceremony identities from node participant mnemonics, generate passphrase-encrypted PEM custodian keys by default, and sign root packs with encrypted or legacy plaintext PEM keys, mnemonics, plaintext participant key records, plaintext data-dirs, or encrypted participant signing keys opened through the narrow Rust unlock helper. The tool supports manifest digest verification, strict pre-assembly signature checks, per-root custody threshold verification, production `orbiplex-main` profile checks, and an end-to-end smoke test that covers encrypted PEM keygen/signing, encrypted data-dir signing, and production-profile positive/negative cases. Plaintext PEM output is an explicit disposable-fixture mode, not production ceremony storage. This remains MVP multisig custody, not FROST/DKG threshold signing. |
| P076-008 | Define the `alliance` cross-federation cooperation concept | done | Concept plus minimal unilateral policy contract are frozen in Proposal 079 as `alliance-policy.v1`; runtime enforcement is deferred and tracked in P079 rather than hidden inside P076. |
| P076-009 | Update Proposal 074's harness to pin distinct federation-root files per test node | done | Node acceptance seeders now write explicit signed `federation-root.v1` packs into local profile data dirs, refresh placeholder node ids to runtime `node:did:key` values after first boot where needed, and embed signed `federation-service-endorsement.v1` artifacts for Seed Directory bootstrap entries that claim `federation-endorsed`. Pre-first-boot roots may intentionally omit Seed Directory bootstrap entries until real runtime DID node ids exist, instead of giving official status to placeholders. Story-005 seeds one deterministic harness-only participant key per profile before first boot and includes the matching participant roots and signatures in both initial and refreshed packs; each private key remains on its own profile. Story-010 refreshes its root with the imported Marcin/Daniel participant roots and matching harness-only signatures; each node's readiness selects only the root key present locally, so no participant private key is copied between nodes. Story-011 additionally creates provider participants during first boot, inserts B/C participant attestation roots with matching self-signatures into the refreshed runtime root, restarts, asserts `/v1/seed-directory` active trust, and then exercises capability passport issue/publish through the active root projection. Story-005, Story-009, Story-010, and Story-011 no longer rely on loose trust-list shortcuts for official local Seed Directory bootstrap. These local roots are acceptance fixtures, not production org/threshold ceremony roots; Story-011 may include additional local participant roots only to exercise root-backed runtime projection. Broader multi-federation matrix polish remains a future P074/testnet extension. |
| P076-015 | Ground "sovereign operator" in the federation root | done | The §6 definition now treats a sovereign operator of federation `F` as a subject in `F`'s active `identity.sovereign_subject_refs[]`; participant subjects vouch with their own key and org subjects are held to their `federation-root` custody policy. Proposal 025 §2/§4/§6 now uses this split: `capability-passport.v1` is scope-only, while official-service status is carried by `federation-service-endorsement.v1`. |
| P076-016 | Enforce federation-endorsement resolution in the loader and `capability-binding` | done | `capability-binding` contains the pure verifier core for `federation-service-endorsement.v1`, and daemon config now derives a runtime-only `FederationSovereignSubjectSnapshot` from the verified active `federation-root.v1` pack. Embedded Seed Directory receives a live authority snapshot source and uses it to verify endorsement attach/revocation before mutating official-status state; `GET /cap*` downgrades to community/unofficial when no active verified endorsement is present, and attach responses expose a typed `OfficialStatusDecision`. Daemon consumers perform per-use official-status re-verification against the reader's active root for seed sync cache admission, host `seed.directory.query`, Artifact Delivery capability lookup, Contact Catalog provider discovery, local own-node endorsement installation, and `capability-advertisement.v1` endorsement projection. Missing proof or missing active root degrades to scope-only; invalid proof rejects the claimed official entry and emits `official_status_rejected` or self-fetch refusal tracing. Consumer checks union fresh Seed Directory endorsement-revocation feeds with the daemon revocation snapshot. Startup applies root-pack endorsement revocations before accepting inline official Seed Directory bootstrap proofs, and runtime reload refuses any changed root activation fingerprint so root changes require restart. Future official-service consumers must reuse this same per-use verifier rather than treating local cache state as authority. |
| P076-017 | Define `federation-service-endorsement.v1` (single endorsement artifact, 1..M signatures) | done | `doc/schemas/federation-service-endorsement.v1.schema.json` defines the single endorsement artifact with `additionalProperties: false`, explicit `endorser_subject_ref`, `federation_id`, `node_id`, `capability_id`, validity window, optional policy/revocation refs, and `signatures[]`. Positive and negative fixtures are synced into `node/protocol/contracts`; `schema-gate` exposes dedicated ingress/export validators and rejects import-boundary use. The node verifier core uses the same domain separator and canonical JSON/JCS signing payload. §6. |
| P076-018 | New offline ceremony process for joint-issuance endorsements | done | Node-side ceremony tooling now has a sibling `federation-service-endorsement.v1` command set: `endorsement-digest`, `endorsement-sign`, participant mnemonic/key/data-dir signing variants, `endorsement-assemble`, and `endorsement-verify`. The endorsement payload uses its own `federation-service-endorsement.v1\0` domain separator, detached signatures are assembled deterministically, and `--strict` resolves the `endorser_subject_ref` signer group against the active `federation-root.v1` before writing a final artifact. Strict assembly/verify rejects unauthorized excess signatures rather than merely checking that the threshold was met. The smoke test covers threshold org endorsement signing with mnemonic, plaintext data-dir, plaintext key-record, encrypted data-dir key sources, and unknown-signer rejection. This is MVP multisig custody, not FROST/DKG. |
| P076-019 | Post-MVP remote co-signing protocol for endorsements | deferred | Transport-agnostic protocol letting sovereign signers add detached signatures over a shared endorsement digest without an in-person ceremony. Guardrails: every signer verifies the exact digest/payload before signing (no "trust and sign"); deterministic assembly; the channel carries detached signatures, not authority. Transport is undecided — messaging plus an attachment primitive is one candidate, not a commitment; any attachment primitive would need its own bounded spec first. |
| P076-020 | Ceremony option to author `attestation_roots[]`/`sovereign_subject_refs[]` from supplied keys | done | Node ceremony tooling now provides `root-draft-from-roster`, which writes an unsigned `federation-root.v1` draft from an explicit governance roster before manifest digesting or signing. It supports participant-root drafts and org-threshold drafts, requires `--confirm-roster`, rejects duplicate signer keys, and reuses the production `orbiplex-main` profile checks when requested. The roster is supplied as explicit data; it is never derived from detached signatures discovered on disk. |
| P076-027 | Optional TLS pin for `seed_directory_bootstrap[]` entries | done | Implemented 2026-07-03: `federation-root.v1` carries optional `seed_directory_bootstrap[].tls_certificate_sha256` with the same `sha256:<base64url-43>` shape as `bootstrap_seed_peers[].tls_certificate_sha256`. Node mirrors the schema and fixtures, projects the pin into `network.seed_directory[]` and `network.seed_directory_trust[]`, rejects pinned non-HTTPS entries at load/config validation, rejects duplicate manual Seed Directory endpoint entries whose pins differ within `network.seed_directory[]`, within `network.seed_directory_trust[]`, or across the bootstrap/trust surfaces, and verifies the peer leaf certificate DER SHA-256 on source-aware Seed Directory fetch, sync, candidate lookup, query, publish, and revoke paths. Directory responses remain signed artifacts and official status still requires verified `federation-service-endorsement.v1`; the pin is only transport privacy/integrity material. Current Node verification is response-time request-before-check and is acceptable only for public/advisory discovery calls; future authenticated or secret-bearing calls require handshake-time certificate verification before any request bytes are sent. Compat: older loaders reject packs carrying this optional field because the schema is `additionalProperties: false`, so root pack rollout must coordinate schema, loader, fixture updates, and a `pack_version` bump. MVP uses one active pin per endpoint; certificate rotation is a new signed pack plus daemon restart. |
| P076-021 | Make `federation-service-endorsement.v1` the sole proof of "official" status | done | Node now implements the bootstrap and runtime slices: `federation-root.v1` accepts optional inline `seed_directory_bootstrap[].endorsement`, the daemon loader verifies that `federation-service-endorsement.v1` against the active root with expected `node_id` and `seed-directory` capability before projecting `federation-endorsed`, and a bootstrap entry without inline endorsement is downgraded to community/advisory even if the pack asked for `federation-endorsed`. Invalid inline endorsements fail closed for the whole root pack. No separate `official` flag exists, and `endorsement_refs[]` remain non-authoritative metadata. Root-pack endorsement revocations are applied before bootstrap projection. Seed Directory attach/read consumes endorsements as the official-status proof and returns typed `official_status` decisions. Daemon consumers re-verify claimed official status before cache admission or presentation, and own-node endorsements fetched from Seed Directory are persisted only through the same scoped verifier. Runtime tests cover missing inline endorsement, endorsement refs alone, foreign node, wrong capability, unknown endorser, invalid signature, expired/revoked endorsements, missing-proof downgrade, malformed-claim rejection at cache boundaries, and local advertisement projection. The operator API can issue non-own participant-sovereign endorsements; org-governed issuance uses P076-018 ceremony tooling. Future official-service consumers inherit the same rule: no verified endorsement, no official status. |
| P076-022 | Operator UI for issuing official-service endorsements for non-own services | done | Daemon exposes `POST /v1/operator/federation-service-endorsements/issue` as the thin operator API for non-own official-service endorsement issuance. A sovereign participant operator can provide a target `node_id`, official `capability_id`, optional validity/policy/revocation refs, and idempotency key; retries with the same key reuse the already installed endorsement, while reuse for different coordinates fails closed; the node builds and signs `federation-service-endorsement.v1` through the host signer, schema-gates the artifact, installs it through the same scoped verifier/storage path used by config-install, and returns a percent-encoded Seed Directory attach hint for `PUT /cap/{node-id}/{capability-id}/endorsement`. If the active sovereign subject is org-governed, the API fails closed with `ceremony-required` and points to P076-018 rather than pretending one custodian can issue. |
| P076-023 | Endorsed-node periodic endorsement fetch and local cache | done | Seed Directory fetch/cache carries endorsement material through the existing capability discovery cache, and daemon consumers locally re-verify every claimed official endorsement before preserving it in cache-derived projections. The periodic seed-sync worker now builds its fetch set from hard-MVP capability ids plus currently local capability passports, fetches configured Seed Directories, applies official-status verification, and installs endorsements targeting the local `node_id` through the existing scoped `federation-service-endorsement` verifier/storage path. Installed, unexpired, non-revoked endorsements are re-verified against the active root before being projected into `capability-advertisement.v1` `capabilities_presented[].endorsements[]`. Missing proof downgrades to scope-only, revoked/invalid proof is rejected, refusal/installation traces are emitted, and a directory outage does not delete a still-valid local cached endorsement. |
| P076-024 | Keep federation-root activation restart-only | done | Resolved daemon config now carries the active root activation fingerprint (`federation_id`, `pack_version`, digest). Runtime reload validates candidate config but refuses to continue when that fingerprint differs from the currently running daemon, logging a specific first-activation/removal/change restart-required event and keeping the existing runtime. Operators may still validate candidate packs through config checks, but applying a different `federation-root.v1` requires restart against the selected `data-dir`. |
| P076-025 | Require explicit `seed_directory_bootstrap[].enabled` | done | `federation-root.v1` schema now requires `enabled` on every `seed_directory_bootstrap[]` entry, the root-loader struct has no default for that field, and negative fixtures/tests reject omitted `enabled`. Generic layered daemon config may still keep its own compatibility defaults outside the root-pack import boundary. |
| P076-026 | Freeze the production `orbiplex-main` ceremony shape | done | Implemented 2026-07-03 in the node ceremony tooling as an explicit `--production-orbiplex-main` profile for manifest, assemble, and verify commands. The profile requires `federation_id = orbiplex-main`, exactly one org-kind threshold attestation root, optional attestation-root `purposes[]` to include `federation-root` when present, a self-contained `federation-root` custody policy, at least a 2-of-3 unique signer-key threshold with duplicate signer refs rejected, top-level `policy_ref` using the `policy:dia-root-001@...` charter-version convention, manifest digest/threshold parity, strict deterministic assembly, threshold satisfaction before writing, and hard failure on unauthorized or invalid signatures. `federation-root.v1` has no dedicated rotation-overlap field yet, so the checker records that as `not-representable-in-federation-root.v1` rather than inventing an unofficial field. Concrete roster/keys remain governance-authored. |
| P076-040 | Derive keyless (NUMS) identifiers for federation-root orgs | todo | Ceremony tooling gains `org-id-derive`, implementing RFC 9380 `edwards25519_XMD:SHA-512_ELL2_RO_` with the DST and message encoding from §6 "Keyless identifiers for federation-root orgs", using only the Python standard library like the rest of the tool. It passes the RFC 9380 test vectors for that suite plus project vectors for the message encoding. The ceremony manifest records the ceremony ID. Under P105-005 compare the exact selector and ceremony ID against the signed pack and refuse either mismatch. `--production-orbiplex-main` recomputes the org identifier from manifest inputs and rejects a mismatch. `root-draft-from-roster`, `assemble --strict` and `verify` reject any custody rule that lists the key embedded in its own `org/id`, in every profile. `smoke-test.sh` and `test_production_profile.py` stop reusing one key as both org identifier and custodian; where a case such as 4-of-4 depends on that key, add a custodian key rather than lowering the threshold. The HOWTO and the `DIA-ROOT-001` activation use the derived identifier. |
| P076-041 | Reject stranger and self-listed org signers in the federation-root loader | done | Implemented 2026-11-28 in the daemon loader (`daemon/src/config.rs`). `validate_federation_root_signers` runs after every attestation root validates and rejects a cryptographically valid signature whose key is neither a participant root's own key nor authorized by the `federation-root` rule of an org root in the same pack, matching ceremony `--strict`; a key authorized only for `capability-issuance` or `capability-revocation` counts as a stranger on the root. `validate_federation_root_custody_policies` rejects any custody rule, for any purpose, that lists the key embedded in its own `org/id`, in bare-key or participant-id form. The raw-digest-pinned bundled-fixture bypass is unchanged; the fixture's only signer is its participant root. Unit tests cover a stranger beside a met org threshold, an unrelated signature beside a participant self-signature, a root signature by an issuance-only custodian, the embedded key in a `federation-root` rule, as a participant id, and in a revocation rule, plus an accepted pack mixing a participant self-signature with org custodians. Runtime endorsement and alliance-half verification already reject unauthorized signers through the shared `accepted_signer_keys` (`UnauthorizedSigner`), so they had no stranger gap. The upgrade note lives in the Federation Bootstrap and Trust HOWTO §4. Agora `org-custody-policy.v1` alignment is P076-042; ceremony tooling checks stay with P076-040. |
| P076-042 | Resolve Agora org authority from root custody rules | todo | Consume the signed root fixtures from P105-005, the coexistence fixture from P106-002, and the [P104-024](104-post-quantum-cryptographic-migration.md#agora-custody-decision) decision schema and vectors. Project the referenced org rule into one effective policy for `agora-service` and `agora.record.admit`. On both paths admit an in-scope `any-authorized` record with valid delegation and a P104-023 record with a tool-assembled v2 threshold decision. Refuse root-backed authority when the rule is absent, the topic is outside scope or the configured delegation TTL is exceeded. Accept a valid delegation exactly at the TTL limit in each mode. Match the ceremony's v2 SHA-512 target before and after all three relay stamps. Refuse a v1 SHA-256 target in a v2 decision, a substituted rule or target and the key embedded in the org's own `org/id` (P076-041). Exercise startup rejection of conflicting local custody, including a local grant absent from the root. Ship ceremony digest, sign, assemble and verify commands and verify archived v1 under its historical authority. Decide whether the local registry continues for orgs outside the active root under the embedded-key rule or is retired with a migration note. [§6](#agora-root-custody-decision) |
| P076-043 | Admit [federation-specific component configuration](#federation-component-extensions) in the revised root | todo | Supply the extension shape to P105-005 and reuse RP04 for component admission. Verify signed packs with and without `extensions` through the ceremony and loader. With the example component installed, read its exact value after activation. Without it, verify and preserve the same pack and digest. Refuse a foreign prefix, a malformed key, an unknown top-level field and a value changed after signing. Switching to another federation with the same slug must never return the previous pack's value. |
| P076-044 | Separate successor signing authority from the attestation roster before the D9 freeze | todo | Freeze the two Guardian fields and [detached time receipt](#root-signing-time-receipt) with P105-005. Reuse RP06–RP07 for succession. Run the [offline cutoff and quorum fixtures](105-swarm-genesis-founding-ceremony.md#root-signing-time-acceptance) through P105-004/006. Check an independent endorsement roster, a missing or ambiguous policy, rotation and both threshold floors. P107-001 checks that overlays cannot change this authority. |
| P076-045 | Freeze the [federation mandate for field definitions](#artifact-definition-mandate) for [P085-047](085-operator-sovereign-extensibility-and-experiment-packages.md#p085-047) | todo | Required by [P105-017](105-swarm-genesis-founding-ceremony.md#artifact-schema-mandate-acceptance). Bind own issuance and external endorsement to the verified federation, publisher, field, target family/version and definition digest. Reuse subject and threshold verification. A participant node and a service accept both with no local allowlist entry. Exercise colliding slugs, a service endorsement used for the wrong purpose, and withdrawal or expiry. Missing current evidence withholds federation-wide standing. |
| P076-046 | Group [directory endpoints](#distributed-bootstrap) in revised v1 | todo | Supply the bounded route shape to P105-005 before D9. Run RP08 including eight and nine routes. Update the loader, schema, mirrors and offline fixtures together. Check one source with several pinned aliases, signed order, singletons, rejected flat inputs and restart. Supply P054-14. No DHT dependency. |
| P076-047 | Review [distributed bootstrap](#distributed-bootstrap-methods) for a later version | deferred | Requires P076-046 and a positive P110-002. Version the contract and plan migration before activation. Bind network names, native IDs and initial contacts. Check both bounds of `network-id` offline, cold join, independent methods and local narrowing. Supply P110-003 and P110-004 separately. |
| P076-048 | Freeze [Nymosium policy references](#nymosium-policies) for P105-005 | done | [Design frozen, revision 1, 2026-12-16](076-federation-identity-and-network-selector/nymosium-policy-references.md#revision-1). The four references, authority chain, independent view check, evidence limits, handover and [NR01–NR11](076-federation-identity-and-network-selector/nymosium-policy-references.md#acceptance) use P112-001 r3, P113-001 r4 and P051-022 r3. P105-005 takes the reference contract. [P105-019](105-swarm-genesis-founding-ceremony.md#nymosium-measurements) measures complete offline bundles for P105-016 before D9. Schema Gate and runtime qualification follow the [delivery order](076-federation-identity-and-network-selector/nymosium-policy-references.md#handoff). Completion applies to r1. The [r2 comparison](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-tests) is in progress with P112-001 r4. Repeat NR01–NR11 separately, including full prior J1, staged grants, lost updates, incompatible pins with and without quorum, [both recovery paths](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery-tests), [empty epochs with and without an outage](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests), [late starts, same-key returns and later outages](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return-tests) and their NR09 budgets. In [F-01–F-04](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-boundary-tests) require the last r1 decisions and room for one correction before D1. Repeat [F008](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-choice-tests) with P105 and P113 for Guardian rounds, conflict and digest comparison before startup. Include F010 with one or two possible choices, canonical reconciliation and first contact with an incomplete comparison or a statement contradicting a closure. In F013 check one file per site per phase, a complete set before any office starts and the last statement racing closure. For F014–015 check site keys, duty coverage, costs, replacement at the disputed position and first contact offline with a silent front. Under F017 check each intermediate comparison, predecessor exclusion quorum and costs. Admit an exclusion only for history. In F016 reuse the first full set and compare late closures and rival sets before and after the file is established. Repeat [F009](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-confirmation-tests) with P015 and P112 for both registry arrangements, issuer comparison, confirmed append, permanent closure, pending stop, EC03 and first usable cuts. Include F011 matching copies before and after confirmation, final absence at epoch end and F012 registry loss with and without proven continuity. |
| P076-049 | Freeze the [service evidence contract](#service-evidence-cutover) | done | [Design frozen, revision 3, 2026-12-17](076-federation-identity-and-network-selector/service-evidence-baseline.md#revision-3). F-01–F-07 retain r2 attestor timing and define fixed electorates, witness authority, separate Guardian and organization approvals under P107 D32–D33, signed `decision-refs` and continuity across handoffs. P076-050 implements the verifier. P076-052 supplies [OA01–OA10](076-federation-identity-and-network-selector/organization-service-decisions.md#acceptance). P076-051 integrates the signed results with [SE01–SE10](076-federation-identity-and-network-selector/service-evidence-baseline.md#acceptance) for P105-016. |
| P076-050 | Implement [service evidence, candidate 2](076-federation-identity-and-network-selector/service-evidence-implementation.md) | todo | P076-049 r3, P105-005 common inputs, P024-014, P104-016/020 and P107-001 fields. Reuse P103-016 and P107-002 for rules. Use early digest and target examples from P103-001/017 and P107-003. Deliver both v2 schemas and mirrors, combined pack additions, strict readers and typed producers. Share S006 requirements, detached evidence checks, roster comparisons and withdrawal precedence. Publish the [SI01–SI10 manifest and two-reader results](076-federation-identity-and-network-selector/service-evidence-implementation.md#case-manifest) including SI04 and isolated SI07 before P076-052 and P107-014 integration. Preserve all common examples. |
| P076-051 | [Integrate official services, candidate 2](076-federation-identity-and-network-selector/service-evidence-integration.md) before P105-016 | todo | P076-049 r3, P076-050, P076-052, P025-013, P107-014, P105-004/006 and P054-14. Replace each [isolated SI input](076-federation-identity-and-network-selector/service-evidence-implementation.md#case-manifest) with its named owner's evidence. Require [SJ01–SJ10](076-federation-identity-and-network-selector/service-evidence-integration.md#acceptance) covering SE01–SE10 and OA01–OA10 with real decisions, independently verified status views, SI04 and SI08 in both readers, startup and recovery. Verify signed ranges across page boundaries, anchored admission, omission and void decisions, member ratification and cross-reader collection. Recheck all contributing sources and offers on off-feed changes at count time. Verify signed P014 and P104-022 inputs offline. Publish the [owner report](076-federation-identity-and-network-selector/service-evidence-integration.md#handoff) and measured detached limits. Supply the signed SE10 composition to P105-014 and P104-019. Supply the signed inputs and measured limits to the [P105-016 combined run](105-swarm-genesis-founding-ceremony/root-pack-integration.md#handoff) before D9. Live qualification remains with P104-013/022. |
| P076-052 | Verify [organization decisions](#org-service-decisions) on service acts | todo | P076-049 r3, P076-050, P103-019 and P107-014. Consume the [shared requirements](076-federation-identity-and-network-selector/service-evidence-implementation.md#requirements) for the exact org and action. Verify roster admission, Electum authority, timing, competitors and detached approvals. Check custody independently and replay every handoff. Deliver [OA01–OA10](076-federation-identity-and-network-selector/organization-service-decisions.md#acceptance) with signed dual-role fixtures, offline replay, limits and negative cases to P076-051 and P105-016. Supply the org inputs for SJ07 contests and SJ09 partials. Exclude deferred P103-020. |
| P076-053 | Bind [participant bootstrap withdrawals](076-limited-messaging-grants-decision.md#mandate-withdrawal) to the signed parent | todo | Use P015-018 r1 BM03/07/08 as design inputs. Specify the new signed family, service binding, trust checks and reader transition with P024 and S031. Prove exact parent and child targeting, cross-register isolation, no v2 fallback and idempotent retry after restore. Deliver verified support before real export at N and registration at G. Keep WA02 qualification separate. |

## Implementation Recommendations

Presentation continuation (outside the completed foundation rows above):

| ID | Item | Status | Acceptance |
|---|---|---|---|
| P076-BRAND-001 | Version root presentation metadata and expose the verified active projection | todo | Supply the presentation shape to P105-005 and exercise RP02. Extend existing inspection after common admission. Prove signed coverage, unsupported-field/version refusal, preservation of historical evidence, absent/partial translations, public versus restricted projection and restart-only activation. Exercise absent and valid logos, tampered bytes, noncanonical encoding, boundary sizes, malformed PNG, APNG and SVG labelled as PNG. A naming change changes no selector, membership or trust key. Supplies P102-006; UI completion is not a dependency of this owner task. |

Task-level guidance for the tracker entries above, aligned with
`node/DEV-GUIDELINES.md`. The goal is a smooth, layered implementation with no
entanglement surprises. Registration-surface details live in Proposal 025
(P025-002/003/004), and peer-presentation delivery over WSS/Artifact
Delivery/INAC lives in Proposal 025 §Implementation Recommendations
(P025-010); this section covers the node-side chain.

### P076-049–052 – service evidence {#service-implementation}

Follow the [owner sequence](076-federation-identity-and-network-selector/service-evidence-baseline.md#handoff).
Start with [SI01](076-federation-identity-and-network-selector/service-evidence-implementation.md#corpus) on a separate signed lineage.
Keep the common examples intact. Use S006 to derive requirements
before opening a ballot. Compare verified owner results with those
requirements under the same base. Pass signed handoffs, the last
accepted roster pins, independent withdrawals and explicit time.
Keep the [SI controls](076-federation-identity-and-network-selector/service-evidence-implementation.md#controls)
independent of the joint run.
Follow the [P076-052 handoff](076-federation-identity-and-network-selector/organization-service-decisions.md#handoff).
Reuse the P103 compiler and verifier for both electorates.
Compare historical admission and current use independently in both
readers. Invalidate cached official status when an appointment ends
even if the pack, grant and feed have not changed.
Reuse P076-016/021 for subject resolution and per-use status.
Keep P076-018 collection, P076-022 operator approval and P076-023
caching as adapters to the [same signing path](076-federation-identity-and-network-selector/service-evidence-implementation.md#signing).
Freeze the body before voting and the signed references before
collecting service signatures. Preserve the non-own service check
on the operator path. Replace copying ID strings into a denylist
with projection from verified, scoped withdrawal facts. Keep transport
metadata out of signed bytes. Check authoritative decision bundles
offline before showing a service as official.

For [P076-051](076-federation-identity-and-network-selector/service-evidence-integration.md#next-actions)
start with one direct directory in a successor and replay its withdrawal
from an older backup. Verify both status views before counting a reply.
Repeat with separate Guardian, member and org decisions. Exercise
[SJ07](076-federation-identity-and-network-selector/service-evidence-integration.md#split)
before and after the withdrawal commit. Exchange partials through
[SJ09](076-federation-identity-and-network-selector/service-evidence-integration.md#exchange).
Keep the three P105-005 examples intact. Pass the signed cases and owner
results to P105-016 without waiting for the combined gate.

### Layering map for the endorsement chain

This map describes the deployed v1 path. For the combined path use
the [P076-050 family boundaries](076-federation-identity-and-network-selector/service-evidence-implementation.md#families).

```
protocol/contracts        schema + fixtures (federation-service-endorsement.v1)
  → schema-gate           ingress/export boundary validation (shape only)
  → capability-binding    pure verifier: no IO, no clock ownership, no config
  → daemon                host adapters: authority snapshot from the loaded
                          federation root, decision surface, facts, cache
  → seed-directory        registration / attach / read projection (P025 §2–§3)
  → node-ui / operator    thin surface over host APIs; never touches keys
```

Keep the verifier **pure**: `capability-binding::federation_endorsement` takes
an explicit `now_rfc3339`, an explicit authority snapshot, and an explicit
revocation set. It must never read config, storage, or the system clock —
callers own time and state. This is what makes threshold semantics testable
without a daemon.

### P076-015 — grounding the definition (done; invariant to preserve)

- The definition landed in the schema descriptions and `x-dia-basis`. If ever
  revisiting those descriptions, keep the pointers: the §6 note in
  `capability-passport.v1.schema.json` and the §6 pointer next to
  `seed_directory_bootstrap`/`endorsement_refs` in
  `federation-root.v1.schema.json`.
- **Do not** add new envelope fields to `capability-passport.v1`. It stays a
  scope artifact; the federation binding is a verifier rule, not schema shape.

### P076-016 — runtime verification in the daemon

- *Landed:* the authority snapshot is derived **once per loaded pack**
  (`daemon` config carries a runtime-only `federation_service_authority_snapshot`
  built from the verified pack, alongside the `sovereign_subject_refs`
  projection), and the embedded Seed Directory receives it for attach/revocation
  verification. Custody truth has one source, two consumers
  (`validate_org_federation_root` and the snapshot mapping) — keep it that way.
- *Landed:* daemon consumers re-check claimed official status against the
  reader's active root before accepting cache-derived projections in seed sync,
  `seed.directory.query`, Artifact Delivery capability lookup, and Contact
  Catalog provider discovery. Missing proof/root degrades to scope-only;
  invalid proof is rejected.
- *Landed:* startup/bootstrap revocation application for inline official proofs:
  root-pack `federation_service_endorsement_revocations[]` are applied before a
  `seed_directory_bootstrap[].endorsement` can confer official bootstrap status.
- *Remaining:* rotation-triggered re-checks and non-Seed-Directory official
  consumers.
- Surface the outcome as a **typed decision**, not a bool or string:

  ```rust
  enum OfficialStatusDecision {
      FederationEndorsed { endorsement_id: String, endorser_subject_ref: String },
      ScopeOnly { reason: OfficialStatusRefusal },  // community pointer
  }
  ```

  Downgrade is data, not an error branch — consumers route on it.
- Re-verify **on every use**. If profiling ever justifies a cache, key it by
  `(endorsement_id, pack_digest)` so a pack update invalidates implicitly.
- **Do not**: cache across `pack_version`; treat custodian keys as subjects;
  expose the verifier to module callers directly (host-owned surface, same
  posture as the Agent lifecycle capabilities); let a failed endorsement check
  abort an otherwise valid scope connection unless local policy demands it.

### P076-017 — the artifact contract (verifier core landed)

- Fixture wiring is covered: the positive and `invalid/missing-endorser`
  fixtures are exercised by `schema-gate/tests/networking_contracts.rs`.
  Remaining: add an `invalid/` fixture per rejection class the runtime
  distinguishes (tampered payload, duplicate signer, sub-threshold).
- Signing input stays `federation-service-endorsement.v1\x00 ||
  canonical_json(JcsV1, payload_without_signatures)` — config-registry family,
  like `federation-root.v1`. **Do not** switch to the CBOR wire-envelope
  family or reuse the root domain separator.
- **Do not** put endpoints, addresses, or TLS material into the endorsement —
  reachability stays in advertisements (§6 stratification).
- The verifier uses a 30s clock-skew tolerance for `issued_at`
  (`ISSUED_AT_CLOCK_SKEW_TOLERANCE`, mirroring the P014 handshake window);
  `expires_at` stays exact. Keep that asymmetry — skew absorbs issuance races,
  never extends validity.

### P076-018 — offline ceremony for endorsements

- Landed as a sibling command set in `tools/federation-root-ceremony`, reusing
  the digest → collect detached signatures → assemble → verify *pattern* with
  the endorsement's own domain separator. Signing supports the same custodian
  key sources as root-pack signing, including encrypted node participant keys
  through the prebuilt unlock helper. Strict assemble/verify resolves
  `endorser_subject_ref` against a provided root pack before accepting the final
  artifact and rejects unauthorized excess signatures instead of accepting them
  as harmless threshold surplus.
- **Do not**: reuse the `federation-root-ceremony-manifest.v1` schema string;
  sign before `endorser_subject_ref` and all payload fields are final (any
  later mutation invalidates signatures — TOCTOU discipline as in the whisper
  preflight); auto-derive the endorser subject from whichever key signs; derive
  or promote an operator identity from a custodian key.

### P076-020 — authoring roots from supplied keys (operator-owned)

- Implemented as `root-draft-from-roster`: the operator supplies participant
  roots or an org-threshold signer roster as data, passes `--confirm-roster`,
  and receives an unsigned `federation-root.v1` draft with `signatures: []`.
  The draft is the signing input and must be finalized through manifest,
  detached signatures, and strict assembly.
- The production profile path reuses the same `--production-orbiplex-main`
  shape checks as manifest/assemble/verify. Duplicate signer keys are rejected
  before a draft is accepted.
- **Do not** derive the roster from signature files discovered on disk — that
  reintroduces signature-derived authority.

### P076-021 — cutover to endorsement-only official status

- Land read/verify paths (P076-016/017, P025 read surface) before flipping any
  consumer to *require* endorsements; existing scope-only registrations remain
  valid community entries — the cutover changes what "official" means, not
  what is stored.
- Gate the flip behind a config default so a deployment can stage it; the
  negative test "lone single-issuer passport ≠ official" is the cutover's
  definition of done.
- **Bootstrap endorsement delivery:**
  `seed_directory_bootstrap[]` carries `endorsement_refs[]` — *references*, not
  artifacts — and a reference cannot be resolved before the directory it points
  at is trusted (circularity). The MVP shape is an optional inline
  `endorsement` field next to `passport` in the bootstrap entry. Official
  bootstrap status is derived only from that verified artifact; entries without
  it remain advisory community pointers, and no separate `official` flag is
  introduced. Invalid inline artifacts fail closed for the whole root pack rather
  than being downgraded per-entry. Node implements this schema/runtime slice plus
  consumer-side per-use re-verification for current Seed Directory consumers;
  startup/bootstrap revocation application for inline official proofs. Remaining
  P076-021 work is broader official-service consumers.

### P076-022 — operator API for endorsing non-own services

- Landed as a thin host API. A UI may wrap it, but the authority boundary is the
  daemon endpoint and host signer, not browser-held key material. The request DTO
  is intentionally small:

  ```
  { "node_id": "node:did:key:z...",         // target service node
    "capability_id": "seed-directory",      // from a closed menu of official
                                            // profiles, never free text
    "expires_at": "...",                    // bounded default, e.g. 90 days
    "policy_ref": "..." (optional) }
  ```

- Participant subject: signs through the signer service; the endpoint also
  immediately installs the resulting artifact through the scoped P025 verifier.
  Org subject: returns `ceremony-required` and hands off to P076-018 instead of
  signing inline — one custodian cannot issue an org-governed endorsement.
- The response includes a Seed Directory attach hint for
  `PUT /cap/{node-id}/{capability-id}/endorsement`; operators or future UI code
  still need to respect the retryable `scope-entry-missing` backoff
  (`5s → 30s → 120s → 360s`) when attaching to a remote directory. Terminal
  `403` is surfaced to the operator, never retried.
- Operator-visible facts are currently the local installation record plus the
  returned issue/install response. Richer `endorsement/drafted`, `signed`,
  `submitted`, `attach-retried`, and `attach-gave-up` UI events can be added
  around remote attach automation without changing the endorsement artifact.

### P076-023 — endorsed-node fetch and cache

- *Landed:* the discovery cache carries `official` + `endorsement` end to end
  (`SeedDirectoryCapabilityEntry`), and daemon consumers re-verify the stored
  artifact before preserving it as official or projecting it into
  `capabilities_presented[].endorsements[]`.
- *Landed:* the bounded periodic seed-sync worker queries configured Seed
  Directories for capability ids needed by hard-MVP consumers plus local
  capability passports. Verified endorsements targeting the node's **own**
  `node_id` are installed into the existing local endorsement store with
  source detail and trace events; rejected proofs are not cached.
- Verify **before** storing, against the node's active root. Suggested cache
  row remains implemented through the existing installation envelope rather
  than a second table:

  ```
  installation record -> endorsement artifact, installed_at, source, source/detail
  ```

  The presentation path re-verifies installed artifacts against the current
  active root and revocation set, so a root update after restart cannot keep an
  obsolete endorsement alive by cache state alone.
- Presenting from cache is fine — consumers re-verify against *their* root
  anyway (P025 §4 step 6), so the cache is availability, not authority. The
  wire slot already exists: present the cached artifact through
  `capability-advertisement.v1` `capabilities_presented[].endorsements[]`
  (§6, "source-agnostic"). **Do not** smuggle it through
  `capability-passport-present.v1`'s `additionalProperties: true` — that slot
  is a single-passport contract; widening it silently is exactly the
  silent-laxity anti-pattern.
- **Do not**: extend usable lifetime beyond `expires_at`; tighten the poll
  interval on failure (back off instead); cache anything that failed
  verification; treat a directory outage as loss of official status (the
  cached, unexpired endorsement keeps serving).

### P076-024 — restart-only federation-root activation

- Landed at the config-reload boundary: any reload path that would change the
  effective `federation-root.v1` (different digest for the same
  `federation_id`, a new `pack_version`, first activation, or removal) refuses
  with a specific restart-required event:
  `daemon_reload_federation_root_first_activation_restart_required`,
  `daemon_reload_federation_root_removal_restart_required`, or
  `daemon_reload_federation_root_changed_restart_required`. A validate-only
  operator command ("would this pack load?") is fine and useful; *applying* it
  live is not.
- **Do not** special-case "small" pack changes (e.g. only
  `seed_directory_bootstrap[]` edits) as hot-reloadable — the pack is one
  signed unit; partial application splits value from time.

### P076-025 — explicit `seed_directory_bootstrap[].enabled`

- Two coordinated changes: add `enabled` to the entry's `required` list in
  `federation-root.v1.schema.json` (today it is optional), and make the loader
  reject omitted values instead of defaulting. This is a **breaking pack
  change**: bump `pack_version` guidance and update the bundled fixture plus
  every example in the same change.
- **Do not** paper over it with `#[serde(default)]` on the Rust side — a
  silent default is exactly the hidden admission the resolution forbids.

### P076-026 — freeze the `orbiplex-main` ceremony shape

- Implemented as an explicit `--production-orbiplex-main` ceremony profile for
  manifest, assemble, and verify commands. Production assembly requires
  `--strict`, checks the root custody threshold before writing, and rejects
  unauthorized or invalid detached signatures even when the threshold would
  otherwise be satisfied.
- The checker enforces the production shape: `federation_id = orbiplex-main`,
  exactly one org-kind threshold root, a self-contained `federation-root`
  custody policy, at least a 2-of-3 unique signer-key threshold, top-level
  `policy_ref` using the `policy:dia-root-001@...` charter-version convention,
  and manifest digest/threshold parity.
  Duplicate signer refs across `authorized/key_publics[]` and
  `authorized/participant_ids[]` are rejected fail-closed instead of merely
  deduplicated.
- `federation-root.v1` has no dedicated rotation-overlap field yet. The checker
  records this as `not-representable-in-federation-root.v1`; if the schema gets
  an explicit rotation-overlap field later, the production profile must enforce
  it.
- Keep roster/keys out of the checks — they are governance-authored inputs, not
  tool-verifiable constants.

### P076-027 — Seed Directory bootstrap TLS pin

- Treat `seed_directory_bootstrap[].tls_certificate_sha256` as transport
  integrity/privacy material only. It never makes a Seed Directory official;
  official status still comes from a verified
  `federation-service-endorsement.v1`.
- The pin format is `sha256:<base64url-43>` over the raw leaf certificate DER,
  matching the narrower Seed Directory projection of Solution 024's
  `sha256-leaf-der` evidence model.
- Reject pinned non-HTTPS endpoints and reject conflicting duplicate pins for
  the same endpoint within a surface or across `seed_directory_bootstrap[]` and
  `seed_directory_trust[]`.
- Node MVP verifies the pin from response TLS metadata after the HTTP request
  has already reached the peer. That is acceptable only for the current
  public/advisory Seed Directory discovery calls. Do not reuse this
  request-before-check pattern for future authenticated or secret-bearing
  calls; those require handshake-time certificate verification, for example a
  custom rustls `ServerCertVerifier`, before any request bytes are sent.
- Because `federation-root.v1` rejects unknown fields, adding this optional
  field to a deployed federation root is still a breaking pack-shape migration:
  bump `pack_version`, update loaders, update fixtures, then restart nodes
  against the new signed pack.
- MVP supports a single active pin per endpoint. Certificate rotation is a new
  signed root pack plus restart; do not implement ad-hoc multi-pin overlap in
  individual consumers.

### P076-046 — one directory with ordered HTTPS routes

Reuse the P076-025 loader and P076-027 pin checks. Use RP08, with one attempt per
eligible route and at most eight in the same directory query. Project a
single trust entry and retain the expected node even when the optional
passport is absent. Require verified scope and P076-049 evidence for
official use. Replace the development shape together with the ceremony
tools and fixtures.
Do not add a dual reader or rewrite signed bytes.

Verify packs with no directories, one URL and two URLs for one node.
Refuse empty or oversized endpoint lists, duplicate nodes or URLs,
per-route weights, flat entries and discovery fields. Reordering URLs
or changing a pin or weight must invalidate the original signatures.
After restart check the single trust projection and DNS-first order.
Verify fallback on transport or service identity failure and zero I/O
for disabled or suspended sources. Exercise P054-14 independently of DHT.

### P076-047 — optional discovery methods and networks

Reuse the selection plan for offline Guardian review and the daemon.
Bound networks, contacts and total attempts. Without an adapter, accept
`network-id` values `1` and `4294967295`. Refuse `-1`, `0`, `4294967296`,
a fraction and a quoted number. Test absent and empty lists separately,
duplicate methods, ID conflicts, unknown labels, invalid contacts,
a changed contact under old signatures and a local attempt to remap
the signed ID. Reject malformed inputs before any I/O.
Show a cold join using only signed contacts with DNS disabled, then
exclude an overlay locally and show no implicit substitute. Test
restart with a verified successor replacing one alias. Reuse the
[P110 fallback cases](110-dns-independent-federation-bootstrap.md#directory-failover)
and [P025-012](025-seed-directory-as-capability-catalog.md#service-route-hints)
for an authorized Agora read. Qualify WSS separately.

### P076-048 — Nymosium policy references

Reuse the P105 raw reader, schema mirror, canonical bytes and
P076-024 restart boundary. Supply authenticated offline inputs to
[one evaluation](076-federation-identity-and-network-selector/nymosium-policy-references.md#validation)
shared by CLI, G4, loader and consumers. Delegate target validation
to the owning components. Exercise the same refusal and surviving
authority on restore. Preserve the active predecessor on candidate
refusal. After acceptance, missing evidence cannot lower the accepted
version or restore old powers. Exercise NR11 on both sides of that
commit. Use the [handoff](076-federation-identity-and-network-selector/nymosium-policy-references.md#handoff)
for P105-006, P112-003, P113-003, P105-019 and P113-004. Do not
treat successful shape tests as authority to enable the profile.

### Post-Alpha review of persona policies

Draft 1 of [P112-017](112-nymosium/persona-privacy-baseline.md#h-profile)
profile H builds on frozen `r2`, the exact-use control. Under
[P112-018](112-nymosium.md#tracker) review four mutually exclusive
[configurations](112-nymosium/persona-privacy-hidden-use.md#profiles)
named `r2`, `r2+hold`, `H` and `H+hold`. Each requires its own expansion,
independently trusted digest, mandate and consent. Compare all
27 × 26 cells, their meanings, purposes, clocks, exceptions, routes,
decision rules, PV1–PV4 and actual control at Genesis, installation,
enrollment, restore, issue, redemption and use. The codes within each
pair agree. Only the two `+hold` variants allow a counter to hold a
locally ready unit with an uncertain joint outcome from Q until its
original U.

In [NP09](112-nymosium/persona-privacy-hidden-use.md#vectors) swap
each pin and mandate for those of every other configuration, one at
a time. Test consent substitution independently on the holder's node.
Also try matching references to the wrong profile. Refuse before
disclosure. In both H configurations require the
[reviewed views](112-nymosium/persona-privacy-hidden-use.md#views).
At eligibility `use-context` changes from L to –. Check permission
within `permit` T at qualification only. X2 still covers the active
effect under D. Reject a per-target usage index or later callback.
Use common current status rounds for later checks. Compare used and
unused authorizations for signals at eligibility.
In a separate run give the counter and final verifier a common
administrator after enrollment. Even with unchanged signed documents,
suspend dependent new uses.
Preserve the basis for historical review and protected appeals.

Keep P076-048 r1 and the Alpha matrix unchanged. Reject all four
under NR04 and N01D even with matching pins. A favorable
[feasibility verdict](112-nymosium/persona-proof-feasibility.md#verdicts)
grants no authority. No roster of personas or mappings belongs in
the pack.

### P076-019 (deferred) — remote co-signing

Keep transport-agnostic. Whatever carries detached signatures, each signer
verifies the exact digest before signing, assembly stays deterministic, and
the channel carries signatures — never authority.

## Next Actions

1. Complete the activation package under the adopted `orbiplex-main` root
   charter (`doc/normative/50-constitutional-ops/en/ORBIPLEX-MAIN-ROOT-CHARTER.en.md`,
   `DIA-ROOT-001`, 0.1.0): name Guardians, generate keys, fill the roster,
   confirm the ≥2-of-3 threshold, and record the appeal process before treating
   the default federation as production-trustworthy.
2. Replace the bundled hard-MVP fixture with a real `orbiplex-main` signed pack
   once the activation ceremony is complete, then set production packaging to
   disable `federation.allow_bundled_fixture_root`.
3. Continue the remaining P076 post-MVP protocol track: **P076-019**
   (remote co-signing) as deferred post-MVP work. Alliance runtime enforcement
   now belongs to Proposal 079.

## Limited Messaging custody extension (2026-10-23)

P076-033 in the [limited-grant decision](076-limited-messaging-grants-decision.md)
extends the signed policy with two independent purposes: threshold
`capability-issuance` and any-authorized `capability-revocation`. The original
root-signature purpose and production root quorum remain unchanged; neither new
purpose can activate a pack. The daemon verifies all policy shapes and projects
only explicit grant purposes into issuance authority. Custodian participant refs
remain signing identities, not additional sovereign subjects. The local Node
implementation and focused organization custody gate are now locally qualified
(1423 conformance plus 123 capsule executions, 34 strict sovereign phases and
42 browser cases); see `node:docs/evidence/limited-messaging/2026-10-23-org-custody/README.md`.
P076-034, its extra A2 cohort diagnosis, and release readiness remain separate.

## Participant transport authority (DOK-11 r1)

Apply the [limited-grant exception](076-limited-messaging-grants-decision.md#participant-bootstrap)
under P015-018 r1. Retain the active root, issuer custody purposes and
separate revocation checks. Neither hosting P nor issuing for P
adds a sovereign subject. No P076-048 policy reference is required
for the ordinary A exchange. Require
[P076-053](076-limited-messaging-grants-decision.md#mandate-withdrawal)
for withdrawal before enabling this route. Keep the existing
operator profile and its readers intact.

## Bounded offline Messaging proof follow-up

[P076-036](076-limited-messaging-grants-decision.md#p076-036-bounded-status-presentation-and-offline-acceptance)
plans a bounded attachment of the existing signed issuance status to the Messaging
V2 passport presentation. Reuse the current grant verifier and durable observation
owner; require zero status fetches in the offline acceptance gate. The receiver
still needs an independently admitted current root and fresh status. No new
trust anchor, longer lease or general offline-delivery guarantee is introduced.
Its task and acceptance are owned by the limited-grant decision, independently
of P076-034; this is planned work, not an extension of existing qualification.


## Local limited-Messaging final gate (2026-10-24)

Clean Node `f38b821c6259b8c4a321025f650aced21e1dd963` / Orbidocs `afe06116c6172e19398a50977577baf72975c7cd`, one unchanged six-binary set,
`1559 conformance plus 188 original capsule executions`, strict sovereign Story-010 and all ten runtime scenarios.
Exact signed public proofs qualify identically before/after archive extraction.
`full_candidate_qualified=true`, `release_ready=false`; synthetic federation, no model/VM.
See [the limited-Messaging decision](076-limited-messaging-grants-decision.md#p076-034-local-final-qualification-2026-10-24)
and `node:docs/evidence/limited-messaging/2026-10-24-final-candidate/README.md`. The fresh mixed/provider gate includes explicit participant
and organization issuance custody, with ordinary beneficiaries, delegates and
custodians remaining outside the sovereign roster. The dated 2026-10-23 custody
checkpoint retains its original scope. Production root activation and wider
P076/release completion are separate; P076-036 remains planned.

### P076-036 bounded portable-status checkpoint — 2026-10-24

[P076-036](076-limited-messaging-grants-decision.md#p076-036-measured-closeout-2026-10-24)
is locally qualified from clean Node `9b0a613e` / Orbidocs `8523cf2b`: 264
conformance/regression plus 12 host capsule tests, an actual authenticated
cold-cache handoff with zero status acquisitions, and identical loose/extracted
verification. Root trust remains local and independently admitted; attachment
adds no issuance, membership or assurance. No product network-disabled mode,
full-candidate rerun or release qualification is introduced. The pre-existing
global retention header-pin blocker and exact-data storage control are disclosed.
P076-037 remains future work under its four policy/runtime prerequisites.
