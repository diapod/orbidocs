# Pod Identity and Tenancy Model

Based on:
- `doc/project/40-proposals/006-pod-access-layer-for-thin-clients.md`
- `doc/project/20-memos/pod-backed-thin-clients.md`
- `doc/normative/50-constitutional-ops/pl/ROOT-IDENTITY-AND-NYMS.pl.md`

## Status

Proposed (Draft)

## Date

2026-03-21

## Executive Summary

This proposal defines the minimum identity model needed once Orbiplex extends
beyond the MVP and supports `pod`-backed users who participate through thin
clients hosted by a serving node.

It is not a prerequisite of the networking MVP. Proposal `014` now treats the
first useful Node as a one-operator-participant system with explicit role split
between `node-id` and `participant-id`, while `pod-user-id` remains an additive
later identity layer rather than a day-one baseline requirement.

The key decision is simple:

1. hosted-user identity must be distinct from serving-node identity,
2. client/device identity must be distinct from hosted-user identity,
3. responsibility, reputation, and sanctions must attach to different layers,
4. migration and anti-Sybil controls must preserve continuity without collapsing all
   hosted users into the operator or all devices into independent persons.

## Context and Problem Statement

The existing identity model already distinguishes:

- `root-identity`,
- `anchor-identity`,
- `node-id`,
- `nym`,
- `station-id` / delegated station.

That model is enough when a node is primarily an operator-controlled participant with
delegated devices.

The `pod` model changes the picture. A serving node may now host multiple human users
who are neither the node operator nor merely one more device of the operator. If the
system does not name that layer explicitly, several pathologies follow:

- hosted-user reputation collapses into operator reputation,
- multiple hosted users of one node look like one actor,
- one user's multiple devices look like many actors,
- device compromise is over-escalated to the entire user or host,
- migration between `pod` hosts breaks participation continuity,
- anti-Sybil logic either becomes too weak or punishes legitimate multi-user hosting.

## Goals

- Introduce a first-class hosted-user identity layer for `pod`.
- Preserve separation between host responsibility and user participation.
- Preserve separation between user identity and device/session identity.
- Keep continuity compatible with the existing `root / anchor / node / nym / station`
  model.
- Define where reputation, policy, and sanctions should attach by default.
- Make room for both local-only and federated portability profiles.

## Non-Goals

- This proposal does not define full UI flows for identity recovery.
- This proposal does not mandate one global attestation regime for all federations.
- This proposal does not define every schema field needed for implementation.
- This proposal does not itself define compensation or billing for hosting.

## Decision

Once Orbiplex introduces hosted multi-user participation, it should adopt a layered
identity model for `pod` participation with at least
the following distinct identities:

1. `node-id` - the serving infrastructure actor,
2. `pod-user-id` - the hosted human participant,
3. `client-instance-id` - the concrete client/device/session endpoint,
4. optional `nym` - the public-facing pseudonymous presentation layer.

`pod-user-id` MUST NOT be treated as merely a local operator-owned account.
`client-instance-id` MUST NOT be treated as an independent participant by default.

## Proposed Model

### 1. Identity stack

The recommended stack is:

- `root-identity` or other deep continuity source, where available,
- `anchor-identity`, where continuity is portable and attestable,
- `node-id` for the serving node,
- `pod-user-id` for the hosted user,
- `client-instance-id` for each concrete app install / device / session lineage,
- optional public `nym` mapped to either `pod-user-id` or a scoped participation role.

Not every federation must expose or require all layers, but the semantics must remain
separable.

### 2. `pod-user-id`

`pod-user-id` is the key addition in this proposal.

It identifies a hosted participant across:

- multiple client instances,
- reconnects,
- policy decisions,
- user-scoped exports,
- migration to another `pod` host or fuller participation profile.

At minimum, `pod-user-id` should have:

- stable identifier semantics,
- host-local continuity,
- exportability,
- revocation / suspension state,
- optional linkage to stronger identity roots.

The baseline preserves pseudonymous operation. `pod-user-id` becomes mappable to
`anchor-identity` only when a stronger federation profile explicitly selects that
accountability mode.

