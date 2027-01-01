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
even without the time, key or quota for a new one. Replacement
requires a separate decision. Reserve the means to finish
before stopping the old source. Failure can leave the holder without
a source for the rest of the epoch. Require a positive witness
of same-epoch replacement as well as a proof of non-overlap.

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
leaves that weight in place. Retraction of one report leaves other
reports possible. Source withdrawal must reach every affected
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
| Replace S | Right to withdraw, explicit replacement approval, viable window and durable holds, then fresh qualification and authorization for the successor | The same stop, followed by at most one successor S2 under the existing binding. |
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

### Before the irreversible step {#prepare}

For replacement estimate the latest possible end of old use,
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

1. Serialize the operation against renewal, ticket consumption,
   return and competing stops. Fence unfinished work for S. Order
   an already committed result before the stop and cover it too.
   An older reservation cannot commit or release afterwards.
   If renewal wins, a standalone stop for the whole generation
   still covers the new position. Replacement requires fresh
   review. A change of generation invalidates either old command.
   No second initial issue.
2. Commit withdrawal once in the issuer order. Bind its effect to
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
4. For replacement prove actual coverage and drain. Use the maximum
   exclusive collection end Lend of all potentially effective old
   heads, including a committed head with lost delivery receipt.
   Prove the bound from the complete issuer order. One reader's
   latest copy cannot supply it. Preserve every earlier activation
   floor. In the exact clock fixture wait at least until Lend plus
   the certificate skew before starting stage two. With uncertainty
   require the earliest possible start to meet the latest safe bound.
   Recheck the remaining strict window. If time ran out, stop here.
5. Check the same live holds, current consent, clearance, custody
   and authority. Obtain a fresh ticket for S2 using those units
   once. Sign only on the ordinary protected path with a fresh key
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

