# Federation Root and Network Selector

Based on:

- `doc/normative/40-constitution/en/CONSTITUTION.en.md`
- `doc/normative/50-constitutional-ops/en/FEDERATION-MEMBERSHIP-AND-QUORUM.en.md`
- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`
- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`
- `doc/project/40-proposals/056-orbiplex-tls-trust-policy.md`
- `doc/project/40-proposals/079-cross-federation-alliance.md`
- `doc/project/60-solutions/031-seed-directory/031-seed-directory.md`
- `doc/project/60-solutions/024-tls-trust-policy/024-tls-trust-policy.md`
- `doc/normative/50-constitutional-ops/en/ORBIPLEX-MAIN-ROOT-CHARTER.en.md`
  (`DIA-ROOT-001` — governance charter for the `orbiplex-main` root)

Related schemas:

- `federation-root.v1`
- `federation-service-endorsement.v1`
- `federation-service-endorsement-revocation.v1`
- `seed-directory-query-attestation.v1`
- `capability-passport-present.v1`
- `capability-advertisement.v1`

Adjacent policy contracts:

- `alliance-policy.v1` (canonical cross-federation admission input; one-half
  verifier and active-alliance resolver live in Proposal 079; consumer-specific
  admission enforcement remains deferred)

## Status

Implemented hard-MVP solution foundation.

Federation root activation, official-service endorsement verification, Seed
Directory bootstrap projection, optional Seed Directory bootstrap TLS pinning,
restart-only root changes, production `orbiplex-main` ceremony profile checks,
and explicit-roster root draft authoring are implemented. Remote co-signing and
final production roster/packaging remain activation and post-MVP hardening.

Production trust in `orbiplex-main` is additionally gated by governance, not
only code: the root charter (`DIA-ROOT-001`,
`doc/normative/50-constitutional-ops/en/ORBIPLEX-MAIN-ROOT-CHARTER.en.md`)
is adopted at version 0.1.0, but production activation still requires a filled
Guardian roster and keys before the bundled fixture is replaced by a
production pack and `federation.allow_bundled_fixture_root` is disabled
(P076-004).

## Date

2026-07-03

## Executive Summary

Federation Root and Network Selector defines the local trust anchor that binds a
node to one federation's identity, official service policy, Seed Directory
bootstrap set, and routing/discovery defaults.

