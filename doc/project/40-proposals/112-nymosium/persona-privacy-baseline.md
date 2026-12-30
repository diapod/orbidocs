# P112-017 – Persona privacy baseline

Status: **Design frozen, revision 2, 2026-12-30. Post-Alpha.**
Synthetic inputs only. F-01–F-08 here are the P112-017 review findings.
The [profile decisions](nym-personas-and-operation-proofs.md#persona)
have their own numbering.

Based on:

- [Challenge 002](../../10-challenges/002-sybil.md)
- [P112-001 r3](alpha-baseline.md#revision-3) and [P112-014 scope and retention review](authorship-continuity.md#scope-retention-review)
- [Article X.2](../../../normative/40-constitution/en/CONSTITUTION.en.md#const:art-10.2)
  and [Article X.7](../../../normative/40-constitution/en/CONSTITUTION.en.md#const:art-10.7)

## Revision history {#revisions}

**Revision 1 (2026-12-29), superseded by [revision 2](#revision-2).**
The 27 × 25 matrix used enrollment evidence for reset checks. Once E
expired, a returning holder could no longer prove when the earlier
authority ended.

### Revision 2 (2026-12-30) {#revision-2}

P112-017 freezes F-01–F-08 at the design level. The [27 × 26 matrix](#views)
preserves all 273 Alpha cells and sets the limits for the new profile.
The freeze covers [PV1–PV4](#inference), [actual control](#control),
[key and credential lifecycles](#lifecycle), [erasure deadlines](#clocks),
[consent](#consent), [activation](#activation) and the expected
[NP01, NP04 and NP07–NP10 observations](#vectors).

Revision 2 separates `lineage-floor` under M from evidence erased at E.
It adopts the rating and reply windows from
[P112-014 r2](authorship-continuity.md#scope-retention-review),
aligned preparation and the digest-only counter view. Recompute the
complete activation input for any future mandate. A revision 1
approval or digest cannot authorize revision 2. Alpha stays at r3.

### Profile H on r2, draft 1 (2026-12-30) {#h-profile}

The [profile review](persona-privacy-hidden-use.md#profiles) separates
hidden use from local holds at Q. It neither supersedes revision 2
nor changes Alpha. In this baseline, r3 always means P112-001 r3.
The [new comparisons](persona-privacy-hidden-use.md#vectors) are
separate from the frozen acceptance inputs below.

## Executive summary

Ola can choose to make three acts recognizable as Sowa. That choice
gives no service permission to learn who Sowa is. If she tries to
rate the same resource as Zimorodek, only her node and a private
counter may observe the duplicate attempt. Reserve before revealing
the author to an issuer, even when the previous rating was direct.

## Context and problem

A private refusal, a simultaneous withdrawal or a recovered backup
can disclose as much as a published key. Test who can combine facts
on both success and refusal. A public key can remain recognizable
after private state expires. A permanent register of private links
would defeat the purpose of erasure.

## Design decision {#proposed-decision}

### F-01. Successor matrix {#views}

Use the exact [r3 IDs](../076-federation-identity-and-network-selector/nymosium-policy-references.md#view),
[273 cells](../112-nymosium.md#knowledge-matrix),
[X1–V4](../112-nymosium.md#view-exceptions) and [clocks](alpha-baseline.md#clocks)
as the input. Preserve every original ceiling for the original
operation. For standing acts `nym` includes K wherever that nym was
already visible. `commitment` still means the one-use issuance
commitment and `handle` the redemption handle. Neither may carry
enrollment or registry data. Apply this delta only to the new profile.

1. Append the roles and fields below by ID. Start **every** new cell
   at `none` (–). Replace only the named cells. Each row authorizes
   only the stated recipient and purpose, including replicas and logs.
   T retains the r3 meaning. Other codes end at [these clocks](#clocks).
2. The table covers the pseudonymous publishing path from local
   choice to verification. A separate direct-author control shows
   its participant publicly under its existing rule. Never import
   that field into a nym verification or counter view. Compare both
   modes at the same counter. Both require the holder credential.
   Only standing keys require registration. Recipient, ballot and
   benefit views need independent admission outside this matrix.
3. On any unknown field, role, clock or excessive view refuse the
   affected operation **before** disclosing it. Preserve authorized
   historical reads, filing and correction. A new fact, derived ID,
   join, purpose or longer clock requires another review.

| New field | Maximum meaning |
| --- | --- |
| `lineage` | Private enrollment commitment, signer contribution and evidence for this credential alone. |
| `lineage-floor` | One private entitlement reference, monotone generation and confirmed upper bound on the end of prior authority, or explicit `unknown`. No secret, holder input, signer contribution, participant key, K, tag, use or case. |
| `secret` | Effective holder secret, holder input and private registration openings. Never includes the X1 return seed. |
| `registration` | Private registration for the federation, K, generation and independently randomized `C_K`. Only a separately authorized public succession between signing keys may travel with an act. |
| `key-state` | Current generation status, or a terminal, nonassignable marker scoped to the key. |
| `consent` | Local choice, plan and per-act authorization revisions. No common consent ID travels. |
| `raw-tag` | Transient local input to the scoped digest proof. No reuse outside this invocation. |
| `unit-state` | Hiding head or line commitment, source reservation, remaining budget or mute. Each purpose has its own comparison and cutoff. |
| `tag-digest` | Purpose-separated digest for equality in one canonical scope. No raw tag or general lookup. |
| `reservation` | Counter-private hiding request, expected state, opaque retry and disposition, including refusal. |
| `permit` | Separate presentations of preparation and final commit for one use. Bind phase, intended verifier and request. No common serial across recipients. |
| `horizon` | Only the predicate that this lineage may act in the requested scope. No generation number or end time. |
| `status-slot` | Grant position and verdict, plus the distinct `source/ref` and source verdict only for Whisper. No participant instruction. |

| Recipient ID | Changes from – | Sole purpose and refusal |
| --- | --- | --- |
| `author-node` (new) | `participant`, `nym`, `secret`, `lineage`, `registration`, `key-state`, `consent` H. `act`, `commitment`, `reservation`, `permit` Q. `use-context`, `handle`, `status-slot` L. `raw-tag`, `tag-digest`, `horizon` T. | Local holder vault and prepared operation. No shared support view. Refuse stale consent, uncertain origin or missing openings. |
| `eligibility` | `lineage` E, `lineage-floor` M, `permit` T | Serialize enrollment and keep the reset floor at this owner alone. Check preparation only for issuance. Reject an unproved lineage. No K, tag, failed reservation or final ID. |
| `issuer` | `registration`, `key-state`, `permit` T, `status-slot` L | Check the current key and preparation for this request before release. Refuse stale or unrelated proofs. No counter lookup. |
| `key-register` (new) | `nym`, `registration` B, `key-state` B | Serialize first claim, succession and retirement. Reject another claim. No operation or private enrollment commitment. |
| `key-status` (new) | `nym`, `key-state` B | Distribute bounded key status independently of act requests. Refuse missing current authority. No unused-key directory. |
| `domain-counter` (new) | `tag-digest` Q/U, `unit-state` U, `reservation` Q, `horizon`, `permit` T | Check one canonical counting unit, continuity and budget. Verify scope consistency on hidden inputs, including the final root and predecessor. No clear scope, author, record ID or searchable act digest. No outward receipt for refusal. |
| `final-verifier` (new) | `nym`, `act`, `use-context`, `registration`, `key-state`, `permit`, `status-slot` T | Verify final commit for one signed ID before releasing detached evidence. No tag or private revision. Withhold release on uncertain finalization. |
| `publication-relay` (new) | `nym`, `act`, `use-context`, `status-slot` P, `key-state` T | Store an admitted public copy within its audience. No lookup of registration, private permit or participant. Reject failed admission before indexing. |
| `public-verifier` | `key-state`, `status-slot` T | Verify signed public records with current evidence for new influence. Defer on stale status. |
| `execution-custody-quorum` | `status-slot` T | Check the named certificate for this act only. Refuse a different certificate. |
| `merits-panel`, `originating-case-owner`, `single-finding-appeal` | `status-slot` D | Only if embedded in this act or its certificate, under the same Act cutoff. Refuse other acts. |

The expansion has 27 roles and 26 fields (702 cells), including
every explicit prohibition. Instantiate `domain-counter` separately
per purpose and isolate state even between replicas of different
purposes.

- Require proofs to reveal only the admitted predicate. Keep raw tags
  local and clear incoming private proofs at T. Access to an issuance
  commitment never grants access to its opening. Only the author
  keeps that opening through Q. The issuer and execution quorum may
  each see it at T for their [r3 checks](../112-nymosium.md#issuance).
  Sealed evidence follows the opening clock. Neither eligibility
  nor X1 receives the opening. The registration opening stays local.
- The counter issues distinct permits through the author. Eligibility
  and issuer see only preparation. Where a signed ID must be finalized,
  only the final verifier checks proof of the commit for that ID.
  Bind its earlier hiding attestation to the same ID on this second
  call without retaining the first view. Only the resulting detached
  evidence follows the public act's clock. Readers receive no
  private permit, registration commitment or counter slot.
- At the counter a denied attempt has only T access to its digest
  and disposition. It creates no durable entry. For an accepted
  preparation retain the pending digest under Q. Only a commit may
  retain it under U. Keep any line or predecessor comparison hiding
  and randomized, with the same U cutoff.
- Keep grant and source status independent. On renewal change the
  grant slot and preserve the one source in its context and epoch.
  Keep the private withdrawal path under [L](#clocks) through the
  last possible influence. Only the issuer maps an opaque entitlement
  to the source. Never send `source/ref` to eligibility, X1 or the
  counter. Use the existing [withdrawal path](../112-nymosium.md#admission)
  or defer the profile.

The holder keeps separate r3 rights as a notice recipient and may
read a published copy as a reader. A proof requiring another
observable field must reopen this table.

### F-02. Inference and disclosure {#inference}

Keep X1 and X2 as the only execution exceptions. Supply **no** K,
registration, domain digest, public context or second opening to X1.
Isolate each instruction even for two acts under the same grant.
The following additions grant no access. Show them with the r3
disclosures before enrollment and again on material change.

| ID | Inputs and residual inference | Control and comparison |
| --- | --- | --- |
| PV1 | A reader can link all signed uses of K indefinitely. Similar wording and time can also link fresh keys at a rating boundary. A peer offer can link K to a contact even before transfer. Sending a copy does not establish authorship. A confirmer matching today's excerpt or digest can find K and follow it beyond V3. | Never supply a sibling list, search tool, predicate inputs or extra context. NP09 holds the public corpus fixed. |
| PV2 | The V4 singleton, issuance timing, an unused successful request or a direct act may identify an author and expose the rest of K's history. A rejected second rating would be especially revealing. | Reserve first. Compare refusal to abandonment in NP04. Show the visibility of accepted but unpublished intents. |
| PV3 | X2, public status rounds, sparse topics and a correction can associate W1 and W2 and hence two entire standing histories. | Group updates within the original deadline. Measure both rounds against controls in NP08. An appeal cannot undo observations. |
| PV4 | A register sees repeated K. Eligibility recognizes successive generations of one entitlement. A counter sees equality within a scope. A public phase can narrow the candidate pairs, just as a closing round can identify a sparse thread. A copied holder secret or collusion can expose more, including in restored archives. | NP09–NP10 combine observations. No recovery of a reusable secret under single-act authority. |

### F-03. Actual control {#control}

Apply [r3 independence](../112-nymosium.md#independence) first.
For this fixture give registration, key status, the private counter
and final verification separate controllers, independent of both
offices, custody, execution and relay. Counter replicas for one unit
share one decision owner. Separate the private counter from both
public admission and the P013 owner counting admitted sources.
The latter may use the public verifier view here. Neither may
query the private counter for an individual source. The holder
controls the author's vault. Include administrators, hosting, support,
logs, recovery, backups and emergency rights in the control graph.
Refuse common effective control before enrollment and suspend new
dependent operations on drift.

| Joint observation to exercise in NP09 | Risk to measure under collusion and prevent under common control |
| --- | --- |
| Eligibility with registration or issuer | Participant joined to K by a common commitment, lookup, ticket or timing. Preserve the r3 warning about colluding offices. |
| Eligibility with counter | Person joined to private scope history or failed attempts. |
| Registration with issuer | Use queries exposing intended or abandoned acts to the register. Use local verification and scheduled status material. |
| Counter with final verifier or relay | A tag digest joined to a recognizable record ID, K or direct author. Use separately randomized evidence at each boundary. |
| Key status with execution | A generation joined to a case target or withdrawal instruction. No key-specific case callback. |

Separate controllers can collude. Record the combined view even
where the configuration itself is forbidden. Compare permitted
combinations too, including a relay acting as a public reader.
A disclosure cannot excuse an extra identifier or an out-of-budget
inference. For G1 reject any configuration where an ordinary role
can reliably resolve a participant to K, including after restore.
A singleton control can demonstrate a reason to reject the profile.
It cannot establish that the wider deployment is safe.

### F-04. Key and credential lifecycles {#lifecycle}

| From | Required authority and event | To and effect |
| --- | --- | --- |
| Local | Holder creates a fresh standing key for F in S026. Verify its authenticated role and origin on every import. | Local only. No rights. Narrow, pairwise, participant, foreign or unknown origins cannot enter this path. No conversion in reverse. |
| Local | Holder proves control and continuity. Register serializes a first claim by K across issuers on complete history. | Registered, initially private. No publication or grant follows. |
| Registered | Register commits activation under current holder proof and key policy. | Active. Only an independently authorized, reserved act may proceed. |
| Active | Register authenticates a dispute or suspension. Evidence uncertainty also stops use locally. | Suspended authority or local deferral. Require an authenticated fresh clearance before resuming the same generation. |
| Registered, active or suspended | Register verifies the holder's retirement authority and commits once. A local deletion alone cannot retire K at the register. | Retired, terminal. Invalidate dependent new uses within the key bound. Preserve verifiable history. |
| Active | Holder proves an authorized succession to an unused, same-purpose key. Serialize against the current generation, fencing the old key before successor use. | Retire old K. Register the new generation and require fresh status, permissions and consent. Competing branches defer. |
| Retired, restored or missing history | Attempt correction, re-enrollment, replay or reassignment. | No revival. Only the recorded successor can claim continuity. Without proof start no successor. |

The fixture checks the local key's declared origin and admitted
registration history. It cannot certify non-use of copied material
outside the system. Keep private reset distinct from visible succession.
Require proof that no old authorization can still be exercised before
activating a successor. Include outstanding offline verdicts and clock
uncertainty. A register update alone cannot establish that fence.
Without holder authority, defer retirement by a recovery service
until its role and views have independent review. A corrected sanction
removes only its own constraint.

**Who decides after loss?** Eligibility serializes one effective
lineage per entitlement. Initialize `lineage-floor` atomically on
verified first admission under [P112](../112-nymosium.md#continuity).
Only positive, complete membership history can establish first
enrollment. A missing row, a new key or a restored snapshot cannot.
Keep one current tuple per live entitlement, without a generation
history. Verify continuity of that entitlement on re-enrollment and
carry the same floor through recognized account migration. A counter,
issuer or register must never receive the floor or its lookup key.

Before replacement, fence the previous generation. Include grants
and offline rights in its last possible end. Seal that bound before
the underlying E evidence expires, including on non-renewal. On
replacement advance the generation once and carry the maximum of
all earlier ends. Reject a rollback or competing advance. If the
bound cannot be established, mark it unknown and defer replacement.
Never renew a closed generation. The floor cannot recover a secret,
authorize K, establish an act or clear a restriction.

Each domain sees only a proved predicate. For the verified first
generation check continuity within that generation. For **every**
later generation also require the maximum end of prior authority
to be at or before the start of each applicable live scope. Repeat
this check on every use, including after renewal or recovery. A
renewal proves continuity of the current generation only. It cannot
turn a refused generation into a first one or erase its prior bound.
Use the rating epoch start or the thread opening round, even when
the budget has reset more recently. Check mutes, remaining budget,
current restrictions and any surviving rights separately. Keep
recourse available when evidence is uncertain. P112-018 must show
how to prove this without exposing a common lineage identifier.

### F-05. Time and erasure {#clocks}

Use the r3 controlled clock, UTC seconds and half-open intervals.
All figures added here are fixture bounds. Apply the earliest
applicable cutoff. Erase by that instant, including on failure,
restore and offline replicas. No later grant, reply, retry, renewal,
appeal or key rotation extends the original record. Uncertain time
blocks dependent use. Test deletion of copies, journals, indices,
backups and recovery keys. A restored replica must prove current
history and erasure before serving.

| Code | Start, cutoff and action |
| --- | --- |
| T, E, L, R, D | Inherit [all r3 timers](alpha-baseline.md#clocks). For `lineage` use the specific enrollment's E. Rejecting enrollment leaves only T. Each fixture enrollment lasts at most one day. For unused enrollment at day 0, E ends on day 31. Use continuity-proven renewals for longer runs. Erase the signer contribution and enrollment evidence at E. |
| M | From entitlement admission to its exclusive end, day 90 in the loss fixture. Cap dependent grants, new uses and offline authority at M. Erase the floor then, including backups. It survives E only while the same entitlement remains live. This grants no extension to `participant`, `subject/ref` or any enrollment record. Already admitted decisions retain their independent U and case deadlines. |
| H | Local S026 secrets and references only while needed. In the fixture retire the local generation at day 60 from creation at the latest. Erase each opening and key on local retirement or earlier abandonment. Erase each local credential by its enrollment end. Carry effective secret continuity through proved renewals only, capped at day 60 in these runs. Revoke consent immediately on cancellation and erase that local choice by its original plan or act cutoff. Require positive current consent after loss. |
| B | From registration commit until 60 days after that commit, even if never published. Cap every dependent authorization at B. A later registration cannot extend the holder's H. End private activity on retirement. Keep only a nonassignment marker and necessary signed revocation evidence to the same cutoff. Erase rejected preparations at T. After erasure require independent positive history or defer. Never reconstruct a roster from public copies. |
| Q | From reservation start for at most 5 minutes, clipped to the relevant scope end, including pending digest, reservation and retry state. Never commit at or after expiry. Erase failed inputs at T. After resolution Q covers only opaque retry state for a successful preparation at the counter. Release an abandoned preparation only on proven non-commit. No consumed or expired preparation authorizes another use. |
| U | For Whisper keep the minimum digest and decision through the 24-hour test epoch. For opinions, thread lines, budgets and mutes apply the four independent [AU03–AU04 cutoffs](authorship-continuity.md#scope-retention-review) including the common rating epoch and thread close. Keep necessary evidence while each constraint is live. End both together. Keep no private cross-purpose join. |
| P | In the test relay delete its copy by 60 days from first admission or earlier loss of audience permission. Do not equate that with global deletion or an end to counting. Public copies, excerpts and recognized succession may outlive every private clock. |

At E erase that enrollment's signer contribution even during
continuous renewal. Do not copy it to a new E. Demonstrate continuity
without retaining the inputs past their deadlines or follow the
reset rule. After M a returning holder must independently prove the
applicable prior bound for any overlapping scope or defer. Renewed
membership alone cannot prove first enrollment or lift a live limit.

Q limits preparation. L separately limits the issued credential,
its status slot and ticket. At the author node erase preparation
copies of scope and handle by Q. Retain the issued scope through
the credential lease and the handle only through its ticket lease.
A reply needs fresh preparation within the remaining grant lifetime.
Apply Q to private copies of the candidate, recognizable references
and intent links in journals, queues, diagnostics and restores.
Publication consent never enables a longer private authorship history.
After Q keep no identifying retry data. Defer on uncertainty even
when all private preparation data is gone. A separately admitted
public copy follows its own clock.

For new issuance align preparation starts for all holders to the
same public schedule, 120 seconds before a status round. Wait
locally until that phase. Skip a slot if issuance, propagation,
signing, commit and clock margins cannot fit before the earliest
deadline. Never reveal a private refusal through a special retry
schedule. A grant hit still needs fresh status and its own Q.

In elapsed seconds start at 0 and issue at 60. With status published
at 120, finish by second 299. Delay receipt of coverage to second
300 or miss the round entirely (next round at 420). Withhold release
under that preparation. The grant expiring at 360 cannot
revive Q. Reconcile any earlier commit before a fresh preparation.
A committed U decision survives loss of its reply.

Use common five-minute status rounds, including empty rounds.
Expire a key verdict one round after issuance or sooner at B. Stop
new uses within 15 minutes of retirement, including propagation and
clock error. Charge all batching against the original deadline.
Keep one-act opening separate from key and counting state. At the
last possible use of the grant plus 30 days close general opening.
Only a timely, isolated hold can preserve its one act for up to
seven more days. Keep no raw tag or private proof transcript in a
retry record, custody deposit, archive or restored state.

### F-06. Consent across devices {#consent}

The holder's devices share one authoritative order for each local
choice. Reuse the [plan revision checks](../112-nymosium.md#nym-pool-reuse).
Keep consent order private to the holder. Derive examples from
permitted local views without retaining a history of acts past Q.
A remote issuer never arbitrates consent across personas.

1. Approve enrollment and registration separately. Preview observers,
   public links, irreversible exposure and alternatives in [P098](../098-alpha-ui.md#persona-review).
   Verify explicit [domain admission](../026-resource-opinions-and-discussion-surfaces.md#rating-results)
   before offering mixed counts. Explain the credential and M even
   for direct authors. Never infer enrollment from a rating.
2. Approve exact issuance or a bounded plan with explicit uses, count
   and expiry. A plan may authorize those preparations only. One
   manual request creates no plan. Recheck current authority before
   reservation and before each disclosure, including on a grant hit.
   A denied slot stops here.
3. Approve each act on the actual candidate, key and generation,
   audience, route, scope, period, policy and proof profile. Any change
   requires fresh approval. Sending a nym-signed copy to a peer
   is distinct from signing directly as a participant. Check
   [P042](../042-inter-node-artifact-channel.md#f2f-acceptance)
   separately before any probe or offer. Recheck the latest revisions
   at signing and serialize the final check with release to transport.
   A stale or disconnected writer may keep a local draft only.
4. Cancellation of an act wins against any later handoff of that act,
   even after signing or counter commit. Stop new work, abandon
   only proven uncommitted preparations and reconcile an uncertain
   handoff without resending. A release ordered first can still arrive.
   No cancellation promises recall or unlinking.

For NP09 use a one-hour plan starting at enrollment and an act
choice limited to its five-minute preparation. Registration consent
ends by B, issuance consent by its request deadline. Cancelling a
plan stops work still relying on that plan. It does not withdraw
an independent approval for a fully prepared act. Check every
required consent at the boundary it authorizes.

### F-07. Independent activation {#activation}

Keep this design outside
[P076-048 r1](../076-federation-identity-and-network-selector/nymosium-policy-references.md#view).
Alpha requires `nym-role-view.v1` revision 3. Even two matching pins
to this delta fail NR04 and N01D. Preserve the existing grants and
their refusal to authorize standing reuse. Never translate them.

A future mandate needs a separate profile, reviewed revision and
independently trusted digest of the complete expanded matrix,
purposes, clocks, control graph and exceptions. Compare accountability,
review and effective issuance against that pin at Genesis, installation,
enrollment, restore and use. Require the same disclosure projection
at [P105 review](../105-swarm-genesis-founding-ceremony.md#nymosium-review)
and in the node UI. On any mismatch refuse the new path. New authority
or wider access needs fresh review, grant and consent. Keep the
act-time basis for review and check current status for new effects.
Do not merge incompatible counts or silently switch identity modes.
P112-018 owns feasibility with P076 and P113. No live pin is assigned.

## Trade-offs

The fixture favors bounded storage and refusal after evidence loss.
A rating loses weight at its resource's boundary. A late reply may miss
an entire discussion. The floor survives short credentials and lets
eligibility recognize a returning entitlement. It must remain private.
Aligned starts trade local waiting for time to finish within Q.
Hiding a denial requires an extra private step even on a local grant
hit. The alternative of checking a duplicate only at redemption
exposes losing authors in sparse scopes.

## Failure modes and mitigations

| Failure | Required response |
| --- | --- |
| Counter timeout or ambiguous finalize | Reconcile the original reservation privately. No second charge, public fallback or reuse on expiry. |
| Deadline or latest consent unknown | Defer new authority. Preserve the draft locally and allow correction or protected reporting. |
| A reader or joint operator learns an undeclared link | Stop admission. Review the affected cell, inference, controls and tests together. Never broaden access by implementation convention. |

## Open questions

Can the proof hide the exact final record from the counter, validate
lineage horizons without another persistent index and stay within
P104 budgets? Can the permitted combinations pass the inference limits
in sparse contexts? A negative result in [G1–G6](nym-personas-and-operation-proofs.md#gates)
rejects the profile. This freeze grants no replacement authority.

## F-08. Acceptance inputs {#vectors}

Use [N01](alpha-baseline.md#jurisdiction) as the control. In a separate
synthetic successor fixture add two devices for Ola, another holder,
two issuance endpoints, two replicas of one register, two replicas
of one counter per purpose, the roles above and two readers. Use
distinct keys Sowa and Zimorodek, a direct author control, W with W1
and W2 and control topic Z. Set day 0 to 00:00 UTC on 2026-01-01.
Use [map M](authorship-continuity.md#opinions) for the day 30
rating boundary. Clock M separately denotes entitlement lifetime.
Change one input per negative run. Record synthetic expected fields,
role, outcome, effect count, erasures and clock in each trace.
Never log real proofs or private inputs to supply test evidence.

| Trace | Inputs and expected result |
| --- | --- |
| NP01 | Create Sowa offline. No grant follows. In F register and activate it, then use three exact grants for a W1 report, a reply under verified root J and a textless 4 for pair M. Both readers recognize one K and three independent acts. Change the key origin to narrow, pairwise, unknown or foreign, and attempt the reverse conversion. Deny each. Repeat N05 and N06 on r3, including reset, renewal and a mixed profile. No new path or combined count. |
| NP04 | Use two replicas of the same private counter. Hold one accepted preparation short of commit and race its alias. Observe only Q state for the preparation. Prove non-commit, release it and let the other request win. On a fresh run finalize once. Substitute preparation for the commit permit with the correct signed ID. No detached evidence or admission. Restore the genuine permit and recover one result. Require U from commit only, with the original cutoff after a retry. |
| NP07 | Register on day 1 after day 0 creation. H ends by day 60, B by day 61. Renew neither on restore. In a separate succession run retire K with an offline verifier holding a still-current verdict. Block successor activation until every old use is fenced, including clock error. Expiry of B always stops new uses. |
| NP08 | Renew in W1. Observe distinct grant slots, one source and no public source reference at eligibility, X1 or the private counter. Exercise the [withdrawal comparison](nym-personas-and-operation-proofs.md#public-correlation) after both grant leases end. At epoch end erase private withdrawal joins, including in restored state. |
| NP09, views | Compare each role and joint view in [F-03](#control) on a used grant, unused grant, refusal, changed audience and recovery. Inject a shared retry ID and, separately, a digest beside a recognizable final ID. Repeat with a recognizable root ID in the counter. Inject the issuance opening at eligibility and X1 separately. Detect and refuse every injection. Include issuer refusal after a successful reservation separately from NP04's private denial. Repeat N17 singleton and two-holder controls. Show PV2 before enrollment. |
| NP09, timing | Compare topics sharing a closing round with a lone thread closing in that round. Repeat with many pairs in one phase, then a single publicly recognizable pair. Detect the narrowed set. Give the counter only its allowed view and public timing. Check PV4 and reject excess inference. No private root ID or author lookup. |
| NP09, confirmation | Reuse [AP06](../113-federation-accountability-policies-and-delegated-sanction-authority.md#acceptance). Hold public signed corpus, current serious act, outcome and measure fixed. Vary only the qualifying prior findings. Match the act by digest, then by excerpt. Both can reveal K and its public history. After normalizing independent local IDs and harness time require byte-identical authorized confirmation views, with no indication of actual prerequisites. Repeat at D and after restore with no retained view. |
| NP09, consent | Revoke preparation consent before reservation and after eligibility. Cancel the act after issuance, after laptop signature and after counter commit but before handoff. Stop dependent work on both devices without freeing a committed slot. Cancel only the plan after full preparation. An independently approved act remains eligible. Repeat with a stale snapshot, unknown latest revision and a changed audience. Require current matching consent. |
| NP09, admission | Present a direct rating with a valid signature but no mixed-domain decision, then with admission and no author consent. Neither adds to the mixed result. Replace r2 with the r1 digest at enrollment and on restore. Refuse the new path before disclosure. |
| NP10, delivery | Cancel the act after uncertain handoff. With authoritative readback before Q recover one outcome without resending. Withhold readback, cross Q and restart. Defer without freeing a slot, restoring private bytes or resending. Inspect journals, queues and intent links. A separately admitted public record may survive. Never extend Q. |
| NP10, rounds | Exercise [F-05](#clocks) with coverage at 120, delayed to 300 and missing until 420. Only the first permits timely release. Sweep all 300 one-second start phases without alignment as a control. Compare the same arrivals with alignment. Report starts, local waits, skipped slots, Q expiries per start, other refusals, completion latency and retry correlation. Include signing and commit cost, lost rounds and clock uncertainty. |
| NP10, floor | End first authority at day 1. At E on day 31 verify erasure of enrollment evidence with M still live. After total loss admit generation two for the rating epoch starting day 30, subject to complete current history. No recovery of K. Race replacements and repeat after another reset. Test equality at epoch start, an overrun by one second, an outstanding offline grant and unknown end. Only a proved end no later than the start qualifies. At M on day 90 erase the floor and reject a first-use claim based only on its absence. |
| NP10, renewal | In a separate run end generation one on day 1 and replace it on day 2 of map M's epoch. Refuse use in that epoch, renew generation two and refuse again. With no intervening reset allow use after rollover if all checks pass. In a separate continuous-renewal control cross the original E on day 31. Require erasure of the original signer input even from later records. For a line opened on day 29 preserve the same digest or defer. |
| NP10, return | Use a separate thread opening on day 89. At M on day 90 deny a delayed offline use. Erase M but keep the private line until day 96. A returning member cannot claim a fresh line with renewed membership alone. Test both sides of close without extending M or reopening the thread. |
| NP10, clocks | At −1, 0 and +1 second relative to each [cutoff](#clocks) inspect live and restored stores. Run both AU03–AU04 orders. Under N13 give replies A and B one certificate ending at minute 5. Hold A alone on day 29. At day 30 plus 5 minutes only the isolated A remains open. At day 37 plus 5 minutes neither does. A later grant never extends B. |
| NP10, archive | Inspect archives, traces, snapshots and backups for raw tags, proof transcripts and cross-owner joins, including after denied attempts. Require zero. Insert a raw tag in a test backup and require detection. At B try to reassign retired K from a restored register. Refuse even with an otherwise valid credential. |
| NP10, loss | Lose K, its opening, the effective secret and then the whole vault in separate runs. Reject retirement by an unreviewed recovery service. Require proven authority over K or no use. Only admitted succession preserves the line. Recover proven original continuity or defer at each affected domain. Reset twice during a mute. A later reset cannot clear it. A continuing rating blocks another slot in that epoch. After U require a verified new epoch and the AU03 first-use checks. Restore the original material with a stale grant and require current admission. |

## Next actions

[P112-018](../112-nymosium.md#tracker) assesses feasibility against
revision 2 and the [draft profiles](#h-profile) separately.
Verify the private denial, withdrawal and archive
comparisons in NP04, NP07–NP08 and NP10 before selecting a proof
profile. P112-019 models decision order. P112-020 and P112-021
exercise and qualify the named traces independently. Neither the
design freeze nor the model supplies runtime evidence.
