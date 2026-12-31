# P112 – Nym personas and operation proofs

Status: **Proposed, updated 2026-12-31. Post-Alpha.** F-01–F-08.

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
select an existing key. Neither late binding nor MPC is a prerequisite
for a persona. The [first MPC experiment](hidden-use-counting-experiment.md#experiment)
addresses one withdrawal path for Whisper only.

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
| Which act? | A fresh presentation covers a specific candidate and request. Recover one result on exact retry or defer on missing evidence. |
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

Use the [P112-017 lifecycle and consent boundaries](persona-privacy-baseline.md#lifecycle).
They apply to the author even when a grant is already available.

### F-02. Prove continuity at the holder {#holder}

**Research candidate for P112-018.** Let the holder prove equality in
zero knowledge. This replaces the proposed issuer-held sealed controller
index and comparison service. A party able to open that index would
have a durable lookup by persona. Keep the existing P112 continuity
authority for enrollment and its one-act execution path. Neither needs
a new persona lookup.

Use the [AnonCreds link secret](https://anoncreds.github.io/anoncreds-spec/)
as a precedent for binding credentials. Use the
[CFRG draft on BBS pseudonyms](https://datatracker.ietf.org/doc/html/draft-irtf-cfrg-bbs-per-verifier-linkability-07)
for joint input. In §§5.2 and 11.1 the signer contributes
entropy to the holder's hidden input. Separation assumes an honest
signer using distinct contributions. This does not by itself ensure
one effective secret per entitlement on renewal. Use the following
as a research candidate only. No suite or encoding is approved.
[P112-018 F-04](persona-proof-feasibility.md#relations) assigns the
checks. Include [first registration after B](persona-proof-feasibility.md#registration)
and a horizon proof before a per-use issuance request.

1. **Enroll privately.** Eligibility authenticates the participant
   and serializes one credential lineage per entitlement across all
   devices and issuers. Combine independent signer entropy with
   committed hidden holder input to certify an effective secret `s`.
   Keep the entitlement reference on the private eligibility leg.
   Neither that reference nor the signer contribution, alone or
   together, may yield `s` or a tag. Prove continuity of the effective
   secret on renewal without extending either input's retention.
   Carry every prior-generation bound. Require a reviewed hiding
   enrollment commitment and authenticated recovery of original
   continuity or apply the [reset rule](persona-privacy-baseline.md#lifecycle).
   Never index holders by their chosen input.

    For reissue to the same holder, [CFRG draft §8.1.2](https://www.ietf.org/archive/id/draft-irtf-cfrg-bbs-per-verifier-linkability-07.html#section-8.1.2)
    permits reuse of `signer_nym_entropy`. It does not specify how
    to preserve continuity across [erasure at E](persona-privacy-baseline.md#clocks).
    **Renewal decision (2026-12-30).** Submit only variant 1 for
    [P104 review](../104-post-quantum-cryptographic-migration.md#persona-review).

    - **Variant 1, candidate.** Issue over a fresh hiding commitment
      to the already certified `s`. Prove that the current credential
      covers that same `s` and the same entitlement authenticated by
      eligibility for this renewal. Keep independent signer entropy
      at enrollment. Add no new contribution to `s` on renewal.
    - **Variant 2, rejected.** Returning the original signer
      contribution from the holder would expose it to eligibility
      again after E. Even a single use could link renewal to enrollment
      if the office had kept an unauthorized copy. The current matrix
      grants no such access.

    If the secret or entitlement check fails, refuse renewal. On uncertainty
    defer. Apply the reset rule without recovering expired inputs.

2. **Register independently of use.** Bind federation F, key K,
   generation and `C_K = Commit(s; r_K)` with fresh randomness per
   key. Require control of K and proof of a current credential over
   that same `s`. Serialize first registration by K across issuers.
   Keep unused registrations private. No second per-key entitlement
   commitment is needed **if** G2 and G3 establish lineage separation
   and continuity. Otherwise stop. Never send the register a use,
   a reservation outcome or an eligibility identifier. If the key
   is only local or its status is missing, stop locally. No draft
   may trigger registration, activation or a key-specific query.
3. **Reserve before revealing.** The node reviews the intended act
   and prepares a fresh hiding commitment to K, exact use, holder
   and one-use ticket request. Bind the audience, action, disclosure,
   policy, issuer, target, limits and expiry, including topic, kind,
   schema and epoch where applicable. Before any per-use contact
   with eligibility, issuer, register, final verifier or relay,
   [reserve privately](#counting) with a fresh proof of the same
   credential and hidden request. Only the holder and counter learn
   of a refusal. A lost answer requires private reconciliation.
   Never disclose K to ask whether a reservation would succeed.
4. **Qualify and redeem.** Only a successful reservation permits
   [private issuance](../112-nymosium.md#issuance). Prove that the
   authorized holder and exact use match that reservation, the
   participant-authorized request, ticket and `sealed/binding`.
   The counter sees the use only as a hidden input. In the r2
   control, eligibility authenticates clear use after preparation.
   This [fails G1](persona-proof-feasibility.md#inference) for a
   sole identifiable author. In [both H profiles](persona-privacy-hidden-use.md#issuance)
   eligibility checks a signed hiding commitment, target-independent
   quotas and permission at qualification only. The issuer alone
   serializes the spend. Verify [round clearance](persona-privacy-hidden-use.md#rounds)
   locally at consumption, release and new use. Never signal later
   use to eligibility. Keep target-dependent counts at each private
   owner. Reject stale or incomplete state. Keep participant signatures and
   entitlement references private. At redemption prove that the
   credential matches the ticket's holder, `C_K` opens to that same
   `s` and the presenter controls K. Bind the fresh issuer challenge,
   registration and generation, ticket, opening, binding digest,
   reply key and exact use. No tag, counter query or losing outcome
   reaches the issuer. Use independently randomized presentations
   of success, never a shared reservation serial. Verify the whole
   relation before consuming the ticket. Preserve P112's custody
   and release fences, fresh status slot and private binding per
   certificate. Deposit only the one-use opening with the required
   evidence. Exclude `s`, registration openings and tag proofs.
5. **Present.** Bind the certified key, grant, reviewed candidate,
   action, audience, policy and fresh nonce together. Verify the outer
   signature before nonce consumption. Recompute the exact use and
   check fresh status at each boundary. Carry detached final-ID evidence
   where required. Reconcile exact retries without a second effect.
   If evidence is no longer available, defer.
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

Each reply under a reusable grant still needs its own budget check
before release. Reuse local rights only when exclusively allocated.
No issuer callback is required on a hit. No existing line can be tested
through the one-use opening. The independent final verifier
supplies a fresh hiding attestation of the verified root or opinion
ID. The counter commits against it without learning the recognizable ID.
Release detached evidence only after a unique commit. Use distinct
[preparation and commit permits](persona-privacy-baseline.md#views).
A reservation alone cannot prove a signed ID was committed.
For joint reply decisions test [P112-018 F-05](persona-proof-feasibility.md#commit)
separately. Coordination adds a purpose outside the current T view.
Only `r2+hold` and `H+hold` admit the [local hold](persona-privacy-hidden-use.md#local-resolution).
Require local readiness at each writing owner. Reads add no hold.
Loss after readiness can consume capacity without authorizing
publication. In all four configurations a committed but unpublished
entry cannot serve as a visible predecessor.
No issuer or relay learns a private comparison failure. A design that
lets a holder bypass preparation or test another author's slot fails G1.

Registration cannot establish earlier authorship or prevent sharing.
A copied holder input alone must not confer another entitlement's
registration or counting rights.

### F-03. Count the entitlement in the domain {#counting}

**Candidate.** Prove correct evaluation of `tag = PRF_s(scope)`
for the effective certified secret. This notation defines an equality
requirement. Require independent signer input across entitlements,
one continuing secret within a lineage and no common public handle.
The counter checks the [lineage horizon](persona-privacy-baseline.md#lifecycle)
for its own scope. An equal tag alone never establishes fault.

Reserve one conditional change under the expected private head or
budget before revealing the chosen author. Verify the credential,
fresh challenge, scope, permitted operation and same hidden request.
Hide caller identity, routing identifiers and the candidate from
counter metadata. A transport exposing the attempt to the relay
fails NP04. Keep the proof on a [P104-reviewed channel](../104-post-quantum-cryptographic-migration.md#persona-review).
Compare only a domain-separated digest such as `H(scope, tag)`
over canonical, unambiguously framed inputs. A digest still links
equal inputs in its scope. Apply the
[separate deletion clocks](persona-privacy-baseline.md#clocks).

**Choose the proof per domain.**
[P104](../104-post-quantum-cryptographic-migration.md#persona-review)
distinguishes two verifier views.

- **A. Holder proves the digest.** Keep the tag at the holder. Prove
  the certified scope relation and digest computation together,
  for example in a general zero-knowledge circuit. Budget the hash
  inside the proof. If credential and circuit proofs are separate,
  require a commit-and-prove bridge for the same hidden `s` under
  the same scope, request and challenge. Two individually valid
  proofs do not establish that equality. Avoid a reusable public
  commitment. P112-017 requires A.
- **B. Verifier sees a transient tag.** Verify it on an authenticated
  post-quantum channel, hash immediately and discard the tag. A live
  compromised counter could archive it despite later erasure. Only
  the separate [P114 cap candidate](../114-private-reputation-and-benefits-across-nyms.md#cap-origin)
  considers B here. P112 would need a new matrix review before use.

Erase incoming private proof transcripts on return, refusal or crash.
Never fall back from A to B when a proof fails or exceeds budget.

Serialize overlapping preparations, including those for direct
authors. Bind positive evidence to just this request and deadline.
Reserve, finalize once, or release only on proven non-commit.
After a timeout recover the same outcome or defer. Respect Q even
on uncertain handoff. Never expose a private failure by an issuer
lookup, public cancellation, change to visible capacity or reuse of
an identifier. Outside the two private views a denial must look
like local abandonment. Distinguish it from a later refusal on
independent grounds, such as a revoked grant. A later check must
never rerun the losing comparison in a key-bearing request.

Prove the canonical scope from verified data to the counter without
a recognizable act or root ID. Bind the proof to the current request.
Separate by federation, purpose and the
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
| [Opinion](authorship-continuity.md#opinions) | One active rating per verified subject, primary pair and shared rating epoch. Include direct authors, aliases and restored devices. Within the epoch only an admitted committed revision replaces it. At expiry all readers remove its weight. |
| [Comment](authorship-continuity.md#threads) | One author line per holder and verified thread until its common reply deadline. Check parent, subtree rules, mute and posting budget independently on every reply. Thereafter allow history only. |
| Electum | Count each eligible voting unit at most once per decision, including delegated weight. P103 owns the unit and any anonymous tag. A signer's personal tag cannot stand for every represented seat. |
| [P114](../114-private-reputation-and-benefits-across-nyms.md#cap-origin) | One allowance per beneficiary, domain, cap, pinned cap rule and earning period. Reuse the proof relation independently. No common handle or dependency on a standing key. |
| Messaging | The recipient controls consent and scope. Sender limits and delivery deduplication apply separately. |

For a thread bind the verified topic, final root and authenticated
closing round. For an opinion bind the exact primary pair across
topic aliases and its [shared rating epoch](authorship-continuity.md#opinions).
Never derive it from a certificate. In mixed counts direct authors
also need a credential over `s`. They need no standing key. For
Whisper include the counting profile, matter, audience and epoch.
Distinguish the private reservation from public `source/ref`.
After a private reset preserve exclusion of the protected signal's
own source or defer reactivation for that epoch. Retain the later
epoch [N + 1 rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule)
even when the same K is visible. P013 counts admitted sources.
Keep that observation separate from private reservation. NP03 uses
a separate protected control for the exclusion rule. Neither a
standing persona for protected intake nor a callback to the private
counter is permitted.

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
| One grant expires or is revoked | Stop covered new uses. Other grants remain independent. Check continuing influence under its own rule. See [F-06](#electum) for a completed vote. |
| A subject receives a scoped restriction | Through [P112](../112-nymosium.md#admission) and [P113](../113-federation-accountability-policies-and-delegated-sanction-authority.md#profile) cover every matching grant, alias, device, renewal and direct path. Leave unrelated actions and protected appeals available. |
| The persona key is compromised | Under separate authenticated key authority stop new acts with that generation across all dependent grants within a pinned bound. Issue no automatic replacement authority. Preserve other nyms and verifiable history. |

Require an admitted current key verdict in addition to grant status.
Check both before release and again at effect admission. A retirement
must cover late replies, concurrent grants and restored replicas.
If fresh evidence cannot establish either verdict, defer new use.
After a verified rotation requalify each desired grant independently.
A private reset cannot claim a public successor. Neither a reset nor
a corrected restriction restores a compromised key or spent budget.

A reader may filter a recognized thread line locally. For a binding
mute demonstrate [targeting after publication](persona-proof-feasibility.md#mute)
while the author is absent. A reader's filter alone fails that test.
Compare checking the verified public line before final attestation
with sealing a token for the mute owner at admission. Neither path
has authority under the current matrix.
A participant restriction follows the private subject at eligibility,
including unused tickets, renewals and outstanding grants. A decision
covering a whole topic cannot be executed from one matter tag.
Require an independently authorized path to active source status,
such as the [existing private withdrawal path](../112-nymosium.md#admission)
where the successor matrix permits it. Refuse admission if it needs
a public topic tag, another opening or a search for sibling acts.
For H test [selective withdrawal](persona-privacy-hidden-use.md#withdrawal)
after lease expiry without classifying handles by topic at eligibility
or returning the matched subset. A hidden request alone proves no
ability to execute a later order.
For both P013 purposes test the
[private threshold decision](private-threshold-counting.md#contract)
without returning individual status verdicts. Record separate
evidence for [each consumer](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers).
Require separate [first-emission tests](hidden-use-counting-experiment.md#coordination-acceptance)
for coordination in H. No result crosses purposes.

For an I2-like effect, a bar on new submissions leaves eligible sources
in the count. An I3-like decision also withdraws active influence in
the named topic, including contributions whose certificates expired.
Follow the original deadline, notice, appeal and correction contract.
Do not enumerate sibling acts or erase history. These are tests of a
successor profile. They grant no new sanction under P113-001 r4.

A withdrawal can link two entire standing histories. Reuse P015-014
status distribution and the [five-minute rounds](alpha-baseline.md#clocks).
Mix unrelated changes in scheduled cohorts, with padding and empty
rounds. Apply the same discipline to corrections. Never wait for
cover past the original 15-minute limit. Suspend stale counting.
Test sparse rounds too. Show [PV3](persona-privacy-baseline.md#inference)
before enrollment. A later correction cannot undo the inference.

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

**Joint review with P103-021, 2026-12-31.** The
[publication matrix](persona-privacy-baseline.md#views) excludes ballot
views. Before NP11, specify a separate view for the snapshot, ballots,
receipts and their combination with earlier public acts. Use the
[P115 observer fixtures](../115-scoped-subjects-and-identity-presentation.md#pilot-c)
to test refusal before publication and informed consent to any permitted
link. An eligible voter cannot be dropped to avoid a disclosure decision.

**Timing revision, accepted 2026-12-31.** The
[P103 admission rule](../103-electum-decision-and-voting-substrate.md#persona-admission)
settles the [timing question](../115-scoped-subjects-and-identity-presentation.md#ballot-time)
from the joint review. Freeze the verdict for each admitted revision.
Apply [F-05](#withdrawal) at release and on each new revision at the instance.
Serialize admission with locally effective restrictions. A prior check
on the sending device cannot authorize a delayed arrival.

Use [§5](../112-nymosium.md#admission) for freshness, the withdrawal
bound and uncertainty. A later report of an earlier restriction requires
checking the historical basis against that bound. Distinguish an
admission under a permitted offline lease from a known restriction
ignored at admission or a stale lease. Preserve the evidence for review.
A later status snapshot alone cannot prove what the instance knew then.

Recount uses the recorded basis. No renewal can authorize a past
refusal. Grant withdrawal alone cannot change an admitted revision.
Preserve [P103 key checks](../103-electum-decision-and-voting-substrate.md#bundles)
and the consumer's independent decision. Keep private status evidence
out of public ballots, receipts and logs. Review the verifier and
auditor views together with the public views above. Live persona
voting remains closed pending P103-021, P103-022 and P112-022.

**Access and evidence revision, 2026-12-31.** Extend the timing decision
above with [P103's access review](../103-electum-decision-and-voting-substrate.md#persona-access).
Show the cutoff, exact audience and publication channel, ordinary
path and any risk of losing a first vote or revote before consent.
Declining a persona never authorizes release of the participant key.
If the sole presentation becomes unusable, keep the unit eligible.
Ordinary certificate expiry after admission preserves that use while
preventing another use of the expired certificate. Independently
check any key-authority role under P103 §10.1.

Review [P103-022](../103-electum-decision-and-voting-substrate.md#persona-evidence)
with three distinct views. Public observers receive only permitted
artifacts and references. The voter receives private signed dispositions
for authenticated attempts, distinguishing refusal from deferral.
Authorized auditors receive the historical inputs needed for independent
reconstruction. Test digest matching, disclosure by the voter and joins
across views under [SS07](../115-scoped-subjects-and-identity-presentation.md#observer-checks).
If the required evidence cannot be verified within the permitted views,
keep the mode closed.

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

[P112-017 revision 2](persona-privacy-baseline.md#revision-2) freezes
the [additional views](persona-privacy-baseline.md#views) for the
post-Alpha design. The [Alpha matrix](../112-nymosium.md#knowledge-matrix)
stays at revision 3 and grants no additional access.
Compare the [four configurations](persona-privacy-hidden-use.md#profiles)
and their [V4 and PV2 disclosures](persona-privacy-hidden-use.md#inference)
separately. No shared mandate, consent or digest.

| Observer | Additional observation or risk to test |
| --- | --- |
| Author's node | Local choices, linked history and abandoned intents across devices. Inspect previews, backups and logs. |
| Eligibility | The floor links generations within a live entitlement. Exact requests and rare topics can identify an author. In H profiles compare identical qualifications with and without redemption. Test inference from public timing, restrictions, issuer selection and permission results. |
| Issuer | A reused key can group requests across operations, including intended acts never published. Separate slots cannot hide that key. |
| Registration and status owners | The register sees K, generation and commitment. Status sees K and current state. Each can link changes for that key. Test unused registrations, refusals, recovery and joint views with both offices and restored replicas. |
| Domain counter | Equal digests group uses in one authorized scope. A rare closing round or rating phase can narrow the possible scopes. Only the holder and counter see a denied reservation. Combine alias, direct and narrow modes in tests. Public timing of a direct act may identify the holder. |
| Status observer | Compare W1 and W2 on withdrawal and correction. Correlated changes can link two standing histories even without a case record. |
| Reader, relay or contact | Public continuity links chosen acts indefinitely. Later identification can reveal all of them. A recipient can bridge a public and private relationship. |
| Case actors, ballot and benefit owners | No new right to compare acts, locate a participant or join evidence stores. Test joint observations through receipts, errors and timing. |

Apply the [control tests](persona-privacy-baseline.md#control) and
[consent order](persona-privacy-baseline.md#consent) on all paths.
Show actual observers and residual inferences before enrollment
and on material change. Before signing show the author, audience
and local examples of linkable acts. On refusal keep the draft private.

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
scopes and compare them with retained observations. An issuance request
for a rare use may expose the rest of the author's public persona.

**Proposed default.** Try holder-controlled recovery of the original
effective secret and registration openings through the S026 vault. Recheck
current authority and reconcile outstanding effects. After total loss,
each domain must verify its own [horizon](persona-privacy-baseline.md#lifecycle)
or defer. Eligibility alone cannot clear a private constraint.
Preserve recourse.
The [eligibility floor](persona-privacy-baseline.md#lifecycle)
survives enrollment erasure while the entitlement lasts. A reset
can still block use until a new epoch or thread. Loss of an opening
can end use of K even if the holder recovers the counting secret.
A replacement credential must never authorize reassignment of K.

## Failure modes and mitigations

| Failure | Response |
| --- | --- |
| Same key presented by two controllers or conflicting successors | Serialize one valid claim. Withhold contested new authority pending independent resolution. Do not transfer a prior finding. |
| Lost reply after commit | Recover the exact outcome within the retention limits or defer. Recheck current admission. Never reallocate a committed slot. |
| Unknown profile, stale status, missing detached evidence or incomplete recovery | Defer new influence. No fallback to a participant, narrower proof, different key or weaker route. |
| A new route or aggregate cannot enforce the approved scope | Keep that path disabled. A transport receipt or historical read cannot authorize publication. |

## Open questions before admission {#feasibility}

1. Can [variant 1](#holder) prove continuity of both the certified
   secret and the authenticated entitlement across E, issuer changes
   and recovery without reconstructing erased inputs?
   Can [same-holder checks](#holder) survive rotation, loss and
   independent issuers without a readable identity bridge or permanent
   private index? Which evidence establishes first use after erasure?
2. Which authority can retire a key across grant issuers, with what
   maximum delay, and how do offline verifiers learn its current state
   without a per-act query? Who resolves competing recovery requests?
3. Which [proof family](#counting) meets each domain's disclosure
   and cost limits? Compare A's circuit costs with B's transient
   exposure under live compromise. Can the selected profile enforce
   both linkage limits and the existing disclosure conditions?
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

Use the [P112-018 verdicts](persona-proof-feasibility.md#verdicts)
for each purpose and the combined path. Before Lean pin the exact
assumptions, threat model, owners, costs and expected traces.
A failed or unresolved gate stops promotion. Run the traces again
against the implementation before qualification. A model alone
cannot establish a privacy or cryptographic guarantee.

| Gate | Required evidence |
| --- | --- |
| G1. Separation | No ordinary role outside the holder obtains a participant-to-persona mapping through issuance, refusal, status, sanction, correction or retained archives. Recovering a reusable secret exceeds the authority to execute one decision. Refuse shared control, undeclared joins or excess inference. Compare private denial with abandonment for eligibility, issuer, register, key status, final verifier, relay and readers, including a single previous author. Compare other counters against matched abandonment on a partial refusal. Repeat the exact-use counterexamples for Whisper, ratings and threads. For both H profiles repeat target enumeration and the swapped-holder controls with X2. Compare eligibility traces for used and unused tickets, including cleanup. Test collusion and voluntary disclosure separately. NP01, NP04–NP06, NP08–NP10. |
| G2. Same holder | Require the full [issuance relation](#holder) and fresh challenges. Reject substituted tickets, registrations, bindings, challenges and uses, including a copied holder input with a different signer contribution. Check continuity of the effective secret and the authenticated entitlement on renewal. Require one result for exact retries with authoritative evidence. Defer on uncertainty. NP02, NP03, NP06. |
| G3. Scope and reset | Prove tag correctness, stability across devices and re-enrollment and absence of an extra cross-scope join. Serialize competing secret issuances and key claims independently. Recover the old limits or defer. NP03–NP05, NP09–NP10. Apply PB05 and PB08 separately for a P114 consumer. |
| G4. Enforcement | Verify scope-local controls, subject-wide enforcement of the named operation, active influence withdrawal and recovery of unaffected rights separately. Keep grant, key and decision status independent. Require a binding mute to stop posting even after the publication grant expires. NP05, NP07–NP09. |
| G5. Cryptographic review | Require [P104](../104-post-quantum-cryptographic-migration.md#persona-review) review of binding, soundness, unforgeability, status, post-quantum transport to counters and long-term privacy under many scopes, later compromise and archive capture. Pin A and its observation and cost limits per purpose and configuration. Include hidden qualification, round clearance, readiness and withdrawal where applicable. Review B separately for P114. For A check that credential, hidden tag and digest computation use the same `s`. Review the commit-and-prove bridge and its cost for split proofs, including consistent secret encoding and challenge binding. For B evaluate capture during verification separately from storage. Forbid B in the current P112 matrix. Persist only scoped digests for comparison, erase private proofs and test restored media. A digest or short lease alone gives no such guarantee. NP02, NP07, NP09–NP10. |
| G6. Sharing and loss | State what possession proves. Test copied keys, a copied secret alone, colluding signers and full voluntary sharing separately. Do not promise to distinguish a complete voluntary handover from the holder. Refuse profiles requiring that guarantee. NP02, NP10. |

## Implementation recommendations {#reuse}

Start with two working paths, a public signal and a comment. Add a
textless opinion as the counterexample to any shared rule that assumes
a reusable grant can also advance a revision. Compare the decisions
and their failure paths before extracting a shared operation.

| Existing owner | Candidate extension |
| --- | --- |
| P059, S026, applicant and P098 | Select an existing protected key reference or create a fresh narrow key. Keep local consent and generation separate from grant records. Reuse prepared operations and recovery fences. Leave the exact-use pool unchanged. |
| P015 and P112 | Keep private domain preparation ahead of ticket issuance. Reuse challenge, release, custody, status and erasure. Version the new profile. Retain the existing fresh-key refusal for old profiles. Reuse P076 only with explicit family grants. |
| P081, S043, P032 | Reuse canonical projections, typed predicates, bounded verification, signed status admission and nonce storage. Return verified facts. Each domain authorizes its own action. |
| P013, P026, P035, P041 and S023 | Use existing signed records, relay, delivery and readback within [Q and P](persona-privacy-baseline.md#clocks). Preserve opening and advance evidence on authorized direct copies. Keep source counts, thread ancestry and rating heads at their owners. |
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
| P015 `admit_holder` | One secret lineage per live entitlement and one registration lineage per K. Every grant matches both at issue. | Race two secrets and keys for one subject, then two subjects for one key. Rotate and deliver a delayed renewal. Erase E and reset twice under M. The floor cannot decrease. |
| P112 `check_use` | No substitution of signer, grant or target. Once withdrawal is effective at the verifier, a stale success cannot authorize new use. Correction removes only the named effect. | Reorder grant withdrawal, key retirement, appeal, restore and retry. A different live grant survives a single withdrawal. |
| Domain `reserve_use` | No author-bearing event for a denied request. No second grant of the same conditional change. | Compare abandon and deny traces, then crash between a private success and ticket issue. Reconcile within Q or defer. |
| Domain `commit_effect` | Exact replay adds no effect. Under a shared uniqueness owner, aliases cannot add weight for the same unit. | Race replicas of one counter with different nonces. Lose the first reply, restore and retry. Allow two distinct replies under the same grant. Cross the rating and thread cutoffs with a late first author. |

For NP11 compose `check_use` with Electum's durable admission in
[P115's SS04 traces](../115-scoped-subjects-and-identity-presentation.md#ballot-laws).
Model a restriction arriving between release and admission, a lost
receipt and status learned only after closure. Compare the instance's
evidence at admission with the authorized auditor's reconstruction.
Include the [access and evidence traces](../115-scoped-subjects-and-identity-presentation.md#ballot-review).
This extension belongs to P112-022. Earlier pilots remain independent.

For admitted H profiles model one issuer spend, round expiry and
local clearance on both paths. Contrast X2 under a fixed policy
with expiry at a fixed revision. Compare offline I2 and I3 after
grant expiry with an unrelated topic unchanged. For admitted hold
profiles check the no-debit path before readiness, the one-unit
hold on uncertainty after it and erasure at U. No read can create
a hold. Model the commit-only controls separately.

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

Use two participants, two devices for Ola, two issuance endpoints,
a relay and independent readers. Pin policy, status revisions,
clocks and declared observations. NP01–NP10 concern public authorship.
NP11–NP12 have separate activation decisions. Require qualified
issuance and verification for every proof they actually use.
Local choice alone adds no Nymosium dependency. Use the
[P112-017 r2 fixtures](persona-privacy-baseline.md#vectors) together
with the comparisons below and the [P112-018 cases](persona-proof-feasibility.md#vectors).
Run [profile comparisons](persona-privacy-hidden-use.md#vectors) independently.
Record the intended observers as well as the decision for each step.

| ID | Scenario and required result |
| --- | --- |
| NP01 | Create Sowa offline with no grant. No public authority follows. Acquire distinct grants for a river report, a thread and a dataset. Publish all three to Agora and verify the same author independently. Repeat N05 on Alpha and refuse each unsupported path. |
| NP02 | Race two holders for one K at two replicas of the same key register. At most one commits. With both signatures valid, substitute one of ticket, private reservation, sealed binding, registration, opening, status slot or credential. Repeat with a copied secret but different entitlement. For a split A proof, splice a valid credential presentation for one holder to a valid digest proof for another under the same challenge and scope. Refuse before reservation. Require a matching positive control. Replay the proof under a fresh challenge. No grant, misattribution or final charge. Verify distinct successful grants and custody receipts for the original holder. |
| NP03 | Race enrollments from two devices. Only one lineage wins. Give two distinct entitlements identical holder input and independent signer entropy. Require two different effective secrets and scope digests. Test [variant 1](#holder) at another endpoint before, at and after the original E. Require the same `s` under the same authenticated entitlement or defer on uncertainty. Present a copied credential and its matching `s` under a different valid entitlement. Refuse renewal. Reject variant 2 before requesting the old contribution. Never copy signer input into a later retention window. After a refused reset renew the new generation and require the same refusal in the overlapping scope. Reject a substituted secret, signer contribution, entitlement or hidden generation as continuity. Re-enrollment or repeated reset creates no new weight. Preserve author exclusion or defer. Another participant contributes one source. Check N + 1 in the next epoch, incompatible profiles and distinct audiences. No combined count or premature release. |
| NP04 | Race Sowa's textless 4 with Zimorodek's 5 and a direct rating on the same pair. Only one initial head wins. Repeat on a restored device. Run the [private refusal comparison](#private-refusal). Commit one valid revision, lose its reply, retry and reject a swapped final-ID proof. Run AU03 across the shared rating cutoff with a returning holder and an independent first author. |
| NP05 | Finalize a root, then attempt its first reply under another key or direct mode. No second line. Admit two replies on the original line with one grant and fresh proofs. Reject replay and a missing subtree grant. A reset cannot undo a mute or replenish the budget. A separate verified thread retains its own budget. Repeat AU04 at common close with unused allowance and a late first author. |
| NP06 | Change one of kind, target, audience, issuer, action, candidate, disclosure, nonce or policy. Reject each substitution. Compare local, relay and authorized direct copies of one nym-signed act. Under [F2F10](../042-inter-node-artifact-channel.md#f2f-acceptance) authorize only the relay. No peer probe or offer. A peer forwarding a copy is no proof of authorship. Retried delivery cannot add weight. Preserve historical verification after expiry. |
| NP07 | Revoke only the comment grant. The rating grant remains usable with valid advance evidence. Retire Sowa's key while a renewal is in flight. All dependent new uses stop within the declared bound. Try activating a successor while an old offline verdict can still authorize use. Defer until fenced. Restore a stale device, repeat after authorized rotation and reject the retired generation. Zimorodek is unaffected. |
| NP08 | Repeat the [P113 withdrawal fixture](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting) with distinct nyms in W1 and W2, another topic and the author offline. I2 blocks both new submissions, including delayed copies, but preserves influence. After certificate expiry I3 excludes both sources from each live count within 15 minutes of the quarantine decision. Follow the [H checks](persona-privacy-hidden-use.md#vectors) for private exclusion and reader proof. Check both effects just before, at and after the bound. At the bound stale status defers counting. Verify correction, unaffected topic and appeal, without a sibling search. Run the [public comparison](#public-correlation). |
| NP09 | Compare narrow and standing views at the offices, registration, counters, relay and readers, including an unused grant and a rejected renewal. Hold K fixed across scopes and change K within one scope. Check intended links and leakage limits. Reject excess linkage. Cancel before issuance. Withdraw consent after signing and restore an older device. No queued send without current consent. Cancellation after commit leaves the slot occupied. |
| NP10 | Exercise both deletion orders from AU03–AU04. Restore a stale replica. Lose the key, an opening, the secret and all material separately. Missing continuity cannot restore a limit or reassign a key. Test full sharing under G6. Under G5 reject a raw tag even at counter input. Inspect private archives for tags and proof transcripts. Exercise floor erasure and measure Q expiries under the shared schedule. Replay Lean traces across restart, including uncertain commits, and compare durable state with independent readback. |
| NP11 | Cast under an admitted open profile. Exercise [C1–C5](../115-scoped-subjects-and-identity-presentation.md#pilot-c), including nonresponse, certificate expiry, sole-signer loss, private responses and restricted recount. Try a second persona for the same seat. Exercise direct override of delegated weight. No extra weight on revision. Run [SS04a–f](../115-scoped-subjects-and-identity-presentation.md#ballot-laws), including grant withdrawal between revisions, key compromise and independent consumer refusal. Refuse the wrong decision or revision. Reject unsupported secrecy. For any future anonymous profile check for absent persona links in ballots, receipts and logs and one effective tag per voting unit and decision across revisions. |
| NP12 | Introduce Sowa to one consenting contact. Replay to another contact, revoke consent and retry after rotation. No new route, bypass or public join. Check participant exposure on delegated sends. Ordinary consented sends still work without Nymosium. |

### NP04. Private refusal {#private-refusal}

Ola's only prior rating of M is a 4 as Sowa. Repeat with her direct
4 instead. Restore the second device with Zimorodek already registered.
Hold registrations, clocks, public inputs and unrelated traffic fixed.
Repeat with a new local key only. Stop both runs before any external
call. Register and activate independently, then repeat A and B.

- In A abandon a draft 5 locally. In B attempt the same initial 5
  through another replica of the same counter. Deny B privately.
  No ticket, key-bearing query, public change, relay event or outward
  cancellation. Compare the G1 observers separately and together.
  Require identical protocol observations, including errors and
  scheduled output. Include traffic correlation under the declared
  transport model.
- Insert an issuer-visible denial and repeat with a rejection receipt
  at the relay. Detect each leak. Run both winning orders under a
  race and compare each loser with its absence. An uncertain reply
  cannot cause an issuer probe. A distinct authorized holder may rate M.
- Lose a reservation reply before commit. Distinguish proven release
  from an uncertain commit. Test both
  [permit phases](persona-privacy-baseline.md#vectors) independently.
  After Q refuse a fresh commit with the old preparation.

### NP08. Public correlation {#public-correlation}

Under the [P113 AP06 schedule](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting)
use `t_K` for the quarantine instant and K for a signing key. Set the
test epoch to `[t_K − 12 h, t_K + 12 h)`. Publish fresh signals at
`t_K − 1 h` and let the certificates expire before `t_K`. Check both
sources still count just before `t_K`. Verify withdrawal by
`t_K + 15 min`.

Use different standing keys with distinct prior histories. Compare
a shared holder against independent holders under the same public
prehistory. Run ordinary five-minute rounds with unrelated changes,
then the sparse pair alone. Include an unaffected key in Z. Repeat
on correction within the epoch and again at epoch end. Remove only
the corrected constraint. No expired grant or ended influence period
revives. Give observers the public archive and timed status outputs.
Record candidate pairs before and after each round and the accuracy
of matching W1 to W2 against the known fixture. Include X2 separately.
A sparse round may isolate the pair. Require detection and disclosure
of this control. In the [retained r1 model](hidden-use-counting-experiment.md#execution)
use MH03 to derive MV1 from the release outcome. In HC08 compare
[first-emission timing](private-threshold-counting.md#emission-inference)
alone and alongside disclosure, including both owners' views.
In H only the synthetic reference checks the individual
withdrawals. Keep public I3 slot changes solely as a comparison
outside the tested path. Against a known effect compare the owner's
[inventory and decision history](private-threshold-counting.md#owner-view)
with the evidence available to independent recipients at commit.
Never extend the bound for cover. Reject an excess over the
predeclared limit even if withdrawal succeeds.

For [P112-025 r2](hidden-use-counting-experiment.md#action-reference)
run HA02 independently. I3 removes eligible influence on an
invitation or reminder. Neither action attests eligibility.
Verify the private comparison in the synthetic model. In NP09
apply [MS05](private-threshold-counting.md#suggestion-tests) to
the finite record per person and group. Separate two-group costs,
residual timing and voluntary responses. Independent release never
consults this count.

## Next actions

Follow the [P112-018 handoff](persona-proof-feasibility.md#handoff)
in the [tracker](../112-nymosium.md#tracker). Review the private
and public paths separately before composing them.
Run the public path end to end before a separate qualification on
pinned revisions. Record refusals, evidence limits and unqualified
routes. Keep Alpha N01–N18, the late-binding experiment and the
private benefit pilots independent.
