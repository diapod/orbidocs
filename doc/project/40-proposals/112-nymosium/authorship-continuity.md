# P112 – Authorship continuity for opinions and comments

Status: **Proposal for review, 2026-12-30. Post-Alpha.**

Based on:

- [P112](../112-nymosium.md#surfaces)
- [P015](../015-nym-certificates-and-renewal-baseline.md#discussion-credentials)
- [P026](../026-resource-opinions-and-discussion-surfaces.md#authorship-continuity)
- [P035](../035-agora-topic-addressed-record-relay.md#discussion-admission)

## Executive summary

Ola rates a map under one nym. She can revise that rating until the
rating epoch ends. In a discussion about the map she can choose a
different nym. Everyone sees when replies close. The conversation
remains readable within its audience.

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
| Opinion on this resource | Revisions for the exact primary pair in `record/about[0]` in this rating epoch, including a rating without text. No other resource, ancestor, overlay or comment inherits it. |
| Comment in this thread | This author's root or replies under one verified thread root, including nested replies. A shared topic, title, policy or resource cannot join threads. |
| Community nym, optional | Selected acts in one explicitly identified community. Membership of the same federation does not establish that boundary. |
| Standing author nym, optional | Selected acts across the named contexts for which the author explicitly reuses this public persona. Anyone with both records may link them indefinitely. |
| Participant | The existing participant identifier is visible and comparable wherever disclosed. Keep the existing participant signature and delegation rules. |

The first two scopes are disjoint even for the same map. Confine their
public keys and continuity evidence to the federation, kind and named
resource and epoch or thread. A persona can span kinds only by
explicit choice. Every act still needs exact authorization. A
community nym grants no membership or posting rights. Cross-federation
recognition is outside this proposal.

For standing keys apply [P112-017–021](nym-personas-and-operation-proofs.md#persona)
in addition to these rules. AU07 allows the public author link chosen
in AU10. Test the proof's [separate linkage limit](nym-personas-and-operation-proofs.md#linkage)
even when the author is already recognizable. Keep AU01–AU08 on
narrow profiles independent of standing-key admission. For mixed
modes require [explicit domain approval](../026-resource-opinions-and-discussion-surfaces.md#rating-results)
and one [scope and reset check](nym-personas-and-operation-proofs.md#counting)
across all counted paths. Apply the same
[scope and retention review](#scope-retention-review)
to narrow, direct and standing paths in a shared count.

### Publication and recovery {#publication}

1. **Resolve.** The node verifies the primary pair or thread ancestry and
   effective policy. Show the rating cutoff or reply deadline, the
   audience, selected identity and examples of earlier posts that
   would become linkable. Explain the consequences of changing keys
   and likely inferences from timing, content and small groups.
   Preview private examples locally. Never send that list.
   If a reader sees the participant ID, say so. If the person risks
   retaliation, offer the [protected path](../112-nymosium.md#protected-reporting).
2. **Choose.** Require affirmative consent for broader linkage or direct
   attribution. Bind the reviewed choice to the pending act. A changed
   target, period, audience, policy or persona requires fresh review.
   On failure stop before signing. Never substitute the participant,
   reuse a broader nym or describe a renamed stable key as unlinkable.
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
   scope on a new resource, epoch or thread. Revocation stops future
   reuse but cannot unlink records already shared.

### One active opinion {#opinions}

Use one slot per verified subject, exact primary pair and **rating
epoch** in the federation's uniqueness domain. All topics, issuers,
aliases, author modes and readers sharing a total use one authenticated
schedule. Stagger boundaries by the exact primary pair. Bind the
schedule, epoch and exclusive end to the request, grant and detached
final-ID proof. No author, relay, credential renewal or policy change
can move a live boundary. Whisper and credential clocks are independent.

**Initial AU03–AU04 schedule.** Use 30-day periods from 2025-12-13 00:00 UTC
plus a public offset of 0–29 days. From `record/about[0]` encode
the exact pair `[resource/kind, resource/id]` as a JCS array in UTF-8.
Read the first eight bytes of its SHA-512 digest as an unsigned
big-endian integer modulo 30. Add that many whole days
to the origin. Use the resulting start plus integer multiples of 30
days and the agreed clock to select the current half-open period.
Recheck it at commit and admission. Never fold case or use
a topic, URL alias, author or first arrival to set the phase. This
fixture computes only a time bucket. It creates no resource identity.

For map M (`["map","M"]`) the offset is 19 and day 0 is 2026-01-01
00:00 UTC. Map N (`["map","N"]`) has offset 11. Its boundary falls on
day 22 while M's falls on day 30. Multiple pairs can share a bucket.

**Changing the schedule.** Pin the authorized revision and its
announcement time. For each pair, the first boundary of the old
schedule strictly after that time becomes the new origin. End the
old period there and start the new one at that same instant. Apply
the new duration from that origin without adding the offset again.
Use the same rule for previously unseen pairs. Replay the verified
revision chain on restore, independently of local receipt or first
use. Defer on gaps or conflicting revisions. A schedule change cannot
extend an existing slot or grant. A longer comparison window needs
prior retention approval under [P112-017](persona-privacy-baseline.md#activation).

At the boundary every reader drops the old weight, even offline or
on a cached view. Keep authorized history. Recheck time before each
count and on restore. If current time or coverage is uncertain,
withhold a current result. The next epoch permits a new first rating
without a predecessor. Require fresh approval and, in narrow mode,
a fresh key. A standing key may recur by choice. No carry, cross-epoch
revision, late admission, competing old head or replay can change
the new total. Apply [P026's viewer gate](../026-resource-opinions-and-discussion-surfaces.md#rating-results)
separately. A committed rating need not yield a public aggregate.

**Candidate for P112-014.** Pin one logical decision owner per slot
across counters and issuers. All authors in a mixed profile, including
direct participants, need the same single-advance check. With the
P112-017 counter, this requires a credential over the holder secret
even for a direct author. A standing key remains optional. Agora
receives no participant lookup key for a pseudonymous record.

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
   non-commit. An uncertain result blocks competing advances in the
   same epoch. Recover exact bytes only within the preparation limit.
   Reconcile delivery before retry and recheck consent and admission.
   A timeout, key rotation or failed delivery cannot free a committed
   slot. Defer if the head cannot be recovered.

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
Only the rating cutoff closes the slot on a schedule. Losing the
private record early requires deferral within the live epoch.

### Replies and moderation {#threads}

For a new thread reserve one opening before certification. Bind it
exactly once to the signed root and finalize the author's line before
releasing the [detached proof](../035-agora-topic-addressed-record-relay.md#discussion-admission).
No earlier line can exist for a genuinely new root. If this cannot be
proved, defer. An existing root always takes the ordinary line check
before any issuance. Never use an opening to probe an existing thread.

For this profile the opening evidence binds the final root and a
single public reply window, including for a directly signed root.
Preview the intended five-minute opening round and bind it to the
request. Require the authenticated root commit in that round or
repeat approval. Its start W fixes the fixture deadline at W + 7 days.
Open only after root admission. A late reader, a new author and a
restored replica all inherit the same end. Show it before joining. At that
instant the thread becomes read-only. Refuse new lines and replies
even under live grants. Late copies may convey verified history
only. Never reopen the root, extend a subtree or authorize writes
from a missing anchor. A new discussion needs a new signed root.
If the clock or opening proof is uncertain, disable new replies.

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

**Revision 2, 2026-12-30. Design input for P112-017.**
Supersedes [revision 1](#scope-retention-r1).
This review pins the limits and expected refusals for the fixtures.
P112-014 remains open for feasibility, policy and the other AU gates.
No change to the [Alpha clocks](alpha-baseline.md#clocks) or matrix.

For all contributing modes pin one logical authority for each of the
following comparisons across issuers, devices, replicas and aliases.
Derive scope from verified inputs. Include the federation and a
distinct purpose. No choice of transport, signing mode, verifier,
policy revision or restoration can create a fresh namespace.

**Invariant.** The evidence for a constraint must last at least
as long as the constraint. Refuse a profile with a shorter proof
lifetime. In these fixtures erase comparison state at the end of
the constraint. If evidence becomes unavailable early, defer the
affected operation. A missing row never grants a second use.

| Private comparison | Constraint lifetime | Evidence and deletion in AU03–AU04 |
| --- | --- | --- |
| Preparing counter | From preparation through resolution, strictly before Q ends. | Bind one hidden request. Clear refusals on return. Erase pending and retry state by five minutes or earlier scope expiry. Never commit at expiry. Reconcile or defer on an uncertain result. |
| Opinion counter | One rating per subject and primary pair within `[O, O + duration)`. The initial duration is 30 days. O starts the pair's shared epoch, even for a first rating on day 29. | Keep the epoch-specific digest and head commitment from first commit to epoch end. Every revision inherits the cutoff. |
| Thread line counter | One line per holder from first participation until W + 7 days, including the opening author's line. | For the verified topic and final root keep the scoped digest and line commitment only until the common close. |
| Thread budget owner | Two replies in the authorized budget window, ending no later than thread close. | Keep only the budget digest and remaining allowance until the earlier end. No refund on reset or renewal. |
| Thread mute owner | From the mute decision until withdrawal, expiry or thread close, whichever comes first. | Keep only the independent mute digest and decision until that end. Preserve unrelated local blocks. |
| Whisper source counter | One source per admitted context and epoch until influence ends. | Follow the [independent Whisper schedule](persona-privacy-baseline.md#clocks). Neither O nor W determines its end. |

For the main runs apply the existing ten-day budget from W and
mute from W + 1 day to W + 14 days, both capped at close. Verify
the earlier ends separately below. Give each owner only its own
cutoff and evidence. Prove the applicable scope without disclosing
a root or line ID. The deadline can still narrow the set
of possible resources or identify a rare thread. Test that inference
in [PV4](persona-privacy-baseline.md#inference).

Each counter may retain only a digest of its verified scope and tag
for equality, its stated decision data and the cutoff. Under P112-017
keep raw tags at the holder. Erase private proof inputs and transcripts
at the counter on return, refusal or crash. Keep author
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

**First use needs a complete current view.** Establish the start of
each epoch or thread and the authoritative state since that start.
Missing history, an empty restored replica or an old receipt cannot
substitute for that evidence. Never ask an author to prove absence
in a closed period. A verified fresh period with complete history
admits first use even by an older enrollment. Check the independent
[reset horizon](persona-privacy-baseline.md#lifecycle) and live
restrictions first. Do not retain permanent per-resource tombstones.

#### Superseded scope review {#scope-retention-r1}

Revision 1 (2026-12-29) erased heads 30 days after the first rating
and lines seven days after the first participation while both rules
remained live. A new author could then be indistinguishable from a
returning one. Revision 2 ends authority at a common cutoff instead
of archiving the private comparison indefinitely.

## Trade-offs and failure modes

A scoped revision chain or thread intentionally links posts inside its
boundary. A standing persona can expose interests across years. Separate
keys cannot hide distinctive prose. An eligibility office that learns a
rare resource or thread may infer the author from a public record. A
durable reservation may reveal interests long after a ticket expires.
Staggering spreads renewals across resources. It cannot spread the
rush for one popular pair. A rating on day 29 has at most a day of
weight. Show its exact end before signing. An organized early group
can still meet a small publication minimum, and a quiet resource may
never reach it. Compare cohort size, delay and peak load before
choosing production parameters. The archive still needs G5 review.
Neither the UI nor a cache may silently renew influence to avoid an
empty current result.

| Failure | Required outcome |
| --- | --- |
| Unknown proof profile, unavailable private state or stale status | Defer new authority. Never retry under a more revealing identity. |
| Lost key or conflicting successors | Preserve history. Do not grant a new slot, accept an unproved successor or publish private recovery links. |
| Complaint about one post | Keep local blocks and the [one-act procedure](../112-nymosium.md#accountability). No sibling search, automatic reputation change or wider disclosure. Preserve protected reporting and appeal. |

## Open questions before admission

For the standing profile, [P112-018](persona-proof-feasibility.md#commit)
adds a test of partial success across the line, allowance and mute
owners. Exercise [a later mute](persona-proof-feasibility.md#mute)
while the author is offline and the budget still permits a reply.
Keep this separate from filtering an author on one device.
In [NP09](persona-proof-feasibility.md#inference) compare a sole
possible applicant for the pair or thread with several possible
authors. Reject a standing profile that exposes the participant
behind the public key to eligibility alone.

For [P112-017 profile H on r2, draft 1](persona-privacy-baseline.md#h-profile)
repeat NP09 with hidden use in `H` and `H+hold`. Test
[local resolution](persona-privacy-hidden-use.md#local-resolution)
only in `r2+hold` and `H+hold` in synthetic NP04, NP05 and NP10 runs.
Keep the frozen `r2` control and the single-counter outcome unchanged.

In the two hold trials require local readiness before a possible
joint commit. At Q only a writing owner still uncertain about that
decision may create a hold. Prove non-entry to release an earlier
preparation. Reading a line or mute never creates a hold.
Require the private digest and original
U cutoff before that decision. Preserve only that digest and
minimal local state. Defer conflicting changes to the line or
rating head. For a budget hold reduce the available allowance by
exactly one, even across restarts.
Test budget reset on day 3, thread close on day 7 and rating cutoff
on day 30 in the respective fixtures. Erase each hold at its own
cutoff, including immediately if Q coincides with U. A refusal or
proven abort leaves no hold. Check that Jan can still contribute.

In all four configurations commit a line and cancel publication.
Keep the slot occupied without exposing the line. If a valid edge
from that line cannot be demonstrated, defer succession through
thread close. Test this separately from an uncertain decision.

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

Use the [revision 2 schedules](#scope-retention-review). Reject
unbounded private history even for opaque digests. Can each owner
verify a complete current period after recovery within its budget?
Test both erasure orders before proposing different clocks.

## Implementation recommendations {#reuse}

| Reuse first | Addition to review |
| --- | --- |
| P015 and S026 key custody, successor checks and prepared replies | Keep a local selection of mode, exact subject, persona key reference and predecessor. Use independent random narrow keys. Keep the selection and other persona choices off the wire. |
| P112 private reservation, status and one-act execution | Separate the private slot from the public scoped author proof. Reuse status and recovery checks at the two [retention boundaries](#retention). Test atomic retries and erasure before Schema Gate. Never export Whisper `source/ref` or a case handle as author identity. |
| P035 signed envelope, P081 scoped claims and P041 admission | Bind proof to the reviewed candidate with the existing non-circular projection. Keep assertions out of `plain-comment.v1` and `resource-opinion.v1`. Version any insufficient proof contract. |
| P026 resource and viewer projections, P035 parent traversal, S023 delivery | Derive the target from verified records. Publish through existing intent, delivery and readback operations. Maintain one viewer-specific projection across transports. No parallel forum, ratings store or identity directory. |

## Acceptance criteria {#acceptance}

Use two participants plus a third for the aggregate tests, two devices
for one participant, two counters and independent receivers. Compare
visible records, aggregates, private state and traces. The following
are proposed gates, separate from N01–N18.

| ID | Scenario and required result |
| --- | --- |
| AU01 | Run Alpha N05 unchanged. Reject a nym comment or rating under the old profile even with a valid Whisper certificate. Reject unknown profiles and attempts to reuse a sponsored comment for protected publication. |
| AU02 | Rate map M as 4 with no text under a narrow nym, then change it to 5 with a valid revision after renewal. Show one eligible 5 and permitted history. In an explicitly admitted mixed count a second participant's direct 4 contributes separately. The aggregate stays pending. Agora and readers see only the chosen public author for each record, no private uniqueness key or participant binding for the nym. A parent URL and an unrelated map get independent narrow keys. |
| AU03 | Race first ratings and revisions across devices, issuers, topics, direct signatures and restored backups. Sign two different IDs over the same candidate projection. Finalize only one. Reject absent or swapped detached proofs. Abandon before commit, then lose the reply after a separate commit. Only the former releases a reservation. The latter recovers one result within Q and the epoch. After the boundary verify admitted history only. No visible change until admission. Defer combined counting after a legacy import without comparable evidence. |
| AU04 | Open two threads in one topic about M. Recognize the author and preserve a mute through nested replies and verified succession only inside the chosen thread. Try another device or a reset in the muted thread. No parallel author line or fresh posting budget. Compare both threads and M for shared author identifiers. Copies of either root retain its identity. |
| AU05 | Admit two replies with fresh proofs under one current credential without contacting the issuer. Reject a replayed nonce and a reply lacking the stricter subtree grant. Admit the latter with the required fresh authority. Reject substituted parents, roots, resources, audiences, kinds, schemas or policies, cycles and two roots for one opening. Keep incomplete ancestry out of active views until independently verified. |
| AU06 | Attempt a revision by a namesake, an unauthorized change to direct authorship and a successor with a lost key. Refuse all three. Test conflicting heads and hidden versus absent predecessors. No extra weight, leaked reference or change to a protected viewer's result. |
| AU07 | Deliver the same signed bytes locally, via relay and by authorized direct copy. Deduplicate after restart. Fail a new admission with stale or withdrawn authority. Preserve independently verifiable history. No private ticket or uniqueness key in public records, errors or logs. Reject stable cross-scope handles except the public author ID where the author explicitly chose and policy permits that linkage. |
| AU08 | Restrict one covered operation after a valid one-act decision. Test a new nym, participant key and alternate route. Preserve the restriction in scope and allow unaffected actions. Exercise notice, appeal, reversal and deletion without exposing other acts. Repeat sparse-context inference tests. |
| AU09 | Optional wider modes. Preview two communities in one federation. Reuse a persona only where explicitly chosen and admitted. Changing the community, target or audience requires new approval. Cancellation, disabled modes and failed issuance produce no substituted author. |
| AU10 | Optional wider modes. Show that a standing persona links the selected posts, while fresh narrow posts share no public identifier. Stop reuse on withdrawal. Preserve earlier links, one current rating per resource per epoch and operation limits across all choices. |

**AU03 and AU04 retention runs.** Use the
[review clocks](#scope-retention-review). In the main runs Ola rates
M and posts two replies before the mute starts. Probe each cutoff
one second before, at and one second after. Lose a reply at Q,
restore a stale backup and reconnect an offline counter. No erased
state returns. No competitor wins on uncertainty.

| Run | Required observation |
| --- | --- |
| AU03, O = day 0, W = day 27 | Revise on day 29. On day 30 erase the private head and remove its weight at every reader. Keep the line, spent budget and mute until day 34. Reject a late old proof and an old predecessor in the new epoch. In the next eligible preparation round of the new epoch admit fresh first ratings by Ola and by Jan, an independent holder enrolled before day 0 who has never rated M. Observe two eligible weights and no published aggregate. A replica missing current history defers both. |
| AU03, staggered results | In a separate run give M and N three visible ratings each on day 1. At day 22 only N rolls over. Leave N pending and check that M still has its result. At day 30 M shows its last eligible result as dated history with zero weight. Repeat with no eligible history. Apply the same cutoffs to aliases, cached and offline views. Reject a shifted phase for the same pair. |
| AU03, schedule change | In a separate schedule test announce a 60-day period on day 25. M completes `[0, 30)` and starts `[30, 90)`. N completes `[22, 52)` and starts `[52, 112)`. Probe one second before, at and after each handoff. Require exactly one period and no carry. Replay offline on day 53 with no prior local ratings. Require the same starts and ends. Reject a second offset or a cutover at receipt. Without approval for the longer U, defer new counting at each handoff and still erase the old state on time. |
| AU03, exposure | With two eligible ratings of 5 and 4, add copies, text alone, 0 and a third rating hidden from this viewer. Keep the pending view identical to the run without those additions. In a separate run admit a visible third 3. Show a mean of 4 where permitted. Revise 3 to 0 or withdraw visibility. Suppress the aggregate again, including in caches and rankings. Do not revive 3. An epoch closing below the minimum supplies no historical score. |
| AU04, O = W = day 0 | At day 7 erase the line, budget and mute. The thread stays readable and closed on every route. The rating still counts until day 30. A restored grant, a fresh key or an old root copy cannot reopen replies. |
| AU04, isolate close | Remove the mute and leave one unused reply. In independent runs admit Ola's reply and Jan's first line in the last feasible issuance round. With P112-017 start 420 seconds before close, obtain status at −300 and commit at −180. A start at −120 cannot finish before close. Check the open window at −1 separately. At 0 and +1 refuse new replies and first lines, including a prepared reply. A late copy of an earlier commit carries history only. Admit both in a fresh thread. No identity lookup or renewal of the old line. |
| AU04, deadline alone | Hold every other check valid in a controlled reader test. Present the same authorized reply candidate at −1, 0 and +1 second relative to close. Only the first passes the window check. This isolates the cutoff from issuance and Q. |
| AU04, earlier controls | Use three-day budget windows clipped at close. Spend both replies before day 1. Mute from day 1 until day 5. At day 3 discard the old spend state. The mute still blocks a reply with fresh allowance. At day 5 admit a reply on the same line. At day 6 renew only the budget. At day 7 all remaining controls end. |

In separate runs attempt a second initial rating during a live epoch
in a singleton scope, including after a direct first rating. Hold
the prior record and credentials fixed. Compare with abandoning
the draft locally.
The losing holder and private counter see the refusal. Eligibility,
issuer, final-ID verifier, relay and reader see no additional attempt.
Reuse this comparison in [NP04](nym-personas-and-operation-proofs.md#acceptance)
when testing standing keys.

## Next actions

The [P112 tracker](../112-nymosium.md#tracker) owns P112-014–016.
Run AU01–AU08 for the narrow profiles before considering AU09–AU10.
Record design decisions, schema admission and measured end-to-end
evidence separately. No task here blocks Alpha.
