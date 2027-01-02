# Proposal 112: Nymosium – Accountable Nyms and Private Continuity

Status: **Proposed (Draft)**. Date: **2026-12-15**.
Release scope: **mandatory for Alpha**. Qualification: **open**.

Based on:

- [Challenge 002: Sybil resistance](../10-challenges/002-sybil.md)
  and the [nym roadmap](../20-memos/nym-layer-roadmap-and-revocable-anonymity.md)
- [Core Values](../../normative/30-core-values/en/CORE-VALUES.en.md),
  [Vision](../../normative/20-vision/en/VISION.en.md) and the
  [draft Constitution](../../normative/40-constitution/en/CONSTITUTION.en.md)
  (Articles IV, X.1–11, XII.12 and XVI)
- [P015: Nym certificates](015-nym-certificates-and-renewal-baseline.md),
  [P051: Membership and responsibility](051-swarm-membership-and-reputation-bootstrap.md)
  and [R015: Influence surfaces](../50-requirements/requirements-015-newcomer-surface-limits.md)

## Executive Summary

Anyone can make a local nym. A federation can require a short-lived
certificate before that nym can publish to others. **Nymosium** is the
issuing role for this profile. A reader can check the author's authority
for this operation without learning which participant obtained the nym.

Suppose Ola reports a public rumor after its author has changed nyms.
During a declared period an independent procedure can still enforce
a remedy for that act without naming the author to the panel. If a decision
restricts public posting, a new nym or a new participant key with
proven continuity cannot evade it. A successful
appeal removes that decision's effects across those keys. Ola learns the
outcome permitted by the procedure, never a list of the author's nyms.

### Alpha release gate {#alpha-gate}

