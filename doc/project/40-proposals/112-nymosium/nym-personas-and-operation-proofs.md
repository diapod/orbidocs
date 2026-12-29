# P112 – Nym personas and operation proofs

Status: **Proposed, 2026-12-29. Post-Alpha.** F-01–F-08.

Based on:
- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/112-nymosium.md`
- `doc/project/40-proposals/112-nymosium/authorship-continuity.md`

## Executive summary

Ola uses **Sowa** to report a change in river colour, discuss a
sample and rate a dataset. People who see the three signed records
can recognize the same author. A reader can check the authority for
each act independently. When Ola rates the dataset again from a second
device as **Zimorodek**, the second name gives her no extra influence.

Let each author choose persistent public nyms within one federation.
The author chooses where each appears. Each domain decides which
proofs it accepts and what it counts. Keep narrow, independent keys
as the default for new pseudonymous lines. A service may refuse wider
recognition. A private contact or a secret ballot can require an
entirely different presentation.

## Context and problem

[Root Identity and Nyms §§5.3–5.5](../../../normative/50-constitutional-ops/en/ROOT-IDENTITY-AND-NYMS.en.md)
already describes persistent and federation nyms. Preserve the draft
Constitution's [protection against retaliation](../../../normative/40-constitution/en/CONSTITUTION.en.md#const:art-10.2)
and [limits on attribution](../../../normative/40-constitution/en/CONSTITUTION.en.md#const:art-10.7).
Recognition never grants an office permission to identify the person.

Today [S026](../../60-solutions/026-pseudonym-vault-and-key-roles/026-pseudonym-vault-and-key-roles.md)
can create a random key without knowing a matter. The [Whisper profile](../015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#source-profile-and-ordering)
requires a fresh context-confined key for each certificate.
[P112-010](../112-nymosium.md#late-context-binding) moves the choice
of matter to publication and still assigns a fresh key to that matter.
This extension of [P112](../112-nymosium.md#surfaces) keeps the
exact use known at issuance for accountable grants and lets the author
select an existing key. Neither late binding nor MPC is a prerequisite.

**Options considered.** One broad certificate would couple unrelated
mandates and their withdrawal. One local nickname over unrelated keys
would give readers no evidence of continuity. Choose verifiable reuse
on explicitly admitted public surfaces. Keep a purely local choice
where even revealing the shared key would violate the selected mode.

## Proposed decision

### F-01. One nym, several independent grants {#persona}

A persona is the author's chosen line of public recognition. The
first profile uses the same nym signing key for selected public acts
in **one** federation. A label is local convenience. Recognize the
verified key or an admitted succession. Do not equate namesakes.

```mermaid
flowchart LR
    N["Sowa · public nym"] --> W["Whisper grant for matter K"]
    N --> C["Comment grant for thread W"]
    N --> O["Opinion grant for resource R"]
    W --> A["Fresh proof for signal A"]
    C --> B["Fresh proof for reply B"]
    C --> D["Fresh proof for reply D"]
    O --> E["Proof for opinion E and detached advance"]
