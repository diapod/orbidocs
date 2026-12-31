# Proposal 115: Scoped Subjects and Identity Presentation

Status: **Proposed (Draft)**. Date: **2026-12-31**.
Release scope: **post-Alpha, opt-in by operation**.
[Implementation tracker](#tracker) · [Decision record](#decision)

Based on:

- [Core Values](../../normative/30-core-values/en/CORE-VALUES.en.md) on dignity
  and privacy, and the [draft Constitution](../../normative/40-constitution/en/CONSTITUTION.en.md),
  Articles III and X.A. Separate the strength of evidence from the person.
  Preserve minimal disclosure and require evidence for continuity.
- [Challenge 002](../10-challenges/002-sybil.md) and
  [Challenge 097](../10-challenges/097-fresh-identity-messaging-onboarding.md).
  Count the right unit while allowing a fresh identity where the operation permits one.
- [P032 shared verification operations](032-key-delegation-passports.md#shared-verification-operations),
  [P081 scoped claims](081-horizontal-protocol-primitives.md) and
  [P112 personas](112-nymosium.md#personas).

## Executive Summary

Let a service describe what it needs to know about a subject for one
operation. A local adapter checks an admitted presentation against that
contract. The service receives just the facts needed for its decision.
For example, a tally needs the represented voting units, their weights
and the revision rule. It can count without knowing whether a participant
key or an admitted nym demonstrated control.

**The family decides which presentations can fill each role.** A service
that requires named attribution keeps it. A service that needs only a
room-bound fact can omit the underlying identifier from its business
logic. Neither service needs to discover the person behind a nym.

This draft adds no accepted credential, public lookup, signing operation,
wire format or authority. Existing family contracts and release gates,
including P104-013 and P104-011, remain unchanged.

## Context and Problem Statement

Consider one person who writes under two nyms and represents three
members in a vote. Counting keys can give the author extra influence
and the proxy too little. Resolving both nyms to a common participant
would also expose a link that neither writing context requested. Even
a correct identification of the person would leave the voting question
unanswered.

Two different forms of reuse already have concrete starting points.

- **One presentation mechanism, several operations.** P081-014 and
  [S043](../60-solutions/043-horizontal-protocol-primitives/043-horizontal-protocol-primitives.md)
  describe scoped claims in Room and Agora. Both have nym-specific
  checks. Sharing a verifier leaves their admission decisions separate.
- **Several roles, one operation.** In Node, `PolicyRecipient` in
  `identity/src/recording_recipient_policy.rs` retains a role and signer.
  `VerifiedRecipientPolicy::recipients_at` applies one validity rule to
  grants for participants and nyms. Each grant still names its own
  recipient. Access to one entry says nothing about another.

The missing contract lies between checking evidence and using its result.
Every new presentation should be reviewed once for each *meaning* it
claims to supply. Adding another spelling or proof suite should leave
a consumer's calculation unchanged when the verified facts are identical.

## Proposed Model / Decision

### 1. Five questions for each operation {#terms}

| Term | Question | Example in a roster-based vote with public ballots |
|---|---|---|
| Subject | Whose position or resource is affected in this scope? | A represented member in the frozen roster |
| Principal | Who acts, and in which capacity? | A proxy acting for several members, authenticated by the permitted signer set |
| Presentation | What exact evidence demonstrates the claimed facts? | An admitted ballot signature and applicable authorization evidence |
| Authority | Which rule or act permits this effect, at which boundary? | The voting specification, signed roster, closed delegation set and direct override |
| Accounting unit | What can be counted, charged, replaced or spent once? | One voting unit within this decision |

The principal can be the subject. A key proves only the claim covered
by its profile. A subject may have several units, and a principal may
represent several subjects. Some operations need only a predicate and
no reusable subject reference. The domain owns the equality relation for
each unit, including its scope and lifetime.

### 2. Boundaries and owners {#layers}

| Layer | Input and responsibility | Output and owner |
|---|---|---|
| Identifier and role | Parse the exact grammar and version. Retain the namespace and key use. | Typed references. P015, P059 and the relevant identifier owner |
| Proof mechanics | Check exact preimages, domains, descriptors and signatures under the admitted suite. | Verified proof facts. Canonical encoding, crypto and family verifier owners |
| Presentation profile | Bind proof to the expected operation, subject role, audience, freshness and trusted sources. Enforce disclosure and work budgets. | Family-specific evidence under P032, P081 or the applicable profile |
| Subject resolution | Project the verified evidence into the requested role in the receiver's scope. Refuse ambiguous or incomplete bindings. | A typed, operation-specific view. Shared laws here, projection owned by each family |
| Admission | Combine that view with current grants, restrictions, membership, accounting and local policy. | A decision for one effect. The receiving service owns it |
| Effect | Check the decision basis at the point of use, serialize competing effects and retain the result. | A domain fact, refusal or unresolved outcome. The writer owns it |

These layers describe responsibilities. They do not require a single
process to see all the inputs. Share the resolution rules across adapters.
Run each projection where its inputs may lawfully meet. Under the
[P112 role matrix](112-nymosium.md#knowledge-matrix), eligibility,
issuance, private counting and publication have different views. A
common adapter must never assemble their union, even for diagnostics.
Where a private check is needed, pass only the permitted request-bound
result. If the required combination is forbidden, leave the profile closed.

The host selects local credentials under
[P007](007-pod-identity-and-tenancy-model.md#local-ownership-and-role-selection),
gathers explicitly authorized evidence and supplies time and retained
state. Require the holder's choice or an applicable prior authorization
before disclosure. An operator's access to the host cannot supply it.
The signer keeps custody and purpose restrictions. The verifier cannot
silently fetch a proof, try a more revealing identity or switch profiles
after refusal. A network intermediary cannot choose the receiver's trust
or a user's local role.

### 3. Contract at the service boundary {#contract}

Each family declares a **closed set of profiles per operation and version**. Its
declaration answers all of the following before a first request.

1. Which subject and principal roles are required? Which presentations,
   suites and sources can establish each fact? Which combinations are forbidden?
2. Which scope comes from the receiver? Include the applicable federation,
   target, audience, direction, relationship, action and decision epoch.
   For an initially unknown author, bind the demonstrated signer to the
   action under the receiver's rules. Never trust a self-asserted equivalence.
3. Which facts, if any, can be compared, across what scope and for how long?
   Specify the unit owner and the evidence required for continuity.
4. Which facts may reach the service, public artifact, UI, logs and retained
   evidence? Which must remain with the verifier? State any mandatory public
   attribution and the privacy cost of presenting the evidence together.
5. Which time basis, status sources, version floors, replay rules, effect
   guards and limits on bytes, items, depth, checks and concurrent work apply?
   Missing required bounds keep the profile closed.

Conceptually, `resolve(expected, verified, basis)` is a pure, bounded
operation over immutable inputs. `expected` comes from the receiver,
`verified` from the admitted profile, and `basis` names the relevant
versions and time observation. Preserve separate results for signature,
delegation, trust, historical admission and current status. Missing
evidence stays explicit. A valid signature fills only its own slot.
Resolution has three alternatives.

| Result | Meaning | Permitted next step |
|---|---|---|
| `Resolved(view, dependencies)` | All required facts bind to one interpretation | Evaluate the family's admission rule |
| `Refused(reason)` | Evidence violates a rule, conflicts or uses an unsupported profile | Stop this attempt |
| `Unavailable(missing)` | A required source is missing, stale or incomplete, or time is uncertain at a boundary | Withhold the effect and use only a bounded family-approved refresh path |

These are local meanings. Each adapter preserves its existing external
refusals and retry rules. A conflict stays visible to the responsible
owner. Do not disclose a matching contact, alternative identity or hidden
status to a peer through fallback or diagnostics.

Keep dependencies with the admission boundary. Pass the smallest view
to the computation. A room can receive a room-bound membership candidate.
An Electum reducer can receive represented units with ballot and revision
facts. A public authorship record must still carry the required attribution.
Use separate types with controlled constructors. A decoded map, a cached
view, or public fields copied out of a verifier cannot authorize an effect.
No common serialized subject object crosses service boundaries.

For example, this synthetic **local projection** lets Electum check a
direct voter's eligibility. D, S and U are fixture references. The
instance retains the [exact ballot](103-electum-decision-and-voting-substrate.md#ballots)
and provenance under Electum's retention policy.

```json
{
  "decision/id": "D",
  "decision/spec-digest": "S",
  "roster/unit": "U",
  "ballot/capacity": "direct",
  "ballot/revision": 2
}
```

The adapter checks the signature over the full ballot, including its
body, against U's signer policy. Keep the projection bound to that
verified input for its entire use. A different ballot can have the same
five fields. Exchanging their evidence must fail before admission.

Both admitted presentations in pilot C should produce this same view
for the same direct action. Only the eligibility calculation can use
this view alone with the frozen roster and relevant history. Receipts,
revision conflicts, closure and recount require their own exact inputs.
For a proxy, Electum derives the represented units from its delegation
closure and direct ballots. The signer cannot supply a list of units.

To support a new identity form, add an explicitly admitted profile
and a projection to the existing view. Keep the core calculation free
of branches on DID syntax or proof suite. If two presentations yield
the same view but demand different decisions under the same policy and
state, a required fact was lost. Refine the view or separate the profiles
before enabling the new form.

### 4. Equality, presentation changes and disclosure {#equality}

Two views are interchangeable only for a named operation and only when
the family establishes the same relevant facts, units, restrictions and
decision basis. Compare those projections in tests. Exact signed bytes
and evidence provenance can differ and remain independently verifiable.
A representation admitted for reading need not be admitted for writing.

- An explicit roster mapping can assign two permitted signers to one
  unit. Equal key bytes across roles, joint recovery, a shared device or
  matching labels cannot establish that mapping.
- Where equality is required, use the narrowest owner-defined reference.
  Bind it to the comparison scope. A stable hash of a global identifier
  still links uses. Keep independent private scopes incomparable.
- Where equality cannot be established, follow the family rule. Refuse
  an operation requiring unique membership. An authorship service may
  still handle two distinct authors if its contract allows that.
- A less revealing proof may replace a detailed one only if it proves
  every required predicate at the required assurance. Ask before any
  wider disclosure. Show who can link the evidence, including through
  public artifacts, network endpoints and repeated presentation.

Apply [P081's two linkage checks](081-horizontal-protocol-primitives.md#persona-proofs).
Check visible authorship and proof disclosures independently, then check
their combination against both holder consent and audience policy. Reject
excess linkage even if each part passes alone. Version a profile that
cannot express both choices. Preserve existing `linkability/max` semantics.
An intentionally shared public persona can link its authorized public
acts. Its grants, status slots and private counting data remain separate.

The projection limits data passed downstream. It cannot hide information
already visible to the verifier, undo public attribution or guarantee
unlinkability against colluding observers. Private aggregation in
[P114](114-private-reputation-and-benefits-across-nyms.md) and sanction
authority in [P113](113-federation-accountability-policies-and-delegated-sanction-authority.md)
retain their own explicit proofs and limits. Neither supplies a general
identity crosswalk.

### 5. Existing abstractions and the reuse decision {#reuse}

The following are source and contract references for design review.
No runtime adoption of P115 is claimed. Node paths are relative to its
repository root.

| Existing owner | Reuse | Keep with the owner |
|---|---|---|
| [P015](015-nym-certificates-and-renewal-baseline.md), [P059](059-participant-and-nym-key-role-derivation.md), [P104](104-post-quantum-cryptographic-migration.md#persona-review) | Role grammar, certificates, proof suites, purpose checks and verified succession where available | Custody, separation of key uses, profile versions and status. A routing identity cannot stand in for an author |
| [P024](024-capability-passports-and-network-ledger-delegation.md), P032, [P076](076-federation-identity-and-network-selector.md) | Exact evidence, independent expectations, delegation and per-use status checks | Grant scope, active trust, official status and revocation. A valid signer alone grants none of these |
| P081, S043 | `ScopedClaimSuiteVerifier`, `VerifiedScopedClaims` in `horizontal-protocol-core`, `ScopedClaimRuntime` in `scoped-claim-runtime` | Claim semantics, audience, freshness and nonce admission. Preserve P081-022 and P081-023 prerequisites |
| [Room](070-room-primitive.md) and [Agora](035-agora-topic-addressed-record-relay.md#p081-scoped-claim-ingest-path) | Compare `join_room_with_scoped_claim` in `room-service/src/lib.rs` and `verify_agora_scoped_claim` in `agora-service/src/main.rs` | Room membership and transport policy, Agora record binding, replay and publication |
| [Whisper](013-whisper-social-signal-exchange.md) | Compare `AuthorshipScope` and `whisper-authorship/src/verification.rs` with Agora's canonical claim context | Actual author, request and certificate, time of authorship, case disclosure and continuity |
| [Contact Catalog](058-contact-catalog.md), [Messaging](060-messaging-middleware.md#persona-introduction), [local relationships](065-local-relationship-layer.md) | Pairwise assignment and checks before each new effect. Compare the existing Messaging preparation guard | Relationship, direction, consent, current contact keys and local blocks. A persona introduction cannot create a route or permission |
| [Electum](103-electum-decision-and-voting-substrate.md#persona-voting) | A profile may project an admitted signer into roster facts | Electorate, delegation, revisions, counting, receipts, challenges, secrecy and finality |

Start at Node's `docs/development/reuse-index.v1.json` and trace the
production calls. Check `authorship-operation-scope`,
`messaging-preparation-authority`, `nym-succession-binding-verification`,
`signature-domain-wrap`, `custody-observed-time` and
`sqlite-writer-admission` where their respective laws apply.

Compare at least two real consumers before extracting code. Record the
inputs, ordering, error and retry semantics, resources and owner of each
candidate. If only a law matches, share fixtures and keep the adapters
separate. If the same pure operation survives both reviews, put it at
the lowest existing layer that understands its inputs. Keep storage,
signing, fetching and policy out of that operation. No new crate, service
or registry is assumed. Record the reuse decision and evidence in Node
when implementation begins.

### 6. Time, effects and recovery {#effects}

Treat evidence verification, replay admission, local decision and domain
commit as separate events. In particular, P081 can durably consume a nonce
before the service declines the operation. Preserve that order. Replaying
a pure projection must never reserve or release a nonce.

| Event | Authoritative state and effect |
|---|---|
| Resolve | Project from the supplied bounded snapshot without I/O or mutation. Return the dependencies needed to detect change |
| Admit | Apply the operation's clock, restrictions, unit rule and current policy. An old positive cache cannot overrule newer evidence |
| Commit | Recheck relevant versions and validity under the writer's existing serialization rule. On change, recompute or withhold. Guard the effect and its idempotency record together where transactional |
| External effect | Use the family's prepared request and reconciliation procedure. Lost response means unknown. Never change identity or repeat a non-idempotent effect to discover its outcome |
| Restart or restore | Reopen retained status, replay history and unit state under their owners' rules. If required continuity cannot be established, withhold new authority until explicit recovery |

Distinguish three checks in the state owner. A nonce protects one
presentation. An operation reference reconciles a particular attempted
effect. A [domain reservation](112-nymosium/nym-personas-and-operation-proofs.md#counting)
protects the accounting unit across fresh requests. A rate limit
substitutes for none of these. Keep the same accounting scope across
eligible devices, credentials and policy revisions for one allowance.
For each total, use one logical owner or bounded disjoint rights.
Defer mixed counting when the owner cannot establish uniqueness across
profiles. An ordinary service never receives the private comparison tag.

Where [several private decisions](112-nymosium/persona-proof-feasibility.md#commit)
guard one effect, specify how each owner verifies the same use without
a shared visible identifier or transaction log. Reserve before disclosure,
withhold release if a required check changes, and free reservations only
on proven non-commit. A projection can stay equal while the final signed
ID changes. Reconcile against the owner's exact operation contract.

Declare which time rule governs **each dependency**.

- **Frozen.** [P103](103-electum-decision-and-voting-substrate.md#delegation)
  evaluates standing delegation at `delegation-closes-at`. Later expiry
  during the vote cannot remove that delegation. A direct ballot can
  still override it under the frozen rules.
- **Historical.** A certificate valid at authorship can explain a
  retained record. Replaying a receipt for the exact accepted request
  makes no new publication and renews no permission.
- **Current.** [P112](112-nymosium.md#admission) checks covered actions
  before sending, at publication and before new influence, including
  delayed ingest and aggregation. Preserve the highest accepted status
  revision and digest across restart and restore. Reject rollback and
  conflicting revisions. Defer on stale or incomplete coverage without
  a negative reputation finding. A known effective revocation blocks
  further use even during an otherwise valid lease.

State the maximum delay and uncertainty for each source. A new grant
has its own basis. Neither a stale snapshot nor a key rotation may
reinstate a withdrawn grant. A disconnected reader cannot infer an
unseen withdrawal. Test immediately before and at the lease boundary.

### 7. Worked examples and pilots {#pilots}

**A. One verifier, two admission boundaries.** Supply distinct valid
presentations for the same synthetic nym. Start each negative control
with a fresh nonce unless testing replay. Otherwise a spent nonce can
hide a missing scope check.

- Room uses `verify_json`. Bind `room-membership-admission`, the room
  ID, joining nym and current-certificate claim. Deny in local policy
  after verification. Repeating the spent presentation within its
  replay window after restart must fail even though no join occurred.
- Enable Agora's optional scoped-claim path with its required trust and
  status inputs. Check the outer signature and `agora-ingest` candidate
  context before nonce admission. A malformed envelope or changed
  candidate must leave the nonce available to the original. After a
  downstream failure, `verify_json_for_record` can reverify the same
  record ID against its reservation. Require fresh policy checks and at
  most one publication. Refuse a different record under that reservation.

Cross the inputs. Assert the exact refusal stage, nonce state and zero
unauthorized effects. Preserve permitted omission of the optional pair.
Reject a half-pair or malformed evidence. Where P112-006 applies, its
mandatory eligibility check also covers direct participant publications
and survives omission of the optional pair.

**B. Two roles, one calculation.** Use the
[S008 forward roster](../60-solutions/008-agora/008-agora.md#forward-recording-recipient-policy)
with an authorized owner and two distinct additional grantees, one per
role. For equal half-open grant windows inside the policy window,
include both at the start and inside, exclude both at the end. Preserve
the signed order. Swap one role while retaining the signer and require
no matching grant. An active grantee missing a usable binding yields an
explicit partial outcome. No additional wrap follows from a key alone.

Remove one grant in the next linked policy generation. At its effective
time only the retained grantee remains eligible alongside the owner.
Test rollback after expiry and restart. Existing wraps and provider
LIST/GET rights remain separate. This proves role-independent calculation
for two distinct recipients.

**C. Two presentations, one unit.** Use an offline, synthetic fixture
based on `org-member-vote.v1` with `open-live` visibility, explicit
delegation and revoting. The independent
[electorate authority](103-electum-decision-and-voting-substrate.md#electorate)
supplies a signed, decision-bound snapshot. Electum cannot add members.
Use 100 eligible members with uniform weight, a proxy passport permitting
two delegations, a profile limit of two and a share cap of 1/20.
Fix a test signer policy that permits both presentations for unit U.
Run two otherwise identical histories. In the first, U uses a participant
presentation. In the second, U uses its authorized nym. Both bind the
decision, specification digest, unit, revision and ballot body.
The projected count and weight must match. Evidence and published
attribution follow the respective profiles.

Exercise both presentations in one history.

1. Eligible U and V delegate to a separately eligible, attributable
   proxy. Admit the proxy passport and both grants before delegation
   closure. Let one grant expire during the vote. When the proxy votes,
   count its own weight and one base weight each for U and V, three in total.
2. U uses its authorized nym to override the proxy where the frozen
   profile permits direct override. Count one for U and two for the
   proxy including V.
3. Use U's participant key at the next permitted revision. Retain all
   admitted revisions in the closure and count only the highest for U.
   Replay that ballot. No path adds another unit for U. Swap evidence
   between different ballot bodies with the same projection and refuse.
4. Remove the nym authorization in a separate fixture. Refuse the nym
   even with a valid signature. Preserve the participant path.
5. Supply conflicting roster bindings for a direct ballot that requires
   one unambiguous unit. Withhold the projection in both input orders.
6. Attempt delegation in council and panel profiles. Refuse both.
   Attempt to disclose a standing public key in a mode that prohibits
   it. Refuse before submission. Never switch to an open ballot.

The fixture tests the proposed boundary only. Real persona use waits for
P103-021 and [P112-022 / NP11](112-nymosium/nym-personas-and-operation-proofs.md#electum).
P103-012 separately owns anonymous eligibility. Sealing until close does
not promise anonymity after opening. Existing procedural roles keep
their required attribution.

**D. Optional disclosure.** In two separate contacts, introduce a persona
to just one under the proposed
[P112-023](112-nymosium/nym-personas-and-operation-proofs.md#messaging)
and P060-040 rules. Check that the recipient sees the intended link,
that the other relationship acquires no such fact, and that retiring the
introduction leaves the contact's independent permissions unchanged.
Test a blocked contact, a rotated key, mismatched presentation and
ordinary delivery without an introduction. Require the separate opt-in,
fresh recipient-bound challenge and review of inline delegation. Keep
pairwise key and route checks. This is a future family test.

### 8. Lean model and executable correspondence {#model}

Before implementing new temporal or competing transitions, specify the
state and legal traces in Lean. Keep parsing, signature verification,
storage durability and privacy assumptions explicit. Pure field mappings
and finite profile tables get exhaustive tests at their owning boundary.
Reuse the approach in Node's `messaging-core/lean/README.md`. Compare
the [P112 transition plan](112-nymosium/nym-personas-and-operation-proofs.md#lean)
and existing owner models before adding a module. Reuse an existing
law only when the assumptions and effect boundaries agree.

Model two scopes, alternative presentations, a principal representing
multiple units, a versioned authority basis, known restrictions, pending
work and committed results. Model frozen and current inputs separately.
Distinguish a spent nonce from a record-bound reservation and from a
committed use. Include time advancement, key change, withdrawal,
duplicate delivery, competing writers, crash and restoration of older state.
Allow the environment to lose a reply. A proof that assumes a reliable
response would miss the outcome that needs reconciliation.

The names below are proposed transition names for matching Rust tests.
They do not describe an existing P115 API.

| Law | Assumptions and property | Proposed transition and owner |
|---|---|---|
| I1. Presentation substitution | Define permitted alternatives independently from the projection using the owner's fixture. For the same action, scope, authoritative facts and policy, both alternatives must produce the expected eligibility and units. An unlisted signer cannot gain a grant by matching the view | `project_subject` in the profile adapter, `admit` in each consumer |
| I2. Unit conservation | The roster or resource owner supplies unit identity. Rotation, proxy override and replay cannot give a unit extra weight or spend it twice | `apply_revision` in Electum, `commit_use` in the effect owner |
| I3. Scope isolation | Trusted context is independently supplied. A proof for another audience, action, body, direction or epoch cannot discharge a required binding even with equal projected fields | `bind_scope` in the family verifier |
| I4. Withdrawal and recovery | Given serialized effects and detectable state loss, effective known withdrawal blocks new uses of a current grant across replay and restore. Later expiry alone cannot alter an already frozen delegation set | `recheck_basis` and `recover_use` in the state owner |
| I5. Evidence sufficiency | With fixed required predicates and assurance, omitting a required fact without equivalent proof always withholds admission. Evidence exceeding the combined disclosure limit also fails | `require_facts` in the adapter and local admission rule |
| I6. Lost result | Given a retained operation record or durable unresolved hold, return a stored result only under the family's exact retry rule. Missing proof of outcome keeps the hold. A fresh presentation alone cannot bypass it | `reconcile_use` in the effect owner |

Require reachable successes, including the proxy retaining V and a new
legitimate grant after withdrawal. Exhibit counterexamples to counting
signers, reusing an old positive view after restore and treating missing
evidence as permission. Drive Lean and the corresponding Rust consumers
from the same versioned traces. Compare results, retained units, refusal
stage and effect counts. Include each model and trace reader in the
owning check and audit. Record hypotheses that the runtime must discharge.

The model cannot establish cryptographic soundness, actual storage
atomicity, independence of operators or observational unlinkability.
Test those boundaries separately where claimed. Inspect serialized
responses, logs, metrics, caches, audit exports and backups for linkage.
For hidden-use profiles compare [permitted observations](112-nymosium/persona-privacy-hidden-use.md#inference)
including timing, non-publication and cleanup. Use synthetic data for
combined analysis. Never create a cross-role production trace.

## Trade-offs

### ADR 115-01. Where presentation differences stop {#decision}

Status: **Proposed**. Date: **2026-12-31**.

**Context.** Services share evidence mechanics and differ in what they
count, disclose and permit. A new proof suite should have a bounded
impact on the decision logic.

| Option considered | Benefit | Cost |
|---|---|---|
| Resolve every identity to one participant ID | Simple equality and joins | Creates cross-context links, assumes a mapping exists and miscounts delegated units |
| Teach every service every presentation | Local control and direct access to evidence | Repeats parsing, trust checks and migration decisions throughout the services |
| Project verified facts for a named operation | Keeps sensitive details at the boundary and domain policy with the service | Requires explicit profiles, equivalence tests and versioned dependencies |

**Proposed decision.** Use the third option. Keep the existing direct
path for families where the presentation itself is the required public
fact and projection would add no value.

**Consequences.** Initially this adds conformance work and may yield
only shared tests. Longer term, a new credential can reuse existing
decisions when its projection passes the same tests. A change to the
meaning of a unit, authority or public attribution still requires a
dated revision from its owner.

## Failure Modes and Mitigations

| Failure | Required observation and mitigation |
|---|---|
| A relay supplies its own expected issuer or trust anchor | Refuse before projection. Test with otherwise valid evidence |
| A nym grant is offered as participant authority or a routing key as author | Refuse the wrong role even if key material or labels match |
| Two conflicting bindings fit the same request | Withhold the effect. Never pick the first match or merge their grants |
| A local cache survives revocation or a policy change | Recheck the relevant basis at use. Test both orders around commit |
| A consumed challenge is followed by local denial | Preserve replay semantics and record zero business effects |
| A limit or unavailable status masks the intended refusal | Assert the local cause, work bound and effect count. Keep remote output within the profile's disclosure budget |
| A retry publishes a more identifying presentation | Require an explicit new disclosure decision. Preserve the unresolved first result |
| Two services correlate subjects through telemetry | Exclude raw credentials and cross-scope identifiers from routine telemetry. Test combined exports and document residual correlation |

## Open Questions

1. Which two adapters share enough semantics to justify code extraction?
   P115-002 can conclude that conformance cases suffice.
2. Which real operation will first admit two presentations for the same
   unit? Electum is the proposed test case. Its owners decide whether
   any live mode should follow.
3. Which retained facts are necessary for each appeal or historical
   verification, and when can the binding material be deleted? Each
   family must settle retention and UI disclosure before its pilot.
4. Which operations require a fresh authoritative answer on every
   use? Each owner must specify tolerated staleness and recovery before
   opening an effect path.

## Next Actions

Freeze the operation matrix for pilots A–C against pinned Node and
Orbidocs revisions. Run C on synthetic inputs before proposing a change
to any live signer policy. Use D to review the boundary with private
contact state. Return a proposed contract change to its owner before
altering any existing profile.

## Implementation Tracker {#tracker}

`todo` means planned work for this draft. `deferred` requires a separate
decision or prerequisite. Acceptance of this document alone completes
none of the implementation rows.

| ID | Work and owner | Status | Depends on | Exit evidence |
|---|---|---|---|---|
| P115-001 | Operation matrix, P032 and family owners | todo | Existing contracts | Pin revisions. Fill [the contract](#contract) for A–C, including forbidden presentations, comparison scopes, freshness, limits, retention and current behavior |
| P115-002 | Convergence review, Node and S043 owners | todo | P115-001 | Trace both real call paths per extraction. Record shared code or shared laws, rejected alternatives, placement and dependency direction in the reuse review |
| P115-003 | State model, Lean and effect owners | todo | P115-001, P115-002 | Discharge [I1–I6](#model) under named assumptions. Include positive traces, counterexamples, model audit and mappings to Rust transitions before new stateful code |
| P115-004 | Pilot A, Room and Agora owners | todo | P115-003 | Exercise both production adapters per [pilot A](#pilots). Distinguish one-shot denial, pre-reservation refusal and record-bound retry after restart. Report baseline and pending P112 coverage separately |
| P115-005 | Pilot B, identity and recording owners | todo | P115-003 | Compare exact role grants, time edges, partial outcomes, successor roster and rollback through the writer. Preserve historical wraps |
| P115-006 | Pilot C, Electum and P112 owners | todo | P115-003 | Compare synthetic Lean and Rust histories for frozen delegation, direct override, revote, conflicting bindings, swapped bodies and prohibited modes. No live ballot admission |
| P115-007 | Recovery and disclosure review, host and family owners | todo | P115-004, P115-005, P115-006 | Inject lost replies, restarts, stale restore and concurrent withdrawals. Check role separation, combined disclosures, absence of hidden fetches and all local refusal causes |
| P115-008 | Independent qualification, pilot owners | todo | P115-007 | After a complete diagnostic pass, run a fresh pinned series for A–C. Retain the matrix, versions, redacted results and remaining assumptions. Report each pilot and its evidence level separately |
| P115-009 | Real persona profiles, Electum and Messaging owners | deferred | P115-008, separate family approvals | Track C and D independently. For C require P103-021 and P112-022 by mode. For D require P060-040 and P112-023, including NP12. Apply P081 and P104 reviews where relevant. These are prerequisites for P115 claims only |
| P115-010 | Promotion review, architecture and solution owners | deferred | P115-008, demonstrated adoption | Promote only behavior with two qualified real consumers and clear ownership. Update the implementation ledger, relevant solutions and capability coverage with explicit limits. Otherwise retain just the law fixtures |
