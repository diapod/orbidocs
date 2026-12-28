# Proposal 097: Fresh-Identity Onboarding and Messaging Readiness

Based on:

- [Challenge 097: Fresh-Identity Messaging Onboarding](../10-challenges/097-fresh-identity-messaging-onboarding.md)
- [Story 010: Message to a Friend](../30-stories/story-010-message-to-a-friend.md)
- [Proposal 024: Capability Passports and Network Ledger Delegation](024-capability-passports-and-network-ledger-delegation.md)
- [Proposal 034: Node Operator Binding](034-node-operator-binding-and-derived-node-assurance.md)
- [Proposal 050: Local Readiness Gate](050-local-readiness-gate.md)
- [Proposal 060: Messaging Middleware](060-messaging-middleware.md)
- [Proposal 076: Federation Identity and Network Selector](076-federation-identity-and-network-selector.md)
- [Solution 006: Capability Binding](../60-solutions/006-capability-binding/006-capability-binding.md)
- [Solution 027: Messaging Middleware](../60-solutions/027-messaging-middleware/027-messaging-middleware.md)

Related:

- [Story 013: qmail Task Pack](../30-stories/story-013-qmail-task-pack.md), for the
  narrow guided-UI profile comparison; this proposal does not qualify its model/VM
  execution or the whole task-pack story.
- [Proposal 026: Resource Opinions and Discussion Surfaces](026-resource-opinions-and-discussion-surfaces.md),
  for the separation of conformance, runtime and regression evidence.

## Status

`draft`

This document records the reviewed repair direction. Stage A is implemented in
Node and qualified by separate conformance, fresh-identity runtime and strict
Story-010 regression evidence dated `2026-10-12`. Its DTO schemas are canonical and
mirrored in Node. Stage B is implemented and locally qualified by separately
pinned conformance, fresh-identity runtime and strict Story-010 measurements dated
`2026-10-13`. The tracker records this bounded completion. The proposal's `draft`
status, broader component implementation and release qualification remain separate.

Retained evidence: `node:docs/evidence/messaging-onboarding/README.md`.
Implementation contract: `node:docs/development/MESSAGING-ONBOARDING.md`.

## Date

`2026-10-12`

## Executive Summary

Repair fresh-identity onboarding without granting sovereign authority automatically.
A passport-issue refusal for an issuer absent from the active federation root is an
authority boundary. A readiness read that treats "no configured blocker" as "ready"
is a separate defect.

The first stage provides a profile-aware, participant-specific evaluator, side-effect
free GET reads, a separate federation issuer fact, explicit operator preparation and
durable setup idempotency. Federation and Messaging steps may be deferred so that
unrelated UI work remains accessible with visible, truthful status.

The second stage always enforces typed local send authority. Generated profiles
are corrected; existing identities use explicit preparation or renewal. There is
no observation mode, legacy cohort, migration API or cutover. Lack of backward
compatibility is a deliberate decision before the first release. Migration after
release would be a new problem. Dated Stage A compatibility evidence stays historical.

Acceptance keeps three evidence classes separate: contract conformance, actual
delivery between fresh UI identities, and regression of strict Story-010. Existing
Story-010 delivery is an antecedent, not proof of the new onboarding path.

## Context and Problem Statement

### Inspected antecedents and evidence limits

Source review and a bounded local comparison on `2026-10-12` used Node revision
`16223992245f634bc2dedd5aeb266f79124b1885`. These are dated observations, not claims
that the proposed repair is already implemented.

| Fact | Source or retained observation | Consequence |
|---|---|---|
| Fresh UI identities with unlocked keys and active bindings were refused passport issuance because their issuer was absent from the root. Explicit test-root admission and restart let the same identities finish setup. | Identity owner API; `node:daemon/src/identity_host.rs`; `node:daemon/src/lib.rs` | Preserve the authority refusal; improve its presentation and preparation path. |
| Readiness and setup infer send readiness from the absence of a local-gate blocker. A profile with no required local passports can consequently appear prepared without a send passport. | `node:node-ui/src/handlers/user.rs`, `ensure_messaging_send_passport` and `messaging_send_readiness` | Derive readiness from positive evidence selected by the intended operation. |
| The normal outbound path does not currently enforce the local `messaging-send` passport. Existing signer, recipient-consent and transport checks are separate. | `node:daemon/src/endpoint_routes/common.rs`; `node:messaging-service/src/lib.rs` | Adding this check at execution is a behavior change, not merely a read-model fix. |
| `messaging-send` also appears in `inac-push@v1` passports restricted by `peer_node_ids`; `signing/messaging-send` is a signer delegation grant. | `node:daemon/src/peer_handler_tests.rs`; `node:capability/src/delegation.rs` | Capability id alone cannot select local send authority. |
| `first_incomplete_step` requires Messaging completion before `/app`. | `node:node-ui/src/handlers/user.rs` | Truthful readiness and explicit deferral must ship together. |
| `auto_ready_has_current_passport` checks capability, node, selected scope, expiry and locally recorded revocation, but not signature or current-root admission. An absent expected scope matches any scope. | `node:daemon/src/identity_host.rs`; issue-scope construction in `node:daemon/src/lib.rs` | Strengthen and reuse this mechanism rather than copying its current boolean result. |

The pre-repair strict Story-010 control passed 30 phases, including ordinary and recorded
message delivery without INAC preauthorization. The fresh-identity comparison used
Story-010 and a relocated guided-UI configuration derived from Story-013; it did not
run full Story-013, inference or a VM. It established the issuance refusal and the
readiness gap, not delivery between the fresh UI identities. Demonstration mailbox
items were not delivery evidence.

**Hypothesis:** a diagnostic `messaging-send` lookup returning 404 with
`purpose=messaging` may reflect profile selection rather than absence of an issued
passport. A new selector fixture must establish the exact cause; 404 alone is not
the local-authority predicate.

### Ownership and upstream meaning

Human agency and auditable trust become explicit preparation actions and evidence
at this layer; they do not create a new authority source. P076 owns federation root
admission, issuer semantics, org custody and restart-only activation. P034 owns
operator binding and its consent lifecycle. P024 and Solution 006 own passport
verification. P060 and Solution 027 own Messaging behavior and readiness inputs.
Node UI presents permitted transitions without inferring or creating authority.

This proposal determines the composition and evidence contract across those owners.
It does not rewrite normative authority, root custody, recipient consent or INAC.

## Proposed Model / Decision

### Options considered

| Option | Decision and consequence |
|---|---|
| Keep the current boolean or merely improve the issuance error text | Rejected: missing evidence would still appear ready and execution semantics would remain ambiguous. |
| Automatically admit every fresh identity into the root | Rejected: onboarding would cross P076's authority boundary. |
| A second wizard matcher or a permanent observation mode | Rejected: matchers drift and observation can indefinitely leave authority unenforced. |
| Shared evaluator, explicit authority/deferral and always-enforced typed send | Selected: explicit preparation fixes generated and long-lived development profiles; qualify delayed effects separately. |

### 1. Two delivery stages

| Stage | Included behavior | Explicit boundary |
|---|---|---|
| A: read and onboarding repair | Exact selection; shared evaluator; truthful GET; federation issuer fact; signed request; deferral; idempotent preparation; fresh-identity delivery acceptance | Existing send execution policy remains in force. Missing preparation is visible, not a new implicit send denial. |
| B: execution enforcement | Typed send authorization before admission and delayed effects, durable provenance, explicit retry and bounded retention | Separate conformance, fresh-identity runtime and strict Story-010 measurements under `MSG-ONB-001c-01` through `04`; no migration/cutover mode. |

An empty local-gate requirement list is not evidence of a valid local passport.
The Messaging preparation plan owns which roles and prerequisites it requests.
Omission from a generic gate must not accidentally mark a requested Messaging role
ready or turn it into `not-requested`.

The dated Stage A reports retain the then-current compatibility policy. Stage B
uses execution authority to select `compose`; legacy execution is no longer an
allowed path. Readiness and explicit deferral remain independent of unrelated UI
work, while existing recipient, INAC and signing checks remain in force.

### 2. Passport selection and compatibility

`MSG-ONB-001a` freezes a selection predicate over:

```text
capability + semantic profile + node + resolved caller + operation scope
```

The evaluated subject additionally includes participant identity and role. Evidence
must establish that the selected caller binding, Local Relationship owner and
routing subject belong to that participant; node-wide presence alone is insufficient.

| Meaning | Required distinction |
|---|---|
| Local application send authority | A local send profile and permitted operation/caller scope; not any passport named `messaging-send` |
| Recipient/peer push consent | `inac-push@v1`, including its peer and artifact restrictions; does not grant global local send authority |
| Participant envelope signing | `signing/messaging-send` delegation; evaluated under its own signing contract |

Top-level `capability_profile` and the profile discriminators in `scope.profiles`
are distinct fields; the selector must not conflate them. A local-send discriminator
is now frozen by 001a as `messaging-local-send@v1`. Its typed scope contains
`participant_id` and purposes `["messaging"]`, with exactly one profile and an
exact caller kind/label/subject key. Top-level `capability_profile` must be absent.
Scope extras are limited to `capability_id`, `module_id` and `issued_by`; the last
field is descriptive. Stage A's bounded profile-less class is historical. Stage B
accepts only `messaging-local-send@v1`; profile-less or legacy artifacts produce
`passport-profile-unsupported`, and readiness offers explicit `prepare`. INAC push
and signer delegation never substitute for local authority. Ambiguous scopes are
ineligible. Local receive retains `messaging-receive@v1`, `wizard-local-route`,
wildcard senders, purpose `messaging` and the exact owned route/grant; this does not
redefine pairwise recipient consent.

### 3. Shared evaluator and active-root evidence

Refactor and strengthen `auto_ready_has_current_passport` rather than introducing
an independent wizard matcher. Reuse existing signature, caller-binding, profile and
revocation mechanisms from Capability Binding; extract read-only decision logic
where the existing authorization pipeline also writes caches or audit records.

The evaluator consumes an immutable observation context containing one evaluation
time, the verified active root fingerprint, participant/node/caller, binding and
revocation revisions, passport candidates, relationship/routing facts and service
phases. It returns decisions and evidence without issuing, publishing, unlocking,
starting services, updating root files or writing preparation state.

Required checks include the exact selector, cryptographic signature, validity
interval, revocation and its freshness, live caller binding, and current issuer
authority appropriate to the selected profile. For local issuer passports, the
issuer must still be admitted by the active root. A valid historical signature
alone does not establish current authority. Do not generalize this rule into a
sovereign-root requirement for every participant-issued recipient-consent artifact.

Stage A uses the same composite revocation view for observation, auto-ready and
receipt retry. Its local read budget is 300 seconds after `checked_at`; absent,
future or older views cannot establish non-revocation. Known passport and delegated-key
target revocations remain decisive when stale. Evidence hashes both sorted sets.
Binding revision hashes include lifecycle withdrawal; this is a preparation read
policy and does not introduce Stage B execution enforcement.

Respect P076's typed participant/org subjects and custody rules. Org custodians
must not become independent sovereign issuers merely because their keys signed a
root pack. A staged replacement root has no runtime effect until verified activation
through restart. Cache keys/invalidation must include active-root digest and relevant
binding/revocation revisions; previous-root decisions cannot survive activation.

At execution in Stage B, reevaluate current authority before effects. An earlier GET
result is explanatory evidence, not a reusable authorization token.

### 4. Current read contract: `messaging-readiness.local.v2`

The canonical [readiness schema](../../schemas/messaging-readiness.local.v2.schema.json)
freezes this DTO. Related contracts are
[preparation](../../schemas/capability-passport-preparation.local.v1.schema.json),
[disposition](../../schemas/messaging-onboarding-disposition.local.v1.schema.json),
[request creation](../../schemas/issuer-admission-request-create.local.v1.schema.json)
and [signed request](../../schemas/issuer-admission-request.v1.schema.json).

| Field | Contract |
|---|---|
| `schema` | Constant `messaging-readiness.local.v2` |
| `federation_issuer_status` | Sovereign membership only; a limited grant does not make this ready |
| `issuance_authority_status`, `issuance_authority_kind` | Usable bounded or sovereign issuance, with a closed `sovereign | delegated | none` kind |
| `roles.receive.receive/role-prepared`, `roles.receive.receive/open-consent` | Separate local role and any-sender consent facets, with identical meaning on both paths |
| `subject` | Participant id, node id and resolved caller identity |
| `requirements` | Selected preparation profile and plan revision |
| `roles.send`, `roles.receive` | Separate status, reasons and evidence, with participant owner and route association where required |
| `setup/status` | Derived conjunction of the plan's required role/prerequisite evaluations |
| `observed_at` | RFC 3339 evaluation time shared by the observation context |
| `evidence` | Active root federation/version/digest, selected passport ids and profiles, binding id/revision, revocation revision/freshness, relationship owner, routing binding and service/storage phase |
| `allowed_actions` | Server-selected `{rel, method, href}` transitions allowed for this subject under the current policy |