```

Each branch needs a grant from its own authority. Keep the
following decisions independent.

| Question | Authority and lifetime |
| --- | --- |
| Who signed? | The author controls a local S026 key before any grant. A verified key change can preserve an admitted public line. |
| May this author act? | The domain checks a bounded grant for one exact use and its current status. Several grants may coexist. |
| Which act? | A fresh presentation covers a specific candidate and request. Exact retries recover the same outcome. |
| What changes? | The domain commits one authorized effect against its own current state. |
| Who answers for it? | For accountable acts, the P112 procedure can enforce one authorized decision within its evidence window. |

Choose a standing persona only when starting a permitted new line.
Keep [existing lines](authorship-continuity.md#publication) in their
original mode. Never promote a narrow key to a standing key or expose
an old narrow history through succession. Changing the display name
does not break a link. When consent ends, stop new signatures and
unsent publications under it. Require a current consent revision
before release, including after restore. Reconcile uncertain
deliveries without resending. Withdrawal cannot unlink past acts.

### F-02. Prove continuity at the holder {#holder}

**Research candidate for P112-018.** Let the holder prove equality in
zero knowledge. This replaces the proposed issuer-held sealed controller
index and comparison service. A party able to open that index would
have a durable lookup by persona. Keep the existing P112 continuity
authority for enrollment and its one-act execution path. Neither needs
a new persona lookup.

Use the [AnonCreds link secret](https://anoncreds.github.io/anoncreds-spec/)
as a precedent for binding credentials and the
[CFRG draft on BBS pseudonyms](https://datatracker.ietf.org/doc/html/draft-irtf-cfrg-bbs-per-verifier-linkability-07)
for uniqueness per secret and scope. The latter does not establish one
secret per entitlement. The expressions below describe relations for
review. No construction or suite is approved.

1. **Enroll privately.** The node samples a hidden holder secret `s`
   for this federation, separate from signing and recovery keys.
   Eligibility authenticates the participant and issues a blinded
   credential over the hidden secret and a certified, hidden reference
   to the verified entitlement. No holder chooses that reference.
   Serialize first issuance by that entitlement across devices, counters
   and re-enrollment. Require proof of the same secret on renewal.
   Review a hiding enrollment commitment at eligibility for this check.
   It must never recur at redemption. Eligibility receives no `s`,
   persona key, persona commitment or domain tag in this exchange.
2. **Register the key.** The node makes `C_K = Commit(s; r_K)` with
   independent randomness per key. A registration certificate binds
   the federation, standing key K, generation and `C_K`. Require key
   possession and proof of a current credential over that same secret.
   Also bind the certified entitlement in a separately randomized
   commitment per K. Check both relations in one proof on every grant.
   Reveal neither the reference nor a common commitment across keys.
   Serialize the first claim by K across issuers, separately from
   step 1. Pin one authoritative registration and succession history.
   Reject a second opening lineage even after retirement. The register
   can expose K and its commitment together, never a participant.
   Keep unused registrations out of public discovery. Evidence loss
   or an uncertain commit blocks competing claims until reconciled.
3. **Request one use.** Review the persona, action, federation, issuer,
   profile, policy, audience, disclosure, verified target, limits and
   expiry. Pin kind, topic, schema and epoch where applicable. Reuse
   [P112 private issuance](../112-nymosium.md#issuance) with a fresh
   randomized commitment to the descriptor and exact use. Prove on
   the private leg that the credential belongs to the authenticated
   entitlement authorizing this reservation and its sealed binding.
   Bind the hidden holder to that same one-use commitment through
   the ticket. Keep participant signatures private and candidate
   text out of issuance.
4. **Redeem.** Prove together that the current credential matches the
   ticket's authorized holder, that `C_K` opens to the same secret
   and that the presenter controls K. Bind the proof to the fresh
   issuer challenge, ticket, opening, binding digest, reply key,
   registration, generation and reviewed use. Check any required
   [private tag](#counting) at its own authority against that same
   entitlement. Verify the whole relation before final consumption
   of this ticket. For a new thread check the final scope later,
   before releasing its opening proof.
   Separate valid signatures or two unrelated proofs do not suffice.
   Close or reconcile failed reservations under P112. Preserve its
   status and custody fences, fresh status slot and private binding
   per certificate. Custody receives the issuance commitment opening
   only. Never deposit `s`, an opening of a registration commitment,
   a tag secret or material for recovering the holder secret.
5. **Present.** Bind the certified key, grant, reviewed candidate,
   action, audience, policy and fresh nonce together. Verify the outer
   signature before nonce consumption. Recompute the exact use and
   check fresh status at each boundary. Carry detached final-ID evidence
   where required. Recover identical retries without a second effect.
6. **Account.** Preserve [one instruction per act](../112-nymosium.md#issuance),
   even for two replies under one credential. Require an authenticated
   path from this act through its exact certificate to its own evidence.
   A public record never carries the participant signature, ticket,
   private tag or execution locator.

For a new thread use [the one-use opening](../035-agora-topic-addressed-record-relay.md#discussion-admission)
before the root ID exists. Finalize only the actual signed root.
Before releasing its detached proof, bind the root author's line to
the final thread scope once, including for direct authors in a mixed
profile. For an opinion preserve the two-phase [advance](authorship-continuity.md#opinions).
Never require a record to contain a proof over its own final ID.

Registration cannot establish earlier authorship or prevent voluntary
sharing. A copied secret alone must not let a second participant
claim K with a different certified entitlement. Require continuity
of both hidden values even when renewing at another issuer.

### F-03. Count the entitlement in the domain {#counting}

**Candidate.** The holder proves correct evaluation of
`tag = PRF_s(scope)` to the authorized domain counter. This shorthand
assumes a unique effective secret per entitlement. If two holders
can choose the same secret, they can collide in the same scope.
Require independent enrollment guarantees or bind the effective
secret to the certified hidden entitlement as well. Test both
separation and recovery before accepting a construction. An equal
tag alone never establishes fault.

Derive the canonical scope from verified data at the counter. Bind
the proof to the current request. Separate by federation, purpose and the
logical counting authority shared by all writers of the same total.
Add the unit below. A signer, device, issuer replica or new policy
revision cannot choose a fresh namespace for an existing allowance.
Reject arbitrary scope queries. Keep the tag out of public records,
ordinary verifiers, other domains and logs. A tag links observations
within its scope. It confers no authority. The counter returns a
request-bound decision without disclosing the tag. Keep raw author
keys and participant identifiers out of that comparison, including
on direct paths. Require the same check across all modes contributing
to one total. Defer mixed counting on incompatible evidence.

| Domain | Unit and independent controls |
| --- | --- |
| [Whisper](../013-whisper-social-signal-exchange.md) | One effective source per admitted counting authority, profile, context and epoch across devices and nyms. Keep the exact matter, audience, disclosure conditions and collection rules. |
| [Opinion](authorship-continuity.md#opinions) | One active rating per verified subject and exact primary resource pair. Include direct authors, aliases and restored devices. Only a committed, admitted revision replaces it. |
| [Comment](authorship-continuity.md#threads) | One author line per holder and verified thread. Check parent, subtree rules, mute and posting budget independently on every reply. |
| Electum | Count each eligible voting unit at most once per decision, including delegated weight. P103 owns the unit and any anonymous tag. A signer's personal tag cannot stand for every represented seat. |
| [P114](../114-private-reputation-and-benefits-across-nyms.md#cap-origin) | One allowance per beneficiary, domain, cap, pinned cap rule and earning period. Reuse the proof relation independently. No common handle or dependency on a standing key. |
| Messaging | The recipient controls consent and scope. Sender limits and delivery deduplication apply separately. |

For a thread include its verified topic and final root ID. For an
opinion use the exact primary pair across topic aliases, without an
epoch. For Whisper include the counting profile, matter, audience
and epoch. Distinguish the private reservation from public `source/ref`.
After a private reset preserve exclusion of the protected signal's
own source or defer reactivation for that epoch. Retain the later
epoch [N + 1 rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule)
even when the same K is visible.

A nonce prevents presentation replay. A domain reservation prevents
a second effect under a fresh nonce. A rate limit bounds activity.
Do not use any of these as a substitute for the others. Require one
logical decision owner or disjoint, bounded spend rights for concurrent
writers. Defer when an offline writer cannot establish remaining rights.

A new proof profile can change a Whisper context digest. Never sum
old and new populations, epochs or counting audiences. Pin one
counting profile for a matter and collection interval. Require shared
uniqueness evidence before merging modes. Otherwise drain the old
collection and switch at a verified boundary. Never reinterpret an
author's earlier disclosure condition under a new rule.

### F-04. Check two kinds of linkage {#linkage}

Describe the chosen public author and the proof's permitted linkability
separately. Check the combined disclosure against the audience's policy
and the author's consent. A fresh proof cannot hide a repeated public
key. A standing author ID is the sole additional intentional public
join across the selected scopes under [AU07 and AU10](authorship-continuity.md#acceptance).
Keep grants, slots, handles and proof identifiers independent across
scopes. Repeated use of one credential inside its grant can be visible.

Reuse [P081](../081-horizontal-protocol-primitives.md#persona-proofs).
Its current [request vocabulary](../../../schemas/scoped-claim-request.v1.schema.json)
does not independently express those two choices. Version insufficient
contracts. Never silently reinterpret `linkability/max`, skip an
unknown predicate or downgrade a request. Keep `private-nym` outside
accountable use. A standing persona is ineligible for protected intake.

### F-05. Withdraw only the authorized effect {#withdrawal}

| Event | Required boundary |
| --- | --- |
| One grant expires or is revoked | Stop covered new uses. Other grants remain independent. Check continuing influence under its own rule. |
| A subject receives a scoped restriction | Through [P112](../112-nymosium.md#admission) and [P113](../113-federation-accountability-policies-and-delegated-sanction-authority.md#profile) cover every matching grant, alias, device, renewal and direct path. Leave unrelated actions and protected appeals available. |
| The persona key is compromised | Under separate authenticated key authority stop new acts with that generation across all dependent grants within a pinned bound. Issue no automatic replacement authority. Preserve other nyms and verifiable history. |

Require an admitted current key verdict in addition to grant status.
Check both before release and again at effect admission. A retirement
must cover late replies, concurrent grants and restored replicas.
If fresh evidence cannot establish either verdict, defer new use.
After a verified rotation requalify each desired grant independently.
A private reset cannot claim a public successor. Neither a reset nor
a corrected restriction restores a compromised key or spent budget.

A local mute may use a verified thread tag at its existing owner.
A participant restriction follows the private subject at eligibility,
including unused tickets, renewals and outstanding grants. A decision
covering a whole topic cannot be executed from one matter tag.
Require an independently authorized path to active source status,
such as the [existing private withdrawal path](../112-nymosium.md#admission)
where the successor matrix permits it. Refuse admission if it needs
a public topic tag, another opening or a search for sibling acts.

For an I2-like effect, a bar on new submissions leaves eligible sources
in the count. An I3-like decision also withdraws active influence in
the named topic, including contributions whose certificates expired.
Follow the original deadline, notice, appeal and correction contract.
Do not enumerate sibling acts or erase history. These are tests of a
successor profile. They grant no new sanction under P113-001 r4.

### F-06. Electum {#electum}

For [P103](../103-electum-decision-and-voting-substrate.md#ballots)
allow a persona to represent an eligible member in an open vote only
if the roster, role, signer policy and publication rule admit it.
Bind decision ID, specification digest, member or block, revision and
ballot body. Keep delegation, weight, challenge, receipts and closure
with Electum. A nym grants no seat. Preserve required attribution in
procedural roles and separate case pseudonyms.

For a secret vote a local persona choice may select a credential.
Omit the standing key, signature, succession and any linkable proof
from the ballot and receipts wherever secrecy requires it. Evaluate
anonymous participation only under P103-012 with per-decision tags.
`sealed-until-close` cannot promise anonymity after opening. Refuse an
unsupported mode before submission. Never fall back to an open ballot.

### F-07. Messaging {#messaging}

Ola can introduce herself to an existing contact as Sowa. Use a
separate opt-in, recipient-bound proof of control inside the protected
exchange, tied to the accepted relationship and a fresh challenge.
Warn that the recipient can associate the persona with their contact
and can disclose that association. No directory publication follows.

[P060](../060-messaging-middleware.md#persona-introduction) still
checks the actual sender, delegation, receiver, passport and consent.
Keep pairwise contact keys and routes. A public key, its rotation or
an introduction never creates a grant or overrides a block. Retire
the introduction independently. Preserve ordinary consented Messaging
without Nymosium. Do not copy a participant-rooted delegation into
a public proof or promise that it conceals the delegator.

### F-08. Review each new view before enrollment {#views}

P112-017 must produce a separate, versioned review against the
[Alpha matrix](../112-nymosium.md#knowledge-matrix). The table below
is a proposed delta for review. It grants no access under revision 3.

| Observer | Additional observation or risk to test |
| --- | --- |
| Author's node | Local choices, linked history and abandoned intents across devices. Inspect previews, backups and logs. |
| Eligibility | Even without a public key, repeated exact requests, timing and rare topics can identify an author. Retain the V4 warning. |
| Issuer | A reused key can group requests across operations, including intended acts never published. Separate slots cannot hide that key. |
| Registration and status owners | K, generation and commitment can link checks and changes for that key. Test unused registrations, refusals, recovery and joint views with both offices and restored replicas. |
| Domain counter | Equal tags group uses in one authorized scope. Combine alias, direct and narrow modes in tests. Public timing of a direct act may identify the holder. |
| Reader, relay or contact | Public continuity links chosen acts indefinitely. Later identification can reveal all of them. A recipient can bridge a public and private relationship. |
| Case actors, ballot and benefit owners | No new right to compare acts, locate a participant or join evidence stores. Test joint observations through receipts, errors and timing. |

For each allowed field pin role, purpose, start, deadline, deletion
test, backups and controller independence. Record residual inferences
separately from access. Include the two [retention schedules](authorship-continuity.md#retention),
blinded enrollment evidence, tags, registration and retired keys.
Reject indefinite private joins. Show actual observers and risks
before first enrollment and again on material change.
Before signing show the chosen author, audience and local examples
of linkable acts. A changed target, key, audience, policy or proof
profile requires fresh review. On refusal keep the draft private.

## Trade-offs

One key makes continuity easy to verify and concentrates exposure
to compromise. Even observers outside the intended audience can
compare leaked signed records. Separate narrow keys remain useful.
Recognizing a public author can also correlate otherwise private
benefit claims through timing. Keep [P114](../114-private-reputation-and-benefits-across-nyms.md#collection)
opt-in and independent. Neither a public persona nor a sanction
binding is a collection credential. Benefits give no publication
right, voting weight or authority to act for the beneficiary.

**Reset creates a trade-off.** A stable credential can protect an
opinion slot, a thread budget, a Whisper reservation and a benefit
cap across key loss. Issuing a fresh secret could reopen all four.
Anyone recovering that secret could also compute tags for known
scopes and compare them with retained observations. A rare reservation
under V4 may expose the rest of the author's public persona.

**Proposed default.** Try holder-controlled recovery of the original
secret and registration openings through the S026 vault. Recheck
current authority and reconcile outstanding effects. After total loss,
defer affected uses until continuity is proved or every overlapping
right and restriction has independently ended. Preserve recourse.
An opinion with no influence cutoff may prevent a safe restart
indefinitely. Loss of an opening can end use of K even if the holder
recovers the counting secret. A replacement credential must never
authorize reassignment of K.

## Failure modes and mitigations

| Failure | Response |
| --- | --- |
| Same key presented by two controllers or conflicting successors | Serialize one valid claim. Withhold contested new authority pending independent resolution. Do not transfer a prior finding. |
| Lost reply after commit | Recover the exact outcome, recheck current admission and never reallocate a committed slot. |
| Unknown profile, stale status, missing detached evidence or incomplete recovery | Defer new influence. No fallback to a participant, narrower proof, different key or weaker route. |
| A new route or aggregate cannot enforce the approved scope | Keep that path disabled. A transport receipt or historical read cannot authorize publication. |

## Open questions before admission {#feasibility}

1. Can [same-holder checks](#holder) survive rotation, loss and
   independent issuers without a readable identity bridge or permanent
   private index? Which evidence establishes first use after erasure?
2. Which authority can retire a key across grant issuers, with what
   maximum delay, and how do offline verifiers learn its current state
   without a per-act query? Who resolves competing recovery requests?
3. Can the proposed presentations enforce both linkage limits and the
   existing disclosure conditions within each consumer's proof budget?
   Require the [P104 review](../104-post-quantum-cryptographic-migration.md#persona-review)
   before freezing bytes. Reject a profile that fails its privacy bound.
4. Can a recovery quorum help the holder without gaining the ability
   to compute every tag for a known participant? A threshold OPRF is
   a research alternative. [RFC 9497](https://www.rfc-editor.org/rfc/rfc9497.html)
   describes a client and server. It supplies no threshold recovery
   mandate. Assess what a quorum with the inputs could recompute,
   including after compromise or compulsory disclosure. Recovering a
   reusable secret exceeds the authority to execute one decision.
   Exclude that path pending independent authorization and review.

### P112-018 admission gates {#gates}

Record a verdict and evidence for each gate per profile. Before Lean
pin the exact assumptions, threat model, owners, costs and expected
traces. A failed or unresolved gate stops promotion. Run the traces
again against the implementation before qualification. A model alone
cannot establish a privacy or cryptographic guarantee.

| Gate | Required evidence |
| --- | --- |
| G1. Separation | No ordinary issuance, counting or publication interface supplies a participant-to-persona mapping. Test individual and joint views, including the two offices, backups, direct acts, rare contexts and voluntary disclosures. Enforce one-act execution and measure residual inference under predeclared limits. NP01, NP09. |
| G2. Same holder | Require the full [issuance relation](#holder) and fresh challenges. Reject substituted tickets, registrations, bindings, challenges and uses, including a copied secret with another entitlement. Exact retries recover one outcome. NP02, NP06. |
| G3. Scope and reset | Prove tag correctness, stability across devices and re-enrollment and absence of an extra cross-scope join. Serialize competing secret issuances and key claims independently. Recover the old limits or defer. NP03–NP05, NP09–NP10. Apply PB05 and PB08 separately for a P114 consumer. |
| G4. Enforcement | Verify scope-local controls, subject-wide enforcement of the named operation, active influence withdrawal and recovery of unaffected rights separately. Keep grant, key and decision status independent. NP07–NP08. |
| G5. Cryptographic review | P104 must separately assess post-quantum binding, proof soundness, unforgeability, status and long-term privacy of retained transcripts, including after key retirement. Hiding one commitment says nothing about the whole archive. A short validity period alone cannot qualify a suite. NP02, NP07, NP09 and independent review. |
| G6. Sharing and loss | State what possession proves. Test copied keys, a copied secret alone, colluding signers and full voluntary sharing separately. Do not promise to distinguish a complete voluntary handover from the holder. Refuse profiles requiring that guarantee. NP02, NP10. |

## Implementation recommendations {#reuse}

Start with two working paths, a public signal and a comment. Add a
textless opinion as the counterexample to any shared rule that assumes
a reusable grant can also advance a revision. Compare the decisions
and their failure paths before extracting a shared operation.

| Existing owner | Candidate extension |
| --- | --- |
| P059, S026, applicant and P098 | Select an existing protected key reference or create a fresh narrow key. Keep local consent and generation separate from grant records. Reuse prepared operations and recovery fences. Leave the exact-use pool unchanged. |
| P015 and P112 | Reuse challenge, reservation, release, custody, status and erasure. Version the new profile. Retain the existing fresh-key refusal for old profiles. Reuse P076 only with explicit family grants. |
| P081, S043, P032 | Reuse canonical projections, typed predicates, bounded verification, signed status admission and nonce storage. Return verified facts. Each domain authorizes its own action. |
| P013, P026, P035, P041 and S023 | Use existing signed records, relay, delivery and readback. Preserve opening and advance evidence on direct copies. Keep source counts, thread ancestry and rating heads at their owners. |
| P051, S040 and P113 | Reuse scoped effects, journal, outbox, appeals and independent readback. Never build a persona-wide moderation index. |

**Candidate local values**, illustrative only. Do not serialize their
union or give one service all four views.

```text
AuthorChoice   mode, vault/key-ref, generation, consent/ref
UseRequest     federation, profile, policy/digest, action, audience,
               typed target, disclosure, candidate/digest, nonce, expiry
