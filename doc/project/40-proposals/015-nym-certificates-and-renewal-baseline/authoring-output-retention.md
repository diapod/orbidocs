# Finite protected authoring output retention

## Executive Summary

P015-011 closed on 2026-11-17 for the accepted full-record scope. The bounded
qualification and identity-bound replica exception are recorded below.
The authoring journal is a finite retry buffer;
Memarium/P036 owns retained full-record material after a verified handoff.
Both case and non-case authoring are included. Private detached readback and
idempotent disclosure audit are deferred until an actual consumer requires them.

## Context and Problem Statement

Before P015-011, the recoverably sealed authoring journal retained every preview
and signed revision indefinitely. A case-key binding or custody reservation does not
prove capture. Restoring an old domain DB must not revive a buffer removed after
handoff or erasure, even before its original time limit.

## Adopted Model

### Identity and configuration

An AuthorshipScope is a domain-separated digest of the canonical tuple
(participant, certification, operation-id). Construct it once at the authoring
boundary. S026 preparation, P036 reserve/abandon and review binding consume the
same opaque value. Lower owners do not depend on the authoring type.

P091 explicitly selects custody disabled or enabled before preparation effects.
Disabled means buffer-only. Enabled requires a ready, contract-compatible,
exactly pinned owner/provider; absence or failure refuses with
retry=dependency-recovery. No lookup failure downgrades an operation.
Non-case authoring defaults to disabled. Case opening still requires its P036
promise; disabled cannot bypass that independent requirement. Later configuration
or ReplaceProvider cannot repin an existing operation. Authoring never Capture's.

### Horizons

    initial_until = min(first_prepared_at + retry_window,
                        applicable_case_not_after,
                        applicable_material_deadline)
    until = initial_until
    tombstone_until = max(initial_until, certificate.expires-at) + 604800 seconds

The default retry window is 86400 seconds; operators may shorten it for new
operations. Only applicable ceilings are omitted. Missing required promises
refuse. until only decreases through reasoned facts. initial_until and
tombstone_until never change. Reads, retries, imports and restarts do not renew.
The separate preview deadline still limits signing. Clock observations use the
shared monotonic fence. Sign checks before and after private work, before commit
and before release. The preview deadline admits the initial signature commit;
a saved signature does not become preview-expired while its buffer remains live.
After commit, release checks the buffer/reference deadline, not the earlier
preview deadline. No result is released until the DB and final fence commit.

A handoff must commit before until. Its sealed reference may serve until
min(Memarium payload_until, tombstone_until), further constrained by current
proof/material availability and disclosure policy. This does not revive a local
buffer. Afterwards only P036 surfaces may serve retained material.

### Custody and local reads

Capture already verifies payload SHA-256 against the receipt author digest.
Readback checks the original owner through material_availability, requiring
FullRecord, reachable payload/key, original horizons and exact material witness.
A closed owner observation distinguishes not-captured, detached, full and failure;
an InvalidInput error is never guessed to mean detached.

Handoff atomically replaces all local payload revisions with a sealed reference.
After handed-off there is no local fallback. A detached capture records its
observed profile but leaves the local buffer to end with expired.

An ordinary named publication of a public v6 full-record case requires the
completed signed author binding and its current P036 promise. The host checks
both when preparing the named intent. Before each physical POST or room send,
the AD adapter presents the verified carrier author and digest to the producer
for a fresh owner check. A live bound reservation or its still-available
captured material can satisfy the original promise. The P036 policy, profile,
provider and signed case horizon still apply.

The sealed named intent retains signed transport bindings and the original
carrier commitment. Author bytes come from the live authoring checkpoint
before custody transfer and from the pinned P036 owner after it. Rebuilding the
carrier checks its original digest before use. Local consent withdrawal uses
the signed intent identity and works during custody loss. The relay's proof
of commit follows its own publication readback contract in P035.

Use custody-local-material for exact full-record readback. A closed local
consumer enum distinguishes CaseKnowledge and AuthorshipReadback in the current
egress policy. Both pre/post handoff use the same current operator/Vault checks
and audit class. Compare the author digest and verify_signed_record before
release; never expose local first-seen observation authority in the response.

The payload digest, commitment and retained reference remain sealed. Locked
Vault maintenance performs only time expiry/compaction, never custody queries.
Readback is the handoff trigger. A fresh committed signature is returned without
a custody query: no consumer could have captured bytes not yet released.
Subsequent reads inspect the original provider. Background maintenance gets no
decryption grant.

Full-record local inspection does not append PayloadRead facts. Public
read-private keeps its per-call audit. Its audit cannot be claimed as a
confidentiality barrier against an authorized local operator who can inspect the
same full-record bytes. Detached private bytes remain exclusively behind that
separate audited disclosure boundary. The earlier deduplicated-read design is
superseded for P015-011; retain it only as the deferred P015/P036 extension design.

### Transition table

State dimensions remain distinct: authoring phase, storage mode, observed
custody profile and dependency availability. A pure transition returns state and
an effect description, or a typed refusal. The host performs effects.

| State/event | Outcome |
|---|---|
| absent/prepare | Validate certificate, scope, explicit policy and capacity; prepare. |
| existing/same prepare | Exact saved result; changed input conflicts. |
| reviewed/sign | Withheld result until durable commit and final fence before deadlines. |
| buffer-only/read | Local result; no custody dependency. |
| handoff-available/not captured | Local result before until. |
| handoff-available/detached | Protected profile fact; buffer expires normally. |
| handoff-available/full available | CAS sealed reference and remove all local payloads. |
| handed-off/read | Exact local_material only, before reference horizon. |
| erased, expired or proof-unavailable full material, even before until | material-unavailable, retry=never; retire the buffer, no fallback. |
| current egress/tier policy denies local read | dependency-unavailable, retry=policy-change. |
| observation changed during local read | dependency-unavailable, retry=dependency-recovery. |
| dependency failure/ReplaceProvider | dependency-unavailable, retry=dependency-recovery; a pin mismatch requires the original provider, never repinning or fallback. |
| buffer/until | Delete revisions and keep small tombstone. |
| reference/reference deadline | Delete reference; retain terminal knowledge until original tombstone end. |
| tombstone/tombstone_until | Absent; read/sign cannot create anything. |
| restored DB or inconsistent fence | reconciliation-required; suspend authoring only. |
| legacy | Existing read behavior; retention unknown, no automatic migration. |