Device authorization for a hosted user MUST require the hosted user's own key
material, not only the serving node's key. Otherwise `pod-user-id` collapses into
a host-owned sub-identity of the operator instead of remaining a distinct
participant layer.

That requirement does not imply widening the transport handshake. The healthier
layering is:

- node-scoped session establishment first,
- hosted-user or participant authorization later over that encrypted channel.

In other words, a future `pod` implementation should prefer a participant-scoped
bind artifact such as `participant-session.v1` or `participant-bind.v1`, carried
over the live `node↔node` session, instead of embedding hosted-user identity into
`peer-handshake.v1`.

The first schema seed for that later bind layer now lives in:

- `doc/schemas/participant-bind.v1.schema.json`

The first concrete consumer of that bind should live in the pod access layer as:

- `doc/schemas/client-instance-attachment.v1.schema.json`

The next minimal lifecycle companion should be:

- `doc/schemas/client-instance-detachment.v1.schema.json`

The first recovery-oriented companion should then be:

- `doc/schemas/client-instance-recovery.v1.schema.json`

### 3. `client-instance-id`

`client-instance-id` identifies the concrete endpoint used by a hosted user.

It exists for:

- session management,
- local-device trust decisions,
- anomaly detection,
- device compromise handling,
- per-device revocation,
- bounded forensic analysis.

Default rule:
- many `client-instance-id` values under one `pod-user-id` do not create many votes,
  many reputations, or many independent persons.

This follows the same structural logic as `station-id` under an existing `node-id`.

The first detach artifact should therefore terminate or invalidate one concrete
`client-instance-id` without automatically escalating to `pod-user-id` or `node-id`.

The first recovery artifact should likewise restore one concrete client path
without silently rewriting the higher responsibility layers.

### 4. Responsibility boundaries

By default:

- `node-id` carries hosting responsibility,
- `pod-user-id` carries participation responsibility,
- `client-instance-id` carries endpoint responsibility.

Examples:

- abusive data retention by the host is a `node-id` / operator problem,
- repeated harmful participation by a hosted user is primarily a `pod-user-id`
  problem,
- stolen phone or session token is initially a `client-instance-id` incident.

Escalation across layers is allowed, but not automatic. The system should move upward
only on evidence of broader compromise or broader abuse.

### 5. Reputation attachment

Default reputation behavior should be:

- hosting reputation attaches to `node-id`,
- user participation reputation attaches to `pod-user-id`,
- device trust signals attach to `client-instance-id` but do not become public
  reputation by default.

Reputation transfer across pod hosts is never automatic in the baseline. It requires
review or an explicit import policy so that migration preserves continuity without
turning hosting history into an ambient trust grant.

This prevents two opposite errors:

- punishing every hosted user for operator failure,
- letting one operator multiply influence by hosting many pseudonymous users with no
  aggregation logic.

### 6. Public presentation and pseudonymy

A hosted user may need one or more public-facing pseudonyms.

The baseline rule should be:

- public rooms and protocol events may show `nym` rather than `pod-user-id`,
- one `pod-user-id` may hold multiple scoped public `nym`s at once,
- the serving node must still maintain a procedural mapping from that public face to
  the hosted identity,
- federations may restrict how many simultaneously active public `nym`s one hosted
  user may maintain in sensitive roles.

Scopes are the accountability boundary. This keeps public participation workable
without losing internal accountability.

### 7. Portability profiles

Federations should be able to support at least two portability models:

#### Host-local portability

`pod-user-id` is stable only inside one serving node, but export can mint a migration
bundle for another host.

#### Federated portability

`pod-user-id` is tied to a portable continuity layer, such as an `anchor-identity` or
federation-recognized delegated continuity record, allowing migration without semantic
rebirth.

The second model is stronger, but the first is still useful as long as migration does
not become hidden lock-in.

### 8. Anti-Sybil and aggregation

The system must not assume that many hosted users on one node are always one person,
but it also must not assume they are always independent.

Therefore anti-Sybil logic should be able to consider:

- shared host,
- shared attestation source,
- suspiciously coupled device behavior,
- coordinated creation and voting patterns,
- shared continuity roots where visible to authorized procedure.

This should produce bounded aggregation or additional review, not blanket identity
collapse.

### 9. Minimal contract sketch

```json
{
  "serving-node/id": "node:pl-wro-7f3c",
  "pod-user/id": "pod-user:did:key:z6MkhaXgBZDvotDkL5257faiztiGiC2QtKLGpbnnEGta2doK",
  "client-instance/id": "client:ios-a13-82d1",
  "public-nym/id": "nym:amber-river",
  "anchor-identity/ref": null,
  "hosted-tenancy/scope": ["chat", "memory:private", "swarm:participate"],
  "reputation/subject": "pod-user/id",
  "device-trust/subject": "client-instance/id",
  "host-responsibility/subject": "serving-node/id"
}
```

These exact fields may change, but the semantic split should remain.

## Trade-offs

1. Cleaner accountability vs more identity complexity:
   - Benefit: responsibility and sanctions become much more precise.
   - Cost: more identifiers and more mapping logic.
2. Portability vs privacy minimization:
   - Benefit: users can migrate and preserve continuity.
   - Cost: stronger continuity can also increase correlation risk.
3. Anti-Sybil rigor vs hosted-user accessibility:
   - Benefit: harder to farm influence through cheap clients.
   - Cost: some legitimate hosted-user setups may face additional review.

## Failure Modes and Mitigations

### 1. Hosted-user collapse into operator identity

Failure:
- every action of a hosted user is treated as if the node operator personally did it.

Mitigation:
- mandatory `pod-user-id` layer,
- separate reputation and sanction semantics,
- explicit host-vs-user trace fields.

### 2. Device multiplication as fake pluralism

Failure:
- one hosted user opens many clients and appears as many independent voices.

Mitigation:
- `client-instance-id` subordinate to `pod-user-id`,
- aggregation of influence at `pod-user-id`,
- anomaly review for suspicious device fan-out.

### 3. Host hides hosted-user portability

Failure:
- user cannot leave without losing continuity.

Mitigation:
- migration bundle or portable continuity contract,
- explicit export requirement,
- policy-level prohibition on opaque host-only tenancy.

### 4. Over-escalation from device compromise

Failure:
- one stolen phone destroys the whole hosted identity or entire node.

Mitigation:
- device-level revocation first,
- layered escalation only on evidence,
- session and device trace separation.

Device/session restrictions, rate limits, and attachment revocation are the
sanctions allowed at `client-instance-id` level. Broader reputation sanctions attach
to `pod-user-id` or a higher subject, not to the device identifier.

## Open Questions

No unresolved questions remain for this proposal slice. The decisions below
record the approved defaults.

Resolved 2026-07-04:

1. `pod-user-id` is mappable to `anchor-identity` only in stronger federation
   profiles. The baseline preserves pseudonymous operation unless a stronger
   accountability profile is explicitly selected.
2. One `pod-user-id` may hold multiple scoped public `nym`s at once. The scopes
   are the accountability boundary and must remain visible in the relevant
   artifacts.
3. Reputation transfer across `pod` hosts is allowed only through review or an
   explicit import policy. There is no automatic cross-host reputation transfer
   in the baseline.
4. Device/session restrictions, rate limits, and attachment revocation are the
   sanctions allowed at `client-instance-id` level only. Broader reputation
   sanctions must attach to the appropriate higher subject.
5. Other swarm participants may see only a minimal continuity attestation for a
   `pod-user-id`, without host history. This preserves useful continuity while
   avoiding routine migration or hosting disclosure.

## Local ownership and role selection

P007-LP-001 defines an installation-local identity boundary. The owner is
Identity with S026 for secret custody. This is the contract gate. Switching a
host to this model requires P007-LP-002. The original MVP retains its declared
single-participant model. P034 still owns network operator consent, P024 owns
session admission and P095 owns presentation. Selecting a local role neither
binds a participant to the network nor grants a capability.

### Enrollment and life cycle

