# Proposal 115: Scoped Subjects and Identity Presentation

Status: **Proposed (Draft)**. Date: **2026-12-31**.
Revision 4, **2026-12-31**. [Access, evidence and receiver limits](#revision-4).
Release scope: **post-Alpha, opt-in by operation**.
[Implementation tracker](#tracker) · [Decision record](#decision)

Based on:

- [Core Values](../../normative/30-core-values/en/CORE-VALUES.en.md) on dignity
  and privacy, and the [draft Constitution](../../normative/40-constitution/en/CONSTITUTION.en.md),
  Articles III and X.A. Separate the strength of evidence from the person.
  Preserve minimal disclosure and require evidence for continuity.
- [Challenge 002](../10-challenges/002-sybil.md) and
  [Challenge 097](../10-challenges/097-fresh-identity-messaging-onboarding.md).
  Count the right unit while allowing a fresh identity where the
  operation permits one.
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
logic. Neither calculation requires a general lookup of the person
behind a nym. A published roster can still disclose a specific link.

**Substitution requires two checks.** Equivalent presentations must
give the same domain decision. Each disclosure, including what can be
learned by combining visible records, must also be permitted. Equal
results never authorize publishing the link between presentations.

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
  checks. Agora invokes the verifier on ingest. In the reviewed Node
  revision, only tests call the Room adapter. Sharing verifier code
  leaves admission separate and live Room integration unproven.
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
| Accounting unit | What can be counted, charged, replaced or spent once? | A member or a block, as fixed by the electorate authority |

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
Run each projection where its inputs may lawfully meet. Preserve the
[P112 Alpha matrix](112-nymosium.md#knowledge-matrix) for the original
operations. The [successor matrix](112-nymosium/persona-privacy-baseline.md#views)
adds separate private counting views for pseudonymous publication.
Ballot, recipient and benefit views require independent admission. A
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

Each family declares a **closed set of profiles per operation and
version**. Answer these questions before the first request.

1. Which subject and principal roles are required? Which presentations,
   suites and sources can establish each fact? Which combinations
   are forbidden?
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

Record provenance per field in the operation matrix. The following
example covers the [Agora claim pair](035-agora-topic-addressed-record-relay.md#p081-scoped-claim-ingest-path).

| Source | Examples | What the receiver can rely on |
|---|---|---|
| Independent receiver context | Expected `agora-ingest` audience, candidate digest computed by the receiver, trusted issuers, clock and local policy | Constraints against which to check the record |
| Author-supplied request and presentation | Nonce, issued and expiry times, `linkability/max`, claimed audience and context | Signed declarations. The nonce does not prove a fresh receiver challenge. Receiver limits must prevail. Verify lifetime enforcement separately under [P081-026](081-horizontal-protocol-primitives.md#claim-window) |
| Verification under that context | Signature and candidate match, nonce match, validity at the observed time, disclosed linkage within the request ceiling | Only the checked facts. Record separately whether local limits and current status were checked and whether the nonce was reserved |

Conceptually, `resolve(expected, verified, basis)` is a pure, bounded
operation over immutable inputs. `expected` contains independent
receiver constraints. `verified` retains the origin of each checked
claim. `basis` names the relevant versions and time observation.
Preserve separate results for signature,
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
and provenance under Electum's retention policy. `roster/unit` here
means the snapshot's `member/ref` for an individual vote. For a block
vote use the authority's `block/ref` as the counting unit while retaining
the member and signer evidence for verification. Keep the two namespaces
distinct. Never infer common control from keys.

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

In C2, two authorized signers can yield this view for the same direct
action in alternative traces. The separate rosters in C1 have distinct
specification digests. Only the eligibility calculation can use
this view alone with the frozen roster and relevant history. Receipts,
revision conflicts, closure and recount require their own exact inputs.
For a proxy, Electum derives the represented units from its delegation
closure and direct ballots. The signer cannot supply a list of units.

To support a new identity form, add an explicitly admitted profile
and a projection to the existing view. Keep the core calculation free
of branches on DID syntax or proof suite. First establish every required
dependency separately for each presentation. A withdrawn grant fails
that check. If two eligible presentations yield the same view but
require different decisions under the same policy and state, a required
fact was lost. Refine the view or separate the profiles before use.

### 4. Equality, presentation changes and disclosure {#equality}

Two views are interchangeable only for a named operation and only when
the family establishes the same relevant facts, units, restrictions and
decision basis. Compare those projections in tests. Exact signed bytes
and evidence provenance can differ and remain independently verifiable.
A representation admitted for reading need not be admitted for writing.

- In the synthetic dual-presentation fixture, the roster explicitly
  permits two alternatives for one unit. Equal key bytes across roles,
  joint recovery, a shared device or matching labels cannot establish
  that mapping.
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

Start at Node's `docs/development/reuse-index.v1.json`. Trace actual
callers and distinguish test entry points from production use.
Check `authorship-operation-scope`,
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
| Verify and reserve | Check the exact input and record the verifier result and nonce disposition separately. The family owns the order of context checks and durable reservation. See [pilot A](#pilot-a) |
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
  override it. A declared conflict or withdrawal of the proxy passport
  after opening returns delegated units under the same frozen rules.
- **Historical.** A certificate valid at authorship can explain a
  retained record. Replaying a receipt for the exact accepted request
  makes no new publication and renews no permission.
- **Current.** [P112](112-nymosium.md#admission) checks covered actions
  before sending, at publication and before new influence, including
  delayed ingest and aggregation. Preserve the highest accepted status
  revision and digest across restart and restore. Reject rollback and
  conflicting revisions. Defer on stale or incomplete coverage without
  a negative reputation finding. A known effective revocation blocks
  further use even during an otherwise valid lease. For [Electum](#ballot-time)
  each new revision requires a current check. Admission freezes the
  verdict for that revision. Recount verifies the historical basis.

State the maximum delay and uncertainty for each source. A new grant
has its own basis. Neither a stale snapshot nor a key rotation may
reinstate a withdrawn grant. A disconnected reader cannot infer an
unseen withdrawal. Test immediately before and at the lease boundary.

### 7. Worked examples and pilots {#pilots}

#### A. One verifier, two admission boundaries {#pilot-a}

At Node `1e42bfea5`, Room exposes a tested service method. Agora has
an ingest caller. Run separate fixtures with fresh nonces unless
testing replay. A spent nonce can mask a missing scope check.

| Boundary | Before nonce reservation | After successful reservation | Expected retry within the replay window |
|---|---|---|---|
| Room `verify_json` | Shared request, presentation and suite checks | Room compares `room-membership-admission`, room ID, joining nym and current-certificate claim, then applies local policy and transport authorization | Even a Room binding mismatch can spend the nonce. Replay after restart fails without a join |
| Agora `verify_json_for_record` | Outer signature, `agora-ingest` audience, canonical candidate context and shared checks | Remaining author and admission checks, then publication if allowed | A downstream failure permits reverification for the identical verified record ID. A different record cannot take over that reservation |

**Room baseline.** Give X and Y the same durable replay store. Offer
a valid pair for room X at room Y, then present the identical pair at X.
The signed context stays X in both attempts. With separate stores the
second attempt says nothing about consumption by Y.
Observe the first refusal and the spent nonce separately. Repeat with
a wrong joining nym and with a correct binding denied by local policy.
Cross the audiences using otherwise valid pairs. Distinguish invalid
proof, which fails before reservation, from a valid proof for a different
local operation. Assert zero unauthorized joins.

**Proposed Room change.** Treat consumption on a detectable context
mismatch as an observed implementation choice, outside the proposed
target. Ask P070 and P081 to check independently known audience, room
and claimed subject before reservation. Require the verified subject
to match and `nym/certificate-current` to be true before consuming
the nonce. Test both a missing claim and a false one. Keep one durable
winner across concurrent checks. A denial by local policy after
successful binding still spends the nonce. Require the X-after-Y attempt to reach normal admission in
this variant. Retain the baseline result until the owners approve and
implement the change. Qualify an actual caller separately.

**Agora baseline.** Enable the optional path with its trust and status
inputs. An invalid outer signature or mismatched candidate context
must leave the nonce available to the original. Test downstream failure,
restart, current policy denial and exact recovery with at most one
publication. Vary author-supplied validity and linkage bounds against
independent policy. Report any missing enforcement separately. Preserve
permitted omission of the optional pair and refuse a half-pair or malformed
evidence. Where P112-006 applies, its separate mandatory eligibility
check also covers direct participant publications.

**Receiver limits.** For both paths distinguish the existing entry cap
and replay retention from the [P081-026 lifetime check](081-horizontal-protocol-primitives.md#claim-window).
Test the signed request exactly at and just beyond the receiver's limit
with a shorter presentation. Require no reservation on excess. Verify
the retained end time across restart for an accepted request. Report
the baseline separately from the revised acceptance gate.

#### B. Two roles, one calculation {#pilot-b}

Use the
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

#### C. Electum projection and public disclosure {#pilot-c}

Model the proposed profile offline with synthetic identities. Base it
on `org-member-vote.v1` with `secrecy: open-live`, explicit delegation
and revoting. Set [visibility](103-electum-decision-and-voting-substrate.md#service)
and `publication/channel` independently. For C1 use `electorate` and
separate `electorate-channel:c1-participant` and `electorate-channel:c1-nym`
channels. For C2 use `public` and `public-channel:c2`. C3 starts with
`electorate` on `electorate-channel:c3` and attempts release to `public`
on `public-channel:c3`. Test a channel change alone as well. C4 and C5
use `electorate` on `electorate-channel:c4` and `electorate-channel:c5`
respectively. These names denote synthetic fixtures only. Pin the
actual reader set and disclosure policy for each. The independent
[electorate authority](103-electum-decision-and-voting-substrate.md#electorate)
supplies a signed, decision-bound snapshot. Electum cannot add members.
Use 100 eligible members with uniform weight, a proxy passport permitting
two delegations, a profile limit of two and a share cap of 1/20.

**Disclosure precedes the vote.** P103 publishes the snapshot with the
specification. An observer can join the member reference and signer
policy to ballots and, through a standing key, to earlier public acts.
This can happen even if the member never votes. Before including a
persona, show the holder the proposed entry, decision, audience, linked
identifiers and persistence of that link. Require affirmative consent
covering the exact disclosure before signing or publishing the snapshot.
A wider audience or changed entry requires a new decision. Consent cannot
override an audience restriction or confer eligibility.

For a future live profile propose one identity presentation per unit
by default, subject to the [access rule](103-electum-decision-and-voting-substrate.md#persona-access).
Explain loss of a first vote or revote before opt-in. Test the cutoff
with consent received just before, at and after it and with uncertain
time. Only the first can authorize that optional entry.
A required institutional threshold can still involve several
signing keys. Do not equate that quorum with interchangeable personal
identities. Even a single nym can identify a member through the roster.

| Fixture | Calculation | Observation and refusal |
|---|---|---|
| C1. Separate histories | Use one participant presentation in one history and one authorized nym in the other. Hold unit, weight, method, revision and choice constant. Require equal eligibility, counts and weights | Use separate synthetic audiences and fixtures. Derive each snapshot and specification digest independently. Compare normalized decisions, never substitute evidence across histories. Report any links visible in each history |
| C2. Explicit joint disclosure | In one synthetic roster authorize both alternatives for U after consent. Run the override and revote sequence below | Give the observer the public view in stages, including the evidence references below. Require the observer to recover the participant–nym link before the first ballot and the link to an earlier act by that nym |
| C3. Missing or insufficient consent | Omit consent, change the disclosed entry or exceed the audience limit | Refuse that snapshot before signature and publication. Preserve eligibility and headcount. Never drop U, substitute another key or publish a partial roster to continue |
| C4. Sole nym lost | Under a synthetic charter allowing the disclosed risk, withdraw the sole persona grant before U casts a first ballot, then in a separate run before a revote. Keep the key valid | The first run yields no ballot for U, the second preserves the admitted revision. Both retain 100 eligible units. Show refusal to open a binding profile with no approved continuity or risk rule. Separately exercise an explicit, independently authorized fallback already in the signer policy |
| C5. No response | Let U miss the consent cutoff. Vary whether the original ordinary entry has independent authority for use and disclosure | With that authority keep the ordinary entry and publish a complete roster. Without it stop before signature and reschedule. Do not infer consent. A changed entry needs its own timely consent |

**Evidence views.** Give the C2 observer the public specification,
snapshot and earlier acts first, then ballots, closure, manifest,
public proof references and any visible receipt fields. Give the
voter its own signed receipts and [negative dispositions](103-electum-decision-and-voting-substrate.md#persona-response).
Give an authorized auditor the [bounded evidence](103-electum-decision-and-voting-substrate.md#persona-evidence)
for every revision, including superseded ones. Test permitted joins
and forbidden disclosures separately for each observer, then test
the additional links revealed if a voter shares a signed response.
An opaque digest can still be matched to a known record. Refuse any
release exceeding the agreed audience, including through logs or
exports. A public reader must be told which checks require an auditor.

**Delegation histories.** Both U and V qualify independently. The
proxy qualifies in its own right, meets at least IAL2, accepts the
accountability and attribution terms in its passport and includes the
required conflict-of-interest (COI) declaration on the ballot. Admit
the passport and grants before `delegation-closes-at`. Use witnessed
closure and the [P103 delegation rules](103-electum-decision-and-voting-substrate.md#delegation).
Test each branch from its stated precondition.

1. With no conflict, let a standing grant expire during the vote.
   Count three units for the proxy, including its own. Transfer no
   personal bonus. U votes directly with the nym. Count one for U
   and two for the proxy including V.
2. U uses its participant key at the next permitted revision. Retain
   all admitted revisions at closure. Count only the highest for U.
   Replay it. Swap evidence between bodies with equal eligibility
   fields and require refusal.
3. Separately declare a COI or withdraw the proxy passport after
   opening. Return the delegated units and notify U and V through
   S039. Count neither on the proxy's behalf. Allow direct votes until
   closure. Silence counts as no vote. Test reversion after a direct
   override as well. Never credit U twice.
4. Refuse insufficient IAL, missing COI declaration, missing attribution
   consent and prohibited delegation in council or panel profiles.
   A declared conflict triggers reversion, distinct from a missing
   declaration. Reject disclosure of a standing key in a mode that
   forbids it before submission. Never switch to a public ballot.
5. In a separate roster U has only a participant signer. A valid nym
   signature fails because that signer was never authorized. Keep
   the participant path available. Refuse ambiguous unit assignments
   in both input orders. In a separate block fixture count one shared
   `block/ref` once under its profile without proxy delegation.

##### Which time governs a ballot? {#ballot-time}

**Accepted design, 2026-12-31.** Apply the
[P103 admission rule](103-electum-decision-and-voting-substrate.md#persona-admission)
with [P112 §5](112-nymosium.md#admission). Each dependency has its own
time boundary.

| Question | Boundary |
|---|---|
| Was U a member and which unit counts? | The authority's signed snapshot. A later membership change applies to later processes |
| Did the roster permit this signer? | The frozen signer policy. A later presentation cannot add a signer |
| Was this persona authorized for this use? | Check each signed revision at durable admission. Retain the verdict and its exact basis under [F-06](112-nymosium/nym-personas-and-operation-proofs.md#electum). Tally and recount verify that historical use |
| Is the nym certificate current? | Required at each new admission. Ordinary expiry between receipt and closure preserves the earlier exercise. Check any separate role as a key authority under §10.1 |
| Is the signing key acceptable? | Apply [P103 §10.1](103-electum-decision-and-voting-substrate.md#bundles) at closure, or the interim receipt time where permitted. Use witnessed revocation time. Honor an earlier `compromised-since` only under the consumer's explicit rule |
| Which delegation is effective? | Evaluate at `delegation-closes-at` and apply explicit override and reversion rules above |
| May a consumer perform a new effect? | Apply [its own admission rules](103-electum-decision-and-voting-substrate.md#certificates) at use. The historical verdict grants no continuing authority |

In an open revote fixture the instance admits U's revision 1 under
Sowa at 10:15. Withdrawal of that grant takes effect there at 10:30.
At 10:45 refuse revision 2 under the same grant. With all other checks
satisfied, revision 1 counts at the 11:00 closure and the 11:05 tally.
In a separate C2 trace allow a fresh revision under the already listed
participant signer only if the roster, disclosure and revote rules
permit it. Apply the same unit limit. Never switch signers automatically.

P103-021, P103-022 and [P112-022 / NP11](112-nymosium/nym-personas-and-operation-proofs.md#electum)
own live persona review and qualification by mode. P103-012 separately
owns anonymous eligibility. Sealing until close does not promise anonymity
after opening. Existing procedural roles keep their required attribution.

#### D. Optional disclosure {#pilot-d}

In two separate contacts, introduce a persona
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
SS01–SS07 identify scoped-subject laws independently of P112 and P113
sanction levels. Baseline tests of existing adapters can run immediately.
Model the relevant law before changing any transition it governs.

| Law | Assumptions and property | Proposed transition and owner |
|---|---|---|
| SS01. Presentation substitution | Define permitted alternatives independently from the projection using the owner's fixture. First satisfy each alternative's own dependencies. For the same action, scope, authoritative facts and policy, both must produce the expected eligibility and units. An unlisted signer cannot gain a grant by matching the view | `project_subject` in the profile adapter, `admit` in each consumer |
| SS02. Unit conservation | The roster or resource owner supplies unit identity. Rotation, proxy override, reversion and replay cannot give a unit extra weight or spend it twice | `apply_revision` in Electum, `commit_use` in the effect owner |
| SS03. Scope isolation | Trusted context is independently supplied. A proof for another audience, action, body, direction or epoch cannot discharge a required binding even with equal projected fields | `bind_scope` in the family verifier |
| SS04. Withdrawal and recovery | Given serialized effects and detectable state loss, effective known withdrawal blocks new uses of a current grant across replay and restore. Later expiry alone cannot alter an already frozen delegation set | `recheck_basis` and `recover_use` in the state owner |
| SS05. Evidence sufficiency | With fixed required predicates and assurance, omitting a required fact without equivalent proof always withholds admission. Evidence exceeding the combined disclosure limit also fails | `require_facts` in the adapter and local admission rule |
| SS06. Lost result | Given a retained operation record or durable unresolved hold, return a stored result only under the family's exact retry rule. Missing proof of outcome keeps the hold. A fresh presentation alone cannot bypass it | `reconcile_use` in the effect owner |
| SS07. Permitted disclosure | For each audience and modeled publication history, every new observable link derived under the declared join rules must be permitted by both policy and applicable consent before release. Equal eligibility cannot authorize a link | `check_disclosure` at the publication boundary, roster authority for C |

#### SS04a–f. Ballot admission and recount {#ballot-laws}

For [pilot C](#ballot-time) extend SS04 in Lean before adding temporal
transitions. Model the instance's authenticated knowledge separately
from the issuer's history. Assume bounded status propagation and clock
uncertainty, an immutable roster, serialized admission with durable
evidence and detectable rollback. Keep the key history, delegation
events and consumer policy independent. Bind the following obligations
to P112's [`check_use`](112-nymosium/nym-personas-and-operation-proofs.md#lean),
Electum's admission and recount, and the consuming operation at
integration. Record the actual Rust owner for each transition.

| Law | Required property and distinguishing trace |
|---|---|
| SS04a. Preservation | After admission, withdrawal or expiry of the grant alone preserves this revision. Lose the receipt, restore, retry the same bytes and count one admission. Repeat withdrawal after receipt and after closure |
| SS04b. New use | Withdrawal effective at the instance before or exactly at admission blocks that use, even after a successful send check. A rejected revote leaves its predecessor in place. Defer on uncertainty spanning the boundary |
| SS04c. No backfill | A later grant cannot turn a refusal into a receipt or supply missing historical evidence. Show a separately authorized new admission before the deadline. After state loss withhold an unverifiable effect |
| SS04d. Independent key status | Hold the grant fixed. Exercise witnessed key revocation and permitted or refused retroactive compromise. Follow §10.1 of P103 through recount with and without a changed outcome |
| SS04e. Reproducible recount | Fix complete historical evidence and counting rules. Vary only subsequent grant status and obtain the same tally. Contrast a later report challenging the admission basis. Test lease expiry and an ignored known restriction. Missing evidence cannot silently reduce the roster or drop a ballot |
| SS04f. Independent execution | With the same valid result, allow and deny a later effect by varying only the consumer's required authority. The historical grant cannot authorize execution |

Retain a counterexample to rechecking the grant at tally. In a close
vote an issuer could change the winner by withdrawing a selected
grant after publication. Compare the instance, authorized recount and
consumer separately, including their permitted evidence views.

#### Access and evidence traces for SS02, SS04–SS06 {#ballot-review}

Extend the same Lean model before changing any transition. Separate
eligibility, availability of a presentation, admitted revisions and
verified outcomes. Use the same histories for the instance, voter,
independent verifier and consumer.

- **SS02.** In C4 and C5 prove that a missing presentation cannot
  change membership, quorum denominator or weight. Exhibit a complete
  ordinary roster after silence and a blocked release without authority.
  Prove an explicit fallback cannot add a signer after snapshot or
  count a unit twice.
- **SS04.** Separate certificate expiry from grant withdrawal and key
  revocation. Test admission immediately before and at expiry. With
  the key independently valid, ordinary expiry after receipt preserves
  the admitted vote and bars a new use of the expired certificate.
- **SS05.** Reconstruct the historical verdict from the declared
  evidence. Remove the proof for a superseded revision, exchange two
  references or supply an instance assertion alone. None can establish
  a full recount. A restricted observer cannot report the auditor's
  verification as its own.
- **SS06.** Only admission produces a voting receipt. Lose a signed
  refusal or deferral and recover it on exact retry. Neither contributes
  weight, consumes a revision nor establishes omission. Resolve stale
  status in a new attempt on either side of the original deadline.
  Only timely admission can count. A missing reply proves no outcome.

#### SS07. Observer checks {#observer-checks}

For SS07 give the observer an explicit initial view and a finite set
of permitted joins over member references, signer keys, public acts
and [the C evidence views](#pilot-c). Compute the links visible before
and after each proposed release, including the snapshot alone. Check the difference against an
independently specified allowance. Include two individually permitted
outputs whose combination exceeds it. Show both that C2 deliberately
reveals the expected link and that C3 cannot emit the offending entry.
Keep confidential inputs outside the observer view. This law covers
only modeled observations.

#### Trace coverage and limits {#trace-coverage}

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

Record the current A and B behavior independently. Compare the Room
ordering options with P070 and P081. Start C with the visibility and
timing model alone. Apply the [admission decision](#ballot-time) and
bring the publication choices to P103 and P112 before proposing a
live signer profile. Keep D with the contact owners.

### Revision 2. Separate evidence and admission gates {#revision-2}

**2026-12-31, proposed.** This review supersedes the
initial pilot and tracker sequence in Orbidocs `8f4256c8`, §§7–8,
Next Actions and Implementation Tracker (lines 509–end for the sequence).
The original sequence tied both existing adapters to future Electum
work and left disclosure implicit. Retain the projection decision.
Separate the pilot gates, add an observer check before publication and
leave live ballot timing and Room nonce changes for owner decisions.
No acceptance criterion in another proposal changes through this review.
[Revision 3](#revision-3) resolves the timing question.

### Revision 3. Preserve a completed exercise of authority {#revision-3}

**Accepted for pilot C, 2026-12-31.** Supersedes the timing alternatives
in [revision 2](#revision-2). Follow
[P103](103-electum-decision-and-voting-substrate.md#persona-admission)
and [P112](112-nymosium/nym-personas-and-operation-proofs.md#electum).
Snapshot-only checks miss withdrawals before a vote. Rechecking at
tally puts a completed vote under the issuer's continuing control.
Retain admission evidence per revision and pay the cost of verifying
and protecting the admission record. [SS04a–f](#ballot-laws) specify the
proposed proofs and traces. Disclosure, mode approval and runtime
qualification remain separate gates. [Revision 4](#revision-4) adds
the access and evidence requirements.

### Revision 4. Access, evidence and receiver limits {#revision-4}

**2026-12-31, design amendment.** Retain [revision 3](#revision-3).
One presentation reduces public linkage but can leave an eligible
member without a usable signer. A receipt alone cannot establish
persona status, while publishing every input exposes private links.
Apply [P103's access rule](103-electum-decision-and-voting-substrate.md#persona-access)
and [P112's separate views](112-nymosium/nym-personas-and-operation-proofs.md#electum)
to C1–C5. Test the cost of restricted review and the residual links
from portable responses. Apply SS01 only after checking dependencies.
For A, retain the observed order pending P081-025 and require
[P081-026](081-horizontal-protocol-primitives.md#claim-window)
independently. No profile is enabled by this revision.

## Implementation Tracker {#tracker}

`todo` means planned work for this draft. `deferred` requires a separate
decision or prerequisite. Track P115-001, -002, -007 and -008 **per
path**. One row can have several dated results. A result for one path
does not satisfy or block another. Record the pinned revisions, surface
(method, caller or live deployment), assumptions and missing evidence.
Keep baseline and revised behavior separate.

| ID | Work and owner | Status | Depends on | Exit evidence |
|---|---|---|---|---|
| P115-001 | Operation matrix, P032 and family owners | todo | Existing contracts per path | Pin revisions. Fill [the contract](#contract) including field provenance, forbidden combinations, comparison scope, time, disclosure, bounds and retention |
| P115-002 | Convergence review, Node and S043 owners | todo | P115-001 for the path | Record actual callers, tested methods and gaps. Share cases while production evidence is missing. Require two real consumers before extracting code |
| P115-003 | State models, Lean and effect owners | todo | P115-001 for the modeled operation | Check applicable [SS01–SS07](#model), positive and negative traces and assumptions before each new stateful transition. Map to Rust at integration. Existing behavior tests do not depend on this row |
| P115-004 | [A](#pilot-a), Room and Agora owners | todo | P115-001 A | Report tested Room method and Agora ingest separately. Check shared-store nonce order, certificate claim, crossed context, exact retry, restart and zero unauthorized effects. Record P081-026 separately from baseline. Leave live Room open |
| P115-005 | [B](#pilot-b), identity and recording owners | todo | P115-001 B | Exercise existing writer, grant windows, role substitution, partial results, linked removal and rollback. Preserve historical wraps |
| P115-006 | [C model](#pilot-c), Electum and P112 owners | todo | P115-001 C | Model C1–C5, proxy reversion, block units, [access and evidence](#ballot-review) and [SS04a–f](#ballot-laws) in Lean under P115-003 C. Include the tally-time counterexample. Retain synthetic observer outputs and traces. No Electum implementation required |
| P115-007 | Recovery and disclosure review, host and path owner | todo | Relevant result only, A P115-004, B P115-005, integrated C P115-011, or live Room P115-012 | Check applicable crash, withdrawal, lost reply, combined disclosure and refusal cases. Identify unexercised paths and effects |
| P115-008 | Independent qualification, path owner | todo | P115-002 and P115-007 for that path | For A require P081-026 evidence for the path under test. After diagnostic success, run a fresh pinned series for that path alone. Retain redacted evidence. A method result cannot qualify a live caller |
| P115-009 | Real persona profiles, Electum and Messaging owners | deferred | Separate family approvals per mode | C needs P115-008 for integrated C, P103-021, P103-022 and P112-022 / NP11. D needs P060-040 and P112-023 / NP12 with its own [tests](#pilot-d). Apply P081 and P104 reviews where relevant. These prerequisites govern P115 claims only |
| P115-010 | Promotion review, architecture and solution owners | deferred | P115-008 for two real consumers of the same law | Promote only demonstrated shared behavior with clear ownership. Update implementation ledger, solutions and capability coverage. Otherwise retain just the law fixtures |
| P115-011 | C integration, Electum and P112 owners | deferred | P115-006, P103-001, P103-002, P103-003, P103-004, P103-006, P103-013, P103-015, P103-017, P103-021, P103-022 and owner decisions on disclosure | Compare [SS04a–f](#ballot-laws) and other Lean traces to Rust admission, closure, independent recount and consumer use. Verify C1–C5, restricted evidence, signed refusals and deferrals, certificate expiry, key status, notices, reversion and observer results. Keep synthetic integration distinct from live admission |
| P115-012 | Live Room, P070 and P081 owners | deferred | P115-004 Room, P081-025, P081-026, actual caller and P115-003 for any new transition | Trace the approved nonce order through a real caller. Check wrong-room recovery, local policy denial, concurrent use and restart. Repeat the path review before claiming production reuse |