Disallowed combinations refuse. Expired is a terminal reason; tombstone is its
retained representation. The v4 readback exposes separate buffer/reference
horizons and typed availability. Reasons: preview-expired, expired,
expired-before-handoff, material-unavailable, dependency-unavailable and
legacy-unknown. Terminal material-unavailable requires retry=never; dependency
unavailability requires dependency-recovery or policy-change. Detached uses
expired, never expired-before-handoff. Retry reuses the complete existing
protocol vocabulary, including dependency-recovery; it is not a new enum copy.
Closed v1-v3 schema bytes remain unchanged.

### Persistence, capacity and recovery

The independent fence binds the revision and actual state digest, including
clear maintenance metadata. V2 roots bind ciphertext addresses and lengths;
exact payload bytes are checked on every read. Legacy inline roots are fully
verified before a pending/commit/final-fenced upgrade, never reinterpreted.
Horizons are also bound to sealed state/AAD. A
mismatch is Corrupt. Pending/committed recovery must resolve exact DB outcomes;
missing established fencing cannot be initialized as a fresh owner. This blocks
DB-only rollback, not simultaneous restore of DB and fence/filesystem.

Each blob belongs to exactly one (operation, revision); sharing is corruption.
Retire all revisions and their event capacity, not only the current projection.
Keep 256 live operations, 16 revisions and 4096 events, plus 2048 reserved or actual
tombstone slots. Reserve terminal capacity at admission, including live references.
Full capacity blocks new preparations, never retirement of admitted work.
S020 runs every 60 seconds, at most 64 operations with bounded nonoverlapping
execution. One fenced transaction retires each selected batch. Access-time
checks are authoritative even without the sweeper. Exhausting the bounded
narrowing journal retires the operation instead of retaining an unjustified
longer horizon. MaterialAvailability remains reserved; the current host does
not derive an initial horizon from unobserved material.

Legacy blocks colliding IDs across all participating owners and remains untouched.
Capacity refusal caused by protected legacy is legacy-capacity. Do not create a
parallel DB to evade it. Read-only inventory of recognized workstream fixtures:
45 databases, 347 operations, 795 events; maximum 94 operations in one DB. No
unsettled WAL or unknown DB was observed. These are fixture counts, not an
inventory of user data or proof of deployment. No payload was decrypted.

| Effect | Owner/key | Recovery semantics |
|---|---|---|
| Signature output | authoring scope/revision | transactional-withheld; DB plus final fence before release; exact replay only. |
| Handoff reference | authoring scope/revision/material witness | transactional-withheld CAS plus fence; reconcile exact commit. |
| Expiry/removal | authoring scope/original horizons | Journaled tombstone; no undo claim after commit. |
| Time observation | fence owner | Durable monotonic fact; never reset to request time. |
| Capture/private audit | P036 | Foreign effects; authoring never executes or replays them. |

### Retained operation lookup

P015-011-LOOKUP is an additional local contract. The original qualification
of P015-011 covers its own horizons and recovery rules. Lookup requires its
own evidence. An authenticated owner who lost the preparation response or
the UI session can recover a retained operation without supplying the
original operation ID. A reference identifies work. The result belongs to
its existing owner, a continuation describes an available action and only
current authority permits an effect.

#### Identity and lifetime

At first preparation, admit the checkpoint and locator together under the
same owner fence. Verify actor and expected revision again at commit.
Persist the pending head before the database commit and finalize it before
returning success. Cover both envelopes, their binding, the owner tag,
family, code, sort keys, expiry metadata, projection and stop fact in the
state root. Never maintain a second result or consent journal.

| Part | Contents | Last possible use |
|---|---|---|
| Sealed locator | Original operation ID, work kind, certification reference and profile digest | Before the original tombstone deadline |
| Separately sealed descriptor | Optional target reference and optional user label | Before local material expiry, permanent loss or full custody handoff, whichever comes first |
| Integrity-protected index | Random opaque `work/ref`, random `work/code`, owner tag, family, original preparation time, stable insertion order, lifecycle bounds and minimal phase, review and activity projection | Before the original tombstone deadline |
| Operation stop fact | Irreversible `stopped` bound to this operation | Throughout possible intent recovery, at most through the tombstone |

The owner tag uses a separate host HMAC domain available with a locked
author Vault. It must not be used to index public record IDs. Bind sealed
fields to the owner, operation and purpose. The clear index excludes nyms,
content, labels, targets, record IDs and destinations. Reserve the work code
uniquely among this owner's retained operations, redrawing on collision.
Neither reference nor code grants access. The caller never needs to type
either into a form. Replacing the operator cannot transfer work.

The operator inventory selects only Whisper signals. Keep opinions in a
separate family even when the owner store is shared. The four work kinds
are publication, reply, correction and retraction. They describe the work,
without changing the signal schema. Only the user may supply a label, at
most 80 Unicode scalar values and 320 UTF-8 bytes. Omit an absent label.
Warn against sensitive text. Never derive labels from signed content.
The operator may supply a nonblank `work/label` on local preview v1, v3,
v4 or v5. Keep it outside the content, review binding and public operation
intent. Seal it once at the first checkpoint. A repeat with the same intent
keeps the original descriptor even if the submitted label has changed or
was omitted. Inspect My operations to see the saved value. Producers using
a reviewed contribution cannot label it on the operator's behalf.