After standalone withdrawal or a definitive failure of stage
two the holder may request a separate continuation. Require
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
[the last stop comparison](#last-stop). Allow enough rounds
for all certificates and the longest run within one epoch.
Repeat on the live path before claiming qualification.

**Positive path.** Isolate [TW07](accountable-release-window.md#acceptance).
Stop at 270, cover at 300, prove old collection end 400 and skew
5 with exact clocks. Confirm coverage before 405. Start stage two
at 405. Issue the fresh ticket at 510, prepare at 540, consume at
570, cover and activate at 600, verify at 605, return at 620 and
preview at 635. Allow 90 for review, 5 for signing, 30 for delivery
and 10 margin. Finish the budget at 770 before 800. These are
conditional costs. Separately test a hold that cannot last to 800.

| ID | History and required result | Replay |
| --- | --- | --- |
| SW01 | Renew A through I2 after issue through I1. Preserve S and one binding. Substitute B's valid predecessor, change X to Y or lose A's authority before commit. No renewal or reset in each variant. With unknown order defer. Compare both holders after restart. | WB04/05, N04/06/10 |
| SW02 | Lose A's nym key. With current independent stop authority, deny new publication, exhaust issuance quota and capacity and remove successor custody. Still accept standalone withdrawal once. Cover 3 and 5 on both axes, retain T and Y. Refuse B, a case key alone and a replay retargeted to S2. Missing proof of the binding defers. | WB05/06, WC05, N06/09 |
| SW03 | Run the positive path. Deny q, context space, pool space, a timely route or custody readiness separately before 270. No stop, ticket or successor. At projected finish 770 use ends 769, 770, 771. Only 771 passes this guard. Shorten either hold below the common required end and block the stop. | WB05/07/10, IQ04, TW07 |
| SW04 | Race renewal with replacement. Let renewal win and move Lend to 700. The old approval cannot stop S. With the same stage cost the finish would be 1070, too late for 800. Reverse order. Refuse the renewal and fence an unconsumed predecessor ticket. An already committed renewal cannot escape the stop. | WB04/05/10, N04/06 |
| SW05 | Interrupt after each hold, after the stop, after deposit and after consumption. Restore stale I1 against I2. Recover at most one result and one charge per axis. Before the stop leave S intact on failure. After the stop refuse an old ticket, lost clearance or expired hold with no revival. Probe the exclusive hold guard alone at 799, 800 and 801. Only 799 passes. No same-attempt carryover at epoch end. | WB04–07/10, IQ03, EC07 |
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
positive path from 405. Separately fail stage two after 405,
fence the proved unsigned attempt and settle it by 600. Start
a new attempt at 705. Shift all stage two times and its end
by 300. Expect finish 1070 before 1100. Use fresh consent and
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
fresh continuation costs another review and reservations. Even
with spare capacity a second change of source waits for the
next epoch.

## Failure modes and mitigations

On a verified stop refuse the affected use immediately. Detect
an older front serving a result after the fence. Test both a
delayed return and a request that crossed a stop before receipt.
A new receipt cannot restore a previous right. Keep independent
historical verification separate from fresh admission.

## Open questions

Can the private route prove the exact stop target after key
loss and the subsequent one-successor fence within the existing
views and clocks? Check each purpose with P112.

### Last voluntary stop (decision pending) {#last-stop}

Before adopting SW02, settle the following distinction with
P112 and [DOK-05](status-and-epoch-closure.md#boundary).
An imposed restriction remains binding from the original decision
in all variants. Never reclassify it as a holder request.

- Accepting elective stops through epoch end can cost every
  cohort its final. Compare a voluntary request at 86399 with
  an imposed stop then. If either is already binding and the
  first mapping needs an erased join, SC06 requires no final.
- Alternatively require the latest possible admission time
  plus the full delivery and application lead time to fall
  strictly before the last usable cut. Show this limit before
  approval. With exact clocks, zero lead time and cut 86100,
  only 86099 passes among 86099, 86100, 86101 and 86399. With
  30 seconds of lead time only 86069 passes among 86069 and
  86070. Include skew and required retry margins. After the
  limit offer local blocking of new use separately. Explain
  any remaining weight and its end. Never claim withdrawal
  from local blocking.

The time test alone cannot protect the final. Send at 86000,
then lose the private batch for 86100. Contrast a binding
decision at intake with a request pending until the issuer
applies it durably. The former can still preclude the final.
The latter requires proof of a complete mandatory stream and
issuer order independent of the pending request. Only with
proved noncommit and otherwise complete coverage could the
final remain clear. A lost receipt for an applied stop still
requires both bits. Uncertain history cannot certify clear maps.
Compare an empty lost batch and one with a pending request.
Check for new inference from a missing final under SC07 and
N17. Review the same boundary for replacement before any stop.
Keep the existing 900-second bound and L in either case.

## Next actions

### Decision for review {#decision}

**Proposed r1 · 2027-01-01.** Review [authority](#authority) through
[recovery](#recovery) and SW01–SW08. Obtain P112 and P015 decisions
on recovery evidence and the retention needed for continuation.
Resolve the [last stop](#last-stop) and record the privacy
comparison before adoption. Keep DOK-01 r1 at
`68e1a7e0`, P112-001 r3 and P113-001 r4. Pin unversioned inputs
at the reviewed candidate. Recheck provisional DOK-02–06, 08 and
09 inputs before shared formats. Reopen changed guarantees, views
or required outcomes at their owner.

For B1a extend `activate_source_transition` with the admitted
binding, intent, generation, clocks, holds, withdrawal order,
coverage and recovery evidence. Return refusal, deferral, renewal,
a durable stop, pending replacement or one successor. Prove one
effective source at most, reachability of SW03 and standalone
withdrawal in SW02. Replay SW05 with one uncertain renewal and
two competing continuations. Drop the shared order or lease check and
exhibit double weight. Feed P112-002 and the P112-003 review,
then qualification in B2.3 and B3.2 and reader checks in C.
Bytes, services and measured acceptance remain outside this
decision. No dependency on later persona or counting research.