An admitted local management operation selects create or import. Require
proof of control of the new signing identity and explicit enrollment of a
participant credential. Generate through the existing seed owner or import
through the existing validated seed path. Reject conflicting identities,
credentials or partition assignments before writing. Retrying the same
enrollment operation recovers its existing outcome. Never issue another key
or return a stored mnemonic on retry. Import of an existing identity goes
through recovery with its own proof. It cannot change an owner or role.

| Local transition | Preconditions and outcome |
| --- | --- |
| Provision | Reserve owner capacity, create an opaque random partition and stage protected key custody. Publish an inactive enrollment only after its resources agree. Recover an incomplete attempt under the same reservation or quarantine it. |
| Activate | Require current enrollment, custody and credential proof. Mint a new activation generation. Only now may P024 admit a session for this subject. |
| Deactivate | Revoke that subject's generation, leases, pending authorities and sessions. Remove its operator role in the same decision if selected. Keep other subjects current. |
| Select or clear O | Require an explicit authorized role decision under the installation management authority and current role generation. The target must be active. Revoke the old role witness even when returning to the same person later. The previous operator retains only separately authorized participant access. |
| Remove | Deactivate first. Refuse while recovery, holds or unresolved dependent work require custody. Respect each owner's retirement policy, keep a non-reusable partition reservation while referenced and never recycle old bindings. |

The manager is independent of the selected O. Preserve the existing admitted
control boundary for local management. It does not let O act as P or Q.
Serialize selection, revocation and owner commit checks. A decision invalidates
dependent work before the new binding becomes observable. Rejection has no
effect. Reopening or restoring issues fresh live witnesses. Metadata changes
and enrollment of unrelated subjects preserve current witnesses.

Each participant owns their credential enrollment and session namespace,
S026 signing and agreement roles, Vault, unlock leases, cache, nym applicant
and authoring stores with separate fences, recovery and recipient bindings.
Map the participant to an installation-local random partition of at least
128 bits. The mapping is private. No partition identifier confers authority.
One role change cannot transfer operations, past consent, an address, inbox,
draft, notification, recovery checkpoint or an operator-only legacy row.
Local resources already bound to O remain with that subject. Rows without
provable attribution stay restricted to the legacy adapter under the original
verified binding. A new role holder cannot inherit that binding.

Require a finite installation enrollment quota before provisioning and
reserve the complete per-owner budget before admitting a new partition.
Reject over-quota provisioning before creating keys. Charge each participant
independently for storage, leases, queues and work. P015-011 limits apply
per partition, including reserved tombstones and locators. P013 private
memory has its own class and quota. Expose only the caller's resource
outcome. Bound and rotate S020 work between owners and isolate failures.

### Queued work across owner changes

For participant-owned named Whisper publications, freeze the original
subject, its opaque partition and the revision of that subject's
activation in the protected local intent before queueing.
Authenticate the installation, producer and exact effect
with that binding. Keep all three private coordinates out of transport,
public records, logs and UI. A partition or activation reference confers
no permission. Replacing the sealed binding cannot reuse an existing
effect row.

On restart verify the directory head, the same active enrollment and
its partition fence. Obtain a fresh live witness. Recheck that witness
and the producer's current authorization at the effect boundary. A
selection change or unrelated enrollment leaves this participant's
activation unchanged. Deactivation followed by activation of the same
subject starts a different generation even across process restarts.
Neither event transfers consent to a successor.

A missing activation coordinate leaves ordinary legacy reads available
under their existing rules. It cannot establish continuity for queued
work. Never backfill it from the current revision or selected operator.
A new activation can support new intents only. Keep the original
single-owner route restricted to its own independently attributed
reader and exact effect. Reject a roster supplied to that route even if
its selected operator happens to match the subject.

### Participant Vault lease in an explicit installation

The supervisor admits interactive unlock separately from login and from
each operation permission. Apply P095 interactive attempt controls before
verification. Recheck the live P024 source, session, activation, directory
head and independently granted deadline after opening the protected roles.
The supervisor supplies the resolved participant key unlock lifetime. Use
the earliest of the session end, unlock permission end and this lifetime
measured from the start of verification. Check both wall time and elapsed
time. A lost time basis or rollback invalidates cached unlocks.

