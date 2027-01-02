# P015-021 – Withdrawing and replacing a Whisper source

**DOK-07 · Revision 1 candidate · 2027-01-01.** For P015 and P112
review before B1a. No change to a deployed family or live mandate.

Based on:
- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md`
- `doc/project/40-proposals/112-nymosium/alpha-baseline.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`

## Executive summary

A holder can stop an old source within the withdrawal window
even without the time, key or quota for a new one. In Alpha
offer withdrawal alone, then a separately approved continuation
after proved exclusion and drain. No place is promised at withdrawal.
Failure can leave the holder without a source for the rest of the
epoch. Prove a reachable same-epoch successor and non-overlap.

## Context and problem statement

[P015-012 r1](publication-context-continuity.md#time) fixes the
time and reservation guards. [P112](../112-nymosium.md#admission)
splits knowledge of the subject from knowledge of the certificate.
The [earlier binding](contextual-whisper-authorship.md#scope-opening-across-renewal-reset-and-recovery)
uses a participant known to the issuer. Preserve the predecessor
check under the new scoped entitlement. A valid certificate alone
cannot establish who can change the binding today.

One holder can have several certificates for S. Even an expired
one can support an admitted report. A stop on new submissions
leaves that weight in place. An admitted P013 retraction excludes
its signing source in the relay's view. It cannot order a stop
at the issuer. Source withdrawal must reach every affected
position and prevent another renewal of S.

## Proposed decision

### Scope and authority {#authority}

Use the original [reservation scope](publication-context-continuity.md#identity)
and the one issuer order across I1 and I2. The issuer binds an
opaque entitlement to one current source generation in that scope.
Use the binding's existing ordered changes to distinguish generations.
No public counter, predecessor link or cross-epoch comparison.

| Intent | Required authority | Result on success |
| --- | --- | --- |
| Renew S | Current qualification and exact renewal approval, matching predecessor in the current generation, release guards | Another certificate for S. Occupy another position. Keep the one initial issue spent. |
| Withdraw S alone | Verified right to stop this source, explicit stop approval and matching current generation | Bar S, withdraw its influence and supply private confirmation. No successor authority. |
| Replace S under one approval (conditional control only) | Right to withdraw, explicit replacement approval, viable window and durable holds, then fresh qualification and authorization for the successor | The same stop, followed by at most one successor S2 under the existing binding. |
| Continue a stopped binding | New approval for the exact stopped generation, independent clearance and the [continuation checks](#continuation) | At most the same one successor opportunity as for replacement. No new initial issue. |

Bind each approval to its purpose, authority, federation, policy,
context, epoch, current generation, exact scope and exclusive end.
For replacement include the reviewed head, wait, last completion
time and risk of failure. Keep the stop separate from later
publication approval. Never downgrade replacement into a standalone
stop. Never upgrade withdrawal into permission to issue.

Eligibility authenticates the participant under current continuity
and checks the exact right, including any restrictions on that
operation. Only the issuer checks the prior certificate against the
same scoped entitlement. Require the exact authorized predecessor
and current generation. A different subject's valid predecessor,
a stale generation or an attempt to reuse a stop for another scope
refuses without changing either binding. A disputed binding or an
unproved current floor defers the dependent action.

**Key loss.** Retain a path for the verified holder who has lost
the nym key. Use fresh participant authentication with eligibility
and the existing private withdrawal path. The issuer resolves the
target against its own current binding and verified certificate
evidence. The authorization must commit to that specific target
before it can be delayed or replayed. A command for "whatever is
current on arrival" fails. Keep the selector opaque to eligibility.
One candidate is a live opaque handle resolving only within one
source generation. Live here means resolvable for withdrawal
through the last possible influence of that generation, at most
to epoch end. Apply [class L](../112-nymosium/alpha-baseline.md#clocks)
to the necessary withdrawal join. The ticket, pickup credentials,
request detail and certificate lease still expire on their own
clocks. Keep no extra copy for a later request. The issuer checks
the generation privately.
Test the normal invalidation schedule with no reason on the issuer
leg. Never reuse that handle for S2. Compare the issuer's view of
a voluntary stop with an otherwise matched imposed stop.
If the local reference is gone, require a protected recovery of
the exact binding for confirmation, or defer. The issuer still
checks its own predecessor evidence. Never take the participant's
word for a predecessor or send the certificate to eligibility.

Neither a publication ban alone nor lack of a successor mandate
prevents an independently authorized stop. Loss of the participant
authority itself needs the existing continuity procedure. The nym
key, a case key, an operator login or a restored device alone
cannot confer the right. Do not open an accountability deposit
to recover the target.

### Last voluntary stop {#last-stop}

**Choice for the candidate, 2027-01-01.** A verified request to
withdraw one's own generation is pending until the issuer
durably applies the stop in [step 2](#transition). Neither intake
nor approval starts a mandatory instruction stream. Use the same
boundary for the withdrawal leg of a planned replacement wherever
that path is admitted. Never turn its refusal into a standalone
withdrawal.

Require an authenticated holder origin and the exact authority
in [scope and authority](#authority). P015, P112 and P113 must
jointly specify who can attest that origin and how to verify it
before using this distinction. A caller flag cannot do so.
Refuse unproved classification as voluntary. Never downgrade,
delay or cancel an imposed decision, even for the same target.
Its original effective time and mandatory coverage survive every
request outcome. With unresolved mandatory evidence suspend
dependent effects. Give the issuer no new reason or actor label.

Let `t_hi` be the latest possible time of admission to the private
path and `b_last` the earliest possible last usable scheduled cut.
Require `t_hi + path_max < b_last` before admitting a request for
application. Bound the full remaining route through readiness
for that cut, including queues, retries, application work and
clock uncertainty counted once. Unknown bounds cannot pass.
Recompute on retry. At the ordered write verify the admitted
bound and actual readiness strictly before the cut. The issuer
may commit the prepared update in the cut itself, before taking
its maps. No late write after the last opportunity and no special
round.

**Pending delivery.** Eligibility includes the same approved
standalone stop in the first eligible scheduled batch and every
eligible batch thereafter while the outcome is unknown. A round
is eligible if the same authorization and evidence cover application
and the full route can still meet the cut. Reserve retry capacity
on the existing withdrawal path.
A missing receipt calls for reconciliation in that same path.
Retry the same intent and generation without another holder
decision. The issuer resolves prior application first, even on
another front. Return a proved outcome only within the current
retry's authorized receipt window. Use the issuer order and
the still permitted withdrawal join. Never revive an expired
receipt, extend pickup or promise a reply on missing evidence.
Apply once on proved noncommit and current authority. On uncertain
order defer any new effect. A retry never targets a successor.

Keep the ordinary cadence, cover traffic and mandatory completeness
statement. Never signal a pending stop through another round, a
separate lookup or that statement. Use only the admitted withdrawal
join under L. Never retain a ticket or expired request detail for
this purpose. Check the original authority, retention and time
guard on every send.
End retries on a terminal result or when no lawful attempt remains.
If an earlier cutoff ends delivery, apply the same block as at the
last opportunity below. Preserve any committed stop. Pending time
carries no guarantee of removal within 900 seconds. That bound
runs from the issuer's first durable application of the voluntary
stop, even when the holder has no receipt.

- For an authorized late request immediately block new tickets
  and renewals for the generation at eligibility across keys
  and fronts through epoch end. Do the same when a pending
  request runs out of opportunities. Apply the block on the
  existing scoped reservation. Refuse issuance on a stale floor.
  This alone changes no map, cancels no earlier commitment and
  supplies no successor right. Show the holder what is blocked,
  which weight can persist and when it ends. An unrelated failure
  to reserve a successor supplies no such request.
- If approval expires while another cut is still reachable, the
  issuance block leaves [standalone withdrawal](#authority)
  available. Require a new holder decision for the same generation,
  current evidence and a fresh time check. Resolve prior application
  first. Expired approval authorizes no retry. The new request can
  neither lift the block nor restart a committed stop's clock.
- A missed batch cannot turn a pending request into an obligation.
  Expire an unapplied request by epoch end. Respect earlier
  erasure clocks. No proof of exclusion or right to continue
  follows. An actually committed stop survives reply loss.
  Resolve uncertain history against the issuer order under
  [SC06](status-and-epoch-closure.md#boundary) before claiming
  either result. Never infer clean maps from a timeout.
- Preserve the 900-second bound from each binding decision.
  In the fixture only 330 seconds remain at the late cutoff.
  The epoch ends old weight independently of map delivery.
  Show no earlier removal without evidence. Do not start a
  fresh clock on retry.

### Before the irreversible step {#prepare}

**Alpha choice.** Disable planned replacement under one approval.
Never take its stop or reserve on its behalf. Offer an independent
withdrawal decision within the window above. Only after a proved
stop and drain may the holder request [continuation](#continuation).
Apply the [300-second reservation ceiling](issuance-quota-and-capacity.md#replacement)
to the new attempt. Confirm each reservation separately under
the [P112-001 r4 proposal](../112-nymosium/alpha-baseline.md#r4-accounting).
The ceiling alone gives no authority under r3.

**Conditional comparison.** Preserve the P015-012 EC07 and
P015-014 TW07 guards for testing planned replacement. These
controls cannot enable that intent in Alpha. For such a plan
estimate the latest possible end of old use,
including leases from every head that could still be released
before withdrawal, delivery of the covering head and clock error.
Include any later activation floor in the planned start of stage
two. Apply [the strict window](publication-context-continuity.md#time)
from that conservative bound. Include fresh qualification, routes,
deposit, covering status, return, human review, signing and handoff.
Equality at `replace_until` fails. Refuse an empty plan. Unknown
inputs defer without a stop. A forecast reserves nothing.

After review apply the [DOK-06 order](issuance-quota-and-capacity.md#replacement).
First hold one unit of the shared q at eligibility. Then secure
context and pool capacity at the issuer without choosing a position.
Use one attempt and common exclusive end, bounded by the epoch and
each applicable L cutoff. Before any stop check both durable proofs,
current authority, custody readiness, predecessor, approval, routes
and time again. Reject a lost guard. If the head or reviewed basis
changed, recalculate and require fresh review. Keep S unchanged by
this attempt. Settle holds under the [charge rules](issuance-quota-and-capacity.md#order).

Standalone withdrawal skips all successor planning, holds and
custody checks. Give it independent bounded admission and recovery
capacity. Authenticate its own approval, protection and deadline.

### Withdrawal order and activation {#transition}

1. For a timely authorized stop, serialize against renewal, ticket consumption,
   return and competing stops. Fence unfinished work for S. Order
   an already committed result before the stop and cover it too.
   An older reservation cannot commit or release afterwards.
   If renewal wins, a standalone stop for the whole generation
   still covers the new position. Replacement requires fresh
   review. A change of generation invalidates either old command.
   No second initial issue.
2. Commit withdrawal once in the issuer order. For a voluntary
   stop make the fence, complete application on both axes and
   binding decision one durable transition. No partial write
   or preparation can certify that transition. Bind its effect to
   the complete set of affected positions on both axes, including
   earlier renewals. Include every claim for this generation
   with a possible signature. Resolve claims across both fronts
   at the same fence. To omit a claim, prove cancellation before
   mapping, fence all signers and prove no signature. Preserve
   any later allocation to another source. Once excluded on the
   maps, keep a position unavailable to others through epoch end,
   even if uncertainty later clears. A set bit prevents joint
   release of the issuer units under [IQ03](issuance-quota-and-capacity.md#order).
   Apply the [DOK-05 coverage rules](status-and-epoch-closure.md#coverage).
   A durable stop prevents new issuer use immediately. On missing
   positions or missing proof of complete application, preserve
   the fence, withhold coverage and defer both confirmation of
   exclusion and successor activation. Never infer absence of
   a signature from a lost record. Prove the exclusion in
   scheduled status. Old readers can still hold leases. Enforce
   the existing local suspension bound from the original decision
   even when delivery fails. Do not restart the clock on recovery.
3. Distinguish an accepted stop, verified status coverage and the
   end of possible old weight. Report only proven progress privately.
   Missing confirmation means reconcile. Never report success from
   a client timeout or from seeing an empty inventory. A standalone
   request ends without signing another certificate.
4. Before any successor prove actual coverage and drain. Use the maximum
   exclusive collection end Lend of all potentially effective old
   heads, including a committed head with lost delivery receipt.
   Prove the bound from the complete issuer order. One reader's
   latest copy cannot supply it. Preserve every earlier activation
   floor. In the exact clock fixture wait at least until Lend plus
   the certificate skew before starting stage two. With uncertainty
   require the earliest possible start to meet the latest safe bound.
   Recheck the remaining strict window. If time ran out, stop here.
5. Check current consent, clearance, custody and authority. In
   Alpha take the q hold with the fresh ticket for S2 and reserve
   capacity on redemption. In the conditional control use the two
   prior holds once. Verify both before signing with a fresh key
   and position. Require consumption, deposit, actual status coverage
   and current clearance before return. Recheck all applicable fences
   at activation, including the independent publication and receipt
   guards under [P015](contextual-whisper-authorship.md#source-profile-and-ordering).
   S2 gains weight only through an independently admitted report.

A failed second stage leaves the stop intact. Quarantine any
uncertain result. A signed but unreleased result is still charged.
Resolve reservations independently of whether a source is effective.
A timely retry recovers only the original authorized outcome.
No retry moves a deadline, consumes another allowance for the same
attempt or causes another release after withdrawal. Independent
restrictions remain effective in every order.

### One successor to a stopped binding {#continuation}

Count at most one signed successor per original binding and
epoch across planned replacement and all later requests. This
limit covers renewal races and recovery on either front. A
renewal of S2 preserves S2. Its withdrawal is still possible.
It cannot yield S3. Never reopen the initial issue.

After standalone withdrawal the holder may request a separate
continuation. In the conditional comparison also allow it after
a definitive failure of stage two. Require
all of the following before authorizing a new attempt.

1. Establish the original binding and the recorded stop. Prove
   full exclusion and drain as in steps 2–4. A terminal refusal
   alone proves none of these. For [SC05](status-and-epoch-closure.md#recovery-cases)
   require the applied withdrawal and independent clearance.
   A correction before application supplies no stop.
2. Prove no successor signature and fence all prior attempts.
   If a successor might have been signed, recover the original
   outcome only or wait for a fresh epoch. Even a signature
   withheld from return consumes the opportunity. No spare
   quota can restore it.
3. Recheck authority, time, routes and custody. Require a fresh
   review and approval, fresh [reservations](issuance-quota-and-capacity.md#replacement)
   under the same q and capacity limits, and a fresh ticket.
   No earlier promise of capacity or automatic reservation.
   Fit all remaining costs strictly before the new exclusive
   end. Never extend an old deadline, reuse old holds or repeat
   withdrawal. Serialize contenders on the same binding before
   signing. Run step 5 and all ordinary release guards.

Use only proof still authorized under L, including the scoped
one-issue fence. Never keep a withdrawal join beyond its own
purpose to make a continuation possible. If the floor cannot be
proved, defer. Leave the holder without a successor at epoch end.

### Recovery and privacy {#recovery}

Keep the attempt, decision order and exact replay outcome within
existing rights at their respective owners. Recover the committed
order independently of a stale local copy. Resolve the same request
before testing a new transition. Never apply the old request to a
later generation. A missing reply, uncertain commit or two matching
old replicas justify no new action. Block conflicting work until
reconciliation. Honor earlier evidence and pickup cutoffs. After
erasure an unavailable result stays unavailable. Preserve only the
authorized spent fence and withdrawal joins through their own limits.

At epoch end refuse old work, including a pending successor. Honor
the [closure rules](status-and-epoch-closure.md#closure). The new
epoch needs fresh eligibility, grant, entitlement and issuance.
Never transfer S, the predecessor chain or an unused hold across it.

Compare against [P112 r3](../112-nymosium/alpha-baseline.md#clocks).

Test [pending delivery](../112-nymosium/alpha-baseline.md#r4-closure)
under the r4 candidate, including the first terminal outcome,
loss of authority and the last useful cut. Erase pending detail
on the earliest end. Check the generation block independently.
Neither a missing receipt nor restore restarts a clock.
Use the split indexes. No nym, slot or source digest at eligibility,
no participant identity at the issuer, no target probes on public
status, no successor signal in any public record. The two private
legs require independently admitted protection including return
and recovery. Check all new purposes, selector and receipt views,
visible timing and refusals under N17 before formats. A new view,
inference or longer retention needs a successor at its owner.

Retain the [private authoring checks](../013-whisper-social-signal-exchange/contextual-grouping-and-joining.md#contextual-corrections-and-source-retraction)
for the holder's own earlier targets. Refuse a link from S2 to
a prior S report. With an incomplete index and no independent
opening witness block that reference. Recovery supplies no right
to link, correct or retract an earlier source as S2.

## Acceptance {#acceptance}

Use fresh runs with two independent readers, I1 and I2 sharing
one order, two verified holders A and B in X and a control context
Y. A has S at positions 3 and 5 after renewal, B has T at 6.
Use current grants and healthy paths unless varied. For replacement
assume proved lawful holds, one available unit on every required
axis and enough service capacity. Use seconds relative to an
interior scheduled cut at 0, except for the absolute times in
[the last stop comparison](#last-stop) and its SW02 controls. Allow enough rounds
for all certificates and the longest run within one epoch.
Repeat on the live path before claiming qualification.

**Two paths.** Reject a single replacement command in Alpha
before any stop, even with ample q. In the conditional comparison
alone supply synthetic permission for the longer holds. Isolate [TW07](accountable-release-window.md#acceptance).
Stop at 270, cover at 300, prove old collection end 400 and skew
5 with exact clocks. Confirm coverage before 405. Start stage two
at 405. Issue the fresh ticket at 510, prepare at 540, consume at
570, cover and activate at 600, verify at 605, return at 620 and
preview at 635. Allow 90 for review, 5 for signing, 30 for delivery
and 10 margin. Finish the budget at 770 before 800. These are
conditional costs. Even a hold starting at 270 needs 530 seconds
to reach 800. Separately fail a hold ending before 800.

For the Alpha positive path use a standalone stop at 270. No
holds yet. Prove coverage and drain as above. At 405 begin a new
review and qualification. With fresh approval and the assumed
[P112 clearance for both holds](issuance-quota-and-capacity.md#replacement),
reserve q with the ticket at 510 and capacity at redemption
at 530, both bounded by 800. These require at most 290 and
270 seconds. Follow the same path from preparation at 540.
Repeat without advance confirmation of the retention basis
for either hold. No ticket or successor. If proof fails only
at redemption, no signature. Settle the ticket under IQ03.
The first stop stands. These are synthetic inputs, including
the budget for review and both reservations.

| ID | History and required result | Replay |
| --- | --- | --- |
| SW01 | Renew A through I2 after issue through I1. Preserve S and one binding. Substitute B's valid predecessor, change X to Y or lose A's authority before commit. No renewal or reset in each variant. With unknown order defer. Compare both holders after restart. | WB04/05, N04/06/10 |
| SW02 | Lose A's nym key. With current independent stop authority, deny new publication, exhaust issuance quota and capacity and remove successor custody. Still accept standalone withdrawal once. Cover 3 and 5 on both axes, retain T and Y. Refuse B, a case key alone and a replay retargeted to S2. Missing proof of the binding defers. | WB05/06, WC05, N06/09 |
| SW03 | Compare the Alpha refusal, the separate continuation and the conditional path above. For the conditional path deny q, context space, pool space, a timely route or custody readiness separately before 270. No stop, ticket or successor. At projected finish 770 use ends 769, 770, 771. Only 771 passes this guard. Shorten either hold below the common required end and block the stop. | WB05/07/10, IQ04, TW07 |
| SW04 | Race renewal with replacement in the conditional control. Let renewal win and move Lend to 700. The old approval cannot stop S. With the same stage cost the finish would be 1070, too late for 800. Reverse order. Refuse the renewal and fence an unconsumed predecessor ticket. An already committed renewal cannot escape the stop. | WB04/05/10, N04/06 |
| SW05 | Interrupt both paths after each hold, after the stop, after deposit and after consumption in their respective orders. Restore stale I1 against I2. Recover at most one result and one charge per axis. Before the stop leave S intact on failure. After the stop refuse an old ticket, lost clearance or expired hold with no revival. Probe the exclusive hold guard alone at 799, 800 and 801. Only 799 passes. No same-attempt carryover at epoch end. | WB04–07/10, IQ03, EC07 |
| SW06 | Give one reader the last old head and the other the new one. Omit an older still-live lease from the drain proof and detect it. Without coverage or proved drain no successor. Replay EC07 with Lend 600, skew 5 and activation 604 then 605. Reject 604. At 605 only (600,600) among (599,600), (600,599), (600,600) passes the two-clock guard. No fresh weight from missing evidence. | WB05/06, WC04/05, N06/11 |
| SW07 | For N = 1 in e0 and separately a later authorized epoch, S2 alone falls short. S2 and T meet the numerical gate. S and S2 together for A violate assurance even if the reader cannot infer succession. Reject the producer trace and suspend the affected scope. Missing proof defers. Preserve the legacy S2 counterexample without changing old consent. | WC02/11, EC06–08, SC08 |
| SW08 | Compare a rare X over two epochs, unused holds, ordinary lapse, stop and failed replacement. Detect a leaked predecessor link, a reused entitlement, a private route carrying a participant identifier to I2 and a revived withdrawal join after L. Keep common scheduled traffic and record residual inference. Refuse own earlier targets after replacement and an unproved target after restore. | WB08/09, WC11, N02/17 |

Repeat SW02 after losing the device and regaining verified
participant control on another key. With no certificate at the
applicant, supply a valid scoped stop and the issuer's current
evidence. Let renewal take position 7 before the stop. Cover 3,
5 and 7, leaving T untouched. Without the live private path do
not confirm the stop. Separately deliver the old command for S
after S2 is active. Neither an exact replay nor a delayed first
delivery can withdraw S2.

**SW02 · Missed rounds.** Approve a standalone stop for S at 600
after that cut. Use 300-second rounds, exact clocks, 30 seconds
of work before each cut and a last cut at 86100. Assume the
specific withdrawal authority and required join remain valid
through 1500. For each new write order application before the
maps at that cut. Switch from I1 to I2 on retry. Assume complete
mandatory streams and current issuer order unless varied.

| Loss | First durable stop | Required observation |
| --- | --- | --- |
| Batch for 900 | 1200 | Pending at 900. Retry at the next round. Apply once to 3 and 5 on both axes at 1200. |
| Receipt after application at 900 | 900 | Restore I2 from before 900. Give the first receipt an exclusive end of 1200. At 1200 recover the first result from current order within the retry's own valid reply window. Reject pickup of the expired receipt. No second application or clock reset. Withhold that order in a control and require deferral. |
| Batches for 900 and 1200 | 1500 | Pending at both cuts. Apply once at 1500. Do not promise exclusion at 1500 from intake alone. |

Leave T and Y unchanged. Stop retrying on proved resolution.
Check the outer suspension deadlines of 2100, 1800 and 2400
respectively. Earlier loss of clearance still suspends use.
Repeat with only the batch for 900 lost and retry authority ending
at 1200. Refuse application at that exclusive end, block further
tickets and renewals for S when no opportunity remains and claim
no exclusion. Without fresh approval make no further attempt.
In a separate run prove noncommit and obtain fresh holder approval
at 1201 for the same S, valid through 1500. Apply once at 1500
on the ordinary path. Expect suspension by 2400. Keep tickets
and renewals for S blocked throughout. With unknown order defer.
Delay a copy until after S2 activates in a separate run. It
cannot stop S2. Compare retries after lost receipts with
matched imposed traffic under SW08 and N17. Detect a revealing
extra send, a late replay or any optional field in the mandatory
statement. Never move an imposed decision's clock.

**SW02 · Last opportunity.** With exact clocks, epoch end 86400,
last cut 86100 and 30 seconds of required work, admit at 86069
and refuse map admission at 86070. One added second of clock
error or work reverses the first result. With zero cost only
86099 passes among 86099, 86100, 86101 and 86399. Repeat the
time guard in isolation for the withdrawal leg of the conditional
replacement. Passing it cannot authorize a successor.

For a late holder request refuse a new ticket and renewal
immediately on both fronts, also after restore. Leave 3 and 5
unchanged. Show the remaining weight and exclusive end 86400.
Repeat with a timely request lost before application and a lost
receipt after application under [SC06 case 6](status-and-epoch-closure.md#boundary).
Here S occupies 3 and 5. Only the latter sets both bits for each
position. With unknown order defer confirmation and continuation.
Refuse a forged holder origin without blocking another holder's
tickets. A simultaneous imposed decision still binds. Compare
the lost batches under SC07 and SW08.

**SW02 · Long after expiry.** Keep an admitted report effective
under current heads. Stop 3600 seconds after the last ticket and
certificate have both expired, well before the last scheduled cut.
Use the recovered holder on a new key with no certificate, expired
pickup rights and no request detail at either office. Renewals
had occupied 5 and 7 after 3. Issue through I1 and stop through
I2, then reverse fronts. Exclude all three positions on both
axes, leaving T and Y unchanged. Remove the required join and
expect deferral without a fabricated confirmation. Test erasure
at epoch end and restore after it.

**SW05 · Interrupted renewal.** Let I1 claim 7 for S. Lose
its local result before signing, after signing and after release
in separate runs. Stop through I2. With the complete claim set
but no proof excluding a signature at 7, cover 3, 5 and 7 on
both axes. Reject a late writer, keep T unchanged and account
for all possible leases before any successor. Prove cancellation
before map application in a separate unsigned run. Reallocate 7
to T on renewal. Cover only 3 and 5 for S. Omit the allocation
floor in a control. Require suspension of the affected view,
no proof of exclusion and no S2 until reconciled.

**SW05 · Fresh continuation.** After a standalone stop repeat the
Alpha path from 405. Separately fail after both holds but before signing,
fence the proved unsigned attempt and settle it by 600. Start
a new attempt at 705. Shift all stage two times and its end
by 300. Hold q with the new ticket at 810 and reserve capacity
at 830. Expect finish 1070 before 1100. Use fresh consent and
holds in both runs. Race the two fronts with credit for both as
in [IQ04](issuance-quota-and-capacity.md#acceptance). Recover
one S2 after a lost reply. Deny a further successor even after
a stop of S2. Repeat with the original attempt still capable
of signing, a possible lost signature, a known signature without
release, no new consent, missing drain proof or a deadline equal
to the projected finish. None allows a new signature. Repeat
after SC05 with clearance and adequate time. Only an applied
withdrawal supplies the stop.

SW07 uses [ADC-015](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting).
Fix N + 1 on the full distinct set, including e0. S2 alone can
meet the earlier exact exclusion in e0. A passing count grants
no right to release without the remaining guards.

## Trade-offs

Waiting for all possible old readers costs availability. Counting
only the latest returned certificate would omit old weight. Closing
an unsuccessful attempt can cost the remainder of an epoch. A
fresh continuation can lose a place after the stop. It costs
another review and fresh reservations. Even with spare capacity
a second change of source waits for the next epoch.

## Failure modes and mitigations

On a verified stop refuse the affected use immediately. Detect
an older front serving a result after the fence. Test both a
delayed return and a request that crossed a stop before receipt.
A new receipt cannot restore a previous right. Keep independent
historical verification separate from fresh admission.

## Open questions

Can the private route prove the exact stop target after key
loss and the subsequent one-successor fence within the existing
views and clocks? Check each purpose with P112, including the
minimum pending state and observations across missed rounds.

## Next actions

### Decision for review {#decision}

**Proposed r1 · 2027-01-01.** Review [authority](#authority) through
[recovery](#recovery) and SW01–SW08. Obtain P112 and P015 decisions
on recovery evidence and the retention needed for continuation.
Include the [last stop](#last-stop), Alpha's separate decisions
and the conditional controls. Require the P015/P112/P113
classification rule, the P112 retention check and the privacy
comparison before adoption. Keep DOK-01 r1 at
`68e1a7e0` and P113-001 r4. Retain P112-001 r3 and P076-048 r1 as
controls. For the pending request in SW02 and both continuation
holds in SW03 require the proposed [P112-001 r4 view](../112-nymosium/alpha-baseline.md#revision-4)
and [P076-048 r2 admission](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-view).
Neither control authorizes the added state. Pin unversioned inputs
at the reviewed candidate. Recheck provisional DOK-02–06, 08 and
09 inputs before shared formats. Reopen changed guarantees, views
or required outcomes at their owner.

For B1a extend `activate_source_transition` with the admitted
binding, intent, generation, clocks, holds, withdrawal order,
coverage, scheduled retries and recovery evidence. Return refusal,
deferral, renewal, a pending request, a late block, a durable stop
or one successor.
Keep pending planned replacement in the comparison only. Prove one
effective source at most, reachability of SW03 and standalone
withdrawal in SW02. Replay SW05 with one uncertain renewal and
two competing continuations. Drop the shared order or lease check and
exhibit double weight. Feed P112-002 and the P112-003 review,
then qualification in B2.3 and B3.2 and reader checks in C.
Bytes, services and measured acceptance remain outside this
decision. No dependency on later persona or counting research.