VerifiedUse    request/digest, signer, predicates, key and grant status,
               author visibility, proof linkability, valid interval
DomainDecision effect, expected revision, retry identity, disposition
```

Extract a pure check over verified facts only when two owners share
the same input meaning, failure outcomes and retry law. Run the same
positive and negative vectors through both implementations before
and after extraction. If they disagree, identify the owning rule
and keep the differing checks local. Separate typed target derivation
from commit adapters. An opinion needs a conditional advance on a
final ID. A reply can reuse a grant. A ballot can replace an earlier
ballot only under its decision rules.
Keep these effects out of generic verification and shared storage.
Apply Node DB01–DB11 within each owner. Commit reservations and
idempotency together locally. Reconcile cross-service effects through
durable receipts and readback. No lock spans a network call.

### Lean 4 model before implementation {#lean}

Extend the P112-002 approach where the transition laws agree.
Reuse trace and axiom checks from `node:messaging-core/lean` and
the separation of staged and effective history in `node:identity/lean`.
P112-019 must bind the following proposed pure transitions to named
production Rust owners before implementation. Names below are sketches.

| Transition | Invariant over reachable states | Discriminating trace |
| --- | --- | --- |
| P015 `admit_holder` | One secret lineage per live entitlement and one registration lineage per K. Every grant matches both at issue. | Race two secrets and keys for one subject, then two subjects for one key. Rotate and deliver a delayed renewal. |
| P112 `check_use` | No substitution of signer, grant or target. Once withdrawal is effective at the verifier, a stale success cannot authorize new use. Correction removes only the named effect. | Reorder grant withdrawal, key retirement, appeal, restore and retry. A different live grant survives a single withdrawal. |
| Domain `commit_effect` | Exact replay adds no effect. Under a shared uniqueness owner, aliases cannot add weight for the same unit. | Race two counters with different nonces. Lose the first reply, restore and retry. Allow two distinct replies under the same grant. |

Model verified proof predicates, tag consistency, bounded freshness
and serialized commits as explicit assumptions. Model history as
available, incomplete or erased. Prove refusal on uncertain continuity.
Do not assume the enrollment or counting invariant under test.
Include missing evidence and uncertain outcomes in the state space.
Prove a reachable successful trace for each transition and search for
counterexamples with each guard removed. Check for unfinished proofs
and audit axioms. Replay identical named traces through Lean and the
production functions, comparing disposition, state and observable
effects at each step. Test proof security, timing, durable writes,
erasure, metadata and real multi-node behavior independently.

Use these first diagnostic runs from Node DEV-GUIDELINES.

- **D03.** A verified key should work across admitted public kinds.
  Run NP01 through one relay and an independent reader. If an old
  verifier alone accepts the new profile, stop and fix dispatch.
- **D11.** Possession and grant checks may accept unrelated holders.
  Swap only the holder in NP02. Any success blocks the profile.
- **D13.** Fresh presentations may leak a second stable identifier.
  Hold the author fixed in NP09 and vary grants and readers. Any
  undeclared join reopens the role matrix before qualification.

## Acceptance criteria {#acceptance}

Use two participants, two devices for Ola, two issuer counters, a
relay and independent readers. Pin policy, status revisions, clocks
and declared observations. NP01–NP10 concern public authorship.
NP11–NP12 have separate activation decisions. Require qualified
issuance and verification for every proof they actually use.
Local choice alone adds no Nymosium dependency.

| ID | Scenario and required result |
| --- | --- |
| NP01 | Create Sowa offline with no grant. No public authority follows. Acquire distinct grants for a river report, a thread and a dataset. Publish all three to Agora and verify the same author independently. Repeat N05 on Alpha and refuse each unsupported path. |
| NP02 | Race two holders for one K at independent counters. At most one commits. With both signatures valid, substitute one of ticket, private reservation, sealed binding, registration, opening, status slot or credential. Repeat with a copied secret but different entitlement. Replay the proof under a fresh challenge. No grant, misattribution or final charge. Verify distinct successful grants and custody receipts for the original holder. |
| NP03 | Race two secrets and keys for one entitlement across devices. Only one secret lineage wins. Try the same chosen secret for distinct entitlements. Their effective tags must remain distinct or enrollment must fail. Try another name, reset and re-enrollment. No additional initial issue or weight. Preserve author exclusion after reset or defer. Another participant contributes one source. Check N + 1 in the next epoch, incompatible profiles and distinct audiences. No combined count or premature release. |
| NP04 | Race Sowa's textless 4 with Zimorodek's 5 and a direct rating on the same pair. Only one initial head wins. Repeat on a restored device after re-enrollment. No second slot. Commit one valid revision, lose its reply, retry and reject a swapped final-ID proof. |
| NP05 | Finalize a root, then attempt its first reply under another key or direct mode. No second line. Admit two replies on the original line with one grant and fresh proofs. Reject replay and a missing subtree grant. A reset cannot undo a mute or replenish the budget. A separate verified thread retains its own budget. |
| NP06 | Change one of kind, target, audience, issuer, action, candidate, disclosure, nonce or policy. Reject each substitution. Compare local, relay and authorized direct copies. Retried delivery cannot add weight. Preserve historical verification after expiry. |
| NP07 | Revoke only the comment grant. The rating grant remains usable with valid advance evidence. Retire Sowa's key while a renewal is in flight. All dependent new uses stop within the declared bound. Restore a stale device, repeat after authorized rotation and reject the retired generation. Zimorodek is unaffected. |
| NP08 | Repeat the [P113 withdrawal fixture](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting) with distinct nyms in W1 and W2, another topic and the author offline. I2 blocks both new submissions, including delayed copies, but preserves influence. After certificate expiry I3 removes both sources within 15 minutes of the quarantine decision. Check both effects just before, at and after the bound. At the bound stale status defers counting. Verify correction, unaffected topic and appeal, without a sibling search. |
| NP09 | Compare narrow and standing views at the offices, registration, counters, relay and readers, including an unused grant and a rejected renewal. Hold K fixed across scopes and change K within one scope. Check intended links and leakage limits. Reject excess linkage. Cancel before issuance. Withdraw consent after signing and restore an older device. No queued send without current consent. |
| NP10 | Exercise both deletion orders from AU03–AU04. Restore a stale replica. Lose the key, an opening, the secret and all material separately. Missing continuity cannot restore a limit or reassign a key. Test full sharing under G6. Replay Lean traces across restart, including uncertain commits, and compare durable state with independent readback. |
| NP11 | Cast under an admitted open profile. Try a second persona for the same seat. Exercise direct override of delegated weight. No extra weight on revision. Refuse the wrong decision or revision. Reject unsupported secrecy. For any future anonymous profile check for absent persona links in ballots, receipts and logs and one effective tag per voting unit and decision across revisions. |
| NP12 | Introduce Sowa to one consenting contact. Replay to another contact, revoke consent and retry after rotation. No new route, bypass or public join. Check participant exposure on delegated sends. Ordinary consented sends still work without Nymosium. |

## Next actions

Use [P112-017–023](../112-nymosium.md#tracker). Review holder proofs
and disclosure boundaries first. Run the public path end to end before
a separate qualification on pinned revisions. Record refusals, evidence
limits and unqualified routes. Keep Alpha N01–N18, the late-binding
experiment and the private benefit pilots independent.
