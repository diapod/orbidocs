# Local Relationship Layer

The Local Relationship Layer is the host-owned, vault-backed source of
truth for the user's private relationship state: relationship classes,
membership facts, pairwise nym continuity, and relationship-derived
policy predicates that turn participant-level trust into bounded,
explicit node-level decisions.

Status: `accepted`

Date: `2026-05-19`

Based on: `doc/project/40-proposals/065-local-relationship-layer.md`

## Executive Summary

Messaging, Artifact Delivery, and Contact Catalog stop owning partial
models of "who this person is to me". One layer holds the canonical
private relationship state. Schema shape:

```text
append relationship-class, relationship-membership-fact,
   pairwise-nym-binding-fact events
  -> derive current projection (class definition, membership, nym binding)
  -> evaluate relationship-policy-predicates on demand
  -> return relationship-policy-decision to middleware/host
  -> verify replay equivalence in tests
```

Sealed vault event log is the recovery source of truth. SQLite projection
under `<data-dir>/storage/local-relationships.sqlite` is a rebuildable
performance cache per Solution 028. Middleware never reads sealed state;
it declares trust requirements and receives bound decisions.

## Context and Problem Statement

Three subsystems currently co-own personal relationship state:

- Messaging previously defined what a `contact` is. Before first release,
  that ownership was removed; contactability now comes from Local
  Relationship membership facts.
- Artifact Delivery references `friends` without owning its definition;
  the leak rests on Messaging conventions.
- Contact Catalog accreted local annotation onto its public-discovery
  surface.

Concrete consequences: a custom class (`book-club`) has no home; "block"
exists at two layers and drifts; pairwise nym continuity is reasoned
about ad-hoc; and personal data about peers lives outside the Pseudonym
Vault recovery model. Cross-cutting changes (privacy class, retention,
operator UI) are not possible in any one place.

## Load-Bearing Invariants

The solution exists to enforce these. Implementations that violate any
one are non-conformant.

1. **Label is not authority.** Class membership is never, by itself, a
   capability grant. It may be policy input; capabilities flow through
   passports and admission.

2. **Classes and memberships are separate entities.** Class is an
   operator-defined policy bundle (mutable projection, every change
   emits a fact). Membership is an append-only fact.

   Each membership names its basis: an independently authored local decision or
   a passport-derived projection with the originating passport id. The host
   reduces independent decisions separately, so a later portable projection
   cannot grant authority or erase an independent denial. Messaging can use
   independent receive consent only while its receiver currently has authority
   in the active root; a delegated receiver's local facts only restrict consent.

3. **Membership facts are strictly local-emitted.** No wire-shape
   inbound. Other subsystems may *trigger* local emission; the fact is
   always produced locally with `actor/ref` of a host-issued operator
   binding.

4. **Canonical state lives in the Pseudonym Vault.** Vault-sealed event
   log + latest sealed snapshot is the recovery source of truth. SQLite
   projection is a rebuildable cache, never authority.

5. **Reserved IDs + mandatory namespace.** Four reserved well-known
   class IDs form a PGP-style trust gradation: `untrusted`, `contacts`,
   `friends`, `trusted` — each with seeded default policy. All other
   classes MUST be namespaced (`vendor.example/...`,
   `operator-local/...`). Custom namespaced classes that visually
   shadow a reserved name (e.g. `vendor.x/trusted`) are allowed —
   namespace makes the distinction explicit; `is_reserved_class_id`
   returns `false` for namespaced variants. `blocked` is intentionally
   NOT a class — it is a *status* on memberships, never a class. A
   definition collision on a reserved or namespaced ID fails the
   readiness gate at daemon start; classes are not silently merged.

   **Reserved classes cannot be archived.** Operator may promote/demote
   memberships across reserved classes, but `archive_class(<reserved>)`
   returns `cannot-archive-reserved-class` error. This guarantees
   recovery from any vault snapshot lands in a consistent state where
   all four reserved classes exist with their seeded definitions.

6. **Classes are archived, never deleted.** Archive transitions the class
   out of active resolver results; facts remain in the event log.

7. **Class definitions are mutable projection; every change emits a
   fact.** Current class is mutable; `relationship-class-changed.v1`
   captures every transition for audit.

8. **Relationship membership informs autonomous host policy but never
   becomes node-node authority by itself.** Relationship-derived node
   trust requires all of: (a) local membership, (b) verified
   subject-to-node evidence, (c) explicit local policy predicate, (d)
   normal capability/passport/admission, (e) bounded effects. This is
   local political projection, never trust propagation.

## Storage Architecture

Three layers with explicit authority order:

| Layer | Role | Authority |
| --- | --- | --- |
| Sealed event log + latest sealed snapshot | Vault-backed inner entries (kind `local-relationship`) | **Canonical truth** |
| Sealed snapshot alone | Checkpoint accelerator (skip replay before `tx/id`) | Recovery accelerator, never alternate authority |
| SQLite projection | `<data-dir>/storage/local-relationships.sqlite` per Solution 028 | Rebuildable cache, deletable, never authority |

**Authority ordering rule (non-negotiable):** discarding the snapshot but
keeping the event log is recoverable. The inverse is not.

### Privacy Boundary in the SQLite Projection

No plaintext relationship state on disk outside the vault. Three
acceptable shapes:

| Mode | Content | Status |
| --- | --- | --- |
| Encrypted-at-rest | Cell-level AEAD with per-store key derived from vault | First-iteration target |
| Opaque references only | Vault-internal opaque refs + `tx/id`; lookups resolve via vault | Acceptable if cell-level AEAD deferred |
| Plaintext | Forbidden in target state | Not an accepted Local Relationship projection mode |

The existing `local-contacts.sqlite` daemon-side plaintext store is
labelled transitional and is outside this projection boundary.

### Write Path

```text
1. validate request, resolve class/contact refs, check owner space
2. append membership event to sealed event log (single fsync)
3. update SQLite projection in same SQL transaction (Solution 028)
4. emit relationship-membership-fact.v1 to subscribers
5. schedule vault snapshot recheckpoint if threshold reached
```

### Snapshot Recheckpoint Cadence (Performance Profile from Solution 028)

| Profile | After N events | Or idle T seconds |
| --- | --- | --- |
| `minimal` | 50 | 30 |
| `balanced` | 100 | 60 |
| `full-audit` | 25 | 15 |

Crash recovery: replay sealed event log forward from last good snapshot.
Snapshot is correctness checkpoint, not latency checkpoint.

## Schemas

All schemas land in `orbidocs/doc/schemas` with mirror under
`node/protocol/contracts`. New schemas drop the `local-` prefix;
`local-contact.v1` is preserved unchanged for backward compatibility.

### Class definitions (mutable projection)

- `relationship-class.v1` — class definition with policy fields
  (`grant-policy/default-allowlist`, `grant-policy/suggested-defaults`,
  `grant-allowlist`, `verification/required`, `privacy/profile`,
  `retention/profile-ref`). `grant-allowlist` requires operator action;
  `grant-policy/*` never grants automatically.