Keep one volatile lease per authenticated session inside its owner's quota.
A second session of the same subject starts locked. Keep the protected root
inside the custody boundary. Never derive authority from a cached root, an
opaque handle, an operator selection or a browser lock indicator. Only
successful explicit unlock replaces the session's lease. A failed attempt
cannot extend it. Observation, list, return and maintenance never renew it.
Require the same live lease generation through the effect and protected
return. Lock and subsequent unlock cannot revive a previous result.

Session lock and logout work without access to the clock or key files.
Deactivation invalidates all of that subject's leases. Source replacement
and restart drop the corresponding sessions. Ensure idle keys are evicted
during scheduled maintenance and check expiry synchronously at every use.
A lock change alone preserves independently authorized limited pages and
stop forms. Keep those permissions separate from any unlocked view.
This private supervisor contract adds no public unlock endpoint.

### Local operator lookup v1

The host-only `local-operator-role.v1` port returns the declared model,
the current role selection and a live, opaque equality witness. It never
exports a directory, participant count, global revision or signing material.
It uses this closed decision table. A role lookup cannot authenticate a session.

| Authoritative inputs | Lookup | Restricted adapter |
| --- | --- | --- |
| Declared legacy model, no activation, exactly one recorded local participant | `legacy-sole` with that subject | Require a live session for that same subject. |
| Declared legacy model, zero or multiple participants | `unassigned` | No automatic choice. Preserve initial setup separately. |
| Activated explicit model, current active role | `explicit` with the selected subject | Compare the session subject and recheck both session and role witnesses immediately before use and release. |
| Activated explicit model, valid decision clearing O | `unassigned` | No fallback, even with one remaining participant. |
| Unavailable, pending, corrupt or inconsistent activation, role or custody | `role-unavailable` | Withhold dependent capabilities and require owner reconciliation. |

For a different authenticated subject the restricted P095-013b path returns
`independent-participant-not-supported`. Do not substitute O. The independent
path has its own P024 admission. A valid role decision persists across
restart. A session, witness or form from before restart cannot be replayed.

### Activation and recovery

Freeze a single writer over an installation-bound versioned directory with
an independent monotone activation marker. The marker distinguishes a declared
legacy installation, a pending transition and a committed explicit head.
A missing file is never sufficient evidence of legacy status. Bind the head
to the installation, revision and complete directory digest. Check the same
head on startup, restore, import, offline signing and background work.
Participant creation and metadata facts alone cannot reconstruct an explicit
role.

Before migration, quiesce writes and inventory the identity facts, credential,
owner stores and custody paths. For a verified sole O, preserve the original
owner and work in place and obtain explicit confirmation of the initial role.
For ambiguous attribution stop and require an operator decision. A fresh
installation may start with no role. Seal the mapping, prepare a pending
marker, commit the directory and promote the marker before enabling explicit
access. Recover an exact committed head matching pending. A mismatch or
missing authority closes dependent access. Never promote a guess.

Rollback before activation requires proof that no explicit owner state became
visible. After activation refuse a legacy-only reader, replay of an older
directory or restore missing the independent marker. Reconcile from a
verified matching owner backup or re-enroll under explicit management without
transferring history. A simultaneous rollback of all copies and independent
witnesses is outside local detection. Require external continuity evidence or
a new installation for such a restore. The one-operator recovery profile must
refuse explicit installations until it can preserve all owners.

#### Fresh installation custody

For a fresh, unassigned installation the admitted manager may supply
independent local file custody on separately protected storage. Require
exclusive control over empty, private, disjoint profile and management
roots, trusted parents and an independently retained installation
identifier. Exclude both the profile and its activation witness from
the management root and vice versa. A directory sealing key is sensitive
management material. Restrict its storage and recovery separately from
profile data. Mode bits alone do not provide encryption at rest.

Reserve activation before persisting new custody. Verify the persisted
key before enabling the directory. Reopen only under existing custody
and the original identifier. Missing custody, inconsistent roots or an
incomplete installation require recovery. The caller cannot switch to a
legacy reader, mint a replacement key on open or infer a new operator.
This fresh setup grants no session and conveys no permission to export
participant material.

