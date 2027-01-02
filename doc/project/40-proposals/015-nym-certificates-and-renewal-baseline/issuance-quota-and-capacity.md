# P015-020 – Whisper issuance quotas and capacity

**DOK-06 · Revision 1 candidate · 2027-01-01.** For review by P112,
P015 and P076. No live limits or additional views are authorized.

Based on:
- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/112-nymosium/alpha-baseline.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md`
- `doc/project/40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md`

## Executive summary

One subject can exhaust its allowance by renewing a single
source. Another eligible subject must still be able to obtain
a certificate in that context under the admitted load. Check
both the promises made before the epoch and their enforcement
across the two issuer fronts. Use [IQ01–IQ08](#acceptance)
before selecting a map width. The numbers below are test inputs.

## Context and problem statement

[P112 issuance](../112-nymosium.md#issuance) checks the whole
subject before reservation. [P015-012](publication-context-continuity.md#time)
requires quota and capacity before withdrawing a predecessor.
A certificate may already have been signed when deposit fails.
Counting only successful replies could exhaust the shared map
without spending a single unit of the caller's allowance.

Conversely, an allowance alone promises no room. If eight eligible
subjects may each use 288 positions in one context with room for
2048, the last request can fail despite a much larger shared map.
Continuous renewal here is a stress case. The existing
[P015 limit](contextual-whisper-authorship.md#erasure-and-keystore)
is a signed contract. The field `epoch/certificate-limit` in
`whisper-source-profile` v1–v6 fixes 2048 certificates per
context and epoch, including renewals and replacements.

## Proposed decision

### Units and owners {#units}

Use one admitted epoch calendar for every use sharing a quota.
Bind the budget to the original federation, accountability
subject and epoch. Use the existing continuity check at eligibility.
Keys, devices, repeat enrollment, changes of issuer or front,
policy revision, process, grant and recovery do not refill it.
Refuse parallel calendars or migration that can spend the same
entitlement twice. Preserve outstanding limits across cutover.
A fresh epoch needs independent authority and its own inventory.

For the [r4 first credit rule](../112-nymosium/alpha-baseline.md#r4-credit)
use the uninterrupted subject binding at the budget opening.
First enrollment, return after a gap or re-enrollment after
loss of the total can qualify only from the next opening.
An uninterrupted change keeps the current q total and work
count, even before first use.
An authorized zero and loss of state are different inputs.
No new index, provider assertion of novelty or complaint lookup.

| Bound | Unit and owner | Scope |
| --- | --- | --- |
| q | One possible certificate signature, eligibility | All accountable Whisper contexts for the subject in that federation and epoch |
| C_ctx | One position promised or occupied against the signed certificate limit, issuer | All applicants in one [grouping context C](publication-context-continuity.md#identity) and epoch across both fronts |
| W | One position promised or occupied, issuer | Common status pool for the epoch, shared by all admitted contexts using it |

Use positive integer limits. Charge each attempt against a single q
for the subject across all cases, contexts, pools and authorities that
serve it. Do not keep a second allowance or tally for a subject
within C. Refuse an incompatible parent policy before intake.
The candidate covers on-demand Alpha issuance. An additional
consumer sharing these resources must use the same accounting or
fit inside an explicit disjoint budget.

Keep the signed `epoch/certificate-limit` at 2048 in the new
family too. Require C_ctx to equal this aggregate issuer
limit. Refuse mismatches before intake, including on restore.
A smaller service budget can restrict admission independently.
A wider map cannot raise the ceiling. Changing it needs a
versioned P015 decision with DOK-02 and P112-003, including
capacity to revoke every issue. Preserve earlier readers.

Charge the first certificate, every renewal and each successor.
A renewal keeps its source. A successor continues the existing binding
without reopening its initial right. An exact retry is the same
attempt. Use of a certificate, an accepted report and a source are
three different things. Repeated acts under one certificate still
need their own admission and rate controls. The quota alone neither
proves source independence nor prevents a report from invalidating
a pending confirmation under [ADC-015](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting).

### Admit the service before taking requests {#capacity}

P112 owns the quota profile. Use the existing
[P076-048 r1 reference](../076-federation-identity-and-network-selector/nymosium-policy-references.md#references)
`nym/issuance-policy-ref`. Verify authority, revision, digest,
calendar, status domain and issuer coverage together. Keep policy
contents in the referenced pack. Add no fifth root reference.
P112-003 owns the subsequent format decision.

For each pool take U to be a proved upper bound expressed as a set
of eligible places, including churn and late entrants. Count
late requests from subjects already entitled at opening. Budget
new enrollments for their earliest possible epoch. A place spent
by a departing subject cannot fund its replacement in the same epoch.
Use U_C for everyone who can direct demand to C. Never use observed
concurrency, current members only or the number of active sources.
Size public classes ahead of demand. Do not publish a roster.

For heterogeneous budgets, require both inequalities simultaneously.

```text
sum(q[u] for u in U)   + R    <= W
sum(q[u] for u in U_C) + R_C  <= C_ctx[C]
```

Each subject may spend its entire q in any one admitted C.
Cover that possibility in each C without multiplying the
subject's spending rights or preallocating identifiable slots.
For equal q this limits the number of eligible places for C to
`floor((2048 - R_C) / q)`. If everyone may use C, the bound
applies to the whole federation for the epoch, even with spare W.

R and R_C are separately enforced ceilings for other authorized
occupancy of the corresponding resource, zero by default. They
cannot fund extra retries or successors for a subject. Include
each possible caller's full demand in every pool it can choose,
unless fixed routing bounds prove the same coverage for every
simultaneous allocation. Do not double-count one pool as several
independent supplies. Recheck the inequalities on every admission
or transfer of rights. Refuse an unsupported profile before intake.
Unproved bounds defer activation.

Size the context service for the tightest applicable constraint,
including record and byte limits, storage, signature capacity,
custody receipts and recovery. Check global constraints shared
by several contexts as well. Include still-live prior epochs in
storage and throughput. Budget each head, both axes, framing,
signatures, recovery, finals and delivery on the selected routes.
Check scheduled cuts and useful windows under the
[DOK-04 timing candidate](accountable-release-window.md#planning).

Specify burst, sustained rate, maximum queued and unfinished
attempts, bytes, retry work, abandonment and service time per
declared load. At eligibility bound attempts across the subject
even after a refund. At the issuer bound work per opaque reservation
and across admission lanes. Keep invalid traffic out of committed
work. Provide bounded fair service to qualified work and separate
capacity for withdrawal, status and recovery. A finite map alone
cannot bound delay. Require an attainable service bound for Q
with P using its full permitted burst, including retries, abandoned
work and deposits. Otherwise narrow the promise before adoption.
Unlimited network loss or an unavailable quorum can still stop use.

### Order and recovery {#order}

In the [r2 transition](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-transition)
check the independently active profile and current P015 grant cut
at each effect, including ticket issue, issuer signature, final
consumption and release. A missing cut cannot authorize a hold.
Loss after reservation follows the settlement rules below.

1. Check the current eligibility, use, source operation, time and
   attempt limits. At eligibility refuse excess demand before
   any hold. Reserve one unit of q atomically with the private
   reservation before granting a ticket.
   Recover the same attempt or refuse a conflicting reuse.
2. On valid redemption, serialize the issuer's C_ctx and W checks
   together across I1 and I2. Reserve both units before signing.
   One eligibility hold can back at most one issuer reservation.
   Require current custody readiness. Bind the exact result to one
   uniformly selected free position under the [DOK-05 candidate](status-and-epoch-closure.md#scope)
   before invoking the signer. Convert a promise to a claim once,
   without increasing occupancy. Preserve promises to other callers.
   Recheck custody readiness immediately before signing.
3. Fence the attempt durably before any possible signature. Require
   the exact deposit receipts, ordered consumption, covering status
   and current release checks in P112. A signature alone authorizes
   no release. After signing, keep all three units unavailable
   through epoch end even on failed deposit, rejected consumption,
   non-use, withdrawal, expiry or lost reply. Never reuse that position.
4. An uncertain signature keeps every affected unit occupied.
   Suppress a second signature for that attempt. Recover its result
   within pickup rights. A timeout, empty reply, missing row,
   expired lease or failure to consume does not prove cancellation.
   A stale restore or isolated writer cannot authorize issue,
   compensation or quota reset. Require the current durable floor.
5. Before erasure permit compensation only on proof of no signature
   and irrevocable exclusion of every signer, ticket and pending
   writer, including a delayed retry or restored copy. Order
   cancellation against exclusion across I1 and I2. For an allocated
   position also prove that neither axis has excluded it and fence
   any pending application to this claim before reuse. A clear
   published head alone cannot establish this. A later allocation
   must be safe from every delayed action on the old claim.
   Once either exclusion applies, keep q, C_ctx and W charged
   through epoch end, even on later proof of no signature. Never
   reassign the position. Count one unit per resource even when
   both axes exclude it.
   Where cancellation qualifies, release both issuer units together
   first, or prove no issuer reservation could exist.
   Only then may eligibility return the single unit of q once.
   A crash between those steps leaves the quota charged until proved
   settlement. Never release quota against uncertain capacity.
   Use only evidence permitted within each office's view and lease.
   If proof reaches only the issuer, it can release its own
   qualifying claim once. Eligibility keeps the charge.
   Never invent a new callback to recover it.

**First issue.** A refund cannot undo [scope opening](contextual-whisper-authorship.md#scope-opening-across-renewal-reset-and-recovery).
After a failed initial attempt require proof of both safe cancellation
under step 5 and absence of an established binding across all fronts.
Only then may a separately authorized request with fresh consent
and a fresh ticket take the still unused initial right. A durable
opening bars another initial issue even if the signer never ran.
An uncertain opening or signature blocks another start. Recover
only the original result within its rights. If neither recovery nor
an authorized continuation is possible the subject may lose this
context for the epoch despite spare credit. Unknown history after
restore defers. Never infer an unused right from an erased record.

For each resource count a unit once across pending, signed and
unresolved states. A quota hold without an issuer reservation
already reduces available quota. It cannot itself occupy a position.
The capacity inequalities cover all future conversions. On expiry
of private evidence, disable further action on that reservation.
Carry only permitted accounting state. Refuse admission to any
service that depends on evidence it must erase too soon.
Unavailability through epoch end is a spending constraint.
When the last binding ends, erase the subject counters and defer
further spending under that subject for the rest of the epoch.
Keep issuer claims independent. A late cancellation cannot credit
a new binding after a gap or a later epoch.

### Replacement {#replacement}

**Alpha choice, 2027-01-01.** Do not offer planned replacement
under one approval. Reject it before either hold and leave S in
place. The holder can separately approve a [standalone withdrawal](source-withdrawal-and-replacement.md#last-stop).
It reserves nothing for a successor. Only after confirmed
exclusion and drain can the holder authorize a fresh continuation.
This can fail even after a successful withdrawal.

Reuse [steps 1–5](#order). Reserve q atomically with the new
ticket. Reserve C_ctx and W together at redemption and claim
a free position before signing. The [capacity bound](#capacity)
covers credit in transit. No separate pre-ticket exchange.
Use the stopped generation and its one successor opportunity
inside the existing binding to serialize attempts. A different
request number cannot create a second opportunity.

Require a common exclusive end `replace_until` within the epoch,
both L cutoffs and **300 seconds from the first hold**. Prove
the bound including clock error. Never restart it at redemption,
retry, failover or restore. Budget completion strictly before
that end. Check ticket and certificate clocks independently.
At consumption and activation verify the same charges and the
current fence, including any conversion to an occupied slot.

Before granting a ticket check authority for both holds.
Only on the [reviewed L basis for both holds](../112-nymosium/alpha-baseline.md#r4-accounting) may either office
keep the minimum evidence for its own reservation through that
end. Prove scope, same attempt, amount, current state, common
end and single consumption within existing views. No shared
readable attempt identifier or retained request transcript.
Erase hold detail on settlement or earlier cutoff. Preserve
charges, exclusion and the one-issue fence under their own
rules. Expiry is no refund. If either proof or its retention
basis is missing, refuse the dependent path before any stop
or, for a separate continuation, before a fresh issue. Do
not undo a standalone withdrawal or make it depend on holds.

**Conditional comparison only.** Keep the frozen EC07 test
of planned replacement with synthetic holds. Even a short
wait does not enable this command in Alpha. For the comparison
hold one unit of q before withdrawing S.
Then reserve one unit each of C_ctx and W together without
assigning a position.
Only in this comparison do both promises precede the ticket
and substitute for the initial holds in steps 1 and 2. Require
an authenticated scope and a single binding between the two
holds before irreversible action.
Prove the two durable reservations through the same exclusive
`replace_until` within class L. Show the wait and loss risk.
Recheck them, custody readiness, the source head and the strict
[replacement window](publication-context-continuity.md#time)
before withdrawal and before activation. A racing renewal can
move the drain horizon. Replan and repeat review on a changed basis.

After proved drain, fresh qualification and the successor ticket
use those same units. Do not carry the old ticket. Recheck actual
activation and lease separation. Failure after withdrawal cannot
revive S. Settle the attempt by [the same rules](#order). A request
to withdraw alone, including after key loss, needs no successor
quota, capacity or ticket. DOK-07 owns proof of that authority
and the exact source transition.

**Continuation.** After a standalone stop or a failed second
stage require the same full accounting.
Prove the old stop, complete exclusion, drain and no possible
successor signature. Fence prior attempts. Under the original
binding allow at most one signed successor in the epoch across
both paths. Require fresh consent, both new holds, the remaining
usable window and a new ticket. Never repeat the stop, reopen
the scope or spend a prior hold. Resolve any refund separately.
A possible prior signature for the successor permits recovery
only. For an uncertain renewal of S, include the claim in the
[exclusion and drain checks](source-withdrawal-and-replacement.md#transition)
for S. After exclusion its charge stands.

### Views and deadlines {#views}

Apply the [r3 clocks](../112-nymosium/alpha-baseline.md#clocks)
at each boundary, including crash copies and diagnostics.
For the proposed successor use the [r4 accounting limits](../112-nymosium/alpha-baseline.md#r4-accounting).
The r1 pack grammar above stays common. Require [r2 selection](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-view)
for these additional uses. Until approval run synthetic controls only.

- Eligibility uses its existing scoped subject and use checks.
  The issuer receives no subject, allowance, remaining count,
  participant identity or reusable quota key. Eligibility never
  gets a public slot or certificate digest. Exchange only already
  authorized opaque reservation evidence. No per-applicant ranges.
- Erase redemption material, exact request times and unused details
  at their lease cutoffs. Keep only authorized joins for withdrawal,
  influence or the one-issue fence under L. No renewal by restore.
  A quota tally cannot extend enrollment, a ticket or a private join.
- Beyond settlement bound the subject total at eligibility
  and occupancy at the issuer by the budget epoch. Limit work
  totals separately to the current interval. Do not retain counts
  for prior intervals. Forbid a subject-by-context tally, including one
  reconstructed from unused tickets. Even one count can reveal
  a sole request. Review the subject total, issuer occupancy,
  rate state without exact request times, any settlement signal
  and observable refusals with P112 before adoption. Erase at
  the earlier applicable deadline.
  If safe further spending then cannot be established, defer it.
- Do not expose the limiting resource, remaining balance, another
  caller's activity or proof of exhaustion to other roles. Show
  the applicant the cost and uncertainty before consent. Test
  observable failures and timing under [N17](../112-nymosium/alpha-baseline.md#reservation-views).
  A new observation, join or longer retention needs a successor
  at the owning baseline before use.

## Acceptance {#acceptance}

Use fresh independent fixtures unless a row specifies a prefix.
P and Q here denote two subjects. X and Y are two distinct C.
Each permits both subjects. Use q = 3, C_ctx = 6 for each C,
W = 6, zero reserves, one epoch, one pool, I1 and
I2, continuous bindings from before opening, current grants,
valid predecessor rights, healthy custody,
fresh coverage and ample time. Use different valid attempts unless
marked retry. These are model inputs, conditional on the view review.
Track refusals separately inside the test oracle only. Small
C_ctx values here and in the allocator controls are symbolic,
with matching model limits unless testing a mismatch. Never
encode them in a profile that requires 2048.

**IQ01 · Detect undersizing.** Reduce X to four positions in the model.
A sizing rule that assumes two units per subject in X would
admit both P and Q. After three issues for P, only one place
remains for Q. Require refusal at sizing. Detect an extra
per-subject cap of two by the third valid X request in the
six-position fixture.

**IQ02 · Isolate the head check.** Start with one signed
certificate. Reject a known stale predecessor before new holds.
If discovered after reservation, fence the loser before signing
and prove cancellation for full compensation. In both runs expect
net charges of two per resource including the first certificate.
Both contenders have credit and room. Remove only the predecessor
check and detect two children and three charges. Separately crash
after the winner signs while both have reservations. Without
settlement proof keep the loser's holds, three per resource
including the winner. Reconcile before further signing when its
signature is uncertain.

### IQ02 · First credit and continuity {#credit-tests}

Use independent histories with budget epochs `[0, 86400)` and
`[86400, 172800)`, exact clocks and current authority at both
openings. Isolate the quota guard at boundaries. Check actual
service separately under TW04. Keep source opening and the
2048 limit independent of the test counters.

For the gap test add two contexts with the same capacity as X.
Issue three tickets in distinct contexts other than Y at 20000,
21000 and 22000. Leave them unused. Let the leases expire
without proof of compensation. Choose a history with no scope
opening and no remaining L join by 30000. Never rely on erasure
to authorize a second start. Keep Y unopened. Separately run
the three signed issues in X from IQ01 with timely renewals
before 30000. Preserve required withdrawal joins and issuer
occupancy in that run. Neither history permits another charge
in Y this epoch.

| History | Result at eligibility |
| --- | --- |
| At 40000 compare first enrollment, re-entry after three charges and loss of the last binding at 30000, and re-enrollment after irrecoverable loss of the total at 30000 with subject continuity still proved. | On loss of the last binding erase both subject counters. In all three histories defer at 40000 and 86399 with the same response, no hold and no issuer call. Keep the new binding live. At 86400 open one allowance of three. Run N02 with a fresh ticket and grant in the new epoch. |
| A binding is admitted at the opening tick. Order admission before opening, then after, then hide the order. | Only proved prior admission qualifies at that opening. With later admission wait one epoch. With unknown order defer pending proof. Race two devices for the same subject. At most one opening total. |
| At 30110 replace the last key with verified continuity in one write before retiring the old binding. Repeat with retirement first, then with uncertain order. | In the continuous run preserve zero before first use, then separately preserve two charges across X and Y. Race two valid renewals through I1 and I2 with two units already spent. Exactly one takes the third unit. After a gap no spend this epoch. Unknown order defers. |
| Shift the IQ07 work control by 30000. At 30020 and 30100 charge two attempts, each fully refunded before the next step. Change the binding at 30110. | With continuity, refuse at 30299 and admit at 30300 with proved reset and spare q. With retirement first, neither tick permits a ticket. |
| Restore the opening zero after two charges, or a copy from before the gap. Replay a refund against a later binding. | Defer until current. Recovery yields one unit with continuity or no spend after a gap. Never apply the stale refund. Missing or contested continuity still blocks a new binding at the next opening. |

### Settlement, work and continuation controls

**IQ03 · Race cancellation with exclusion.** Replay
[SW05](source-withdrawal-and-replacement.md#acceptance) with
W = 8 and R = 2 occupied outside X at 0 and 1. Keep C_ctx = 6,
R_C = 0 and q = 3. P obtained and renewed S in X at 3 and 5.
I1 holds 7 for a further renewal. Q has used nothing. I2 requests a stop of S.

- Prove no signature, fence and cancel 7 before mapping. Complete
  compensation at both offices twice. Expect P = X = 2 and
  W occupancy 4 including the reserve. Select a model draw where
  Q's first issue of T takes 7. The stop excludes only 3 and 5.
  Delayed work for S cannot affect T or refund again.
- Map 3, 5 and 7 before proof arrives. Then prove no signature
  at 7. Expect P = X = 3 and W occupancy 5. Refuse P in Y.
  Q can issue and renew twice in X at 2, 4 and 6, never 7.
  Repeat with only the submission bit set at 7, then separately
  with only the influence bit. Either prevents compensation.
  Withhold complete stop confirmation until both are covered.

Lose the reply and restore a pre-race copy in both orders. Defer
until the current order is proved, then recover the same balances.
In the second order seed a refund. Detect four outstanding rights
against three free positions before Q applies. Separately seed
reuse of 7 by T and detect T's exclusion.

**IQ03 · Retry after settlement.** Run each branch through I2
after a key change following I1's attempt in X. With proved
non-opening, compensation and fresh authority, accept one first
issue. With compensation but an established binding, refuse
another initial issue even at zero charges. With a possible
signature, one charge and no recoverable result or predecessor,
block a new start through epoch end unless the uncertainty is
resolved. A restored empty copy grants nothing in any branch.

**IQ03 · One-sided compensation (proposed r4).** P obtained
and renewed S in X. Cancel a further renewal safely under step 5.
I1 releases its claim. Deliver the permitted settlement proof to
eligibility or lose it in transit until the lease ends. Keep the
issuer work and responses identical. Erase the attempt details
by the lease cutoff. On an old copy recover the current order
independently at I2 and at eligibility. Require X = W = 2 and
unavailable q of two or three, respectively. With a fresh work
interval, fresh authority and unused opening in Y, admit P once
only in the first run. Never infer a refund from spare space.
Erase all totals on time.

**IQ07 · Work after refunds (proposed r4).** In this control
and its [IQ02 replay](#credit-tests) set the work limit to two
attempts per fixed 300-second interval.
At 20 and 100 start in X. Before each subsequent request prove
cancellation, non-opening and full compensation.
At 299, even through another front or restored device, refuse a
third start in Y before a hold. At 300 with a proved reset admit
it. With a clock spanning both intervals defer. Seed an old
interval restored as empty at 299 and a work log retaining
exact attempt times at 301. Detect both. In IQ06 include full
adjacent bursts and prove independent withdrawal capacity.
In the other fixtures provide enough work allowance for every
specified request, including the four P requests in the burst.

**IQ04 · Separate the two time budgets.** Use the [EC07 path](publication-context-continuity.md#author-vector)
with drain by 600, finish at 1070 and exclusive end 1071. Use
synthetic holds authorized for this interval only in the conditional
control. Repeat with a shorter retention bound and refuse to
start. Even the interval from 600 to 1071 needs 471 seconds.
In Alpha refuse that plan before stopping S. Run the following
queue comparison on the conditional input only. At stage two
order five requests in all 120 permutations.
I1 and I2 each receive an exact retry of the same P attempt and
one distinct excess P attempt. The fifth is Q's request. Include
all four P service costs in the positive path's existing budget.

As a separate diagnostic, add a shared serial queue. Each P
request ahead of Q adds `a` seconds beyond that budget. If `n`
precede Q and the additional delay after the cut is `b`, require
both `870 + n × a < 900` and `1070 + b < 1071`. Here consumption
must precede the cut because order at equality is unproved.
With b = 0, a = 7 admits all 120 orders. At a = 8 the 24 orders
with Q last miss the cut. At b = 1 all orders miss the end.
Reject a service guarantee that fails for any admitted order
before authorizing the stop. Measure queueing, retries, signing,
post-cut delay and abandonment separately. Seed repeated unsigned
cancellations with full refunds and detect unbounded work if the
attempt guard is removed. No measured service bound follows.

**IQ04 · Alpha holds.** In [SW03](source-withdrawal-and-replacement.md#acceptance)
withdraw S independently and prove drain by 405. After fresh
approval take q with the ticket at 510 and C_ctx and W at 530
before signing at 540. With end 800 require 290 and 270 seconds.
Expect finish 770. Lose either retention authority or reduce one
L cutoff to 799. No successor issue and no revival.

Isolate the 300-second limit with ticket and q at 499, 500 and
501, leaving redemption at 530 and end 800. For 301 seconds
refuse before granting the ticket. For 300 and 299 accept with
both proofs. Repeat after restoring a front that dates the first
hold from the second. Detect the false admission at 499. Also
try 500 with one additional second of uncertainty and refuse.
Under IQ07 check erasure even if the outcome is lost.

With the 510 path repeat the burst on Q's continuation
at cut 600. Use the same 120 orders, consumption 570 and finish
770. At a = 8 the same 24 miss the cut. For a = 7 and b = 29
all finish at 799. At b = 30 none fits. A failed continuation
cannot undo the earlier stop.

**IQ04 · Continue once.** Separately start with Q's only issue
in X. After a standalone withdrawal race two authorized requests
to continue through I1 and I2. Repeat after terminal failure of
stage two with a proved unsigned, fully compensated attempt.
With complete exclusion, proved drain and enough time, require
one winning reservation for that successor. Settle the loser.
Deny a duplicate hold even under a different request number.
Restore without a current floor and deny both issue and refund.
After signing and reply loss, retry the winner on the other front.
Expect two units each on Q, X and W, including the original. Refuse a
second successor despite spare credit. With uncertain prior
signing of the successor keep the charges and permit no new
successor signature.

### Required replays

| ID | History and required result | Replay |
| --- | --- | --- |
| IQ01 | P issues in X and renews there twice. All three succeed. Refuse P in Y despite empty Y and three free pool positions. Q issues in X and renews twice. Require P = Q = 3, X = W = 6 occupied and Y empty. Separately let P issue and renew in X, then issue in Y. A renewal in Y fails before any issuer hold. | WB10, N06 |
| IQ02 | From one P issue in X race two renewals against the same head, then retry the winner through the other front after reply loss. Require one successor certificate for the same source, one extra position and no extra retry charge. Repeat at total two with one in X and one in Y, racing independent renewals. Exactly one can take the third unit. Repeat after continuous re-enrollment, grant handover and restart. Run [opening, gaps and recovery](#credit-tests) separately. | EC03–04, WB02–05/08/10, N02/04/06/10/17 |
| IQ03 | Crash before each reservation, after each durable step and on both sides of signing. With all writers fenced, proved unsigned and no applied exclusion, complete compensation twice. Expect zero remaining charges on q, C_ctx and W. Without proof retain the affected charges. After possible signature expect one on every axis even with missing deposit, rejected consumption or expired pickup. Refuse a delayed signer after cancellation. No second result after restore. Repeat the exclusion race and the r4 one-sided compensation control above. | SC01, SW05, WB04/07/10, N04/09/11 |
| IQ04 | Run the Alpha holds and continuation above. For the conditional comparison P uses two units in X and one in Y. Q issues in X, then reserves a replacement there. X now has four units committed or promised, W has five. Run the burst through both fronts while Q waits. With the admitted burst, Q completes on time, using its second unit of q. Issue for Q in Y and expect X = 4, Y = 2 and W = 6. Omit either reservation or fail the strict time bound before withdrawal and Q keeps S. Fail after withdrawal and that attempt yields no successor or revival. Withdrawal alone needs no free units. | EC07–08, WB05/06/10, WC02, N06/09 |
| IQ05 | With both subjects refuse W = 5, X capacity 5, R = 1 with W = 6 or R_C = 1 with X capacity 6. With R = 1, W = 7 and R_C = 0 accept the sizing. In isolated allocator controls try X at (X, pool) occupancy (6, 6) with W = 7, then (2, 6) with W = 6. In each, refuse the full axis before signing or consumption. Seed two writers claiming one position and detect it. | SC01, WB04/10 |
| IQ06 | Use the [load controls](#load) at each boundary. Detect an extra admitted subject, a duplicated pool, omitted pending work, and a byte budget one below the required head. Require a positive receipt by Q within its declared window at the admitted maximum. Report missing service bounds as unresolved. | TW01–08, SC01–03, WB07/08/10 |
| IQ07 | Compare two consecutive sparse epochs, including a reserved but unused request, ambiguous signing, a denied retry and a silent control. Inspect both offices separately and together with public status. Check backups before, at and after L and epoch end. Detect a subject leaked to I2, a second subject-by-context counter even if unused, a retained singleton context history, a distinguishable occupancy bit and a revived allowance after restore. For r4 add the work-after-refund control above. | EC08, WB02/10/11, N02/16/17 |
| IQ08 | At the last unit change key, device, grant and front separately. None restores credit. At the boundary refuse the old ticket. A fresh epoch with current authority permits a first issue. Replay an old request and a repeated report under the same certificate. Neither creates a new issuance allowance nor a charge. Recheck the ADC basis independently when the admitted inventory changes. | EC06–08, WB05/09/10, WC11, N04/06 |

### Load controls {#load}

- Against a signed limit of 2048 reject C_ctx = 2047 and 2049
  even if other limits fit. With C_ctx = 2048 and zero reserves,
  q of 16, 32 and 64 admits at most 128, 64 and 32
  full allowances respectively in C.
- Set W = 131072, q = 288, R = 0. Isolate pool sizing with
  66 contexts. Assign seven places to each of the first 65
  contexts and one to the last. Each place can use only its
  assigned context. The first 455 allowances need 131040 slots
  and leave 32. Refuse 456 at 131328 on the pool alone.
- Isolate one C with C_ctx = 2048 and q = 288.
  Seven full allowances need 2016, eight need 2304. Refuse
  the eighth guarantee. In a separate allocator fixture accept
  position number 2048 in allocation order and refuse attempt
  2049 with ample pool space and all other guards isolated.
- Two bitmaps require `2 × ceil(W / 8)` bytes for a single
  cohort of width W. At 131072 that is 32768 bytes per head,
  9437184 bytes for 288 heads. Add all other costs separately.
  The 288 repetitions stress sizing. They do not prove a day
  of usable leases.

## Trade-offs

Full q coverage in each C avoids an extra subject-context tally
but can demand more capacity or a smaller admitted population.
A tighter per-context allowance (`q_ctx < q`) would let the
profile promise less room. It would also require a private
record of demand per subject and context. Exclude that variant
from r1. In earlier models substitute `q_ctx = q` in the sizing
formula only. Conservative charging can cost a subject credit
even without a returned certificate.

## Failure modes and mitigations

Bound pre-signature churn independently of refundable capacity.
Exercise replay, continued overload and the last recovery copy.
If a writer cannot prove the current fence, stop its spending.
Do not reset balances on a fresh instance. Recheck control and
restore traffic for correlations even on the refusal path.

## Open questions

Can both offices show [r4 erasure and continuity](../112-nymosium/alpha-baseline.md#r4-tests)?
Check subject totals, occupancy, work without request times and
both continuation holds separately. The one-issue fence alone
does not authorize attempt data. The 300-second ceiling grants
no right to keep it. Longer holds are outside Alpha.
Can the announced population and burst be served before the last
useful cut with the selected custody and route costs? Record any
missing bound or owner decision before choosing live values.

## Next actions

### Decision for review {#decision}

**Proposed r1 · 2027-01-01.** Review [units](#units) through
[views](#views) and IQ01–IQ08 including [load controls](#load).
Include the separate continuation, the 300-second cap and the
refusal of the combined command. Include the 2027-01-02
first-credit rule and the IQ02 histories. Retain the EC07 comparison
without changing its assumptions. Record accounting horizons,
refund evidence and privacy
disposition before any freeze. Keep live numbers, encodings and
execution outside the design decision.

Use P015-012 and ADC-015 at `68e1a7e0`, P112-001 r3, P113-001 r4
and P076-048 r1 as controls. Require separate approval of the
P112-001 r4 and P076-048 r2 candidates for the proposed scope.
Pin the IQ inputs with both candidates before decision.
DOK-02–05, 07 and 08 supply provisional interfaces. Recheck
changed assumptions before B1. Reopen changed obligations or
expected traces at their owner. No owner approval is inferred.

In B1a extend `redeem_transition` with balances, reservations,
occupancy and recovery. Prove the bounds and reachability for Q.
Replay both binding orders, a gap before first spend and a
rollback to zero. Initializing a fresh zero on return must
expose a fourth charge in Y under q = 3. Check WB02, WB04–05
and WB08 before relying on a quota across devices.
Drop one guard at a time and reproduce the counterexample. Hand
the traces to P112-002 and the P112-003 format review before
P112-004 eligibility and P112-005 issuance integrate them.
Have P013 and DOK-09 check the separate act limits under EC06.
Run WB10 under measured load on both fronts before P112-008
acceptance. Design alone grants no runtime qualification.
