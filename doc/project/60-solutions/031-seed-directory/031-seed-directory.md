# Seed Directory

`Seed Directory` is the discovery facade for Orbiplex node reachability,
capability availability, revocation feeds, and subject-to-node routing
projections.

Status: `mvp-ready`

Date: `2026-05-19`

Updated: `2026-10-16` for the in-progress P076 issuance-status surface.

## Executive Summary

Seed Directory answers discovery questions without becoming the source of
cryptographic truth:

```text
signed domain artifacts
  -> Seed Directory admission policy
  -> local temporal accepted-fact store
  -> discovery projections
  -> client-side independent verification
```

It indexes signed `node-advertisement.v1`, passport-backed capability
registrations, official-service endorsements, capability revocations,
node-address attestations, and the public/operator subject projections needed
by routing, Artifact Delivery, Contact Catalog, and capability consumers.

The component is deliberately a semantic facade. Agora can relay accepted Seed
Directory facts, and daemon consumers can query multiple trusted directories,
but Seed Directory remains the layer that understands node advertisements,
capability passports, revocations, endpoint joins, subject projections, and
local directory trust policy.

## Scope

This solution combines:

- Proposal 025, which defines Seed Directory as the capability catalog and
  revocation surface;
- Proposal 054, which defines user-maintained/federated directories, trusted
  Agora replay, multi-directory policy, and query attestations.

Seed Directory owns:

- node advertisement admission and lookup;
- passport-backed capability registration and lookup;
- official-service endorsement attach/projection and endorsement revocation
  feeds;
- capability passport revocation admission and feed projection;
- optional `node-address-attestation.v1` evidence;
- Seed Directory bootstrap as capability `seed-directory`;
- public/operator participant and routing-subject projections;
- trusted directory configuration, query policy, and replay diagnostics;
- optional signed query attestations for critical reads.

It does not own:

- capability semantics beyond indexing and verification of presented evidence;
- final consumer authorization after a peer connects;
- contact catalog domain policy or people-directory mappings;
- Agora storage semantics;
- TLS trust lifecycle beyond producing endpoint evidence consumed by TLS Trust
  Policy and peer supervision;
- reputation algorithms for directory operators.

### Limited Messaging issuance status (P076)

The P076 extension registers an offline-signed
`capability-issuance-delegation.v1` and serves
`issuance-revocation-status.v1` from the exact online key selected by that grant.
This status role cannot issue grants, passports or sovereign revocations. It
provides a grant-digest-bound negative observation with a monotonic revision,
`as_of`, a lease no longer than 300 seconds, parent status and child withdrawals.
Unknown grants return 404 rather than an empty revocation set.

Registration, verified `capability-passport-revocation.v2` withdrawal and status
signing share serialized SQLite transactions, including across store connections.
Registration cannot reset a known withdrawal or replace the signed grant bytes.
Capacity is bounded at 4096 grants per service, 64 per beneficiary node and 4096
child withdrawal ids per grant; history expires after the parent expiry plus the
maximum status lease. Consumers independently verify active-root authority,
signatures, time, scope, revision high-water marks and known withdrawals.