- `relationship-class-changed.v1` — append-only event for every class
  create/update/archive/unarchive transition. Create/update/unarchive
  carry the next class snapshot; update/archive/unarchive carry the prior
  snapshot. Archive and unarchive require `reason/code`, and archive
  forbids `next/definition` so the audit event is an explicit lifecycle
  transition rather than an implicit definition rewrite. UI reads class
  projection; audit reads this fact stream.

### Membership facts (append-only)

- `relationship-membership-fact.v1` — append-only fact with `owner/ref`
  (whose relationship space), `contact/ref`, `class/id`, `status` ∈
  {`active`, `pending-outgoing`, `pending-incoming`, `blocked`,
  `revoked`}, `actor/ref`, `event/at`, `tx/id`, `supersedes/fact-id?`
  (projection hint only — prior fact never deleted),
  `reason/code?`/`reason/note?`/`context/ref?`.

  `owner/ref` answers "whose relationship is this?" — essential on
  multi-operator nodes. Single-operator defaults to node primary
  operator binding.

### Pairwise nym continuity

- `pairwise-nym-binding-fact.v1` — append-only event:
  `event/kind` ∈ {`observed`, `rotated-into`, `retired`},
  `nym/value`, `prior/nym?`, `context/kind`, `context/ref?`,
  `detected/by`, `evidence/ref?`, `tx/id`.

- `pairwise-nym-binding.v1` — sealed projection reducing
  `pairwise-nym-binding-fact.v1` to current state per (contact, context).
  History is derived from facts, never mutated in place.

For messaging MVP, the user wizard does **not** create a global messaging nym.
It creates or reuses a local routing subject for contactability. A pairwise nym
binding is created when a contact request or relationship is accepted, with
`context/kind = messaging` and a contact-scoped context. The MVP default is one
pairwise nym per accepted contact; per-thread nyms remain a post-MVP privacy
layer. Messaging treats that pairwise nym as the preferred per-contact receiver
subject. Transport delivery may still resolve it through a private binding or
projection to a node or routing subject; a separate per-contact routing subject
is a fallback receive-route profile, not the default relationship identity.

### Relationship-derived policy

- `relationship-policy-predicate.v1` — declarative condition (middleware
  or operator-defined). Fields: `predicate/kind`,
  `local/operator-ref?`, `remote/operator-binding-ref`,
  `required/class-ids[]`, `required/status`, `action/kind`, `effect/scope`,
  `ttl?`, `failure/mode` ∈ {`deny`, `require-operator`, `quarantine`},
  `declared/by`. `effect/scope` is mandatory; predicates never bind
  general authority.

- `relationship-policy-candidate.v1` — host-internal read model for
  diagnostic / audit / candidate ranking. `candidate/effects[]` (not
  `allowed/effects[]`) signals possible permissibility, never grant.

- `relationship-policy-decision.v1` — host-bound outcome:
  `decision` ∈ {`allow`, `deny`, `quarantine`, `require-operator`},
  `reason/code` (closed enum), `evidence/ref[]` (redacted),
  `effect/scope`, `valid/until`, `decided/by`/`decided/at`, `tx/id`.
  This is the only shape middleware sees.

### Vault schema extension (additive)

- `pseudonym-vault.v1` (existing) — additively accept `local-relationship`
  as inner-entry kind. Forward-compat: readers MAY ignore unknown kinds;
  importers/resealers MUST preserve unknown kinds verbatim;
  `critical=true` entries fail closed on unknown kind; integrity
  violations always fail closed.

### Existing schemas with documentation-only changes

- `local-contact.v1` — schema unchanged. Documentation now states the
  boundary explicitly: Local Contact Store owns private contact records
  (raw handles, labels, UX metadata); Local Relationship Layer owns
  classes, memberships, policy predicates, and pairwise relationship
  facts.

## Read Models and Redaction Levels

Three named read projections; consumers declare needed level; layer
refuses higher detail than the class `privacy/profile` allows.

| Level | Content | Consumers |
| --- | --- | --- |
| `sealed-only` | Full record incl. notes, reasons, history | Recovery, audit, operator forensics under explicit grant |
| `operator-visible-summary` | Display name, active class memberships, last-event timestamp | Operator UI inbox, dashboard |
| `ui-row` | Display name + opaque contact-ref | Contact list sidebar, AD candidate diagnostic |

`privacy/profile` on class definition sets upper bound for that class.
Default `sealed-only`.

## PGP-Style Trust Gradation

Four reserved classes form a familiar trust gradation inspired by PGP
trust levels (`unknown < marginal < full < ultimate`). The gradation is
**convention**, not enforced linear ordering: the schema does not
implement "level ≥ X" comparisons. Each predicate explicitly lists the
required class IDs in `required/class-ids[]`. This keeps custom
namespaced classes (`vendor.x/book-club`, `operator-local/inner-circle`)
living alongside the hierarchy without trying to slot them in.

| Tier | Operator meaning | Verification | Routine actions | Privacy |
| --- | --- | --- | --- | --- |
| `untrusted` | Known but explicitly distrusted | none | none (per-action explicit grant required) | operator-visible-summary |
| `contacts` | Known, partial trust | `peer-mutual-accept` | correspondence | operator-visible-summary |
| `friends` | Known, full routine trust | `operator-explicit` | correspondence + routine opt-in | sealed-only |
| `trusted` | Known, ultimate trust | `operator-explicit + secondary-confirmation` | broader scope incl. custody, delegation, governance | sealed-only |

Predicate writers compose against this gradation by listing required
classes explicitly, e.g. "at least contacts" becomes
`required/class-ids: ["contacts", "friends", "trusted"]`. There is no
hidden `>=` operator over class IDs.

## Default Class Seeds

Reserved classes ship with seeded definitions written via
`relationship-class-changed.v1` at first daemon start (so seed is
auditable, not magic).

```text
untrusted:
  default-status: active
  grant-policy/default-allowlist: []
  grant-policy/suggested-defaults: []                       # nothing auto
  grant-allowlist: []                                       # nothing routine
  verification/required: []                                 # "known and intentionally distrusted"
  privacy/profile: operator-visible-summary

contacts:
  default-status: active
  grant-policy/default-allowlist: []
  grant-policy/suggested-defaults: [messaging-receive@v1]
  grant-allowlist: [messaging-receive@v1]
  verification/required: [peer-mutual-accept]
  privacy/profile: operator-visible-summary

friends:
  default-status: active
  grant-policy/default-allowlist: []
  grant-policy/suggested-defaults: [messaging-receive@v1, ad.direct-target]
  grant-allowlist: [messaging-receive@v1, ad.direct-target, agora.private-topic]
  verification/required: [operator-explicit]
  privacy/profile: sealed-only

trusted:
  default-status: active
  grant-policy/default-allowlist: []
  grant-policy/suggested-defaults: [messaging-receive@v1, ad.direct-target, agora.private-topic]
  grant-allowlist: [messaging-receive@v1, ad.direct-target, agora.private-topic,
                    memarium.custody-accept, delegation.receive]
  verification/required: [operator-explicit, secondary-confirmation]
  privacy/profile: sealed-only
```