At supervised launch keep one exclusive participant owner for both the
directory and its independent activation witness. After stopped management
ends, the daemon and each admitted native service hold independent shared
writer leases on the same profile. A writer lease grants no participant
access. Retain the owner locks throughout the transition and recheck the
profile identity, recovery marker, custody and both activation halves
before startup. Do not rely on an atomic lock conversion. An interrupted
transition cannot authorize a legacy reader. Require all writers to drain
before management or recovery can acquire exclusive profile access.

#### Verification of a restored participant image

Only the installation manager may select a stopped, known-good source.
Retain an authenticated, current pin of the entire participant directory
separately from that image. Bind the installation and the sealed roster
to all relative names, kinds, file lengths and contents. Include inactive
and retired enrollments, partition mappings, owner locks, databases,
SQLite sidecars and fences. An attributed original operator may still
own its separate pre-migration stores. Never infer a new partition for it.
Refuse unfinished enrollments, missing enrolled work stores, aliases,
links, special files and changes during the scan.

Keep all writers stopped through capture or replacement. Before reopening
a replacement, compare the complete restored image with the manager's
expected pin under the exclusive profile lease, before owner recovery
can create files. Verify the independent activation witness, original
directory custody and exact image again before returning the installation.
A mismatch withholds launch. Use the same lease for the handoff to runtime.
Re-establish each participant's live permissions separately.

This check proves equality to one admitted image. It cannot establish
that the manager selected the latest point, repair a corrupt source or
cover any resources outside that directory. A manager must invalidate the
point before further writes or demonstrate independent continuity since
capture. Never accept a pin from the restored image as its own evidence.
The pin is private management data. It grants no export, login, signing
or delivery authority. The single-operator recovery tool still refuses
this profile.

#### Recovery coverage of a participant Vault

Keep the recovery marker with its own enrollment. A positive supervisor
witness is necessary but insufficient for a stored nym. Require a current
marker of the supported schema with the same participant ID, Vault ID and
canonical digest of the installed ciphertext. Check the latest pointer
against the immutable snapshot under that enrollment. A credential, lease
or marker from a different owner cannot supply this evidence. A missing
or stale marker gives no coverage. A malformed store requires owner repair.

Only an independent initial-state witness permits first creation. An
existing marker contradicts a claim that the Vault has never existed.
Export and key use remain separate decisions. A verified marker records
an export outcome. It cannot prove the continued availability of a backup
or demonstrate a successful restore. A supervisor must pin this generation
under the single writer and invalidate it on any custody transition.

The private supervisor may observe the digest and coverage of an existing
head under the same live session and unlock window. Check both stored
copies and open the Vault for that enrollment. Recheck the window before
returning the observation. Keep it outside participant command data.
Absence and a failed observation confer no initial-state authority.

An enrolled nym checkpoint requires its own live supervisor permission,
a bound session and an unchanged Vault lease. Pin the exact subject, Vault
head and private destination. Require the recovery factor to open the
same Vault independently. Only the nym-only projection is admitted here.
Seal it under the P059 recovery role. Reopen the persisted copy, compare
its generation and contents, then check authority and the installed head
again before marking coverage. On retry verify the existing copy without
replacing it. A failed or interrupted readback cannot establish coverage.
The initial seed, case custody, full installation backup and restore
have separate owners and evidence.

### Selection inventory and downstream owners

This is the migration inventory for Node `7a66135e1`. Paths below are
relative to `daemon/src` except the identity crate. Re-scan before activation.
The shared adapters `operator_participant`, `operator_authority_snapshot`,
`operator_participant_required`, `operator_participant_snapshot` and
`operator_caller_binding` must consume the same role projection. Callers
holding a derived binding must invalidate it on role loss.