Status is the closed set `ready | blocked | unknown | not-requested`:

1. `ready`: all required predicates have positive current evidence.
2. `blocked`: at least one required predicate has a demonstrated blocker.
3. `unknown`: no demonstrated blocker, but at least one required predicate cannot
   be evaluated with sufficient evidence.
4. `not-requested`: the selected plan explicitly does not request this role or
   Messaging as a whole. It is not a substitute for deferring a blocked request.

The aggregation order is: explicitly unrequested plan -> `not-requested`; otherwise
any required `blocked` -> `blocked`; otherwise any required `unknown` -> `unknown`;
otherwise all required predicates satisfied -> `ready`. An absent or malformed plan
is `unknown`, not an empty successful conjunction. Do not persist a redundant setup
status that can diverge from its inputs.

001a freezes a closed reason enum and its evidence mapping. Its codes
cover `issuer-not-admitted`, `passport-missing`, `passport-ineligible`,
`passport-signature-invalid`, `passport-expired`, `passport-revoked`,
`revocation-state-unavailable`, `binding-missing`, `binding-inactive`,
`participant-owner-mismatch`, `route-missing`, `service-not-ready`,
`storage-not-ready`, `contactability-not-ready`, `key-locked`, `root-unavailable`
and `observation-failed`. Stage B adds `passport-profile-unsupported`,
`revocation-view-stale`, `guard-unavailable` and `unattributed-entry` to the same
protocol enum used by HTTP, readiness, AD and outbox. Human-readable detail does not create additional reason
codes. The enum must distinguish a known blocker from unavailable evidence.

`allowed_actions` supplies such transitions as defer, resume, request admission or
prepare and compose, when currently permitted by the execution evaluator. The fixed relations are
`defer`, `resume`, `request-admission`, `prepare` and `compose`. UI clients
must not reconstruct them from status alone. Mutating endpoints independently
revalidate their authorization; presenting an action is not an authorization grant.

### 5. Federation issuer fact and deferred onboarding

Add `federation_issuer_status` to `WelcomeReadiness` as a separate fact/step following
the Node UI README's "Adding a Wizard Step" pattern. Its result identifies the
evaluated participant, active root and relevant issuer role; admission and local key
availability are distinguishable inputs. Messaging and future passport-issuing
features consume this fact. P076 remains its semantic owner.

Store an explicit onboarding disposition, keyed by participant and plan revision,
separately from evaluated authority and readiness. Deferring Messaging or federation
preparation permits entry to `/app` after the other required identity/key/binding
steps. It does not set Messaging complete, modify root trust or invent a passport.
The app retains the blocked/unknown status, evidence and a resume action across
navigation and restart. A changed plan requires an explicit disposition policy.

A narrow Story-013-derived profile can therefore remain usable without claiming
Messaging readiness. The preparation gap is visible; unrelated work is not gated by
it. Another participant cannot inherit either readiness or a deferral decision.

#### Guided deferral and return

The host-only P024 permission `messaging.participant.setup-disposition` permits a
[private comparison](../../schemas/messaging-setup-disposition.local.v1.schema.json)
and [observation](../../schemas/messaging-setup-disposition-result.local.v1.schema.json)
of this choice. It grants no setup, issuance, contact, service, readiness or
transport authority. The selected local primary needs an active session,
lease, signed operator binding and the original permission generation.
An observation appends nothing. A defer or resume command compares the
version from that participant’s displayed choice under the same writer
as ordinary disposition changes. Bind the version to the participant,
the current preparation plan and the complete bounded decision history.
A change and reversal still invalidate a stale control. Do not select
an actor from input. Check authority at the final write and on release.
Loss of a reply requires a fresh observation. Never replay a decision
from history or equate returning to setup with retrying a service step.

### 6. Signed, non-authoritative issuer-admission request

Use a participant-signed request in the separate domain
`orbiplex.federation.issuer-admission-request.v1`. Freeze canonical encoding and
signature verification in 002 using existing signing primitives. The implemented
encoding is canonical JSON with `signature` omitted, preceded by the UTF-8 domain
and one NUL byte. Request expiry is bounded to 15 minutes; review retains at most
1024 public requests and refuses nonce replay. Review records are non-authoritative. The signing path
for this request must be narrowly permitted without granting passport-issue authority
or widening the general signer allowlist.

The signed payload binds participant id/key reference, node id, federation id,
intended operator audience, requested role/purpose, base root version/digest,
`issued_at`, `expires_at` and an unpredictable nonce. It contains no private keys,
unlock phrases, recovery material or other secrets. Verify identifier/key agreement,
signature/domain, audience, node/federation, expiry and replay before processing an
operator decision; root changes require renewed review of the request's context.

The signature proves key possession and the content of the request. It does not
prove eligibility or grant authority. The operator's explicit decision and P076
root procedure remain separate, including signed higher-version activation through
restart. A request must clearly disclose the requested role; ordinary Messaging
intent must not silently become a request for sovereign status.

Requests may be deferred or declined. Limited grants to ordinary participants are
an unresolved P076 policy, not a new issuance shortcut in this proposal.

### 7. Idempotent preparation and auto-ready convergence

The daemon owns a durable coordinator shared by wizard setup and configured
auto-ready. Its canonical issuance intent includes node, participant, capability,
profile, scope digest and plan revision. A caller idempotency key is bound to that
intent; reuse with different input is rejected. Equivalent issuance slots are
serialized/deduplicated even when two callers supply different request keys.

Named local routing-subject selection and creation are also serialized at the daemon
identity owner. Two fresh UI setup jobs must converge on the same owned route before
forming the receive-passport intent. UI POST returns before background setup ends;
acceptance waits for both terminal audit records and verifies one receive passport.

The coordinator stores intent/result association in the same private atomic artifact
as passport issuance, before installation. The intent also includes relative expiry;
keys are participant-scoped, bounded to 128 bytes and retained up to 64 per intent.
Wizard and equivalent local-send auto-ready preparation use a 90-day expiry. A
prepared record cannot be deleted through the normal artifact API, but can be revoked.
Process-crash recovery is qualified after the durable artifact appears and before
the client consumes the response; power loss and directory fsync remain outside this
qualification. Concurrent POSTs and restart/retry return the same issued passport
for the same successful intent. Partial preparation resumes remaining steps without
duplicating completed issuance or publication. This is not a distributed transaction
across all services.

For local send, look up the participant's preparation key across sovereign
and delegated issuance before choosing a new effect. A retained receipt
under the other authority cannot authorize a second issuance. Refuse an
ambiguous match or an incompatible intent. The caller set is part of the
delegated intent. The original two-caller template and its ordering remain
canonical when both callers are selected or the legacy request omits them.
An explicit singleton grants only that caller. Reject duplicates, unknown
callers and empty sets. A legacy receipt which actually granted both cannot
serve as evidence for a singleton.

A full receipt still accepts its exact keys. Never evict an older key to
make room or allocate another child to evade the bound. The delegated owner
retains receipts for 30 days after child expiry. Beyond that horizon absence
cannot establish that an earlier setup did nothing. Before committing a
delegated result, verify the actual child and its parent against the current
root and status, then recheck the participant and local binding.

An old receipt is historical evidence, not proof that its passport is still usable.
Expiry, revocation or changed root are reevaluated. A new authorized preparation
requires a new plan revision where appropriate; a retry must not resurrect withdrawn
consent or override binding revocation.

Auto-ready keeps its existing explicit configuration and participant/key constraints.
It uses the same evaluator and coordinator for configured prerequisites, preserves
withdrawn binding history, and never performs issuer admission. Its role is a bounded
route to the same evaluated preparation state, not an alternative trust policy.

#### Reviewed setup and recovery

MSG-ONB-011 adds a local-primary contract for the whole setup choice.
The qualified issuance receipt in §7 still identifies only one passport.
A person must be able to discover which other changes occurred after a
lost reply without submitting the setup again.

1. An explicit review request binds the admitted participant and node,
   operation, exact revision of the proposed settings, current operator
   binding and applicable preparation plan. Show the selected route or
   creation intent, issuance scope, service changes and any publication
   of a contact handle. A pseudonymous choice cannot publish a handle.
   A changed review invalidates prior approval.
2. The daemon owns the stable operation reference and review digest.
   Bind each effect to that approved intent and its purpose. Reuse
   existing issuance slots, route ownership and downstream decisions.
   Check the original subject, selection, signed binding, current
   authorization and applicable input revisions before each new effect,
   including background work. A later operator cannot inherit a job.
   A step must account for its own earlier committed changes when
   comparing revisions.
3. An authorized read reports each applicable step as pending, confirmed,
   refused or uncertain. Derive results from owner evidence. A missed
   acknowledgement, fresh audit observation or current readiness alone
   cannot establish that this operation published a handle. Reconcile
   uncertain work with the responsible owner before offering another
   attempt. No read, restart or return to an earlier page may dispatch
   an effect. A duplicate approval resolves the same operation.
4. Before enabling the flow, specify and enforce private capacity,
   expiry and replay bounds for each retained item. Reserve recovery
   space before dispatch. Expired or missing history grants no retry.
   Keep the operation reference opaque and out of URLs and diagnostics.
   Test concurrent approvals, changed review, replacement away and back,
   loss before and after each commit, restart, bounded refusal and
   recovery without repeating a completed effect. Exercise delegated
   and sovereign preparation separately.

Route creation requires a verified empty selection for this participant
or the initial unconfigured state. An unreadable draft, foreign owner,
ambiguous choice or unsupported route must stop preparation. A setup
request cannot silently choose the first entry or replace a missing
choice in a populated selection. Verify current routing custody separately
from structural validation.

A queued caller must check the original session, selection and signed
operator binding again after waiting and before requesting a new effect.
A credential refresh, redirect or transport failure cannot repeat a write
in the background. Require the exact owner's acknowledgement for the
requested subject and purpose. A lost or mismatched response requires
reconciliation. Caller checks alone cannot authorize an owner commit.

This prerequisite leaves the earlier evidence and explicit deferral path
intact. The UI consumes the owner's review and result. It cannot infer
them from its audit log or retain a second effect journal.

#### Effect attempts in a reviewed operation

The daemon freezes the ordered purposes at review. Start with send
preparation and route selection. Include receive preparation only for
sovereign issuance. Missing authority blocks preparation. Then save
contactability and enable Contact Catalog. Only a public handle includes
attestation and publication, in that order. Enable Messaging last.
Confirming a configuration write alone cannot claim service readiness.
A required restart remains visible in the readiness projection.

An approval addresses the original reviewed operation. The host may
advance an approved plan only across a confirmed prefix. Repeating the
approval reads that operation without selecting a new purpose. A purpose
starts at attempt one. Reserve space for its outcome and persist the
start before dispatch. A started attempt with no final answer remains
uncertain even after a crash before the actual call.

| Verified observation | Result for that purpose | Further action |
| --- | --- | --- |
| Committed effect or exact durable owner receipt of fulfillment | Confirmed | Preserve the result and continue only after fresh checks for the next purpose |
| Owner refusal with no remaining possible commit | Refused | Terminal for this operation |
| Owner proves absence and excludes any later commit of this attempt | Pending with explicit retry available under the retained bound | Require the exact closed attempt and fresh checks before allocating its successor |
| Timeout, missing answer, current readiness alone or inaccessible owner | Uncertain | Reconcile with that owner, without dispatch |
| Wrong review, operation, purpose or attempt | No change | Reject the input |

A verified late outcome may be recorded for the original subject after
a selection change. It cannot grant access to the replacement or dispatch
more work. Recovery must verify completeness against a protected head.
Replaying an intact prefix alone cannot establish that its tail was empty.

#### Private setup checkpoint

The local-primary supervisor selects the authenticated participant's
partition. Check the current selection, session, Vault lease and action
authority again at the owner write. Persist the exact review identity
and ordered starts and observations inside the participant Vault. Keep
the protected head independent of the SQL file. Loss of either one
prevents new work. Only fresh enrollment may create the empty owner.
Existing installations require an explicit adoption path before rollout.

The local baseline reserves eight reviews per participant. Each review
covers at most eight purposes and three attempts per purpose, with one
start and one final observation per attempt. Retain at most 48 such facts
per review. Reserve space for all remaining facts at admission. Limit
the plan to 2 KiB, a fact to 256 bytes, the private book to 128 KiB and
the encrypted checkpoint to 512 KiB. These are storage limits. The
number of attempts never grants permission to repeat a call.