Seed grants nothing automatically. Operator confirmation at install /
membership append is the gate. Reserved classes cannot be archived
(invariant 5).

The `untrusted` seed is the strictest in the gradation: every action,
including `messaging-receive`, requires explicit per-contact operator
grant. This prevents "known and intentionally distrusted" from
functionally collapsing into `contacts`.

The `trusted` seed requires **two-step verification**:
`operator-explicit + secondary-confirmation`. Concrete realisation of
secondary-confirmation (time-delayed 2-step UI dialog, separate
session, or stronger flow such as cross-signed passport) is M4 (UI)
implementation detail — the contract here is that two distinct
verification steps must succeed before a membership transition into
`trusted` is committed.

### Gradation: `untrusted` → `contacts` → `friends` → `trusted` → custom → predicate

The four-tier gradation covers the linear trust axis. Departures from
that axis use:

| Path | When to use |
| --- | --- |
| Tier promotion / demotion | The contact has moved up or down the trust gradation. Promotion to `trusted` requires secondary-confirmation; promotion to `friends` requires operator-explicit; demotion to `untrusted` is one-click. Each transition emits a `relationship-membership-fact.v1`. |
| Custom namespaced class (e.g. `operator-local/inner-circle`) | The operator wants a class semantically distinct from the four reserved tiers — different verification, different `privacy/profile`, narrower grants — without touching reserved seeds. Custom classes that visually shadow a reserved name (e.g. `vendor.x/trusted`) are allowed; namespace makes the distinction explicit. |
| Per-person grant via existing capability/passport mechanism | A single peer needs one specific capability without class semantics. Heavier process by design; relationship layer is not the only path to a grant. |
| Relationship-policy predicate with bounded `effect/scope` | Situational, bounded autonomy. E.g. `crisis.assist` predicate accepting `contacts` and `friends` and `trusted` as inputs under `effect/scope = crisis:assist-bounded`. Class is the *input*; predicate scope is the *bound*. |

**Crisis flows are explicitly the predicate path, not a hardcoded class
power.** A predicate may declare that `contacts` qualifies for
`crisis.assist` while `friends` and `trusted` qualify for a wider crisis
scope — the classes provide eligibility input, the predicate scope
provides the bound. This is orthogonal to `grant-allowlist`: the class
never gives *routine* crisis authority; the predicate gates a *specific
bounded* crisis scope through normal capability/passport checks.

Operator UI labels SHOULD make the gradation visible:

- **untrusted** — known but explicitly distrusted; per-action accept required
- **contacts** — known peers; correspondence
- **friends** — close peers; correspondence + routine opt-in actions
- **trusted** — fully trusted peers; custody, delegation, governance possible

UI SHOULD color-code or otherwise visually distinguish the four tiers so
operators can scan a contact list and immediately read the trust posture.
This wording is part of the operator-visible vocabulary, not the
machine-readable schema. The schema enforces the policy difference
through `grant-allowlist`, `verification/required`, and class invariants.

## Daemon API (Local Host-Owned)

No public protocol capability in this iteration. Local-authenticated
host capabilities for in-process and supervised middleware consumers:

```text
local-relationship.class.list
local-relationship.class.upsert
local-relationship.class.archive

local-relationship.membership.append
local-relationship.membership.list
local-relationship.membership.latest
local-relationship.class-members.list

local-relationship.nym-binding.upsert
local-relationship.nym-binding.list

local-relationship.group.resolve

local-relationship.predicate.list
local-relationship.predicate.register
local-relationship.predicate.evaluate
local-relationship.decision.list
```

Each capability declares allowed callers in effective host config. A
caller without explicit grant fails closed with `caller-not-authorized`,
even from within the daemon process.

### API surface

```text
list_classes(filter?) -> [RelationshipClassV1]
upsert_class(class) -> RelationshipClassV1
archive_class(class_id, reason) -> ClassArchiveResult

append_membership(owner_ref, contact_ref, class_id, status, actor_ref, reason_code, context_ref?)
  -> MembershipFactV1
list_memberships(filter?) -> [MembershipFactV1]
latest_membership(owner_ref, contact_ref, class_id) -> Option<MembershipFactV1>
list_class_members(owner_ref, class_id, status_filter?)
  -> [(ContactRef, latest_status, latest_fact_id)]

upsert_nym_binding(contact_ref, context_kind, context_ref?, nym, detected_by)
  -> PairwiseNymBindingV1
list_nym_bindings(contact_ref?, context_kind?) -> [PairwiseNymBindingV1]

resolve_group(group_id) -> [ResolvedRelationshipCandidate]

list_predicates(filter?) -> [RelationshipPolicyPredicateV1]
register_predicate(predicate, declared_by, operator_acknowledgement)
  -> PredicateRegistration
evaluate_predicate(predicate_ref, action_context) -> RelationshipPolicyDecisionV1
list_decisions(filter?) -> [RelationshipPolicyDecisionV1]
```

`ResolvedRelationshipCandidate` carries `contact/ref`, `class/id`,
`relationship/fact-id`, `candidate/status`, `resolved-at-tx/id`,
optional `route-hints[]`. AD performs its own passport/capability checks
against each candidate.

## Relationship-Derived Policy Predicates

The canonical mechanism for autonomous host decisions that need local
relationship context. Replaces any "node trust projection" layer.

### Architecture

```text
participant-participant relationship  (local relationship layer)
  + subject-to-node evidence          (node-operator-binding.v1, P043 attestations, …)
  + local policy for action kind      (relationship-policy-predicate.v1)
  + capability/passport/admission     (existing mechanisms — unchanged)
  -> bounded host action (allow/deny/quarantine + scoped effects)
```

### Three-tier separation

| Concept | Role |
| --- | --- |
| **Predicate** | Declarative condition: "for action X, require relationship class Y in owner's space". |
| **Candidate** | Host-internal eligibility input: "this remote operator matches the predicate with this evidence and these bounds". Diagnostic / audit / ranking surface. |
| **Decision** | Host-bound outcome: "allow/deny/quarantine for this concrete action with this scope". Only shape middleware sees. |

### Autonomous host decisions (use cases)

| Action kind | Required class (example) | Bounded effect scope |
| --- | --- | --- |
| `artifact.custody.accept` | `friends` | `artifact.custody:short-ttl` |
| `crisis.assist` | `guardians` or `friends` | `crisis:assist-bounded` |
| `gossip.accept` | `contacts` | `gossip:quarantine-only` |
| `attestation.accept-routing-hint` | `friends` | `routing:hint-only` |

`effect/scope` is mandatory and unique per action-kind family. Scopes do
not compose; "friend" for custody is not "friend" for crisis.

