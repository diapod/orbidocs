# Pseudonym Vault and Key Roles

`Pseudonym Vault and Key Roles` is the solution-level identity component that
turns Proposal 059 into runtime responsibilities for participant role derivation,
private nym continuity, cryptographic routing-subject continuity, and
role-aware recovery.

Status: `hard-mvp-done`

Date: `2026-05-17`

## Executive Summary

This component owns one narrow identity-storage boundary:

```text
participant mnemonic / recovery root
  -> stable participant signing identity
  -> participant role derivation
  -> participant/recovery-wrap
  -> recovery/import-only vault unwrap

operational-secret-root
  -> participant-signing-key-wrap
  -> proxy-key-wrap
  -> participant/vault-wrap operational profile
  -> ciphertext-only pseudonym-vault.v1 snapshots
  -> private nym and routing-subject seed recovery

sealer-master
  -> separate Argon2id envelope tier, optionally step-up protected
```

The MVP profile is intentionally conservative:

- keep `orbiplex-participant-seed-v1` stable;
- keep the participant root implicit behind recovery, genesis, and import flows
  rather than the normal pseudonym hot path;
- derive `participant/dh` and `participant/recovery-wrap` without changing the
  public participant id, while `participant/vault-wrap` names the operational
  vault-key scope rather than a mnemonic-root hot-path key;
- keep `participant/dh` local-only and never publish it as a standing discovery
  artifact;
- store nym and `routing:did:key:...` seeds inside a private encrypted vault;
- use `operational-vault-key` as the default local write profile so creating
  nyms or routing subjects does not require the mnemonic/recovery root;
- use one random `operational-secret-root` as the local domain-wrap root for
  participant signing, proxy signing, and pseudonym-vault operational wraps;
- keep `sealer-master` outside that root as a stronger tier, while coordinating
  standard and step-up passphrase rotation through the participant
  `set-passphrase` flow;
- reject seed-derived vault wrap profiles (`root-only` and
  `root+local-passphrase`) in greenfield local storage; recovery uses sealed
  bundles instead of mnemonic-only pseudonym derivation;
- synchronize only opaque `pseudonym-vault.v1` snapshots;
- accept only single-writer linear vault updates;
- reject participant recovery-recipient leakage in pseudonymous or routing
  metadata.

## Context and Problem Statement

Proposal 059 closes the gap between stable participant signing and recoverable
pseudonymous operation. Before this component, Orbiplex had a stable participant
seed path and public nym / routing-subject artifacts, but no coherent runtime
owner for private nym seed storage, routing-subject seed storage, encrypted
vault sync, or role-aware participant recovery.

The solution must preserve four boundaries:

- participant signing identity remains backward compatible;
- `participant/vault-wrap` is private storage material, not a public wire
  identity; in the hard-MVP implementation, local writes are wrapped by an
  operational vault secret rather than by repeatedly deriving from the recovery
  root;
- `route:...` stays an advisory routing identifier, while
  `routing:did:key:...` is a cryptographic routing subject;
- public envelopes must not reveal `nym -> participant` or
  `routing-subject -> participant` linkage through recovery metadata.

## Must Implement

### Stable Participant Role Derivation

Based on:

- `doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`
- `doc/project/20-memos/participant-seed-contract-v1.md`

Related schemas:

- `participant-key-envelope.v1`

Responsibilities:

- preserve the current `orbiplex-participant-seed-v1` signing path and known
  participant id vectors;
- derive role-specific material through versioned, domain-separated labels;
- expose `participant/signing`, `participant/dh`, and
  `participant/vault-wrap` as distinct purposes;
- keep `participant/dh` local-only: derivable on demand for controlled
  direct/sealed protocols, but not discoverable;
- expose `participant/recovery-wrap` as an internal-wrap purpose for local
  sealed recovery bundles;
- fail closed when only raw signing-key material is available and a recovery,
  import, genesis, or legacy-migration operation requires mnemonic or
  recovery-root material.

Status:

- `done` — Node derives the Proposal 059 role purposes while preserving the
  existing participant signing identity path. Pseudonym-vault and recovery
  bundle operations fail closed for raw signing-key-only participants when
  recovery-root material is actually required.

### Ciphertext-Only Pseudonym Vault