The review window ends 24 hours after creation, exclusive. An unchanged
review retains its operation and original expiry. A new review prevents future
starts under earlier approvals. An uncertain attempt blocks replacement
during this window. A fresh selection may read the original participant's
outcomes and reconcile an exact outstanding attempt. It cannot inherit
authority to begin another step. A read or restart cannot extend expiry.
Expiry never proves absence of an effect. Filter expired reviews on
every opening, including before the maintenance worker runs. An ordinary
successful write also compacts the book.

A public review reserves one private control passport of up to 8 KiB
inside the same book budget. Only the current review can hold one.
Persist it in that review's sealed slot together with the verified
attestation outcome. Bind the proof to the original start digest and
the typed passport. Check that binding on every opening. A start alone
does not confirm control. Reject a bare confirmation digest.

Apply the [bound result checks](061-contact-attestation-service.md#checking-a-bound-result)
before taking the writer. Keep the saved contact draft stable and
recheck the live decision, snapshot freshness and exclusive deadlines
at commit. Never retain the OTP or the transport envelope. Supersession
drops the passport and keeps only the outcome and its digest through
the original review deadline. Expiry removes the slot. Neither an
earlier confirmation nor a passport in storage authorizes another
step. Revalidate evidence before any subsequent disclosure.

#### Reclaiming idle setup reviews

Keep one participant-sealed slot per review and a participant-sealed
header even when all slots expire. The header protects continuity of
Vault access. The S020 partition rotation needs only a separate sealed
schedule containing the observed time floor and ordered deadlines.
Bind it to this purpose, partition, Vault revision, header and exact
ordered ciphertext inventory. Opening with a lease must also compare
the deadlines to the private reviews. File size and slot count may be
observable locally. Export neither to maintenance counters.

With no session or unlocked Vault, a turn checks at most eight slots.
Remove the expired prefix at or after its exclusive deadlines. Preserve
each remaining ciphertext unchanged. Reject time regression, changed
state before removal and missing or inconsistent protection. Persist
the raised floor with the remaining schedule. An interrupted durable
removal must complete against the exact old and new heads before any
read or write. Reclaiming setup work cannot start, confirm or retry a
service action. An unavailable neighboring work store cannot suppress
this pass. This bounds work per turn, not wall time during downtime.

A legacy single envelope with a valid protected head remains readable
with a lease. Its first authorized write installs slots and timers in
the same checkpoint transaction. Maintenance cannot infer a missing
schedule or reclaim those legacy bytes before conversion. Installations
without a setup owner still require explicit adoption before rollout.

The review digest binds a new random operation, subject and selection
generation, preparation revision, exact signed binding, issuance mode,
authority, route, contactability and service inputs, visibility, attempt
limit and time bounds. Derive a separate request key for each purpose
and attempt from that operation and review digest. Only a verified
observation for this key may resolve the corresponding start. Keep a
digest of its proof and refuse inconsistent replay. Recovering a pending
head can confirm a stored start. It never authorizes redispatch.

#### Inputs to passport preparation

Before review and again before starting a passport purpose, derive the
participant from the admitted session. Match the current selection
generation and the exact signed local binding. Pin the node, federation,
active root pack version and digest, preparation revision, requested
caller set, local send profile and requested lifetime. Delegated issuance
also binds the exact currently usable local-send delegation. A grant
without the corresponding live local key cannot justify this selection.
A status refresh can invalidate the current check without changing the
durable identity of the selected parent.

Bind the complete saved contactability draft separately. For sovereign
issuance the receive scope covers one existing routing subject or a
symbolic result of this operation's route selection. The latter must
resolve to the verified owner receipt before requesting a receive
passport. An address supplied by the UI cannot fill this slot. Delegated
setup includes no receive issuance.

Pin the proposed contactability save separately from the retained draft.
Derive visibility from the same validated choice. Pseudonymous setup
discards unused handle text. Public setup includes one trimmed handle,
its kind and draft attestation status. Bind the subject and the complete
save request in domain `orbiplex.messaging.setup.contactability.v1`.
Route creation uses the same symbolic slot as receive preparation.
Before saving, substitute only the verified route from this operation.

At review and before the first send preparation, pin the P091 enable
plans for Contact Catalog and Messaging in that order, in domain
`orbiplex.messaging.setup.services.v1`. Both plans must describe the
same source set, descriptor revision and expected settings bytes.
Withheld eligibility or a busy owner prevents starting. An unavailable
owner cannot be treated as an empty configuration. An already enabled
service needs no extra write. Keep both the selected setting and its
observed value in the reviewed plan. The initial pair cannot authorize
a later configuration write directly. Enabling Contact Catalog can
itself change the source revision. Bind each successor to the exact
verified effect of its predecessor and recheck other inputs before use.

Capture owner inputs outside the private checkpoint writer. Recheck the
selection, signed binding, draft generation, root, delegated status and
remaining live grants at the write. A concurrent change or unavailable
witness prevents release. A committed send start can release one request
with the stored attempt's key. This request is input to the issuer's
own authorization checks. It is neither evidence of issuance nor a
permission to issue after authority changes.

#### Preparing the participant review

Grant `messaging.participant.setup-review` separately from history and
approval. This is a private P024 host route for a selected local primary
with a current session and an unlocked lease. Each confirmed reservation
binds the [proposal](../../schemas/messaging-setup-propose.local.v1.schema.json)
to that subject. The only caller choice is pseudonymous contactability or
one draft public email address or phone number. Reject extraneous fields,
an invalid handle or a noncanonical value instead of silently changing
the proposed contact. Neither the subject nor a target route can be
supplied as authority.

Read the signed binding, issuer, route and settings through their owners.
Check the command before capturing those inputs, again after capture and
at release. Serialize the short private write with permission and lease
changes. At commit check the selection, input witnesses, monotonic clock
and exclusive command deadline. No step may start. A repeated request for
the same current inputs returns the same ticket and deadline. Different
inputs cannot supersede an uncertain effect.

The [review](../../schemas/messaging-setup-review.local.v1.schema.json)
shows the proposed contact, route creation or exact existing routing
subject, and one current operation with its ordered steps. Each service
step requests enablement. Show publication separately from saving a
draft. These details belong only in the current private view. Never
expose the contact through history or diagnostics. On a lost response,
recover the ticket through history. Re-present the same proposal to see
the details again. Compare the returned ticket before allowing a
separate approval. Neither route grants approval or dispatch.

The [protected change action](095-node-ui-interaction-layer.md#local-primary-messaging-preparation)
returns to contact choice without calling a setup command. Recheck
the current operation before showing any prior contact. A change
requires another review before approval. Any effects already recorded
remain in history. A new selection cannot replace an uncertain attempt.

#### Approval and first dispatch

The private P024 capability `messaging.participant.setup-approve` is
independent of proposal and history grants. The
[approval](../../schemas/messaging-setup-approve.local.v1.schema.json)
names the operation and digest shown by the review and repeats its
exact contact choice. Reject an unknown pair. Derive all other inputs
again before the first start. The caller cannot select a step, supply
authority, retry an attempt or report an outcome.

Recheck the original command, selection, lease, contact, route, settings
and issuance authority at start. Commit the first attempt under the
protected head before releasing the issuer request. Let go of the
configuration and private checkpoint locks before contacting the issuer.
Do not wait for the signer under the session lock. After waiting for
the issuer, recheck the original binding and selection, issuance mode,
root, draft, applicable delegation and live command. Check again before
signing and before the durable issuer write, including adoption of an
existing passport under a new request key.

An installation manager may authorize a separate enrolled sovereign
preparation. Bind the grant to the selected participant, operation,
review digest and initial Vault head. Require explicit permission for
an absent initial head. Permit only the reviewed send and receive
passports and the local route selected by this preparation. Reject
delegation, a different installation, a changed head or an expired
lease. Check the original grant before each effect. A new route advances
the expected head only after durable installation. Verify the selected
head again at receive issuance. Do not fall back to the operator signer.
Opening history after restart grants no further key use.

Require a unique durable receipt for the exact participant and attempt
key in the reviewed issuance family. The persisted send passport must
match the actual issuer response, local node and any reviewed parent.
Bind the private proof to the JCS array of domain
`orbiplex.messaging.setup.send-receipt.v1`, participant, request key
and passport. Store only its digest in the setup checkpoint. A missing
or conflicting receipt, or interruption before settlement, leaves the
attempt uncertain. It cannot authorize redispatch.

The [outcome](../../schemas/messaging-setup-outcome.local.v1.schema.json)
shows only that operation and its steps. Require live access again at
release. Repeat approval reads the recorded operation without invoking
the issuer or selecting route creation, even after response loss. A
confirmed send step says nothing about service readiness. Continuing
the approved sequence and reconciling uncertainty require separate
owner checks.

#### Selecting a local route after send

Only the original dispatch continuation with a verified send receipt
may advance after recording that receipt. Capture the reviewed inputs
again, including the post-issuance owner snapshot, and require the same
durable inputs and live approval through the next start. A duplicate
approval, history read or reconciliation cannot supply a continuation.

A saved selection requires that exact active routing subject in the
participant's operational Vault with this node as custodian. An empty
reviewed draft permits ensuring the named Messaging slot. Reuse its
unique active local entry. If absent, prepare a fresh entry under the
existing creation lock and recovery policy. An ambiguous slot, foreign
custodian, unavailable Vault or orphaned snapshot blocks creation.
This local step never advertises a node or publishes a routing binding
to Seed Directory. Any such publication requires its own disclosed
effect and authorization. The earlier HTTP wizard does not establish
that authorization for this port.

Before installing any new snapshot, commit the route start with an
expected receipt digest. This is a private commitment to the JCS array
of domain `orbiplex.messaging.setup.route-receipt.v1`, participant,
node, attempt key, Vault entry identifier and routing subject identifier.
Include it in the existing fact budget. Recheck the live approval,
selection, signed binding, draft and issuer before sealing and again
before installing a new snapshot. Only the exact active entry reopened
from the current Vault can confirm the step. Verify the corresponding
snapshot and synchronize both files and their directory entries before
recording confirmation. The proof commits to local custody and
selection, without claiming who originally created that entry.

An interruption leaves the start uncertain. Under the separate
reconciliation grant, an owner may inspect the original pinned entry
without creating or changing a route. A different entry under the same
label, missing key, missing entry or mismatched digest leaves uncertainty.
A successful lookup cannot start the next step. Later consumers must
resolve this same commitment under current custody before use. Never
use a handle or address from a return form to fill that slot.

#### Preparing receive on the selected route

Only sovereign setup includes this step. After confirming the route,
the original live approval may use that same entry for local receive.
Reopen the pinned entry under its original selection attempt and
check the reviewed inputs again. Construct the exact receive request
from the reviewed template and that routing subject. An existing
address in the reviewed draft must still match. No client supplies a
replacement address, profile or scope.

Before dispatch, record a private scope commitment in the receive start.
Use the SHA-256 digest of the JCS array
[`orbiplex.messaging.setup.receive-scope.v1`, typed scope], omitting
only the top-level `issued_by` metadata as in ordinary preparation.
Reserve `p097-receive-v1:` for this path alone. Append the `sha256:`
base64url digest of the JCS array
[`orbiplex.messaging.setup.receive-alias.v1`, receive attempt key,
reviewed authority digest, scope commitment]. Keep both the scope
pin and issuer alias out of the participant response.

Require the same installed and historical Vault snapshot at start,
before signing and through any issuer write, including adoption of an
existing passport. Serialize the final check and write against Vault
installation. Release the installation and session locks before
waiting for the signer. Contention or a changed snapshot cannot
authorize issuance. After a durable start, failure to obtain a
verified receipt leaves the step uncertain.

Settlement requires a unique signed sovereign receive passport with
the committed scope. Bind its proof to the JCS array
[`orbiplex.messaging.setup.receive-receipt.v1`, participant, receive
attempt key, passport]. Historical lookup uses the sealed scope pin and
issuer record. It does not reopen a route, assert continuing custody,
save the draft or enable any service.

#### Saving reviewed contactability

The original approval can save the draft after route confirmation for
a delegated issuer, or after receive confirmation for a sovereign
issuer. Reopen the selected route from the original private pin.
Check that the reviewed draft still selects this address or that the
reviewed empty slot permits its substitution. Resolve that slot in
the approved contact choice. Use the ordinary draft schema, the
selected participant and the issuer review clock for `updated/at`.
Saving this file cannot enable services, attest a handle or publish
a directory entry.

Before replacement, seal the SHA-256 digest of the JCS array
[`orbiplex.messaging.setup.saved-contactability.v1`, participant,
save attempt key, complete draft] in the start. Only this receipt
can settle that step. Keep the handle, route, draft and private pin
out of the operation response.

Serialize replacement with other local draft editors. Check the
snapshot generation even when another editor restored the same
content. Compare the parsed file with that snapshot and keep
route custody stable through replacement. Recheck session, selection,
expiry and issuer authority immediately before installation. Hold the
session guard through the atomic replacement and snapshot update.
Release it before synchronizing the directories. A missing success
response after start leaves an uncertain attempt.

For recovery check that the installed draft matches the
selected participant, save key and pinned digest. Verify both the
owner snapshot and disk and synchronize before confirming. This
proves fulfillment of the exact request. It cannot identify which
writer installed identical contents or prove a superseded save.
A changed, missing or inaccessible file cannot settle the attempt.
Observation never restores a draft or dispatches the next step.

#### Enabling Contact Catalog after saving the draft

Only the live continuation that replaced the draft may use the
new snapshot for the catalog step. Keep the approved inputs and route
unchanged. Settle the save, then compare both P091 plans again under
the configuration writer before recording a catalog start. Check the
exact installed route and saved draft generation, disk contents,
selection, session, lease, binding and issuance authority. A later
edit, even one that restores identical draft bytes, invalidates the
continuation. A changed source cannot silently replace the reviewed
plan.

The start pins the [P091 eligibility receipt](091-file-backed-configuration-and-explainable-composition.md#existing-middleware-onoff-remains-behind-the-shared-interface)
for the catalog attempt. Recheck authorization under writer ownership
at the decision. For an already enabled catalog confirm the exact plan
without saving settings or requesting a start. For a changed decision
the existing supervisor owns application. Require a live permit when
reserving it and release the participant locks before runtime work.
A confirmed step describes durable eligibility. Inspect current service
readiness separately, including any operator stop or required restart.

If settlement was lost, match the same retained receipt after restart.
A later disable can coexist with historical confirmation of a write.
An interrupted observation of an already enabled catalog needs the
original plan still to match. Neither observation can change a setting,
start a component, attest or publish a handle, or enable Messaging.

#### Enabling Messaging after the catalog

In pseudonymous setup only the continuation holding the confirmed
catalog result may start the last step. The initial paired plan
commitment covers both services against the original inputs. Apply
[P091 ordered planning](091-file-backed-configuration-and-explainable-composition.md#existing-middleware-onoff-remains-behind-the-shared-interface)
to predict the Messaging plan with exactly the reviewed catalog
decision in effect. Keep the saved draft generation, route, issuer
and live approval checks from the catalog step. Record the separate
Messaging attempt and receipt. Confirm an already enabled service
without writing or starting it. In public handle setup the attestation
and publication must both precede this step.

Observing either service after a lost response may confirm that
purpose only. A matching historical receipt can survive subsequent
settings changes. A no-write observation still needs its exact plan.
Never dispatch, apply a setting or infer runtime readiness on return.

#### Public contact challenge after catalog enablement

A saved public draft and enabled catalog do not authorize disclosure
of its handle to an attestor. Before starting `AttestHandle`, require
a separate participant decision covering the exact draft, participant,
selected provider and current verified service binding, contact-control
purposes, time window and operation. Require the selected provider to
support [recoverable OTP challenges](061-contact-attestation-service.md#recoverable-otp-challenge-address).
Use that attempt's private key for correlation and preserve enough sealed
input to reconstruct the exact request, including both timestamps.

Require separate P024 grants for both commands, a current selected
local primary and an unlocked lease. Bind the
[provider selection](../../schemas/messaging-setup-contact-propose.local.v1.schema.json)
to `messaging.participant.setup-review-contact`. Its
[private response](../../schemas/messaging-setup-contact-review.local.v1.schema.json)
contains the decision digest. Only
`messaging.participant.setup-approve-contact` can accept an
[explicit approval](../../schemas/messaging-setup-contact-approve.local.v1.schema.json)
of that digest for the same provider. Return only the
[retained operation](../../schemas/messaging-setup-contact-outcome.local.v1.schema.json).
Neither the earlier setup approval nor readback can send a challenge.

Only offer this decision after the saved public draft and the catalog
change have both been confirmed. Select one provider node explicitly.
Query Seed under sovereign verification for that node and the role
corresponding to the handle kind. Send no handle, participant or
operation identifier to Seed. Require one matching entry with an
expiring signed passport, both protocol schemas, the bound challenge
mode and an HTTPS origin without credentials, path or query.

Display the participant, entered handle and normalized delivery
target, purposes, provider identity, origin, role, passport and time
window. Use the original setup opening and the earlier of the setup
deadline and role expiry. Bind the decision to the exact saved draft
receipt, verified provider projection, complete request, derived
challenge address and normalized target. Rebuild these inputs before
accepting the decision. Recheck the installed draft generation and
disk bytes after discovery, holding the draft stable through start.
Require current selection and permission through dispatch. Preserve
the digest with the start in the existing protected review history.
Do not copy the handle into a second journal.

On a lost create reply, derive the address locally. Never re-send the
request on review, observation or restart. After a selection change,
the same participant with fresh permission may recover the address
of a started attempt from matching inputs. An earlier review cannot
authorize a new start. Refuse recovery on changed or missing inputs.
The participant can supply a
delivered code only for that address under renewed live checks. A code,
challenge address, accepted delivery or existing catalog entry cannot
confirm the step. Verify the provider's control passport and its exact
request, challenge, subject, contact, purposes and authority before
confirming. A consumed attempt with an uncertain issuance remains
uncertain. Handle publication remains a separate approved effect.

#### Presenting a delivered code

Admit a [private redemption](../../schemas/messaging-setup-contact-redeem.local.v1.schema.json)
only under `messaging.participant.setup-redeem-contact`. Require the
original operation, review, provider and contact decision digest plus
the eight delivered digits. Bind this exact command in memory. Persist
neither the code nor a fingerprint of it. Keep the body out of URLs,
diagnostics, redirects, automatic retries and provider discovery.

Reconstruct the original address from a started attempt. No caller
can substitute an origin, handle or challenge. Reserve one redemption
handoff per attempt in its protected slot before releasing the POST.
Check the installed route, draft, catalog, current participant, live
permission and provider again at the corresponding effect boundaries.
Reserve no second send on concurrent submission, replay, timeout,
restart or an ambiguous provider refusal. A crash before dispatch can
therefore leave this attempt uncertain. Only a separate verified
absence decision could permit a new attempt.

Return the [retained state](../../schemas/messaging-setup-contact-redemption.local.v1.schema.json)
without echoing the provider response. A lost or invalid result cannot
confirm control. A confirmed attempt remains available through ordinary
history. Neither outcome authorizes publication.

#### Publishing one controlled handle

Only the current local primary can approve this effect. Keep the three
host-local P024 purposes separate, with no federation advertisement,
automatic continuation from redemption or caller-selected service URL.

* [Review](../../schemas/messaging-setup-publication-propose.local.v1.schema.json)
  under `messaging.participant.setup-review-publication` reopens the exact
  saved public draft, installed route and control passport in the current
  protected review. Show the [decision](../../schemas/messaging-setup-publication-review.local.v1.schema.json)
  including the normalized handle, participant, attestor, invitation-only
  route, scope, validity and local destination. The initial sequence is
  one. Updating another listing requires a separate revision contract.
* [Approve](../../schemas/messaging-setup-publication-approve.local.v1.schema.json)
  under `messaging.participant.setup-publish-handle` binds the operation,
  setup review, saved draft receipt, complete unsigned claim with its empty
  signature value and the verified control evidence, in that order after
  `orbiplex.messaging.setup.publish-handle.v1` in a JCS array hashed with
  SHA-256. Use the passport issue time to reproduce the claim document.
  Check live authority and validity against the current owner clock at
  approval and dispatch. The original signed authority and the claim
  must still pass P058 admission. A new review never backdates authority.
  Pin the digest of the complete signed claim before dispatch. A duplicate,
  stale or interrupted approval cannot release a second request.
* [Observe](../../schemas/messaging-setup-publication-observe.local.v1.schema.json)
  under `messaging.participant.setup-observe-publication` can recover a
  started attempt with current read permission, even after a restart.
  Address the authenticated local read from the protected evidence only.
  No discovery, signing, POST, renewal or replay of the handle is allowed.

In a supervised session, derive choices from the first incomplete step
of the validated setup history. Keep the supervisor's original grants
and the selected review on the host. A review may be inspect-only.
Withhold it if the setup, claim or issuer delegation expires during
presentation. A changed review requires a fresh selection. Replacing
a grant for the same purpose requires a fresh supervised session.
An uncertain publication offers only observation. After confirmation,
the current primary can decide separately whether to finish setup.
These permissions do not authorize contact verification.

Both the [write result](../../schemas/messaging-setup-publication-outcome.local.v1.schema.json)
and [observation](../../schemas/messaging-setup-publication-observation.local.v1.schema.json)
return only the protected operation summary. Credit only the exact P058
stored claim. A lost reply, different listing, refusal or unavailable
catalog cannot establish absence. A confirmed historical write does not
imply that the handle is still discoverable.

#### Enabling Messaging after publication

The explicit [finish request](../../schemas/messaging-setup-finish.local.v1.schema.json)
requires the local P024 permission `messaging.participant.setup-finish-public`.
It selects one operation and its review digest. It supplies no service key,
route, contact value or replacement settings. Neither approval of publication
nor observation of a saved claim can enable Messaging.

At the original public review, include the commitment to the complete
Messaging plan P091 derives for the state **after** enabling Contact Catalog.
Use the unchanged plan if the catalog was already enabled. Keep the original
two-plan commitment too. The derived plan is covered by the same review and
never supplied by the caller. Older reviews without this binding remain
readable and cannot authorize this continuation.

Require the original live selection, binding, route and exact saved draft.
The current protected history must confirm every earlier step including
publication of the exact signed claim. Publication is a historical fact,
not a new check of discoverability. Check the catalog is still enabled and
the reconstructed Messaging plan matches the reviewed successor. A
conflicting edit or replaced permission cannot inherit the decision.

Reserve only the pending final step. Reuse the eligibility writer, final
permission check, receipt and recovery rules used by pseudonymous setup.
A duplicate finish returns the [retained result](../../schemas/messaging-setup-finished.local.v1.schema.json)
without starting another effect. Recover a lost result through the original
receipt. The configuration decision does not certify service readiness.

#### Recovering a reviewed service change

Only the live continuation that reserved the exact attempt can learn
that the settings supervisor refused the writer slot **before** calling
P091. For a requested change, contention on that slot leaves no queued
writer or later commit. Settle this attempt as `closed-absent` against its
original request key and pinned plan inside the protected checkpoint.
If that settlement fails, keep the start uncertain. A poisoned lock,
interrupted call, empty history, failed response or other error cannot
prove absence. For an already enabled service retain the existing
positive observation rule. Reconciliation never dispatches a service.

Use the separate P024 permission `messaging.participant.setup-resume-service`
for the [explicit continuation](../../schemas/messaging-setup-service-resume.local.v1.schema.json).
Select exactly the reviewed ticket, service purpose and previous attempt.
Require a null predecessor for a still pending step after recovery of its
confirmed prefix. The first public Messaging decision always requires
[finish](#enabling-messaging-after-publication). Otherwise require the
exact closed-absent predecessor, with at most three starts in total per
purpose. A repeated command cannot create the next attempt. Read the
[operation](../../schemas/messaging-setup-service-result.local.v1.schema.json)
again to see the current step. At the limit offer no further retry.

Require the original live generation, grant, signed binding, installed
route and saved draft. Catalog continuation matches the original pair of
P091 plans. For Messaging, both visibility choices now bind the projected
successor at review. Check it against the current enabled catalog and,
for public handles, confirmed publication. A legacy review missing the
required commitment cannot resume that change. For a retry, reconstruct
the previous attempt pin too. Reserve and dispatch just the requested
purpose under a fresh request key, with the same checks through commit.
A catalog result cannot issue a passport, publish a handle or dispatch
Messaging. A further step needs its own explicit command.

#### Reconciliation of a reviewed send

The issuer reserves the request key prefix `p097-send-v1:`. Reject that
prefix on ordinary preparation, including automatic readiness. Only the
approved send path may persist the alias. Append the `sha256:` base64url
digest of the JCS array [`orbiplex.messaging.setup.send-alias.v1`,
attempt key, reviewed authority digest] to that prefix. This avoids
storing a reusable authority identifier in the issuer's key list.
Check the selected parent again before a delegated write or adoption.
The alias uses the existing bounded key list and commits with the
passport. A bare key from an earlier build or an ordinary caller
cannot settle an interrupted reviewed attempt.

Give the selected primary a distinct P024 grant
`messaging.participant.setup-reconcile`. The
[request](../../schemas/messaging-setup-reconcile.local.v1.schema.json)
names only a retained operation and its review digest. Under a current
session and Vault lease, consult the corresponding owner only for an
outstanding step. For [catalog eligibility](#enabling-contact-catalog-after-saving-the-draft)
or [Messaging eligibility](#enabling-messaging-after-the-catalog) consult P091.
For a draft use the [installed draft](#saving-reviewed-contactability).
For a route use the pinned Vault entry above. For a
send or [receive](#preparing-receive-on-the-selected-route), consult the issuer.
Reconstruct the alias from the sealed review and the actual
started attempt. Release the session lock before visiting the issuer.
Require a unique durable match across both families for the original
subject, node, purpose, scope where pinned and reviewed issuance family. Use the
same proof digest as normal settlement. Verify the signed passport
(v1 at issuance time) and the stored v2 artifact digest. The local
issuer owns the association with its request keys. This trust boundary
excludes malicious replacement of the issuer's own journal. Historical
fulfillment does not require a currently usable passport, parent, root
or draft.

Recheck the original command, selection, lease and deadline before
recording the result and at release. A new selection of the same
participant can reconcile a prior review under fresh authority.
An inaccessible owner, missing alias or conflict leaves the start
uncertain. Never infer absence. Return just the
[operation](../../schemas/messaging-setup-observation.local.v1.schema.json).
A repeated observation cannot issue, authorize retry, select a route,
extend the deadline or advance to another purpose. History and
duplicate approval remain free of issuer probes.

#### Discovering retained setup outcomes

The private P024 host capability `messaging.participant.setup-history`
admits one [history read](../../schemas/messaging-setup-read.local.v1.schema.json)
per confirmed reservation. It requires the selected local primary,
an active enrollment, the matching session, an unlocked lease and an
independent read grant. The caller supplies no participant, operation
reference or plan. The capability is ineligible for passports, network
dispatch, discovery and signing.

The [response](../../schemas/messaging-setup-history.local.v1.schema.json)
lists up to eight unexpired reviews, most recently created first.
Each item identifies a review by its opaque operation reference and
review digest. Return its exclusive deadline in Unix milliseconds,
issuance and visibility choices and the ordered steps from the
authenticated history. Only steps with an observed start carry an attempt
number. A missing decision stays `uncertain`. Only the responsible
owner's final exclusion of a commit yields `closed-absent`.
`prior/review` marks a superseded review or an earlier selection
generation. A false value grants no authority to continue.

Recheck the same permission, session, lease and operator selection before
release. Withhold the page if any displayed review expires during the read.
An unavailable owner cannot supply an empty history. Keep contact details,
binding material, settings, request keys and evidence private to their
owners. Reading the history neither probes downstream services nor starts
a step. A delayed UI return still requires a current P095 context.

#### Returning through the supervised browser

The manager chooses a login before opening the listener. The host derives
the presentation from that login. A form cannot select a different grant.
A deferral can hide controls while the saved history remains available.
Resuming restores the applicable choices. It cannot approve the setup,
replay a step or create a missing receipt. A grant to check a local
receipt does not permit enabling a service. Contact verification and
public listing have separate logins and separate owner forms.

After a matching protected submission, return to the same page through
HTTP 303 and a fresh authorized GET. This includes a rejected contact
value and an unconfirmed owner response. The redirect reports neither
success nor failure of the domain action. A one-use notice can explain
what to check. It must not carry the contact, code or owner token.
A stale selector cannot replace a newer form. Loss of the session before
release withholds even the redirect. Neither a reload nor a probe may
repeat the action.

Node `e0a9b6194` exercised the public manager in Chromium with a
synthetic signed installation. After the deferral response was lost,
a fresh process recovered the decision. Explicit return and a local
receipt check preserved the one uncertain send attempt and the five
unstarted steps. Issued passport records stayed unchanged. Earlier forms
and the other enrollment were refused. Logout removed private controls.
This path exercised a service login without an eligible service change
and both contact inspectors without an eligible public contact. It does
not establish live provider delivery or publication.

### Implementation Recommendations

- Keep the evaluator in the owning host/domain layer; UI and daemon auto-ready are
  consumers of its typed result. Pass snapshots and time explicitly so GET remains
  observational and conformance fixtures do not need live service preparation.
- Reuse capability verification primitives and signer domains. Do not call a
  mutating authorization/preparation workflow from a readiness GET.
- Replace the wizard's Messaging-only completion gate with explicit disposition
  handling in the same Stage A change. Add the separate issuer fact consistently
  to DTOs, step selection, templates and tests.
- Place issuance serialization/idempotency at the daemon owner boundary. A lock in
  one UI process does not cover another tab, auto-ready or another client.
- Preserve the separation between local send authority, recipient receive consent,
  INAC transport permission and participant signing delegation in diagnostics.
- Stage B uses explicit participant/caller/route inputs and host-owned provenance.
  Check authority before admission and every delayed protected effect; no earlier
  read or successful attempt becomes a reusable grant. Missing guard fails closed.
- Update contracts, schema mirrors, ledgers and capability documentation in their
  later implementation tasks. Do not mark this proposal's candidate DTO/profile as
  currently registered or qualify all of P060/P076 from one acceptance result.

### Acceptance Criteria

#### Evidence classes and closure rules

| Class | Required evidence | What it does not establish |
|---|---|---|
| Conformance | Deterministic selector, trust, aggregation, request and concurrency fixtures with exact assertions | Fresh UI identities actually delivering a message |
| Runtime | Fresh UI identities, explicit authority/consent transitions, setup and delivered content correlated with UI/storage evidence | Full Story-013 model/VM qualification; dated Stage A runs alone do not establish Stage B enforcement |
| Regression | Separate strict Story-010 report, without INAC preauthorization | Delivery through the newly created identities |

All records identify source revisions, run/profile, stage and execution policy,
subject ids, plan revision, active root fingerprint and observation times. Retained
reports contain references/digests, never secrets. Conformance or control delivery
must not substitute for the new runtime path.

#### Stage A: fresh UI identities and delivery

1. Start isolated Node A/B profiles with separate storage and host-only UI sessions
   at `a.localhost` and `b.localhost`. Verify loopback resolution and endpoint/callback
   configuration. Different ports on one hostname are insufficient cookie isolation;
   cookies must not have a shared parent-domain scope. Assert sessions do not cross.
2. Create both identities and protected keys through the real UI. Complete the
   required key/binding steps. Before issuer admission, demonstrate the issuance
   refusal and corresponding status without root mutation or automatic promotion.
3. Defer the blocked steps, enter `/app`, and retain visible status/resume actions
   across restart. Repeat with the narrow Story-013-derived guided profile.
4. Submit and verify signed admission requests. Explicitly approve the required
   issuer roles through the isolated test federation's P076 procedure, activate a
   higher-version signed root by restart, and preserve anti-rollback state. This
   fixture admission is operator-owned test setup, not a normal-user privilege policy.
5. Prepare the requested Messaging roles using the shared evaluator/coordinator.
   Verify selected passports, caller binding, participant owner, route, storage,
   contactability and service phase. Compare wizard and configured auto-ready paths
   under equivalent plans; auto-ready must not grant admission or renew consent.
6. On B, compose and send a unique message to A through the actual UI, using the
   normal discovery, operator INAC approval and recipient contact-consent path.
   Open the actual received message in A's UI. Retain one evidence bundle linking
   the same `message/id` in the sender UI, B outbox and A mailbox/UI, recipient route,
   delivered state and digest of the canonical message content. Demonstration inbox
   entries, counters or an unrelated control message do not satisfy this criterion.
   Load `/middleware/messaging` with a fresh pseudonymous draft before attestation;
   absent/null optional attestation objects must render `draft` and blank fields
   without changing readiness or authority.
7. Retain the independent strict Story-010 regression result. In Stage A, verify
   that truthful readiness did not introduce new send enforcement on legacy/narrow
   profiles. Preserve existing execution checks and classify that compatibility
   behavior explicitly instead of treating it as prepared local send authority.

This acceptance needs no inference or VM. If a launcher requires model metadata,
use an explicit resolved per-run metadata directory without downloading weights;
reject unresolved `{slot}` paths. Model root and VM location remain distinct
settings even when they share a volume. A guided-UI clone must relocate every mutable
storage path; this is not permission to run or qualify full Story-013.

For a cloned guided profile, assert empty contact/relationship stores and
accepted-request receipts as well as transport/outbox/mailbox histories. Retained
contact/recovery state can restore an earlier consent or trigger reciprocal
auto-accept; such a case does not prove a new explicit consent transition.
Reusing already approved identities must be reported separately from new UI
identity creation and issuer admission.

#### Required negative and recovery cases

| Case | Required assertion |
|---|---|
| Empty generic local-gate passport list | A requested Messaging role cannot become ready from absence of a blocker. |
| Per-peer `inac-push@v1` passport only | It does not satisfy local send authority; signer delegation alone does not satisfy it either. |
| Invalid signature, expiry, revocation, wrong node/caller/scope | Exact affected predicate is refused with typed reason and evidence. |
| Root removes a previously admitted issuer | After verified higher-version activation and restart, the still-cryptographically-valid passport no longer counts as current; root digest changes and old decisions are invalidated. Stage A proves readiness refusal; Stage B separately proves execution refusal. |
| Missing root/revocation/service observation | The appropriate predicate is `unknown`, never inferred ready; GET does not prepare missing state. |
| Second local participant | Another participant's binding, relationship owner, route or deferral does not satisfy this participant's readiness. This does not claim complete multi-participant service support. |
| Narrow profile with operator-required preparation | Explicit deferral reaches `/app` with truthful visible status, including after restart. |
| Two concurrent setup POSTs | Same intent yields one passport/result; different request keys cannot duplicate the same issuance slot. Same key/different input is rejected. |
| Crash/retry and expired/revoked prior result | Durable retry resumes without duplicate issuance; historical success does not imply current readiness or renew withdrawn consent. |
| Tampered request participant/node/federation/role | Signature/context verification rejects it before an authoritative operator action. |
| Expired or replayed admission request | Refused or recognized as the same already processed request; no second admission action. |
| Repeated readiness GET | No issuance, publication, key unlock, service start, root update or preparation-state write. |

#### Stage B: execution contract

The evaluator is `evaluate(participant, caller, route, now)` over immutable facts.
The host resolves actual caller and route ownership; client declarations establish
neither. Current policy covers the local operator, but the evaluator's input is not
hard-coded to that role. Do not extend the accepted issuer policy.

Local issuer lifecycle ownership selects the authoritative local revocation store,
with no directory freshness budget. `issued_by` and artifact location do not prove
locality. Remote verified observations have a 300-second budget; known revocations
remain decisive when stale. Missing observations or a guard produce HTTP 503;
proven refusals produce 403. AD carries the shared reason in a structured field.

A bounded 1024-entry cache keys participant, node, caller, route/owner, passport and
active-root digests and binding/revocation revisions. Passport/binding intervals,
current key availability and remote observation age are checked on every use.
Staged roots have no effect; verified activation by restart changes the root digest.
`POST /v1/host/capabilities/messaging.send.authorize` returns reasons, time and
evidence without issuance or durable authorization. Provenance observations require a
non-null `body/digest`; the profile-only observation arm has no message content.
Recipient `inac-push@v1` passports are excluded before local candidate diagnostics;
only missing local authority yields `passport-missing`. Issuer admission is checked
against the selected passport's actual issuer without expanding today's self-issued
policy. Runtime callers are resolved from the authenticated request binding.

The host publishes immutable binding/passport snapshots and their digests/revisions
at its serialized write boundary. Draft changes atomically publish their file and
memory snapshot. Revocation revision and facts come from one authoritative-source
observation. Peer execution reuses these snapshots and a bounded provenance cache;
it does not reread the whole issued-artifact directory on each frame. Out-of-band
profile-file changes become active after restart.

Explicit setup creates a new preparation generation after expiry or unsupported
profile. An old idempotency key retains its old result; concurrent new keys share
one current issuance slot. Wizard and auto-ready share selector/coordinator. GET,
auto-ready, unlock and retry never renew historical intent or withdrawn consent.

Admission precedes EML, outbox, signing and outgoing contact requests. Send authority
does not depend on whole setup readiness or the sender's receive role. The daemon
persists immutable `message/id`, participant/node, resolved caller, route/owner,
creation time and intent/content digests. Outbox, AD and peer transport retain only
references to that provenance. The provenance proves origin, never future authority.
One provenance reference owns one outbox row, enforced by a unique index. A duplicate
adoption returns its original receipt without rewriting EML or appending an enqueue
event. A different envelope cannot claim the same provenance.

The module-only `messaging.send.provenance.sync` port reconciles already-committed
outbox adoption and terminal facts. Response loss/restart replays that reconciliation.
Operational `intents` and their `artifacts` expire 30 days after `delivered`,
`expired-unsent` or `discarded-unsent`; outbox audit facts and recordings remain.
Unadopted intents expire after 60 minutes. Sweep only after pending outbox facts have
been reconciled; unavailable reconciliation retains the proof and does not prevent
fail-closed execution checks. Each transactional sweep removes at most 256 intents
and their artifacts together and invalidates their cached observations.

AD's daemon-independent guard statically protects `message-envelope.v1` and outbound
`contact-request.v1`. Admission, retry and actual adapter effects validate current
authority, class, provenance and digest, including referenced artifacts and indirect
adapters. Each protected peer frame is checked before emission; refusal does not
disconnect the peer. Missing guard is `guard-unavailable`.

A started transfer does not grant permission for subsequent protected INAC chunks:
the built-in adapter attaches artifact identity and provenance to every chunk, so
revocation stops the next unsent chunk. Already emitted bytes cannot be recalled;
partial bytes alone do not establish completed message delivery. A previously shared
`artifact-object-pointer.v1` has a different boundary: fetching its object consumes
the separately issued, expiring, one-use fetch grant. Revoking local send authority
blocks new protected publication, but does not retroactively revoke that fetch grant.

A refused existing intent becomes `authority-blocked` with reason/evidence. AD ends
the attempt as `OutboundDenied`, without automatic retry. Restart, replay/reindex,
unlock and auto-ready preserve the pause. Unattributed old entries get
`unattributed-entry`; explicit discard or resending content as a new ID are the only
paths forward. Never infer the historical sender from the current operator.

The Stage B retry below was later superseded by the
[S027 recovery contract](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#explicit-retry-operation).
The current API accepts an exact selection at
`POST /v1/messaging/outbox/retry-operations` and retains completed item receipts
for 31 days. S027 alone owns the subsequent qualification.

At the Stage B checkpoint, single retry and participant
`POST /v1/messaging/outbox/retry-blocked` reevaluated each
intent. Bulk operations durably pin their selection and operation key; each intent
has its own persisted attempt generation/idempotency key. Concurrent requests do
not duplicate attempts; unresolved previous AD outcomes must be resolved first.
A completed contact-request AD without a receive passport is not completed message
delivery; explicit retry returns to waiting for recipient consent. Completed bulk
operation receipts expire 30 days after all selected items have durable results.
Incomplete operations remain recoverable; the 4096-operation bound is a temporary
capacity refusal, with completed history reclaimed transactionally before admission.
Reusing a key after that window starts a new operation.
Retention bounds paused entries to 256 per participant, 1024 per node, and 30 days
from creation. Unattributed entries count at node level. Oldest entries, ordered by
creation and then ID, terminate as `expired-unsent`. Commit terminal evidence before
deleting transport copies; repeat cleanup after crashes. Audit metadata and separate
recordings survive; replay and EML recovery cannot resurrect a terminal result.

Operator `GET /v1/identity/messaging-send-audit` evaluates profiles and unsent intents
with the same evaluator, pages at most 100 records, omits content and performs no
durable write. It is a one-shot diagnostic, never an observation mode.

Review regression gates also cover orphan/terminal provenance cleanup and cache
invalidation, transactional cleanup failure/restart, a full 4096-operation history,
concurrent 1:1 adoption, a mismatched evaluator caller, recipient-push-only readiness,
required content digest, generated stream-chunk revocation and pointer-fetch grant
independence. Keep these measurements source-bound and separately dated from the
original Stage B qualification.

#### Stage B: separate acceptance measurements

| Class / case | Required assertion |
|---|---|
| Conformance | Typed selection and one reason enum; legacy, INAC and signer grants fail; invalid signature, expiry, revocation, node/caller/owner fail; cache invalidates by facts and expires without revision changes. |
| Execution boundaries | Controlled barriers change authority after GET, admission, AD waiting and peer enqueue. No protected effect follows refusal. |
| Missing guard / provenance | Protected AD classes fail `guard-unavailable`; missing/substituted provenance and referenced classes cannot bypass direct or indirect adapters. |
| Seed Directory offline | Discover route and obtain ordinary consents, then disable only directory access for more than 300 seconds. Show stale remote observation and actual delivery with locally issued authority. |
| Renewal / retry | Parallel setup after expiry or unsupported profile yields one typed passport; single and bulk explicit retries deliver without duplicates. |
| Durability | Unattributed entries, restart/crash, unlock, replay/reindex, count/age bounds and crash between terminal commit and file deletion preserve authority and terminal outcomes. |
| Fresh UI runtime | Separate `a.localhost` / `b.localhost` sessions; refusal before explicit issuer admission; defer into `/app`; setup, send and open. One bundle correlates message/envelope ID, sender/receiver UI, outbox, mailbox and content digest. |
| Strict regression | Story-010 has typed send passports and ordinary recipient/INAC approvals, without preauthorization. Narrow profile still enters `/app` but cannot send without authority. No inference/model or VM execution. |

Every completed tracker gate pins sources, generated profiles, binary digests and
its own measured evidence. Local qualification is not release readiness. Stage A's
dated records cannot establish Stage B enforcement.

#### Planned Recipient-Consent Recovery Acceptance {#recipient-consent-recovery-acceptance}

**Registered 2026-10-28. Development results are recorded in S027.**
[S027-009](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#consent-loss-recovery)
owns the continuation. Keep P097's local send-readiness/authority decisions separate
from recipient consent and historical admission. Setup, import, unlock, refresh and
restart do not resume a previously blocked send; the original
`waiting-for-contact-permission` intent retains its existing behavior. UI renders the Messaging owner's
stage, cause, last observation and `allowed_actions`, with existing owner/CSRF and
composer protections. No new readiness authority or grant profile is introduced.

S027-009-04 owns both complete browser cases. S027-009-05 repeats their
assertions on the pinned qualification build with the wider regressions.
[S027](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#consent-loss-recovery-tracker)
owns implementation status. Historical MSG-ONB-005–008 and P076-034/035 evidence
retain their dates, bytes, pins and qualified scope.

For this continuation, S027 reserves outbox capacity when first admitting a
message. Waiting, paused and active messages use the same slot. A full pool
refuses new work and preserves pending observations and exact enqueue replays.
The recovery outbox pages within the authenticated participant's rows and uses
the same unresolved-slot accounting as admission. The initial confirmation
renders the original creation time for each exact selected generation.
| Case | Evidence | Measured assertion / owner |
|---|---|---|
| MSG-ONB-009 | S027-009-04/05, 2026-11-23 | Confirmed consent loss pauses delivery. A fresh consent alone leaves it paused. Explicit overlapping single and bulk recovery on the same relationship/route delivers once. UI distinguishes local authority, recipient refusal and proof/status unavailability. Includes P076-036/037 and sovereign independent membership, delegated and mixed regressions. |
| MSG-ONB-010 | S027-009-04/05, 2026-11-23 | Local AD 404 or a lost result leaves uncertainty with no automatic generation. Exact historical read is body-free. Confirmed uncertain retransmission checks the receiver deduplication contract and returns `AlreadyPresent`, preserving first bytes, path, recording and read state. Two tabs, restart/replay/reindex and expiry/capacity preserve these boundaries. |

The [2026-11-23 recovery qualification](node:docs/evidence/limited-messaging/2026-11-23-s027-delivery-recovery/README.md)
records the correlated browser and host results, conformance and strict Story-010.

Use separate `a.localhost` / `b.localhost` browser sessions, ordinary explicit
INAC/receive consents and real WSS/INAC admission. Correlate message ID, attempt
generation, message commitment, envelope digest, AD ID, UI, outbox and mailbox.
Keep conformance, host/browser and strict Story-010 regression as distinct evidence
classes, without model/VM execution. The new slice's report retains
`full_candidate_qualified=false` and `release_ready=false`; it does not replace
earlier full-candidate evidence or establish delivery offline.

## Trade-offs

Truthful status exposes profile gaps previously hidden by a successful boolean.
Deferral keeps unrelated work accessible while making the incomplete preparation
visible. Shared evaluation reduces drift between wizard and auto-ready but requires
precise selection and profile-dependent trust rather than one generic id check.

Evidence-rich reads improve diagnosis of "ready earlier, blocked later" without
making snapshots durable grants. Idempotency requires durable coordination and
recovery semantics, but avoids hidden races between independent preparation clients.
Always-enforced typed authority removes policy modes and transitional cohorts.
Pre-release profiles must be prepared explicitly; that intentional compatibility
break does not establish a post-release migration policy.

## Failure Modes and Mitigations

| Failure mode | Mitigation |
|---|---|
| Creating an identity or binding silently grants issuer authority | Separate issuer fact, non-authoritative signed request and explicit P076 decision. |
| Correct read traps users in the wizard | Ship truthful status and durable explicit deferral together. |
| A boolean hides missing evidence | Closed statuses/reasons, positive predicates and derived setup status. |
| A peer consent or signer grant becomes global send permission | Exact profile/caller/scope selector and negative fixtures. |
| Root rotation leaves a cached ready decision | Active-root evidence and cache invalidation; use current trust at evaluation/execution. |
| GET creates prerequisites while observing them | Pure evaluator over read snapshots and assertions against domain writes. |
| Auto-ready and wizard issue conflicting artifacts | Same plan/evaluator and durable owner-side issuance coordinator. |
| A replay or altered request changes admission | Signed context, nonce/expiry, replay records and separately authorized operator action. |
| Stage A silently enforces Stage B through UI | Allowed actions reflect current execution policy; narrow/legacy regression assertions. |
| Strict control delivery is reported as fresh-identity delivery | Separate evidence classes and one correlated message/content bundle for the new path. |

## Open Questions

1. **Limited grants for ordinary participants:** P076 owns the issuer/delegation
   policy that enables restricted capabilities without sovereign admission. See
   [P076's open question](076-federation-identity-and-network-selector.md#open-questions).
   This proposal does not resolve it through the current issue API.
2. **Post-release migration:** deliberately outside the pre-release Stage B scope.
   Any later compatibility commitment requires a new proposal and evidence.

## Next Actions

### Repeatable Browser and Recovery Qualification (2026-10-16)

The accepted follow-up separates the no-JavaScript HTML driver from a real pinned
headless browser for HTMX/JavaScript interactions. Node's acceptance-only capsule
uses Python Playwright `1.63.0` and Chromium Headless Shell `153.0.8010.12`, revision
`1243`. Installation uses hash-locked offline wheels and an inventoried browser
capsule; the run refuses changed bytes. This dependency is confined to acceptance,
where HTML parsing cannot establish JavaScript execution or competing browser tabs.
The harness explicitly maps `a.localhost` and `b.localhost` to loopback in both
Python and Chromium; cookies remain isolated by host.

`MSG-ONB-005` records three distinct proof classes: UI blocking and durable deferral
before admission; a test operator's signed root ceremony with the staged digest and
unchanged antirollback state; and ready preparation after verified activation by
restart. Creating an identity or running the browser never authorizes the ceremony
implicitly. An explicitly authorized synthetic federation may automate its isolated
operator ceremony. It must not alter an existing user's profile. Deferred Messaging
and federation steps reach `/app` with visible status, including after restart.
INAC invitations and recipient relationship consent are separate actual UI actions.
A delivery bundle correlates message/envelope IDs, content digest, sender UI/outbox,
recipient mailbox/UI and the explicit read action.

`MSG-ONB-006` uses the existing issue API with a short 30-second TTL and retained
`expires_at`, without a product test clock. It covers expiry, local revocation,
locked issuer keys, explicit unlock/setup renewal and one new typed passport from
two competing setup tabs. Restart, observation, unlock, renewal and normal processing
do not resume `authority-blocked`. Single and bulk retry cover double clicks and
simultaneous tabs, distinct overlapping operation keys, same-key response-loss replay
and exactly one retry generation/delivery. Active-root removal remains conformance.

The harness parameter `issuer-path=sovereign|delegated` separates authority paths.
The [accepted P076 decision](076-limited-messaging-grants-decision.md) owns the
bounded issuance proof and its online signed status source. The first development
slice is `delegated-local-send`: B remains outside root and sends to sovereign A.
This does not qualify delegated receive/INAC, org custody or a release candidate.
MSG-ONB-005/006 keep their completed sovereign scope; new delegated evidence uses
separate tracker rows, never a sovereign fallback.

| Task | Scope | Status | Completion gate |
|---|---|---|---|
| MSG-ONB-007 | Fresh delegated onboarding and bidirectional Messaging | done | 2026-10-18: 32/32 clean-source browser cases, public proof requalification. Two ordinary identities absent from root; separate UI block, grant ceremony and unlock evidence; explicit contact/INAC consent; correlated delivery/open in both directions |
| MSG-ONB-008 | Delegated authority loss and explicit recovery | done | 2026-10-18: 41/41 clean-source browser cases, public proof requalification. Short child/parent TTL, stale remote status, parent withdrawal cascading to receive and INAC, locked delegate, restart and competing setup/retry from two tabs without duplicate or implicit resume |

The 2026-10-18 first P076-032 fragment provides limited-grant request/import/unlock/
withdraw forms and typed pending-notification recovery. These local UI tests do
not complete the real-browser MSG-ONB-007/008 gates. The subsequent 27-case focused
probe at Node `739c32c9` confirms grant forms, local contact-choice basis, actual
send/open and parent-status recovery. It is a local-send regression with one
ordinary sender and one sovereign recipient, not the two-ordinary-participant
acceptance required here; its full-qualifier refusal remains retained at
`node:docs/evidence/limited-messaging/2026-10-18-grant-ui-probe/README.md`.

Candidate qualification has a closed set: conformance prerequisites, strict
Story-010, `005 sovereign`, `006 sovereign`, and `S027-008`. One run pins clean source
revisions, six unchanged binaries, generated profile digests and the browser capsule.
A local candidate qualification does not establish release readiness. Historical
Stage A/B evidence keeps its original date and scope.

### Implementation Tracker

Stable task ids preserve the reviewed `MSG-ONB-*` workstream. Stage A completion is
bounded to the local operator preparation/read flow and the retained evidence below;
it does not qualify all P060/P076, real federation users or release readiness.

| Task | Stage | Depends on | Status | Completion gate |
|---|---|---|---|---|
| MSG-ONB-001a | A | – | done | Freeze exact selector, local-send profile/legacy classes, participant/role evidence, `messaging-readiness.local.v1`, aggregation, closed reasons and allowed actions; retain selection/conformance fixtures. |
| MSG-ONB-001b | A | MSG-ONB-001a | done | Strengthen/refactor the existing evaluator with signature, active-root/profile authority, revocation, owner/caller and pinned evidence; reuse read-only verification; invalidate decisions across root/binding changes. |
| MSG-ONB-002 | A | MSG-ONB-001a, MSG-ONB-001b | done | Add separate issuer fact/step, signed request verification, explicit operator handoff and durable deferred Messaging/federation steps; retain `/app` status without automatic admission or false completion. |
| MSG-ONB-003 | A | MSG-ONB-001a, MSG-ONB-001b | done | Shared daemon preparation coordinator for wizard/auto-ready, durable intent/result idempotency, concurrent/crash recovery and preserved withdrawn-consent behavior. |
| MSG-ONB-004 | A | MSG-ONB-001a, MSG-ONB-001b, MSG-ONB-002, MSG-ONB-003 | done | Retain all Stage A conformance/negative cases, fresh-UI-identity message/content evidence and separate strict Story-010 regression; document legacy execution compatibility and the narrow-profile deferral result. |
| MSG-ONB-001c-01 | B | MSG-ONB-004 | done | Evaluator, revocation/cache, shared reasons and DTOs; pinned conformance. |
| MSG-ONB-001c-02 | B | MSG-ONB-001c-01 | done | Host evaluator/port, admission provenance and setup renewal; refusal before effects and idempotent typed issuance. |
| MSG-ONB-001c-03 | B | MSG-ONB-001c-02 | done | AD/peer guards, bounded paused queue and explicit idempotent retry; queue/concurrency/restart/crash evidence. |
| MSG-ONB-001c-04 | B | MSG-ONB-001c-01, MSG-ONB-001c-02, MSG-ONB-001c-03 | done | Generators, read-only audit and three separate evidence classes; reconcile P097, S027, Node ledger and MVP. |
| MSG-ONB-005 | Follow-up | MSG-ONB-001c-04 | done | Pinned offline real-browser fresh identity flow; pre-ceremony blocking/deferred `/app`, separately evidenced signed operator ceremony, post-restart preparation, actual INAC/contact actions and correlated opened/read message. |
| MSG-ONB-006 | Follow-up | MSG-ONB-005 | done | Short-TTL expiry and local revocation; locked-key renewal, concurrent setup and single/bulk browser retries, response-loss replay, restart persistence and exactly-once delivery. |
| MSG-ONB-011 | Alpha | MSG-ONB-003; MSG-ONB-004; MSG-ONB-006 | todo | [Bind local-primary setup to the reviewed operation](#reviewed-setup-and-recovery). Prove single effects, partial recovery, current authority and bounded private readback through the daemon across restart. The [purpose decisions](#effect-attempts-in-a-reviewed-operation) have component coverage in Node dd3694d00 and 73ae23cbc. Node 3e5aa7fde checks the selected participant and local operator binding through one Messaging passport preparation. Node 0a4e914a5 exercises the [private setup checkpoint](#private-setup-checkpoint) through the explicit directory with simulated owner decisions. Node e68c00d04 adds [discovery](#discovering-retained-setup-outcomes) on the private P024 command port with real grants and simulated downstream decisions. Node dd2168fa6 and 1cc155c79 cover [passport inputs](#inputs-to-passport-preparation) and first send request construction in separate owner tests. Node ca52e9dab and 2a6c8274c cover reviewed first send, lost settlement after sovereign issue and delegated receipt recovery after status expiry under synthetic authorities. Node c8b7f3129 and Orbidocs b17c22a6 register the separate observation capability. Node 6fbf0d3ac covers [local route selection](#selecting-a-local-route-after-send), including interrupted settlement and exact Vault recovery in a new session. Node a1e8fe2cb covers [sovereign receive](#preparing-receive-on-the-selected-route), including scope substitution, a failed live check at the issuer write and issuer observation in a new session. Node 77bef99b4 checks [reviewed contactability](#saving-reviewed-contactability) in both issuance families and recovers an interrupted local save across sessions. A later edit leaves the earlier attempt uncertain. Node c69757ee0 and 5d0c7ac24 cover [Contact Catalog eligibility](#enabling-contact-catalog-after-saving-the-draft) and interrupted settlement. Node 357402b38 checks [ordered Messaging eligibility](#enabling-messaging-after-the-catalog) for pseudonymous setup with delegated and sovereign issuance, including interrupted settlement after both settings changed. Node 7eec210f8 checks [idle removal](#reclaiming-idle-setup-reviews) across restart and converts a legacy book on an authorized edit. Node 58f9ad560 covers [the provider side of challenge recovery](#public-contact-challenge-after-catalog-enablement) with synthetic OTPs and SQLite reopen. Node 7cdd6ba99 covers selection, disclosure start and same-address recovery against synthetic provider observations in the protected owner. Node 6f2e70702 checks the two P024 decisions and a single challenge handoff with synthetic discovery and dispatch. Node d29a834a5 checks signed synthetic control results and seals the confirmed outcome through restart. Node d0266963b checks the [participant redemption command](#presenting-a-delivered-code) with synthetic provider discovery and replies, a real protected reservation and separate P024 grants. Node 89b04fa7b checks the [separate local catalog publication](#publishing-one-controlled-handle) with protected setup, real participant signing and a synthetic catalog response. Node a14d09233 checks stored versus submitted claims with the SQLite service. Node 808a8ba6e checks [explicit Messaging enablement](#enabling-messaging-after-publication) after a recovered publication. The supervisor tests exercise both P091 changes, replaced permission, an intervening settings writer and replay after a later disable. Node 9de22217d checks [explicit service recovery](#recovering-a-reviewed-service-change) on both contact modes. Only the reserved attempt refused before a requested configuration write can close as absent. Node 6c37b8590 exercises two daemon profiles with the SQLite challenge and catalog owners. P061 redeems a development code through an issuer bridge. Only the trusted issuer can advance setup. P058 retains the exact signed claim across reopen after a lost reply. Observation under a separate grant needs no further write. Node fa421379a and e92e31824 exercise private history presentation with that owner. Replacing the read grant during rendering withholds the fragment. Reopening history never contacts the catalog. Node 1ddb312e3 checks a separate supervised history login after a lost review response. Chromium reads the saved review and verifies concealment on logout. The installation and initial approval are supplied by the fixture. Node debfd1910 checks the guided proposal against the displayed private checkpoint, expiry and the original grant. It exercises readback after a new login at the supervisor port. Node 3e47c0fb1 adds an isolated Chromium exercise for a private guided proposal and lost-reply recovery under the selected local role. The test supplies launch approval. Node 917e96f09 and 423c055c2 exercise explicit supervised approval of a displayed pseudonymous review and readback after a lost reply. Chromium covers a sovereign fixture. Node 9c6f6baf3 and 53697730a exercise supervised deferral and explicit return using the same bounded participant history as the ordinary owner. A dropped response recovers by reading. Reopening the daemon preserves the decision. Node 55116f239 and 1ed6999cd expose the existing local reconciliation command under a distinct supervisor permission. After an interrupted local send issuance and a daemon restart, Chromium checks one receipt and loses the reply. The issuer record stays unchanged and later steps remain pending. Node b5b8f9982 exposes the existing service continuation command under an additional grant. The browser recovers from a busy settings writer one explicit service at a time. Losing the catalog reply leaves Messaging pending and the issuer records unchanged. Node 76a4e7141 exercises a change from public email to pseudonymous contact. The previous approval cannot issue, including after the replacement review. Node dfed06fbf exercises the supervised contact commands with synthetic discovery and delivery. A fresh login can recover the same challenge. A lost redemption stays uncertain without a new code prompt. Confirmation leaves publication pending. Node fa1c87f42 exercises selection, review, lost send response and one redemption through the private browser listener with a synthetic provider. Node e1d0d752c tests supervised publication with a synthetic issuer and local P058 SQLite. After a lost reply only an exact observation confirms the claim. A new approval under the current grant is required to enable Messaging. Node 3085777cb exercises that decision sequence in Chromium with a separate listing login, synthetic verification and the local P058 router. Node `e982481bd` tests the public manager adapter after restart. A signed test pack enables review. With the separate issuer signer locked, explicit approval leaves send attempt one uncertain and all five later steps unstarted. Another process observes the same history without replay. Node `6b9accf15` exercises the separately authorized enrolled issuer and route in an isolated sovereign installation. Chromium verified all six confirmed first attempts and read the same history through a new process. The ordinary locked issuer still cannot complete setup. The owner refused a revoked grant even with an available operator signer. See [supervised return](#returning-through-the-supervised-browser) for recovery across manager restarts. Keep live Seed discovery, HTTPS, supervised module transport, other interrupted effects, installation adoption and integrated qualification open. |

The follow-up candidate dated `2026-10-16` passes the closed gate from clean Node
`6cb581de650c249ec24ce2abb4d4fd9f31652c7f` and Orbidocs
`8aa917b913ec9061e45e9a160ded5e4da017b680`, with one unchanged six-binary set.
It retains 492 conformance/capsule test executions, 18 actual-browser onboarding
cases, 21 actual-browser authority-recovery cases, 23 independent host-Memarium
recovery cases and 34 strict Story-010 phases. The strict profile also uses explicit
INAC operator approval, with no contact-request auto-admit or preauthorization.
UI blocking/deferral, signed operator root ceremony and post-restart preparation
remain separate proof classes. Local expiry, revocation, locked-key renewal,
overlapping retry operations and one lost response each retain measured results.

Source/profile/binary/capsule pins, sanitized reports and milestone review are at
`node:docs/evidence/messaging-onboarding/2026-10-16/README.md`. S027-008 additionally
fixes logical mailbox identity during reindex and the missing discard proxy exposed
by runtime measurement. These dated results cover sovereign issuance; the later
P076 decision and delegated qualification are tracked separately.
This is local qualification, not release readiness; historical measurements below
retain their original scope and date.

Stage A evidence includes 16 fresh-UI runtime cases, the correlated message/content
bundle, two completed parallel fresh UI setup jobs, concurrent first issuance,
process-crash/response-loss retry, revocation history,
withdrawn consent, signed request tampering/replay, active-root removal, an independently
run empty-generic-plan deferral profile, and separate strict Story-010 regression.
Conformance and lifecycle tests are retained separately. The narrow control uses a
Story-010 topology with Story-013-like omitted generic prerequisites; it does not run
full Story-013. No model or VM runs in this qualification.

Original Stage B evidence dated `2026-10-13` retains 804 conformance tests, separate
daemon/host/UI gates, 24 fresh-identity runtime cases, seven narrow-profile cases
and 31 strict Story-010 regression phases. Source files, terminal profile configs
and unchanged executable digests are pinned in
`node:docs/evidence/messaging-onboarding/2026-10-13/candidate-manifest.json`.
Actual loopback WSS and indirect adapter tests cover delayed effects; explicit
renewal/retry delivers once, and local authority delivers after directory isolation
beyond 300 seconds. Historical Stage A evidence remains unchanged. This is local
debug-build qualification, not release readiness.

A separately pinned review closeout dated `2026-10-13` retains 810 conformance
tests with additional native gates, 25 fresh-identity cases, seven narrow-profile
cases and 31 strict Story-010 phases. It measures durable provenance adoption and
terminal reconciliation, while controlled tests qualify provenance/history cleanup,
unique enqueue, immutable observations, actual caller/issuer selection and the
chunk/fetch boundary. Directory isolation lasts 323 seconds before actual delivery.
The source/profile/binary manifest and four-stage commit plan are retained at
`node:docs/evidence/messaging-onboarding/2026-10-13-review/README.md`.
The original reports are unchanged; local qualification does not establish release
readiness or broader participant policy.

A scoped browser follow-up dated `2026-10-13` corrects optional attestation
rendering and adds three regressions; the full Node UI suite passes 307 tests.
Actual browser interaction on separate localhost hosts reuses exactly the two
previously approved UI-created identities, with clean contact/transport histories
and guided Story-013 readiness on B. A narrow INAC invitation and a separate
contact request are explicitly accepted before the sole message is delivered and
opened/read. Sender UI, outbox, recipient mailbox/UI and content digest correlate.
This is additional UI evidence, not a new fresh-creation, strict Story-010,
model/VM or release qualification. Retained measurements and source/profile/binary
digests are at `node:docs/evidence/messaging-onboarding/2026-10-13-browser/README.md`.

Stage B follows the always-enforce plan above. Resolve
P076's limited-grant question before claiming support for ordinary non-sovereign users
through a new authority path.

### P076-032 delegated browser continuation (2026-10-18)

The new `delegated-onboarding` and `delegated-authority-recovery` scenarios use
two ordinary participants outside root, native grant/consent/chat forms and a
separate `p076-browser` clean-source candidate. The recovery gate uses real short
child/parent TTLs, a signed status lease, locked delegates and concurrent native
setup/retry. Runtime probes do not close either gate; retained public proof
requalification is required. Prior MSG-ONB-005/006 and P076-031 evidence is unchanged.

### Qualified delegated browser gates (2026-10-18)

MSG-ONB-007/008 are closed by
`node:docs/evidence/limited-messaging/2026-10-18-delegated-browser/README.md`:
1308 conformance/capsule executions (1266 conformance + 42 capsule), 34 strict sovereign Story-010 phases and 32/41
browser cases on clean Node `399ec846` / Orbidocs `26d5386` and six unchanged
binaries. Both ordinary participants remain outside root; public proof
qualification is identical before/after extraction. The verifier-only review at
Node `92282400` fixes observed-grant catalogue resolution without altering
runtime reports or binaries. Earlier 005/006 and P076-031 evidence keeps its scope.
Org custody/final mixed qualification and release readiness remain separate.


## Post-qualification review boundaries (2026-10-18)

P076-032's measured UI supports whole-grant withdrawal; listing children and
withdrawing one child are API-only. Q-02 was adopted on 2026-10-18: preserve this measured P076-032 scope;
P076-035 separately tracks child inventory and individual withdrawal in UI.
The original 007 unlock identifier came from the harness's issuance-status read;
it was not an independent observation from rendered HTML. A follow-up renders
the typed host response identifier and retains other pending notifications, but
requires a new runtime measurement beyond the historical source/binary pins.

The existing 007 fixture authors local address-book choices. Accepted-only contact
history after withdrawal is not measured there. Q-01 was adopted on 2026-10-18 in S032: retain withdrawn passport history;
only the latest independent local block overrides canonical fact order. The
follow-up browser case removes the receiver address-book membership fixture.
These display choices grant no receive authority; the historical 007 evidence
retains its original scope.

For P076-034, a separate sovereign attestation provider with ordinary participant
nodes is the recommended, still proposed contactability case (Q-03). Messaging
grants do not confer attestation-provider authority. 008 currently measures sender
issuance-authority recovery on new routes, with new explicit receiver consents;
it does not measure reuse of an expired receive consent (Q-04).

Next steps also track remote-withdrawal propagation and sender retries: the older
P076-031 child-withdrawal report records `ready-for-delivery`, whereas 007/008
record `waiting-for-contact-permission`. Also track isolation of ambient
`ORBIPLEX_MODEL_ROOT` in the separate `daemon_lifecycle` suite. These are observed
boundaries, not defects or measured parts of the historical 1308 executions
(1266 conformance plus 42 capsule). Historical evidence retains its date and scope.


The adopted Q-01 correction has a separate focused qualification:
`node:docs/evidence/limited-messaging/2026-10-18-contact-history/README.md`.
Clean Node `0af46d86` / Orbidocs `f4f57d4`, six unchanged binaries and 34/34 browser
cases cover accepted-only receiver history without fixture memberships and history
after parent withdrawal followed by explicit deferral. Signed public receive
proofs and message/digest/consent correlation requalify before/after extraction.
Historical reports and failed attempts remain unchanged. This focused gate does
not qualify the full P076-034 candidate, org custody or release readiness.
P076-035 remains the separate child-inventory/individual-withdrawal UI follow-up.

### P076-035 child-consent UI implementation checkpoint (2026-10-21)

At this historical implementation checkpoint P076-035 was `in-progress`, with
the focused browser measurement still pending. The subsequent qualified
checkpoint below closes that gate; retained evidence is at
`node:docs/evidence/limited-messaging/2026-10-21-child-consent-ui/`. The
[accepted P076 decision](076-limited-messaging-grants-decision.md#p076-035-child-consent-ui-implementation-checkpoint-2026-10-21)
owns the authority semantics. Historical P076-032 individual withdrawal remains
API-only in its original measured source/binary scope; this is a separate gate.

The limited-grant page now reads the exact locally issued children of its owned,
Node-bound imported grants, showing public capability/profile, signed scope,
validity and typed reasons. `grants[].passports[]` excludes peer observations.
Host-owned `allowed_actions` governs each form; displayed readiness is an
observation, not a stored grant for execution. Read-only GET uses an immutable
state/root/time observation and never refreshes, renews or retries. The inventory
retains the existing 1024-child bound and pages 25 rows in UI.

Single-child withdrawal requires the participant session, CSRF and explicit native
form confirmation, with an exact grant/child preflight. Existing host authority
checks remain authoritative. A durable local withdrawal applies immediately and
known-id repetition reuses one signed artifact without changing the parent or
siblings. Publication is separately `not-requested`, `pending`, `confirmed` or
`covered-by-parent`: the latter two require authenticated signed status, and an
expired authentic observation can still prove known revocation. Parent coverage
does not falsely claim an explicit child acknowledgement.

The pending browser gate covers actual rendered scope/selection, failed
confirmation/CSRF, concurrent submission, lost response/repetition, sibling
preservation and refused delivery. Import, unlock, restart, status reads and
navigation never resume blocked work or create sovereign authority. Qualification
uses a synthetic federation without model/VM; P076-034 and release readiness are
not implied.

### Qualified individual child decisions (P076-035, 2026-10-21)

The separate P076-035 gate is `done`: normal attempt 09 passes 38/38 actual-browser
cases on clean Node `baaef9d8` / Orbidocs `a889d11c` with six unchanged binaries
and the pinned browser.
`node:docs/evidence/limited-messaging/2026-10-21-child-consent-ui/README.md`
retains signed public proofs and identical `qualified` results before/after
archive extraction, together with the failed attempt history. The browser pack
passes 119/119 tests, including 17 actual-proof cases.

The synthetic ordinary participants remain outside root. Exact rendered child
selection, foreign-target/confirmation/CSRF refusals, concurrent tabs, one lost
response and explicit replay correlate with a single signed directory withdrawal
and immutable local receipt. The parent stays active and sibling public facts stay
unchanged. Actual reverse delivery succeeds; subsequent delivery under the withdrawn child is refused, while
accepted-only contact history remains accessible. No model or VM ran.

This closes P076-035 only. P076-033 custody and P076-034 final mixed qualification
remain open, with `full_candidate_qualified=false` and `release_ready=false`.
Historical P076-032/MSG-ONB-007/008 measurements retain their original API-only
individual-withdrawal scope.

### P076 organization custody checkpoint (2026-10-23)

The separate P076-033 gate is locally qualified: clean Node `16c39fa1` / Orbidocs
`f7509ea6`, 1423 conformance plus 123 capsule executions, 34 strict sovereign
phases and 42 browser cases. Threshold issuance and any-authorized issuer
withdrawal add no sovereign authority to ordinary participants or custodians.
Public proofs requalify identically before/after extraction at
`node:docs/evidence/limited-messaging/2026-10-23-org-custody/README.md`.
This does not reopen historical MSG-ONB-007/008 or P076-035 scopes. P076-034
and its extra A2 renewed-sender diagnosis remain open; full-candidate and release
readiness are false. No model/VM execution is involved.

### P076-034 continuation (2026-10-23)

The final limited-grant candidate remains separate from the completed focused
P097/MSG-ONB gates. A2's extra diagnostic selected an older same-peer/schema INAC
offer; the observer now matches the exact current request/artifact generation and
uses the actual local-contact projection. Mixed sovereign/delegated exchange is
also being requalified. A third provider reaches host discovery but its challenge
API initially required a local service token. P061 now adopts explicit operator
opt-in for public challenge/redeem, with default-closed access and protected
status/debug/lifecycle. The synthetic OTP delivery read uses only the provider's
operator token; it is not shared with participants. Historical evidence and release status remain unchanged.

The separate-provider case includes explicit provider-operator admission of the
participant's signed public contact claim through the existing catalog API.
Ordinary publication remains local; remote self-service publication is not
claimed. Control proof, admission, public lookup and native contact addition are
separate observations; no provider token is distributed to participants.

The P076-034 review also coalesces each UI client's component preparation. Two
wizard jobs observe eligibility inside a shared slot before one explicit enable,
so the next job sees the committed choice instead of racing the supervisor's
nonblocking configuration guard. Independent operator changes retain 409 refusal;
conflicted or unknown writes are never automatically repeated. This is preparation
coordination, not authority, runtime readiness or global configuration locking.

Periodic source reconciliation shares that owner guard. Its exact pre-effect busy
refusal has a typed UI audit reason; stale/unknown conflicts retain refusal.
Acceptance preserves both competing results and accepts preparation only after
an independent successful submission, or one newly measured explicit UI action
when both original attempts were provably busy. This is bounded refusal handling,
not automatic mutation retry or a relaxed authority decision. P076-034 remains
in progress pending the complete retained candidate.

P076-034 is paused at the operator's request for branch integration. Reviewed
channel/report repairs are committed at Node `f84a3ef7` / `22b428f8` and Orbidocs
`e38c581e`. Candidate12 completed conformance; strict Story-010 was deliberately
interrupted before the ten final scenarios. Its original incomplete output is
retained separately, with no full-candidate or release claim. Resume only after
explicit continuation, with a fresh complete gate on clean integrated sources.


### P076-034 local final qualification (2026-10-24)

Clean Node `f38b821c6259b8c4a321025f650aced21e1dd963` / Orbidocs `afe06116c6172e19398a50977577baf72975c7cd`, one unchanged six-binary set,
`1559 conformance plus 188 original capsule executions`, strict sovereign Story-010 and all ten runtime scenarios.
Exact signed public proofs qualify identically before/after archive extraction.
`full_candidate_qualified=true`, `release_ready=false`; synthetic federation, no model/VM.
See `node:docs/evidence/limited-messaging/2026-10-24-final-candidate/README.md`.

The full sequence carries the focused onboarding, recovery, accepted-only contact
history, child-consent and organization-custody regressions into the mixed/provider
gate. A2 binds the exact current offer to its outbox artifact generation.

Explicit contact and INAC decisions remain independent. Delegated beneficiaries,
delegates and custodians receive no sovereign authority. The separate
provider substitutes protected dev-mailbox OTP delivery and explicitly
admits the participant-signed claim through its operator API. Actual
email/SMS delivery and remote self-service publication are not qualified.
Historical focused/refused runs retain their original source pins and
results. P076-036 remains planned; production root activation and release
readiness remain separate gates.
The earlier 54-action focus remains a report-contract refusal. This fresh
complete candidate does not retrospectively repair its reserved-field error
or promote any earlier refused attempt or focused diagnostic.

### Component preparation follow-up — 2026-10-24

The explicit UI preparation cycle now has a 20-second total budget, including
local coalescing, a bounded settings read and the existing bounded enable POST.
The daemon owner waits up to one second for a reconciliation transition, then
retains its approved-plan/source-CAS checks and idempotent no-op behavior. Two
independent clients enabling an already-enabled component do not repeat its
lifecycle. Exhausted busy, stale source and unknown mutation outcomes remain
explicit refusals; no client blindly replays a write. Six UI and nine real-owner
tests plus independent review qualify this follow-up, separately from the
historical P076-034 candidate. Component eligibility still grants no Messaging
or sovereign authority.