### Standing permission for direct copies {#f2f-policy}

[P065-F2F-001 revision 1](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#revision-1)
freezes the optional design. Keep both transformations in the host.
Their local results are separate from transport and storage effects.

```text
resolve-approved-audience(selection, relationships, evidence)
    -> approved bindings and private omissions

evaluate-direct-copy(policy, relationships, evidence, offer)
    -> bounded decision and effective limits
```

Use A's authority for selection and B's for intake. The AD group hook
from M6 serves the primary operator. Reuse the underlying projection
with the actual owner's reference before adapting to AD. Read class
state with membership facts. Distinguish the [group outcomes](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#groups)
before an empty result loses its meaning. Preserve evidence through
the [dispatch comparison](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#snapshot).

On receipt verify the [personal binding](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#peer).
Check blocks for this owner across aliases before evaluating positive
rules. An operator predicate alone cannot establish the sender.
Use the [local permit and owner opt-in](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#rules)
for standing intake. Reuse `evaluate_predicate` for the supported
membership check. Prove a common qualifying class across the rule,
permit and predicate. A first match cannot prove that intersection.
Check the separate per-contact grant for `untrusted` across aliases
on both paths. A one-use prompt can admit a verified nonmember
without any membership change. Reconcile invitation and contact usage
under the same local accounting reference.
Keep permissions outside the class metadata upsert and preserve
the four factory seeds. An operator's package approval cannot express
the receiving participant's consent.
Use [P040's operation boundaries](../../40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
for F2F04/07/09. With two participants on one node apply each rule
only to its owner. Disable automatic receipt while preserving existing
terms. Test separate withdrawal of a grant and a view. Rebinding
recovery to another device requires fresh independent authorization.
Use the [pre-resolution vectors](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#audience)
to compare both selector orders. Keep unresolved members visible to
the sender. An empty participant group must never resolve to a
same-named daemon group. Check the pinned bindings again at dispatch.

For [FW06](../../40-proposals/042-inter-node-artifact-channel/f2f-wire-probes.md#fw06)
keep the approved mapping at the sender. Compare the opaque attempts
at the recording adapter and on the live peer legs. Keep group names
and the other recipients out of each exchange. Report any missing
binding at its first boundary. A recorded target alone proves only
the local selection.

Compute [contact and group allowances](../../40-proposals/065-local-relationship-layer.md#f2f-overrides)
inside the host after verifying the relationship binding. Resolve
numeric fields separately from predicates over all active memberships.
Use the per-field contact override, otherwise the smallest applicable
group limit, otherwise the default. P040 enforces physical and logical
capacity. Retain the same contact budget across routes and devices.
Test overlapping groups in both orders and a contact override above
the operator cap. A Flow sees only the bounded decision it needs.
Keep group and contact data local.

For [P065-F2F-002](../../40-proposals/065-local-relationship-layer.md#f2f-limit-preview)
return the inherited, explicit and capped values from the same
verified inputs. Reuse the per-field calculation with just the
selected exception omitted. Supply the explanation only to S001 for
the current owner. Check F2F09 in both edit orders and after a group
limit change. Reuse the revision checks at save, including memberships
and operator ceilings. Reject stale edits even if the contact record
itself is unchanged. An edit cannot reset usage, drop other exceptions
or send an explanation to Flow, AD or a remote peer.

For [F2F09 recovery](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#restore)
include the owner's numeric defaults, group and contact overrides
and removals in the sealed relationship events and snapshots. Rebuild
the projection for the verified owner. Keep unresolved preferences
inactive. If freshness is unknown, require explicit owner review.
Reconcile current limits and live claims before intake.
P065-F2F-002 still needs export and import evidence for both paths.

#### Isolated host checks for P065-F2F-003 {#f2f-probes}

Apply the [frozen controls](../../40-proposals/065-local-relationship-layer/f2f-policy-probes.md#controls)
to the two transformations above. The implementation recommendations
below follow the 2026-12-17 review of Node `16e6cbe7e`.
Start with existing host calls. Keep the fixture local and synthetic.

1. **Selection (F-01/02).** Reuse `resolve_group_candidates` in
   `node:daemon/src/local_relationship_store.rs`. Read the class
   state and A's membership facts together or revalidate their
   revisions. A candidate's transaction identifies a fact. It cannot
   establish completeness of a set, especially an empty one.
   Compare `ArtifactDeliveryLocalRelationshipGroupLookup` in
   `node:daemon/src/artifact_delivery_bindings.rs` with that result.
   Hold the represented owner fixed while reversing operator order.
   Exercise the actual adapter with a same-named configured group.
   Keep both per-member omissions and independent selection bases.
2. **Dispatch (F-03).** Record the decision immediately before
   `resolve_targets`. At [S023](../023-artifact-delivery/023-artifact-delivery.md#f2f-delivery)
   use a recording `DeliveryTransportAdapter` to capture each
   `TransportDeliveryRequest`. Compare the target authorization by ID
   and digest and the attempt key with the approved leg. Change a
   membership between these observations. Exclude new targets.
   A removed member needs an independent, still valid basis from
   the original approval. Check that a block defeats both bases.
3. **Personal evidence (F-04).** In
   `node:daemon/src/endpoint_routes/relationship.rs` keep
   `verify_relationship_policy_evidence` for operator facts. Supply
   [S006 peer proof](../006-capability-binding/006-capability-binding.md#f2f-consent)
   separately. Reject a predicate owner conflicting with B before
   evaluation. The store's `first_blocked_membership_for_candidates`
   has no owner parameter. Check B's current and independent blocks
   across aliases in B's scope before a positive membership or
   cached read. Repeat with the same block belonging only to B2.
   Test proof substitution with both senders permitted so a block
   cannot mask a missing personal check.
4. **Receiver (F-05/06).** Reuse `evaluate_predicate` in
   `node:local-relationship-core/src/lib.rs` for the supported check.
   Verify a common membership without rewriting the approved predicate.
   If it reports `friends` first but only `trusted` qualifies, prove
   the `trusted` match under the same predicate before granting custody.
   Compute numeric bounds over the full applicable set. Neither the
   display view nor a truncated list proves completeness. With a 60 s
   decision and evidence valid for 5 s, recheck at 5 s before producing
   a new effect.
   Supply recovered preferences, revisions and outstanding usage as
   separate inputs to the [limit cases](../../40-proposals/065-local-relationship-layer/f2f-policy-probes.md#limits).
5. **Evidence (F-07).** Reuse the Story-010 owner and group setup.
   Record calls to prior-outcome lookup, prompt, negotiation, transport
   and the owner effect port, including refusals before each. Compare the
   bounded output given to the disposition with the private decision.
   Expose no relationship facts to Flow or peers. Follow the
   [evidence checklist](../../40-proposals/065-local-relationship-layer/f2f-policy-probes.md#evidence)
   before claiming isolation. Document the smallest unsupported input
   before adding a host projection read or extending the evaluator.

For [P042-F2F-005](../../40-proposals/042-inter-node-artifact-channel/f2f-disposition-probes.md#controls)
export synthetic decisions at this boundary. In FD03 keep both
senders allowed while swapping the proof on one attempt. In FD04
distinguish permission to prompt from authority after approval.
For FD07 supply the effective ceilings, evidence expiry and stable
accounting reference separately from the owner's actual usage.
Pass only the bounded projection to [S019](../019-middleware/019-middleware.md#f2f-flow).
Recorded decisions cannot qualify the resolver here.

For [FI04](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#fi04)
compare the actual host's decisions on the four participant pairs
before AD lookup. For [FI08](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#fi08)
compare the effective ceilings with actual pending and live claims.
A second authenticated device needs its own grant and shares the
same contact allowance. Keep group details local.

### Middleware trust requirements declaration

Middleware declares requirements, not decisions. Package manifest:

```json
{
  "trust_requirements": [
    {
      "id": "accept-friend-custody",
      "predicate/kind": "operator-relationship-class",
      "required/class-ids": ["friends", "trusted"],
      "required/status": "active",
      "action/kind": "artifact.custody.accept",
      "effect/scope": "artifact.custody:short-ttl",
      "failure/mode": "quarantine"
    }
  ]
}
```

Operator approval at install time is required. Readiness gate refuses
to enable a package whose trust requirements have not been explicitly
acknowledged.

### Middleware boundary (INVARIANT)

```text
Middleware MAY declare relationship-derived policy requirements.
Middleware MUST NOT directly read sealed relationship state.
Middleware MUST NOT turn relationship membership into authority.
The host evaluates predicates and returns relationship-policy-decision.v1
with redacted evidence refs.
```

Middleware sees decision objects only:

```json
{
  "schema": "relationship-policy-decision.v1",
  "decision": "allow",
  "predicate/ref": "accept-friend-custody",
  "action/kind": "artifact.custody.accept",
  "effect/scope": "artifact.custody:short-ttl",
  "evidence/ref": ["...redacted..."]
}
```

Never the candidate, the membership fact, or any sealed state.

### Evaluation flow

```text
remote-action arrives
  -> verify node-operator-binding.v1 (P043 / capability layer)
  -> resolve remote operator participant
  -> look up matching predicate(s) for action/kind
  -> build candidate(s):
       fetch membership in owner's relationship space
       gather evidence refs (binding, attestations, passports)
       check status, valid/until, limits
  -> capability/passport/admission checks (existing layers)
  -> emit relationship-policy-decision.v1
  -> return decision to middleware / autonomous handler
  -> if allow: execute bounded effect within declared scope
  -> if quarantine: deferred operator review
  -> if deny: terminate with reason/code
```

All stages must pass. For [direct copies](#f2f-policy) also verify
the sending participant and receiving owner before evaluating the
rule. Do not infer either from the operator or use generic quarantine
to retain an unapproved payload.

## Pre-Release Migration Decision

Phase 1 + Phase 2 commit in first iteration. Because there is no released
legacy user data, Phase 3 + Phase 4 are collapsed into a breaking
pre-release removal of the compatibility bridge.

| Phase | Scope | Status |
| --- | --- | --- |
| 1 | Layer exists; no consumer migration | first iteration |
| 2 | Messaging, AD, and Contact Catalog consume Local Relationship directly; no legacy bridge | first iteration |
| 3 | Legacy bridge removal | obsolete before release |
| 4 | Legacy fact/table deprecation | obsolete before release |

### Canonical write order

```text
1. append event to sealed event log; failure aborts
2. update SQLite projection in same transaction
3. emit relationship-membership-fact.v1 subscriber notify
```

There is no `contacts_membership` cache, no bootstrap migration endpoint,
and no `contacts.membership-changed.v1` compatibility fact in the target
state.

## Relationship to Other Solutions

- **023 Artifact Delivery** — AD `selector/kind = "group"` calls
  `resolve_group(...)`; AD never knows what `friends` is. AD inbound
  acceptors may require relationship-policy predicates for autonomous
  decisions. Passport/capability checks remain unchanged.
- **025 Contact Catalog** — public discovery / route-set lookup only.
  Local annotations and membership state removed from Catalog. Flow:
  `Catalog lookup → Relationship annotation → consumer policy`.
- **026 Pseudonym Vault** — relationship state lives as sealed inner
  entries (kind `local-relationship`). Recovery bundle automatically
  includes relationship state. Schema extends `pseudonym-vault.v1`
  additively.
- **027 Messaging Middleware** — consumer:
  - reads active `contacts` membership for inbound/outbound policy;
  - on `contact-request.accept`, triggers membership append;
  - emits `messaging-receive@v1` based on relationship state;
  - may declare `trust_requirements` in package manifest;
  - stops being canonical owner of `contacts`.
- **028 Temporal Storage Convention** — full convention applies:
  transactions, events, current projection, replay equivalence,
  performance profile drives snapshot recheckpoint cadence.
- **043 Node Address Attestation Fallback** — predicate evaluation
  consumes `node-address-attestation.v1` as subject-to-node evidence.
  Receiver still makes local policy decision per P043.
- **057 Notifications** — operator notifications for class management
  events and migration completion; contact-specific notification
  preferences live in Relationship Layer.
- **063 Inquirium** — `context_refs` resolver may read redacted views
  per request retention policy.

## Trade-offs

### Benefits

- Single source of truth for "who is this person to me".
- Class extensibility without touching Messaging, AD, or Catalog.
- Pairwise nym continuity has a home.
- Privacy boundary clear: relationship state never escapes vault as
  plaintext.
- AD generic via `resolve_group`; no `friends`-specific paths.
- Concrete migration path, not aspirational.
- Autonomous host decisions become explicit and bounded.

### Costs

- New layer to learn for operators.
- Vault snapshot recheckpoint adds background I/O.
- Pre-release data stores may be destructively cleaned when legacy
  relationship tables are present.
- Schema additively changes `pseudonym-vault.v1`.

### Constraints

- SQLite still serializes writers; per-fact UI latency depends on event
  log append speed, not snapshot recheckpoint cadence.
- Predicate evaluation depends on node-operator-binding evidence —
  binding absence ≠ binding deny.

## Failure Modes and Mitigations

| Failure mode | Mitigation |
| --- | --- |
| Vault seal fails during recheckpoint | Event log remains source of truth; recheckpoint retries with exponential backoff; operator notification on persistent failure. |
| Legacy messaging relationship state exists on disk | Pre-release startup migration drops the obsolete tables/facts; there is no runtime bridge or `migration-pending` state. |
| Class collision at startup | Readiness gate fails with `relationship-class-conflict` naming both producers. |
| SQLite projection diverges from event log | Replay equivalence checksum compare at startup; divergence triggers projection rebuild from log. |
| Peer-emitted fact attempts to enter layer | Inbound path does not exist by design; subsystem adapter translates peer-triggered events into local emissions with operator binding `actor/ref`. |
| Relationship state leaks to logs/traces | `privacy/profile` enforced per class; default `sealed-only`; redaction tests per Solution 028 anti-secret-leak pattern. |
| Operator archives class with active members | Allowed; members remain in event log; resolver excludes archived class from active queries; UI shows "X members of archived class". |
| Pairwise nym binding records grow unbounded | Per-context retention from performance profile; old bindings compacted past horizon. |
| Predicate evaluation runs with no node-operator-binding evidence | Returns `decision = deny` with `reason/code = "operator-binding-missing"`. No string-match fallback on participant id. |
| Middleware attempts to read sealed relationship state | Local capabilities do not expose membership lists to middleware; only `evaluate_predicate` returns a decision; direct list access fails closed. |
| Package declares predicate but operator never approved | Readiness gate refuses to enable package; predicate sits in `registered/pending-operator-approval`. |
| Predicate scope grows by accretion | `effect/scope` mandatory and unique per `(action/kind, effect/scope)`; readiness gate refuses duplicate scope from different packages without operator-acknowledged precedence. |

## Open Questions

No unresolved questions remain for the current local relationship slice.

Decisions inherited from Proposal 065:

1. `relationship-class.v1` retention horizon inherits from the host profile when
   `retention/profile-ref` is absent. A present ref is only a pointer to a
   host-owned Local Relationship retention profile; unknown refs fail closed at
   class write/update, reserved class overrides are disabled in the default host
   policy, and inline retention windows/deletion rules are not part of the class
   contract.
2. Pairwise nym `context/kind` should become registry-driven, seeded initially
   with `messaging`, `ad-direct`, `agora-topic`, and `inquirium-session`.
3. Pairwise nym continuity evidence is informational only in this slice and must
   not raise trust or grant authority until a later proposal defines thresholds
   and failure semantics.

## Next Actions

1. Add schemas in `orbidocs/doc/schemas`; mirror to
   `node/protocol/contracts`; extend `pseudonym-vault.v1` additively;
   update `local-contact.v1` documentation note.
2. Implement `node/local-relationship-core` (pure types, validators,
   projection reducer, group resolver, predicate evaluator).
3. Implement `LocalRelationshipStore` in daemon with vault-backed event
   log + SQLite projection per Solution 028.
4. Implement local-authenticated host capabilities and API surface.
5. Implement canonical Messaging integration (read/write Local Relationship only).
6. Implement AD `resolve_group` resolver.
7. Clean up Contact Catalog (remove `friends`, raw handles, local
   membership).
8. Implement relationship-policy predicate evaluator and middleware
   `trust_requirements` declaration mechanism.
9. Add operator approval flow for predicate registration via package
    install path.
10. Add operator UI for class management, membership inspection,
    predicate registration, and decision audit.
11. Replay equivalence tests + privacy regression tests per Solution 028.

## Tracking

### Optional direct-copy policy

Follow the [P065 tracker](../../40-proposals/065-local-relationship-layer.md#f2f-tracker)
for status. The completed M6 checks below cover a narrower path.

| Task | Design status or required evidence |
| --- | --- |
| P065-F2F-001 | Design frozen, revision 1, 2026-12-17. The [policy cases](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#acceptance) fix the expected outcomes against P042 and P040 revision 1. |
| P065-F2F-003 | [Probe plan frozen, revision 1, 2026-12-17](../../40-proposals/065-local-relationship-layer/f2f-policy-probes.md#revision-1). Node execution remains `todo`. Run the [isolated host checks](#f2f-probes) with Story-010 controls. Match each approval to dispatch. Verify crossed owner pairs, all permission rows, evidence expiry, allowances and incomplete recovery. Retain the [F-01–F-07 results](../../40-proposals/065-local-relationship-layer/f2f-policy-probes.md#completion) before live admission. |
| P065-F2F-002 | Repeat with [live P042 admission](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#completion), current P024 evidence, grant withdrawal, restart, duplicate prompts and P040 accounting. Check [exception previews](../../40-proposals/065-local-relationship-layer.md#f2f-limit-preview) against the admission resolver. Exercise both preference recovery paths, including missing and stale cuts. Verify that only authorized effects occur. |

### MVP Milestones

| ID | Milestone | Status | Notes |
| --- | --- | --- | --- |
| S032-M1 | Contracts | done | Schemas are present in `orbidocs/doc/schemas`, mirrored into `node/protocol/contracts`, schema-gated with positive/negative fixtures, and include the additive `pseudonym-vault.v1` `local-relationship` kind plus unknown-kind preserve/fail-closed rules. |
| S032-M2 | Pure core | done | `node/local-relationship-core` provides schema-shaped types, validators, reducers, active group resolution, relationship-derived predicate evaluation, owner-scoped membership keys, shared `route_key` canonicalization for contact/route identity matching, and read-model filters without I/O or daemon coupling. |
| S032-M3 | Storage + daemon API | done | Daemon owns `LocalRelationshipStore`, opens `<data-dir>/storage/local-relationships.sqlite`, replays sealed Pseudonym Vault `local-relationship` records at startup, seeds default `untrusted`/`contacts`/`friends`/`trusted` classes from the pure core when the vault is writable, rejects reserved-class archival with `cannot-archive-reserved-class`, permits operator metadata edits on reserved classes, exposes local control API, and advertises guarded host capabilities. SQLite projection carries `transactions`, `events`, `current_classes`, `current_memberships`, `current_nym_bindings`, `predicates`, `predicate_class_ids`, `decisions`, and predicate approval audit facts; projection cells are sealed with the daemon sealer AEAD backend under `local-relationship-projection:v1`, and lookup columns use sealer-derived keyed HMAC indexes. Control writes are vault-first: prepare record, append sealed Pseudonym Vault entry as commit point, then apply projection. Projection failures after vault commit mark `pending-vault-rebuild`; production projection-only mutation helpers are no longer part of the non-test API. Hard-MVP regression tests cover vault rebuild equivalence and plaintext projection leakage. |
| S032-M4 | Operator UI + trust requirements | done | Node UI exposes `/admin/local-relationships` for class, membership, predicate, evaluation, decision-audit, and package trust queue workflows. It distinguishes the four reserved tiers visually, submits predicate requirements as `required/class-ids[]`, validates that at least one class is selected before daemon submission, uses a typed `trusted` secondary-confirmation modal with bounded lifetime before approving predicates that include the top trust tier, and records predicate approval state as `pending`, `approved`, or `rejected`. Rejection requires a reason and writes a vaulted `local-relationship-predicate-approval.local.v1` audit record. Middleware package manifests can declare `trust_requirements[]`; signed package readiness blocks startup until approval, reports `predicate-rejected` after rejection, and shows latest/history approval context in the operator queue. |
| S032-M5 | Messaging canonical integration | done | Daemon `contact-request.accept` appends canonical `contacts` membership and pairwise messaging nym binding after local contact creation. `messaging-service` receives the primary operator `owner/ref` from daemon supervision, reads active `contacts` through `local-relationship.membership.latest`, writes canonical membership through `local-relationship.membership.append`, and fails closed if host/owner configuration is missing. User-mode wizard readiness checks this owner/ref path before entering the app and stores pseudonymous-only contactability without creating a global messaging nym. Daemon tests prove owner-scoped group resolution: owner A membership does not satisfy owner B. Story-010 acceptance tooling now has repeatable `--multi-operator-scope` coverage for contradictory owner-scoped memberships. `status = blocked` is consumed by the schema-scoped `contact-request.v1` AD/INAC preflight as the canonical local deny signal for public contact-request delivery. The pre-release `contacts_membership` cache, bootstrap migration endpoint, and `contacts.membership-changed.v1` compatibility fact have been removed. Story-010 strict `ad-smoke` passes over this canonical-only path. |
| S032-M6 | AD integration + Contact Catalog cleanup + hardening | done | Artifact Delivery has a host-composed dynamic group selector hook and daemon wiring to resolve relationship classes for the primary local operator into ordinary AD recipient selectors when `contact/ref` is directly AD-routable (`node:`, `participant:`, `routing:`), or when a `local-contact:` record carries a local `routing-subject/id` or participant `remote/subject`. Relationship membership/candidate contracts admit directly routable refs while pairwise nym binding contracts remain local-contact scoped. Tests assert empty dynamic groups do not fall back, unroutable relationship groups fail closed, and relationship candidates do not bypass AD outbound authority. Host predicate evaluation verifies available node-operator-binding evidence from the daemon binding store and redacts candidate/evidence detail before returning to middleware. Contact Catalog private-state cleanup is documented. Story-010 acceptance tooling now has one repeatable relationship runner plus a local CI wrapper covering strict canonical delivery, relationship-group delivery, and multi-operator owner-scope checks. AD config validation permits late-bound group references, so Local Relationship groups do not need static placeholder groups. The daemon identity store also imports verified `remote-disclosed` `node-operator-binding.v1` evidence with provenance, rejects inactive or tampered imports, and refuses to overwrite local-issued binding records. Predicate evidence verification rejects bindings revoked by the current revocation view, and Seed Directory revocation sync durably marks matching remote-disclosed binding records as revoked with revocation id and timestamp. |
| S032-D1 | Legacy bridge removal | done | Completed before first release as a breaking change: no legacy Messaging contact-membership table, migration endpoint, or compatibility fact remains. |
| S032-D3 | Public/federated protocol capability | deferred | Post-MVP only; the MVP boundary remains local-authenticated host API. A federated relationship capability needs a separate threat model, disclosure policy, remote audit semantics, and revocation/freshness contract before implementation. |
| S032-D4 | Richer multi-operator UX | deferred | Post-MVP operator layer for filters, comparison views, owner-scope explanations, and safer bulk review. Current UI remains sufficient for hard-MVP class, membership, predicate, package trust queue, and decision audit workflows. |
| S032-D5 | Relationship cardinality performance profile | deferred | Post-MVP profiling under realistic relationship cardinalities, including projection rebuild time, HMAC index lookup behavior, pairwise nym history growth, and group expansion cost. Current hard-MVP tests prove correctness and fail-closed behavior, not production-scale envelopes. |

### Capability Tracker

| ID | Work item | Status | Notes |
| --- | --- | --- | --- |
| S032-01 | Schema set: `relationship-class.v1` + `relationship-class-changed.v1` + `relationship-membership-fact.v1` + `pairwise-nym-binding-fact.v1` + `pairwise-nym-binding.v1` | done | Mutable class projection + append-only class change events + append-only membership + nym binding split into fact + projection. |
| S032-02 | Schema set: `relationship-policy-predicate.v1` + `relationship-policy-candidate.v1` + `relationship-policy-decision.v1` | done | Three-tier separation: declarative condition, host-internal read model, host-bound decision. |
| S032-03 | Extend `pseudonym-vault.v1` additively with `local-relationship` inner-entry kind; forward-compat ignore-but-preserve unknown kinds | done | Additive kind is schema-gated and implemented in `node/pseudonym-vault`; non-critical unknown entries preserve across reseal, while `critical=true` unknown entries fail closed. |
| S032-04 | Implement `node/local-relationship-core` (pure) | done | Types, validation, projection reducer, active group resolver, predicate evaluator, read-model filters, and shared `route_key` canonicalization for relationship/contact route matching. No I/O. |
| S032-05 | Implement `LocalRelationshipStore` in daemon | done | Store and projection exist with Solution 028-shaped `transactions`, `events`, and `current_*` tables; startup replay from Pseudonym Vault works. Projection payload cells are sealed by the node sealer AEAD backend, and lookup columns are keyed HMAC indexes. Control writes are vault-first and projection failures mark `pending-vault-rebuild`. Regression coverage proves vault rebuild equivalence and absence of plaintext relationship values in projection files. |
| S032-06 | Local-authenticated host capabilities + API surface | done | Control API and guarded host capabilities exist for membership append/latest, group resolve, predicate evaluate, class/membership/nym/predicate management, and decision reads. Direct middleware membership reads remain forbidden; class/predicate management stays control-plane only for hard-MVP. |
| S032-07 | Canonical Messaging integration | done | `messaging-service` reads point membership status from Local Relationship and writes canonical membership through `local-relationship.membership.append`; missing host/owner configuration fails closed. Story-010 strict `ad-smoke` covers the canonical-only path, and Story-010 tooling now has repeatable `--multi-operator-scope` owner isolation coverage. Broader multi-operator UI polish is post-MVP. |
| S032-08 | Legacy bootstrap migration removal | done | Removed before first release: no `contacts_membership` table, no `relationship_migrations` marker, no bootstrap endpoint, and no `contacts.membership-changed.v1` compatibility fact. |
| S032-09 | AD `resolve_group` resolver | done | AD group resolution is host-composed through Local Relationship classes and still performs normal outbound/admission authority checks after candidate expansion. Current tests cover dynamic override, empty-group fail-closed, direct `node:`/`participant:`/`routing:` refs, `local-contact:` route/participant mapping, unroutable member failure, and candidate-not-authority. Story-010 tooling now has `--relationship-group-delivery` to promote the accepted contact to `friends` and verify group resolution; the dedicated relationship acceptance runner executes this together with strict canonical and multi-operator variants. |
| S032-10 | Contact Catalog cleanup | done | Proposal/Solution/runbook state that Contact Catalog owns public/federable route-set discovery only; raw handles stay in Local Contact Store and classes/memberships/predicates live in Local Relationship Layer. Future UI wording sweeps remain ordinary regression hardening. |
| S032-11 | Operator UI: class management + membership inspection | done | `/admin/local-relationships` supports class upsert, membership append, predicate registration/evaluation, decision audit, and package trust queue review. Polished filters remain post-MVP UX work rather than a hard-MVP blocker. |
| S032-12 | Replay equivalence + privacy regression tests | done | Pure reducer replay/property coverage and vault unknown-kind roundtrip coverage exist; daemon projection reload, vault rebuild equivalence, and plaintext DB scans cover Local Relationship projection secrecy, and vault-first writes mark projection failures as rebuildable. Broader performance profiling remains post-MVP. |
| S032-13 | Default class seeds for `untrusted`, `contacts`, `friends`, `trusted` (PGP-style trust gradation) | done | Daemon seeds all four reserved classes via `relationship-class-changed.v1` from `default_class_definitions()` when an operator participant and writable vault are available. `untrusted` seed has empty `grant-allowlist`/`suggested-defaults`; `trusted` seed includes `secondary-confirmation` in `verification/required` and a broader `grant-allowlist` (custody, delegation). Reserved classes cannot be archived through the daemon API, but their metadata can be edited by the operator. |
| S032-14 | SQLite projection encrypted-at-rest | done | Projection JSON cells are sealed through the daemon sealer AEAD backend using `local-relationship-projection:v1`; lookup columns use keyed HMAC indexes derived through the same sealer boundary. No plaintext cache mode exists. |
| S032-15 | Read-model level enforcement | done | Pure read-model filters exist. Middleware predicate evaluation returns redacted decision data rather than host-internal candidates; direct middleware membership listing remains unavailable. Operator queue and projection privacy tests cover the hard-MVP read surfaces. Broader audit-log privacy sweeps remain post-MVP hardening. |
| S032-16 | Host policy evaluator for predicates | done | Pure evaluator is callable through daemon control API and the redacted `local-relationship.predicate.evaluate` host capability. Decisions are appended to the canonical local-relationship log. Host capability responses omit internal candidates and redact evidence refs. Richer dispatch-path policy composition remains a post-MVP extension. |
| S032-17 | Middleware package manifest `trust_requirements` declaration mechanism | done | Parser and readiness gate are implemented for signed middleware packages: a package with unapproved trust requirements is blocked until the referenced predicate is approved, and a rejected predicate blocks with `predicate-rejected`. Predicate approval/rejection is stored as a vaulted local audit record and exposed through the package trust queue with latest/history context. |
| S032-18 | Node-operator-binding evidence integration | done | Pure evaluator requires a node-operator-binding evidence ref and rejects mismatches. Daemon predicate evaluation verifies available binding evidence against the local node-operator-binding store before invoking core and fails closed by clearing unverified hints. The identity control surface now imports verified `remote-disclosed` node-operator-binding evidence with provenance, rejects inactive or tampered bindings, and refuses to overwrite local-issued binding records. Predicate evidence verification rejects imported bindings revoked by the current revocation view, and Seed Directory revocation sync durably marks matching remote-disclosed binding records as revoked with revocation id and timestamp. |
| S032-19 | `owner/ref` multi-operator query scoping | done | Pure membership keys and group resolution are owner-scoped; daemon injects the primary operator owner into supervised messaging; tests verify that memberships for owner A do not satisfy owner B; Story-010 tooling now has repeatable `--multi-operator-scope` coverage. Richer multi-operator UI surfaces remain post-MVP polish. |
| S032-20 | Phase 3 (writes fully migrated) | obsolete | Collapsed before first release: messaging writes canonical Local Relationship facts only. |
| S032-21 | Phase 4 (legacy deprecation + retention) | obsolete | Collapsed before first release: legacy `contacts_membership` / `contacts.membership-changed.v1` support was removed rather than retained. |
| S032-22 | Public protocol capability for federated consumers | deferred | Not in this iteration; local-authenticated host API only. A federated relationship capability needs a separate threat model, disclosure policy, remote audit semantics, and revocation/freshness contract before implementation. |
| S032-23 | Registry-driven pairwise nym context kinds | done | `context/kind` is now registry-driven and seeded with `messaging`, `ad-direct`, `agora-topic`, and `inquirium-session`. The schema contract exposes the registered enum, `local-relationship-core` validates pairwise nym facts/projections against the seed registry, and unknown context kinds fail closed in tests. |
| S032-24 | Relationship retention profile inheritance | done | `relationship-class.v1` now treats absent `retention/profile-ref` as inheritance of the explicit `local-relationship/default` profile and validates any present ref as a narrow host-owned profile pointer. `local-relationship-core` rejects inline `retention/*` lifecycle policy fields, daemon class writes and vault replay fail closed for unknown profile refs, reserved class overrides are disabled by default, store status reports `all-profiles-resolved` only when every ref is known, Node UI displays inherited/explicit retention refs, and tests cover inheritance, replay refusal, unknown-profile refusal, reserved override refusal, and known custom profile admission. |
| S032-25 | Richer multi-operator UX layer | deferred | Post-MVP operator layer for filters, comparison views, owner-scope explanations, and safer bulk review. Current UI remains sufficient for hard-MVP class, membership, predicate, package trust queue, and decision audit workflows. |
| S032-26 | Relationship cardinality performance profile | deferred | Post-MVP profiling under realistic relationship cardinalities, including projection rebuild time, HMAC index lookup behavior, pairwise nym history growth, and group expansion cost. Current hard-MVP tests prove correctness and fail-closed behavior, not production-scale envelopes. |

## Notes

- Local Relationship Layer is the first Pseudonym Vault-backed
  application of relationship state. Messaging, AD, and Contact Catalog
  cease to own partial models.
- The three-tier predicate/candidate/decision split matches the
  `label != authority` invariant: candidate means "may be basis"; decision
  means "host bound a specific bounded effect"; real authority still flows
  through capability/passport/admission.
- Default class seeds are operator-editable defaults, not magic
  constants. They are written via the same `relationship-class-changed.v1`
  event as any operator-driven change; audit is uniform.
- The middleware boundary (no direct read of sealed state) is the
  single biggest implementation invariant. Any future capability that
  would let middleware see membership directly must be rejected at design
  review.

## Contact display read and independent choices (P076-032, 2026-10-18)

The membership list defaults to the raw latest projection. Its explicit
`view=contact-display` variant uses the same owner/class filters, deterministic
order and limits. Unknown view names are refused.

Decision Q-01 adopted on 2026-10-18: only the latest independent local `blocked`
fact overrides the latest projection. Otherwise display follows the canonical
fact order: parsed `event/at`, then `tx/id`, then `fact/id`. An older independent
`revoked` therefore yields to a newer explicitly accepted passport projection;
a later independent removal remains effective for display. A superseded local
block does not remain latched.

A revoked passport-derived row stays visible as **consent withdrawn**, with access
to conversation history. A local `revoked` removal and a current independent
`blocked` remain hidden from the ordinary rail. Acceptance never silently writes
an independent address-book choice. A visible history row grants no authority:
all per-message checks and the separate independent-consent reduction remain
unchanged. The user contact rail requests this display view explicitly.