| Selection or derived binding | Adapter and responsibility |
| --- | --- |
| `identity/src/lib.rs`, `identity_host.rs`, `identity_host/local_participant.rs`, `state_checkpoint.rs`, `endpoint_routes/identity.rs`, `sensorium_acceptance/init.rs` | P007 owns projection, create/import, protected bootstrap and replay. Decide initial setup from enrollment state. An unassigned role does not mean an empty store. |
| `control_host.rs`, `lib.rs`, `identity_host.rs` | P007 and S026 replace directory cardinality in recovery health, both auto-ready paths and `local_binding_participant_ids`. Keep sovereign eligibility in `local_readiness_operator_participant_ids` separate from role selection. |
| `profile_recovery/archive/restore/identity.rs`, `offline_signing.rs`, `signer_integration.rs`, `envelope_unsealer.rs` | Recovery and S026 verify the model, active owner and key domain before use. Recipient custody follows the intended participant. |
| `dispatch_gate.rs`, `host_capabilities_host.rs`, `endpoint_routes/{capability,federation_endorsements,membership,middleware_ops,module_capability,responsibility}.rs`, `responsibility_maintenance.rs` and its notices | P024 and responsibility owners refresh caller bindings. The sovereign list, its first entry and module labels cannot select a participant session. |
| `lib.rs`, `artifact_delivery_bindings.rs`, `endpoint_routes/relationship.rs`, `dator_publication.rs`, `nym_applicant_host/publication.rs` | AD, Relationship and publication owners pin the original subject and partition before queueing. Revalidate it at work time. Selecting the first member of a roster is forbidden. |
| `identity_host/nym_applicant.rs` and its key-use and reply adapters, `nym_renewal.rs`, `nym_authorship.rs` and its disclosure, source index, publication, room, reissue, fixture, work, detail and reconciliation adapters | P015-009/010 split explicit owner ports from operator compatibility. Cover key, result, readback and worker paths. |
| `identity_host/{case_audience,case_keys,case_workflow}.rs` and registration, `identity_host/agora_opinion_publication.rs` and readback, `identity_host/assessment_viewer.rs` and source, `assessment_exposure_acceptance.rs` | P013 and P026 preserve explicit audience and viewer scope. Operator fixtures do not grant independent access. |
| `identity_host/messaging_{issuance,port,preparation,receive,send}.rs`, `endpoint_routes/messaging_archive.rs`, `notifications_host.rs` | P060 and P057 bind recipients and actions to the authenticated owner. No delivery to the current O by default. |
| `settlement_host.rs`, `model_package_host.rs` | Settlement and package administration retain separate sovereign or administrative checks after selecting O. |

LP-002 acceptance must exercise real owner-created O/P/Q, independent key
lock, quota exhaustion, later role loss, stale-session rejection, recovery
and restore. Show that P/Q enrollment preserves O's existing operations, and
that deactivating O leaves P/Q intact without appointing a successor.
The contract inventory closes no runtime or independent UI gate.

### Participant bootstrap mandate under review (DOK-11)