**DOK-11 candidate.** [P076-053](../../40-proposals/076-limited-messaging-grants-decision.md#mandate-withdrawal)
would require a separate withdrawal profile for participant
bootstrap grants. Check the signed parent digest before mutation.
Refuse ambiguous targets, alternate writers and legacy withdrawals
under that binding. Preserve v2 on its original route. Replay BM03
and BM07 with colliding IDs at two services and after restore.
Race registrations 64 and 65 for N in BM08. Local reserves cannot
increase service capacity. After history expiry an unknown grant
still yields no evidence of withdrawal. N owns retry closure.
In BM07 and BM08 ending retries for one expired child cannot
free its parent registration or shorten the service retention.

The participant/local-send implementation passed the clean-source P076-029/030 gate on 2026-10-16; see `node:docs/evidence/limited-messaging/2026-10-16-participant-local-send/README.md`.
Full delegated receive/INAC and organization custody remain separate P076
qualification gates; the solution's prior MVP status does not qualify them.

## Must Implement

### Node Advertisement Catalog

Based on:

- `doc/project/40-proposals/014-node-transport-and-discovery-mvp.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`

Related schemas:

- `node-advertisement.v1`

Responsibilities:

- accept and store signed node advertisements;
- reject stale or malformed updates;
- expose current `node-id -> endpoints` projections;
- keep advertisements as reachability candidates, not identity truth.

Status:

- `done` — Node runtime has an embedded Seed Directory store and HTTP surface,
  startup/bootstrap integration, endpoint lookup consumers, and temporal
  accepted-fact storage.

### Passport-Backed Capability Catalog

Based on:

- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/60-solutions/007-capability-advertisement/007-capability-advertisement.md`

Related schemas:

- `capability-advertisement.v1`
- `capability-passport.v1`
- `seed-capability-registration.v1`

Responsibilities:

- accept one capability registration per `(node_id, capability_id)` pair;
- order replacements with positive request-level `sequence/no`, expose the
  accepted sequence in read projections, reject stale conflicts with
  `current/sequence-no` and `submitted/sequence-no`, and keep identical
  `(passport_id, sequence/no)` republishes idempotent;
- omit expired capability registrations from runtime lookup projections;
- enforce a bounded active-registration limit per node, with `64` as the
  daemon hard-MVP default;
- require valid passport evidence for passport-backed capabilities;
- join capability registrations with current node endpoints;
- expose capability lookup for `capability-first` and `capability-many`
  consumers;
- keep consumers responsible for independent passport and peer identity
  verification.

Status:

- `done` — Node implements capability registration, monotonic replacement,
  stale-sequence diagnostics, daemon-side sequence counters with retry
  advancement, active-read filtering, bounded active entries, capability
  lookup, bootstrap capability passport verification, capability sync, and
  capability resolver consumers for daemon, middleware, and Artifact Delivery
  paths.

### Official-Service Endorsements

Based on:

- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`

Related schemas:

- `federation-service-endorsement.v1`
- `federation-service-endorsement-revocation.v1`
- `capability-proof-presentation-batch.v1`

Responsibilities:

- accept scoped endorsement attach for an existing capability registration;
- on the current v1 path, project `official` status only from verified
  active `federation-service-endorsement.v1` artifacts;
- expose endorsement revocations through the shared revocation feed shape;
- support metadata-only proof presentation facts for peer-delivered
  endorsement/passport refresh;
- record the ingress-enforced install `source`; caller-supplied provenance is
  optional `source/detail`, never a replacement for the audited acquisition
  surface;
- require explicit bounded `max/bytes` on outbound
  `capability-proof-presentation-batch.v1` allows, capped by daemon validation
  at 256 KiB;
- keep final official-status verification at the consumer boundary.

Status:

- `done` — Seed Directory attach/read consumes `federation-service-endorsement.v1`
  as the sole official-status proof, daemon consumers re-verify official status
  before use, endorsement revocations flow through the shared revocation feed,
  participant-sovereign operators can issue non-own endorsements through the
  daemon API, and Artifact Delivery can admit mixed proof refresh batches via
  `capability-proof-presentation-batch.v1`.

**Planned consumer, P058-024.** The [Contact Catalog writer](../025-contact-catalog/025-contact-catalog.md#alias-allocation-authority)
uses this registration and endorsement path to publish its endpoint and service
evidence. Seed Directory carries no alias, owner mapping or reservation
request on this path. Agreement among queried directories concerns discovery
only. The Contact Catalog client checks the allocation receipt.

### Revocation Feed

Based on:

- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/40-proposals/032-key-delegation-passports.md`
- `doc/project/60-solutions/014-key-delegation-passports/014-key-delegation-passports.md`

Related schemas:

- `capability-passport-revocation.v1`
- `federation-service-endorsement-revocation.v1`

Responsibilities:

- accept issuer- and subject-signed revocation artifacts;
- expose bounded revocation feeds for consumers;
- make revocation monotonic during multi-directory reconciliation;
- feed dispatch gates and capability lookup suppression.

Status:

- `done` — Seed Directory accepts revocation artifacts, exposes revocation
  feeds, integrates with daemon revocation sources, and suppresses revoked
  capability observations across multi-directory query policy.

### Seed Directory Bootstrap Capability

**Planned root input.** Under P076-046 and P054-14 consume one verified
node and weight for 1–8 ordered HTTPS routes. Use the
[RP08 cases](../../40-proposals/105-swarm-genesis-founding-ceremony/root-pack-baseline.md#routes)
to check bounded failover and restart, including the embedded source.
Keep static endpoint-only configuration separate. It cannot supply
another vote for a grouped source. The direct-route fixtures grant
no official status. Recheck the
[P076-049 evidence](../../40-proposals/076-federation-identity-and-network-selector.md#service-evidence-cutover)
for the same node and scope across aliases in the combined profile.

**Planned, [P025-013](../../40-proposals/025-seed-directory-as-capability-catalog.md#service-feed).**
Register the verified S007 advertisement and S006 scope on the same
entry. Validate any official claim separately. Keep full signed
withdrawals in the shared feed and retain verified facts across
cursor retries and restore. Pass the same evidence to S041.
Follow the [P076-050 withdrawal rules](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-implementation.md#cache).
Check an endorsement withdrawal from the carried target body even
before registration. A scope withdrawal needs the original signed
passport. Key the withdrawal by its verified issuer, ID and digest
within this lineage and family. Test the two arrival orders, the
same ID under another issuer and a warm-cache replacement with one
missing signer (SI05–SI06).
A stale view blocks official use. Recompute after a mandate change,
suspension or lift. In [SI04](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-baseline.md#attestor-time-cases)
keep the feed fresh and the pack unchanged. At appointment expiry
require zero official weight under that grant across both aliases
and the embedded source. In the separate withdrawal case retain
the verified withdrawal on replay. Run SE05–SE08 with the same
sources. For signed queries check the P104-022 proof against the
directory descriptor in the admitted passport. A valid service claim
cannot replace a missing response signature.

For [P076-051 SJ05–SJ08](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#identity)
separate the source node in this lineage from the offer it reports.
Group v3 offers by Genesis, issuer, passport ID and signed digest
after checking ID conflicts. Never merge by bare passport ID.
Recheck every contributing source and offer before committing
the count, including replies waiting on another directory. Fence
against off-feed evidence changes as well as both checkpoints.
Exercise the SJ05 and SJ06 races in both readers.

For [P076-052 OA06](../../40-proposals/076-federation-identity-and-network-selector/organization-service-decisions.md#acceptance)
carry competing org votes and contest evidence in the versioned feed.
Use the [P076-050 evidence index](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-implementation.md#evidence-index).
Preserve exact bytes and provenance for each receipt variant. Supply
competitors by role, target and base even when their specifications
are absent from the grant. In SJ07 retain the verified earlier
rejection across restart and refuse official weight even with a fresh
withdrawal view. In SJ08 restore a verified withdrawal independently
of later disputes. A contested first submission alone supplies none.
Keep Guardian decisions in the independent P107 view.
Supply receipts proving omissions and evidence of resolution or voiding in
[SJ07](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#contests).
Supply [signed withdrawal ranges](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#status-proof)
for the offline trial. Check the prefix and head independently
of offer validity.

Persist authenticated withdrawal checkpoints and the signed facts
they cover. Apply a direct withdrawal independently. Stage a gated
withdrawal until its [required ranges](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#evaluation)
are complete. Preserve outstanding sources across restart, including
a delayed second header. Commit the withdrawal with its [admission record](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#admission-proof)
under the checked S041 head and P107 revision. Replay from the
anchored owner journal, never from a cursor. Record a newer
authenticated head before reading pages. Keep unresolved gaps and
conflicts across restart. A failed page cannot advance coverage.
Supply S041 with retained evidence,
including the compaction floor, during
[recovery](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#recovery).
The P107 intervention view has its own freshness check. Neither
view can establish the currency of the other.

In [RC06–RC09](../../40-proposals/105-swarm-genesis-founding-ceremony/root-pack-integration.md#acceptance)
repeat the embedded alias and restore cases on the combined schema.
Report one source of weight two when eligible. Preserve independently
verified withdrawals even if S041 rejects a proposed head. A community
route may remain available without contributing official weight.

Based on:

- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/60-solutions/CAPABILITY-REGISTRY.en.md`

Related schemas:

- `capability-passport.v1`

Responsibilities:

- model Seed Directory itself as capability `seed-directory`;
- verify shipped or configured Seed Directory passports at daemon startup;
- degrade to isolated/bootstrap mode when no usable directory remains;
- keep static endpoint-only bootstrap as an explicit compatibility path.

Status:

- `done` — Daemon verifies configured Seed Directory passport entries,
  tolerates endpoint-only static bootstrap when explicitly configured, and
  reports isolated bootstrap mode when no usable entry remains.

### Subject and Routing Projections

Based on:

- `doc/project/40-proposals/034-node-operator-binding-and-derived-node-assurance.md`
- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`
- `doc/project/60-solutions/026-pseudonym-vault-and-key-roles/026-pseudonym-vault-and-key-roles.md`

Related schemas:

- `node-operator-binding.v1`
- `routing-subject-binding.v1`

Responsibilities:

- expose participant-to-node candidates only for explicit public/operator
  disclosure paths;
- accept routing-subject bindings as privacy-preserving delivery projections;
- keep root participant disclosure out of default contact and routing flows;
- support Artifact Delivery participant, routing-subject, org, and contact
  lookup resolver paths without making Seed Directory contact-aware.

Status:

- `done` — Daemon and Seed Directory support participant and routing-subject
  lookup surfaces, public-unlinked routing-subject projections, and AD
  host-composed subject lookups with local query policy.

### Node Address Attestation and Endpoint Evidence

Based on:

- `doc/project/40-proposals/043-node-address-attestation-fallback.md`
- `doc/project/40-proposals/056-orbiplex-tls-trust-policy.md`
- `doc/project/60-solutions/024-tls-trust-policy/024-tls-trust-policy.md`

Related schemas:

- `node-address-attestation.v1`

Responsibilities:

- probe candidate endpoints when policy requires fresh reachability evidence;
- produce signed endpoint observations for node-address mappings;
- include TLS leaf evidence where available;
- feed peer supervisor endpoint evidence and TLS trust policy without becoming
  the transport trust root.

Status:

- `done` — Seed Directory can issue `node-address-attestation.v1`, daemon
  consumers import endpoint evidence, peer supervisor enforces endpoint pins,
  and TLS Trust Policy owns transport validation semantics.

### Trusted Agora Replay

Planned publisher-side counterpart:
[P035-001–003](../../40-proposals/035-agora-topic-addressed-record-relay.md#delivery-integration-tracker)
move delivery of accepted signed Seed facts onto AD `agora-default`, keeping
local acceptance, publication intent and relay confirmation distinct. This does
not change this replay contract, provider sync, root verification or discovery
bootstrap. The common publisher tracker owns migration and runtime evidence;
this solution does not add a separate send queue.

Based on:

- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`
- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`
- `doc/project/60-solutions/008-agora/008-agora.md`

Related schemas:

- `agora-record.v1`
- `node-advertisement.v1`
- `seed-capability-registration.v1`
- `capability-passport-revocation.v1`

Responsibilities:

- publish accepted facts after Seed Directory admission;
- replay trusted Agora lanes into local Seed Directory projections;
- keep direct-write and trusted-replay projections equivalent for the same
  accepted fact stream;
- persist replay cursors and diagnostics per federation/lane.

Status:

- `done` — Node has Seed Directory Agora adapters, accepted-fact replay,
  persisted replay cursors/status, and equivalence tests covering
  advertisements, capability registrations, and revocations.

### Multi-Directory Trust Policy

Based on:

- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`

Related schemas:

- `seed-directory-trust.v1`

Responsibilities:

- configure trusted directory candidates with trust tier, weight, federation
  id, policy refs, endorsements, and reputation refs;
- support `preferred-directory`, `quorum`, and `weighted-trust` query modes;
- prevent embedded local directory self-voting unless explicitly enabled;
- reconcile observations deterministically and fail closed for malformed or
  unverifiable records.

Status:

- `done` — Daemon config and consumers implement trusted directory entries,
  source eligibility, quorum/weighted merge, revocation suppression,
  diagnostics, and safe operator-visible status.

### Query Attestation

Based on:

- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`

Related schemas:

- `seed-directory-query-attestation.v1`

Responsibilities:

- optionally attest critical Seed Directory responses on request;
- bind normalized query, canonical response digest, projection high-water mark,
  issue time, expiry, signer id, and signature;
- leave legacy response shapes unchanged when attestation is not requested;
- document that query attestation proves the served view, not global truth.

Status:

- `done` — Seed Directory supports opt-in query attestations for advertisement,
  capability, and revocation reads, and schema-gate validates the attestation
  contract.

### Temporal Accepted-Fact Store

Based on:

- `doc/project/40-proposals/062-temporal-storage-convention.md`
- `doc/project/60-solutions/028-temporal-storage-convention/028-temporal-storage-convention.md`

Related schemas:

- `storage-manifest.v1`

Responsibilities:

- store accepted Seed Directory facts and operator retractions as temporal
  records;
- treat HTTP/API tables as rebuildable projections;
- expose temporal status, event feed, and replay-check diagnostics;
- keep compaction policy explicit.

Status:

- `done` — Embedded Seed Directory uses temporal transaction/event tables,
  writes a storage manifest, exposes temporal diagnostics, and keeps accepted
  facts under bounded/no-op compaction semantics.

## May Implement

### Merkle/Page Proofs for Large Directory Views

Based on:

- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`

Related schemas:

- `seed-directory-query-attestation.v1`

Responsibilities:

- extend query attestations with partial page proofs if large
  multi-directory comparisons require them.

Status:

- `deferred` — Canonical response-body digest is sufficient for the current
  MVP and hard-MVP query-attestation contract.

### Reputation-Backed Directory Scoring

Based on:

- `doc/project/40-proposals/051-swarm-membership-and-reputation-bootstrap.md`
- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`

Related schemas:

- `reputation-snapshot.v1`

Responsibilities:

- feed directory operator reputation into local trust policy;
- convert endorsement and reputation references into a future
  `ReputationProjection`.
- support future peer-presentation delivery of capability passport and
  federation-service endorsement proofs as a degraded-discovery channel, while
  keeping local verification authoritative.

Status:

- `deferred` — MVP supports `endorsement_refs`, `reputation_ref`, and
  `required_directory_endorsements` as local policy inputs, while full
  reputation projection and peer-presentation delivery remain later layers.

## Consumes

- `node-advertisement.v1`
- `capability-advertisement.v1`
- `capability-passport.v1`
- `capability-passport-revocation.v1`
- `federation-service-endorsement.v1`
- `federation-service-endorsement-revocation.v1`
- `capability-proof-presentation-batch.v1`
- `node-operator-binding.v1`
- `routing-subject-binding.v1`
- `agora-record.v1`
- `seed-directory-trust.v1`

## Produces

- `seed-capability-registration.v1`
- `seed-directory-query-attestation.v1`
- `node-address-attestation.v1`
- Seed Directory HTTP projections for advertisements, capabilities,
  revocations, participants, routing subjects, and trusted-directory
  diagnostics.

## Related Capability Data

- `031-seed-directory-caps.edn`

## Notes

Seed Directory is a directory, not an authority substitute. A consumer may use
it to find a peer, endpoint, capability, provider, or routing subject, but the
consumer must still verify the presented passport, revocation freshness, peer
identity, endpoint evidence, and domain-specific policy at the boundary where
authority matters.

This keeps discovery useful without turning any user-maintained directory into a
global truth oracle.