> **Cross-reference to Solution 032:** Solution 032 (Local Relationship
> Layer) extends `pseudonym-vault.v1` additively with `local-relationship`
> as an accepted plaintext inner-entry kind. The outer artifact remains
> ciphertext-only per this section. The forward-compat contract for
> unknown inner-entry kinds is: readers MAY ignore unknown kinds;
> importers/resealers MUST preserve unknown entries verbatim;
> `critical = true` entries fail closed on unknown kind; integrity
> violations always fail closed regardless of `critical` flag.
>
> This makes the vault the canonical home for sealed relationship state
> (classes, membership facts, pairwise nym bindings, predicate decisions
> audit). Recovery bundle (this solution §Role-Aware Participant Recovery
> Bundle) automatically includes relationship state with no further
> change to recovery semantics.
>
> [P065-F2F-001 revision 1](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#restore)
> specifies this same entry kind for private numeric defaults and
> group and contact overrides. P065-F2F-002 must demonstrate their
> round trip in F2F09 once S032 records them. Replay the
> [P065-F2F-003 recovery cases](../../40-proposals/065-local-relationship-layer/f2f-policy-probes.md#limits)
> from actual exports. Supplying an older preference set directly
> tests only the host's decision. Importing preferences grants no
> permissions.

Based on:

- `doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`
- `doc/project/60-solutions/032-local-relationship-layer/032-local-relationship-layer.md`

Related schemas:

- `pseudonym-vault.v1`

Responsibilities:

- validate `pseudonym-vault.v1` only at import/export boundaries;
- keep the outer artifact ciphertext-only and free of participant, nym, and
  routing-subject public identifiers;
- enforce runtime crypto semantics that JSON Schema cannot fully express, such
  as valid salt, nonce length, non-empty ciphertext, AEAD integrity, and stable
  AAD profile;
- store snapshots with `vault/version` and `supersedes` lineage;
- reject rollback imports and concurrent higher-version conflicts;
- accept `local-relationship` inner-entry kind additively; preserve unknown
  inner-entry kinds verbatim on reseal (Solution 032 forward-compat rule).

Status:

- `done` — Node mirrors the schema, gates import/export, stores sealed
  snapshots under the identity storage boundary, seals new local writes with
  `operational-vault-key`, rejects legacy seed-derived wrap profiles, and
  enforces single-writer latest semantics with rollback and conflict rejection.
- `done for Solution 032 M1` — additive `local-relationship` inner-entry
  kind and forward-compat unknown-kind preservation rule are schema-gated and
  implemented in the Node pseudonym-vault crate. Daemon-owned relationship
  event-log storage remains Solution 032 M3 work.

### Local Nym and Routing-Subject Creation

Based on:

- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline.md`
- `doc/project/40-proposals/054-user-maintained-federated-seed-directory.md`
- `doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`

Related schemas:

- `nym-certificate.v1`
- `routing-subject-binding.v1`
- `pseudonym-vault.v1`

Responsibilities:

- create nyms from random per-nym local seeds stored inside the encrypted vault;
- create cryptographic routing subjects from random per-subject local seeds
  stored inside the encrypted vault;
- derive each nym and routing subject into separate signing and DH roles;
- write sealed accountability metadata for each private nym/routing subject:
  `custodian/ref` points to the local `node:id`, and `disclosure/class`
  defaults to `unsealing-only` unless a higher layer intentionally marks a
  routine-disclosable nym;
- keep advisory `route:...` identifiers out of the vault recovery model unless
  a future proposal explicitly elevates them to cryptographic subjects;
- reseal the vault after local pseudonym mutation.

Status:

- `done` — Node exposes local nym and `routing-subject` creation through the
  host identity control plane and persists the resulting private seeds only
  inside sealed vault snapshots. New writes use `operational-vault-key` by
  default, so the user wizard and messaging setup can create routing subjects
  without requiring the mnemonic after participant identity exists. Minting a
  second local nym/routing subject is gated on `recovery-bundle/current` so the
  latest vault-random snapshot is covered before further pseudonym expansion.

### Operational Unlock Root and Sealer Tiering

Based on:

- `doc/project/40-proposals/031-participant-key-passphrase-lock.md`
- `doc/project/40-proposals/037-generic-signing-service.md`
- `doc/project/40-proposals/038-key-roles-and-key-use-taxonomy.md`

Related schemas:

- `participant-key-envelope.v1`
- `pseudonym-vault.v1`

Responsibilities:

- maintain a random local `operational-secret-root` that is not the participant
  mnemonic or BIP39 root material;
- protect the root with a passphrase slot and a recovery slot so passphrase
  rotation re-wraps the root rather than every domain secret;
- derive named domain wrap keys from the root for participant signing,
  proxy/signer keys and pseudonym-vault operational wrapping;
- keep the sealer master key as a deliberately separate Argon2id envelope tier,
  optionally protected by an additional step-up secret;
- enforce the normative invariant: `sealer-master` MUST be randomly generated
  and MUST NOT be derived from participant mnemonic. It MAY be recoverable
  through a sealed recovery envelope bound to `participant/recovery-wrap`,
  optionally requiring `recovery_aux` or step-up policy;
- coordinate participant/root/sealer passphrase rotation atomically, requiring
  `sealer_current_passphrase` and `sealer_step_up_secret` when the active sealer
  envelope is step-up protected.

Status:

- `done` — Node uses `operational-secret-root.v1`
  for participant signing, proxy/signer and pseudonym-vault operational wraps;
  `session.unlock` populates the corresponding caches from one passphrase;
  `set-passphrase` re-wraps the operational root and also re-wraps an active
  sealer master envelope in the same file transaction. Step-up sealer envelopes
  keep their additional factor during passphrase rotation when the operator
  supplies `sealer_current_passphrase` and `sealer_step_up_secret`. Recovery
  bundle export includes the random sealer master as a
  `sealer-master-recovery.local.v1` record inside the sealed participant
  recovery payload; import re-wraps it under the target host's local passphrase
  and optional `sealer_step_up_secret`.

### Role-Aware Participant Recovery Bundle

Based on:

- `doc/project/40-proposals/030-identity-recovery-service.md`
- `doc/project/40-proposals/031-participant-key-passphrase-lock.md`
- `doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`

Related schemas:

- `pseudonym-vault.v1`

Responsibilities:

- export enough recovery material to restore participant role derivation and
  latest vault snapshots where policy allows export;
- support a sealed-local profile whose payload is wrapped by
  `participant/recovery-wrap` and whose import requires the mnemonic/recovery
  root supplied separately;
- include latest pseudonym-vault snapshots as recovery-export ciphertext blobs:
  export opens the source operational-vault snapshot through its recovery slot,
  re-seals the snapshot under a mnemonic-root-derived recovery-export secret,
  and import re-seals it again under the target host's operational-secret-root;
- include the active random `sealer-master` in the same sealed payload when it
  exists and is unlocked, so sealer recovery follows the same export freshness
  contract as vault-random nyms without deriving the master from mnemonic;
- restore the role tree and sealed vault snapshots without exposing participant
  linkage in public artifacts;
- support the seed+aux hardening profile as an optional recovery unwrap factor.

Status:

- `done` — Node has a role-aware participant recovery bundle import/export path
  that restores mnemonic-backed role derivation and latest sealed vault
  snapshots, supports sealed-local and sealed-local-seed-aux profiles, uses a
  recovery-export snapshot secret rather than carrying the source
  operational-secret-root, includes sealer-master recovery material as a
  sealed-payload-local record when an active master exists and is unlocked,
  requires a target local passphrase before importing vault snapshots or sealer
  recovery material on a fresh host, and fail-closes before mutating local
  identity when that target passphrase is missing.
- P104-004 adds the opt-in `sealed-local-xwing` profile. A normal Vault
  unlock and an enrolled public recipient suffice to export the latest
  Vault and its opted-in case keys. A fresh target checks a separately
  recorded capsule fingerprint and opens the copy with the phrase, then
  installs its own operational root and public pin. See the
  [P059 v2 local bundle contract](../../40-proposals/059-participant-and-nym-key-role-derivation.md#vault-recovery-bundle-v2).

### Pseudonymous and Routing Metadata Privacy Guard

Based on:

- `doc/project/40-proposals/042-inter-node-artifact-channel.md`
- `doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`
- `doc/project/60-solutions/023-artifact-delivery/023-artifact-delivery.md`
- `doc/project/60-solutions/008-agora/008-agora.md`

Related schemas:

- `artifact-delivery-envelope.v1`
- `agora-record.v1`
- `pseudonym-vault.v1`

Responsibilities:

- reject public or federated pseudonymous/routing envelopes that expose a
  participant recovery recipient;
- apply the same invariant to Artifact Delivery and Agora admission/signing
  paths;
- keep `participant:did:key:...` recovery recipients legal only in explicitly
  non-pseudonymous participant-scoped contexts;
- preserve diagnostic trace without logging vault plaintext or secret material.

Status:

- `done` — Node rejects participant recovery-recipient leakage for
  pseudonymous/routing Artifact Delivery and Agora paths and carries a negative
  vault leak fixture.

## May Implement

### Private Council Certificate Exchange

Planned under [P015-001–003](../../40-proposals/015-nym-certificates-and-renewal-baseline.md#delivery-integration-tracker).
Local nym creation/key custody is not council certification. The host may expose
a thin applicant adapter that submits a signed issuance/renewal request through
AD/INAC and verifies a correlated reply before retaining it with local nym state.
The issuer owns issuance/refusal; this vault never exports private nym keys or
turns a delivery receipt into a certificate. Reuse existing privacy guards and
P081 certificate verification, with explicit bootstrap authority and bounded,
private request-to-nym metadata. P015 owns acceptor implementation and acceptance;
the existing local-creation baseline remains unchanged.

### Standing persona keys (proposed after Alpha)

[P112-020](../../40-proposals/112-nymosium/nym-personas-and-operation-proofs.md#persona)
would let a key created for standing use in one federation back
several exact grants there. Preserve its original purpose across
restore and succession. Never convert a narrow, pairwise or foreign
key. Keep key generation, local choice and current grants separate.
Review separate protected entries for the [holder secret and openings](../../40-proposals/112-nymosium/nym-personas-and-operation-proofs.md#holder).
Restoring these values proves no current authority. Never derive them
from a participant identifier or copy them into execution evidence.
Reconcile live grants, retirement and scope reservations before use.
Recheck [current consent](../../40-proposals/112-nymosium/persona-privacy-baseline.md#consent)
across devices before signing and release. A valid snapshot alone
cannot establish the latest decision. A lost opening may end use
of one key. After secret loss check the [eligibility floor](../../40-proposals/112-nymosium/persona-privacy-baseline.md#lifecycle)
for each domain, including on renewal. It cannot restore a secret or
K. Defer on overlap or uncertainty. Respect the current rating epoch
and thread close. In narrow mode a new epoch requires a fresh key
and approval.
NP01, NP07, NP09 and NP10 exercise independent lifetimes and recovery.
No change to the existing fresh-key applicant or narrow key roles.

[P112-018](../../40-proposals/112-nymosium/persona-proof-feasibility.md#registration)
separates local key custody under clock H from registration history
under B. For [each configuration](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#activation)
recheck the distinct view, grant and consent on restore. In both H
profiles keep the exact target local when authorizing the commitment
for eligibility. Never contact that office to recover a spend.
Do not restore an expired preparation or infer non-commit from
missing local evidence. NP05 and NP10 require the counter's original
[Q and U decisions](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#local-resolution)
across devices.
Deletion in the vault cannot retire a key at the register.
In NP07 check outstanding offline authority before successor use.
In NP10, after B, require both refusal of a retired key restored from
backup and first registration of a demonstrably fresh key. Neither
local creation metadata alone nor an empty register proves first use.
Never reconstruct a roster from public acts or extend B. The source
of independent history remains unresolved. Defer on uncertainty.
In the separate round experiment, a fresh persona identifier
proves neither key freshness nor authorized succession. Treat
reuse of the same visible key as a link across identifiers.

### Accountable issuance (proposed Alpha integration)

[P112](../../40-proposals/112-nymosium.md#issuance) reuses the local
nym key and possession proof. Separate the participant-signed request
to eligibility from issuer redemption, including reply keys and local
traces. Keep case custody and authorization outside the vault. A vault
restore supplies no current status or opening power. Exercise N02,
N03 and N13 against restored state. Never import earlier applicant
records into the new profile.

For [N02 and N07](../../40-proposals/112-nymosium.md#notice-and-standing)
keep the one-use return keys and the random [pool seed](../../40-proposals/112-nymosium.md#return-pool)
under local custody. Seal the seed afresh to X1 on each issuance.
Rotate it with enrollment. Restore cannot reactivate a superseded
seed or exhausted destination or establish standing. After loss,
verify fresh continuity and require a new notice and challenge.
Never export those keys or address pools as case evidence.

### Participant DH Local-Only Role

Based on:

- `doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`

Related schemas:

- none yet

Responsibilities:

- derive `participant/dh` from the implicit participant root when controlled
  direct/sealed protocols need it;
- keep `participant/dh` out of Seed Directory records, node advertisements,
  capability advertisements, vault outer metadata, and recovery bundle
  metadata;
- expose only role-purpose catalog metadata that says the role exists and is
  local-only.

Status:

- `done` — Node exposes `participant/dh` only as a local role-purpose catalog
  row. It remains non-discoverable and outside vault outer metadata; operations
  that require role-root material still fail closed when only raw signing-key
  recovery is available.

### Recovery-Wrap Profile

Based on:

- `doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`

Related schemas:

- none yet

Responsibilities:

- define `participant/recovery-wrap` separately from `participant/vault-wrap`;
- use it for local sealed recovery-bundle payloads;
- require mnemonic/recovery-root material separately when importing a
  sealed-local bundle;
- keep escrow, social recovery, and hardware custody out of this profile until
  separate procedures are designed.

Status:

- `done` — MVP implements `participant/recovery-wrap` as a local internal-wrap
  role for sealed recovery bundles, not as social recovery or escrow.

### Stronger Vault-Wrap Profiles

Based on:

- `doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`

Related schemas:

- `pseudonym-vault.v1`

Responsibilities:

- keep `operational-vault-key` as the default local write profile;
- reject `root-only` and `root+local-passphrase` local write/import requests as
  obsolete seed-derived wrap profiles;
- add future hardware-backed wrapping modes without changing the
  `pseudonym-vault.v1` outer contract;
- make profile selection explicit in the vault metadata and import policy.

Status:

- `done for hard-MVP` — Node implements `operational-vault-key` for default
  local writes and rejects seed-derived wrap profiles. The hard-MVP daemon
  stores the headless/file operational secret as a sealed local node-AEAD
  record; hardware-backed
  wrapping and platform keychain-backed operational secret providers remain
  deferred hardening.

### Multi-Device Vault Merge

Based on:

- `doc/project/40-proposals/059-participant-and-nym-key-role-derivation.md`

Related schemas:

- `pseudonym-vault.v1`

Responsibilities:

- replace single-writer latest snapshots with a conflict-resolving or
  operation-based model only after the merge semantics are designed;
- preserve rollback detection and AEAD integrity under any future merge model;
- avoid leaking plaintext item identifiers to the sync backend.

Status:

- `deferred`

## Out of Scope

- changing the stable `orbiplex-participant-seed-v1` participant signing path;
- deriving every nym or routing subject deterministically from the participant
  root;
- publishing `nym -> participant` or `routing-subject -> participant` linkage;
- treating advisory `route:...` identifiers as cryptographic subjects;
- publishing a standing participant DH discovery artifact;
- defining social recovery, threshold custody, or HSM-only operation;
- storing vault plaintext in network-visible artifacts.

## Consumes

- `orbiplex-participant-seed-v1` mnemonic/recovery material
- sealed local operational vault secret
- `participant-key-envelope.v1`
- `pseudonym-vault.v1` import snapshots
- local nym and routing-subject creation requests
- Artifact Delivery and Agora envelopes at privacy-guard boundaries

## Produces

- stable `participant:did:key:...` signing identities
- local `participant/dh` role material
- local `participant/vault-wrap` AEAD wrapping material backed by the
  operational vault secret for normal writes
- local `participant/recovery-wrap` AEAD wrapping material
- local `nym:did:key:...` signing and DH material
- local `routing:did:key:...` signing and DH material
- sealed `pseudonym-vault.v1` snapshots
- role-aware participant recovery bundles
- privacy rejection facts for participant recovery-recipient leakage

## Related Capability Data

- `026-pseudonym-vault-and-key-roles-caps.edn`

## Notes

This component is intentionally local-first. The public contracts expose
pseudonymous authorship and routing subjects; the private vault preserves the
secret continuity needed to operate those surfaces without making participant
linkage part of the wire protocol.

## Planned alias control-key recovery {#alias-control-key-recovery}

[P058-024](../../40-proposals/058-contact-catalog.md#federation-contact-alias)
owns lease authority. S026 owns a planned alias-key entry inside the existing
sealed participant recovery bundle. At allocation and rotation offer explicit
inclusion of the fresh key and explain the consequence of losing all copies.
Bind the private entry to its purpose, federation, allocation, generation and
control public key. Keep all alias identifiers and key material inside the
encrypted payload. A mnemonic alone cannot regenerate this random key.

On a clean replacement host, import with the existing bundle factors and
local unlock policy. Derive and check the public key, then independently
verify the witnessed allocation, current membership and eligible lease state
before signing a mutation. An offline import can recover key bytes only.
Exercise same-generation restore during recovery. Repeat with an omitted
key, wrong factors, a backup predating rotation and a reallocated name.
None grants control of the current alias. Import must preserve newer local
key state and cannot roll back a withdrawal or restore a Messaging consent.
Qualify this entry under P058-024 before offering alias backup in the UI.

## Planned Whisper Case-Key Consumer

For [P112-025 r2](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#actions)
review separate purposes and terms before any new signing use.
Reject a replay of an r1 command as permission to influence an
invitation. Bind each [private command](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#suggestion-permissions)
to the original and either invitation or reminder contribution.
Only the allocated purpose accepts a new opt-in. Refuse a purpose
swap, including on withdrawal. Keep the author's reminder request
distinct from a contribution permission. Bind its original terms,
common policy minimum and private recipient without requiring
another nym grant. Neither the
requester's prompt nor a contributor's opt-in authorizes release.
Require exact evidence of scheduled publication and independent
authorization for a new release profile.
Test swaps between these purposes without widening access to
the case key.

**Post-Alpha H design, 2026-12-31.** [P013-COORD-002 r1](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#participation-command)
proposes one closed case-key use, `SetCoordinationParticipation`.
Check the committed case key, authority, original, purpose, scope,
immutable epoch terms digest, request ID, value and horizon.
A successor nym key cannot replace the original case key.
Bind a private predecessor only for opt-in. For withdrawal
derive the exclusive deadline from the earlier of the committed
case end and epoch end. Refuse any other value. While the case
is active, a withdrawal can apply once at any
head strictly before that deadline. Preserve the signed bytes on
retry. Refuse an ADC, succession, join-query or nym-publication
operation in its place. Keep key creation independent
of choice. Loss of local custody cannot withdraw remote consent.
No generic signing route, new recovery copy or activation follows.

[P013-LLR-006](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#case-continuity-key-and-case-bound-succession)
owns the case continuity key commitment, uses and lifetime; S026 owns custody.
Reuse existing host keystore and recovery-bundle mechanisms. Generate one fresh
case key (closed Ed25519 Phase 1 profile), not a global identity or reusable nym
key; commit its public-key digest and authority in the anchor. Refuse missing or
mismatched keys rather than recovering through an issuer mapping.

The key expires no later than the anchor/evidence retention horizon and can be
erased earlier with an erasure fact. Recovery bundles include it only after
explicit opt-in explaining takeover and seizure risks; default bundles omit it.
P013-LLR-006 qualifies creation, key/anchor binding, expiry, deletion and recovery
inclusion/exclusion. LLR-007/008 own succession and ordered case effects; this
note is planned integration, not implementation evidence.

P035-019 freezes the minimum public manifest binding consumed here: certified
nym/profile, exact auxiliary-use tuple, case-key digest, canonical authority
principal and bounded lifetime. Its producer checks equality with the private
signal before a detached receipt. The manifest is not a Vault key export or a
full-body proof. P037 volatile admission-witness keys are independently random
host-owned keys and never enter participant recovery. LLR-006 custody and
opt-in case-key recovery remain unqualified by this admission slice.
The 2026-10-29 P035-019 A–E gate qualifies the synthetic manifest/receipt producer
and historical inspection only. It preserves this separation of volatile witness
custody from participant/case-key recovery; see
`node:docs/audits/ACCEPTANCE-P035-019-2026-10-29.md`.

The LLR-003 P036 custody profile owns separate per-entry payload DEKs, not nym,
participant or case-continuity keys. It reuses XChaCha20-Poly1305 and custody
fencing, stores erasure knowledge in the Memarium journal, and excludes DEKs from
built-in application backup. External backups and volume encryption remain unknown;
simultaneous provider/journal rollback is outside the claim. S026 case-key recovery
and LLR-009 succession retain their independent gates.

The 2026-10-30 independent LLR-003/P041-001 qualification passed for the bounded
custody/current-presenter profiles, with real P015-006 status/closure lifecycle
and synthetic v2 certificates. Exact source pins, isolated consumers, retention
and exclusions are recorded in `node:docs/audits/ACCEPTANCE-PORTABLE-CUSTODY-2026-10-30.md`.
This does not close P015-005, P036 parent scope, LLR-009 or release qualification.

P015-005 v4 separates exact signed scope from the applicant's selection policy.
S026 prepares the same profile-pinned set on uniform issue and renewal. The
operator may select a minimal initial scope. Consent for later ADC issuance
describes the intent and timing disclosed to the council before sending the
request. Protected ADC preparation retains one result for the request, opening
reservations, main manifest and complete audience set under the original
P015-011 horizon.

The custody boundary review separates provider loss from permanent function loss:
explicit replacement preserves old erasure horizons, permits new capture, and
retains proof CAS when only keys were lost. Dedicated owner checkpoints avoid
replaying personal history. Current classification/egress and durable release
facts gate local private reads; detached export remains payload-free. Full custody
backup is the separate P036-005b adapter, not the selected-fact backup.

### Custody boundary requalification (2026-10-30)

Boundary review requalification at clean Node febf8b33 / Orbidocs 6eb1f6b6 passed 593
component tests, one existing ignored case, four cold custody consumers and six isolated
historical cases, scoped Clippy and 16 mutation refusals. Extracted replay and
both-store retrieval agree for bundle
4c2dba4a43c2d6670f3c9397aa5164955d5b216931a96057f9932bc8f1a19600. Dedicated checkpoints,
explicit provider replacement, current operator disclosure/private read, bounded local
observations and independent historical sequences are covered. P036-005b full backup and
publisher/key-destruction liveness remain separate. See
`node:docs/audits/ACCEPTANCE-PORTABLE-CUSTODY-REVIEW-2026-10-30.md`.

The prior dated qualification remains unchanged. This follow-up preserves the
bounded claim and does not close parent P036, P015-005 or LLR-009.


### Case-key custody refinement (2026-11-02)

The LLR-006 owner records prepared/exposed/bound and erase-requested/erased
transitions. Exposed state is durable before releasing a commitment. The provider
uses independent random encryption material without an operationalVaultRoot or
mnemonic recovery slot. Existing issuer keystore and custody-fence mechanics may
be shared; issuer no-export policy remains in its adapter. Case-key recovery is a
separate per-case opt-in projection, omitted by default. Whole-filesystem copies
including provider material are outside revocation guarantees. Tombstones survive
to the original case horizon. Missing keys refuse without replacement generation.
These are design requirements, not qualified runtime status.


### Case continuity custody candidate (LLR-006, 2026-11-02)

The case-key owner is separate from the root-recoverable operational Vault root.
It uses random per-case key material, dedicated owner checkpoints and public
lifecycle facts. Exposed precedes commitment release, author-byte binding precedes
first signed-signal release, and admission remains a separate fact. Managed recovery
omits these keys unless each case opted in; only an already encrypted critical
projection crosses the recovery snapshot. Import preserves the original horizon
and local erasure knowledge and removes the projection before local resealing.
Whole-filesystem snapshots and prior exports are outside that guarantee.

The actual v2 issuer remains P015-005. A disclosed synthetic certificate enters the
host's certified-authoring seam for bounded qualification; this does not finish
LLR-007/008/009. See the LLR-006 custody amendment and Node's separate acceptance.

The daemon reuses S020 for a rotary 60-second expiry sweep, with bounded scope and
key batches. Scheduler suspension or host sleep can delay physical unlink; owned
clock checks still forbid key use at the absolute horizon. Only completed removal
produces an erasure fact. This is managed-key lifecycle, not media sanitization.

LLR-006's bounded custody/composition gate passed on 2026-11-02; see its tracker
and `node:docs/audits/ACCEPTANCE-CASE-CUSTODY-2026-11-02.md`. This post-MVP result
uses synthetic v2 certificates at the certified-authoring seam and does not
qualify P015-005, ordered case history, current authority or transport.


### Accounted case recovery boundary (2026-11-02)

Managed Vault recovery defaults to `case-keys/policy: account`: optional case keys
never make an otherwise authentic nym snapshot expire. Its closed local result
accounts for included/imported/restored/present, expired, locally erased or lost
keys, and reports component integrity/provider failures. Explicit `require`
withholds incomplete output. Busy is bounded retryable refusal without a partial
bundle. Component-only retry requires the existing participant and does not
reseal nyms. Require is an output gate, not a distributed rollback promise.

New inner projections use a role-derived HKDF key and sealed.v2; exact sealed.v1
has read-only recovery support. Independent host audit reports failure even when
the provider cannot open; unavailable audit is explicit. Checkpoint repair bounds
replay, not cumulative storage: old generations remain until storage gains a
reviewed GC operation. An exposed digest can have escaped a preview, so preview
expiry alone does not authorize abandonment of its key.


The corrected recovery/succession boundaries passed separate pure and custody
gates on clean Node `57c40263` / Orbidocs `ce27aa02`: 278 and 376 scoped Rust tests,
two cold OS-denied consumers for custody, and equivalent extracted qualification.
See `node:docs/audits/ACCEPTANCE-SUCCESSION-CUSTODY-REVIEW-2026-11-02.md`.
This does not qualify the deferred successor caller or accepted/current case history.


### Adopted source workflow boundary (2026-11-05)

The daemon's explicit finite source role now leases the existing S026 operational
root per call for separately scoped encrypted case-workflow metadata and short
requester keys. Its host-owned operator API enforces session, active operator,
Schema Gate and current disclosure/private-route checks; AD remains the sole
transport retry owner. It accepts already signed native controls and persists
exact prepared packets and signature-checked results. Component tests use actual
Vault/P035/P037 with full/detached anchors and explicit authority/relay-ingress
fixtures. Complete case-key/successor signing composition, private source audience
delivery and independent cold/transport gates remain pending. This does
not add a recovery slot for case continuity keys or widen S026 hard-MVP closure.

The explicit native case recipient now supports a protected owned-nym audience.
Its configuration locates an existing custody profile/operation/principal, while
the current active local Vault independently proves key possession. The narrow
port opens only bounded PEX presentations, with framing before Vault access,
current key checks around AEAD/parsing and owned-clock checks after I/O. It reuses
the existing persisted key-use watermark and Ed25519-to-X25519 mechanism, without
exporting keys, accepting arbitrary DH requests or adding recovery slots. Read
possession does not require a current publication certificate and does not grant
case permission. Actual Vault and native recipient-owner component probes retain
explicit synthetic-certificate/delivered-frame limits; source audience workflows,
host signing composition and cold/transport qualification remain separate.


The source workflow's one-way audience owner now keeps exact prepared PEX packets
and encrypted accepted/status proof holds in that same finite Store, without
requester keys or return grants. It binds a verified exact presentation and reader
policy before sealing, and requires a current finite material-disclosure lease
before preparation/handoff. Receipt of transport custody remains historical data,
not recipient success or case permission. Full/detached, carried/referenced and
node/nym component composition uses the actual recipient decision; native
audience API and the real material-owner egress lease are now adopted as described
below, while independent transport/cold gates remain pending. This adds no Vault recovery slot or hard-MVP claim.


The native source's optional audience declaration binds independent trust and an
explicit node/nym end recipient to a one-way relay circuit. A transport-node
identity never stands in for a nym audience key. Finite canonical targets and
unique recipient/family choices are configuration prerequisites, not source API,
disclosure or current-case authority. The S026 workflow and Memarium disclosure
owner retain their separate decisions. The native operator API now adopts the
one-way source owner through audience-begin/prepare/handoff/read and the current
real Memarium disclosure lease. Exact nested presentation bytes and reader policy
freeze before sealing; saved replay avoids new resolution or resealing. Live
classification withdrawal and original material horizons can refuse new handoff
without hiding historical local custody facts. Actual native component coverage
uses Vault/Memarium/P035/P037/AD enqueue and a durable receiver, with explicit
authority/relay-ingress and receiver-key fixtures. Full host signing, native
private transport and OS-isolated acceptance remain open. This changes no
recovery policy, hard-MVP scope or tracker closure.


The native source operator API now adopts S026's existing owned-nym status-read
port. A closed custody selector locates an existing profile, certification and
principal; no secret or request clock crosses the route. The workflow freezes
its unsigned intent and reader/audience hint before the Vault-owned signature.
The authority still proves membership independently. Exact committed replay needs
no new nym key lease; this is separate from publication eligibility. Actual Vault
mint, native signing and AD enqueue have component coverage with synthetic
council discovery. Private status-response transport and registration/successor
signing composition remain separate unfinished LLR gates.


The explicit source role may now also adopt a separately configured recipient.
Requester responses stay with the source workflow; audience presentations go to
CaseKnowledge under independent trust, key possession and effect checks. The
existing S026 nym lease is installed in both adapters without exporting a key or
combining their stores. Owned-node and owned-nym recipients are explicit choices;
configuration is not proof of possession. Combined route/classification/custody
limits remain bounded. Actual dual-store startup and protected nym receipt through
the paired sink have component coverage, with explicit authority/ingress fixtures.
Native private transport, full signing composition and cold gates remain open;
S026 recovery and hard-MVP claims are unchanged.


### Existing-nym use lifecycle (2026-11-06)

Using an already owned nym is distinct from progressing its finite certificate
issuance workflow. Audience possession/opening, successor PoP, status-read proofs
and ordinary authoring must retain an observed-time floor without spending an
issuance checkpoint for every use. The protected host shares the custody-fence
clock law, preserves the legacy time floor and checks the actual active key and
current participant selection. The separate public fence is not another secret
store, an issuance fact, or current permission. Losing an established fence
refuses use rather than resetting time; whole-provider restoration remains beyond
the local rollback guarantee.

The same-S026 audience path now has a whole native operator component vector for
full/detached and carried/referenced presentation, real owned mint/recovery,
Memarium capture and local begin/prepare/handoff. Its one durable reception
survives restart without an extra AD delivery. Initial P035/authority/certificate
material is explicitly fixture-based. Independent ordinary-process cold/private
qualification, external end acknowledgement and the remaining LLR gates stay
open; no task or hard-MVP status changes here.


Native source workflow withdrawal now leaves its previously adopted physical
SQLite owner in the host's bounded retention catalog. The same mechanism serves
authority and receiver stores, using original exact holds/horizons and external
fences without a Vault key, signer, transport or a second domain fold. Unknown
history remains protected; optional locator failure does not turn into fresh
state or block unrelated recovery. Physical empty retirement keeps the outside
clock/revision fence. See `node:whisper-case-service/README.md` for implementation
bounds and reachability limits. This is retention component progress, not an
independent private-delivery/cold qualification or a hard-MVP status change.


### Ordered-case runtime qualification, 2026-11-07

The actual S026 source workflow now qualifies B/C owned-nym signing and local-coheld reception through the same verifier as external relayed PEX. Local delivery requires current same-participant key possession; another local participant refuses without fallback. Independent key-use time fencing does not consume issuance revisions. Scoped source/audience retention includes inactive-owner maintenance. P015-011 separately tracks the pre-existing recoverably sealed authoring replay journal; this gate claims no global source-payload erasure.
See `node:docs/audits/ACCEPTANCE-LLR007-LLR008-PEX001-2026-11-07.md` and `node:docs/evidence/portable-admission/2026-11-07-case-continuity-qualified`. Earlier staged pending claims are superseded only for this bounded profile.

The subsequent review in
`node:docs/audits/REVIEW-LLR007-LLR008-PEX001-2026-11-07.md` qualified the operator's continuity-key closure through S026, private PEX and the
same durable authority. Closure does not require the current successor's signature
or predecessor CAS; exact saved requests replay without another signature. It
preserves the historical successor while preventing further case continuation.
Closing the case before erasing its local key is the recommended order: local
key erasure cannot disable a copied key. P013-LLR-011 now has a separately
qualified offline ADC authority-owner component, with a default-disabled domain
verifier. This does not enable source ADC custody or ADC-005 release execution;
see `node:whisper-case-service/ADC.md`. Observer-load qualification remains
P013-PEX-002.

### Finite authoring buffer contract (P015-011, 2026-11-16)

The [accepted P015-011 contract](orbidocs:doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/authoring-output-retention.md)
limits the protected authoring retry buffer and adopts existing local full-record
inspection under current operator/Vault authority. The owner confirms capture
without opening payload; detached private bytes remain outside this adoption.
Read-private audit is not a confidentiality barrier against authorized local
full-record inspection. The bounded P015-011 runtime passed loose/extracted and
fresh both-store qualification at Node `c15ec3e13`. The accepted identity-bound
replica exception proves isolated integrity/extraction, with primary retirement
blocked until additive full isolated adoption; qualifier filesystem hermeticity
is not claimed. Final software gates, review, owned-cache cleanup and fresh
qualification after cleanup passed; the full-record task/capability is done as
of 2026-11-17. Private detached readback remains a separate extension.
See `node:docs/evidence/matrix-opaque-envelope/2026-11-16-authoring-retention/README.md`.

## Participant mandate custody (DOK-11 candidate)

For [P015-018](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#custody)
resolve P's operational root under the current P007 session lease.
Use P's signing role only for the exact possession request. Protect the
fresh delegate separately in the proxy-key wrap domain. Its only uses
are proof of possession and signing eligible children after approval.
No independent persistent unlock or shared operator cache. Recheck the
same lease after opening and at effect. Keep other sessions locked.
Preserve any additional factor during rotation and invalidate stale
bindings. Exercise BM02, BM04, BM07 and BM08 including two enrollments,
step-up failure, rotation, restart, restore and erasure. The nym export
marker does not prove continuity of this key or its receipts.

## Publication across epochs (DOK-01 r1) {#publication-across-epochs-dok-01-candidate}

For [EC04 and EC07](../../40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#acceptance)
bind signing to the reviewed candidate, exact grant, epoch and
current participant authority. Refuse a stale selection after a
session or source change. Use separate epoch credentials and keep
case continuity keys within their original mandate. Possession
of a case key cannot restore a retired source, identify its
successor or authorize a publication.

## Source operations (DOK-07 candidate)

Under [P015-021](../../40-proposals/015-nym-certificates-and-renewal-baseline/source-withdrawal-and-replacement.md#authority)
separate the participant's withdrawal decision from selection
of a signing key. Losing the nym key can leave an independently
authenticated right to stop the old source. A recovered session
alone proves no such right. Reject a stale preview after renewal.
Recover the exact stop target even after ticket expiry while
influence remains. Never prolong a ticket for that purpose.
Distinguish private approval from the issuer's durable write.
Apply the [last-cut guard](../../40-proposals/015-nym-certificates-and-renewal-baseline/source-withdrawal-and-replacement.md#last-stop).
A late block or an unanswered request proves no exclusion.
In Alpha reject a combined replacement. After proved withdrawal
and drain require fresh approval to continue. Use SW02, SW04,
SW05 and SW08 to check substitution, uncertainty and recovery.

## Independent release authority in H (review only, 2027-01-01)

For [P015-017](../../40-proposals/015-nym-certificates-and-renewal-baseline/independent-release-authority.md#uses)
distinguish the opening authorization from a later exact case
confirmation. Check the named custodian's approved payload and
opening without exposing an author key to the executor. Preserve
withdrawal even when a new publication would be refused. The
case authority assigns order on acceptance. A saved signature
cannot establish effective withdrawal. Enforce the original
erasure limits on private preparations and restores.
An accepted condition belongs to the case authority. A Vault
retry cannot recreate it or enlarge a signing use. Neither the
existing ADC author-control service nor its historical evidence
authorizes a new signing operation.

## ADC source transfer boundary (2026-11-18)

The post-MVP ADC continuation uses the existing protected source and author
workflow owners. An explicit local reference-only transfer resolves actual
participant/Vault/certificate and adopted source status, then retains complete
M/M_A plus approved payload/opening in one fenced encrypted S026 update. Saved
source-operation binding controls replay; no private-material read endpoint,
new key authority or release permission is introduced. Source and target keep
separate fences and finite lifecycles. Native key-horizon holds, egress and full
runtime qualification remain open in P013 ADC-001/003/004/005. The hard-MVP status
above and all historical qualifications keep their existing scope.

### ADC author-control signing component (2026-11-18)

The existing finite case continuity owner now signs amendment, withdrawal and
confirmation through the closed `PreparedAdcAuthorRequest`. It admits no raw
preimage or executor operation, and requires the exact bound original anchor,
owned key and case horizon before its fenced signing fact. Current case consent
and ordering remain with S028; source certificate renewal and counting do not
participate. This service component does not qualify a new host route, a hold on
the authority's key or any ADC-005 runtime cell. Existing qualification remains
unchanged. See `node:case-key-service/README.md` and the
[ADC continuation](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#adc-execution-continuation).

### ADC source author-control workflow (2026-11-18 development)

The v1/v2 local operator workflow now consumes the closed author signing operation
through actual bound S026 custody. It freezes unsigned input before key use,
retains exact prepared outputs, verifies the corresponding ordered acceptance,
and checks custody again at handoff. No new source certificate, live count,
executor authority or transport retry owner is introduced. This component is
separate from the full ADC-005 custody/runtime matrix and all historical gates.
See `node:whisper-case-service/ADC.md` and `node:daemon/docs/RELAY-DELIVERY.md`.

### Exact-use protected source acceptance (2026-11-22)

The scoped P015-005-ADC campaign joins real v4 exact-use issuance on native
macOS custody to S026's single prepared source set. The V4 applicant binds the
reviewed uniform grant or minimal consent. The prepared set binds `M` and the
complete `M_A` inventory to the same signed source, exact openings and original
horizon. A separate isolated recipient verified the selected audience proof
after the local WSS/INAC handoff. The grant-only notice path proves no new content
admission. See `node:docs/evidence/portable-admission/2026-11-22-exact-use-qualified/README.md`. The ADC release tracker governs broader runtime.

### Qualified ADC source consent (2026-11-23)

The source gate exercises exact-use issuance and the complete protected
S026 consent through ordinary preparation and signing. The withheld and
held profiles bind the same approved original to the signed audience
manifests. Independent custody readback after restart verifies exact bytes
under the admitted profile. See `node:docs/evidence/private-case-continuity/2026-11-23-adc-source-consent/README.md` for ownership and scope.
