# P015-019 – Whisper status and epoch closure

**DOK-05 · Revision 1 candidate · 2027-01-01.** Open for review.
This proposal concerns the accountable Alpha family only.

Based on:
- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md`
- `doc/project/40-proposals/112-nymosium/alpha-baseline.md`
- `doc/project/40-proposals/081-horizontal-protocol-primitives.md`

## Executive summary

A reader can miss a public round and still verify the next complete
view. An issuer cannot skip an instruction and certify that view.
Check issuance before return, admission before counting and the
current standing of admitted contributions before each fresh effect.
At epoch end erase private withdrawal links on time even when that
leaves the final result unproved.

## Context and problem

[P015-012 r1](publication-context-continuity.md#boundary-vectors)
requires evidence for a committed issue, two independent exclusions
and one effective source per holder in each context. The
[P112-001 r3 clocks](../112-nymosium/alpha-baseline.md#clocks)
end private links by the epoch boundary. An imposed withdrawal committed
one second earlier can still be in transit at that boundary.

**Existing evidence.** The [P015-006 lifecycle](../015-nym-certificates-and-renewal-baseline.md#v2-status-lifecycle-and-portable-epoch-closure-2026-10-30)
fences terminal writes. At Node `2c4f53c71`,
`nym-core/src/status.rs` checks cumulative exclusions on advance.
These are reuse points. Neither proves which private instructions
an accountable issuer applied. Keep the old profiles, locators,
signatures, replay rules and offline results unchanged.

## Proposed decision

### Scope and slot ownership {#scope}

Use the [P, C, e and G definitions](publication-context-continuity.md#identity).
Before any private demand, admit one schedule and complete slot
domain per federation, logical issuer, P and epoch e. Pin a bounded
ordered list of public cohorts, width per cohort, bit order, parts,
authority and initial predecessor. Resolve this domain under
the admitted policy in G. No new grant identifier is needed.
Each cohort can serve many C. No public partition or resource name
derived from C, person, source or first issuance. A front, key,
route or process change preserves the domain and its order.

The two issuer fronts share one durable order. Reserve capacity
before signing.
Draw uniformly from free positions across the applicable common
pool, with no private ranges. Atomically claim (cohort, e, position)
before the signer can act. Release the claim only on proved
cancellation before signing and before exclusion on either axis. Fence delayed
work on that claim under the [same order](issuance-quota-and-capacity.md#order).
An applied exclusion keeps the position occupied through epoch
end even if later proved unsigned. Fence an uncertain signature.
From signature through epoch end never reassign, even on failed deposit,
expiry or reset. A retry resolves the same reservation. A renewal
uses another position for the same source. Occupancy sets no public
bit. Refuse exhaustion before signing or spending the ticket.
Preserve the same capacity fence after recovery. Keep private
joins only for their permitted purpose and term.

The signed certificate binds that position, issuer, P, exact use,
source and activation interval. At the issuer bind the deposited
result and the ordered consumption to those exact bytes. Keep the
[issue check](publication-context-continuity.md#time) private. Before
return prove in the shared order that this consumption and allocation
belong to the issuance prefix applied at the selected signed cut.
A same-tick commit needs proved precedence. Recheck clearance and
the actual head on recovery. No consumption, uncertain order or
missing coverage means no release. Do not publish a per-issue
revision, occupancy proof or private log digest.

In the Alpha fixture the spacing of cuts is at least the maximum
certificate lifetime. At most one cut falls in the half-open
interval from signing to expiry. A reader checks a cut in that
interval for first use and honors any stronger local floor.
Activation can be later. A cut before signing cannot cover that
position. The issuer alone checks the order within a tick. If
that cut missed consumption, no later cut can fit this attempt.
For continued weight use the verified admission and a fresh head.
Any other cadence needs an explicit coverage argument.

A reader trusts the mandated issuer to enforce that release fence.
Check the admitted certificate, exact use, activation, common
status floor and slot against the current signed domain. A clear
bit proves neither issuance nor admission. Exercise the private
producer separately, including a signed result withheld before
consumption. A producer bypassing its fence is a trust failure.

### Build one complete head {#coverage}

Use the existing [withdrawal path](../112-nymosium.md#admission).
An imposed decision binds at its original authoritative commit.
A [holder request](source-withdrawal-and-replacement.md#last-stop)
is pending until its issuer commits the stop durably. A request
or a local block on new tickets and renewals alone imposes no
map update. A committed stop must appear on both axes, including
after loss of its receipt. Apply the same rule to the stop in a
replacement. Resolve the holder's authority separately at origin.
Never weaken an outstanding obligation on the same source.

For each scheduled cut distinguish these obligations.

1. The authorized decision owners attest complete ordered prefixes
   of all required streams including corrections and empty rounds.
   The profile fixes the stream set and common time basis in advance.
   Check source, scope, revision, predecessor, effective interval
   and mandate at the responsible private boundary. A later receipt
   cannot move an effective time. Exclude an event at the exclusive
   end from that prefix.
   Eligibility attests only mandatory obligations in one scheduled
   form, even when empty. No optional request count, digest, flag
   or alternate proof on loss. Prove completeness independently
   of delivery of pending requests. If a lost batch could hide a
   required instruction and that proof is missing, withhold coverage.
2. The private executor and eligibility office verify their respective
   inputs, apply the covered operations across affected keys and
   outstanding rights and attest completion. Eligibility addresses
   only live opaque handles at the issuer. The issuer applies ordered
   invalidations across all affected slots, including earlier
   certificates still carrying influence. Preserve the
   [separate views](../112-nymosium.md#knowledge-matrix).
   Keep individual receipts with their authorized owners. No shared
   case key, reason, participant, receipt list or sanction label
   accompanies a slot update.
3. Each boundary authenticates the input prefix it completed and
   its output through the same scheduled horizon. Require complete
   application under one issuer order against issue, renewal and
   reset. Resolve concurrent issues on the correct side of the
   exclusion. Refuse refresh on an unfilled sequence gap, including
   one concealed by a later empty batch. An authenticated complete
   cumulative replacement can repair a lost batch only if it proves
   all intervening effects, order and corrections.
   Also prove the issuer's own complete order through the cut,
   including committed holder stops. No receipt is needed from
   the applicant. An unknown issuer prefix still blocks coverage.
4. Sign only after every required path proves coverage through
   the declared instruction cut. Let h be the exclusive horizon guaranteed
   by the least advanced applied stream, rounded down to a common
   admitted boundary after clock uncertainty. Carry that boundary
   as `covered_until`. An issuance cut b can follow h. Their order
   and worst separation must fit the approved schedule. Missing
   mandatory instruction evidence differs from an agreed lag.
   Never use the issue prefix, grant cut, receipt time or
   signature time as h. Include the effects of
   every relevant earlier decision in [correction order](#standing).
   Apply known exclusions
   immediately. Do not omit a known stop to publish an older cut.
   Withhold an incomplete head and suspend dependent effects on
   loss of required coverage.

The producer checks actual completion under the existing mandates.
The reader checks the issuer's signed assertion of completion.
No new independent proof of honest production is claimed.
Keep private working records within the earlier applicable L,
T or D cutoff. Test producer faults with isolated synthetic traces.

### Signed values and delivery {#heads}

Use distinct live and final signature purposes. Bind the following
semantic fields in a single consistent head covering **all** cohorts
of the admitted scope. Physical segmentation is optional.

| Field group | Required meaning |
| --- | --- |
| Common | Family and version, kind, federation, issuer, mandate, P, e and bounds, schedule and full slot domain, ordered revision, previous published revision and digest or initial pin, covered_until, both complete maps, scope assurance, signer and signature. |
| Live | Scheduled status cut, issue time, inclusive start and exclusive expiry bounded by the underlying authority, leases and attestations. No claim about future decisions. |
| Final | Terminal order after all live heads, last scheduled epoch boundary, covered_until equal to epoch end and actual closure time at or after end. No live interval. |

For a cohort of width W, send W bits per axis. In the model index
from zero in increasing position order. On each axis 1 excludes
and 0 records no applied exclusion. A free position and an unbarred occupied
position look the same. Never clear a bit. Bind part indices, total
and exact contents under the head. No occupancy, case, reason,
private predecessor or source grouping. Fix the encoding and
signature inputs at B1 after review. Identify a published head
by its canonical signed content excluding signature randomness.
Check the signature separately even on replay.

Bind [one-source assurance](publication-context-continuity.md#replacement)
to the very same head, scope, cut and complete domain. Require
`proven` for fresh counting. Missing, stale or `unknown` assurance
defers it. A proven violation or `violated` suspends the affected
scope pending independent repair. A signature cannot promote
incomplete evidence. Exercise the entitlement, ordering and drain
checks at the issuer. Never combine shards from different heads.

Schedule the same full distribution even for idle cohorts. Fetch
all parts via the authorized [public route](../../60-solutions/010-anon/whisper-accountable-routes.md#status)
on that schedule. Deny context status and closure lookups for the
new family before consulting occupancy, including aliases, caches
and HEAD. A cold start, manual refresh, missing part or retry never
triggers a private lookup or a direct fallback. Keep legacy routes
available only on their admitted families.

### Advance and recover {#advance}

Both issuer fronts serialize **every** live or final head in one
order. Reserve its schedule position and predecessor before
signing. Fence stale writers. Persist the exact signed bytes and
commit the publication in that order before any part can escape.
That commit fixes the predecessor for the next publication, even
if no reader acknowledges delivery. Recover only those bytes at
either front, under the same purpose, dates and schedule. Never
sign a replacement for a committed revision or renew its lease.

A crash before commit permits skipping that position only with
proof that no head escaped or can still escape. Fence the attempt,
discard unpublished material and consume the position. On uncertain
delivery count a possibly released head as published. Reconcile
against the durable order before advancing. If its bytes or order
cannot be established, suspend production. Never guess a skip.
Late recovery can supply history but cannot make an expired head
current or trigger an extra distribution round.

The P081-022 host verifies bytes, purpose, mandate, domain, complete
shape, schedule, time bounds, coverage and order before
installing a head atomically. Keep a durable floor including
the digest, both maps, time, coverage and terminal state. An identical replay is
inert and cannot renew freshness. Reject rollback. Quarantine
authenticated contradictory histories. An unauthenticated packet
cannot poison an already valid floor.

A later head, including a final, names the last actual publication.
Check strict revision advance, nondecreasing times and coverage
and inclusion of all known exclusions on each axis. A known
predecessor must match exactly. A named predecessor behind the
local head or at or above the incoming revision is contradictory.
On a jump over unseen publications require the issuer's
authenticated cumulative statement and consistency with every
retained observation. Check any later supplied intermediate
against both neighbors before using it as history.
A jump does not prove event order in the gap or
exclude an unseen fork. If a scheduled publication was skipped,
do not invent a predecessor.

Only on proved first observation of this scope may the host use
the admitted initial predecessor as its floor and apply the same
jump checks, even mid-epoch. Require authenticated initialization
evidence independent of the recoverable store. An empty store
cannot establish first contact. Lost or uncertain history requires recovery.

Restore against an independently current authenticated checkpoint
of the issuer order, including terminal and conflicting heads.
Two matching stale replicas cannot establish it. Without a trusted
floor or on unresolved conflict suspend the affected view. Preserve
independent historical evidence. Reconcile under current authority
before resuming. Never install a lower floor.

For each live effect apply the [freshness guards](publication-context-continuity.md#freshness)
for that operation. Check the independent administrative cut
where required. Honor earlier lease and mandate ends. Require
the latest possible use strictly before h + 900 seconds, even
offline. Charge uncertainty once.
An already verified exclusion acts immediately. Record local stop
and actual delivery separately. See the [DOK-04 probes](accountable-release-window.md#acceptance).

### Reader and correction boundary {#standing}

Before admission verify each publish, correction or retraction at
its authorized boundary, including the independent final guard
where required. Persist the integrity-bound projection of scope,
source, certificate digest, cohort, e, position and admission
proof digest with its record. Rebuild only from authorized evidence.
Keep that projection under the record's own proof horizon. It grants
no access to issuer joins.

- Refuse a missing mandatory signed field or substituted slot.
  Defer missing retrievable auxiliary evidence outside the admitted
  inventory, bounded by the original deadline. Revalidate on retry.
  Neither adds an exclusion, advances the inventory or changes the
  current commitment or latch.
- Open a verified view only with a complete admitted inventory
  and current applicable status. Broken integrity of a retained
  dependency, missing required coverage or stale evidence yields
  `Unknown` for the affected view. Suspend fresh effects. Do not
  turn uncertainty into zero, omit a damaged record or infer fault.
- Within a verified view deny covered new submissions on the
  submission axis. Check existing weight on the influence axis
  independently of certificate expiry. Preserve admitted retractions
  even if their signing certificate later expires or is revoked.
  Apply exclusions before selecting representatives. Use the
  [P013 counting rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting)
  on the whole eligible set in one audience, C and e. No change
  to legacy counts or the new N + 1 rule.

Under [P018-15](../018-layered-capability-limited-participant-restrictions.md#implementation-status)
apply a correction only to the authorized decision source.
Recompute affected effects and return the required private receipts.
Preserve independent restrictions. Correct historical explanations
without clearing either map, reviving a certificate, undoing an
admitted retraction or restoring withdrawn support.

**SC05 · Application boundary.** Order the first durable
application to the issuer maps against authenticated correction
of the source. Check the complete authorized order again at that
write. If the correction precedes application, discard the invalid
instruction under D and do not set a bit for it. In particular,
resolve both in one batch before writing. A prior local refusal
remains a refusal. If application committed first, preserve the
bit even before publication. A replay cannot apply a corrected
source anew. Process independent sources on their own merits.
Unknown order withholds coverage and dependent effects. Never
delay a known stop to await a possible correction. Check this
boundary with P018 and P112 against
[P113 correction](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#correction)
before adoption.

At one issuer apply each instruction to all its covered positions
and axes at one logical commit. Order a correction on one side of
that commit, never between two positions. A complete private batch
can supply this boundary without grouping handles by participant
for the issuer. Partial writes cannot support a receipt, a new head
or a claim that the instruction took effect. Preserve the stop
during recovery. If application cannot be proved before erasure,
follow the [closure rules](#closure) without extending L.

After full source withdrawal a fresh contribution needs an admitted
successor after drain or a fresh epoch. DOK-07 owns the transition.

### Close without extending L {#closure}

At epoch end stop live use and assignment. Fence further live writes
and erase all private joins by their own deadlines, including after
restore. To sign a final require complete coverage to epoch end,
including the empty case, and exact cumulative application on both
axes. Earlier live publications can be missing. A decision at or
after end cannot change the old maps. Apply continuing restrictions
independently to later epochs. A disputed boundary defers closure.

**DOK-05 choice, 2027-01-01.** Closure is conditional. Require
a final on complete evidence within the scheduled opportunities.
If the first mapping needs an erased link, the epoch remains
without a final. This is a required refusal to certify. Record
the availability loss even when the refusal is correct. Keep
verified historical admissions and withhold conclusions that
require closure. This gap conveys no authority for a later epoch.

At epoch end expire an uncommitted holder request. Require the
complete issuer order to establish noncommit and independent
proof of mandatory coverage. Only then can a lost request leave
the affected positions clear in an otherwise clear final. A
committed stop with a lost reply requires the actual exclusions.
Never infer noncommit from expiry, erasure or silence. Preserve
only the permitted aggregate evidence for either conclusion.

Separate two delayed paths.

- **Late confirmation.** Before erasure the authorized roles have
  applied every required update to the cumulative maps. Only the
  aggregate result eligible for publication and evidence of the
  covered boundary may survive for finalization. A later scheduled
  confirmation can complete the evidence if it establishes that
  no intervening update is missing. Bind the exact maps and cut.
  No list of handles, pending private deltas or per-decision slot
  assignments survives. Verify the retention basis before B1.
- **Late first mapping.** A needed instruction first arrives after
  erasure and only the erased link could identify its slots. No
  final can be certified from the remaining evidence. Keep closure
  unresolved. Do not extend L, open a deposit, assume a clear bit
  or invalidate the entire cohort to manufacture an exact answer.

A correction alone need not locate a slot after L. Require proof
through the boundary that all map changes were already applied
and the remaining interval requires no further bit. Keep any
applied bit. A missing restriction, doubtful order or missing
application proof cannot be recast as a correction-only interval.

**Counterexample.** Two holders have one live position each.
Swap their private mappings while keeping both published maps
clear. After erasure the same late restriction on one holder
requires different maps in the two histories. Even a complete
decision log cannot distinguish them without the missing link.
Late confirmation cannot stand in for this test.

After full proof, durably seal one terminal value in the shared
order before publication. Persist the exact signed result before
delivery. After an ambiguous response the other front recovers
the decision without another terminal choice. Publish at a common
scheduled opportunity. Refuse a different final or any later
live append.
A verified signed conflict defeats reliance on that closure.

**Public closure schedule.** Before the epoch starts, fix a
bounded sequence of scheduled closure opportunities. Fetch the
same parts at all of them, including after success.
For each scope repeat the exact final if available.
Otherwise return one common padded unavailable response with no
reason, progress indicator or case reference. Keep the same timing
and size as for a final. This response is distribution only. It
has no revision, grants no authority and cannot invalidate a
verified final. Without a verified final wait only for the next
scheduled opportunity. At the last, record unresolved history
on failure. A transport outage can still be visible. No extra
query or inferred clearance follows.

Readers can distinguish a final from its absence and see when one
first appears. Even without a reason this can suggest a late
decision or failure. Include this inference and actual outages
in N17 and the notice review with P112 before adopting a schedule.
[P112-001 r4, V5](../112-nymosium/alpha-baseline.md#r4-closure)
proposes this comparison and a limit for the unpublished aggregate.
Neither the r3 clocks alone nor a successful final admits this view.

Offline readers check the same scope, authority at signing,
predecessor and floor, both maps and complete coverage, with
epoch end ≤ closure time ≤ evaluation time under proved clock
bounds. A zero for an admitted slot proves no applied exclusion on
that axis through the epoch. It says nothing about a corrected
instruction withdrawn before map application or an uncommitted
holder request. A one alone cannot date the change.
Use retained timed evidence for order relative to admission.
Missing proof leaves that question open. A final grants no new
submission, weight or right in the next epoch.

## Acceptance {#acceptance}

Use independent synthetic runs. Use seconds, exact time unless
varied, e = [0, 86400), valid grants, current independent guards,
two cohorts of eight positions each and live cuts 0, 300, ...,
86100. The fixture numbers live revisions from 1 at 0. A skipped
publication consumes its schedule position. Terminal revision
289 is reserved for the final. At a live cut b take issuance
through the ordered cut and instructions through h = b unless
varied. This isolates semantics under an assumed common round.
Repeat with separate rounds and measured costs under TW06.
For unrevised axes start with all zeros. Name set positions by
index within the first cohort unless stated otherwise.

| ID | Input, change and expected result | Consumers |
| --- | --- | --- |
| SC01 | Prepare at 240, consume at 270 and include position 3 at 300. Permit return after verified installation and clearance. At commit 300 permit that cut only in the order commit then cut. Reverse or obscure the order, or use the opening map instead, and withhold. Race I1 and I2 for the last position. One reservation wins. Retry after lost response returns only its original live result. Allocation alone leaves both maps clear. Proved cancellation frees an unsigned position only before the first exclusion. Ambiguity, failed deposit after signature and restart do not. Replay the [IQ03 race](issuance-quota-and-capacity.md#acceptance) with its pool. A single applied exclusion bars reuse of 7 even after proof of no signature. | IQ03, SW05, WB03/04/10, N02/04, TW01–03 |
| SC02 | Start from revision 2. At 600 set submission bit 3. At 900 add influence bit 3. Compare receiving all heads, missing revision 3 in transit and no publication at 600. At revision 4 both maps contain 3 in each run. Its predecessor is 3, 3 and 2 respectively. At revision 5 drop either known bit or a cohort. Reject that head. Separately drop a required application receipt before signing. Withhold publication even after a later empty batch. Recover only with complete evidence. No inference of when the bit changed from a jump. | WB06, WC04, N11 |
| SC03 | Give two readers revision 4. Replay identical bytes, then try revision 2. No refresh or rollback. Independently seed a signed fork at 4, a successor naming 2, and a known predecessor with the wrong digest. Suspend on each conflict. Restore both local replicas at 2 against independent floor 4. No use until consistent recovery. Separately with h = 0 isolate the outer guard at 899, 900 and 901. Only 899 passes. Error 5 moves first suspension to 895. Re-signing with unchanged h buys no time. | WB06, WC04, N11, TW05 |
| SC04 | Admit a report from S on 3, its correction on 5 after renewal and another source on 6. Count two. For a retraction from S authorized on 7, omit the signed slot, then substitute 6. Refuse each and keep the same two, inventory revision, commitments and latch. Withhold an auxiliary proof alone. Defer outside inventory, then admit exactly once on timely completion. Count one even after revocation of the retraction certificate. Damage that admitted binding on restore. Expect Unknown until verified repair. | WC05/11, N06, EC07 |
| SC05 | Use the initial SC04 pair. Expiry of both S certificates alone preserves two. In a separate run apply a P113 restriction before expiry. Bar covered new submissions and preserve two. After certificate expiry a confirmed quarantine on the topic withdraws S on 3 and 5, including expired certificates. Count one. Preserve the other topic. In a fixture where a separate restriction still applies, correct only the quarantine and replay its stale instruction. Correct the explanation once, keep the independent restriction and count one. Only after independent clearance and drain can a fresh successor report restore two. A missing cohort or unknown assurance prevents a fresh count. Violated assurance suspends the scope. | WB05/06, WC05/11, N09/12, EC07–08 |
| SC06 | Run the boundary histories below through one issuer front. Where signing succeeds, crash before distribution and recover on the other front. On sufficient proof require the identical final and a positive offline check. Refuse an early final, wrong epoch, changed final, later append and live use of a final. Replay a signed conflict and withhold the disputed conclusion. Prove the unaffected next epoch independently. | WB06/08, WC05, N09/11, EC08 |
| SC07 | Replay empty, reserved but unused and issued but unpublished runs with identical public inputs and no exclusions. Compare every signed payload, part size and fetch schedule including final and restore. Require equality before randomized signing. Compare refusals on both context routes, aliases, HEAD and cache hits and misses. A legacy control must still work. Seed a request-driven fetch and an occupancy digest. Detect both. Repeat with published acts, two rare contexts, one idle reservation, an urgent withdrawal and successive epochs. Report residual V4 and X2 inference. For r4 add V5 and the recovery checks below. Distinguish a missing delivery from an observed unavailable response. | WB08/10, WC08, N17, TW08 |
| SC08 | Use SC04 before retraction, N = 1. Two sources meet the new counting test. Replace a contribution at equal total and require a fresh proposal. Separately refresh status alone with unchanged membership and recheck all current guards without replacing consent. Substitute assurance from another cut, or omit influence coverage. No commit. Repeat with two independent readers, delayed intake and legacy one-window replay. Preserve the old family's evidence and results. | WC04/05/11, EC06–08, P013-ADC-015 |

### Recovery and correction controls {#recovery-cases}

**SC02–03.** Crash I1 after signing revision 3 but before the
publication commit, during distribution and after delivery. In
the first case prove non-release and skip 3. Revision 4 names 2.
In each other case lose the acknowledgement. I2 recovers identical
bytes and 4 names 3. Readers with and without 3 converge at 4.
A conflicting reissue or an attempt to skip a possibly released
head must fail. Hide the durable record and withhold further heads
until repair. A proven first reader with the initial pin
accepts the complete jump to 4. A reader that lost its store after 4 cannot
take the same shortcut, even with a still-live 3. Restore the
independent floor and reject 3 as current.

**SC05.** Start with two sources as in SC04. Order a valid
quarantine at 620 and its correction at 780. Deliver the correction
before the first write or together with the original instruction
for 900. With complete ordered evidence expect no new bit and
two sources. Separately move correction to 930, apply at 900,
lose the reply and recover. Keep both exclusions for S and one
remaining source.
Repeat with an independent submission stop. It remains in force
in every order. Conceal which write won and expect no certified
result until reconciliation.

Repeat SC05 with one instruction covering 3 and 5. Crash after
staging 3, before staging 5. With proved noncommit and the old
writer fenced, order the correction before the recovered commit.
Neither position acquires the exclusion. In a separate run crash
after commit but before the receipt. Recover both exclusions
despite a later correction. Reverse the staging order and move 5
to the second cohort. Require the same outcomes. A head or receipt
for just one of the two changes fails in every order.

### SC06 boundary histories {#boundary}

Use a previously admitted position 3. Test a submission stop,
an imposed withdrawal of influence and the combined effect separately.
Cases 1–5 concern mandatory streams. In case 6 vary only the
holder request and its delivery unless stated otherwise.
Unless varied, the sole closure opportunity is 86700. On success
sign there and verify at 86701. No live use of the old epoch
survives at 86400. Preserve authorized historical and protective
paths.

1. With complete empty instructions, including an idle cohort,
   expect clear maps. Omit the live publication at 86100 and
   require the same maps with the correct earlier predecessor.
2. Commit an imposed decision at 86099, apply it in the scheduled 86100
   batch with proof through 86100. Delay proof through 86400
   until 86700.
   Erase links by 86400. Only after checking the final proof
   accept bit 3 on each selected axis. Omit publication at 86100
   in a repeat. The final still covers the change. Remove proof
   of application in an independent run and withhold the final.
3. Commit at 86399. Erase at 86400 and deliver the first
   instruction at 86700. Require no final at either 86700 or 87000
   under the SC07 schedule. End the checks with unresolved
   history. A later correction cannot supply the missing mapping.
   Reject a control that certifies clear maps. If
   a proposed implementation claims full coverage, independently
   require the correct bit in **both** swapped histories from
   [the counterexample](#closure) and inspect all retained views.
   A safe refusal cannot pass that positive service claim.
   With mapping only at the exclusive cuts, the first usable cut
   must satisfy `d < cut < 86400`. Repeat at 86100 and 86101.
   Every imposed decision in [86100, 86400) fails this mapping
   test, even at zero processing cost.
   This bound does not assume that earlier private application
   between cuts is available.
   In the 86399 run carry a continuing restriction into e+1.
   Race issuance at 86400 against the missing instruction. Without
   independent clearance withhold return. Include a certificate
   already issued before delivery and check the new slots under
   the new authority alone. Apply the stop on receipt or suspend
   on missing proof. Allow no affected use at 87299 or later
   while restricted, even if the old final never arrives. An
   earlier guard still binds. Probe a new application, including
   renewal, beyond the first certificate's expiry. Test continued
   weight separately under I3. Never restart the clock at 86400.
4. Instead commit at 86400 or 86401 with no earlier change.
   With complete prior coverage expect clear old maps. If order
   across the boundary is unproved, expect no final. For a bit
   known only from the final in a separate run, compare an
   admission with a change on either side of it. Without
   independent timing evidence the reader cannot resolve that
   order.
5. Apply an exclusion at 86100. Only a correction at 86200
   remains for confirmation at 86700. With complete evidence of
   application and no further required changes expect a final
   with the bit still set. Hide the remainder proof or include
   a required but unmapped stop and expect no final.

**6. Voluntary request.** Request withdrawal at 86000. Use the
[SW02 cutoff](source-withdrawal-and-replacement.md#last-stop)
with a 30-second path. Compare these independent runs.

| History at the last cut | Required result at 86700 |
| --- | --- |
| Lose the 86100 batch, prove the complete mandatory streams and issuer order with no stop. | The pending request expired at 86400. Both maps clear. No exclusion or successor proof. |
| Apply the stop durably at 86100 before taking the maps. Lose the reply and restore the other front from before the write. Recover the committed order. | Both maps contain 3. No duplicate write. |
| Same lost reply, but no proof of the current issuer order. | No final. Neither the old copy nor a complete mandatory prefix proves noncommit. |
| Instead impose a stop at 86000. Lose that batch and delay the first required mapping until after erasure. | No final. Reject an attempt to reclassify the stop, alone or with a pending holder request. |

In the second run the issuer's ordered write precedes its
snapshot in that tick. Do not advance the exclusive upstream
horizon to include a later instruction. Recover before erasure.
Repeat with a lost live publication and complete terminal
evidence. Expect the same two set bits. In each run retain
independent restrictions.

**SC06–07 · Recovery under proposed r4.** Restore just before
the last opportunity. Use case 2 for 86700 and its delayed
confirmation variant for 87000. With independently recovered aggregate
evidence and late confirmation, commit once. Remove that evidence
and require unresolved closure. In the one-second clock inspect
before, at and after 86701 with one opportunity and 87001 with two.
At the last opportunity finish or abandon. Before the exclusive
bound erase working state, including recoverable copies.
A restored copy cannot supply another try.
Recover an existing signed final and its floor independently of
the erased buffer. Never use that buffer for a first mapping.

**SC07 · Rare scope.** Here and in SC06 case 3 reserve 86700
and 87000 for closure. Compare an empty tail, proof delayed until
87000, an unmapped decision and loss of proof without a decision.
Expect respectively two copies of one final, unavailable then
final, and two unavailable responses in both remaining runs.
Match sizes, contacts and timing on a healthy transport. Reject
distinct reasons for the last two histories or early cessation
after success. Separately lose a delivery. Record the visible
gap and what a reader can infer together with a rare author's
later silence. Never count that gap as a decision.

**SC07 · Lost requests (N17).** Lose an empty scheduled batch
and one carrying only a pending request, with the same mandatory
coverage, proved issuer noncommit and no other changes. Compare
the issuer and public views separately. Require the same
completeness statement before signature randomness, same traffic
and clear finals at both opportunities. Detect a conditional
receipt, omission marker or extra fetch. Compare with loss of a
mandatory stop as in case 6 and with loss of proof alone. Both
give two unavailable responses if unresolved. Include eligibility's
knowledge of the request in its own combined view.

A missing final now gives more reason to suspect an imposed
decision or failure. A lost pending request alone cannot explain
it on complete evidence. The gap alone proves neither cause nor
identity. Record that inference explicitly for P112 confirmation
under SC07 and N17, including the enrollment notice. Apply the
[change rule](../112-nymosium/alpha-baseline.md#what-changes-together)
before admitting a wider inference.

For every run keep synthetic step inputs, both orders, applied
horizons, head identities, decisions, reason classes and erasure
observations for replay. Never merge real office logs. Proposed
pure models are `advance_status`, `close_cohort`,
`verify_cohort_closure` and `open_standing`. Replay identical traces
at issuer recovery, P081-022, relay admission and the P013 counter.
A weakened model accepting clock-only closure must fail SC06.
A model clearing a bit on correction must fail SC05.

## Trade-offs

Full maps cost bandwidth on idle rounds. For W = 131072, two
one-bit axes take 32768 bytes per cohort before framing. At 288
live rounds this is 9 MiB per day plus a separate final. This is
a sizing example for DOK-06, without a capacity decision. Per-case
reads save traffic at the cost of exposing interests. Public
issuance counts or changing private log commitments would reveal
unused activity. A cumulative head instead relies on the issuer
and cannot by itself expose omitted private instructions.

## Failure modes and mitigations

- An isolated front can replay an old success. Require current
  authority and an independently recovered floor before new work.
- Loss of an instruction can look like an idle interval. Require
  affirmative coverage from every owner even for empty batches.
- A missing final can outlast all private records. Preserve the
  admitted historical facts and the gap. A later correction
  follows its own mandate and cannot rewrite the terminal value.
- Correlated status changes can identify an author even with
  padded traffic. Repeat the [N17 comparisons](../112-nymosium/alpha-baseline.md#reservation-views)
  at the actual roles and deadlines before adoption.

## Open questions

Require P112 review of [V5, aggregate retention and SW02](../112-nymosium/alpha-baseline.md#r4-closure)
before adoption. Can each office prove the mandatory prefix
through close after erasing all private joins on time? Test the
admitted schedule, selective loss, backup control and both views
together under SC07 and N17.
If a consumer requires unconditional closure, withhold that
claim pending a reviewed construction or a separate baseline
decision. Check the actual head size, cadence, clock error and
independent restore source under peak load.

## Next actions

### Decision for review {#decision}

**P015-019 r1 · 2027-01-01 · Proposed, not frozen.** Review
[scope](#scope) through [closure](#closure) and
[SC01–SC08](#acceptance), including the boundary histories.
Prefer shared cumulative maps and separate authority checks over
private lookups, adjacent-round delivery or clock-only closure.
The selected rules use the atomic issuer write in SC05 and
separate late mandatory mapping from uncommitted requests in
SC06. Require no final for an unprovable mandatory update. Confirm
the boundary with P018 and P112. Obtain P112 review of views
including absent finals, retention and aggregate evidence before
acceptance. Neither choice approves a new view or freezes r1.

Use P015-012 and P013-ADC-015 at `68e1a7e0`, P112-001 r3 and
P113-001 r4 as controls. For the changed scope require the
P112-001 r4 decision and [P076-048 r2 selection](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-view).
Pin the exact SC inputs with both candidates before decision.
DOK-03 and DOK-04 are candidate interfaces. Recheck changes to
their assumptions before B1. Reopen any change to
a frozen view, lifetime or required outcome at its owner.

The scope ends at design and expected traces. Exclude wire bytes,
quotas, executor choice, deployment and performance claims.
P112-003 owns the subsequent format gate. P015-014 and P081-022
then supply issuer and reader vectors independently before their
P112-005 and P112-006 consumers. Preserve separate integration
and qualification, including P112-008. No work on standing
personas or private counting is required for Alpha.
