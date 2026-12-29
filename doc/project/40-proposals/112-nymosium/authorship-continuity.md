# P112 – Authorship continuity for opinions and comments

Status: **Proposal for review, 2026-12-29. Post-Alpha.**

Based on:

- [P112](../112-nymosium.md#surfaces)
- [P015](../015-nym-certificates-and-renewal-baseline.md#discussion-credentials)
- [P026](../026-resource-opinions-and-discussion-surfaces.md#authorship-continuity)
- [P035](../035-agora-topic-addressed-record-relay.md#discussion-admission)

## Executive summary

Ola rates a map under one nym. She can change that rating after the map
is corrected. When she comments on the map, she can speak under another
nym that readers recognize throughout that conversation. Opening a second
thread about the same map gives her a fresh choice.

The scope of authorship continuity answers one question. **Which acts
may a reader recognize as coming from the same author?** Keep it separate
from what the author may do, who may read the record, how many opinions
count and who may enforce a remedy.

## Context and problem

A standing public key links unrelated conversations. A fresh key for
every post loses the thread of a conversation and lets a naive reader
count a second rating. Whisper already separates a signing key from
a counted source. Its similarity key, seven-day epoch and collection
rules do not describe an opinion's lifetime or a discussion.

The proposed profiles preserve the protection and single-act boundaries
of [Article X.2](../../../normative/40-constitution/en/CONSTITUTION.en.md#const:art-10.2)
and [X.7–8](../../../normative/40-constitution/en/CONSTITUTION.en.md#const:art-10.7).
They give no new identification power. Keep [Alpha revision 3](alpha-baseline.md#revision-3),
N05, direct participant records and Whisper unchanged. No existing
certificate, relay setting or choice of display name enables these profiles.

## Proposed decision {#scope}

Offer only modes explicitly admitted by the federation and the applicable
publication policy. For a new line of authorship, preselect the narrow
mode where available. Always show the actual choice before signing.

| Choice | What readers can link |
| --- | --- |
| Opinion on this resource | Revisions for the exact primary pair in `record/about[0]`, including a rating without text. No other resource, ancestor, overlay or comment inherits it. |
| Comment in this thread | This author's root or replies under one verified thread root, including nested replies. A shared topic, title, policy or resource cannot join threads. |
| Community nym, optional | Selected acts in one explicitly identified community. Membership of the same federation does not establish that boundary. |
| Standing author nym, optional | Selected acts across the named contexts for which the author explicitly reuses this public persona. Anyone with both records may link them indefinitely. |
| Participant | The existing participant identifier is visible and comparable wherever disclosed. Keep the existing participant signature and delegation rules. |

The first two scopes are disjoint even for the same map. Confine their
public keys and continuity evidence to the federation, kind and named
resource or thread. A persona can span kinds only by explicit choice.
Every act still needs its own exact authorization. A community
nym grants no membership or posting rights. Cross-federation recognition
is outside this proposal.

For standing keys apply [P112-017–021](nym-personas-and-operation-proofs.md#persona)
in addition to these rules. AU07 allows the public author link chosen
in AU10. Test the proof's [separate linkage limit](nym-personas-and-operation-proofs.md#linkage)
even when the author is already recognizable. Keep AU01–AU08 on
narrow profiles independent of standing-key admission. For mixed
modes require one [scope and reset check](nym-personas-and-operation-proofs.md#counting)
across all counted paths. Apply the same
[scope and retention review](#scope-retention-review)
to narrow, direct and standing paths in a shared count.

### Publication and recovery {#publication}

1. **Resolve.** The node verifies the primary pair or thread ancestry and
   effective policy. Show the audience, selected identity, examples of
   earlier posts that would become linkable and the consequences of
   changing keys. Include likely inference from timing, content and small
   groups. Preview private examples locally. Never send that list.
   If a reader sees the participant ID, say so. If the person risks
   retaliation, offer the [protected path](../112-nymosium.md#protected-reporting).
2. **Choose.** Require affirmative consent for broader linkage or direct
   attribution. Bind the reviewed choice to the pending act. A changed
   target, audience, policy or persona requires fresh review. On failure
   stop before signing. Never substitute the participant, reuse a broader
   nym, or present a stable key under a fresh display name as unlinkable.
3. **Reserve privately.** Before disclosing the selected author to
   an office, reserve the opinion advance, thread line or one-use
   opening and check any required budget under the
   [reviewed rules](#scope-retention-review).
   On refusal stop locally. No registration, eligibility or issuer
   request for this use, publication attempt or public error follows.
4. **Certify.** For a nym reuse the
   [private issuance path](../112-nymosium.md#issuance).
   Verify control of the selected key, the exact use and current eligibility
   for `public-publishing` (opinion) or `public-comment` (comment).
   Direct authors use the equivalent participant eligibility check.
   The accountable nym binding and short credential lifetime are
   independent of the public continuity period. A valid credential
   alone cannot authorize an edit.
5. **Publish.** Sign the reviewed Agora record. Recheck the proof and
   policy at the producer, relay and receiving node. For each new act
   apply current limits and restrictions across nyms, devices and direct
   paths. Historical verification establishes no current publishing right.
6. **Continue.** For the same line require proof of control or a verified,
   scope-confined succession. A renewal, restart or restored backup
   grants no second rating or fresh quota. Without that proof leave the
   old record intact and refuse a claim of continuity. Never silently
   bridge a narrow history to a participant or wider persona through
   `record/supersedes`, a shared predecessor, key or status identifier.
   The initial profile fixes presentation for a line. Choose a different
   scope on a new resource or thread. Revoking consent stops future reuse
   but cannot unlink records already shared.

### One active opinion {#opinions}

Within a federation's admitted uniqueness domain use one logical slot
per verified subject and exact primary resource pair. Cover all modes,
counters, issuers and topic aliases feeding the same aggregate. Neither
the current nym nor a certificate epoch forms part of this key.
The subject is the private continuity authority's concern. Agora must
never receive a participant lookup key for a pseudonymous record.

**Candidate for P112-014.** Pin one logical decision owner per slot
across counters and issuers. All authors in a mixed profile, including
direct participants, need the same single-advance check.

1. **Prepare.** Serialize against the expected private revision. Bind
   the exact resource, scope, selected author and expected predecessor
   (empty only at creation) through a fresh hiding commitment. Only
   after success bind the reservation to the private authorization
   and any one-use ticket. Keep public record IDs and the nym out of
   eligibility. Check the reviewed P081 projection at the proof boundary.
2. **Finalize.** After signing, bind one final `record/id` to the
   reservation through a fresh commitment. Check that the signed record
   matches the preparation, the predecessor is the last committed head
   and any succession covers the same holder and scope. Commit one
   advance conditionally on that head and current eligibility. Separate
   the verifier of the signed ID from the private counter. The verifier
   must verify that the hidden advance covers precisely this ID without
   receiving any private slot identifier. Release detached evidence for
   exactly that ID only after commit. The P081 projection omits the
   nested request and presentation. Changing either can change the
   ID without changing the projection.
   Proving only that projection would permit competing heads.
3. **Admit.** Carry the detached evidence with the signed record on
   every route. Verify both before counting. Expose neither private
   revision nor slot to readers. A reservation or a committed advance
   alone cannot replace a visible opinion. Project the replacement
   only after its valid revision edge is visible and admitted.
4. **Recover.** Release an abandoned preparation only on confirmed
   non-commit. An uncertain result blocks competing advances. Recover
   exact signed bytes and evidence. Reconcile delivery before any
   retry and recheck consent and admission. A timeout, key rotation or
   failed delivery cannot free a committed slot. Defer if the head
   cannot be recovered.

P112-014 must demonstrate private predecessor equality and single
finalization without a public chain lookup by eligibility. A cache
of presentation nonces cannot enforce either condition. If the
necessary state exceeds the approved retention, stop the profile.

P026 requires a visible, valid same-topic revision edge. Changing the
topic cannot mint a second vote or bypass that edge. Keep competing or
incomplete histories unresolved. Never select by arrival time or expose
hidden predecessors. Count only within a view with an admitted uniqueness
rule. Do not pool incompatible legacy, direct or nym histories. Block
combined counting until the cutover proves the single-author invariant.
Expiry of a ticket, a clock boundary or erasure of a local cache cannot
reset an active opinion. If that invariant cannot be proved, defer.

### Replies and moderation {#threads}

For a new thread reserve one opening before certification. Bind it
exactly once to the signed root and finalize the author's line before
releasing the [detached proof](../035-agora-topic-addressed-record-relay.md#discussion-admission).
No earlier line can exist for a genuinely new root. If this cannot be
proved, defer. An existing root always takes the ordinary line check
before any issuance. Never use an opening to probe an existing thread.

Reuse one local author binding for further replies in the thread. While
the credential and status are current and the grant covers the effective
policy, the node can sign a fresh proof for each reply locally. Check
the actual parent and effective policy for each act. Each reply needs
a fresh budget decision or a disjoint, unspent allowance. A local
credential alone cannot establish either. If evidence is stale
or insufficient, stop until the node obtains the required authorization.
Preserve the same private thread binding across devices, renewal and
re-enrollment. A second key under the same entitlement cannot start a
parallel author line within the thread. Require a verified successor
or defer. Keep a thread-local mute through verified succession.
Do not turn a mute into an identity lookup or a federation-wide
restriction. A discussion budget applies across keys even if an author
discards a nym. A reset cannot bypass that budget or assert continuity
with a lost key.

### P112-014 scope and retention review {#scope-retention-review}

**Revision 1, 2026-12-29. Design input complete for P112-017.**
This review pins the limits and expected refusals for the fixtures.
P112-014 remains open for feasibility, policy and the other AU gates.
No change to the [Alpha clocks](alpha-baseline.md#clocks) or matrix.

For all contributing modes pin one logical authority for each of the
following comparisons across issuers, devices, replicas and aliases.
Derive scope from verified inputs. Include the federation and a
distinct purpose. No choice of transport, signing mode, verifier,
policy revision or restoration can create a fresh namespace.

| Private comparison | Allowed state and deletion deadline in AU03–AU04 |
| --- | --- |
| Preparing counter | Bind an opaque reservation to one reviewed request. Clear refused input on return. Delete pending and retry material by five minutes from preparation or the earlier applicable cutoff. Never commit on or after expiry. Reconcile an unknown result against authoritative state or defer. |
| Opinion counter | Exact primary pair, independent of topic aliases and epochs. Compare a scoped tag digest and the private head commitment for create or advance. Erase by O + 30 days, O the first committed rating. A revision inherits O. |
| Thread line counter | Verified topic and final root ID, including the opening author's own line. Compare a separate scoped tag digest and line commitment for continuity or succession. Erase by L0 + 7 days, L0 the first line commit. |
| Thread budget owner | Compare only its own purpose-specific digest and remaining allowance for this thread. In the fixture allow two replies in `[L0, L0 + 10 days)`. Erase the spend state at its end. |
| Thread mute owner | Compare only its own purpose-specific digest and the active mute for this thread. In the fixture mute from L0 + 1 day until L0 + 14 days. Erase at withdrawal or expiry, whichever is earlier. |

O and L0 are fixture instants. Start the budget at the window boundary
and the mute at its decision. Their test windows happen to align
with L0. Neither owner receives the line clock, commitment or ID.
Use separate purposes even on the same thread. Neither digest
authorizes a lookup of the erased line or proves first use. These
controls do not change a reader's ability to mute a public author.

Each counter may retain only a digest of its verified scope and tag
for equality, its stated decision data and the cutoff. Clear raw tags,
openings and proof transcripts on return, refusal or crash. Keep author
keys, participant IDs, recognizable record IDs and reusable cross-owner
references out of these stores. Bind the successful checks together
without exposing their lookup values. The proof and joint observations
still need independent review. Reject any implementation that must
consult an issuer with the losing author to decide a reservation.

All end times are exclusive. Cap an advance, reply or allowance at the
earliest applicable deadline. End access earlier on purpose loss.
No renewal, retry, migration or appeal restarts a clock. Erase on time
across caches, backups and offline replicas. Refuse a replica without
current deletion and commit evidence. A hold on one act gives no right
to extend these stores.

**Erasure is not evidence of first use.** A counter needs positive
evidence of a first claim or of continuity with the unique live
claim. A missing row, a public record alone or a holder's old receipt
cannot prove that history is complete. Begin the fixture with proven
empty history. After erasure, without independent evidence defer new
claims, advances or replies, even indefinitely. Do not retain a
permanent tombstone. A new lineage cannot bypass this check. Each
domain checks its own horizon, including surviving mutes and budgets.
An active opinion has no automatic end. The storage limit does not
expire its weight. A different lifetime requires separate policy and
a verified cutoff at every counting reader.

## Trade-offs and failure modes

A scoped revision chain or thread intentionally links posts inside its
boundary. A standing persona can expose interests across years. Separate
keys cannot hide distinctive prose. An eligibility office that learns a
rare resource or thread may infer the author from a public record. A
durable reservation may reveal interests long after a ticket expires.
Do not build an indefinite participant-to-resource index by assumption.

| Failure | Required outcome |
| --- | --- |
| Unknown proof profile, unavailable private state or stale status | Defer new authority. Never retry under a more revealing identity. |
| Lost key or conflicting successors | Preserve history. Do not grant a new slot, accept an unproved successor or publish private recovery links. |
| Complaint about one post | Keep local blocks and the [one-act procedure](../112-nymosium.md#accountability). No sibling search, automatic reputation change or wider disclosure. Preserve protected reporting and appeal. |

## Open questions before admission

P112-014 must demonstrate private finalization and prove the required
continuity or absence after migration, restore and erasure. Measure
joint observations by eligibility, issuer, reservation owner,
relay, reader and executor. Include the frequency of rating changes,
recognizable candidate digests and abandoned requests. Do not send the
issuer the text of an opinion or a per-reply notification. Require a
reviewed successor matrix with explicit deletion deadlines and tests
before any new access or retention.
Stop if enforcing uniqueness would require a public identity bridge or
unbounded private history. P112-016 also needs an authenticated community
identifier and a reviewed rule for changing community boundaries.

### Separate retention decisions {#retention}

Use the [revision 1 schedules](#scope-retention-review). Reject
unbounded private history even for opaque digests. Can an admitted
proof preserve continuity beyond these limits without an interest
index or a shared lookup? Compare any alternative to the same AU03
and AU04 refusals before proposing different clocks.

## Implementation recommendations {#reuse}

| Reuse first | Addition to review |
| --- | --- |
| P015 and S026 key custody, successor checks and prepared replies | Keep a local selection of mode, exact subject, persona key reference and predecessor. Use independent random narrow keys. Keep the selection and other persona choices off the wire. |
| P112 private reservation, status and one-act execution | Separate the private slot from the public scoped author proof. Reuse status and recovery checks at the two [retention boundaries](#retention). Test atomic retries and erasure before Schema Gate. Never export Whisper `source/ref` or a case handle as author identity. |
| P035 signed envelope, P081 scoped claims and P041 admission | Bind proof to the reviewed candidate with the existing non-circular projection. Keep assertions out of `plain-comment.v1` and `resource-opinion.v1`. Version any insufficient proof contract. |
| P026 resource and viewer projections, P035 parent traversal, S023 delivery | Derive the target from verified records. Publish through existing intent, delivery and readback operations. Maintain one viewer-specific projection across transports. No parallel forum, ratings store or identity directory. |

## Acceptance criteria {#acceptance}

Use two participants, two devices for one participant, two counters and
independent receivers. Compare visible records, aggregates, private state
and traces. The following are proposed gates, separate from N01–N18.

| ID | Scenario and required result |
| --- | --- |
| AU01 | Run Alpha N05 unchanged. Reject a nym comment or rating under the old profile even with a valid Whisper certificate. Reject unknown profiles and attempts to reuse a sponsored comment for protected publication. |
| AU02 | Rate map M as 4 with no text under a narrow nym, then change it to 5 with a valid revision after renewal. Show one current 5 and permitted history. A second participant's direct 4 counts separately. Agora and readers see only the chosen public author for each record, no private uniqueness key or participant binding for the nym. A parent URL and an unrelated map get independent narrow keys. |
| AU03 | Race first ratings and revisions across devices, issuers, topics, direct signatures and restored backups. Sign two different IDs over the same candidate projection. Finalize only one. Reject absent or swapped detached proofs. Abandon before commit, then lose the reply after a separate commit. Only the former releases a reservation. The latter recovers one result across an epoch boundary. No visible change until admission. Defer combined counting after a legacy import without comparable evidence. |
| AU04 | Open two threads in one topic about M. Recognize the author and preserve a mute through nested replies and verified succession only inside the chosen thread. Try another device or a reset in the muted thread. No parallel author line or fresh posting budget. Compare both threads and M for shared author identifiers. Copies of either root retain its identity. |
| AU05 | Admit two replies with fresh proofs under one current credential without contacting the issuer. Reject a replayed nonce and a reply lacking the stricter subtree grant. Admit the latter with the required fresh authority. Reject substituted parents, roots, resources, audiences, kinds, schemas or policies, cycles and two roots for one opening. Keep incomplete ancestry out of active views until independently verified. |
| AU06 | Attempt a revision by a namesake, an unauthorized change to direct authorship and a successor with a lost key. Refuse all three. Test conflicting heads and hidden versus absent predecessors. No extra weight, leaked reference or change to a protected viewer's result. |
| AU07 | Deliver the same signed bytes locally, via relay and by authorized direct copy. Deduplicate after restart. Fail a new admission with stale or withdrawn authority. Preserve independently verifiable history. No private ticket or uniqueness key in public records, errors or logs. Reject stable cross-scope handles except the public author ID where the author explicitly chose and policy permits that linkage. |
| AU08 | Restrict one covered operation after a valid one-act decision. Test a new nym, participant key and alternate route. Preserve the restriction in scope and allow unaffected actions. Exercise notice, appeal, reversal and deletion without exposing other acts. Repeat sparse-context inference tests. |
| AU09 | Optional wider modes. Preview two communities in one federation. Reuse a persona only where explicitly chosen and admitted. Changing the community, target or audience requires new approval. Cancellation, disabled modes and failed issuance produce no substituted author. |
| AU10 | Optional wider modes. Show that a standing persona links the selected posts, while fresh narrow posts share no public identifier. Stop reuse on withdrawal. Preserve earlier links, one rating per resource and operation limits across all choices. |

**AU03 and AU04 retention runs.** Use the
[review clocks](#scope-retention-review). In both runs commit two
replies before the mute starts.
Probe each cutoff one second before, at and one second after. Include
the five-minute prepare boundary with a lost reply. Restore a stale
backup and reconnect an offline counter at each boundary. No erased
state returns and no competitor wins on uncertainty.

| Run | Required observation |
| --- | --- |
| AU03, O = day 0, L0 = day 27 | Revise on day 29. At day 30 the private rating state is gone. One rating still counts. Defer a new direct rating without proof from a restored device. The thread line, exhausted budget and mute survive. At days 34, 37 and 41 erase them respectively. |
| AU04, O = L0 = day 0 | At day 7 erase the line. Retry with a fresh key. Preserve the active mute and exhausted budget independently, with no line lookup. At days 10 and 14 erase the respective controls. No second line follows even then. The rating is unaffected at every step and its private state expires on day 30. |

In both runs attempt a second initial rating in a singleton scope,
including after a direct first rating. Hold the prior record and
credentials fixed. Compare with abandoning the draft locally.
The losing holder and private counter see the refusal. Eligibility,
issuer, final-ID verifier, relay and reader see no additional attempt.
Reuse this comparison in [NP04](nym-personas-and-operation-proofs.md#acceptance)
when testing standing keys.

## Next actions

The [P112 tracker](../112-nymosium.md#tracker) owns P112-014–016.
Run AU01–AU08 for the narrow profiles before considering AU09–AU10.
Record design decisions, schema admission and measured end-to-end
evidence separately. No task here blocks Alpha.
