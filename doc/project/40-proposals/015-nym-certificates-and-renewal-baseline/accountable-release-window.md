# P015-014 – Time to use a Whisper certificate

**DOK-04 · Revision 1 candidate · 2027-01-01.** Timing only.
Open for review. The [issuer task](../015-nym-certificates-and-renewal-baseline.md#applicant-authorship-and-exchange-tracker)
still needs executable vectors and independent acceptance.

Based on:
- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md`
- `doc/project/40-proposals/112-nymosium/alpha-baseline.md`
- `doc/project/40-proposals/081-horizontal-protocol-primitives.md`

## Executive summary

Before issuing a ticket, work backwards from the scheduled rounds that
can cover the resulting certificate. Keep time for the participant to
review the exact result. At each effect recheck the actual evidence.
An empty interval is a valid planning result. It cannot demonstrate
usable service. Separately show when a disconnected reader will stop
giving weight to a source, even if the withdrawal never arrives.

## Context and problem

[P015-012 r1](publication-context-continuity.md#time) starts the ticket
and certificate clocks at different events. A single deadline can admit
late consumption or prevent timely publication. In the
[Alpha fixture](../112-nymosium/alpha-baseline.md#clocks), one complete
status period is as long as the maximum certificate lease. The phase
of preparation matters even with no failures.

**Evidence status.** Node `68d62afe4`, `nym-core/lean/ReleaseWindow.lean`,
`release-window.tsv` and `withdrawal-budget.tsv` give symbolic examples.
The costs below are hypothetical. Neither the examples nor bootstrap
measurements on the earlier path establish a live route or human budget.

## Proposed decision

### Select a window {#planning}

Give `plan_release_window` one authorized epoch and use, the common
schedule, stage bounds under the admitted load, loss cases, clock
uncertainties, activation constraints and all applicable deadlines.
For each loss case return the feasible ticket intervals with their
covering cuts, limiting checks and remaining slack. Distinguish an
impossible path from one lacking evidence. Neither authorizes issuance.
Refuse a proved empty interval before spending a ticket. Apply the
owning profile's refusal where the context is unavailable. Defer
missing evidence only while a fresh check can still fit. A known
prohibition refuses the act immediately.
For a service promise spanning several cases intersect their feasible
start sets. Different cases may use different covering cuts.

1. Check the current grant and permitted act. Show the draft, audience
   and consequences before the ticket. Include the time to qualify,
   reserve and reach the ticket office when converting a ticket window
   into a time to start. Recheck on arrival. A future window gives no
   permission to queue an expired request.
2. From ticket issue `t` budget redemption, custody readiness, creation
   of the exact signed certificate at `s`, durable deposit receipts and
   the single ordered consumption and issuance commit `u`. Require
   `epoch_start ≤ t ≤ s ≤ u < min(t + Lt, consumption_end, epoch_end)`.
   The certificate clock runs from `s`. Both leases `Lt` and `Lc` are
   positive and at most 300 seconds in the fixture. A later event cannot restart either.
3. Use a scheduled cut `b` only with authenticated inclusion of this
   commit and slot in its issuance prefix. Require `u ≤ b` and proved
   order even at equality. Verify the signed status and current
   clearance before protected return. Keep the allocation check private
   and the common public floor unchanged. A reader still needs current
   coverage of the admitted contribution. DOK-05 owns its representation.
4. Require `return_start ≤ b ≤ verified ≤ returned ≤ preview` and
   `returned < return_end`. Charge actual retrieval as well as dispatch.
   For direct use set `ready = max(activation, verified, returned, preview)`
   and `tail = review + sign + delivery + margin`. Require
   `ready + tail < min(s + Lc, epoch_end, use_end)`. Delivery runs to
   the required receiving effect. Include all shorter limits from
   [the effect contract](publication-context-continuity.md#window).
   Check any moving deadline from the actual signature separately.
   For [witnessed intake](contextual-whisper-authorship.md#two-clock-sqlite-deferred-admission)
   apply the publication-time tests to reach T0
   and separately reserve the required decision and commit interval
   through T1. Keep the T0 proof tied to intake. Recheck current
   authority and status through T1. Enforce the five-second budget
   from decision to commit and the exclusive epoch end.
5. Budget the latest possible completion against the earliest expiry.
   For uncertain preparation test the earliest `s` for expiry and the
   latest possible `u` for coverage. Charge each error once. Budget
   authenticated grant and status refresh separately, including a new
   administrative cut before an effect that crosses its boundary.
   A refresh requires revalidation. A stop, missing order or changed
   use cannot inherit the earlier clearance.

Carry the same bounds through renewal. For replacement apply the
[two-stage drain rule](publication-context-continuity.md#window)
before withdrawing the old source. From the latest possible drain
time budget fresh qualification and the wait for an eligible ticket
interval. Require the reserved path to finish strictly before the
replacement deadline. First and last useful cuts are extrema of the
feasible set, never commitments to continuous availability.

Reserve the whole review after the exact preview. A changed certificate
requires a fresh decision. A quick decision can finish early. A slow
one triggers neither a signature nor an extension. Preserve the draft.
Apply the current checks at consumption, return, signing and reception,
including on resume. On a lost reply reconcile the original result.
Neither expiry nor an unusable commit creates a second initial issue.

### Work backwards from a cut {#phase}

For fixed durations let `l = s − t`, `d = u − s`, `r = ready − b`.
With activation included in `r` and all other guards open,
the ticket and certificate tests reduce to

```text
epoch_start ≤ t
l + d < Lt
b + r + tail − Lc − l < t ≤ b − d − l
```

Exclude the right endpoint without proof of order. Filter each
interval by the other guards above. For variable costs evaluate the
admitted joint bounds, never assume that slower signing will save the
lease. Union the surviving intervals over cuts in that epoch.

**Example.** Take `l = d = 30`, `r = 35`, `tail = 135` and both
leases 300. For cut 300 this gives integer ticket times 141 through
240 with proved order. At 140 the certificate expires exactly at
470. At 240 issuance must precede the cut in the same second.
If preparation can instead take 20 to 30 seconds with the other
bounds unchanged, the robust start range shrinks to 151 through 240.
The earlier signature moves expiry ten seconds earlier.

**Fetch boundary for TW02.** In this sequential example let `f` be the
entire wait, transfer and verification from the cut to installation,
followed by 15 seconds for return, 15 for preview and 135 for the tail.
Use integer seconds. For preparation in [20, 30], require
`t + 60 ≤ 300` with proved order and `300 + f + 165 < t + 20 + 300`.
Only t = 240 survives at f = 94. At 95 even that start reaches expiry
at 560. Without an order proof use t < 240 and the maximum is 93
at t = 239. For fixed preparation of 30 seconds the corresponding
maxima are 104 and 103. Probe each maximum and one second more.
These are upper bounds with all other guards open. The original
trace with verification at 305 budgets just five seconds. Neither
example measures actual public retrieval.

Once signed, an attempt cannot survive the loss of its first possible
covering cut on a 300-second grid. Even signing at that cut leaves
no time at the next one. Report the resulting gap. Do not promise
one-loss service for that attempt. Never insert an issue-triggered
round, backdate a result or consume the participant's review reserve.

### Withdrawal or local suspension {#stop}

For each office and consumer use the [P112 restriction order](../112-nymosium.md#admission)
and [EC08](publication-context-continuity.md#boundary-vectors).
Start at the authoritative restriction commit. Let `h` be the latest
proved complete instruction horizon applied to that scope, expressed
as a conservative lower bound. Let `now_hi` include remaining clock
uncertainty. Absent a known exclusion, the local time guard is

`now_hi < min(lease_end, h + 900)`.

Use the earliest applicable expiry. Require every other guard as well.
Apply known exclusions immediately. Missing trusted time, coverage or
rollback protection suspends the dependent effect. Re-signing the same
prefix cannot move `h`. Resume only with fresh evidence and current
authority. A submission stop and withdrawal of existing weight have
different effects. Expiry of a publication certificate alone cannot
erase previously admitted weight or end the right to withdraw it.

For two independent 300-second waits and `m` missed rounds in total,
bound time to application by `(2 + m) × 300 + p`, where `p` includes
all other propagation, processing and clock allowances. Use
`(1 + m) × 300 + p` only with proof that instruction inclusion and
its effect on status fit one ordered round, including under the
specified losses. Equal periods alone give no such proof.

Report delivery, application, last possible use and correction
separately. If application can exceed 900 seconds, demonstrate the
earlier local stop at every affected consumer, including offline.
An unbounded or unknown delay cannot support a delivery guarantee.
Never resume from a final closure or extend private joins to repair
late coverage. DOK-05 owns unresolved closure and recovery.

For a delivery claim, subtract the worst remaining status wait,
processing, propagation and clock error from 900 to obtain the
maximum time from commit to instruction arrival. With one full
300-second status wait and one further second charged after arrival,
the instruction must arrive by 599. Include missed downstream rounds
in the subtraction. Earlier lease cutoffs still govern local use.

### Measurement inputs {#inputs}

| Supplier | Before admitting a schedule |
| --- | --- |
| P015 and P112 | Bound qualification, custody, signing, deposit, durable ordering, recovery, batch capacity and cut inclusion at idle and declared peak load. Include the empty round and two fronts racing one redemption. |
| DOK-02 and DOK-03 | Price the selected format, verification, discovery, queue, route change, retry, protected return, renewal and public cohort retrieval separately. Include the current grant head and the return interval below. Test both directions and disconnected resume. |
| P098, P013 and P035 | Establish an honest review reserve with participants. Bound the exact preview, signature, handoff and receiving effect. Specify direct or witnessed intake. Separate actual decision times from scripted delays. |
| P081-022 and consumers | Bound instruction and status waits, propagation, processing, clock errors and local cutoff enforcement. Supply the applied horizon independently of the snapshot timestamp. |

For the redemption reply, DOK-02 binds the authorized purpose, key
and validity to the exchange. DOK-03 supplies each leg's activation
and exclusive end under its owner, including the actual pickup path.
Start each clock at the event its authority specifies, even if the
reply capability was issued before the ticket. Take the latest
activation as `return_start` and the earliest expiry as `return_end`.
Before the first protected handoff require live authority covering
the planned cut through completed pickup. Recheck on use. A target
expiring at the cut cannot work. Do not borrow the X1 notice clock
or reset a lease on dispatch or recovery.

Include the wait to the next authorized cohort fetch, transfer,
verification and installation in the bound from cut to readiness.
Compare aligned and independent fetch times on the same public
schedule. A separate 300-second worst-case wait already exhausts
the fixture lease. Require a demonstrated bound on relative phase
for an availability claim. Keep retrieval independent of requests,
including on idle rounds. No private fallback or per-source poll.

Use isolated synthetic histories for correlated traces. Keep live
measurements within the existing views and deadlines. Do not create
a cross-office timeline keyed by a person, exact request or source.
Replay [N17](../112-nymosium/alpha-baseline.md#reservation-views) with the full
observations of the existing roles. Any additional join, view or
retention needs prior P112 review.

## Acceptance {#acceptance}

Use fresh [EC fixtures](publication-context-continuity.md#acceptance)
in seconds, zero clock error and valid independent guards unless
varied. The ordinary path has `t/s/u/b = 210/240/270/300`,
activation 300, verification 305, return 320 and preview 335.
The current grant cut is available at each effect. Review, sign,
delivery and remaining margin cost 90, 5, 30 and 10 respectively.
For timing probes hold grant and status current by admitted refresh
where necessary. Isolate a failing check before combining faults.

| ID | Input and expected result | Repeat |
| --- | --- | --- |
| TW01 | Ordinary finish 470, slack 70. Review 135 gives 515 after ticket end 510 but before certificate end 540. Review 160 fails at equality. Separately issue the ticket at 0, consume at 300 just before the cut and refuse consumption despite certificate end 540. | WB03/10, N02 |
| TW02 | For cut 300 run the fixed, variable and fetch [phase examples](#phase) at each endpoint and one second either side. At 240 accept only with proved inclusion. Refuse a previous allocation as evidence. Unknown order or commit 301 cannot use cut 300. Verify that missing the administrative cut blocks use even with status present and conversely. | WB03/06/10, EC03 |
| TW03 | Miss one and two status cuts. Projected finishes 770 and 1070 give slack −230 and −530. No usable return. Widen uncertainty by 70 on the ordinary path and defer at equality. With return active before the ticket, test ends 300, 320 and 321 for pickup at 320. Only 321 fits. Lose the reply after commit and recover at most the same live result, with one charge across restart. | WB03/06/10, N09 |
| TW04 | Shift the ordinary path by 85800. Cut 86100 permits finish 86270. Shift instead by 86100 and no live cut remains in that epoch. In the new epoch shift by 86400 with fresh grant and source. Cut 86700 permits finish 86870. No restart, carryover or early issue. Check the ticket lower bound independently at 86399 and 86400 for the new epoch. Only 86400 passes that bound. Apply the witnessed intake probe below. | WB05/10, EC08 |
| TW05 | With complete horizon 0, other leases open and no updates, allow the outer guard at 899, suspend at 900 and 901. With error 5 allow 894 and suspend at 895. With lease end 600 and error 5 use 594 and 595 instead. Restore stale evidence and stay suspended. Reapply EC08 I2 and I3 at 600 and leave the control topic unchanged. | WB06, WC04/05, N11 |
| TW06 | For zero, one and two losses and p = 1 expect serial bounds 601, 901, 1201 and proven common-round bounds 301, 601, 901. In every case over 900 require local suspension by the deadline. At status ages 299, 300, 301 and independent expiry 400 the ADC age predicate gives true, true, false. Only 299 has a live emission guard. With expiry 299 even that guard fails. | WB06/10, WC04, EC08 |
| TW07 | Repeat the ordinary path on a permitted renewal with current clearance and the same source. Withdraw clearance before return and withhold the result. Separately set activation to 405 on the ordinary path. Finish 540 fails at equality. For replacement assume old collection end 400, skew 5 and proved drain by 405. Allow 105 seconds through fresh ticket issue. Shift the ordinary path by 300. Finish 770 fits a replacement deadline of 800 with both reservations valid. With deadline 770 block before withdrawal. Standalone withdrawal remains available. | WB05/06/10, N06/09 |
| TW08 | Compare two rare topics across successive epochs with one and two reservations, including one unused. Repeat under loss, urgent withdrawal and restore. Require common scheduled traffic including empty rounds, no issue-triggered publication, separate authorized views and deletion at the original deadlines. Record remaining inferences for N17. | WB08/10, WC04, N17 |

**TW04 · Witnessed intake.** Under the admitted P035-019-DEFER
policy use the 85800 shift. Fix authenticated T0 at 86260 and
decision at 86397. The certificate expires at 86340. With the T0
proof valid at intake and other checks isolated, try T1 at 86399, 86400
and 86401 separately. Each fits the five-second commit budget.
Only the first may commit under the old epoch. A valid next grant
cannot carry either later attempt across that boundary.

For TW03 separate failure to publish a round from failure to fetch
one. With adequate later evidence require the same current state as
uninterrupted intake. Reject rollback, fork or a lost withdrawal on
either axis. A gap without proof of complete coverage suspends use.
For TW05 repeat with a disconnect just before, at and after the
local deadline. Compare the last permitted effect with that deadline.
For TW07 invalidate the plan just before the withdrawal commit and
require an unchanged predecessor. After withdrawal, a failed second
stage cannot restore its weight.

At runtime replay both edges under admitted load and contention.
Report a capacity or quota refusal separately from a missed window.
WB10 still needs a real participant path through first use, including
after a valid replacement, and the independent DOK-06 fairness checks.
Do not count a safe refusal as evidence for a positive path.

## Trade-offs and failure modes

Admission windows sacrifice availability at some phases. Treating a
prior empty snapshot as coverage could shorten the wait but fails
the frozen exact-issue test. Keep it as a negative control. A joint
round reduces the serial delay only if its order can be demonstrated.
Unknown costs leave availability unresolved. A profile that needs a
longer lease or another round requires a new owner decision.

## Open questions

Which measured route, format, load and participant review bounds leave
a positive interval for each required path? Which consumers can prove
ordered overlap? What service remains after loss, renewal and reset?
No production values or service guarantees are proposed here.

## Proposed decision record {#decision}

**2027-01-01 · Candidate for joint P015/P112 review.** Scope the
decision to [planning](#planning), [phase selection](#phase),
[local suspension](#stop), [measurement inputs](#inputs) and
[TW01–TW08](#acceptance). Pin the reviewed candidate commit and
dependencies at decision time. Apply P015-012 r1 at `68e1a7e0`,
P112-001 r3 and [P113-001 r4](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#revision-4)
unchanged. A change to a frozen clock, view or required outcome
goes back to its owner for a new revision.
No approval, design freeze or execution result follows from this draft.

## Next actions

Review the bounds with DOK-02/03 before settling the schedule.
Keep DOK-05 status evidence, DOK-06 capacity and DOK-07 replacement
ordering separate. Use the timing tests in B1a before shared formats.
Deliver issuer vectors after P112-003 and P015-013 format freeze,
before P112-005. Require real end-to-end use under WB10 and reader
cutoff evidence under WC04. Full N09 and N17 remain with P112-008.