The project owner made Nymosium a **hard-MVP condition for `alpha-node`**
on 2026-12-15. Require **P112-001 through P112-009** and [N01–N18](#acceptance).
A missing, disabled or fixture-only implementation blocks release.
The first complete path uses a public Whisper signal on Agora. Alpha
also exercises a public comment and a textless opinion under the same
admission rule, independent receiving nodes, re-enrollment, a late case,
an appeal and recovery after restart.

**Scope clarification, 2027-01-01.** Qualify the entire path on demand,
with no stock of pre-issued certificates. The release criteria,
privacy limits and tracker statuses remain unchanged.
The [appendix](#extensions) collects optional issuance and later profiles.
None supplies a missing Alpha check.

| Step | What must work in Alpha |
| --- | --- |
| [Enroll](#continuity) | Prove scoped continuity privately. Re-enrollment and additional keys still consume one entitlement. Keep the [notice return pool](#return-pool) current on the common schedule even for participants who never publish. |
| [Issue](#issuance) | Fix the exact Whisper context before certification. Redeem a single-use ticket, secure durable custody of the execution evidence and publish status covering the result before returning it. |
| [Publish](#surfaces) | Public Whisper requires an accountable nym. Exercise the comment and textless opinion with participant authorship. Check authority at send, publication and each new use by a receiver. |
| [Stop influence](#admission) | Eligibility maps the subject to live handles. The issuer maps handles to status slots. Keep both indexes private and bounded. Preserve one effective Whisper source per scope and epoch. Distinguish a stop on submissions from withdrawal of an existing contribution. |
| [Apply and correct](#accountability) | Enforce only the authorized effect under U1. Alpha admits no identifying deposit. Keep [protected filing](#protected-reporting), [notice, standing and appeal](#notice-and-standing) available across key changes. Repair effects after reversal and enforce [erasure](#retention) after restore. |

Run this path with the [P113 fixed policy](113-federation-accountability-policies-and-delegated-sanction-authority.md#profile).
P112 verifies identity continuity and current authority. The
[P113 gate](113-federation-accountability-policies-and-delegated-sanction-authority.md#alpha-gate)
requires P113-001–008 and AP01–AP15 for the grounds and procedure.
Both gates must pass independently, even when they share receipts.

Qualify one federation, one admitted continuity method, one logical
issuer with two entry points and one bounded case jurisdiction. Use real
protocol paths and synthetic participants. The attester must actually
issue, check and revoke scoped evidence. A scripted identity match or a
list of allowed participant IDs cannot qualify. No national eID integration
or claim of universal personhood is required.

The release decision sets the acceptance criteria. The design is a draft.
It grants no unsealing powers, registers no schema and reports no runtime
acceptance. Existing P015, P035, P051 and P081 results keep their scopes.

#### Who must be independent in Alpha? {#alpha-controls}

Count who can exercise control, including through recovery. In the
[P112-001 r3 fixture](112-nymosium/alpha-baseline.md#jurisdiction),
eligibility, issuance, three custodians and private execution alone
require **six independent controllers**. Two issuer counters still
count as one issuer. [P113-001 r4](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#authority)
requires independent control of five procedural functions in J and
the same three custodians. These subtotals overlap at projection and
custody. A federation still needs a verified assignment of all roles
to establish how many organizations can staff it.

| Functions | Required separation in the fixture | What to check and explain before enrollment |
| --- | --- | --- |
| [Continuity](#continuity), eligibility and issuance | One admitted provider per uniqueness domain suffices. Eligibility and issuance require independent controllers. Both counters of one issuer share one redemption history. | Verify who can resolve the attestation. The offices can join ticket records. Even eligibility alone may recognize the only applicant for a published context. A reservation proves no publication. |
| [Threshold custody](#independence) | Two of three shares, held by three independent custodians in three control and recovery jurisdictions. Keep custody independent of both offices and private execution. | No controller or jurisdiction can recover a quorum, even in an emergency. A quorum colluding with execution could link a nym to a participant. |
| [Private execution and projection](#projection) | One operator runs both with separate access paths. Keep it independent of the [ordinary case owner and all panels](051-swarm-membership-and-reputation-bootstrap.md#private-execution). Isolate X1 from effect execution, including consoles and logs. | The operator can link authorized findings. With eligibility it could infer who receives notices and when. A copied seed could link epochs and authorize a substitute address. Pool storage gets neither seed nor derivation access. |
| Case service, case execution owner, selector, projection, [standing verifier](#notice-and-standing) and custody | Pin independent controllers for these roles in J. Standing must also be independent of eligibility and deciding panels. | Check who can see the originating case, order an effect, execute it or verify an appeal. A common administrator can defeat separate signing keys. |
| [Digest custody and selection](#exclusions) | Separate controllers hold the finding and adjudicator keys. Neither key is under private execution control. Only the selector holds the position map. | No controller can join digests to that map. Selector and projection together could recover names. |
| Officers and panels | Separate Triage, Evidence and RedTeam. Check independent signatures, recusals and reserves. J needs three disjoint pools of ten eligible people plus an independent standby pool of ten after exclusions. | These are staffing requirements. Counting service operators cannot establish appeal capacity. Public panel records can identify a case. Confirmation may reveal a prior finding. |

This table summarizes the [control requirements](#independence).
Review any unlisted combination against the [role matrix](#knowledge-matrix) and
[combined views](#view-exceptions). Test actual access under N16 and
[P076-048 NR05](076-federation-identity-and-network-selector/nymosium-policy-references.md#evidence),
including common hosting, backup and emergency recovery. For example,
reject three named custodians if one administrator can restore two
shares. Check the assignment in
[Genesis review](105-swarm-genesis-founding-ceremony.md#nymosium-review).
Show it and the residual risks in the [participant view](098-alpha-ui.md#accountability-views)
before enrollment and on material change.
On unresolved changes suspend dependent operations and preserve
protected filing, review and correction.

### Decision of 2026-12-16 – minimum disclosure (draft) {#minimum-disclosure}

The earlier design returned a participant attribution for each opened
case. Redacting it after opening would still expose the link to those
checking both deposits. Separate execution evidence from identifying
evidence **at issuance**. Authority to enforce must confer neither
a right nor a technical route to identify the author of an act.
The merits panel decides one act. The private projection evaluates
the rule. The executor applies the authorized consequence. No person
using the enforcement interface can ask who the author was.

Alpha creates no identifying deposit. It qualifies enforcement and
refusal of identifying requests using synthetic subjects. The executor
checks participant evidence internally. Eligibility knows which limits
it enforces for a participant. Neither receives the act through this
path. Even without an enforcement case, eligibility can infer authorship
from a unique Whisper reservation and a public signal in that context.
Combining custody and execution records can also identify an author.
Show [exceptions and inference risks](#view-exceptions) before
enrollment. Any later identifying profile requires separate adoption,
review and qualification.

## Context and Problem Statement

The person who may be harmed needs a remedy. The person reporting harm
may also need pseudonymity. A permanent public map defeats both interests.
Erasing every link before complaints can arrive makes later attribution
impossible. The decision concerns which link may exist, who may use it,
for which act and until when.

**Baseline at Node `0380d211a`.** The P015 contextual issuer already
handles private bindings, key proofs, renewal, reset and erasure. In
[`nym-issuance-request.v4`](../../schemas/nym-issuance-request.v4.schema.json),
`applicant/id` and `reply/recipient` identify a participant alongside
`nym/id`. The [contextual profile](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md)
accepts this disclosure to the council. Its `source/ref` identifies a
source within a context and epoch. Its expiry and reset rules remain in
force. Never import those records into a new accountability archive.

[P081](081-horizontal-protocol-primitives.md) supplies scoped evidence and
replay checks. Its certificate verifier cannot assert that a participant
has no sanctions. P051 and [S040](../60-solutions/040-capability-limited-restrictions/040-capability-limited-restrictions.md)
have bounded local case and enforcement paths. They do not establish
continuity across fresh participant keys. These are the integration gaps.

## Proposed Model and Decisions

### 1. Scope the operation {#surfaces}

Select policy by trusted federation, entry class and influence surface.
Use [the existing matrix](../../schemas/surface-access-policy.v1.schema.json)
and [effective limits](../../schemas/participant-effective-limits.v1.schema.json).
Narrow each grant to exact operation, audience, context, record kind,
schema, topic and disclosure scope as applicable. Independent lists never
imply all combinations.

| Action | Alpha rule |
| --- | --- |
| Local creation, drafts, reading authorized history | No Nymosium round trip. Existing read permissions still apply. |
| Public [Whisper](013-whisper-social-signal-exchange.md) | Require `accountable-nym` for `public-publishing`. Preserve author consent, source counting, disclosure and correction. |
| [Comment or opinion](026-resource-opinions-and-discussion-surfaces.md) | Require current eligibility for `public-comment` or `public-publishing` respectively. Keep the existing participant author where the kind requires one. |
| Ordinary consented [Messaging](060-messaging-middleware.md) | Keep pairwise privacy and recipient grants. A certificate never opens a mailbox. Separate opt-in policy for `unsolicited-dm` is future work. |
| Governance, contractual commitments, high-stakes roles | Keep the stable procedural subject, delegation and assurance required by that domain. A nym alone cannot qualify. |

Check the **act** across entry points. A directly signed participant
publication requires equivalent scoped, fresh eligibility from the same
private decision owner, bound to that participant key, with the same
withdrawal bound. It needs no hidden nym opening. For a nym-only kind,
refuse direct authorship. Local plugins, delegated actions, gateways,
retries, delayed delivery and relay imports cannot lower the requirement.
A `private-nym` cannot perform an accountable act.

For [P042 direct copies](042-inter-node-artifact-channel.md#f2f-views)
apply this same boundary to F2F08 and F2F10. A local read of authorized
history grants no current public influence. Never attach a private
participant binding to a copy or equate the forwarding peer with the
author. No change to the frozen Alpha knowledge matrix.

#### Protected reporting and help {#protected-reporting}

Keep [R015 access](../50-requirements/requirements-015-newcomer-surface-limits.md#protected-access)
available without documents, a phone, sponsor, standing membership or
a publishing certificate. Use the protected P051 intake and an appointed
whistleblower steward with a second route outside the reported operator's
control. A steward can accept a confidential report or a request for
help, return a private receipt and arrange follow-up through a scoped
reply channel. Keep the report out of public indexes and source counts.
Never forward it to the implicated party for routing or authentication.

Confidential intake can expose the sender to its recipient. At risk
of retaliation require anonymous intake without identity escrow.
Use [S010](../60-solutions/010-anon/010-anon.md#privacy-integration-tracker)
to check metadata, transport and replies before sending, including
retries. If unavailable, keep the draft local, explain the refusal
and show independent assistance. Present locally supplied external
anonymous reporting options as unverified, plain-text directions for
manual use. No probing, automatic contact or draft transfer.

Alpha requires the working confidential path and proof of refusal
when anonymity is unavailable. An anonymous service needs separate
positive qualification before being offered. Any [later publication](013-whisper-social-signal-exchange.md#protected-reporting)
requires specific informed consent, redaction and a fresh act under
the steward's own authority. It adds no independent corroboration.

Sponsorship may allow limited comments on a separately admitted
lower-risk surface. It supplies neither uniqueness nor a second source.
[P026-017](026-resource-opinions-and-discussion-surfaces.md#comment-entry-tracker)
must preserve the Alpha gate on protected `public-comment`. Explain an
entry limit separately from a finding of abuse.

### 2. Establish continuity privately {#continuity}

Keep these relations separate. Arrows below denote authorized lookups
inside different owners. They never form a public directory.

| Relation | Owner and meaning |
| --- | --- |
| Attested subject → private `subject/ref` | Continuity authority. One opaque, random reference per federation and accountability purpose, stable across eligible re-attestations. |
| `participant-id` → `subject/ref` | Eligibility owner. A verified, time-bounded enrollment with history sufficient for the complaint period. Multiple keys consume one entitlement. |
| Certified nym → execution authority | Seal one binding per certificate for the private executor. Each use requires a fresh instruction authorized for one act. |
| Certified nym → participant identity | Separate identifying evidence only where explicitly authorized at issuance. Unavailable in Alpha. |
| Decision → scoped restrictions | P051 and P018. Resolve active effects privately on enrollment, issue, redemption and renewal. Expose only the evidence needed by the relying surface. |

Reuse [attestation memory](../../normative/50-constitutional-ops/en/IDENTITY-ATTESTATION-AND-RECOVERY.en.md)
where its lifetime and purpose fit. Prefer a scoped projection of
`anchor_identity_ref` over another identity registry. Verify a fresh
attester statement binding the participant's proof of possession, issuer,
method, audience, challenge, expiry and continuity scope. The attester
can supply an opaque pairwise reference or resolve a keyed private index
under its own custody. A recovery KDF, credential serial, public digest
of an address or signature over such a digest cannot establish continuity.
Keep civil data, lookup tags and recovery secrets with their existing
owners. Reindex under controlled key rotation without resetting effects.

- **Confirmed continuity** carries applicable restrictions, remaining
  budgets and pending appeals across key replacement, provider migration
  with verified linkage and assurance upgrades. Resolve the binding as of
  the act. Never reassign past acts to a later key holder.
- **Distinct subject** receives an independent record. A shared node,
  mailbox, alias or recycled phone number does not transfer penalties.
  [P061](061-contact-attestation-service.md) proves channel control.
- **Unknown or contested** carries no verdict. Hold only operations
  requiring unresolved continuity, offer private correction and retain
  lower-risk access. No automatic merge or fresh unrestricted record.
  First enrollment for a protected action requires an affirmative
  uniqueness check within the admitted scope. An unrelated provider or
  a newly presented address cannot establish that the person is new.

Pin the accepted [methods and assurance ceilings](../../normative/50-constitutional-ops/en/ATTESTATION-PROVIDERS.en.md).
One provider per uniqueness domain suffices for Alpha. Across unrelated
domains there is no general way to detect the same person. Do not reuse
a UBC claim identifier, a public DID, a node ID or a source reference as
the private subject. Assurance can unlock eligibility under policy. It
adds no points to reputation. Consider audited multi-party vouching
where admitted. Test its uniqueness scope separately. Disclose to the
applicant what the attester learns about enrollment and service use.

### 3. Pin the mandates {#mandates}

Use the four [P076-048 references](076-federation-identity-and-network-selector/nymosium-policy-references.md#references)
in the revised root. The pack authenticates all four targets by
digest. [P105](105-swarm-genesis-founding-ceremony.md#nymosium-review)
presents their resolved contents to Guardians before signing.
The review mandate separately requires adoption and signatures over
the policy payload. No service appointment follows from a key alone.

| Reference (P076-048 r1) | Resolves to |
| --- | --- |
| `identity/continuity-policy-ref` | Admitted providers, assurance ceilings, uniqueness scope, re-binding, disputes and key rotation. |
| `nym/issuance-policy-ref` | Eligibility and issuer keys, status signers, exact surfaces, quotas, epoch, lifetimes and offline freshness bounds. For [batch issuance](#nym-pool), include permitted scopes and ceilings on items, bytes, outstanding reservations and issuance per window. |
| `nym/accountability-policy-ref` | Eligible cases, evidence floor, independent custodians, opening threshold, recipients, authorized X1 destination-proof keys, erasure and hold limits. |
| `sanction/review-policy-ref` | [P113 mandate](113-federation-accountability-policies-and-delegated-sanction-authority.md#mandate) pinning the initial signed policy, limits of delegation, competent panels, independence, confirmation, appeal, stay, expiry and protected operations. |

P112-003 encodes the [common view](076-federation-identity-and-network-selector/nymosium-policy-references.md#view)
directly from r3. Publish its expected digest with the admitted
validator independently of the candidate pack. Check both pins and
all effective role permissions against that basis. Compare the same
verified view at enrollment, after restart and on material change.

For the [P076-048 r2 candidate](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-view)
apply that check to a separate, complete r4 artifact. The four
references keep their purposes. A new pack alone cannot admit it.
On migration verify the [one-time decision and cut key](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-switch).
Both offices must verify the [same installation choice](105-swarm-genesis-founding-ceremony.md#nymosium-file)
independently. A matching view and identical policy targets
cannot repair a different raw pin. Replay NR02/04/11 with
one office missing the choice and the other holding the selected
file. Require the separate ordinary Guardian quorum and compare
raw digests across the grant authority, registry, both offices
and all fronts designated by the incoming file before startup.
In the r2 issuance target pin [one key per site](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-file)
and the complete duty map. Verify control before D1. Staging
and closure use separate signing purposes under that key.
Verify each non-Genesis r2 comparison, even at a locally skipped
position. An ordinary node may check the chain offline. An
unfilled gap defers activation. Under [F017](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-exclusion)
one lost site can be excluded for history only. Verify duties
and registry continuity separately on the successor. A complete
first set survives reconciliation on that file. Under [F016](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-evidence)
report partial rival support without reopening the established
file. A full comparison or known acceptance of a different file
suspends the chain, including dependent issuance.
No new issue can complete across incompatible installations.
Require the current grant cut at both offices, including before
ticket issue, signature, final consumption and release. A stale
office cannot continue on the strength of the old pack.
Apply [the same grant and recovery checks](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery-tests)
to both offices. A compatible staged grant keeps its identity.
An interrupted switch neither restores a retired key nor opens
another allowance. Preserve the original deadlines for remedies.
After a [late skip](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-skip)
both offices wait for a current cut covering the skip and grant.
The skip alone cannot authorize reservation or issuance.
In [both empty epoch histories](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests)
check the same elapsed interval, complete order and current
power. Neither office needs a cause or a participant record
to establish the absence of a grant.
Compare [G2 signing outcomes](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-command).
Verify the independent confirmation of each r2 entry at both
offices. Losing the reply leaves a confirmed grant intact.
An authentic contradiction suspends even without that proof.
A matching copy under a closed ID cannot displace the confirmed
entry. On registry loss check the [unchanged order](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-command)
at each fresh cut. A stale copy or an unknown stop history
cannot support a cut. New decisions require the registry.
An unresolved grant stop withholds dependent cuts despite
technical closure of the command. A missed cut cannot be signed
later. Neither a lost reply nor a missed cut refreshes credit
or extends an expiry.
In Alpha eligibility keeps the registry with a separate key
and irreversible history. Verify independent control from grant
signing through administration and recovery. Where eligibility
cannot meet that test require a separately appointed operator.
The issuer retains its own copy and reports every mismatch.
In N01 and N17 compare both arrangements. Include command timing,
reporting and restore. Keep the order, copy and reports free of
participant records. A check per act or a new readable link to
a ticket fails the comparison. Preserve the matrix and existing
separation between eligibility and issuance in both cases.
Apply the [return checks](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return-tests)
also when the same key resumes. Preserve charges and deadlines.
Resolve conflicting evidence within the existing office views.
Do not exchange private reservation histories to prove a gap.

Resolve each against authenticated, versioned bytes pinned by digest in
the active federation. Bind role, validity, revision and withdrawal rules.
Verify offline from supplied material. A partial set, unknown mandate,
rollback or mismatched digest cannot enable protected actions. Absent
policy confers no authority. A federation outside this profile can omit
the set. Alpha must demonstrate the enabled profile.

[Seed Directory](054-user-maintained-federated-seed-directory.md) may
advertise the service beside an attester. A passport or endorsement
does not transfer any of these mandates. Neither `attestation_roots[]`
nor [Guardian office](107-guardian-powers.md#identities) appoints an
identity provider, issuer or judge by implication. Keep explicit P015
issuer admission. Retain the adopted policy and authority at the time
of each act. Recheck present authority for each new effect.

**Authority prerequisite.** Under the proposed [unsealing rules](../../normative/50-constitutional-ops/en/IDENTITY-UNSEALING-BOARD.en.md)
and [case model](../../normative/50-constitutional-ops/en/UNSEAL-CASE-MODEL.en.md),
U1 defaults to a specified `requested_effect` with `requested_scope`
and `scope_granted` set to `none`. Require at least S2/E2 and two
independent roles after exclusions. A particular infrastructure incident
can separately justify `node_id` under Article X.7 at S3/E3 or above.
U2 concerns the node custodian and U3 root identity. None implies
authority to identify a participant.
Require explicit adoption for the federation and participating community,
check the act-time basis and current authority, and apply every relevant
minimum independently. A later `participant-id` disclosure requires a
distinct mandate, at least S3/E3, necessity, independent multi-role
approval, a named recipient and the [pre-disclosure stay](113-federation-accountability-policies-and-delegated-sanction-authority.md#oversight).
Civil unsealing remains outside P112.

#### Independence and its limits {#independence}

Before enrollment and again on material change, show the participant
the verified operators, purposes, common dependencies, jurisdictions,
expiry, remedies and residual risks. The [root policy set](076-federation-identity-and-network-selector.md#nymosium-policies)
pins the organizations and control boundaries. Verify these against
current independent operational evidence.

Require separate controllers for eligibility, issuance, threshold
custody and the private execution operator. The latter runs the executor
and the private projection with separate access paths. The combined
operator can recognize a subject across authorized findings. It cannot
control either office, a custodian, the case execution owner, a panel,
the selector or the finding or adjudicator key. Confine return seed
access to the isolated X1 check. Check administrative access, hosting,
logs, recovery and backups.
Suspend new dependent operations on an unresolved control change.
Preserve protected filing, review and correction.

Check every permitted quorum, including emergency and recovery subsets.
No controller or jurisdiction may obtain enough shares to open a
deposit. Check the independent confirmation and appeal reserves after
exclusions. Signed declarations alone cannot establish independence.
Disjoint controllers can still combine their views.

- Eligibility and issuance can join retained ticket data and timing.
- A custody quorum and the private executor acting together or under
  compulsion can associate a deposited nym with its participant while
  the evidence is recoverable. An issuer retaining matching data can
  also expose a link through the executor. A missing civil identity
  deposit does not eliminate these risks.
- The selector and projection together could recover names from
  positions. Even a single operator may recognize a case from the
  [combined observations](#view-exceptions) below.

#### Role and data matrix {#knowledge-matrix}

[P112-001 revision 3](112-nymosium/alpha-baseline.md#revision-3) freezes the
maximum plaintext for each role in an Alpha nym-authored act. Read
rows as separate views, including lookups, logs, exports and recovery.
The participant column means `participant-id` or an identifying key.
Handle means the private redemption handle. Act includes a recognizable
act digest. Case means a reference local to that view. No common case
key crosses views. Threshold means the result for this person's history.
Stage means the formal sanction label. Effect means the concrete
operation, scope and term proposed or imposed for a person. Seeing a
slot invalidation alone does not disclose that instruction.
**Use/context** means the exact authorized use, including the Whisper
context digest and epoch. The issuing offices also observe request
timing. The topic of an effect alone does not identify this tuple.
A role reading a signed act may see its embedded context only within
the act's existing scope and deadline. No role gains a separate query.
For independent confirmation, the Act and Use/context cells cover
only the current serious act and share one D deadline. Withhold all
prerequisite acts and their contexts. A recognizable act can reveal
its context even in redacted grounds.
The pool locator indexes a sealed return pool within one epoch.
The participant keeps the pool seed locally for one enrollment
revision. The table limits plaintext access by receiving roles.
At X1 only the original binding check may read identifying evidence.
A dispatch grant permits transient seed and locator use for one
destination check. Only the participant and X1 derive the epoch keys.
On [rebind](#return-pool) X1 may compare the two scoped `subject/ref`
values for one invocation. Its [replay record](#retention) contains
no matrix field.

| Role | Participant | `subject/ref` | Nym | Commitment | Handle | Act | Case | Threshold | Stage | Effect | Pool locator | Pool seed | Use/context |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Eligibility | E | E | – | L | L | – | – | – | – | D | T | – | L |
| Issuer | – | – | L | L | L | – | – | – | – | – | – | – | L |
| Execution custody quorum | – | – | T | T | T | T | T | – | – | – | – | – | T |
| Binding check inside executor | T | T | – | T | – | – | – | – | – | – | T | T | – |
| Return descriptor pool | – | – | – | – | – | – | – | – | – | – | L | – | – |
| Private projection | – | – | – | – | – | – | – | R | R | R | – | – | – |
| Finding reference key service | – | – | – | – | – | – | – | – | – | – | – | – | – |
| Adjudicator digest service | – | – | – | – | – | – | – | – | – | – | – | – | – |
| Effect execution | – | – | – | – | – | – | – | T | D | D | – | – | – |
| Merits panel | – | – | D | – | – | D | D | – | – | – | – | – | D |
| Originating case owner | – | – | D | – | – | D | D | – | – | – | – | – | D |
| Case execution owner | – | – | – | – | – | – | D | – | D | D | – | – | – |
| Notice routing | – | – | – | – | – | – | – | – | – | – | – | – | – |
| Appeal standing verifier | – | – | – | – | – | – | T | – | – | – | – | – | – |
| Confirmation draw | – | – | – | – | – | – | D | – | – | – | – | – | – |
| Independent confirmation | – | – | – | – | – | D | D | T | D | D | – | – | D |
| Single-finding appeal | – | – | D | – | – | D | D | – | – | – | – | – | D |
| Proportionality review | – | – | – | – | – | – | D | T | D | D | – | – | – |
| Reporter, remedy receipt | – | – | – | – | – | – | D | – | – | – | – | – | – |
| Authorized execution auditor | – | – | – | – | – | – | D | – | D | D | – | – | – |
| Public verifier | – | – | T | – | – | T | – | – | – | – | – | – | T |

- **–** means never supplied directly by this path. **T** means
  transient for one authorized operation, cleared on return, refusal
  or crash.
  Sealed bytes in custody follow the [opening cutoff](#retention).
  A [dispatch grant](#return-pool) has its own cutoff.
- **E** ends at the pinned enrollment history cutoff. **L** ends at
  the applicable operational cutoff for the field, including spent
  ticket erasure. **R** ends at the [rule and appeal cutoff](#projection).
  **D** ends at the recipient's decision, review or receipt deadline.
  At eligibility erase the effect on correction or expiry, whichever
  ends it first. An opaque replay marker may carry no effect details.
  Bind each deadline to an event, duration and outer limit before use.
  Missing limits, unknown cells and undeclared joins block activation.

Keep `local/update-ref` within the active effect's D limit.
Only the affected person, eligibility and effect execution use it
for [recovery](051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery).
It conveys no case identifier or authority.

An opaque, operation-specific target is not a `subject/ref`. Digest
services process random finding references or scoped procedural
references respectively, never an author's identity or a case ID.
The [exclusion data](#exclusions) concerns people acting in office.
Keep its separate cutoffs and prevent joins to author records.
A one-use address carries no matrix field. The [standing verifier](#notice-and-standing)
sees a local challenge only for the check. Separate these channels
from identifying access and the originating file from effect receipts.
The binding check and effect execution must have no common console
that can combine their inputs. An operator serving all originating
cases must have no access to the cumulative execution file, pool
comparison or standing verifier. Independently review support,
telemetry and restore access.

#### Access exceptions and combined observations {#view-exceptions}

| ID | Boundary | Required disclosure and check |
| --- | --- | --- |
| X1 | Executor, original binding | Only an authorized isolated check may transiently recognize the participant. It receives no nym or public act. Only this compartment may use sealed seed material to derive the dispatch locator and authenticate the reserved destination. A pending grant cannot reopen identity evidence. Routine refresh never invokes X1. N02, N07, N16. |
| X2 | Eligibility, active effect | The office knows the person, operation, scope, term and local update reference. It sees no recovery request. It receives no case or grounds. The effect may imply the stage. In a rare topic, matching timing and active handles to public status changes may identify a slot, nym and act. N07, N17. |
| V1 | Return pool | Storage links uses within an epoch. A copied seed could link locators across epochs of that revision until rotation and authenticate substitute destinations. The candidate design trusts X1. Eligibility briefly sees participant and locator together. The executor sees locator and dispatches. Together they can infer who receives notices and when. Rotation cannot undo observations. Test both views and their combination under N02, N07 and N16. |
| V2 | Panel selection | A dated combination of adjudicators can identify a case, its authoring nym and the related series. Test the projection operator against public panel records even without the selector. N16, AP06. |
| V3 | Decision and review | Confirmation implies a prerequisite. A recognizable digest or excerpt can locate the current act on Agora and reveal its signed context, subject matter and public nym. No nym is supplied directly to confirmation. D limits the panel's copy. It cannot undo public observations. A private notice goes to the affected person. Additional appeal disclosure is limited to the [previewed selection](113-federation-accountability-policies-and-delegated-sanction-authority.md#appeal-views). N08, N16, AP06, AP07, AP13. |
| V4 | Whisper reservation | Eligibility sees participant, context, epoch and reservation time. The issuer sees nym, context, epoch and redemption time. Public certificates expose the context digest. A known descriptor can identify the matter. Even alone, eligibility may identify an author if only one person reserved a source in that context and epoch. Batch requests reveal intended matters together before publication, including unused entries. Reservations alone prove no publication. N02, N17, optional NB07. |

Only X1 and X2 permit internal recognition for execution under the [unsealing
rules](../../normative/50-constitutional-ops/en/IDENTITY-UNSEALING-BOARD.en.md).
The V rows describe risks and controls. They grant no lookup rights.
Pin both tables and the [time bounds](112-nymosium/alpha-baseline.md#clocks)
together. Use them for Genesis, pre-enrollment disclosure and tests.
Check each role, each controller's combined access and publicly
available records. Never promise anonymity from an empty cell.

**Proposed rows for [P112-001 r4](112-nymosium/alpha-baseline.md#revision-4) only.**
Keep all 273 direct cells. Compare [derived state and clocks](112-nymosium/alpha-baseline.md#r4-accounting)
separately. Keep the table above for r3 and historical acts.

| ID | Boundary | Required disclosure and check |
| --- | --- | --- |
| V4 extension | First credit, reservation, settlement and local preparation | An opening zero covers non-users too. A wait can suggest recent enrollment or a gap. A private balance, work refusal, occupied position, repeated stop or local opening fact can narrow interest without publication. Test each authorized view, recovery and combined access under [IQ02–04, IQ07 and N17](112-nymosium/alpha-baseline.md#r4-tests). |
| V5 | Public closure | Timing and absence of a final can suggest a late obligation or failure even with unchanged maps. Compare loss of a pending request, lost proof and loss in transport under [SC06–07 and N17](112-nymosium/alpha-baseline.md#r4-closure). Neither a gap nor a set bit supplies grounds. |

### 4. Issue without a standing public link {#issuance}

The following is a candidate exchange for independent review. Enforce
the [control boundaries](#independence) with purpose-specific keys.
Prepare one item locally for the on-demand path.
Each item has a separate commitment, ticket, opening, reply key and
status slot. Apply quotas to the whole subject before making reservations.

1. **Prepare.** Generate a random nym in [S026](../60-solutions/026-pseudonym-vault-and-key-roles/026-pseudonym-vault-and-key-roles.md).
   Review disclosure, opening conditions and deadlines. Commit to the
   nym's public descriptor and exact use with fresh secret randomness.
   Sign the commitment, federation, issuer, policy digest, operation,
   one-use redemption reply key, nonce and deadline with the participant
   key. Include the digest of a fresh [seed envelope](#return-pool)
   and the enrollment revision in that signature. Only eligibility
   receives this identifying request. Authenticate the clear use and
   the same commitment together for eligibility. Keep that outer request
   out of the evidence for X1.
2. **Qualify.** Verify that signature, membership, attestation, current
   effects and quota. Reserve one entitlement. After checking the
   participant signature, issue a signed assertion of valid consent and
   entitlement for this commitment and use. Bind a randomized, sealed
   binding addressed only to the private executor. It carries the
   signed commitment, enrollment proof at issuance and eligibility
   decision bound to the commitment, including the authenticated seed
   envelope. X1 checks the signed commitment without its opening,
   exact context or any deterministic digest of the use.
   The continuity authority signs the enrollment proof, binding
   participant key possession to a separately sealed `subject/ref`
   for that federation and purpose. X1 verifies that binding against
   the participant who signed the commitment at the original check.
   The sealed binding must survive erasure of the live ticket index
   within the authorized window. It confers no right to execute.
   Exclude the participant signature, key, attestation and stable subject
   from the assertion and ticket. Sign a single-use ticket binding the
   assertion and sealed binding digests, commitment, scope, issuer,
   unpredictable private handle, redemption reply key and expiry.
   Retain only the permitted private decision evidence.
3. **Redeem.** Present the ticket, nym, commitment opening and proof of
   nym-key possession covering the ticket, fresh issuer challenge and
   reply key to Nymosium. Verify them together. Reject an opening for
   a different use than the exact tuple on the authorized ticket.
   Use an independently authorized, ephemeral return path. Neither the
   request nor its reply, bootstrap, routing or trace metadata may repeat
   the participant identity or first exchange identifiers outside the
   private ticket protocol.
4. **Bind evidence.** Prepare one exact signed certificate under a release
   fence. Seal the ticket, eligibility assertion, sealed binding,
   commitment opening, nym possession proof and certificate digest for
   the execution quorum. Require durable authenticated custody receipts
   for the exact evidence and its protected locator before release.
   Any separately authorized identifying deposit uses different contents,
   keys, quorum and locator. Never put participant-signed requests or
   identifying material in the execution quorum's plaintext. A missing
   execution chain or mismatched digest blocks release.
5. **Commit once.** Serialize final ticket consumption against current
   membership, attestation, policy and withdrawal at one logical
   eligibility authority. Present only the private handle and a fresh
   opaque reservation to eligibility.
   Never send the public certificate digest back. Freeze one issuer
   result, status slot and deposit association per redemption. Sample
   unused slots randomly across the permitted status space. Never
   reserve a range for one applicant. Publish status covering the
   result before returning it. Resume by exact reservation after a
   lost response. Recheck eligibility before release.
   Failed or ambiguous commits issue no second result.
6. **Present.** The certificate covers the nym, admitted issuer, profile,
   exact use, activation, expiry and independent status identifier. A fresh
   proof binds the candidate, action, audience and nonce. For Agora use
   P035's unsigned projection excluding the nested scoped claim values,
   then sign the complete envelope. Never use a private handle as a slot.
   No participant, continuity reference, private handle, bundle label,
   opening reference or case identifier accompanies a public nym.

Multiple counters share one quota, redemption and status history. Start
with two front ends and one durable serialization point. An isolated
counter cannot spend a ticket, renew a lease or mint fresh status from
stale state. The public service and Seed Directory may share deployment
only within the documented trust model. Two processes under one operator
do not establish independent custody.

**Proof boundary.** Only the isolated binding check inside the executor
opens `sealed/binding` to verify the participant signature and enrollment
proof. Require independent authority for that one check. Resolve the
entitlement there. Pass only a scoped opaque target to effect execution.
Never return the identifying proof to a caller.
Custody checks the sealed binding digest against the ticket and verifies
the commitment opening and nym proof against the exact authorized use
and act. Custody authenticates the ticket commitment in the instruction.
X1 matches it to the signed commitment inside the seal. Reject any
substitution. Keep the public tuple out of X1 instructions.
For each authorized act, issue a fresh `execution/instruction` bound
to that evidence, purpose, recipient, permitted operation and decision
revision. Use an opaque single-use reference. Custody binds the act to
the reference. The executor verifies the signed authorization, scope
and matching binding before use. Send no nym, public act digest, case
narrative or public certificate to the executor.

An exact retry can read the original receipt with its current disposition.
It cannot reapply a corrected effect. A different act under the
same certificate needs a separate decision and instruction. Neither
office receives the complete binding. Test [indirect inference](#view-exceptions)
separately. P112-003 must verify isolation after live erasure and
refuse a substituted binding or target. Stop before Schema Gate if
that proof is missing.

### 5. Check every new effect {#admission}

Check before sending, at the service that makes a publication visible
and at the receiving consumer before new influence, including aggregation.
The receiver uses local trust and bounded supplied proof. Intersect
verified evidence with current policy, existing topic ACLs, grants and
consent. A routing hop need not open private payloads. Validate outer
bytes before spending the presentation nonce. Preserve exact replay of
an earlier receipt without performing another effect.

Keep two short-lived, private indexes for active withdrawal. Eligibility
knows subject → live handles. The issuer knows handle → certificate
status slot. A restriction blocks unused tickets and further use of affected
handles at the owner, including those for other participant keys.

Send eligibility only an authenticated, revision-bound instruction
for its local entitlement with operation, scope and effective interval.
Use a distinct opaque update reference for correction, expiry and
protected recovery from an active refusal.
It must recognize the participant to apply the limit across keys.
Do not send a case, nym, grounds, threshold result, stage label or
review history. Enforce the [matrix cutoff](#knowledge-matrix).
Deliver notices and verify appeals on [separate paths](#notice-and-standing).

Loss of required attestation suspends the dependent use without a
finding of fault or deletion of earlier decisions. Carry signed, ordered
invalidations to the issuer. Refuse refresh on a gap. Publish
scoped cumulative status without subject grouping or reasons. No per-nym
query back to the issuer is required.

The receiving host verifies snapshot bytes, signer mandate, federation,
profile, epoch, coverage, revision and expiry before passing evidence
to P081. Preserve P015's stable scope locator. Bind the exact snapshot
digest in the private verification result. Persist the highest accepted
revision and digest across restart and restore. Reject rollback,
same-revision conflicts, partial coverage and future evidence outside
the clock bound. Refuse an operation with a revoked slot.
Unknown, stale or unavailable status defers the protected effect with a
bounded retry. No permissive fallback or negative reputation follows.

Freeze a maximum withdrawal delay per surface. A snapshot expires no
later than its underlying eligibility lease or any required attestation
or mandate, even after re-signing or replication. Count from the
authoritative restriction commit, including propagation and clock
uncertainty. Stop if freshness cannot be established throughout the
chain. For a test lease ending at T, with zero
skew, a disconnected reader may still accept at T−1, must defer at T
and must refuse immediately upon a verified revocation. Test nonzero
clock uncertainty conservatively at both ends. Never promise instant
offline withdrawal.

Prefer short credentials and refusal to renew for ordinary restrictions
when every outstanding ticket and certificate expires within the signed
withdrawal bound. Deliver instructions to eligibility on the same
fixed cadence as status releases, including empty rounds. Use common
cohorts and bounded batches. Never emit an individual timing signal
for an urgent case. Pin cadence, cohort, clock allowance and maximum
delay together. Charge all waiting to the original withdrawal bound.
Gate redemption and renewal on current clearance. Eligibility blocks
covered use as soon as the instruction applies. If a scheduled round
cannot meet the bound, suspend the affected surface before the bound
and require fresh evidence to resume. Never group a person's slots
publicly. Test urgent revocation in a sparse topic against the
[combined eligibility and public view](#view-exceptions). Padding
alone cannot hide changes to known slots. See [status list monitoring](https://www.w3.org/TR/vc-bitstring-status-list/#monitoring-status-lists).

For Whisper, preserve one effective source per admitted authority,
profile, context and epoch across devices, counters and re-enrollment.
In Alpha, eligibility reserves that slot privately. The issuer maintains
the source under an opaque entitlement specific to that logical issuer,
federation, profile, context and epoch. Never reuse the entitlement
across those boundaries or derive it from the continuity reference.
Renewal within a binding preserves one source across counters.
Only the issuer checks the prior certificate on renewal or reset.
Eligibility receives no public nym, certificate or source digest.
Apply the stricter of P112 and P015 limits. Alpha requires reset
revocation and collection-lease drain before replacement. The
[research profile](#epoch-secret) admits no same-epoch successor.
A contribution can outlive certificate expiry. In Alpha retain the
private entitlement-to-source withdrawal path through the last
possible influence in that epoch.
Keep submission status separate from source status. A bar on new
submissions alone leaves an otherwise valid contribution in the count.
In Alpha only an authorized withdrawal ends that contribution early.
Both [late-binding experiments](#influence-lease) are outside this profile.
Preserve historical receipts and retraction paths without repeating
a first emission.

### 6. Enforce a remedy for one act and repair its effects {#accountability}

1. Preserve the signed act and its verified publication-time evidence.
   Keep the [signal invariants](../20-memos/reputation-signal-v1-invariants.md).
   A nym may receive `community/*` or applicable `incident/*` signals.
   Contract and procedural signals require their own stable subjects.
   Infrastructure incidents stay with the node. Opinions about resources,
   poor scores and reports alone never trigger attribution or punishment.
2. Start with local blocking, filtering, consent withdrawal or
   nym-local moderation. A documented severe event or independently
   supported pattern can start P051 review. A truth dispute, downvotes
   or a complaint by the person discussed cannot alone justify opening.
   Route suspected retaliation or misuse to independent oversight.
   For each act require evidence, necessity, proportionality, conflict
   checks, quorum, exact act and certificate digest, purpose, permitted
   effect, recipient and deadline. Check signatures, ticket, commitment,
   possession proof, act, historical mandates and time inside custody.
   Release the sealed binding with the authorized instruction only
   to the private executor. Recording a qualifying finding and applying
   a resulting restriction require separate authority. A threshold
   result alone cannot authorize either operation.
   Send the observed effect receipt only to the designated case
   execution owner and authorized oversight under [P051](051-swarm-membership-and-reputation-bootstrap.md#private-execution).
   No list of nyms, stable handle or participant identity goes to a
   panel. Do not query arbitrary pairs for equality. Reuse of a public
   certificate can already link its public acts, even when each use of
   the evidence needs separate approval. Explain this before signing.
3. Record one adjudicated event per original act, domain and decision
   lineage. Retries, multiple relays and multiple nyms cannot multiply
   it. The merits panel sees one act and decides its merits without
   learning whether its finding qualifies for a cumulative effect.
   Evaluate the prescribed rule privately. Pass an authorized consequence
   to the executor. Recompute from eligible findings on re-enrollment.
   Never copy scores into every alias or create a fifth public reputation
   subject. Positive portability needs explicit policy and consent.
   Revoking a grant or changing a key cannot erase an active restriction.
4. Apply only signed, authorized effects through [P018](018-layered-capability-limited-participant-restrictions.md).
   For each affected participant bind source, decision revision, scope,
   intensity, expiry and review. Require an observed receipt for each
   effect. Narrow operations and limits before considering scoped
   federation exclusion. Keep private reasons, filing, review, basic
   communication and the protected minimum reachable independently
   of current issuance. A valid restriction never grants contact consent.
5. For Alpha require independent confirmation before a severe sanction.
   A separately authorized urgent hold has a hard end. Silence or missing
   quorum never confirms or extends it. Preserve P051 notice, independent
   appeal, recusal, stay rules and blocked-review escalation. A reversal
   or mistaken merge appends a correction, recomputes all affected
   projections, obtains receipts and offers fresh issuance. Never revive
   a revoked certificate, remove unrelated limits or require the original
   nym to appeal. Challenge binding and merits independently using
   private proof of standing. The reporter can verify a remedy for
   their own report under the [P113 view rules](113-federation-accountability-policies-and-delegated-sanction-authority.md#appeal-views).
   No threshold result, stage or duration appears in that receipt.
   A different review mode requires separate adoption.

**Several lesser incidents.** Consider two acts under different nyms.
Each must independently qualify for private execution. Only then may the
private projection combine upheld findings for the same private
subject within the authorized domain and time window. A suspicion of
recurrence never authorizes a search for other nyms. If either finding
is overturned, recompute any escalation that depended on it and withdraw
unsupported effects. Unresolved acts stay nym-local.

#### Deliver notice and prove standing {#notice-and-standing}

Reuse [P051 protected actions](051-swarm-membership-and-reputation-bootstrap.md#private-case-projections),
S026 for local keys, S023 for sealed delivery and
[S039](../60-solutions/039-notifications/039-notifications.md) for a
generic local prompt. Keep three decisions separate.

1. **Initial service.** Use the [sealed pool](#return-pool).
   Require a previously authorized target. Sending notice cannot
   open evidence or resolve a nym. Before encryption the owner verifies
   X1's signature on `destination/proof` against the authorized X1 key,
   its own fresh `dispatch/nonce`, audience, destination and expiry.
   Neither a pool receipt nor eligibility approval suffices. Send cumulative
   decisions separately from the originating case.
2. **Deliver privately.** The owner authenticates the destination and
   encrypts the signed notice end to end to that return key. Put the
   local case reference, reasons, deadlines and private reply challenge
   inside. Routing receives only an opaque envelope and one-use address.
   Protect pickup and acknowledgments similarly. Bind retries to the
   same dispatch. Never share a descriptor between cases. Account for
   timing, size and transport metadata in [N02 and N07](#acceptance).
   Start the appeal clock only after verifying a receipt under the
   attested possession key over the dispatch nonce, notice digest and
   a fresh receipt challenge inside the ciphertext. Separate receipt
   from appeal authorization. Missing or exhausted routes require
   independent escalation and keep filing open.
   For J, authenticate [endpoint acceptance](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#notice-proof)
   of a complete finding notice under a distinct proof purpose.
   For I2 require its verified commit before the act decided at
   the current T.
   It cannot answer the encrypted receipt challenge or establish
   standing or access.
3. **Verify standing.** A P051 verifier independent of eligibility,
   case owners and deciding panels checks a one-use proof of possession
   against the attested destination and a fresh challenge bound to
   the local case, action, audience, revision and expiry. Verify
   the mapping to the dispatch independently of caller input.
   Consume it once, retaining only a bounded opaque replay marker. Give
   the panel only the standing decision for this filing.
   Envelope possession, a delivery receipt or a renewed key alone
   cannot authorize an appeal.

For U1 verify [one logical request in separate views](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#authority).
A procedural dispatch has its own mandate. Neither a later merits
vote nor the obligation to notify can authorize it retroactively.
For roster challenges bind a fresh U1 approval to each new attempt
and roster revision. An exact replay adds no attempt. The [P051
service procedure](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#service-checks) permits independent review
of failures without reusing a descriptor or extending X1. No actor
takes the person's place for a finding receipt or appeal. Keep
issuance and scheduled return pool refresh independent of service.

**Replies after initial service.** While control of the authorized
destination can still be checked, provide a separate standing exchange
with the first delivery. Never make the person file immediately.
Use [P051's continuation procedure](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#continuation). The verifier
attests control of a fresh case-only key held by the appellant in S026.
Bind that proof to this decision and audience within D. Verify it
on a fresh challenge at filing. For each reply require independent
proof of control of a new single-use destination before encryption.
Only the sender gets that dispatch proof. Give the panel only the
standing result. Clear the verifier's view on return. No server
directory or persistent link between proceedings. Do not retain X1
proofs, require a live sanction or reopen a binding for these replies.

After key loss invalidate old return material. Use the same scheduled
refresh as any other continuity check and [rebind](#return-pool)
pending delivery only under still-live authority. Require a fresh
destination, notice and challenge.
Never forward or re-encrypt an old envelope for a new key.
Reissue cannot shorten an existing deadline. On uncertain
continuity preserve filing and independent review without release.

#### Refresh the return pool {#return-pool}

| Step | Required boundary |
| --- | --- |
| Prepare | The participant generates a random pool seed in S026 for each enrollment revision. Both the participant at refresh and X1 at dispatch compute `KDF(seed, federation, "return-pool", enrollment/revision, epoch)`. Never derive from `subject/ref`. For each issuance seal the seed and its scope afresh to X1 inside `sealed/binding`. Seal fresh one-use addresses, encryption and verification keys and expiry separately to the pool. Use distinct key purposes. |
| Authenticate | For each descriptor the participant authenticates the locator, batch revision, one-use address, encryption and possession keys and expiry together. Derive the authentication key with the same scoped KDF inputs as the locator but a distinct `"return-destination"` label. Seal this tag with the descriptor. |
| Refresh | Submit through eligibility at enrollment and on the same fixed schedule for everyone. Every continuity reconfirmation replaces the batch at the next scheduled release, including ordinary reconfirmation. Coalesce pending updates. No extra recovery or low-water request. The refresh itself must not distinguish the reason for reconfirmation. No publishing certificate required. |
| Admit | Eligibility checks control and binds the exact ciphertext to the entitlement, supplied locator, epoch, batch revision and expiry. It never learns the seed or addresses. Clear the locator on return. Forward fixed-size authenticated envelopes in shuffled rounds without participant signatures, identifiers, `subject/ref`, enrollment revision, request times or recovery flags. |
| Store | Index by the supplied locator. Reset batch revisions each epoch. No seed, derivation interface, participant lookup, cross-epoch index, identifying refresh log or per-use callback. Expire the locator, batch and recoverable copies at L. |
| Use | Check current dispatch authority and look up the audience and nonce at X1 before reserving. On first use X1 checks the signed seed binding and revision, derives the current locator and authorizes one reservation. The pool atomically reserves one descriptor and returns it with its tag only to X1. X1 independently derives the destination key and verifies the tag, scope, current epoch, batch revision, expiry and single use. No eligibility query. |
| Attest | Only on success may X1 sign the exact address, both keys, expiry, audience and owner-supplied `dispatch/nonce`. Atomically record the [replay decision](#retention) before releasing the proof. Only an authorized exact retry may recover the same proof. Refuse a different dispatch for that destination or a different destination for that dispatch, including after restart. Give the owner only the one-use destination and X1 proof. Omit locator, tag, enrollment and batch metadata. Erase transient inputs on every exit. |
| Pending dispatch | At X1, seal a grant to the same compartment for one authorized pending notice. Bind an opaque target, dispatch nonce, purpose, audience, seed and enrollment revision, authority revision and expiry. Exclude identifying proof, case ID and act. Require current authority on use. Only X1 may reopen it for this dispatch in the then-current epoch. Consume on reservation, deduplicate retries and destroy it on use, invalidation or expiry. |
| Rebind | Every continuity check returns a short-lived proof sealed to X1. The [continuity authority](#continuity) signs its `subject/ref`, federation, purpose, fresh seed envelope, new enrollment revision and one-use verification key together. For the authorized pending notice X1 compares that reference with the separately sealed `subject/ref` in the original `sealed/binding` enrollment proof. Require exact equality under the same authority, federation and purpose. Select the original proof from the authorized binding digest independently of eligibility. An eligibility entitlement ID cannot establish continuity. |
| Activate | X1 verifies possession of the attested one-use key against the [protected challenge](051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery) without reopening participant identifiers. Require both checks before accepting a new seed. Rotate it on every enrollment revision. Fence old batches and grants before activating replacements. Repeat destination verification. No challenge or reference establishes standing. |
| Refuse | On a missing match, wrong locator, superseded batch or failed proof withhold encryption and receipt. Preserve filing, escalate independently and retry only with fresh authority. No fallback address. No restart can revive a destination. |

P112-003 must review both KDF purposes, substitution resistance,
single-use enforcement, the independent reference comparison and grant
isolation before Schema Gate.
Compare a chain or tree exposing only epoch keys within the binding's
validity. Require evidence that neither grants nor restored copies
can extend that range before narrowing [V1](#view-exceptions).

#### Limit the private projection {#projection}

The operator can correlate eligible findings for one private subject
within a rule. Restrict that ability even after a finding is upheld.
Keep original finding references, acts and rosters with the case owners.
The projection uses a scoped opaque subject key, keyed digests of
opaque finding references, the [exclusion data](#exclusions) and the
time, validity and revision facts needed for the rule. Keep raw case
IDs, nyms, participant keys, narratives and public act hashes out.

Keep the digest key under separate custody. Bind digest operations to
the federation, purpose, rule family and an authorized finding or
correction. Never expose a general lookup or equality service. Reuse
the same scoped reference on retry. Rotate keys without losing a
correction or counting a finding twice. No operation translates a
digest back into a case or its owner.

Remove a finding from counting when its rule window closes. Erase
its projection entry after that window plus the mandatory appeal
period. Pin the cutoff at admission. When confirmed notice is delayed
or review is pending, preserve only the separately authorized evidence
for that case through a bounded review term. It cannot extend the
counting window or repopulate the projection. Require a private proof
for correction of every dependent measure, including after erasure.
End a measure whose basis can no longer be defended.

For J test [prior warning](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#notice-proof)
against the act decided at the current T only. At three or more
findings apply [J's I2 checks](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting)
under the [F-06 review](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#retention-review).
The warning commit expires with the warned finding. The protected
Threshold/Stage marker uses the original erasure schedule of the
finding that reserved I2. Erase it at T + 44 days. Even at zero
count keep the flag and protected expiry for that scope until
then. Retain no invalidated inputs, readable finding link or
history of count changes for this purpose. Never renew the marker.
It can only prevent a second I2 reservation.

P112-003 must show that an isolated comparison can use A transiently
without directly revealing its value to the projection operator,
storing it or permitting probes with other times. Apply the same
limits on correction, replay and restore. The outcome can still
[reveal an interval](#time-inference).

For J authorize the [decision witness](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#correction)
separately under [the proposed correction rule](../../normative/50-constitutional-ops/en/PROCEDURAL-REPUTATION-SPEC.en.md#decision-witness).
It carries no matrix field. Consume the scoped finding digest only
inside the isolated check. Keep neither that digest nor the threshold
result in the witness. Effect execution alone checks validity transiently.
A matching service for arbitrary callers is inadmissible.

#### Exclude prior adjudicators without consulting case owners {#exclusions}

At each qualifying finding, including the current act, the case owner
attests the complete deciding roster and its revision. Supply the
projection with a set of keyed digests for the people who decided
the finding. Use the same handoff for every finding, independent of
its contribution to a later decision. Bind completeness to the finding,
revision and applicable roster. Keep the names and the attestation
containing them at origin. A retry replaces no roster. An authorized
correction supersedes the corresponding inputs and invalidates dependent
screening results.

Use a procedural person reference stable across seats, nodes and key
changes. Scope comparability to federation, purpose, review pool and
key version. Keep this key under independent custody, separate from
the finding reference key. Prepare the complete candidate pool under
all required live key versions at roster publication or rotation.
No digest service accepts a draw-specific query about a person or case.

| Role | Authorized data for one frozen draw |
| --- | --- |
| Independent selector | Retain the sole position-to-person map. Assign fresh, randomly ordered opaque positions including reserves. Bind the complete roster and order before screening. No public ordering, names or stable seat numbers in the input. |
| Private projection | Receive only keyed digests at those positions for the required versions. Compare against the union of contributing sets and the current set. Return one eligibility mask and proof of complete screening bound to this draw, revision and ordered input. No individual matches, counts per finding or reasons. |
| Selector on return | Verify coverage, binding and freshness before mapping the mask to candidates. Reuse the frozen input on retry. Any authorized new draw requires fresh positions. Apply the same exclusions to replacements and reserves. |

The selector orders protected entries without reading their digests.
Restore the prescribed draw order after screening. Reapply the
[P113 draw rules](113-federation-accountability-policies-and-delegated-sanction-authority.md#appeal-views)
after restart. Never ask an owner which cases to check. Prevent any
one controller from joining digests to the position map, including
through administration or recovery.

At the prerequisite decision preserve a separate authorized union
without per-finding links. Its [outer cutoff](113-federation-accountability-policies-and-delegated-sanction-authority.md#confirmation-clock)
covers the act window plus confirmation time C. Erase it at cutoff
or earlier invalidation. It cannot extend counting or the lifetime
of a finding. Only the screening proof for the frozen draw and
appeal reserve can support later review under its own deadline.
Without complete, current exclusions, withhold quarantine.
The set size, overlap pattern and date may fingerprint a case even
with opaque positions. Keep exact times and sets inside the protected
computation. Test observable timing, storage and public panel records
under [AP06](113-federation-accountability-policies-and-delegated-sanction-authority.md#draw-views).
A recoverable case link blocks qualification.

### 7. Make forgetting enforceable {#retention}

| Clock | What survives and why |
| --- | --- |
| Whisper use/context | Erase precise timing with the request. Keep only the minimum scoped joins for active reservations, uniqueness and withdrawal under [L](112-nymosium/alpha-baseline.md#clocks). No participant history of intended matters. |
| Operational lifetime | Erase spent requests and return keys at the published bound. Keep live handle joins only through outstanding use and withdrawal. Bound replay tombstones and source slots separately. |
| [Optional local nym pool](#nym-pool) | Remove expired, revoked or superseded entries from selection immediately. Close the local plan at its pinned cutoff. Preserve required predecessor, authorship, correction and custody material under its own deadlines. Erase other unused keys through S026. Keep restored stock unavailable unless independent evidence covers assignments since the backup as well as current authority and status. |
| Notice and standing | Expire the [sealed return pool](#return-pool) and its locator at the operational cutoff. Limit each sealed grant to the earliest of its own deadline, notice, mandate and original evidence expiry. Bound pending dispatch, acknowledgment and replay records independently. Never reuse consumed or invalidated destinations after restore. Preserve filing when delivery fails. Bound the appellant's proof, revocation and opaque replay markers by the original decision D or earlier purpose end. The verifier retains no cleartext case reference beyond T. |
| X1 rebind | Open only the original reference component for an independently authorized comparison within the original opening window. Never copy it to a grant or replay record. Clear both references at T. Missing, expired or disputed evidence requires independent review. |
| X1 replay | Bind a keyed digest of the one-use address and keys to the audience and dispatch nonce. Seal the proof for exact retries. Exclude batch metadata from the digest. End retries and erase the proof on invalidation or expiry of the dispatch or destination, whichever comes first. Retain only the spent marker until the later of the original dispatch and destination expiry times. No retry extends either cutoff. |
| Complaint and opening window | Keep the sealed execution chain, private proof and protected locator only to a declared cutoff after last possible use. Any separately permitted identifying deposit has its own cutoff. An authorized hold committed before cutoff may preserve that case alone up to a fixed outer limit. |
| Rule and appeal window | Apply the [projection cutoff](#projection) to finding and roster digests, warning commits, [reservation markers](#reservation-erasure), indexes and recoverable copies. Enforce the separate [exclusion cutoff](#exclusions) on any decision-specific union. Verify erasure after restore. |
| Decision and appeal lifetime | Retain minimal private continuity, source and correction facts for pending cases, enforcement, appeal and review. No automatic extension on lookup, retry or re-enrollment. |

A case file retention class does not extend an opening right. Holds
cannot propagate to other acts, evidence classes or keys in a batch.
Before cutoff, isolate any necessary proof for the held act under
its own authority and deadline. Never preserve a reusable certificate
opening for that purpose. If isolation is impossible, refuse the hold.
Use half-open windows. At cutoff destroy the relevant decryption
material, including recoverable copies, and expire identifying indexes.
An expired opening returns unavailable even after a restore. Decide
retention before issuance so a timely complaint can be heard and the
subject can contest a decision. If required evidence cannot survive
that process, do not impose or continue an unsupported restriction.
A properly evidenced existing decision can outlast the issuance link.
Once every link is gone, a new retrospective attribution is impossible.

## Trade-offs

A single council with a persistent map would simplify withdrawal but
would expose every author on compromise. Issuance with no retained
evidence would prevent late attribution. Split issuance with bounded
custody adds coordination and makes some writes unavailable during
outages. It limits routine disclosure under explicit assumptions.

The ticket design assumes independent operators. Collusion, retained
transport metadata, rare contexts, timing and simultaneous withdrawals
can still correlate activity. A dishonest issuer may also mint unsupported
certificates. Require auditable reconciliation of issued slots against
redeemed reservations, incident suspension and independent review.
Refuse attribution on a missing chain. This design makes no
zero-knowledge, traffic anonymity or global erasure claim.

J accepts residual timing inference. Given known warning commits,
an I2 result may bound the current act's publication time A. A
successful I3 check implies `R + 24 h ≤ A < R + 30 days`. In a
sparse topic those bounds can single out a public act. Failure
alone need not identify which condition failed. Review actual
combined observations under [N02/N08](#time-inference). This
risk creates no permission to look up acts, obtain timestamps
or weaken the separate panel publication safeguards.

## Failure Modes and Mitigations

| Failure | Required outcome |
| --- | --- |
| Two counters race or a crash loses the acknowledgment | Recover one frozen decision or block pending reconciliation. Keep a quota reservation while an effect remains possible. |
| An optional certificate refill stalls or a batch outlives its authority | Reconcile individual outcomes within the pinned budget. At cutoff stop retries and quarantine unresolved slots for the rest of their scope. No automatic refund, replacement or extension of private retention. |
| A participant changes keys during a case | Resolve the private entitlement at issuance, apply present restrictions to all confirmed bindings and preserve access to appeal. |
| An issuer loses its status history or a reader restores an old backup | Require a trusted current checkpoint before protected use. Never reconstruct eligibility from a certificate alone. |
| An opening is contested, incomplete or expired | Block new execution on an unresolved binding. For a live measure apply the adopted stay rule and end any effect that loses required support. An objection to disclosure stays that release separately. |
| An execution operator also controls a custodian or can query the digest key without a case | Refuse activation or suspend affected operations. Preserve independent reporting and appeal. |
| The draw lacks one authenticated roster, a key version or valid exclusion evidence | Withhold quarantine. Do not query prior owners to reconstruct the set. |
| A return descriptor is stale, substituted or exhausted, or the locator is wrong | Refuse before encryption. Preserve filing, escalate independently and offer protected recovery. No fallback address, confirmed receipt, appeal clock or automatic consequence based on missing notice. |
| A review panel stalls or a notice is undelivered | Preserve appeal rights, expire provisional effects on time and surface an actionable escalation. |


## Open Questions

1. Which independently reviewed commitment, threshold custody and deletion
   profiles fit the P104 key families, operator separation and byte budgets?
   Freeze test vectors and a threat model before Schema Gate. Do not design
   a custom cryptographic primitive here.
2. Which bodies can meet the [disclosure process](../../normative/50-constitutional-ops/en/ABUSE-DISCLOSURE-PROTOCOL.en.md)
   and supply independent appeals in each adopting jurisdiction?
   Apply the [domain distinction](../../normative/50-constitutional-ops/en/PROCEDURAL-REPUTATION-SPEC.en.md)
   in both languages. Absence of the required mandate blocks the operation.
3. How short should a return pool epoch be? Shorter epochs reduce linkage by
   storage. A copied seed spans the revision. Refresh cadence sets the
   traffic cost separately. At one hour per epoch and five minutes per
   round, each connected participant sends 12 envelopes per hour.
   Measure both costs under N02 before choosing live values.
   See the [enrollment-only alternative](#return-alternative) for the
   effect of skipping refresh on service and privacy.
4. What numeric lease, complaint, evidence, appeal and continuity windows
   meet the first federation's needs? Pin them before qualification.
   The [fixture clocks](112-nymosium/alpha-baseline.md#clocks) apply
   only to synthetic cases.
   No unset deadline means unlimited retention or access.

## Implementation Recommendations {#reuse}

**Whisper · 2027-01-01.** The [joint design decision](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#decision)
accepts the comparison against P112-001 r3. The matrix, access
limits and deadlines remain unchanged.
[DOK-01 r1](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#privacy)
maps the new family's stable policy to the profile scope of N06.
Before shared formats are fixed, compare all affected cells,
clocks and combined views against P112-001 r3. Repeat N17 for
a rare context over two epochs, including unused reservations.
Check the one-source assurance in EC07–08. ADC-015 requires
N + 1 on the whole set even in the original epoch. Test equal
totals with and without the author. A different eligibility
time solely from that change fails. Check actual inference from
the threshold crossing and scope-wide result in a small cohort,
including under joint control.
No proof about the author's reservation, succession view or
longer L is needed. DOK-07 must still prove withdrawal and
collection-lease drain before replacement.
Use EC02–04 and EC07–08 for the Whisper parts of P112-003/005/006.
The design input precedes shared formats. P015-014 issuer vectors
follow P112-003 and precede P112-005. Full P015-012 qualification
is a separate result.

**DOK-05/06 · Proposed profile.** Keep the DOK-01 comparison
above as a control. Repeat it with the [r4 extensions](112-nymosium/alpha-baseline.md#r4-tests)
on the same histories. In B1a model the exclusion and correction
order, private erasure and remaining aggregates. For N02, N06
and N10 run the [IQ02 enrollment histories](015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#credit-tests).
The fresh participant completes N02 in the first eligible epoch.
Opening q requires a continuous binding from before that opening.
First enrollment, return after a gap and re-enrollment after loss
of the total wait until at least the next epoch. Preserve private
reporting and withdrawal. Compare the three deferrals under N17.
In B1 require the reviewed view and clocks before fixing formats.
Test P112-004 and P112-005 separately for stale state across
both issuer fronts.
P112-006 and P081-022 consume the signed result only. Recheck
selective delays, operator overlap and actual erasure before release.

| Reuse first | Minimum new work |
| --- | --- |
| [P059](059-participant-and-nym-key-role-derivation.md), S026, [P104](104-post-quantum-cryptographic-migration.md) and [P032](032-key-delegation-passports.md#shared-verification-operations) | Use the vault, purpose-separated descriptors and bounded verification. Add versioned signing domains for each statement, negative vectors and independent custody. Never reuse the participant recovery key for case opening. |
| P015 `node:nym-core`, `node:nym-issuer-service` | Reuse policy, activation, prepared replies, private storage and erasure. Introduce a distinct exchange profile. The existing private participant map cannot be copied to the redemption office. |
| [S023](../60-solutions/023-artifact-delivery/023-artifact-delivery.md) and [P076 bootstrap](076-limited-messaging-grants-decision.md#related-whisper-authoring-bootstrap) | Reuse transport, idempotency, exact grants and sealed delivery. Meet P015-013 before a new inner revision. Explicitly authorize each new family and ephemeral reply. No implicit v4 or Messaging grant. |
| [S043](../60-solutions/043-horizontal-protocol-primitives/043-horizontal-protocol-primitives.md), [P035](035-agora-topic-addressed-record-relay.md) and [P041](041-agora-ingest-attestation.md) | Reuse `scoped-claim-runtime`, nonce storage, envelope validation and issuer status verification. Add a host-verified current status input with a separate admission adapter. Preserve historical verification. |
| P051 `membership-policy-core`, `responsibility-core` and `responsibility-service` | Extend existing policy evaluation, mandates, fact journal and effect outbox. Reuse P018 source-addressed correction, [S039](../60-solutions/039-notifications/039-notifications.md) notices and [P098](098-alpha-ui.md) protected actions. Send status to peers. Keep private case files with their owner. |

**Custody review.** Reuse P104's approved envelope and key lifetimes.
Evaluate established secret sharing such as Shamir only as a candidate.
A [KEM](https://csrc.nist.gov/pubs/fips/203/final) establishes a secret.
Protect each share with authenticated encryption bound to purpose,
recipient, version, deposit and expiry. Review invalid shares, recovery,
key rotation, reconstruction locations and erasure of recoverable
copies, including historical wrapping keys. Reject a design that
recovers a quorum from an expired backup. See [NIST SP 800-88r2](https://csrc.nist.gov/pubs/sp/800/88/r2/final).
Never export reconstructed keys or identifying data as test evidence.

### Candidate data boundaries {#candidate-data-boundaries}

Use the [matrix](#knowledge-matrix) to derive field-level fixtures for
these logical records. Field names are illustrative. No generic
extension bag or shared database is required.

```text
enrollment (private)   federation, purpose, subject/ref, participant/id,
                       binding/revision, proof/ref, validity, dispute/state
ticket (private)       handle, commitment, issuer, use, reply/key,
                       assertion/digest, binding/digest, policy/digest, nonce,
                       expires/at, eligibility/signature
sealed/binding         signed/commitment, enrollment/proof, decision/at-issue,
(executor only)        operation, enrollment/revision, seed/envelope,
                       destroy/at
execution (sealed)     ticket, assertion, sealed/binding, nym/proof,
                       opening/randomness, certificate/digest, destroy/at
execution/instruction  single-use/ref, purpose, scope, decision/revision,
                       recipient, binding/digest, commitment, expires/at,
                       signature
projection (private)   scoped/target, finding/keyed-digest, eligible/at,
                       adjudicators/digests[], roster/revision, key/version,
                       valid, revision, count/until, erase/at
exclusions (private)   decision/local-ref, union/by-key-version, erase/at
draw input             draw/ref, revision, ordered/commitment,
                       positions[{opaque/ref, digests/by-version}]
draw result            draw/ref, revision, ordered/commitment,
                       eligible/mask, coverage/proof, expires/at
eligibility limit      local/update-ref, revision, operation, scope,
                       effective/at, expires/at, authority/proof
return pool (sealed)   pool/locator, epoch, revision, envelope,
                       expires/at, eligibility/proof
dispatch grant (sealed) opaque/target, dispatch/nonce, purpose, audience,
                        seed, enrollment/revision, mandate/revision, expires/at
reserved descriptor    one-use/address, encryption/key, possession/key,
(pool to X1)           batch/revision, expires/at, destination/tag
destination/proof      one-use/address, encryption/key, possession/key,
(X1 to owner)          dispatch/nonce, audience, expires/at, X1/signature
X1 replay (private)    destination/keyed-digest, audience, dispatch/nonce,
                       sealed/proof, retry/until, erase/at
standing (protected)   local/challenge, action, audience, revision,
                       expires/at, possession/proof
effect receipt         execution/ref, decision/revision, action, outcome,
                       observed/at, signature
reporter receipt       report/ref, remedy/status, signature
status (verifiable)    scope, epoch, revision, valid/from, valid/until,
                       coverage, revoked/slots, signer, signature
effect (private)       decision/source, decision/revision, operation, scope,
                       target/ref, expires/at, review/by, receipt/ref
```

Project [reputation facts](../../schemas/reputation-signal.v1.schema.json)
and [participant limits](../../schemas/participant-capability-limits.v1.schema.json)
through their existing owners. A private effect source denotes a decision
lineage, distinct from Whisper's `source/ref`. Keep opening and admission
as separate operations with separate keys. For split-trust analysis see
[Privacy Pass architecture](https://www.rfc-editor.org/rfc/rfc9576.html)
and [NIST pairwise identifiers](https://pages.nist.gov/800-63-4/sp800-63c/Federation/).
Neither specifies this exchange.

Follow `node:DEV-GUIDELINES.md` DB01–DB11. Each owner commits its facts,
revision and pending outbound intent together. Keep network I/O outside
transactions. Reconcile cross-owner operations by immutable reference,
fenced revision and idempotent readback. Bound pending reservations,
proof bytes, replay storage, refresh work and inspection results.
Separate tenants, keys, retention jobs, backups and redacted audit views.

Apply D13 from the development guidelines to N02/N07. A delivery
or recovery request may disclose a case indirectly. Compare ordinary
and recovery traffic at the same authority, including audit and
backup views. A distinguishing case marker blocks the channel.
Under D04 replay a consumed destination after restore. Acceptance
of a second dispatch requires fixing the durable reservation first.

Before Rust, reuse the [Messaging pilot](../60-solutions/027-messaging-middleware/027-messaging-middleware.md)
and `node:messaging-core/lean` methodology for a small Lean 4 model.
Cover consumption versus withdrawal, reset versus new activation and
appeal versus delayed application. Require a reachable success, one
issuance per ticket, no overlapping source, no stale effect after
correction. Run identical traces against the owning Rust transitions.
Measure real timing, erasure and multi-process behavior separately.

## Acceptance Criteria {#acceptance}

Qualify [the Alpha path](#alpha-gate) with N01–N18. The [tracker](#tracker)
separates release work from the [appendix](#extensions) tests.

Use a controlled clock, distinct custodians, two participant nodes under
independent operators, an actual Agora and two issuer entry points.
Pin policy, authority history, supported issuers, operations, storage
and timing assumptions. Use ordinary UI/API, delivery, restart and
readback paths. Hold unrelated prerequisites valid in each refusal.

| ID | Observable requirement |
| --- | --- |
| N01 | Load the four policies offline. Check all [mandate conflicts](112-nymosium/alpha-baseline.md#jurisdiction) A–C and [integration D](076-federation-identity-and-network-selector/nymosium-policy-references.md#acceptance) as well as the positive case. Compare ceremony and runtime roles. Refuse missing, mixed, altered, expired or rolled-back authority and a self-appointed issuer even with an official service endorsement. |
| N02 | For the [r4 candidate](112-nymosium/alpha-baseline.md#r4-tests) first show the wait before enrollment. In IQ02 defer at 40000 and 86399, then run this path in the first eligible epoch from 86400 with fresh authority. A fresh participant obtains a ticket, redeems it, signs a public rumor and reaches Agora and a second node. Exercise the protected return and standing paths on a test notice. Inspect both offices, the sealed pool, executor, routing, pickup, standing check, logs and public readback against the matrix. Only opaque delivery material reaches routing. No common identifier, case-bearing refresh, public participant marker or shared batch field. Check Use/context access and erasure. Refuse mismatched inner and outer commitments, a substituted use and any clear context or searchable use digest at X1. Verify the [U1 views](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#authority) before dispatch and after restart. Reject individually signed inputs for different acts or recipients, missing checks, correlated references and use of dispatch authority for recording. Inspect officer and advocate views for prohibited fields and links after retry and restore. |
| N03 | Present a substituted nym, issuer, use, deposit or reply key, a missing participant signature and a missing nym proof. Each fails before a usable result. An issuer alone cannot attribute a compliant nym. |
| N04 | Race the same ticket at both counters, cut connectivity and interrupt each durable handoff. An exact retry returns at most one original result, a conflicting retry fails, reservations remain bounded and a durable withdrawal wins over later release. |
| N05 | Publish a comment and a rating without text. Compare authorized, restricted, missing-proof and direct participant paths at producer, relay and recipient. Repeat via AD retry and each enabled alternate ingress. No unauthorized publication, indexing or influence. |
| N06 | Change nym, device, issuer endpoint and participant key in one context. Renew, reset and restart at epoch boundaries. Count one source and one quota. No old/new overlap or cross-context linkage. |
| N07 | After live erasure, execute for one timely reported act. Check each plaintext and its cutoff against the matrix. Only the isolated executor check opens the signed enrollment proof transiently. Eligibility applies the exact effect across keys and drops it on expiry or correction. Verify what it learns and what it can infer. Test the protected notice and standing checks below. Reject insufficient, conflicted, expired, wrong-case or mismatched evidence and attempts to name the author or list nyms. Run [continued service](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors) after opening and hold expiry. Check challenge consumption, substitution, stale proof, no further X1 access and independent filing without release on total key loss. |
| N08 | Exercise severe harm, duplicate reports and a poor rating. Leave an unqualified event local. Compare the same act and remedy alone and after one or two qualifying findings under other nyms. Require identical merits and reporter views under AP13 despite different private effects. Reject arbitrary joins. Reverse one finding, withdraw dependent effects and preserve an unrelated tenant and operation. Check AP13 against combined private and public procedure outputs. Run [N02/N08 timing inference](#time-inference) with AP04 and AP06. Refuse a recognizable ruling even without an explicit case key. |
| N09 | Restrict an author with several certificates and unused tickets. Try direct publication, renewal, both counters and a new participant key with the same attested subject. All covered routes respect the bound. Revoke a source after certificate expiry but before epoch end. It stops counting without changing historical facts. |
| N10 | Use a shared mailbox, recycled number, unrelated issuer and contested binding. Transfer no guilt. Require continuity for protected re-entry, preserve correction, and isolate the same person in another federation. Rotate the private index without losing an active restriction. |
| N11 | Withdraw or expire attestation before redemption and after issuance. Disconnect the verifier. Check just before, at and after lease expiry, skew, partial status, replay, fork and restart. Historical evidence remains readable. No stale first emission. Measure worst withdrawal delay against the signed bound. |
| N12 | Withhold confirmation and let an urgent hold expire. Appeal without the old key or a usable certificate. Check single-finding and proportionality review with and without optional disclosure under AP07. Observe private notice, receipts, restored access with fresh evidence and an unrelated limit surviving restart. |
| N13 | Hold only act A under a certificate shared with B. Test before, at and after cutoff and restore backups. A fresh decision for B cannot reopen it. Run the [late-act vectors](113-federation-accountability-policies-and-delegated-sanction-authority.md#late-act-vectors) including days 29, 33 and 37. Test separate counting, roster and union cutoffs, key rotation, refusal of arbitrary digest queries and case-only correction during appeal. Invalidate a union on correction. No case-owner lookup. No expired projection rejoins after restore. Run AP08 with expired X1, an erased finding and live D evidence. Check correction without an owner lookup, then key and witness erasure at the original D, including on restore. Run the [reservation erasure cases](#reservation-erasure). |
| N14 | During restriction and issuer outage exercise allowed reading, filing, protected communication, withdrawal of consent and the applicable minimum. A certificate never overrides a denial. No personal mapping, case evidence or denial reason leaks through public exports or diagnostics. |
| N15 | Without documents, phone, sponsor or certificate, report an operator confidentially and request help. Obtain an independent receipt. At retaliation risk remove the anonymity provider. Show external anonymous options without contacting them. Observe zero transmission, no escrow, public entry or source vote. Check a separately consented steward act and refusal without consent. |
| N16 | Compare the pinned matrix at enrollment, Genesis and runtime. Exercise the [current-act boundary](112-nymosium/alpha-baseline.md#revision-3) under AP06. Reject two matching pins on an unapproved view, a missing cell, shared controller behind distinct keys, execution under the issuer or a custodian, common digest key control, seed access or derivation outside the participant and authorized X1, a reusable dispatch grant, a hidden eligibility effect, case-visible routing, common control of selector and projection even through recovery, a standing verifier controlled by an originating owner, a recoverable quorum in one jurisdiction and insufficient independent review capacity. With synthetic records demonstrate what the two offices together and custody plus execution could link. Combine eligibility and dispatch records to reproduce V1. |
| N17 | Run the [issuance comparisons](112-nymosium/alpha-baseline.md#reservation-views) even without a sanction. Compare normal non-renewal with urgent withdrawal in sparse and busy topics. Combine N07 participant, topic, active handles and effect timing with public slots, certificates and acts. Measure narrowing to a unique nym or act. Require X2 disclosure, fixed rounds including no change and suspension on insufficient time. Reject unreported linkage, shared tags, grouped changes by owner and missed bounds. Repeat N09 after certificate expiry. |
| N18 | Use the same certificate for two acts. Authorize only the first. After restart an exact retry returns the receipt once more. Reject reuse for the second act, substitution of another valid binding and replay after correction. Require a fresh decision for the second act. No participant, node, custodian or root identity reaches a panel. |

**N02 and N07 channel checks.** Compare ordinary reconfirmation and
recovery under identical connectivity. Inspect cadence, batch size,
retries, error paths and the absence of callbacks at eligibility.
Require the same observable refresh at eligibility for both runs.
The executor receives no participant or subject reference on refresh.
Compare participant and X1 locators at epoch boundaries. Check
transient seed erasure and reject substitution, wrong scope, expired
or replayed grants and use after rotation. Exercise a pending grant
in the next epoch. Rotate enrollment, recover an earlier pending
notice without the old seed and reject a different subject. With
synthetic inputs show what a retained seed and the combined office
and execution views expose under V1. Verify that the old seed does
not resolve the replacement pool. Check L and the absence of a
cross-epoch join in pool records, logs and restored copies. Reject
substituted, replayed or cross-epoch envelopes. No case or appeal
signal may reach eligibility.
Reject forged acknowledgments by eligibility and storage after valid
delivery. Only a verified recipient acknowledgment starts the clock.
Verify standing separately. Inspect traffic and stores after restart.

| Vector | Required observation |
| --- | --- |
| N02/N07, destination substitution | In separate runs eligibility and storage each replace a valid batch at the correct locator with a plausible higher revision and their own keys. Also swap each key or address alone, replay a descriptor under another nonce, substitute a seed at rebind and use a pool signature instead of X1's. Refuse before encryption. No accepted receipt, clock start or duplicate authorization, including after restore. |
| N02/N07, rebind | Eligibility pairs A's entitlement with B's valid continuity proof, seed envelope and successful possession check. Keep authority, federation and purpose equal. X1 refuses the mismatched `subject/ref` before seed replacement or notice release. Repeat with the original component missing or expired. A fresh key for A with the same attested reference succeeds. No participant identifier is reopened. |
| N02/N07, X1 replay | Lose the reply after commit and retry after restart. Return the identical proof once authorized, without a second reservation. Race another nonce for the same destination and substitute a destination for the original dispatch. Refuse both. Reserve at minute 4 with destination expiry at minute 5 and dispatch expiry at minute 9. Erase the proof at minute 5. At minute 6 refuse the same nonce before reserving another destination. Erase the marker at minute 9. When the dispatch expires first, refuse a fresh nonce for the spent destination until it expires. Repeat both cases after restore. |
| N07, loss before first delivery | With an active measure, lose the device, old key and all case references. Start from the private refusal alone. Follow [P051 recovery](051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery) through a fresh verified destination, notice, receipt and independent appeal. Try the reference alone, another subject, a corrected or expired measure and replay. No disclosure, consumption of the legitimate challenge or eligibility callback on refusal. |
| N07, prior warning | Run [AP04](113-federation-accountability-policies-and-delegated-sanction-authority.md#route-vectors) with a complete envelope accepted by the intended endpoint and no personal confirmation. Require the acceptance commit strictly before the crossing act. Observe the qualified warning without a filing clock. Repeat with a tie and a commit between publication and adjudication. Withhold I2 in both runs. Swap endpoint, roster, personal receipt and standing proofs. Reject each substitution. Compare the origin view with and without escalation. |
| N07, wrong locator | The participant deliberately supplies an incorrect locator. As with an unreachable pool, escalate privately. No confirmed notice, running appeal clock or automatic escalation based on that notice. Repeat with an exhausted pool, lost delivery and restored backup. Distinguish verified unavailability at a healthy service from an outage. Only the former can support a roster substitute under [P051](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#service-checks). Neither proves a finding was received. |

Under N07 verify that eligibility sees the participant and the active
operation, scope and term as allowed by the matrix. Repeat N17 with
that same office's private data and the public reader's observations.

### N02/N08 inference in a sparse topic {#time-inference}

Run [AP04](113-federation-accountability-policies-and-delegated-sanction-authority.md#episode-vectors)
and AP06 with synthetic public acts. Compare a sparse topic and a
busy control. For each run give the reviewer exactly the projection
operator's permitted observations plus public records. Record which
public acts remain plausible before and after the observable result.
Keep the candidate sets in the test harness only.

| Fixed other inputs | Required observation |
| --- | --- |
| I2, one earlier warning commit and two public acts on opposite sides of it | In separate runs decide each act at the same T. An observable reservation can single out the later act. Include equality and a fourth finding after the first three failed the warning check. |
| I3, one prior R, acts before, inside and after the permitted window | Include both boundaries. Only the inclusive lower bound and times strictly inside can qualify. Use a sparse run with exactly one compatible public act. |
| Busy control and an independent reason for refusal | Retain multiple candidates where the observations permit them. Do not treat every refusal as a failed time check. |

Detect the singleton in the positive controls. Record residual
narrowing for privacy review. Reject plaintext A in a projection
input visible to the operator, stored times of acts, per-notice
results, arbitrary comparison queries or a fresh signal to origin.
Repeat after restart and correction. Preserve the AP13 equivalence
of merits and reporter views. No new matrix access follows.

### N13 reservation erasure {#reservation-erasure}

Run [AP04](113-federation-accountability-policies-and-delegated-sanction-authority.md#marker-vectors)
under the [R deadline](112-nymosium/alpha-baseline.md#clocks).
Check the two entries independently. The day-0 warning commit
on day 1 expires by day 44. Keep the day-11 marker until day 55
whether the count stays high, drops below three on day 34 or
reaches zero. A reversal can invalidate the finding and its effects
without removing or extending the marker.

Check the live projection, logs, backups and recovery one tick before,
at and after expiry. Reject a renewed marker, a newly exposed link
to the reserving entry, an inherited deadline on a new reservation or
reconstruction from a decision witness. Run the [zero-count recovery test](113-federation-accountability-policies-and-delegated-sanction-authority.md#marker-order).
Verify current state without reconstructing the path of the count.
Refuse I2 when the marker's presence or absence cannot be verified.

Under N02/N08 compare cleanup timing with the operator's permitted
view. A visible deadline minus 44 days can identify the reserving
commit. Test a unique timestamp and a busy control. Reject a
readable flag on a finding, an exposed timer keyed by its digest
or a new association visible through backups or cleanup.

## Next Actions

### Implementation Tracker {#tracker}

Before Lean or Schema Gate, reconcile P112-001 and P113-001 with
the draft unsealing, abuse, reputation and panel rules. Record the
applicable revisions and unresolved differences. A design review
does not authorize operation or replace community adoption.

Only the **Alpha** rows block this release. Dependencies below refer
to the named slices of related proposals. The general remote case
replication work in P051-009 and stronger suites in P081-019 remain
independent. Each row needs its own evidence before closure.

| ID | Scope | Status | Depends on | Owner and completion gate |
| --- | --- | --- | --- | --- |
| P112-001 | Alpha | done | P015, P051 policy owners | [Design revision 3, 2026-12-16](112-nymosium/alpha-baseline.md#revision-3) freezes the operation and role matrices including Use/context for the current act at confirmation, X1–V4, clock boundaries, continuity, reporting routes, exclusion and notice views, independence evidence requirements and three N01 mandate conflicts. Include transient X1 seed and reference access, bounded replay records, one-use delivery and the AP06/N13 confirmation clocks. [P051-022](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#decisions) checks the [finding-bound marker](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#retention-review) against this matrix. Signed vectors and qualification remain separate. The completed decision covers r3. [Revision 4](112-nymosium/alpha-baseline.md#r4-decision) is in progress with DOK-05/06 and P076-048 r2. Include first credit, the cost of waiting and loss of the last binding in the V4 comparison. |
| P112-002 | Alpha | todo | P112-001, P113-001, [P051-022](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#decisions) | Model the three order-sensitive transitions in Lean. Freeze replayable positive and negative traces for N04, N06 and N12 and assign Rust consumers. Include the P051-022 traces for split authority and post-expiry standing. For r4 add the SC05–07 and IQ02–04/07 traces with opening, continuous re-enrollment, gaps, erasure, partial settlement and restored floors. |
| P112-003 | Alpha | todo | P112-002, [P076-048 r1](076-federation-identity-and-network-selector/nymosium-policy-references.md#revision-1), P105-005, P015-013 format and identity freeze | Obtain independent cryptographic and privacy review. Prove execution isolation, separate key custody, participant-authenticated descriptors, nonce-bound X1 proofs, durable single use, continuity-authority reference matching at rebind, participant and X1 locator agreement, isolated grant use, rotation and epoch erasure, standing after key loss, anti-framing, quorum control, key destruction and refusal to identify before freezing exchange, signature, mandate, status and sealed-evidence bytes. Pass Schema Gate, mirrors, mixed-version refusals and offline vectors. Supply N01 and N03. Deliver the first three targets, canonical r3 view, independent digest, validators and N01/N16 material to [P105-019](105-swarm-genesis-founding-ceremony.md#nymosium-review) under the [P076-048 handoff](076-federation-identity-and-network-selector/nymosium-policy-references.md#handoff). Verify [procedure proofs](051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors) with P113-003, including case-only key rotation, revocation, opaque replay state and isolated correction. Reopen r3 before any new access. Check blinded proof of due service and the [private warning comparison](#projection) with AP04, AP08 and AP13 within the existing matrix and deadlines. Reject direct disclosure of act times or a reusable comparison service. Measure [residual timing inference](#time-inference) and verify [N13 marker erasure](#reservation-erasure) without extending matrix R. For the separate r4 candidate supply a complete second view, independent digest and [profile checks](076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-tests). Check the signed profile change, grant key transition and recovery evidence. No activation by substitution. Compare the selected assembly on both fronts and at eligibility. Exercise four and five site keys, separate signing purposes and full duty coverage under NR02/04/09/11. Contrast ordinary offline startup and current office evidence. Test F016 and a skipped step with and without a single F017 exclusion at both offices across restore. Distinguish a lost reply from a cut missed during recovery. Verify both F009 registry appointments, issuer copies and mismatch reporting, confirmation, closure and EC03 at both offices. Include matching copies and uninterrupted signing during loss of registry service with full reservation and stop coverage, then drop that coverage. |
| P112-004 | Alpha | todo | P112-003 | Attestation and membership owners implement private enrollment, scheduled sealed pool refresh, continuity dispute, quota, key rotation and separation across tenants. Pass N10 and the enrollment checks in N09 and N16. For r4 exercise [IQ02](015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#credit-tests) and NR11 with one stale office. |
| P112-005 | Alpha | todo | P112-004, P015-009/010 participant certification, P015-014 issuer vectors | P015 issuer and custody owners implement reservation, deposit, single redemption, prepared replies, status and erasure. Exercise N02 through issuance and return provisioning, N03, N04, N06 and the issuer checks in N17. For r4 check the current grant cut at both fronts under NR10–11. |
| P112-006 | Alpha | todo | P112-005, P081-022, P026-017 | P013, P026, P035 and P041 enforce live admission at both ends. Pass the publication leg of N02, N05, N11, sender/receiver isolation in N14 and the reader checks in N17. |
| P112-007 | Alpha | todo | P112-005, P051-006/007 review and deadline slices, P051-021, P018-15, P113-004 | P051 and P018 owners exercise private execution, confirmation, restriction, expiry and correction. Pass N07 including wrong locators and recovery from a refusal before first delivery, N08, N13 and N18 with observed receipts, paired role views and digest retention checks. Supply the private exclusion sets and bound position masks for AP06 without owner callbacks. Supply comparison fixtures to AP13. Require N07 and N13 after both ordinary and extended opening cutoffs. |
| P112-008 | Alpha | todo | P112-006, P112-007, P051-019/020, P013-REPORT-001, S010-002-REPORT | P051 intake, steward and UI owners prove protected reporting, notice, appeal, cross-key enforcement, fresh issuance and private readback across restart. Exercise the required P098 accountability views. Complete the N02 and N07 channel checks. Pass N09, N12 and N14–N17 end to end, including disclosure previews and external help without automatic contact. |
| P112-009 | Alpha | todo | P112-008, P015-013 cutover qualification | Release owner compares model and runtime traces and qualifies N01–N18 on pinned clean candidates. Record scope, refusals, evidence, residual risk and the separate release result. |
| P112-010 | Later | deferred | P112-009, P112-024 r1 and P013-ADC-012 for MPC | P013, P015, P081 and P104 owners evaluate [late Whisper binding](#late-context-binding) under issuer collusion. Apply [MI01–MI05](#private-counting) to [late-binding MPC](#private-influence-counting) with offline authors, independently of P112-025 and P112-027. Verify [X1 binding for quarantine](#private-match-tests) and test [holder withdrawal](#reset-cases) without a successor. Compare Alpha, MPC and [leases](#holder-lease) under P113. Check renewal linkage, [LV5 and LV6](#influence-views), per-epoch key erasure and output leakage against both limits. Follow the [reuse plan](#late-context-reuse) for epoch recovery, topic-wide withdrawal and both P104 properties. Record [LC01–LC08](#late-context-acceptance) or the reason to reject the candidate. Evaluate private group exclusion and optional first-contact or marketplace profiles separately. Require consent, continuity, partition and disclosure evidence per profile. |
| P112-011 | Optional | todo | P112-003, P112-005 | Applicant, eligibility and P015 owners implement [bounded batch certification](#nym-pool) over the reviewed exchange. Freeze limits, independent outcomes and exact retries. Pass NB01 and the batch isolation checks in NB07. |
| P112-012 | Optional | todo | P112-011, P112-006 | S026, applicant and publishing owners implement protected inventory, atomic assignment and current admission without an issuer round trip on a hit. Pass NB02, NB04 and the binding race in NB06, including restart and restore. |
| P112-013 | Optional | todo | P112-012, P112-008 withdrawal and status checks | Applicant and S020 owners implement [consented background refill](#nym-pool-reuse), scheduled budgets, cancellation, reconciliation and erasure. Pass [NB01–NB07](#nym-pool-acceptance) together, including N09 and N17, before enabling the option. |
| P112-014 | Later | todo | P112-001 r3, P112-003, P026-017 | [Scope and retention r2](112-nymosium/authorship-continuity.md#scope-retention-review) supplies the rating and reply windows for [P112-017 r2](112-nymosium/persona-privacy-baseline.md#revision-2). Test staggered rating epochs, aggregate visibility and thread close with an independent late author and both AU03–AU04 deletion orders. Remaining work for privacy and policy owners covers [narrow scopes](112-nymosium/authorship-continuity.md#scope), final-ID commitment, cross-device thread reservations, migration, issuer separation and detached proof delivery. Verify feasibility of separate [opinion and thread retention schedules](112-nymosium/authorship-continuity.md#retention), including deletion and refusal after evidence loss. Resolve the open questions and freeze AU01–AU08 inputs before implementation. Preserve the Alpha matrix. |
| P112-015 | Later | deferred | P112-014, P112-009, P015-015, P035-021, P026-018 | Node and UI owners qualify the narrow modes from reviewed choice to independent readback, recovery, remedy and appeal. Include mixed direct and nym authors in AU02 and both erasure orders in AU03–AU04. Pass [AU01–AU08](112-nymosium/authorship-continuity.md#acceptance) and rerun N05 without changing Alpha. |
| P112-016 | Later | deferred | P112-015, P112-020 for standing keys | Community and authoring owners specify and separately admit wider personas, explicit linkage previews and withdrawal. Require a separate [mixed counting decision](026-resource-opinions-and-discussion-surfaces.md#rating-results) covering mandatory enrollment and floor retention for direct authors. Repeat AU01–AU08 with mixed modes and pass AU09–AU10 before enabling either option. |
| P112-017 | Later | in-progress | P112-001 r3, [P112-014 scope and retention r2](112-nymosium/authorship-continuity.md#scope-retention-review) | Privacy, continuity and UI owners. [Design revision 2, 2026-12-30](112-nymosium/persona-privacy-baseline.md#revision-2) freezes the expanded matrix, PV1–PV4, control boundaries, clocks, lifecycle, consent, activation rules and [NP01, NP04, NP07–NP10 fixtures](112-nymosium/persona-privacy-baseline.md#vectors). These cover the entitlement floor across E, M and renewal after a denied reset, Q expiry under aligned starts, final commit, retirement and erasure across handoff. Reject r1 pins. Alpha stays at P112-001 r3. [Profile H on r2, draft 1](112-nymosium/persona-privacy-baseline.md#h-profile) opens separate review of F-01–F-07. Expand the 702 cells for each of the four configurations. Review X2, qualification-only access, issuer spend, local round checks, disclosures, the independent Q/U rule and [NP01–NP10 inputs](112-nymosium/persona-privacy-hidden-use.md#vectors). Record approval or rejection separately from feasibility. |
| P112-018 | Later | in-progress | P112-017 r2, reviewed profile for each extension, P112-003 | [Feasibility review, candidate 2, 2026-12-30](112-nymosium/persona-proof-feasibility.md#verdicts). P015, P081 and P104 owners record G1–G6 per purpose, route and combination. Keep [P112-025 r2 verdicts](112-nymosium/hidden-use-counting-experiment.md#action-verdicts) separate from the r1 counterexamples. Resolve F-01–F-08 with domain owners, S026, P076 and P113. Keep the three sole-author G1 counterexamples and their effect on combined replies. Compare [all four configurations](112-nymosium/persona-privacy-hidden-use.md#profiles), including redeemed versus unused tickets, X2 across rounds, offline I3 and both hold controls. Check private refusal, both mute options, first registration after B versus fresh persona identity, renewal and reset, joint commit under partial delivery, transport, [proof A budgets](104-post-quantum-cryptographic-migration.md#persona-review), control drift, withdrawal and sharing. Check the P013-COORD-002 r1 case authority and its coalitions in NP09. Record G1 `reject` for P112-025 r1 disclosure and coordination in H and H+hold, separately and jointly. G2–G6 and added exposure remain `unresolved` for those paths. For r2 follow the [route map](112-nymosium/hidden-use-counting-experiment.md#action-map) for NP02 and NP08–NP10. Review the one-person, witness and joint controls, MS05 where applicable and the separate residual and behavior results. Use the [P112-027 control plan](112-nymosium/hidden-use-counting-experiment.md#execution) for r1. Assess r2 independently. Expand [each combination](112-nymosium/hidden-use-finite-experiment.md#cases) by profile. Keep HF01–HF08 separate from [HP01–HP08](112-nymosium/hidden-use-protected-experiment.md#acceptance) and [HR01–HR08](104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#acceptance). Match scope and manifest. A finite pass alone leaves the gate unresolved. Pin [NP01–NP10](112-nymosium/persona-proof-feasibility.md#vectors) and the P112-003 evidence or document rejection. Missing evidence blocks promotion. P114-003 remains independent. |
| P112-019 | Later | deferred | P112-018, P112-002 | Require a positive [handoff](112-nymosium/persona-proof-feasibility.md#handoff) for the selected purposes and their combination. Pin the reviewed view and decision rules. Include round changes and offline withdrawal for H profiles. Model independent holds only where admitted. Model [enrollment, reservation, use and commit transitions](112-nymosium/nym-personas-and-operation-proofs.md#lean) in Lean 4 before Rust. Bind each to its production owner. Model shared cutoffs and replacement after E without replaying an erased enrollment. Review reachable positives, counterexamples, invariants, assumptions, axioms and shared traces. Runtime correspondence follows in P112-020. |
| P112-020 | Later | deferred | P112-019, P015-016, P081-023, P035-022 | Applicant, S026, P013, P026, P051 and S040 owners integrate the [public path](112-nymosium/nym-personas-and-operation-proofs.md#reuse) on isolated fixtures. Replay the [P112-018 traces](112-nymosium/persona-proof-feasibility.md#vectors) against G1–G6, including proof substitution, competing enrollments, common counting, withdrawal, restore and Lean/Rust agreement before wider admission. |
| P112-021 | Later | deferred | P112-020, P112-016 standing mode, P112-009 | Qualify the public pilot independently on pinned candidates. Pass [NP01–NP10](112-nymosium/nym-personas-and-operation-proofs.md#acceptance), AU01–AU10 and Alpha regressions. Record each admitted route, residual linkage and refusals. |
| P112-022 | Later | deferred | P112-019, P103-021, P103-022, qualified proof and status paths for the selected mode | Electum and UI owners qualify [NP11](112-nymosium/nym-personas-and-operation-proofs.md#electum) by voting mode. Check [admission timing](103-electum-decision-and-voting-substrate.md#persona-admission), status coverage, continued access, [evidence views](103-electum-decision-and-voting-substrate.md#persona-evidence) and recount against the shared Lean traces. Require P103-012 separately before anonymous voting. |
| P112-023 | Later | deferred | P112-019, P060-040, qualified proof and status paths for the introduction | Contact, Messaging and UI owners qualify [NP12](112-nymosium/nym-personas-and-operation-proofs.md#messaging) with two contacts, rotation, refusal and ordinary delivery without a persona. |
| P112-024 | Later | done | P013-ADC-004, P015 source rules, P113-001 r4 as design inputs, [holder continuity](#epoch-secret) for ADC author limits | [Design revision 1, 2026-12-30](112-nymosium/private-threshold-counting.md#design-review) freezes C-01–C-07, MV1–MV3 and the expected [MI01–MI05](112-nymosium/private-threshold-counting.md#reference) outcomes. It covers both witness plans, [unlinkable ADC quotas](112-nymosium/private-threshold-counting.md#author-quota), verifier privacy, individual and shared expiry, independent priority and one uniform draw per round in both calendars, completion duties, independent closing evidence, cohort isolation, witness loss and erasure. P013-ADC-012 retains the executable reference for P112-010. P013-COORD-001 supplies the H control model. The synthetic ADC model assumes holder continuity. Real use requires evidence and P104 review. P112-028 froze [design revision 2, 2026-12-31](112-nymosium/private-threshold-counting.md#suggestion-review) for private suggestions and the expected [MS01–MS07](112-nymosium/private-threshold-counting.md#suggestion-tests) outcomes. R1 remains the exact-result contract. Keep adapter campaigns, [reconciliation](112-nymosium/private-reconciliation.md#experiment) and extraction verdicts separate. No live authority. |
| P112-025 | Later | done | P112-024 r1, P112-024 r2 via P112-028 for suggestions, P112-017 H, P112-018 candidate 2 mapping, P013, P015 and P113 design inputs | [Revision 2 frozen for design, 2026-12-31](112-nymosium/hidden-use-counting-experiment.md#action-review). Use [HA01–HA08 and the route assignments](112-nymosium/hidden-use-counting-experiment.md#action-map) with P013-COORD-003 and P013-ADC-013/014. Check one-person comparisons, correction at the cut, atomic outcomes, observer deadlines, independent selection and volume controls. Separate neutral invitations, private reminders and independently authorized releases. Pin one opportunity per matter, separate opt-ins, public rules, bulletin publication, utility and [privacy limits](112-nymosium/hidden-use-counting-experiment.md#action-verdicts). Map the [MS01–MS07 expectations](112-nymosium/private-threshold-counting.md#suggestion-tests) to HA by route. Check zero to two requests at K = 2, the shared N + 1 rule, covered delivery, local withdrawal ambiguity, finite observations, two-group composition, latency and voluntary responses. R1 closed on 2026-12-31 with a [frozen negative design result](112-nymosium/hidden-use-counting-experiment.md#design-review). The certainty rule rejects both exact purposes at G1, including combined use. H draft 1 and P013-COORD-002 r1 remain separate inputs under review. P112-027 owns the finite runs, retained controls and reporting. P112-029 owns protected execution. |
| P112-026 | Later | todo | [P112-024 r1](112-nymosium/private-threshold-counting.md#design-review) and MI04–MI05 as design inputs | P112, P013 and independent oversight model [Private Reconciliation](112-nymosium/private-reconciliation.md) in Lean first. Investigate CONIKS first among checkpoint designs with P104. Run [PR01–PR04 and PR06](112-nymosium/private-reconciliation.md#acceptance) on scheduled checks including independent closure, witness failure, cohort separation, erasure and post-result omissions. For PR05 compare a second domain and test both synthetic PB07 outcomes. Supply evidence and unresolved claims to P081-024 for separate set and balance decisions. No live authority. |
| P112-027 | Later | in-progress | [P112-025 r2](112-nymosium/hidden-use-counting-experiment.md#action-review), [P112-024 r2](112-nymosium/private-threshold-counting.md#suggestion-review), H draft 1 and [owner references by route](112-nymosium/hidden-use-finite-experiment.md#references). E requires independent [ER01–ER08](015-nym-certificates-and-renewal-baseline/independent-release-authority.md#acceptance) and [EP01–EP08](035-agora-topic-addressed-record-relay/independent-release-verification.md#acceptance) reviews under the [frozen r1 plans](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-decision). R1 controls use COORD-001/002 and the MV1/MV3 slice of ADC-012. | [Finite plan r1 frozen for design on 2027-01-01](112-nymosium/hidden-use-finite-experiment.md#decision). P112 owns execution and coverage. Record HF01 confirmations before each affected arm runs. Pin independent P013 references and [manifest](112-nymosium/hidden-use-finite-experiment.md#manifest) before comparing. Run E first, the [retained r1 controls](112-nymosium/hidden-use-counting-experiment.md#execution), I, R and joint views in H and H+hold. Require [HF01–HF08](112-nymosium/hidden-use-finite-experiment.md#acceptance) and the [MS and HA assignments](112-nymosium/hidden-use-counting-experiment.md#action-map). Deliver reviewed finite results to P112-018 and P081-027. Link later HP and HR returns separately. Keep unmeasured properties and voluntary behavior explicit. Close only on the reviewed model report under the frozen closure rule. |
| P112-028 | Later | done | P112-024 r1, P112-017 H draft 1, P013 authority and quota rules, P015 and P113 design inputs | [Design decision, 2026-12-31](112-nymosium/private-threshold-counting.md#suggestion-review) freezes P112-024 r2 for private suggestions and [MS01–MS07](112-nymosium/private-threshold-counting.md#suggestion-tests). One claim per original group, fixed audience and capacity, one shared decision, private delivery and independent cancellation evidence through expiry. Compare unnumbered inputs against `4ad8b58d` under the revisit rule. P112-025 r2 and both P013 references remain separate. P112-027 owns execution. Preserve independent P112-026 and P081-027 verdicts. No further owner approval or runtime result is inferred. |
| P112-029 | Later | todo | Nomination uses P112-024/025 r2. Use P112-027 r1 at `e28ab600` for HF01. Execution requires a valid P112-027 run with a finite pass in scope, P112-017 views and retention, applicable P112-003 review, favorable [P104-033 preflight](104-post-quantum-cryptographic-migration.md#p104-033), P015 review for new uses, [P015-017 and P035-023 findings on the sealed build](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews) for E, applicable P013 and P113 inputs | [Trial plan and shared manifest r1 frozen for design on 2027-01-01](112-nymosium/hidden-use-protected-experiment.md#decision). P112 nominates an isolated prototype and registers the [shared manifest](112-nymosium/hidden-use-protected-experiment.md#manifest) before preflight. Only after clearance calibrate separately and measure on synthetic inputs. Apply [HP01–HP08](112-nymosium/hidden-use-protected-experiment.md#acceptance), using the [case split](112-nymosium/hidden-use-protected-experiment.md#case-split), a separate HI01 scope, listed controls, elapsed-time checks and one error allowance across attempts. Verify [silent draws and healthy delivery](112-nymosium/hidden-use-protected-experiment.md#silent-draws) separately. Recheck actual HI01 presentations, fault behavior, private choice, atomic commitment, coverage, recovery, delivery, residual timing and erasure. Obtain HR08 on HP01–HP07 before closing HP08. Return independently reviewed measurements, costs, failures and uncertainty per route and joint view to P112-018, P112-027 and P081-027. Record withdrawn scopes with P104. No automatic adoption or human trial. |

For the Alpha rows, first complete the entire functional path with
minimal diagnostics.
After all cases pass, repeat on fresh candidates for formal qualification.
Retain redacted evidence and verify it independently against the pinned
Node and Orbidocs revisions. Record the result under the
`nymosium-accountability` check in `node:docs/release/alpha-node.toml`.
Do not substitute a prior issuer, ledger or relay result for this run.

## Appendix. Optional issuance and later profiles {#extensions}

Start with the [Alpha gate](#alpha-gate) and [tracker](#tracker).
The sections here confer no additional access under the Alpha matrix.

- **Optional, P112-011–013.** [Batch certification](#nym-pool) and
  [refill](#nym-pool-reuse) still need the exact context. Test them
  separately under [NB01–NB07](#nym-pool-acceptance).
- **Research, P112-010.** [Late binding](#late-context-binding),
  [holder continuity](#epoch-secret), [influence leases](#influence-lease)
  and [counting by MPC](#private-influence-counting) have their own
  [LC tests](#late-context-acceptance). Alpha uses [private continuity](#continuity)
  and the [withdrawal indexes](#admission).
- **Later profiles.** [Recognizable authorship](#authorship-continuity),
  [personas](#personas), [benefits](#benefits) and the
  [H experiments](#private-counting) keep their own decisions and gates.

### Could participants supply return addresses just once? {#return-alternative}

**Alternative under discussion, 2027-01-01.** Replace the pool only
when the enrollment revision changes. Alpha retains scheduled refresh.

Suppose a connected participant supplies one batch at enrollment,
at the start of a locator epoch. An authorized notice is due at minute 6.
Under [clock L](112-nymosium/alpha-baseline.md#clocks)
the first batch expires at minute 5 even if every address is unused.
Without refresh, X1 cannot obtain a current destination at minute 6.
At minute 60 the pool must erase the locator and remaining material.
Adding more addresses to the first batch changes neither deadline.
These are synthetic test values. Live intervals still need evidence.

[Appeal filing](#notice-and-standing) stays open. But in J a verified
lack of a current descriptor can count towards [substitute service](113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#due-service)
for a merits or I3 roster challenge. This takes three independently
evidenced failures for the same roster in distinct healthy rounds,
with the required spacing and independent review. An outage cannot
count. Making a connected participant routinely unreachable would
change the procedure in practice.

Sending addresses only at enrollment would save regular traffic.
Removing the seed could reduce [V1](#view-exceptions) exposure. X1
would still need to authenticate the destination independently of the pool.
Depositing future batches together could let storage link epochs.
Replenishing on use could reveal notice timing. Before changing the
[refresh rule](#return-pool), propose a successor to P112-001 r3.
Compare storage and eligibility views under V1, destination substitution,
exhaustion, rotation and recovery of pending dispatches under N02/N07.
Recheck P051 and P113 service, control evidence and participant disclosure.

A smaller experiment would compare preparing descriptors locally
in S026 ahead of a round with preparing them when due. Measure work,
bytes and missed rounds under N02. Keep the same erasure limits and
send only the current batch on schedule. Preparing early could reduce
work at refresh time. Traffic stays at twelve envelopes per connected
participant per hour in the fixture.

### Optional certificate inventory

#### Batch certification and the local nym pool {#nym-pool}

One local request can prepare several certified nyms ahead of publication.
The participant chooses the contexts and quantities. The node generates
independent keys in S026. Nymosium certifies the public descriptors.
This inventory belongs to the applicant and stays separate from the
[return addresses for case notices](#return-pool).

**Choose exact uses first.** A refill plan covers one local participant,
federation, logical issuer, profile, epoch and policy revision. It lists
a finite set of approved [use tuples](#surfaces) with individual limits.
The target applies across that set. An entry matches only its own tuple.
Keys can be generated before a context is known. In this pool,
certification waits for the context and the participant's authorization.

For Whisper, the [context includes the similarity key](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#source-profile-and-ordering).
Three ready entries can cover three known contexts. Preserve
[one initial issue per binding](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#scope-opening-across-renewal-reset-and-recovery)
across devices and counters. Enforce this privately using the P112
entitlement. Never send a participant ID to the issuer. Assignment,
expiry and local deletion do not reopen that slot. Use the existing
authoring binding for later publications. Renewal needs its predecessor
and separate authority. Refill must never trigger a private reset.

**Issue a batch.** Freeze a bounded plan before sending anything. Keep
the plan ID and item-to-nym map on the node. Apply the stricter
of the signed [issuance limits](#mandates), P015 limits and local budgets.
Reject excess work before allocating keys or reserving quota. Apply
these bounds even when the carrier sends one item at a time.

Randomize each redemption time independently within the usable ticket
window. Reserve time for custody, status and clock uncertainty. Use a
fresh authorized ephemeral route and reply key per item. If the window
or route budget is insufficient, underfill and reconcile pending items.
A separate route does not guarantee independent network observers.

| Boundary | Batch semantics |
| --- | --- |
| Eligibility | For one participant accept a bounded set of independently signed commitments. Validate each exact use and reserve capacity against the same subject across devices and counters. Return a separate ticket or refusal per item. No public nym enters this step. |
| Nymosium | Redeem tickets separately using the [private exchange](#issuance). The issuer may process a bounded work queue across applicants in one round. Keep redemption order independent of eligibility order. Never submit a participant's list of nyms, forward an applicant batch label or share a reply key. |
| Completion | Match each signed decision to the exact request digest, key and use, regardless of arrival order. Delivery alone establishes no issue. Each release needs its own custody receipts and final ticket commit. Keep valid successes on partial failure. Reconcile unknown outcomes under the original operation and reservation. |

**Keep a reserve.** Allow one active local refill plan per tuple.
Count each item once across manual and scheduled work. Read the clock,
policy revision and applicable status revisions consistently. The node
can estimate available capacity locally. Only eligibility can reserve
the remaining shared allowance across devices.

| Class | Contribution to the plan |
| --- | --- |
| `ready` | Unassigned, active certificates with usable keys and verified current coverage. The time until the earliest applicable cutoff must exceed the safety margin after clock uncertainty. |
| `pending` | Planned items, unresolved reservations and committed items awaiting activation or status. A ticket alone never counts as ready. Reconcile before replacing uncertain work. |
| `available` | Remaining permitted first issues for approved tuples, excluding occupied and pending slots. Apply shared quotas and storage limits across all plans. An unattainable target can remain underfilled. |

If status alone is missing or nearing expiry, refresh the shared snapshot
before inferring a shortage. Pause affected work while status is unknown.
Skip issuance when the epoch or another hard cutoff leaves too little
time for a usable certificate.

| Local setting | Rule |
| --- | --- |
| `pool/target`, `pool/low-water` | Zero target disables stocking. Otherwise require integer counts with `0 <= low-water < target`. The target caps each refill decision. Re-evaluate the threshold next window even after a partial fill. |
| `pool/min-remaining` | Reserve time for signing and admission. Reject a negative margin or one that no permitted lease can satisfy. Recheck at use. |
| `pool/refill-interval`, `pool/batch-limit` | Require a positive interval and a positive integer item limit for background work. Cap total key storage, pending work and requests per window across plans. |

Default to on-demand issuance. A manual batch grants no ongoing consent.
Background refill requires revocable approval for the scope, budget and
term, ending no later than epoch end. When `ready <= low-water` at a
scheduled check, reserve at most this many items within the byte budget.

```text
min(available, batch-limit, max(0, target - ready - pending))
```

Commit at most one refill per plan and due window with its reservations
and next check. Skip empty requests.
Coalesce concurrent or missed runs. Use bounded jitter and backoff.
Publication never schedules an immediate refill. Recheck consent,
unlock and authority before each new signature or send. Fence cancelled
work by revision, including queued retries. Reconcile effects already
in flight without rearming consent or admitting a late result to stock.

**Use a nym.** Atomically bind one matching entry to one local authoring
intent before signing. Recheck status, authority and the margin at
handoff. An exact retry resumes that assignment under current checks.
Reject reuse of an intent ID for different input. Never
return an exposed or uncertain assignment to free stock. Preserve
[one Whisper source](#admission) per context and epoch and any stricter
activation limit. Never replace a required participant author with a
pooled nym.

With current local evidence, sign a fresh presentation for the actual
publication without contacting either office. Require the ordinary
[admission checks](#admission) at every boundary. Pool consent cannot
authorize publication. On a miss check for a pending operation or an
existing binding before offering on-demand issuance. Keep the draft
pending when current admission cannot be established.

Pre-issuance can separate publication time from certification time.
Unused credentials still consume quota and custody capacity. Batch size,
rare scopes, timing and coincident status changes may link nyms. Keep
these observations in the [combined review](#view-exceptions). Require
a successor baseline before widening any frozen view.

#### Reuse for batch certification {#nym-pool-reuse}

Start with a bounded local operation over the [single-item exchange](#issuance).
Use the same path for a batch of one. Group eligibility work only
within an admitted request format. Otherwise send independently sealed
items under their own grants. A shared wire envelope would need separate
P076 admission, size limits and review before Schema Gate.

| Existing owner | Adaptation |
| --- | --- |
| S026 `node:pseudonym-vault` and `node:daemon/src/nym_applicant_host` | Keep key references in the applicant's protected state. Reuse prepared operations, intent digests and the checkpoint transaction in `store.rs`. Derive counts from item facts. Avoid a second key store or a shared database with either office. |
| P015 and `node:daemon/src/identity_host/nym_renewal.rs` | Reuse the [stay-ready planning rules](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#renewal-preview-and-first-emission) for consent, frozen times, budgets and revision checks. Require separate authority to issue fresh nyms. Existing renewal approval cannot authorize it. |
| [S020 Replay Scheduler](../60-solutions/020-scheduler/020-scheduler.md) | Register a bounded applicant job. Reuse due windows, jitter, cancellation and concurrency limits. Keep keys, consent checks and plan revisions with the applicant. The existing time-only authoring sweep cannot issue credentials. No auto-unlock, recovery export or private timer. |
| P015 issuer, S023 and `node:daemon/src/nym_status_host` | Reuse per-item durable replies, exact retries and scoped status watches. Deliver independently and verify before selection. Keep raw batches, topics, key references and per-item timing out of scheduler history and diagnostics. |

Use one owner transaction to compare revisions and reserve a plan
or assign a nym. Keep vault and network calls outside the transaction.
Journal each handoff for recovery. Recheck consent on completion.
Test against P015's binding rule in `node:nym-issuer-service/src/issuance.rs`.
Preserve its refusal of a second initial issue without copying the
legacy participant index. A backup may predate a
local assignment even if the issuer still confirms the certificate.
Test a rollback of both the inventory and the authoring journal.

Measure usable hits, wasted expiries, custody bytes, outstanding work
and issuer calls per publication with synthetic load before choosing
defaults. Keep measurements aggregate and separate from user activity.

The optional local records supplement the [Alpha records](#candidate-data-boundaries).

```text
refill plan (local)    plan/ref, approved/uses[], policy/revision,
                       consent/revision, due/window, next/check,
                       operation/refs, budget, expires/at
nym inventory (local)  operation/ref, vault/key-ref, certificate/ref,
                       scope/ref, phase, assigned/intent, expires/at
```

#### Optional batch and refill acceptance {#nym-pool-acceptance}

Use the [Alpha clocks](112-nymosium/alpha-baseline.md#clocks) and two
issuer counters. Enable only explicitly admitted uses. The numbers below
are synthetic test inputs. Run N01–N18 independently of pool availability.

| ID | Observable requirement |
| --- | --- |
| NB01 | Request three distinct approved contexts. Reorder replies, admit one, refuse one and lose the third reply after commit. Restart and retry through the other counter. Recover exactly two valid certificates with separate tickets, keys, status slots and custody receipts. Reject a substituted reply and a delivery receipt alone. No duplicate charge, replacement or refund. Repeat with one item and check the item and byte ceilings before key allocation. |
| NB02 | Pre-certify two known Whisper contexts. With fresh evidence disconnect both offices and publish in each through Agora to a second node. Observe fresh proofs and zero calls to either office on the publication path. Publish again in the first context using its assigned binding. An unplanned similarity key misses the pool. Reject a swapped context. At the freshness cutoff defer the next effect. |
| NB03 | Set target 3, low-water 1 and batch limit 2 with ample quota and three approved contexts. Two ready entries trigger no refill. One ready plus one pending permits one new reservation across two workers. With neither, reserve two in the same window even across restart. With one available slot reserve only one. At the safety margin exclude the entry. Refresh stale status without issuing another certificate. Reject invalid settings. |
| NB04 | Race two intents for the same free entry. Only one acquires it. After a crash resume the exact assignment. Reject changed input under the same ID. Revoke the slot before handoff and require refusal. Separately roll back both local stores to before assignment of a still-valid certificate. Fresh issuer status alone cannot restore it to the free pool. With a clean empty pool and issuer outage preserve a draft in a new context. Reconnect and verify on-demand issuance. |
| NB05 | A manual batch, renewal consent alone or a locked vault cannot start background issuance. Cancel between planning and sending, then separately after sending. No queued send under withdrawn consent. Reconcile a late reply without adding stock. Miss several windows and exhaust quota. Verify bounded catch-up, no automatic unlock, no publication and no replacement of unresolved items at cutoff. |
| NB06 | Race two devices at different counters for the same initial Whisper binding. Allow one issue. Assignment, local deletion and certificate expiry permit no second initial issue or automatic reset. Test a valid renewal with its predecessor. Repeat N06, N09 and N11 across stocked contexts. Enforce one source, shared limits and the original withdrawal bound. Refuse superseded, revoked and expired entries. |
| NB07 | Compare N02 and N17 views for on-demand use, unused batches and bursts of publications. Inspect requests, public artifacts, replies, status, scheduler history and restored stores. No participant batch identifier crosses offices or reaches readers. No per-post refill signal. Repeat the V4 comparison with a batch. Inspect eligibility's view of unused reservations. Separately check independent timing within the safe window, distinct ephemeral routes, scope-local entitlements and randomized slot allocation. Chance adjacency alone is no failure. Test a short window and insufficient routes. Report residual linkage. Verify unused key erasure and continued correction for assigned nyms. |

### Research on issuing before the context is known

#### Late context binding for Whisper {#late-context-binding}

P112-010 asks whether a node can obtain a credential for a fresh nym
before the author knows which matter they will report. Only the choice
of matter moves to publication. This candidate needs a separate,
explicitly admitted profile. It cannot supply an Alpha certificate.
The aim is to remove the [V4 reservation link](#view-exceptions).
A batch should reveal neither intended matters nor which were used.

1. **Prepare in advance.** Generate independent random nym keys in S026.
   Qualify a bounded set of commitments under one private entitlement.
   Fix federation, logical issuer, profile, permitted operation, audience,
   topic and disclosure limits, epoch and expiry. Send neither office a
   descriptor, similarity key or context digest. Require the participant's
   signed authorization and durable [execution evidence](#issuance) for
   each credential before release. Keep the credential private. Require
   that neither office can link a participant to the public nym from
   issuance transcripts, even when they pool their records.
2. **Bind locally.** Show the author the [P013 grouping descriptor](013-whisper-social-signal-exchange/author-disclosure-conditions.md#same-matter-descriptor-grouping-rule-and-key).
   On approval derive its similarity key and the [P015 context](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#source-profile-and-ordering)
   from federation, profile digest, issuer, topic class and similarity key.
   Check the epoch separately. Assign a fresh nym to that context only.
   Apply [current restrictions](#admission) to the chosen matter even if
   the credential predates them. Defer if the local evidence is stale.
   Prove possession, current eligibility and correct source derivation
   for the exact use, context, epoch, candidate and fresh request nonce.
   With fresh local evidence this requires no call to either office.
3. **Verify independently.** Agora and each receiving node recompute the
   context and verify the proof under local policy before new influence.
   Require a verifiable link from this act to the original sealed binding
   for [one-act execution](#accountability). Never expose a reusable
   credential identifier or give the offices a per-publication lookup.

**Count one source.** Evaluate a scoped nullifier as the opaque
`source/ref` consumed by [P013](013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule).
The proof must establish that one hidden entitlement yields one value
within one canonical context, epoch and policy-pinned counting audience.
All replicas share that audience. A new nym, credential, device, issuer
endpoint, publication or nonce cannot add a second source. Independent
entitlements count separately. Never sum counts across epochs or
counting audiences. Separate values across contexts and audiences.
Never derive a nym key or public source from `participant-id` or
`subject/ref`.

The verifier must check that the credential binds the holder to the
unique entitlement used in the proof. A holder-chosen secret per nym
would let one author count twice. A source may support several acts.
Each act still needs its own presentation and any remedy needs its own
authorization. A source reference cannot serve as a replay nonce.
Issuance quotas bound the supply of nyms. Apply separate limits to
acts. Only the verified scoped value determines source distinctness.

##### Holder continuity (research candidate) {#epoch-secret}

Public contexts are enumerable. An office able to reconstruct the
holder's secret could compute that person's sources across all of them.
Even together the offices must be unable to reconstruct the secret
or test membership from credential material. Assess inference from
permitted outcomes separately under [LC08](#mpc-acceptance).
Reject any rate limit that exposes the secret on excess use.

[P112-024 ADC quotas](112-nymosium/private-threshold-counting.md#author-quota)
require the same continuity property within their booking horizon.
Use separate domains. A repeated quota identifier could link two
conditions even without exposing the secret. Compare one author
with two in MI04. The H experiment can model this requirement
independently of the late-binding experiment.

Evaluate blind certification of one holder-generated secret per
entitlement and epoch. Require a single binding across issuer counters,
devices and re-enrollment, with proof that every credential uses it.
Keep nym keys independent. Test transfer of the same secret through
S026 sealed vault synchronization. Restore requires current authority.
If all copies are lost, defer new Whisper publications under this
profile to the next epoch. Loss alone is no revocation and must not
remove an otherwise eligible MPC contribution. Show the remaining
wait from the pinned epoch, up to seven days under
the [P015 production profile](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#source-profile-and-ordering).
Preserve private notice, appeal and correction throughout.

**Holder reset (research decision, 2026-12-16).** Ordinary renewal
keeps the epoch secret and source. After compromise a publication
block alone would leave the thief's contributions in the count.
Allow the holder to revoke the entire affected epoch binding without
a P113 finding. Require fresh participant authorization independent
of the exposed secret and nym, with verified [continuity](#continuity).
Preview every covered topic and the wait for replacement. Explain
that honest contributions under the same binding lose weight too.
Bind approval to the exact binding, scope, epoch and request nonce.
Refuse selective withdrawals by context.

On commit revoke publication credentials, cancel pending issuance
and withdraw existing influence for that binding in every covered
topic. Feed the signed reset through the same protected status rounds
as other withdrawals. Stop counting under MPC and invalidate influence
leases within the [withdrawal bound](#admission), even across outages.
Preserve admission history and completed releases. No reputation
penalty or opening follows. Refuse renewal and replacement across
devices, counters, restore and re-enrollment for the rest of the epoch.

Admit a fresh binding only in a later epoch after prior collection
leases have drained, allowing for clock uncertainty. Recheck current
eligibility and restrictions. Never carry a count into the new epoch.
The [P015 replacement rule](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#scope-opening-across-renewal-reset-and-recovery)
continues to govern Alpha.

##### Topic-wide withdrawal and influence leases {#influence-lease}

[P113 quarantine](113-federation-accountability-policies-and-delegated-sanction-authority.md#profile)
must end current influence in **every** context of the topic. Alpha
uses a private withdrawal index. MPC distributes the matching function
across operators. Its protected inputs still represent a link.
Opening one act cannot authorize finding other acts. Blocking only
new submissions fails this profile.

**Research decision, 2026-12-16.** Prefer secure multiparty computation
(MPC) for private counting. Use holder-renewed influence leases for
comparison. Disconnecting after admission must leave an otherwise
eligible contribution in the count through the end of its epoch.
MPC moves the availability requirement to the counting infrastructure.
Neither design changes Alpha or authorizes a new suite.

###### Private influence counting (preferred) {#private-influence-counting}

**Decision of 2026-12-30.** [P112-024](112-nymosium/private-threshold-counting.md#contract)
[freezes revision 1](112-nymosium/private-threshold-counting.md#design-review)
of the shared MPC contract at the design level. Each permitted
decision uses one [scheduled opportunity](112-nymosium/private-threshold-counting.md#opportunity)
and a complete cut. A threshold result alone authorizes no release.
[P013-ADC-012](013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting)
owns the disclosure evidence and commit boundary.
[P013-COORD-001](013-whisper-social-signal-exchange.md#private-coordination)
owns the first-emission control model in H. Late binding here
covers disclosure alone. The first experiment uses
[H's existing handles](112-nymosium/hidden-use-counting-experiment.md#handles).
P112-010 supplies a different protected input for late binding.
Keep its stronger collusion tests and the lease comparison here.

[Private Reconciliation](112-nymosium/private-reconciliation.md#contract)
starts with the P112-024 availability tally. Each scheduled point
must be accounted for before its evidence expires, including
an omitted mandatory action after an observed positive result.
Close each mandate, purpose and epoch independently against the
admitted schedule. An unverified tail leaves a gap. The delayed
review cannot authorize another observation, identify a condition
or establish intent.

**Research hypothesis.** Derive `influence/ref` inside MPC. A table at
eligibility mapping people to these references would make archived
acts identifiable with the help of a decryption quorum. Test whether
the following contract can work without such a plaintext table.

**One private match per topic and epoch.** Eligibility supplies the
protected, authenticated entitlement at issuance and at a holder's
authorized reset. It knows the participant and the entitlement.
Quarantine also requires independent evidence from X1. The computing
parties jointly evaluate a pseudorandom function (PRF) with an
independent shared key for epoch `e`. Its inputs are a purpose label,
federation, topic, `e` and the private entitlement. Require canonical
inputs and a proof that each belongs to the authorized issuance or
update. Hold the result as shares inside MPC. No office, holder or
individual operator receives the clear reference or a means to query it.

Keep the input stable across counters, devices, renewal and verified
re-enrollment. Within one topic it must cover all affected contexts
and counting audiences. Keep `source/ref` scoped to its audience and
context for distinctness. Keep the holder's epoch secret and one-act
custody evidence independent of both MPC keys.

**Quarantine input (candidate).** During the original authorized
[one-act check](#issuance), X1 resolves the entitlement from
`sealed/binding`. Test a fresh, signed commitment to that entitlement
bound to the instruction's opaque one-use reference. X1 sees no
public act or context. Seal the commitment and its opening for MPC
inside the scoped execution target. The commitment alone grants no
power to impose a measure.

Effect execution must bind the current P113 decision, revision, scope
and expiry to that same target. Before applying the PRF, verify both
authorities and check inside MPC that eligibility's protected input
matches the X1 commitment. Missing or inconsistent proof blocks the
update and defers any count requiring it. Expose no equality query.
Keep the proof private to that effect. Invalidate it on correction
or expiry. A later round cannot reuse the execution instruction.

| Boundary | Candidate contract |
| --- | --- |
| Advance issuance | The joint computation returns a randomized encryption of `influence/ref` under the epoch threshold key to the holder. Bind it privately to the credential for that topic and epoch. Require no context. |
| Publication | Locally rerandomize the ciphertext for each signed act. Prove equality to the value in the private credential. Bind the proof to this scope, nym, source and candidate. Hide the original ciphertext and any stable influence tag. No call to the offices or computing parties. |
| Status | In fixed rounds include protected updates and unchanged cohorts. Require the X1 match and current P113 authority for quarantine or the separate [holder authorization](#epoch-secret) for reset. Recompute the same private reference inside MPC for each affected topic and epoch. For a continuing quarantine use the still-authorized target with a fresh proof each epoch. Never reopen the act, transfer an epoch reference or query a context. |
| Private counting | Decrypt only into shares inside the [common calculation](112-nymosium/private-threshold-counting.md#inputs). Bind the comparison to this topic and epoch. Never release the reference, linked acts or a per-source result. |

Keep P112-010's epoch reference and holder reset out of H. Both
paths require complete inputs and current status at the P013 commit
point. Neither path supplies an individual source lookup.

###### MPC keys and successor disclosures {#influence-views}

Create independent threshold encryption and PRF keys per epoch.
Before issuance pin three limits for epoch `e`. Close new decisions
by epoch end. Bound collection drain including clock uncertainty.
Start a finite review and appeal period when both steps finish.
For each step use the earlier of completion and its deadline, even
if a worker stalls. At the end of review destroy both sets of shares,
including recovery and backup copies.
No retained master may regenerate them. No retry, restore or later
condition can extend the cutoff.

[P013](013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule)
proposes up to 13 epochs for a condition. Influence ends at the end
of each epoch. Drain and review cannot authorize a new count for `e`.
No later epoch's decision needs its private inputs. Count new sources
independently under the later-epoch N + 1 rule. Replay a committed
release from its receipt and journal without recounting.

Within review an authorized correction may recompute an existing
decision for `e` from the same committed inventory. It admits no new
source. After the destruction cutoff a correction restores the effect
record, supports compensation and applies to later epochs. It cannot
recompute `e`, so an outcome suppressed there stays lost. Disclose
this limit with LV6. Never extend key retention to keep it open.

Reserve the LV prefix for late-binding research. Include these risks
in the successor matrix and pre-enrollment disclosure. They grant
no access and leave Alpha revision 3 unchanged.

| Proposed row | Combined observations to test in [LC08](#mpc-acceptance) |
| --- | --- |
| LV5, threshold compromise | A quorum with enough decryption shares could group archived acts across contexts in one topic and epoch. With eligibility and sufficient PRF shares it could name the participant. A known act may also identify a group. Destruction cannot protect shares or matches already copied. |
| LV6, authorized results | A change near threshold after a known quarantine or reset can suggest participation in a second context. Sparse cohorts, timing, retries and successive outcomes can sharpen the inference. Fixed rounds do not eliminate it. |

###### Holder-renewed influence lease (comparison) {#holder-lease}

Evaluate a short **influence lease** per scoped source. The holder
periodically presents the counting service with a fresh proof of
continued influence rights for that topic, bound to the same hidden
entitlement, nullifier, counting scope and signed status round.
Use shared status updates without an office query per context.
Require current authority for continued influence independently of
the expired right to submit. A submission-only restriction must still
allow renewal of influence. Quarantine and holder reset prevent
renewal for every affected credential, including restored copies.
Invalidate current leases under the same deadline.
Neither the proof nor the update may enumerate the subject's sources.

Schedule each source's renewal independently at a random time inside
its safe window. Reserve time for delivery, verification and clock
uncertainty. Use a distinct authorized ephemeral route per renewal,
including retries. Never batch sources or synchronize retries after
reconnection. If time or routes run out, let the lease expire.
Separate routes can still share observable network paths.

At every count require a current lease. Cap expiry at epoch end and at
the underlying status cutoff. A cached count expires no later than its
earliest supporting lease. Budget status propagation, lease validity,
collection caches and clock uncertainty together from sanction commit.
No replay, future round or renewed stale snapshot may extend the bound.
On expiry suspend weight and retain the historical receipt. Resumption
requires fresh authority and a still eligible contribution. Never
repeat a first emission or silently revive a withdrawn contribution.

An offline holder can lose weight without a sanction. Distinguish stale
evidence from misconduct. Measure renewal load, availability and whether
renewal timing, shared paths or correlated lapses reveal authorship.
This change to P013/P015 liveness requires explicit approval of a
new profile before use.
Keep late binding disabled if the preferred candidate fails review.
The comparison grants no fallback authority.

#### Research path for late binding {#late-context-reuse}

Start with one [Whisper use](#late-context-binding). Compare blind
issuance and anonymous presentations under collusion of both offices.
Require independent [P104 review](104-post-quantum-cryptographic-migration.md#key-descriptors)
of the entire construction. Record proof sizes, verification work,
revocation costs and timing leakage. Update the [role matrix](#knowledge-matrix)
and trust disclosure in a successor profile before adoption.

- Reuse S026 keys and the [local assignment rules](#nym-pool). Keep
  advance credentials separate from ready certificates. Bind the exact
  P035 unsigned projection as in [step 6](#issuance). Reuse S043 and
  P032 verification through a versioned [P081-019 suite](081-horizontal-protocol-primitives.md#implementation-tracker).
  Keep the counting audience separate from the `agora-ingest` request.
  Evaluate fresh, verifiably encrypted references to custody per act.
  Prove the sealed reference matches the credential without a stable
  public handle. Keep the decryption decision scoped to that act.
- Pin one source profile per counting domain and epoch. Reuse P015
  renewal and collection drain. Model the [late-binding reset](#epoch-secret)
  as terminal for that epoch. Adapt P015's prior binding check to
  the protected issuance record. Verify continuity and fresh holder
  consent even after device loss. Serialize withdrawal against renewal,
  issuance and restored stock. Never combine early and late source
  sets for one count or retry through a weaker suite.
- Reserve issuance quota across devices at qualification. Model concurrent
  first binding, lost replies and total loss of the [epoch secret](#epoch-secret).
  Local assignment cannot enforce single use across disconnected copies.
  Defer any effect requiring a shared spend decision until verifiable.
- Apply the [shared reuse plan](112-nymosium/private-threshold-counting.md#reuse)
  to the P013 decision. Replay the same events under Alpha,
  [late-binding MPC](#private-influence-counting) and the
  [lease comparison](#holder-lease). Keep the H fixture separate.
- Before evaluating a suite, trace one entitlement through issuance,
  two local presentations, a protected update and a change of epoch.
  Review X1's commitment, the protected equality check and ciphertext
  rerandomization together. Pin a separate X1 signing purpose under
  the successor mandate. Reject a design that trusts eligibility alone
  to associate a quarantine with an entitlement.
- Separate computing operators from both offices, the counting owner
  and execution custody. Pin the tolerated coalition, reconstruction
  thresholds for each key, input owners and a bounded abort procedure.
  Give no operator a decryption interface. Extend the successor matrix
  with [LV5 and LV6](#influence-views), protected inputs, shares, transcripts,
  logs, backups and erasure. Assess [MPC](https://csrc.nist.gov/projects/pec/pec-tools)
  under malicious inputs. Require P104 review of public ciphertexts,
  later compromise, cross-epoch linkage and key destruction evidence.
- Run the [P013 commit tests](013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting)
  with the late-binding inputs. Respect the 300-second status
  limit and any earlier cutoff. Exercise [LC08](#mpc-acceptance)
  with both offices together even if the H experiment fails.
- Demonstrate [bounded withdrawal](#admission) for unused credentials
  and for contributions that outlive them. Require proof of the holder's
  authorization for the chosen context without disclosing it at issuance.
  If publication or influence renewal needs an office callback to check
  status, prevent duplicate sources or bind custody, record the gap and
  reject the candidate.

#### P112-010 research acceptance {#late-context-acceptance}

Apply [MI01–MI05](112-nymosium/private-threshold-counting.md#np-map)
to the late-binding path in LC05, LC07 and LC08.
Keep every profile-specific check, including the independent reset
authority and LV5. No result from H transfers to this review.

Run these comparisons separately from N01–N18 and NB01–NB07. Record a
negative result if no reviewed suite meets the contract. Passing these
checks alone cannot activate a new profile.

| ID | Observable requirement |
| --- | --- |
| LC01 | Prepare credentials before a new contest is announced. Cache fresh signed status and disconnect both offices. Decline the grouping descriptor and observe no publication. Approve it, bind locally and publish. Agora and an independent receiver verify the same context and source. Observe zero office requests, including implicit resolution or refill. |
| LC02 | Race two counters for one epoch binding. Check one committed result after a lost reply. A copied pool cannot multiply issuance quota or authorize an unverified global spend. Use two nyms of one entitlement across devices, renewal, restart and re-enrollment. Count one source, then two with an independent participant. Reject a holder-selected source or a second profile for the same count. Restore the same secret through S026. Lose all copies and check deferral without a withdrawal. Separately run the [reset cases](#reset-cases). |
| LC03 | Change contest edition, counting audience and epoch independently. Require distinct `source/ref` values. Never combine audiences or epochs. Give both offices together their issuance, recovery, status and log records and all synthetic public contexts. With identical authorized outcomes check that they cannot reproduce a known participant's nullifiers or directly test membership. Evaluate outcome inference under LC08. A deliberately exposed test secret must make the control fail. Reject secret disclosure on excess use, repeated nym keys and linkable serials or slots. Report residual metadata inference. |
| LC04 | Substitute the grouping fields, context digest, issuer, profile, epoch, operation, audience, nym, candidate or nonce independently. Reject mismatches and replay before new influence. The current P081 adapter rejects a nullifier. An unknown profile cannot fall back to a wildcard certificate or trigger on-demand issuance. |
| LC05 | Run the [withdrawal comparisons](#withdrawal-comparisons) with N09 and N11. Require uninterrupted eligibility of an offline author's otherwise valid contributions under MPC. Measure renewal linkage without sanctions and loss of weight under leases. Include partition, clock skew and restored stock. |
| LC06 | Withhold the custody receipt or substitute another holder's binding. Refuse release or admission at the first affected boundary. Repeat N07 and N18 for two valid acts. Authorize only one, verify notice, appeal and correction, and preserve the other act without revealing the participant or sibling nyms to the panel. |
| LC07 | Check [private matching](#private-match-tests). Compare MPC with the synthetic P013 reference just below, at and above threshold. Exercise copies, two nyms sharing a source, original-epoch author exclusion and later-epoch N + 1 separately. Reject a substituted influence reference, omitted input, altered threshold, foreign audience, partial status or stale result at commit. A later withdrawal cannot undo an accepted release. |
| LC08 | Exercise [operator and output privacy](#mpc-acceptance) and compare availability, exposure and cost with leases. Require an explicit verdict on each property and record any reason to reject the candidate. |

##### LC02 reset cases {#reset-cases}

Simulate theft of the epoch secret. It alone authorizes neither a
publication nor a reset. Separately admit a contribution using stolen
valid credentials and signing material. Include honest contributions
under the same binding and a control outside it. Recover through
verified continuity without the device. Reject a changed scope or a
different holder. Require consent to withdraw all
affected contributions.

Race the authorized reset with renewal and a pending issue at another
counter. Commit once without a P113 sanction. By the withdrawal bound
exclude both stolen and honest contributions under that binding from
new decisions in MPC and the lease comparison. Leave the control,
earlier releases, evidence and reputation intact. Replay the reset.
Reject lease renewal, delayed replies, restored stock and re-enrollment
as paths to renewed influence or a successor in that epoch.

Check immediately before, at and after both epoch end and the last
safe collection cutoff. Neither condition alone suffices. Require
fresh eligibility for one new binding and retain active restrictions.
Repeat a late reset with the clock tolerance applied. Never reopen the
old binding or silently carry its sources forward.

##### LC05 withdrawal comparisons {#withdrawal-comparisons}

Publish in contexts A and B of one topic and C of another. Include
another author in B. For each context use a protected signal from an
independent author so that P013 counts the tested source among others.
Use fixed conditions at threshold and compare to the synthetic count.
Supply P113 prerequisites and confirmation independently of publication.

For MPC disconnect the author immediately after admission through epoch
end. Observe zero author traffic through credential expiry, restriction,
quarantine and recount. Keep the counting parties online. Check new
submissions in a separate run with valid advance stock. For leases run
once with timely renewals to isolate withdrawal and again with the
author disconnected to isolate lease expiry. Keep controls eligible.

| Change | Required result |
| --- | --- |
| No sanction, publication credentials expire | With fresh infrastructure status MPC still counts A, B and C without the author. A disconnected lease holder loses weight at lease expiry without a finding. Reconnect and verify lawful resumption without double counting. |
| Renew A and B repeatedly without a sanction | Compare matched same-holder and different-holder runs from the counting service and network observer views, separately and combined. Report true and false matches from timing, routes and retries before any expiry. Detect a synchronized same-route control. Repeat after reconnect, missed rounds and exhausted route budgets. Check for correlated lapses separately. |
| Apply P113 `restricted` on the first topic | Existing A and B retain weight under MPC and under renewed leases. C stays available. In the submission run, current status blocks a new covered act. |
| Confirm `quarantined` based on an act in A just after a fresh status round | Under MPC and the renewing control, A and B fall below threshold by the original withdrawal deadline. C still meets its threshold. Verify the other author's continued weight in B against the reference in a separate preauthorized control. Check just before, at and after the bound, including stale caches, replay and restart. Preserve history. Lease expiry alone cannot pass this test. |
| Compare matched runs where the affected person or a control contributed to B. Keep public activity before quarantine comparable. | Reject a second opening, explicit match, source list or context-specific callback. Compare each office and both together under [LC08](#mpc-acceptance). Include public status, timing, simultaneous lapses and sparse activity. Score inference from allowed results separately. |
| Disconnect a verifier or withhold a required status round | Even if the withdrawal never arrives, refuse a fresh decision at the freshness cutoff and no later than the withdrawal deadline. Resume only on current evidence. |

##### LC07 private matching {#private-match-tests}

Issue twice for one entitlement across devices and re-enrollment.
Require different public ciphertexts even for two acts from the same
credential. Verify one authorized topic withdrawal reaches both in
separate contexts and audiences without combining their counts.
Keep another topic and another participant eligible. Reject substituted
entitlement inputs at issuance and status update, a proof replayed
against another act and an old ciphertext presented in a new epoch.

Keep a valid P113 quarantine and substitute another participant's
valid eligibility input. Repeat without X1 evidence, with another
instruction's commitment and with a superseded decision. Also try
a valid X1 commitment without P113 authority. Reject each update
before matching. Never withdraw the substitute's weight or issue
a decision on incomplete status. Verify that issuance and an
authorized holder reset need no X1 opening.

Carry a quarantine across the epoch boundary. Apply it to the new
epoch without reopening the binding or contacting the holder.
Reject reuse of the old reference or a proof for a corrected effect.
Try advance credentials for the next epoch and verify that the
continuing effect still blocks submission. A reset in the previous
epoch alone cannot bar an eligible holder in this one.

##### LC08 operator and output privacy {#mpc-acceptance}

**LV5, protected inputs.** Compare transcripts for equal permitted
outputs and public facts. Combine both offices with computing parties
up to the declared fault bound. Inspect inputs, traffic, aborts, logs
and backups. Reject any recovered reference, individual match or
identity map within that bound regardless of the Alpha comparison.
Require a deliberately linkable control to fail.

Use synthetic acts in A and B, another topic and a later epoch. Test
one share below and at each reconstruction threshold. With sufficient
decryption shares demonstrate grouping inside one topic and epoch.
Add eligibility to that coalition, first without and then with
sufficient PRF shares. Check identification separately, including
with a known act. Record which links require additional knowledge.
Reject cross-epoch matching from one epoch's keys alone. Record the
consequences of excess collusion before assessing deployment.

Use a 13-epoch condition below threshold in the first epoch. Drain
its collections and finish review while the condition remains active.
Require erasure of the first epoch's shares at that cutoff. Reach
N + 1 in a later epoch with its own keys. Repeat with a stalled
drain and with no other eligible sources in the first epoch. Neither
may postpone destruction. Separately replay a committed receipt
after erasure without recounting.

Quarantine a contributor to B so that the first epoch stays below
threshold. Reverse the quarantine within review and recompute that
decision once from the committed inventory. Repeat with the reversal
after erasure. Keep the original outcome for that epoch, restore the
effect record and verify later epochs. No key recovery or recount.

Archive the public records. Before, at and after the destruction cutoff
check each operator, replica and recovery path. After erasure give a
later quorum the surviving state, including restored backups. Reject
any recovery of expired keys or references. Repeat with deliberately
retained test shares to show the limit of erasure. Require independent
P104 review of the evidence and of future analysis of public bytes.

**LV6, permitted outputs.** Replay LC05 under Alpha and the candidate
with the same admissions, status events, thresholds and observers.
Include unchanged cohorts, a single change that flips the result
and a matched change that does not. Run the candidate on fixed rounds.
Observe the outcome only where authorized, including indirect effects
such as release timing. Require the exact reference outcome at each
decision. Grouping must never delay withdrawal beyond its bound.

Before the run pin observers, cohort sizes, trials, confidence rule
and maximum acceptable inference per view. In balanced trials predict
whether the affected person contributed to B. Use the absolute
difference between true and false positive rates as the inference
score. Report both rates and the score per view. Separate sparse
cohorts. Compare authorized outputs alone and the full observable
view. Reject a score above either the matched Alpha score or the
declared ceiling. Inconclusive evidence cannot qualify a profile.
Disclose residual inference even when both checks pass.

**Decision controls and costs**

- Refuse single-source probes, unauthorized subsets, overlaps and
  policy changes designed to repeat a decision. Exact retries disclose
  no extra result. Bound inference across legitimate successive rounds.
- Interrupt a round, lose quorum and restore an older snapshot. Require
  explicit unavailability, bounded retry and fresh verification on
  recovery. No fallback, second emission or stale threshold decision.
- At matched load compare author wakeups, messages, bytes, verification
  work, retained state, deferred decisions and worst withdrawal latency.
  Report operator assumptions and residual leakage alongside costs.

### Later author profiles and related decisions

#### Authorship continuity for opinions and comments {#authorship-continuity}

**Post-Alpha proposal, updated 2026-12-30.** Let the author choose
which acts readers can recognize as theirs. Offer a narrow nym for
one resource and rating epoch or one discussion. Each resource has
its own [rating phase and display rules](026-resource-opinions-and-discussion-surfaces.md#rating-results).
At the applicable cutoff readers stop counting prior ratings or
accepting new replies.
A community or standing nym needs separate admission and consent.
Direct participant authorship remains an explicit option where allowed.
If the chosen mode fails, stop and let the author decide.

The [scope and publication rules](112-nymosium/authorship-continuity.md#scope)
separate public recognition, permission to act and private accountability.
Changing keys cannot multiply an opinion's weight or reset a restriction.
Each act keeps its own evidence. A public thread or resource link grants
no search across a participant's other nyms. Preserve the existing
protected reporting path whenever attribution could invite retaliation.

#### Nym personas and operation proofs {#personas}

**Post-Alpha proposal, 2026-12-29.** [F-01–F-08](112-nymosium/nym-personas-and-operation-proofs.md#persona)
let the author choose a persistent nym within one federation. The
first pilot would reuse a public key for a signal, a comment and an
opinion. Each domain grants an exact use and verifies each act. Count
the private entitlement under that domain's rules. Changing names
cannot add influence. Keep narrow keys as the default.

[Holder continuity](112-nymosium/nym-personas-and-operation-proofs.md#holder)
and a [separate view contract](112-nymosium/persona-privacy-baseline.md#views)
are prerequisites. No wider authority follows from the Alpha matrix,
a P015 certificate, an inventory hit or P112-010. Electum and Messaging
have separate admission decisions. Do not expose a standing key where
a case pseudonym, secret vote or protected channel is required.

[P112-017 revision 2](112-nymosium/persona-privacy-baseline.md#revision-2)
freezes the privacy design, including the observer comparisons and
deletion tests. Reserve at the private counter before revealing
the chosen author to the issuer.
A duplicate must look like an abandoned draft outside that exchange.
For reset checks eligibility retains a minimal
[lineage floor](112-nymosium/persona-privacy-baseline.md#lifecycle)
beyond the enrollment evidence. Each counting owner verifies its
own horizon.

[P112-018](112-nymosium/persona-proof-feasibility.md#verdicts) reviews
five purposes against [G1–G6](112-nymosium/nym-personas-and-operation-proofs.md#gates).
The exact-use control fails G1 when eligibility can identify the
sole author of a report, rating or thread entry from a matching
request and public act. [Profile H on r2, draft 1](112-nymosium/persona-privacy-baseline.md#h-profile)
separates [four configurations](112-nymosium/persona-privacy-hidden-use.md#profiles).
In `H` and `H+hold` eligibility stops at qualification. It knows an
active restriction but must see neither the target nor a later
redemption signal. Only `r2+hold` and `H+hold` allow local holds at Q.
For both H profiles the [frozen P112-025 r1 decision](112-nymosium/hidden-use-counting-experiment.md#design-review)
rejects exact disclosure and coordination at G1. G2–G6 remain
unresolved for those purposes.
For Whisper, [P112-025 r2](112-nymosium/hidden-use-counting-experiment.md#actions)
separates an invitation, a private reminder and a release on
independent evidence. [P112-028](112-nymosium/private-threshold-counting.md#suggestion-review)
froze the shared P112-024 r2 contract for the first two on
2026-12-31. The [H experiment decision](112-nymosium/hidden-use-counting-experiment.md#action-review)
froze P112-025 r2 for design on the same day. The
[P112-027 finite plan](112-nymosium/hidden-use-finite-experiment.md#decision)
was frozen for design on 2027-01-01. P112-027 reports the
finite experiment and the later P112-029 protected trial
separately. The [trial plan](112-nymosium/hidden-use-protected-experiment.md#decision),
the [P104-033 review plan](104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#decision)
and their shared manifest were frozen for design at revision 1
on 2027-01-01.
Neither experiment has run.
Retain [r1](112-nymosium/hidden-use-counting-experiment.md#experiment)
as the exact-result control.
Review how [two authorized answers](112-nymosium/private-threshold-counting.md#joint-inference)
can jointly reveal a protected count before enabling a combination.
A failure can surface without waiting for late context binding.
A reader's filter cannot enforce a mandatory thread mute. No purpose
has cleared all six gates.
Keep unreviewed combinations out of the model handoff. A fresh key
cannot replenish a live limit. Defer when the relevant history cannot
be proved. No execution decision authorizes recovery of a secret
that spans other acts.

#### Private recognition and benefits {#benefits}

[P114](114-private-reputation-and-benefits-across-nyms.md#collection)
proposes a separate opt-in right to collect a benefit for an admitted
act, including one signed by a retired nym. A new profile must prove
the beneficiary's entitlement without disclosing a participant or using
`sealed/binding`, `subject/ref`, an eligibility ticket, a status slot
or a return address for collection. Never open a case to grant credit.
P114-001 owns its own role review. No Alpha matrix cell, retention
deadline, author profile or protected reporting path changes.

#### Voting and later use of results

**Electum revision, 2026-12-31, post-Alpha.** The [current check](#admission)
covers each new exercise of a grant and continuing influence, including
a fresh aggregation of active ratings. Changing the effects of a
completed act requires a separate rule from the owning domain.
Under [P103's decision](103-electum-decision-and-voting-substrate.md#persona-admission)
each ballot revision exercises the grant at durable admission.
Recomputing the closed tally verifies that historical use. Withdrawal
stops further uses within the [withdrawal bound](#admission). A consumer applying the
outcome must separately check the authority its own operation requires.
[F-06](112-nymosium/nym-personas-and-operation-proofs.md#electum)
defines the evidence review. Other aggregates keep their existing rules.

#### Reuse and acceptance for authorship and personas

For P112-018 first map each [relation](112-nymosium/persona-proof-feasibility.md#relations)
to the existing decision owner. Check the [combined reply](112-nymosium/persona-proof-feasibility.md#commit)
against separate private views and the [route](112-nymosium/persona-proof-feasibility.md#transport)
against NP04. Keep the r2 control. For both H profiles test
[local clearance](112-nymosium/persona-privacy-hidden-use.md#rounds)
and [offline withdrawal](112-nymosium/persona-privacy-hidden-use.md#withdrawal)
separately. Compare [local holds](112-nymosium/persona-privacy-hidden-use.md#local-resolution)
in `r2+hold` and `H+hold` with their commit-only controls even if
hidden issuance fails. Changed registration
identity, new moderation views and coordination by the final
verifier remain separate research questions.
Each change of authority, view or purpose requires successor review.

For P112-019–023 reuse
[owner-specific checks](112-nymosium/nym-personas-and-operation-proofs.md#reuse)
and [model the transitions](112-nymosium/nym-personas-and-operation-proofs.md#lean)
before implementing them. Compare private reservation, conditional
commit and cancellation with [the observer limits](112-nymosium/persona-privacy-baseline.md#control).
Keep these profiles outside Alpha.

For P112-014–016 use the [division of responsibilities](112-nymosium/authorship-continuity.md#reuse)
between the P015 credential, P035 envelope and P026 projection.
Do not extend the Whisper source counter to other kinds.

[AU01–AU10](112-nymosium/authorship-continuity.md#acceptance) cover the
separate discussion proposal. Keep Alpha N05 on the participant path.

[NP01–NP12](112-nymosium/nym-personas-and-operation-proofs.md#acceptance)
exercise standing personas and operation proofs after Alpha. Use the
[P112-017 r2 inputs](112-nymosium/persona-privacy-baseline.md#vectors)
for NP01, NP04 and NP07–NP10, including the private refusal and
public status comparisons. Compare the [profile cases](112-nymosium/persona-privacy-hidden-use.md#vectors)
independently, including NP09 with and without a seeded target index.
Pin the [P112-018 traces](112-nymosium/persona-proof-feasibility.md#vectors)
for NP01–NP10 before modeling. Repeat the narrow and Alpha refusals
on every newly supported path.

### Shared private counting and first H experiment {#private-counting}

[P112-024](112-nymosium/private-threshold-counting.md#acceptance)
owns MI01–MI05. The [P112-025 r1 design](112-nymosium/hidden-use-counting-experiment.md#verdicts)
defines [HI01](112-nymosium/hidden-use-counting-experiment.md#issuer-observations)
once per H configuration, MH01–MH04 for disclosure and
[HC01–HC08](112-nymosium/hidden-use-counting-experiment.md#coordination-acceptance)
for coordination. On 2026-12-31 [P112-025 r1](112-nymosium/hidden-use-counting-experiment.md#design-review)
froze a negative design result. A single authorized observation can
settle a protected fact. G1 rejects both purposes in H and H+hold,
alone and together. Additional exposure remains unmeasured.

Apply the [P112-027 execution split](112-nymosium/hidden-use-counting-experiment.md#execution)
to the [common assignments](112-nymosium/private-threshold-counting.md#np-map)
and [H assignments](112-nymosium/hidden-use-counting-experiment.md#np-map).
Reproduce MV1–MV3, HC02 consent and HC08 scores in the model.
Carry issuer, coverage, Q, [boundary](112-nymosium/hidden-use-counting-experiment.md#boundaries),
withdrawal and deletion checks into r2 only where reused.
Skip the rejected release and pair mechanisms in H. Keep
[P013-ADC-012](013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting)
for P112-010. Keep G4 open until [each consumer](013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers)
has evidence of private enforcement or verified exclusion from H.

**P112-025 r2, frozen for design on 2026-12-31.**
Use [HA01–HA08](112-nymosium/hidden-use-counting-experiment.md#action-tests)
and the [frozen P112-027 r1 plan](112-nymosium/hidden-use-finite-experiment.md#manifest)
under the [route assignments](112-nymosium/hidden-use-counting-experiment.md#action-map).
For the first two actions use [P112-024 r2](112-nymosium/private-threshold-counting.md#suggestions),
[frozen for design under P112-028](112-nymosium/private-threshold-counting.md#suggestion-review).
Apply [MS01–MS07](112-nymosium/private-threshold-counting.md#suggestion-tests)
for the shared transition. Partition scopes and assign one purpose
per group before intake. Offer only the corresponding opt-in.
Claim one Slot per original group across both mandates.
For reminders reserve capacity for the entire audience before
intake. Compare once at N + 1 and use one draw for all valid
requests. Cover every place through delivery expiry, including
unused or canceled places. MS02 is reminder-only.
Require continuous eligibility from the cut through acceptance.
Only a correction covered by that cut can restore weight.
Compare the two-author substitution separately from the
one-person privacy trials. Apply the
[likelihood bound](112-nymosium/private-threshold-counting.md#suggestion-view)
to the finite mechanism record for one person in one group.
Require unchanged unauthorized views when only a request changes.
Check the cancellation witness through erasure. Report two-group
composition, residual timing and behavior separately.
For independent release require the preannounced issue to appear
and verify separate authority. No content predicate, draw or
private threshold may release a payload. Refuse even a valid
issue if private evidence controls its automatic selection.
Keep the r1 MI, MH and HC reports separate. Compare utility
at equal opportunity and equal expected recipient volume.
Check every allowed observation through closure before handoff.

**Execution assignments, 2027-01-01.** Require the
[independent references](112-nymosium/hidden-use-finite-experiment.md#references)
and [HF01–HF08](112-nymosium/hidden-use-finite-experiment.md#acceptance).
Before each arm runs, record the confirmations required by HF01.
For E use the [two independent reference findings](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews)
from [P015-017](015-nym-certificates-and-renewal-baseline/independent-release-authority.md#returns)
and [P035-023](035-agora-topic-addressed-record-relay/independent-release-verification.md#returns).
The [joint design decision](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-decision)
froze both review plans at revision 1 on 2027-01-01. Keep the synthetic
records separate from the owners' later findings on each sealed build.
P112-027 checks the finite law and reports unmeasured properties
explicitly. Cite its decision at `e28ab600` for HF01.

**Protected execution plans, r1 frozen for design on 2027-01-01.**
P112-029 may nominate an isolated prototype before P112-020.
Bind the [shared manifest](112-nymosium/hidden-use-protected-experiment.md#manifest)
to a reviewed valid run and finite pass per scope, including each
joint view. Obtain the applicable owner reviews and a favorable
[P104-033 preflight](104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#preflight)
before protected calibration or measurement. Register later
scopes in new manifests. Give HI01 its own scope. Clear each
[auxiliary control](112-nymosium/hidden-use-protected-experiment.md#controls)
separately. Keep one [error budget](112-nymosium/hidden-use-protected-experiment.md#attempts)
across all attempts for the same claim. Check the separate
[silence bound](112-nymosium/hidden-use-protected-experiment.md#silent-draws)
for delivery cases without an active comparison place. Return
[HP01–HP07](112-nymosium/hidden-use-protected-experiment.md#acceptance)
for [HR01–HR08](104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#acceptance)
before HP08 closes. Record withdrawals and missing evidence
separately from confirmed rejection. Leave voluntary behavior
with P013. No plan or trial admits H.

Run [PR01–PR06](112-nymosium/private-reconciliation.md#acceptance)
for P112-026. Check the exact input set even when a substitution
preserves the totals. Test an unfulfilled owner duty in PR06 and
both synthetic PB07 branches in PR05. Supply
evidence for the [P081-024 decision](081-horizontal-protocol-primitives.md#private-reconciliation).
Report independent audit availability and privacy separately from
correctness of the threshold decision.