Apply [the original horizons](#horizons) on access, including before a sweep.
A preview timeout cannot expire a saved signature. Custody handoff removes
the descriptor with the buffer. A live reference obeys its own earlier
deadline. Material loss may preserve the authorized observation journal
without permitting emission. Temporary dependency loss cannot change mode
or extend time. After material and reference expiry the unlocked owner may
still see the code, kind, deadlines and terminal reason. At the tombstone
deadline remove lookup data and deny recovery, including emission on replay.

Recognize pre-lookup operations explicitly during a versioned, fenced upgrade.
Leave them on their existing read path without synthesizing locators or
guessing deadlines. Finite entries age out. Legacy entries with no reliable
horizon retain the original behavior. A missing required locator in the new
format is corruption. Never infer legacy status from that absence. Restore of
an older database alone requires reconciliation. Test interrupted upgrades
on isolated copies of populated older stores, including legacy, full stores,
each fence boundary, restart and repeat upgrade.

#### Page and detail

The local POST schema pairs are `nym-authorship-work-list.local.v1` and
`nym-authorship-work-page.local.v1`, `nym-authorship-work-read.local.v1` and
`nym-authorship-work-detail.local.v1`, `nym-authorship-work-stop.local.v1` and
`nym-authorship-work-stopped.local.v1`. Carry references only in the body.
Keep them out of URLs, history, access logs and telemetry. Declare writes
to a clock or fence as mutations. Register the schemas, routes and effects
in the schema gate and API projection before exposure.

The operator posts the [list](../../../schemas/nym-authorship-work-list.local.v1.schema.json)
to `/v1/identity/nym-issuance/authoring-work-list` for a
[page](../../../schemas/nym-authorship-work-page.local.v1.schema.json). A
`limited` request always yields the restricted projection (`locked = true`).
It accepts neither a group filter nor a passphrase. A `full` request
requires Vault access even for an empty group. Recheck access before
returning the page. A changed view requires starting a new cursor.
Post [stop](../../../schemas/nym-authorship-work-stop.local.v1.schema.json)
to `/v1/identity/nym-issuance/authoring-work-stop` for the
[durable result](../../../schemas/nym-authorship-work-stopped.local.v1.schema.json).
Both routes use the operator session. They use the existing readback
and publication withdrawal capabilities respectively. They do not depend
on the issuer controller or an adopted source profile.

Post the [detail request](../../../schemas/nym-authorship-work-read.local.v1.schema.json)
to `/v1/identity/nym-issuance/authoring-work-read` with the selected
`work/ref` and `work/revision`. Require both author and publication
readback admission. Return the [detail](../../../schemas/nym-authorship-work-detail.local.v1.schema.json)
only while the original operator, unlocked access, revision and horizon
still match. If a read switches custody, require fresh selection. Use the
sealed locator for the original P015 read. An expired operation can return
its terminal reason without the original certification or profile.

Keep direct P035 outcomes and room outcomes in their existing formats.
Join each place by destination and optional room binding. A room shares
its transport and withdrawal across its relays. Each observation selects
one relay. A missing effect is unregistered, an unknown start stays null.
An unavailable projection does not establish that no publication was
attempted. Opening detail never sends a publication or probes a relay.

One page uses one bounded owner acquisition, one verification and one
set query. Select owner and family, join aggregated effects, classify and
filter, apply the exclusive position and sort by descending
`(prepared_at, work_ref)` before taking limit plus one unique operations.
Default 20, maximum 64. Use the same keyset law as P036-012. The opaque
authenticated `next/after` binds owner, view, filter, direction, access
generation, expiry, exclusive key and an immutable owner-local admission
ceiling from page one. Later insertions stay out even at equal clock times.
Deleting the cursor row preserves the position. Pages are live views.
Expiry or reclassification can remove an item. Never expose a store-wide
revision or invalidate pages for unrelated writes.

Recheck the actor after locking and immediately before release. On lost
access refuse without disclosing contents. If still authorized but the view,
filter or generation changed, require refresh. Fail the page on integrity
failure. Open only the selected small envelopes, never full checkpoints in
a loop. Local activity cannot attest to relay admission. A locked card
reveals only the owner's code and deadlines and offers stop through an
opaque action binding. It opens neither envelope. Lock changes alone do
not invalidate stop. Actor, session and authority changes do.

Apply the first matching group before limiting the page.

| Predicate | Group |
|---|---|
| Wrong owner or family, pre-lookup entry or tombstone ended | Excluded |
| Effective material or reference horizon reached, or terminal knowledge only | Expired |
| An explicit observation, authorized retry or other decision remains available | Needs attention |
| Unsigned, open and not stopped | In preparation |
| Other retained work, including signed but unsent, stopped or closed with no action | Saved result |

The owner maintains only the classification inputs in the same transaction
as their source. List items include reference, code, kind, work revision, activity and
buffer, reference and tombstone deadlines. Omit unavailable labels and
targets. A page returns an exclusive next cursor only if more work matches.
A list never probes AD or a relay. Detail opens the existing
P015 result and composes it with the [P035 destination projection](../035-agora-topic-addressed-record-relay.md#operation-stop-and-observation).
Keep retention, signature, transport, admission and consent distinct.
Return available actions with their destination sets and preconditions.
Recheck at use even if the client presents a current revision.

#### Participant limited work actions

Use the [private P024 interaction](../024-capability-passports-and-network-ledger-delegation.md#private-session-port)
for two host-local P072 actions. Reuse the DTO shapes above. The operator
routes remain separate. Neither action selects a participant from input,
accepts a control token, grants key access or has a module dispatch surface.

| Action | Purpose | Input → output |
| --- | --- | --- |
| `whisper.participant.work-limited` | `view-own-deadlines` | `nym-authorship-work-list.local.v1` with `view=limited` → `nym-authorship-work-page.local.v1` with `locked=true` |
| `whisper.participant.work-stop` | `stop-own-emissions` | `nym-authorship-work-stop.local.v1` → `nym-authorship-work-stopped.local.v1` |

The trusted installation supervisor may admit each action independently for
one authenticated session of an active enrollment. Each local permission has
a fresh route generation and an exclusive deadline bounded by the session.
Revocation and re-admission replace that generation. Session establishment
alone supplies neither permission. P095 checks interaction protection before
the private call. Lock and unlock alone leave both permissions intact.

Bind the entire validated input, receiver `nym-authorship`, installation-local
receiver incarnation, action, purpose and respective route generation under
P024. Resolve the partition from current P007 ownership. Verify membership
under the P015 writer with the private owner tag. Hold current activation
and session permission across the irreversible effect, check the bound at
the commit boundary and recheck before release. If a committed result is
withheld, a fresh authorized stop of the same operation is idempotent.
Show codes and deadlines only. Work references and continuations stay with
the trusted UI owner. No unlock lease, general work-read or signing power
follows from these actions. Missing partition continuity requires recovery.

#### Participant full work page

The supervised UI owner uses a distinct host-only action
`whisper.participant.work-full` with purpose `view-own-work`. It grants
one kind of operation, a full list. The [P080 child](../080-multiplexed-middleware-channel-executor.md#participant-module-reference-v1)
is a separate permission. Neither path implies the other. Both reuse the
full P015 selection and page validation, owner partition and projection.
No operator credentials, module identity, lease selection or client-supplied
participant may enter the input. Reject even an empty or null
`local-passphrase` before binding the request.

The supervisor can grant the direct action only during an existing
interactive lease for this authenticated session. Bind the independent
P024 permission generation to that lease. Cap calls at the earliest of
lease, session, action and challenge deadlines. Recheck before opening
the partition, after waiting for its writer, at each private opening and
before release, including empty results. Use the already unlocked root
only, without refreshing or reopening it. Return only the selected
`locked=false` page. No implicit limited response.

Lock, lease expiry or replacement ends the full permission. Outstanding
calls, private results and cursors cannot resume on the next unlock, even
for the same person. A new grant requires a fresh generation. Limited
view and stop remain independently available under their own permissions.

#### Supervised signed work return

A supervisor may pair the full list and the separate P024 result read
for one enrolled participant. Select the local publication profile
before login. The list still describes the participant's retained Whisper
work. Opening a signed publication requires its sealed locator to match
that profile. A list grant alone cannot disclose a signed document.

Keep the selected page coordinate, work reference and revision only on
the supervised side. On return, reread the same page. If the selection
has moved off it, expired or changed, require a fresh selection. Use the
same result check as the local publication presenter, including the
second owner read before release. The default login supplies no relay
or publication command. A signature proves no delivery or admission.

Before login the same supervisor may also pin one local SQLite relay and
approve a separate [observation grant](#participant-local-publication-commands).
A passive return may then show the saved outcome of a matching started
handoff. Opening or reloading the document never contacts the relay.
Only an explicit, single-use selection on an unknown admission may ask
that relay for the original receipt. Bind the command on the supervised
side to the exact document, work revision and destination. The browser
cannot supply any of them. Neither login grants signing, sending or retry.

Show a covered absence only as of its observation time, within that
selection. On a new login an unconfirmed outcome is unknown again.
A confirmed receipt survives loss of the redirect and can be reopened
without a running relay. Check the original permissions and the resulting
work revision before releasing the private view.

For confirmed admission only, the supervisor may independently
approve [P013 memory settlement](../013-whisper-social-signal-exchange.md#private-authorship-memory)
before login. Bind its original grant generation and installed archive.
Only the explicit selection can settle a pending choice. Reopening the
result after a lost redirect reads the current outcome without repeating
the command. This grants no authority to list, extend or forget links.

The selected reference lasts at most two minutes in that session.
Reload must neither renew it nor replay an action. A new login starts at
the owner's list. Invalidate the presentation on a change of lease,
session or any permission generation, even for the same participant.

#### Revision and stop

Compute `work/revision` as SHA-256 over this JCS array.

```text
["orbiplex.nym-authorship-work-revision.v1", checkpointRevision,
 publicationJournalRevision, sortedEffects, stopped, retentionState]
```

Encode missing revisions as null. Sort effects by stable key and include
key, consent state, handoff witness (true, false or null) and consent bounds.
Include mode, effective deadlines and availability class in retention state.
Exclude the running clock and other operations. Stale changes require
refresh except for monotone stop. Page and stop share a monotonic wait
budget of the smaller of one second and remaining request time. Exhaustion
returns typed busy without partial results, cursor advancement or success.

Authenticate the live owner and verify the tag. Stop requires neither a
current work revision, signing lock, unlocked Vault, admitted source profile
nor available custody. Recheck authority before commit. Record the operation
fact even with zero effects. Return confirmation only after the final fence.
A lost response allows local readback and idempotent repetition. Apply the
[P035 effect rules](../035-agora-topic-addressed-record-relay.md#operation-stop-and-observation)
to all future attempts. A missing live operation never authorizes recovery
of emission. Verify this boundary before and after restart and with a busy
delivery worker.

#### Participant certification and authorship

P015-009 freezes this private port. P015-010 implements it. The direct
receiver `nym-authorship` accepts a [participant command](../../../schemas/nym-participant-command.local.v1.schema.json)
and returns a [participant result](../../../schemas/nym-participant-result.local.v1.schema.json).
Use strict JSON with unique keys, at most 16 KiB per command and 256 KiB
per reply in JCS. Reject excess before commitment or disclosure. Reserve
`host/<operation>` for each P072 row below. Each grant covers one action.
Require a fresh [P024 presentation](../024-capability-passports-and-network-ledger-delegation.md#represented-participant-admission-v1)
for this command, response family, purpose, receiver incarnation and
participant session. The caller cannot set the actor, clock, certificate
bytes, endpoint, credential, approval state or signing input.

| Action | Exact P072 operation | Purpose | Effect |
|---|---|---|---|
| `choices` | `whisper.participant.nym-choices` | `list-own-certifications` | Resolve eligible retained certifications and show issuer options for the approved candidate. |
| `prepare` | `whisper.participant.nym-prepare` | `prepare-own-certification` | Prepare one explicit issue, renewal or private reset from a displayed option. |
| `bootstrap` | `whisper.participant.nym-bootstrap` | `prepare-own-key-request` | Prepare the bootstrap artifact for this applicant operation. |
| `reply` | `whisper.participant.nym-reply` | `bind-own-reply` | Bind one offered reply reference for the displayed phase. |
| `send` | `whisper.participant.nym-send` | `send-own-request` | Hand off one prepared issuance phase to AD. |
| `consent` | `whisper.participant.nym-consent` | `accept-own-reply` | Approve receipt of one exact private reply for the displayed phase. |
| `certification` | `whisper.participant.nym-certification` | `read-own-certification` | Read the current applicant projection and already observed delivery facts. |
| `preview` | `whisper.participant.nym-preview` | `preview-own-document` | Prepare a finite work item for the approved candidate and selected certification. |
| `approve` | `whisper.participant.nym-approve` | `approve-own-document` | Save the final decision for the current review. |
| `sign` | `whisper.participant.nym-sign` | `sign-own-document` | Authorize the single reviewed signature. |
| `result` | `whisper.participant.nym-result` | `read-own-document` | Recover the retained result. |

All actions require the current participant's unlocked S026 lease.
Resolve the P007 subject, partition, signing key, applicant journal,
certification and authoring store under that same verified identity.
An independent participant owns distinct Vault, capacity, fence, retry
namespace, source history and application state. Scope delivery correlation
and private reply lookup to the original partition across restarts. A
worker must never consult the selected operator to recover an owner.
Logout, replacement, expiry or revocation invalidates the outstanding
presentation. Recheck after preparation, immediately before every new
effect or protected write, and at response release. Retain committed results
when a late check withholds disclosure. No module, generic operator token,
public dispatch, wildcard, transport receipt or route suggestion grants
a participant operation. Keep the existing operator routes and their
passphrase handling separate. Never fall back to operator custody.

##### Applicant selection and recovery

Resolve the [current candidate](../013-whisper-social-signal-exchange.md#participant-intake-v1)
by draft reference, revision and first review digest. Require the current
P013 approval and custody. Use the existing topic and grouping rule to
derive the context for each admitted v4 profile and current epoch.
Require the explicit v2 use, issuer policy and exact request policy.
Bind the supplied `approval/ref` to the current P013 approval generation.
The participant can select only an owner-projected option. Show the
issuer, profile, context, epoch, use and operation, including the
predecessor for renewal or reset and the nym for an existing certification.
A selector binds the entire option and first basis within the current
lease for at most ten minutes. Re-evaluate the selection on use. A change
requires refresh. Never silently narrow a list exceeding 64 options.
An empty list cannot start issuance.

Use independent random 32-byte owner references (unpadded base64url)
for each applicant operation and each authorship operation. Reserve one
before prepare or preview, bound to its subject and purpose for at most
ten minutes within the current lease. The applicant reference is the
certification reference. The second reference becomes the original
authoring operation ID. Use the existing AuthorshipScope with the actual
participant and selected certification. Keep their association sealed in
the same checkpoint as the preview. Neither a reference nor a digest is
authority. Never reuse a retired reference. Index recovery by owner and
kind, including when a response was lost before the caller learned a work
reference. The approval reference and each choice reference use the same random
encoding with distinct owner namespaces. Preserve existing P015 recovery checkpoints before minting,
after preparation and after the issuance decision. Never export on behalf
of a participant as a side effect of submitting a draft.

Initialize an empty applicant journal at participant enrollment. If it
is missing, refuse selection. A lookup must never create a new history.
Keep the candidate approval generation, session, lease and choices
permission current. Losing and restoring a permission requires a fresh
selection. Withhold new issuance options for the scope of a pending live
application. Do not infer initial issuance from a missing status or an
ambiguous latest certificate. Record the preparing checkpoint under the
reserved reference before any mint. After response loss, read that
checkpoint by the same reference. If approval expires before commit,
roll back the new entry.

For each next applicant effect present the current phase and exact target
from the applicant and transport owners. Bind the step by the digest of
JCS of `["orbiplex.nym-participant-step.v1", certificationRef, revision, action, phase, stepUntil, targetDigest]`.
Use the sealed applicant checkpoint revision and the exclusive UTC
step deadline as displayed. The deadline must fit the current lease and
the artifact, offer or decision window. Never renew a step on replay.
For `targetDigest` hash JCS of the following typed value.

| Action | Target in the private owner |
|---|---|
| `prepare` with `mint` or `adopt-mint` | `[intentDigest, custodian, observedVaultDigestOrNull]` from the sealed application and the supervised participant partition |
| `prepare` with `sign-request` | `[intentDigest, custodian, observedVaultDigest, participant, applicantStateDigest]` with the SHA-256 digest of the complete canonical pre-signing state |
| `bootstrap` | Exact verified request digest as a JSON string |
| `send` | `[family, artifactId, artifactDigest]` of the retained prepared envelope |
| `reply` | `[peer, family, artifactId, artifactDigest]` of the admitted reply offer |
| `consent` | `[peer, family, artifactId, artifactDigest, offerKey, notificationId, decisionGeneration]` of the bound offer and INAC notification |

The first preparing checkpoint indexes its own random exchange handle.
A legacy checkpoint without an indexed handle remains read-only. Read the
next step with the certification grant and an active prepare permission.
A fresh prepare decision over that step is mandatory for each effect.
The first choice alone must never mint. Bind the input to the same
enrollment, applicant revision, lease, custodian and exact Vault head.
Only an independently witnessed initial Vault may use a null digest.
An unreadable or lost Vault cannot establish that condition. Otherwise
use the SHA-256 digest of the canonical sealed head observed at step
selection. For adoption this is the already installed head. Check the
same head against its immutable snapshot. Recheck the live participant
authority on the reserved revision before generating a key and through
installation, then on the saved revision before releasing a result.

For `mint`, require current recovery coverage, reserve the mint in the
sealed applicant journal before creating key material, then seal and
sync the new Vault snapshot and latest pointer before saving the nym ID.
Require fresh recovery coverage after the Vault changes. This step does
not sign a request, export recovery material or make a submission.
Once reserved, never mint again for that operation. With a matching
durable snapshot and latest copy, `adopt-mint` can recover the same active
entry under the same custodian. An orphan reservation without this
evidence requires reconciliation. A lost final response is recovered by
reading the same certification reference.

For participant custody, apply [P007 recovery coverage](../007-pod-identity-and-tenancy-model.md#recovery-coverage-of-a-participant-vault)
before changing an existing Vault, preparing or sending an issuance
request and signing a contribution. Resolve the same evidence for the
next-step projection. A stale coverage marker cannot turn a positive
supervisor signal into authority. Preserve the passive result and
withhold the next effect. Adoption of an already installed entry only
repairs the checkpoint. It grants no subsequent signature or send.

After mint or adoption, require fresh recovery coverage of that exact
Vault before offering or consuming `sign-request`. Bind the enrolled
participant, request nonce, exchange handle, issuer, profile, nym, epoch
and original preview deadline through the private step. A separate
prepare decision authorizes this step only. Use the enrolled signing
role through S026 for the selected request domain, scoped to this
live session. Never resolve a node operator for a participant request.
Recheck authority at key use, commit and release. Seal the verified
request and bootstrap document together in the applicant checkpoint.
After reply loss read the same reference. A retained request cannot
be signed again. Before commit the signature is withheld. A fresh
decision can reconstruct the same bytes from the unchanged inputs.
Neither displaying this step nor saving it grants delivery, bootstrap,
recovery export or contribution signing.

Bound the preparation step by the profile publication window as well as
the request, grant and lease deadlines. At display and at execution of
bootstrap, resolve the exchange against the installed AD owner under the
adopted profile, issuer and descriptor. If evidence is unavailable, stop
for reconciliation. Only proven absence allows a fresh envelope. Use
retained bytes exactly when available. A separate send decision is
required before a first handoff.

For an unbound reply, derive the expected issuer peer, sealed schema and
artifact identifier from the adopted profile and verified exchange. Resolve
exactly that coordinate with content type `application/json` through INAC.
No client or module supplies the digest. Require a single retained offer
with a current pending notification and no attached passport. A second
digest for that coordinate makes selection ambiguous, including when its
decision has already settled. Do not select by recency or arrival order.
Repeat the lookup on the participant's explicit `reply` command before
binding the displayed digest. The binding selects immutable bytes only.
It cannot issue consent, admit a payload or overwrite an earlier binding.

The INAC owner supplies the exact current notification and its unsigned
integer decision generation. Reopening an unused, expired invitation
increments the generation. Even reuse of the same notification identifier
requires a new displayed step. The participant session supplies the subject
and a live authority witness. An operator grant cannot substitute for either.

The issuer records a bounded single-use delegation for this participant,
peer and artifact before INAC commits the invitation. No issuer call runs
inside the INAC writer. Compare the complete pending offer again inside
that writer and recheck the local authority witness immediately before
commit. Withhold the result on loss of authority. Issuance alone cannot
accept an offer or create a standing contact. After an interrupted decision
read the owner's retained outcome. Only a fresh explicit action may finish
an unchanged pending decision, reusing an existing valid delegation for the
same decision. Never issue automatically on restart or infer consent from
the presence of an applicant checkpoint.

On the inbound push, INAC verifies the current delegation again. Within
the transaction that consumes a single-use invitation, require the exact
accepted notification for this peer, schema, content type, artifact ID
and digest. The retained passport ID and complete passport must match
the verified presentation. Apply the same rule to retries. When the
decision is missing or differs, refuse before AD admission. Preserve
the outstanding invitation and leave no push reservation or token.
The same transfer can resume under current authority after acceptance.
Consumption alone never proves that the applicant received a reply.

In a participant installation, the supervisor must route issuer replies
to the enrolled session owner before enabling peer ingress. Once attached,
loss of this owner disables reception. Never try the operator account.
For a key offer or decision, derive the artifact ID from the canonical
exchange handle and phase. Use the actual peer, schema, media type and
byte digest to locate a consumed invitation. Resolve its participant
from the issuing owner's exact retained child, decision generation and
bootstrap template. Reject stale authority or a mismatched adopted peer,
profile, exchange, request recipient, descriptor or approved offer.

Require one eligible bound session, live consent permission, private lease
and matching nym in that participant's custody. An absent key, busy writer
or unavailable session permits retry within the original limits. Pin the
enrollment and permission, check authority and time at checkpoint commit
and before acknowledgement. Exact replay returns the same acceptance
without a new revision. Neither receiving a key offer nor receiving a
decision authorizes another delivery, recovery export or publication.

For both digests use SHA-256 with unpadded base64url and the `sha256:`
prefix. Resolve the target again and compare the entire step before the
effect. Show the peer, action, phase, deadline and target digest. Reject
stale or ambiguous targets. Preserve P015-001 reply correlation,
bootstrap, expiry, replay and consent gates. Only AD retries accepted
deliveries. Delivery observation cannot request transmission. Project
the applicant state from the validated
[v4 profile readback](../../../schemas/nym-issuance-readback.local.v3.schema.json)
without exposing offers, credentials or certificate bytes in the summary.
Resolve missing or stale recovery, eligibility or status before emission.
Old applicant outcomes remain readable within their original horizons
under current admission even if the draft has expired.

The private `outbound` field reports the latest prepared phase with an
observed AD run. Show only `phase` and the [AD transport status](../../../schemas/artifact-delivery-result.v1.schema.json).
Omission alone cannot authorize transmission. A retained run and a fresh
`send` opportunity are mutually exclusive. The applicant's delivery fields
still describe its own checkpoints. An accepted handoff proves neither
delivery to the issuer nor an issuance decision.

The optional private `invitation` reports a committed INAC decision for
the participant and the exact reply currently bound by the checkpoint.
Return only the inbound phase (`key-offer` or `decision`) and the historical
decision `accepted`, with no next step on this observation. Do not expose
the key, notification, generation, passport or delegation. Acceptance
alone proves neither present authority nor receipt of the reply. A missing
field does not authorize an effect. Only an observed current pending offer
can support a new explicit consent step. Never infer a decision from AD.

For each prepared phase, derive the outbound identity from the verified
checkpoint in the admitted partition. Require an adopted profile and peer,
matching bootstrap descriptor and a current owner witness. Only proven
absence in complete AD history can expose a send step. Use the original
request deadline bounded by the current lease and publication window.
After a separate presentation, verify the displayed step again, recheck
before putting the retained ciphertext, and check the exact plan and
current authority at AD commit. Commit the delivery and its initial
receipt together. A lost result, conflicting plan or uncertain history
requires owner readback. A certification read cannot initiate a handoff.

##### Two decisions and one signature

P013 owns [candidate approval](../013-whisper-social-signal-exchange.md#participant-review-of-a-contribution)
before certification. The preview owner rebuilds that basis, verifies
current approval and lifetime, checks the selected certificate and
constructs the exact v2 document. Preserve the existing proof expiry,
status floor, issuer, scope, epoch and first-emission gates. Show the
actual nym, entire public document and second review basis. Require an
explicit final approval before signing. Compare the work reference and
revision, second review digest and current owner inputs again before both
actions. Repeating first approval invalidates the old decision even for
equal bytes. Bind a fresh owner-issued approval generation to the first
decision. A changed certificate or preview requires fresh final approval.
Use the existing P013 review transition and S026 restricted signing purpose.

For both choices and preparation require independent, current permission
to review this participant’s draft and to execute the requested applicant
step. Reopen the first decision through P013, including the current stage
and its Personal membership. The display binds the review permission and
policy generations alongside the selection permission and decision.
Replacing any one invalidates the displayed choices. A reference or
digest supplied by the presentation cannot establish approval. Serialize
draft changes with selection and preparation. Keep the final checks under
the applicant writer nonblocking and recheck both permissions before
returning. If release fails after commit, recover by reserved reference.

For preview, reserve the operation reference in the bound session under
the active grant and Vault lease. Make it available before execution.
The participant can then recover the result without the work reference
even after losing the first response. The locator and first checkpoint
become visible together. An operation reference alone confers no authority.

The supervisor can add preview and result permissions to draft lookup
before login. Offer preparation only for an existing certificate. Keep
the selection, certificate reference and reservation with the session
owner. On submission recheck the ordered options, original deadline,
approval and live installation inputs. Bind the release to this login
and the selected profile. After a successful or uncertain write retain
only a read handle for the reserved operation. A refresh reads the saved
document without reissuing the preparation. Check read permission and
the same retained result again before releasing the rendered page.
Show the actual nym, audience, route, expiry and full preview. A passive
page grants no approval, signing or delivery action.

Rebuild an actionable review only with independent P013 read permission
and current approval. Apply the same certificate, status and time checks
as for signing. Recheck the live decision before committing approval and
before releasing the result. A passive read returns the preserved document
with no actionable review and cannot advance the operation.

For a participant signature, require the persisted approval of this
exact preview and the same live candidate decision. Check the applicant
checkpoint in the participant partition. The supervisor must pin the
custodian and a current recovery witness for the subject and the exact
sealed Vault digest. Its checks at commit must be local and nonblocking.
S026 consumes the approved preview under the existing per-certification
clock and the live participant lease. Do not advance issuance or export
the key. Release the signature only after the authorship checkpoint and
its final fence. After response loss, verify the stored signed record
against the preserved preview and certificate. Passive recovery requires
the authorized session and access to the retained result, but no further
use of the nym signing key.

Prepare and preview return the same projections as certification and
result respectively. The other mutations return their owner's projection.
An applicant step can only advance its expected predecessor. Reject
changed input under a consumed operation or step. On reply loss read the
same owner first. Exact replay can recover a saved effect, never execute
it again. Require a live reservation for a new effect. If a commitment
is uncertain, return `result-unknown` and reconcile without new signing.
The signed checkpoint and locator must be durable under the final fence
before returning a signature. The original signed result remains readable
after review expiry under its own lifecycle. Historical readback needs
fresh authority but no new draft, producer access or signature. Suppress
review actions once the basis is unavailable. Use the finite
[authorship result](../../../schemas/nym-authorship-readback.local.v4.schema.json)
restricted to the v2 document with v4 certification. Return the retained
work revision for the [separate publication decision](#participant-local-publication-commands).
A closed approval has no actionable review. For a live one, match
subject, preview, profile, certification, work and operation references
to the same checkpoint on both sides of the boundary. The presentation
owner checks the authorized outcome family and concrete action on return.
No step here can submit a signal, grant a route or change memory consent.

Malformed input, oversized data, denied authority, stale selections,
changed reviews, missing recovery, unavailable owners and uncertain
outcomes have separate refusals. Check authority before resolution.
Foreign, absent and expired handles share `not-available`. Reacquire
authority after a denial. Refresh a stale view and repeat the affected
review after a change. Never retry an effect to resolve missing evidence.
Test wrong subject, key or partition, changing grants, stale status,
certificate and preview replacement, loss after commit, expiry and
operator isolation.

P015-009 closes the contract only. Node 371536042 tests command and
result boundaries in `schema-gate/tests/participant_nym.rs` and an actual
v2 preview and signature under a v4 fixture in
`whisper-authorship/tests/retained_preview.rs`. Node 75f46cac3 registers
the eleven private operations and checks their exclusions. The participant
runtime and its qualification remain open under P015-010.

#### Local publication intent

P015-009 separates participant selection from applicant and authoring
logic. Keep the operator adapter distinct. For P015-010 the participant
path selects an explicit profile v4 use for `whisper-signal.v2`, with its
own reviewed preview adapter. The v3 Harvester preview and witnessed
admission families keep their existing contracts. Retain the signature
domains, `ProfileContract`, `AuthorshipScope`, live status, first-emission
and recovery gates, exact-result replay and the finite horizons above.
The participant cannot supply a clock, certificate or key as authority
or request arbitrary signing.

Before any send, freeze the operation, one approved SQLite destination,
exact signed bytes or an immutable local handle, digest, deadline and
consent. Persist the P013 memory choice and adopt the effect before the
first POST. Missing preparation cannot start a send. Generate a random
`IntentKey` as in named publication. Seal it in the intent. Use a separate
domain for the opaque effect identity bound to this intent and place.
The public document, record ID and fence key must be insufficient to
compute it. Keep it out of the record, receipt and public archive. Reopen
the same identity for retries. Each distinct intent gets its own key.

Set the durable handoff start once. Each attempt, including a refresh,
must pass a separate final guard serialized with stop. Check the current
actor and command, exact intent, bytes, place, consent, open emission window
and all current admission prerequisites. Stop, withdrawal, lost authority,
missing bytes or expiry prevent every new attempt. Preserve observation
under [P035](../035-agora-topic-addressed-record-relay.md#guarded-local-sqlite-publication).
A previously authorized request can still finish.

Keep the command ID and its refresh debit in the existing journal. Consume
the one refresh slot durably before any second send. Refuse before starting
if the journal cannot reserve capacity for recovery, stop and the result.
Process restart consumes any outstanding automatic retry opportunity.
Page reload and replay cannot renew it. Apart from the P035 pre-admission
401 case, require a new explicit human command and fresh coherent evidence
of absence. Reject stale forms. Keep the exact buffer, signature, intent,
effect, memory choice, consent and deadline unchanged. This is the sole
retry owner on this path.

#### Participant local publication commands

The private P024 receiver `nym-authorship` accepts a
[local publication command](../../../schemas/nym-authorship-local-command.local.v1.schema.json)
only from the trusted session owner. Resolve the P007 partition and the
signed P015 operation there. Never accept a participant, URL, issuer,
service credential, author buffer or private key as an input. Bind the
validated command, action and purpose, contract version, response family,
receiver incarnation and permission generation to the authenticated
session. As for [full pages](#participant-full-work-page), each grant
is independent and bound to the session's current interactive Vault lease. Replacing the lease or
grant invalidates outstanding calls. Neither grant implies the other.

| Host-only action | Purpose | Allowed commands |
|---|---|---|
| `whisper.participant.local-publish` | `submit-own-local-record` | `publish`, `retry-local-publication` |
| `whisper.participant.local-observe` | `observe-own-local-admission` | `observe-admission` |

Publishing authority includes only the observation needed to resolve
its own command. Observation alone can never debit an attempt. Neither
action can sign a record, unlock a Vault, change a memory decision,
resume a stopped operation, act on a different place or access named AD
or room publication. No public capability, module dispatch, browser form
or operator token may stand in for admission.

After a restart the trusted presenter can recover the signed record
from a full work page. Keep the page and its permission binding together.
Select by private reference on that page. A row number cannot identify
the work on a refreshed page. To reopen a selection, retain the original
insertion ceiling and cursor deadline even on page one. Use the same
owner, view and permission binding. Subsequent preparations cannot
displace the selected row. A new search still reads the latest page.
Keep the initial position private to the presenter.

Resolve the matching sealed locator and
request the passive `result` with its separate grant. Check the original
work revision before rendering. Withhold the result and local selection
if the page permission, result grant or verified document changes during
rendering. An expired card cannot supply a new selection. Reading a
stopped operation can still support observation of a prior handoff.

The trusted presenter binds the work handle, expected revision, exact
author digest and selected destination. Compare all four with the current
owner values before accepting the command. Validate the consent and memory
choice for a first send. Derive command ordinals inside the owner, starting
at one and increasing from the last durable command for each new human retry.
The P024 reservation is single-use. The journal revision changes with
each debit, including a refresh. Preserve the command's admitted input
and follow only its own successful compare-and-set transitions. Recheck
the current generation at each boundary, including the final debit, the
last serialized send check, challenge and proof, receipt commit and
release. Never hold the owner lock across HTTP. A change to the work
revision calls for fresh selection. Observation of a started handoff
remains possible from that selection after stop.

Return the [local result](../../../schemas/nym-authorship-local-result.local.v1.schema.json)
only through that session. Include the current work revision. A successful
write or transport response alone leaves admission unknown. A covered
absence describes one snapshot and cannot authorize a later send. Show
`accepted/at` only from the verified original receipt. Do not expose
coverage revisions, raw proof material or the private journal.

When presenting a command result, keep the rendered response private
until a final local check. Release the session and partition locks
during rendering. Recheck the original command, lease and permission
generation against the work revision reached by the action. Withhold
the response if a concurrent stop changed that revision, even though
a fresh observation remains possible. This check must never repeat an
HTTP request or reserve another attempt.

Withholding a view leaves a committed receipt intact. After restarting,
make a fresh selection and authorize observation separately. Reopen
the saved receipt locally and show its original acceptance time. No
signing or publishing grant is required for this recovery.

## Trade-offs and Boundaries

Clear deadlines reveal approximate activity locally, but never author commitments.
This is logical active-store removal, not cryptographic erasure of DB/WAL/free
pages, filesystem snapshots or backups. A recoverable operational key proves no
such erasure. Shortening a buffer does not promise higher sustained throughput:
tombstone/certificate horizons still consume capacity. Issuance and renewal keep
their own separate lifecycle.

## Failure Modes and Qualification

Named tests cover refusal/replay/restore before positive paths: explicit disabled
and failed enabled providers; deadline boundaries and fractional sweeps; clock
rollback; lost response and expiry during signing; all revisions/capacity;
DB restore before/after handoff and erase; missing/tampered fence and metadata;
locked Vault never queries custody; exact/full/detached distinctions; unchanged
operator and audit class; scope equality across reserve/abandon; legacy refusal;
regressions for issuer, renewal and case owner consumers.

The development gate is the functional walk plus its offline trace predicates
and native-inspection adapters in disposable scratch. Deterministic deferred
publication must precede eventual acceptance in the adapter regression. These
checks create no retained campaign, archive or Git evidence controls. A passing
walk alone is insufficient: formal qualification must not be the first test of
the selected trace and HTTP/native result shapes.

A single development driver must pass both full-record variants, detached expiry,
restart, handoff, erase before until, reference read after buffer expiry, restore
and buffer-only under missing Memarium. Use short fixture deadlines. During this
stage create no formal campaign ID, manifests, evidence indexes, archives or store
publications. Keep only producer-owned current scratch diagnostics.

Only after all functional paths pass and fixes are reviewed/committed may the
same driver run with a formal evidence layer. Pin the source and qualifier before
capture. qualified iff contract/complete iff exit 0; unsupported families refuse.
The real daemon/Vault/SQLite relay/Memarium gate uses the relay receipt for Capture;
it does not repeat LLR-012 or Synapse. Fixture times prove mechanism; controlled
clock tests cover production horizons. Rust/Python named witnesses must execute,
not remain ignored or merely compiled.

The formal phase first reads current retention rules and measures capacity.
Campaign P015-011 preserves every formal failure in an attempt register and
returns to the development gate before another attempt. Existing 16/1/4 MiB and
aggregate limits stay fixed; new Git controls target at most 64 KiB including
superseded blobs. Loose, extracted and both-store fresh qualifications must agree.
Record owner, classification, inventory, dependencies/holds and minimum retention;
unknown stays unknown. Prior operator-only/recovery-export grants do not extend.

### Qualified scope and replica exception — 2026-11-17

The ordinary development walk preceded a fresh formal capture of the same driver
at Node `c15ec3e13` / Orbidocs `b3d63b30`. All full-record runtime/conformance
requirements passed, with identical loose, extracted and fresh two-store results.
The complete retained positive set is 96439 bytes. The first formal refusal
remains unchanged. Final review, full workspace gate and artifact cleanup passed;
fresh qualification also succeeded after removing the owned Cargo dev cache.
Evidence and exact scope:
`node:docs/evidence/matrix-opaque-envelope/2026-11-16-authoring-retention/README.md`.

The retention owner accepted one identity-bound isolation exception on
2026-11-16, recorded as closed policy/adoption data at
`node:docs/release/evidence-p015011-adoption.json` and explained in
`node:docs/audits/P015-011-ISOLATION-EXCEPTION.md`. All twelve inventory entries
passed fresh ordinary verification in both stores. Under OS-enforced denial of
primary and prior scratch, the other ten historical entries and the new
cause-only capsule retain full verification in their own scopes. Only the exact
P015-011 bundle and pinned qualifier have class `integrity-extraction-only`,
reason `platform-sandbox-nesting`; the isolated observation performs no domain
qualification. Qualifier filesystem hermeticity remains unproved.

The primary copy cannot be retired while that exception is open. Code enforces
the hold independently of artifact labels. Closure requires a new additive full
isolated adoption, preserving the original failed attempt and cause capsule.
The cheap nonnested alternatives required administrator authentication or
interrupting other work; no such environment changes were made. P035-020 owns
host-composed isolation as separate work. Exception/capsule/control bytes consume
the unchanged budgets. Final repository gates and the owned-cache cleanup passed
before closure. Global Whisper, private detached readback and P015-005 remain
separate. No merge or push was part of this closeout.

## Open Questions

None for the accepted full-record scope. The deferred detached reader activates
only with its first explicit consumer and needs its own contract and qualification.

## Next Actions

- Review the [DOK-11 candidate](participant-bootstrap-mandate.md#operations)
  before enabling the participant's first INAC consent under P015-010.
  P015-009 `bootstrap` prepares an exchange artifact. Its `consent`
  accepts one reply. Neither prepares or imports a parent delegation.
  For the proposed route test [BM06](participant-bootstrap-mandate.md#selection)
  with and without a signed child. Require a fresh decision after
  either generation change. P015-009 alone supplies no proof of
  terminal non-signing.
- P035-020: qualify host-composed isolation and close the exact exception through
  additive full isolated adoption; preserve primary until then.
- Activate private detached authoring readback/audit only for its first explicit
  consumer, with a separate P015/P036 contract and qualification.
- Keep P015-005, global Whisper and release readiness under their own gates.