Key Guardians hold the keys that sign the federation root pack under its custody
policy. Verifying the pack establishes the technical trust domain. A community's
constitution, its membership and the mandate to represent it require separate
evidence. The active selector and root cannot serve as a record of constitutional
adoption (see the [proposed jurisdiction rule](../../../normative/40-constitution/en/CONSTITUTION.en.md#const:norm.13)).

The root does not make remote facts true by itself. It defines which local
policy material may be used to evaluate official-service endorsements,
bootstrap candidates, Seed Directory trust, and federation-scoped discovery.
Runtime consumers still verify artifacts at each use site.

The intended first public federation is named **Emergat**, with primary domain
`emergat.org`, under [P102](../../40-proposals/102-community-brand-and-naming-layers.md).
Its technical selector remains `orbiplex-main`. A public name or domain supplies
neither root authority nor evidence of production activation; the gates in
the Status section still apply. This naming does not extend to other federations.

**Planned common root (P105-005).** The
[design candidate](../../40-proposals/105-swarm-genesis-founding-ceremony/root-pack-baseline.md#inventory)
and signed review inputs describe one coordinated replacement before
D9. Keep the existing loader authoritative until Schema Gate, its Node
mirror and both readers agree on the common checks in
[RP01–RP10](../../40-proposals/105-swarm-genesis-founding-ceremony/root-pack-baseline.md#acceptance).
Reuse bounded raw admission and distinct payload and installed-file
digests. Admit the exact selector before opening a profile. Preserve
UTF-8 at the three display leaves. Project one source per directory.
Report shape, signature, continuity and policy activation separately.
Synthetic policy pins can pass only the first two checks on their own.
For [P105-016](../../40-proposals/105-swarm-genesis-founding-ceremony/root-pack-integration.md#outcomes)
resolve org-scoped and federation-wide rules on one signed input.
Check C5 historical coverage independently of service approval.
Stage only a complete successor. Recheck on startup and commit the
accepted head, floor, policy pins and replay material together.
Exercise the joint chain at RC07–RC09, including interruption on
both sides of commitment. P105-019 measures the offline Nymosium
inputs separately from service history and signed pack bytes.

**Planned service evidence.** Require the same P104 `node:did:obx` ID
on every revised peer and directory route for that node. The common
shape omits official claims. At [P076-051](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#handoff)
join S006 verification, S031 withdrawal facts, P107-014 Guardian
decisions and [P076-052](../../40-proposals/076-federation-identity-and-network-selector/organization-service-decisions.md#rules)
organization approvals. Check fixed roster and verifier pins offline
at admission even before any ballot. Supply the
[last accepted roster pin](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-implementation.md#continuity)
for each org in this lineage, including after removal. Keep proven
absence distinct from a missing handoff. Compare membership at
the previous revision in S006. During replay supply the pin at each
predecessor. Commit the resulting pins with the accepted head.
Exercise rollback, renumbering and rejected advances in SI02/SI06
and SJ08.
Require all signed role references and their detached proofs offline.
Evaluate the signed mandate, v3 scope, v2 endorsement
and withdrawals before exposing an official directory in a successor.
The verified predecessor authorizes new evidence. Check each vote and
service signature separately from the outer pack signatures.

Reject malformed candidates atomically. Replay each signed inclusion
under its original base and the pack's declared interval checks.
Pass the [P076-050 inputs](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-implementation.md#result)
to S006. Require acceptance of each inclusion and omission before
updating the head. Project official use separately from that update.
Use the caller's trusted clock and verified local withdrawal facts.
Repeat SI08 and the [SI04 appointment cases](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-baseline.md#attestor-time-cases)
with the ceremony reader. Supply the verified handoffs to S006.
Accept continuous renewal at the exclusive end. Refuse carry after a
gap even under a backdated replacement. Preserve the prior head on
refusal. Check expiry of one attestor while another remains eligible.
Recheck on restart and restore. An expired or withdrawn grant cannot
block replay through the successor that removed it. One source has
one weight across all aliases. A service brake covers replacements
and alternate routes.
Never infer current authorization from historical proof. Run
[SE01–SE10](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-baseline.md#acceptance)
through [SJ01–SJ10](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#acceptance)
before P105-016 repeats them on the complete profile. Keep offline
verification free of network fallback.

At [SJ08 recovery](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#recovery)
retain the verified head together with its replay evidence.
Order S031's [standalone commits](../../40-proposals/076-federation-identity-and-network-selector/service-evidence-integration.md#admission-proof)
against head advances. Check the authenticated journal prefix and
its replay inputs before relying on an earlier admission. Compare
empty history with lost history, an unanchored export and an older
valid prefix under the same pack. Reconcile S031's withdrawal history
and time floor with P107's separate status evidence before exposing
current official weight. An older archive cannot lower a retained
floor. Neither a failed candidate nor a later dispute can erase
independently verified withdrawals.
Keep the prior accepted head on refusal. Preserve pending heads
and gaps across interruption.
If retained state is lost, require an independent recovery anchor
and fresh coverage. Never restore an official label as fact.

**Planned successor signing.** [P076-044](../../40-proposals/076-federation-identity-and-network-selector.md#guardian-root-signing-policy)
gives pack succession an explicit Guardian policy, independent of the attestation
roster used for endorsements. P105-004/006 track strict ceremony verification
and loader continuity, including offline verification of the founding cutoff.
The current loader still applies the attestation-root signature checks.

**Planned presentation extension:** P076-BRAND-001 owns name, optional localized
tagline/description, optional homepage and optional embedded PNG logo in
versioned root configuration, plus a bounded projection from the verified active
root. It is not implemented by the existing
closed v1 schema. Only explicitly public fields may enter a public UI shell;
restricted fields retain existing read guards. P102-006 consumes that projection
for a name heading, tagline below it and `powered by Orbiplex.AI` footer. Reuse
signing, ceremony and restart-only activation; no separate branding authority or
ordinary overlay may impersonate root metadata. See the
[owner contract](../../40-proposals/076-federation-identity-and-network-selector.md#federation-presentation-metadata-planned).

Cross-federation cooperation is deliberately above this component. Proposal
079's `alliance-policy.v1` runtime foundation can verify unilateral policy
halves and resolve an active alliance from matching fresh halves. It may become
an admission input for Room, Whisper, Corpus, Artifact Delivery, INAC, or Agora
bridging, but it does not change the single active `federation_id` selected by
this solution and does not substitute for federation-root or official-service
verification.

## Context and Problem Statement

Several subsystems needed a shared answer to the same question: "which
federation am I acting within, and whose authority counts for this scope?"

Without a federation root, official Seed Directory status, capability
endorsement, transport trust, Corpus taxonomy scope, Room federation policy, and
bootstrap peer selection would each drift into local configuration conventions.

## Proposed Model / Decision

`federation-root.v1` is the governance-authored root pack for a federation. It
defines:

- `federation/id`;
- sovereign subject refs;
- official service endorsement policy;
- Seed Directory bootstrap entries;
- route/network selector defaults;
- revocation and ceremony metadata.

The current path uses `federation-service-endorsement.v1`.
Consumers must verify scope and endorsement against the active
root. P076-051 tests the revised evidence before P105-016 checks
the combined profile at cutover.

**Planned consumer, P058-024.** For [alias allocation](../025-contact-catalog/025-contact-catalog.md#alias-allocation-authority),
the active federation configuration must authenticate the selected allocation
policy and its revision. The initial policy designates one writer by stable
node identity. Its current endpoint is discovered through Seed Directory.
The existing bootstrap entries suffice for locating that directory. P058-024
still has to specify and test the binding between the configuration and the
policy before clients can rely on it.

Root activation is restart-only. Runtime reload may validate candidate config,
but changing the active root fingerprint requires daemon restart so a federation
identity switch cannot happen as an incidental hot reload.

Current v1 acceptance seeders exercise the same authority as runtime:
local testnet roots are explicit signed `federation-root.v1` files, and any
bootstrap Seed Directory claimed as `federation-endorsed` carries an inline
signed `federation-service-endorsement.v1`. These seeders are intentionally
single-participant/single-secret local fixtures; production org/threshold roots
must use the ceremony tooling instead.

## Must Implement

### Federation Root Contract

Based on:

- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`

Related schemas:

- `federation-root.v1`

Responsibilities:

- define the federation id, sovereign subject refs, bootstrap entries, and
  policy roots;
- require explicit `seed_directory_bootstrap[].enabled`;
- reject malformed root material before runtime consumers can use it;
- keep activation fingerprint stable for the process lifetime.

Status:

- `done`

### Official-Service Endorsements

Based on:

- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`
- `doc/project/40-proposals/025-seed-directory-as-capability-catalog.md`

Related schemas:

- `federation-service-endorsement.v1`
- `federation-service-endorsement-revocation.v1`

Responsibilities:

- require `federation-service-endorsement.v1` on the v1 path;
- verify endorsement signatures, validity windows, signer authority, node id,
  and capability id against the active root;
- apply endorsement revocations before projecting official status;
- preserve scope-only capability passports as non-official unless an active
  endorsement is present.

Status:

- `done`

### Seed Directory Bootstrap and Discovery Policy

Based on:

- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`
- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`
- `doc/project/60-solutions/031-seed-directory/031-seed-directory.md`

Related schemas:

- `federation-root.v1`
- `seed-directory-query-attestation.v1`

Responsibilities:

- project enabled Seed Directory bootstrap entries from the active root;
- limit community downgrade to the current v1 path. In the combined
  profile reject an invalid official claim and require explicit
  authority for independent community use;
- apply one strict multi-directory policy across host queries, AD/capability
  routing, subject lookup, and Contact Catalog provider discovery;
- expose safe trusted-directory diagnostics and replay status.

Status:

- `done` for v1. P076-051 owns the combined profile.

### Accountability profile (proposed Alpha integration)

[P076-048](../../40-proposals/076-federation-identity-and-network-selector.md#nymosium-policies)
and [P105-019](../../40-proposals/105-swarm-genesis-founding-ceremony.md#nymosium-review)
require a single offline projection for loader, CLI and pre-signing
review. Resolve the [P112 matrix](../../40-proposals/112-nymosium.md#knowledge-matrix)
with its exceptions and deadlines for every consumer. Check execution
and projection access, independent selector control, separate finding
and adjudicator keys, participant and X1 seed access, expiry of grants
and coverage of both confirmation clocks by the exclusion cutoff.
Verify effect visibility at eligibility, fixed rounds and the
distinct notice routing and standing checks. Check confirmation
and appeal capacity after private exclusions without case-owner
lookups. Reject the conflicting N16 cases even with valid pack
signatures. Evidence of operational independence and the P113
policy result remain separate qualification requirements.

**Planned loader contract.** Compose the [offline evidence](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#evidence)
and family validators under [one decision](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#validation).
Authenticate the pack first at import. Check the first three
configurations by their signed pins. For the fourth verify M, its
pinned policy, prior adoption and detached signatures. Verify the
common view against the independently admitted P112-001 r3 digest.
Keep the P113-001 r4 decision rules with Responsibility. Never load
a case file to review the pack.

Exercise the loader cases in [NR01–NR11](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#acceptance)
with P105-006 and P105-019. Commit the accepted pack, policy pins
and version together at startup. A staged pack leaves the accepted
version unchanged. On refusal recheck the predecessor independently.
After activation never revert to it on evidence loss. Verify restore
against history independent of the backup, including withdrawals.
Withhold new uses on unresolved continuity. Keep protected remedies
and expiry available.

In the [r2 comparison](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-tests)
reuse this evaluator with a distinct trusted P112-001 r4 view.
Bind the profile and digest to the accepted history. Repeat
NR02, NR04 and NR07–11 with a valid and an expired predecessor.
At import verify the signed change under predecessor authority,
including the two signatures under J1 in J, and the arrangement
to end old signing rights. Check actual retirement at verified
startup before activating the key. Expose the authorized scope, term
and key to the grant verifier. A service still needs a current
P015 cut for each effect. Replay an old pack with and without
a switch, including first contact, restore and split offices.
Check the [r1 positions and recovery reserve](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-before-change)
before D1. At signed import verify the [selected assembly](../../40-proposals/105-swarm-genesis-founding-ceremony.md#nymosium-file)
under the prior installation basis. Check the distinct r2
mandate and the predecessor circle's ordinary quorum for one
file in one round. Require [matching staging results](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-file)
before activation. Commit the evidence with the raw pin and
accepted floor at startup. Use the incoming assignments for the
comparison. Resolve the incoming issuance target before checking
each site's key, complete duties and signing purpose. Require
exclusion of a removed front. Two valid quorums on the same
payload may produce different files. In NR02/04/11
reject the alternate file and any later link through it. A
missing choice withholds admission. For conflicts apply
[F016](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-evidence).
Preserve the same result after restore. Exercise lost
proposals and conflicting votes separately from pack approval.
Carry a sole possible file without treating it as selected.
In reconciliation preserve every known pin. Require closures
from sites appointed at that position, including those removed
later. Check the floor and issued statement or proved absence
in every closure. Enforce one digest per site per phase even
after restore. Under [F017](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-exclusion)
one site lost before signing can be excluded. Verify the
predecessor circle's quorum and every other statement. Keep that file
inactive. Admit only the successor with the lost duties reassigned.
Repeat the [recovery controls](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-choice-tests)
with a hidden exclusion and with two sites lost. Measure the
additional proofs in RC10.

Check all earlier r2 steps before attesting any successor.
At signed import, first startup and restore defer without advancing
the floor on any unfilled gap. Verify historical duties without
activating skipped files. An ordinary node can check all sets
offline. Offices and designated sites still need current evidence.
Retain the first complete set through reconciliation on that
file. Otherwise require a complete second set after resolution
for activation. With no established file keep the open dispute
blocking. Preserve and report rival signatures at an established
position. Rebuild the comparison using closures and late evidence.
Suspend on another full comparison or a different proved pin.
Two distinct accepted files have no recovery under r2.
For [switch recovery](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery)
verify D2 against D1 and the original predecessor only after
proof that the failed proposal cannot enter the chain. Replay
the original targets against the exact D1 pins. Distinguish an
inherent conflict from stale or missing local evidence. For a
valid approved pack require succession through it, even when the local
installation skipped it. Before any handover completes, verify
each prior key's final head after shutdown or prove the key
never had access. Carry staged grants in the authenticated
order without rewriting them. The grant verifier checks
current admissibility.
For [late skips](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-skip)
expose only powers in the target designating the current key.
Verify the same live target on [return without rotation](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return).
The loader cannot infer an empty epoch from a cut or a restart.
For [continuous service and recovery](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests)
admit the same power under the same target. P015 enforces the
single order at signing and resolves pending commands before
resuming and before every late skip. Verify the appointment
of the registry operator offline. For eligibility require
a separate key and no control over grant signing. Otherwise
require an independent operator. Reject shared recovery on
either path. Check the duty to retain the issuer copy and
report each mismatch separately from its execution. The service
recovers a [confirmed entry or permanent ID closure](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-command)
from the complete order. Defer on uncertainty even on rotation.
An unresolved stop blocks cuts. An authentic contradiction
suspends even without confirmation. The loader cannot resolve
either by inspecting the pack.
A higher pack version cannot restore r3 authority after activation.
Preserve verification of earlier acts under their original pins.

For the separate [P112-018 review](../../40-proposals/112-nymosium/persona-proof-feasibility.md#activation)
reuse NR04 to refuse all four profiles under Alpha pins. At install
and restore verify each expansion, digest and mandate independently.
Keep consent checks on the holder's node. In NP09 reject substitutions
among `r2`, `r2+hold`, `H` and `H+hold` even when the matrix codes
agree. Recheck actual control on use. Preserve the accepted root and
suspend dependent uses while control is uncertain.

### Acceptance Profile Root Seeding

Based on:

- `doc/project/40-proposals/074-multi-node-federation-harness-and-trace-explorer.md`
- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`

Related schemas:

- `federation-root.v1`
- `federation-service-endorsement.v1`

Responsibilities:

- write explicit signed federation-root packs into acceptance profile data
  directories;
- refresh placeholder bootstrap node ids to runtime `node:did:key` values after
  first daemon boot;
- embed signed `seed-directory` endorsements for bootstrap Seed Directory
  entries that claim `federation-endorsed`;
- keep those local acceptance endorsements bounded in time and refresh them by
  rerunning the profile seeder or managed smoke, instead of treating acceptance
  fixtures as long-lived production authority;
- support acceptance roots that include runtime-created participant attestation
  roots with matching self-signatures, so local provider passport issuance and
  requester verification exercise the active federation-root sovereign
  projection rather than an unsigned config override;
- keep pre-first-boot roots allowed to omit Seed Directory bootstrap entries
  until runtime DID node ids are known;
- keep local acceptance roots separate from production org/threshold custody
  roots;
- avoid loose trust-list shortcuts as a substitute for root-backed authority.

Status:

- `done`

### Root-Ceremony and Endorsement Tooling

Based on:

- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`

Related schemas:

- `federation-root.v1`
- `federation-service-endorsement.v1`

Responsibilities:

- support offline digest, detached signing, deterministic assembly, and verify
  commands for root and endorsement artifacts;
- enforce the production `orbiplex-main` ceremony profile for manifest,
  assembly, and verification;
- generate passphrase-encrypted PEM Guardian keys by default, with plaintext
  PEM output limited to explicit disposable fixtures;
- allow participant mnemonic, data-dir, and key-record signing variants;
- reject unknown or unauthorized signers in strict mode;
- keep org-governed issuance ceremony-bound rather than pretending one
  Guardian can issue.
- keep Guardian identity and operator identity stratified: a Guardian key may
  attest or authorize a separate operator identity through an explicit binding,
  but tooling MUST NOT convert, promote, or derive that key into a full operator
  identity.

Status:

- `done` for the implemented ceremony tooling and production `orbiplex-main`
  profile checks; the root charter is adopted, while concrete production
  roster/keys remain activation-authored.

## May Implement

### Alliance Policy Distribution Binding

Planned distribution continuation:
[P079-005a–005c](../../40-proposals/079-cross-federation-alliance.md#distribution-implementation-recommendations)
compose policy-half/revocation exchange with AD/INAC after local import/export.
This does not change this solution's root authority: fetched packs are evidence
against independently admitted roots, never permission to replace the active root.
An independent narrow delivery grant must allow bootstrap exchange without first
accepting the alliance being delivered. Candidate receipt and alliance activation
remain distinct; private policies cannot fall back to public publication.

### Remote Co-Signing Protocol

Based on:

- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`

Related schemas:

- `federation-service-endorsement.v1`

Responsibilities:

- let sovereign signers add detached signatures over a shared digest through a
  bounded protocol;
- preserve verify-before-sign behavior;
- keep transport separate from authority.

Status:

- `deferred`

### Seed Directory TLS Pinning

Based on:

- `doc/project/40-proposals/076-federation-identity-and-network-selector.md`
- `doc/project/60-solutions/024-tls-trust-policy/024-tls-trust-policy.md`

Related schemas:

- `federation-root.v1`

Responsibilities:

- optionally carry a Seed Directory transport certificate pin in bootstrap
  entries;
- treat the pin as transport privacy/integrity material, never as service
  authority;
- require HTTPS when the pin is present and verify the peer leaf certificate
  digest on source-aware Seed Directory client paths;
- reject duplicate manual Seed Directory endpoint entries whose pins differ
  within bootstrap entries, within trust entries, or across the bootstrap and
  trust surfaces;
- use a single active pin per endpoint in MVP; certificate rotation requires a
  higher `pack_version`, a new signed root pack, and daemon restart;
- coordinate schema, loader, fixtures, and compatibility notes in one change.

Status:

- `done`

## Out of Scope

- treating WebPKI or a Seed Directory response as federation authority by
  itself;
- switching active federation roots during hot reload;
- making capability passports official without endorsements;
- deriving full operator identities from federation-root signing keys;
- enforcing consumer-specific cross-federation admission; Proposal 079 defines
  the minimal alliance policy contract plus runtime verifier/resolver
  foundation, while Room/Whisper/Corpus/AD/INAC/Agora hooks remain future
  layers;
- replacing TLS trust policy or Seed Directory replay semantics.

## Consumes

- federation root packs;
- official-service endorsements and revocations;
- Seed Directory bootstrap configuration;
- TLS trust and endpoint evidence policy.

## Produces

- active federation authority snapshots;
- official-service verification decisions;
- trusted directory and bootstrap projections;
- root activation diagnostics.

## Related Capability Data

- `041-federation-root-caps.edn`