For [P015-018](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#restore),
isolate the key, request, selector, passport receipts and pending stops
by enrolled owner. Changing O cannot transfer them. Exercise native
operator selection with an empty compatibility store separately from
verified inherited ownership, including P as O. Include these stores
in the recovery inventory and verify independent continuity through
the last possible effect. A Vault export alone cannot establish that
an invitation remains unused. Test manager replacement and loss of
supervision separately from operator selection in BM01, BM02 and BM08.

## Multiple local participants: prerequisite tracker — 2026-11-06

[P098](098-alpha-ui.md#8-participant-access-contract-memarium-and-whisper)
needs real local participants distinct from the operator, before its P/Q access
evidence is possible. The [console identity memo](../20-memos/console-participant-identity-create-and-import.md)
explicitly limits MVP to one participant and defers Scenario C. A Participant
caller type alone does not implement that extension. The following bounded local
workstream belongs here under identity/tenancy; it does not require full hosted-pod
portability, introduce a new human identity class, or redefine the one-participant
MVP retrospectively. P034's node/operator consent remains separate.

| ID | Item | Status | Dependencies | Deliverable and gate | Consumers (not prerequisites) |
|---|---|---|---|---|---|
| P007-LP-001 | Freeze multiple-local-participant ownership and activation | done | Existing root/participant identity and S026 custody contracts | Define explicit create/import, local activation/deactivation and operator-role selection; uniqueness must no longer imply operator status. Bind each participant to their credential/session enrollment, Vault/key domains, nym and recovery roles, recipient identity and owner references. Freeze legacy sole-participant attribution, migration/rollback, quotas and deletion/retention without silently changing operator consent. Local activation is neither network `participant-bind.v1` nor a grant. Enumerate operator-selection call sites and assign explicit adapters/owners; this contract does not wait for P024's new verifier or P098. Freeze a versioned local-operator-role lookup and migration signal for the restricted local-primary adapter. Before the explicit-role model is activated, the legacy sole-participant rule is confined to the declared legacy model. After activation, only an explicit role binding identifies O; missing/corrupt role state never falls back to cardinality. Additional participants do not revoke O's role or existing allowed participant operations. [Contract and selection inventory](#local-ownership-and-role-selection). LP-002 owns runtime activation. | P007-LP-002; P024-009; P060-038 P095-013 |
| P007-LP-002 | Deliver independently owned local identities and custody | partial | P007-LP-001 | Implement supported provisioning/import and explicit activation of O, P and Q, with separate credentials, Vaults, keys, leases/cache namespaces, nyms, recovery state and recipient ownership. Replace implicit first/sole-participant selection in shared identity/key/recovery paths with owner-explicit selection; domain route/action adapters remain P060/P057/P015 work. Qualify restart, lock/unlock, switching, revocation, restore and cross-participant refusal using actual owner-created identities, not manually inserted fixture IDs. Keep operator management on its existing admitted path; no new unguarded participant endpoint is needed to test the foundation. Preserve explicit operator lookup across adding P/Q, restart and rollback; existing operator adapters consume that lookup even while independent participant domain adapters remain unavailable. Qualify role-port continuity with owner fixtures, without making the P098 screens a prerequisite. Revoking/changing the role invalidates affected context; restore must not silently re-enable legacy cardinality inference. Node `0711c4518` and `170bea160` exercise isolated enrollment, activation and P015 work partitions. Node `62b85b94f` checks real recovery marker storage for the enrolled Vault with synthetic export outcomes, including restart, mismatched subject and loss of coverage before use. Node `24adf51e6` adds encrypted nym-only checkpoint and readback under a supervised test enrollment, including restart before marker publication. Node `0d2d8549e` and `64f06e379` exercise startup and restart of the daemon with an external installation manager and a test sealer. The original namespace must be empty and unassigned or belong to the exact selected operator. A change of holder requires separate migration. A checkpoint of that namespace carries no enrollment roster. Node `d096c6e62` exercises fresh unassigned setup and two real daemon openings in separate test processes, with independent directory custody and P/Q browser login on the second opening. Test management supplies the installation ID, trust fixture and grants. Node `253b9f80d` verified a stopped participant image against an independent pin in synthetic O/P/Q tests. Fresh permissions were required after replacing work files. The check rejected stale work with its matching fence and rejected a matching old image after reassignment of the operator. Managed deployment, initial seed protection, whole-profile restore, migration and the other resource owners still need runtime evidence. | P024-010; P060-039; P057-020; P098 independent-participant profile |

## Next Actions

1. Keep `014` and `requirements-006` centered on the one-operator-per-node MVP while
   preserving explicit `node-id` vs `participant-id` role split.
2. Update `006` implementation requirements so `pod-user-id` and `client-instance-id`
   are explicit once `pod` moves from extension to active delivery track.
3. Define requirements for hosted-user export and migration bundles.
4. Define how `pod-user-id` interacts with public `nym` issuance and role thresholds.
5. Define federation policies for anti-Sybil aggregation of hosted users.
6. Define reputation transfer policy across `pod` hosts: review or explicit import
   only, never automatic.
7. Define the minimal continuity attestation exposed to other swarm participants for
   `pod-user-id`; it must not disclose host history by default.
8. Define sanctions scope explicitly: device/session restrictions, rate limits, and
   attachment revocation at `client-instance-id` level only; broader reputation
   sanctions attach to `pod-user-id` or a higher subject.
