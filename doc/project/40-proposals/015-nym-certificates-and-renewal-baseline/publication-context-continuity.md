# P015-012 – Publication context across independently authorized epochs

**DOK-01 · Design frozen, revision 1, 2027-01-01.** The
[joint decision](#decision) includes P013-ADC-015 and the P112
privacy comparison. The
[execution tracker](../015-nym-certificates-and-renewal-baseline.md#applicant-authorship-and-exchange-tracker)
remains open. No new writing permission or runtime qualification.

Based on:
- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/40-proposals/112-nymosium.md`

See [Challenge 002](../../10-challenges/002-sybil.md),
[P015 contextual authorship](contextual-whisper-authorship.md#source-profile-and-ordering),
[P013 grouping](../013-whisper-social-signal-exchange/contextual-grouping-and-joining.md),
[author disclosure](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule)
and [P112 Alpha](../112-nymosium/alpha-baseline.md#revision-3).

## Executive summary

A report on a river discharge on Monday and another next Monday
can answer the same question. The second report needs its own
authorization. It contributes only in its own epoch. A condition
attached to the first report can ask the question again if its
author allowed that period. It cannot add the two weeks together.

Keep the meaning of the question stable. Give each epoch one
independently authorized set of uses and check each act against
that set. Preserve the author's case, consent and historical
evidence separately. The [P013 counting amendment](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting)
requires at least N + 1 distinct sources in any eligible epoch,
including the original epoch, to guarantee N other qualified
sources after replacement. These rules do not depend on
standing personas, H or private counting.

## 1. Context and problem {#problem}

**F-01 · Observed at Node `1e42bfea5`.** In
`node:nym-core/src/profile.rs`, `Profile::parse` hashes the complete
profile and checks a single aligned publication window from v3.
`context_digest` binds that digest, federation, issuer, topic class
and similarity key in `orbiplex.whisper.context.v1`. Moving just the
two dates in the [v6 family](../../../schemas/whisper-source-profile.v6.schema.json)
therefore changes the context. Loading two profiles at host assembly
does not demonstrate a live transition. [Gate B](../013-whisper-social-signal-exchange/contextual-grouping-and-joining.md#profile-and-carrier-migration)
covered one window. The later-epoch ADC witness used v2.

**Inference.** Changing the digest alone still leaves the counter
bound to the old profile. Changing the counter alone would admit
unrelated profiles. Revision 1 supplies the context and counting
rules for B1a. B1 owns exact types, canonical bytes, signature
domains, limits and conformance vectors.

## 2. Identity and scope {#identity}

**F-02 · Model.** Use three responsibilities in a new,
explicitly versioned family. They do not imply three files, three
signatures or a new token. The names below denote semantic values.
The semantic version covers the interpretation of a use family,
including what each action means. Narrowing the enabled actions
within that family changes G. Redefining an action changes P.

| Value | Exactly what determines it |
| --- | --- |
| ContextPolicy P | Family semantic version, federation, logical issuer namespace, stable meaning of the use family (including publication clocks and source activation), canonical topic class and its P046 routing key, grouping rule ID, version and approved definition digest, epoch anchor, length and ordinal convention |
| Context C | New context domain, digest of P, canonical topic class and approved `gk1` key. The class must equal P's class. |
| EpochGrant G | One authenticated decision for P and ordinal e, exact calendar interval, closed authorized tuples, governing policy revision, predecessor and mandated authority. A grant can serve many C under P. |
| EpochUse U | C, e, exact digest of G and selected complete use. The enclosing operation binds any required candidate, audience, challenge, projection and proof of possession. |
| Source reservation | One recognized entitlement under the logical issuer, federation, P, C and e. In this family P supplies the stable profile scope of P112. The issuer's subject input is the scoped entitlement, never a participant ID. |
| Counting view | Admitted projection authority, C, counting audience and e, with the current inventory, effective contributions and status evidence for that scope. |
| Case | P013's original anchor, condition, continuity key, authority and signed limits. Multiple cases may use C. One slot per original condition and canonical release audience across epochs. |

Use the [P013 descriptor and local pin](../013-whisper-social-signal-exchange/contextual-grouping-and-joining.md#a-vocabulary-and-author-approval).
The key still derives from the rule ID, version and ordered normalized
fields. A changed input can yield a different C under the same P.
Check the definition against the independently admitted version and
vectors at the authorized grouping host. Keep the descriptor,
P091 resolution and its local digest private. An independent
reader checks the signed public scope and its own required pins.
It cannot require the author's local resolution or reconstruct
private fields to verify history. Retain [P046](../046-agora-topic-key-namespace-conventions.md)
routing as `whispers/<topic-class>`. No new topic per epoch,
context, issuer or case.
A different local file order may affect the resolved rule. Compare
the resulting semantic inputs. For P use the pinned definition of
normalization, excluding presentation strings and unrelated rules.
A new rendering that changes the question fails review, even if
the derived key is unchanged.

An issuer is a continuing authority under an admitted mandate. A
server process, the current signing key, the author, a source and a
case each have separate identities. Equality of C identifies the grouping
scope and logical issuer. It does not establish that two acts
share a person, case, operator or signing key. No case ID,
participant, source, operator, per-epoch date, grant digest or
audience selection enters P or C.

## 3. Which changes preserve a context? {#changes}

**F-03 · Context comparison.** Hold the other inputs fixed.
Validate the change before comparing identities. Invalid changes
cannot start a second policy.

| Change | Result for C | Condition or consequence |
| --- | --- | --- |
| Next aligned window, renewed mandate for the same authority or a different subset of permitted tuples next epoch | Same | Recheck every use. A missing tuple confers no right. |
| Label, locale, presentation, unrelated term or local resolution version | Same | The pinned class, key, rule definition and normalized values still agree. |
| Operator, address, process, counter, custody host, signer rotation or replacement grant administrator | Same | Authenticate succession, preserve the mandate scope and transfer the ordered state. Without that proof defer. |
| Projection or case operator changes | Same | Require independent P013 authorization and state continuity. No implicit change of case authority or consent. |
| Certificate lifetime, quota, route, cohort or status cadence within the admitted rules | Same | Require separate policy admission and feasibility. No reset of outstanding obligations or extension of old leases. |
| Tighter numeric collection or first-emission limit in the next grant within the policy envelope | Same | No retroactive change. Refuse out-of-range values. |
| Change in the meaning of `publication/matrix-time-policy`, `publication/sqlite-time-policy` or `source/activation-policy` | New P and C | Includes changing the trusted time source, the event starting a collection or first-emission clock, checking validity at decision instead of intake, or relaxing the drain. If the admitted family cannot express that change, require a new versioned family too. |
| Audience, holder, original, case or author changes | Same | Reauthorize the act. Separate audiences have separate counting views. |
| New encoding with proven identical semantics | Same within the admitted family | Only an explicit compatibility rule can preserve canonical identity. Otherwise reject mixed dispatch. |
| New descriptor with a different grouping key | Different C under P | Never merge by similarity of prose. |
| New federation, different logical issuer domain, different use semantics or family semantics | New P and C | No inherited grant, condition or evidence of source equivalence. |
| Different topic meaning, new class or grouping rule ID, version, normalization or equivalence | New P and C | Use new admitted identifiers. Reject redefinition under an old ID/version and rerouting of an existing term. |
| Epoch origin, duration or ordinal convention changes | New P and C | Close the old calendar first. No conversion of live windows. |
| Retired term, missing pin, unsigned change, unproved administrator change or unknown family | No new use | Preserve verified history. Missing evidence defers, a verified mismatch refuses. |

P015 admits one policy lineage per logical publication scope at a
time. A publisher cannot select among parallel profiles to obtain
another allowance. At a semantic cutover prove that the old scope
cannot grant overlapping rights. Use an aligned boundary or a gap,
carry still-live subject limits and restrictions under their own
rules and require a fresh authorization. Never infer a new logical
issuer merely because the old operator lost its state. A legacy
reset is possible independently of this cutover. See the
[separate limitation](#replacement).

## 4. Ordering and adopting grants {#grants}

**F-04 · Grant authority.** The federation's independently
admitted issuance policy designates one logical P015 grant authority
for this scope, its keys, powers, term and succession procedure.
Use the [P076-048 policy references](../076-federation-identity-and-network-selector/nymosium-policy-references.md#references).
Use the target of `nym/issuance-policy-ref` for that designation.
Keep all four closed references and their validation rules intact.
A reference, transport signature or self-declared issuer cannot by
itself authorize a grant. P112-003 must check the mandate before
activation.
P013 owns the question and its projection, P091 local resolution,
P015 the authorization order. Each host verifies its own inputs.
Require a signed assignment of both issuer fronts to one logical
issuer and one durable history. Endpoint authentication alone
cannot prove that assignment. Refuse an unmandated endpoint.
Isolate a front that cannot consult the common order.

For anchor A, positive duration Δ and one-based e, use
`start(e) = A + (e − 1) × Δ`. The interval is
`[start(e), start(e+1))`. Use
checked arithmetic and one admitted time scale. Reject wraparound,
invalid ordinal, partial windows, overlaps and shifted boundaries.

1. Establish the initial authorized head from an independent pin.
   Authenticate each ordered successor against its predecessor,
   authority at signing and current right to adopt. Bind the
   policy, ordinal, interval, decision kind and contents. Each
   ordinal receives one immutable grant or an explicit signed
   decision to skip. A skip covers exactly its named epoch.
2. Persist the highest verified position and digest, including
   skips and stops. Distinguish two links. A grant or skip binds
   the preceding epoch decision. Every administrative entry binds
   the prior administrative head. A stop names its target grant.
   It can follow staging of the next epoch without invalidating
   that grant's predecessor. Keep staged decisions separate from
   the active epoch. A separate ordered stop can end execution
   early. It never rewrites the grant or grants a replacement in
   that epoch. A correction cannot revive an expired use. A
   temporary lack of evidence can clear on verified refresh.
3. Stage decisions on the ordinary management path, independently
   of cases. S020 may wake a refresh. At each effect, including
   commit, atomically select against the required administrative
   cut below, mandate, status, clock bounds and local floor. Check
   the complete chain for the selected epoch and every effective
   stop. A staged grant never authorizes early use.
4. Require the entire possible effect interval to lie within the
   epoch, mandate and relevant leases. At exact end the old grant
   cannot act. On late delivery revalidate at actual use. Publish
   no retroactive result. A running host, both issuer fronts, the
   relay and the counter can advance independently without restart.
5. Restore only against an independently current authenticated
   checkpoint of the same order, including stops, or a verified
   continuation from it. Locally consistent stale copies alone
   cannot establish currency. Preserve the floor through recovery.
   Bound offline use by proved coverage and the earliest expiry.

**Administrative cuts.** Pin the schedule and maximum stop delay
before admission. In r1 the grant authority signs a complete head
at each `start(e) + k × g` within e, including unchanged heads.
Use a positive g dividing Δ, fixed for the admitted schedule.
Bind the cut number k, policy, epoch, schedule, predecessor and
complete administrative prefix. A cut opens its interval and
precedes administrative commands at the same instant. Include
all earlier ordered decisions and stops.
A command first takes effect at the next cut (delay at most g),
subject to the grant interval. Staging and recording a stop are
distinct from its effect. No advance signature over future events.

Use a cut only in `[cut, cut + g)` with the whole effect interval
inside it. Require a consistent continuation of the independent
floor. At a boundary with no new cut, or across two possible cuts,
defer. Never use a previous head to fill the gap. A verified stop
is irreversible for its target. A later receipt cannot backdate
a missed effect. A grant cut cannot prove status coverage of an
issuance, renew a lease or delay a mandate expiry, P113 order or
local suspension. Admit g only if its worst delay fits the separate
stop obligation. DOK-04 must budget delivery and clock error
inside each interval, including periods with no usable service.

On conflict suspend from the earliest disputed scope through its
dependent successors. Earlier uses may continue only with current
independently authenticated evidence of the uncontested projection
of the order, **including all stops applicable there**. A common
historical ancestor by itself is insufficient. A dispute about
that projection suspends it too. Missing coverage defers.
Verify the same active grant and stop history against every
known branch at the required cut. A front without independent
coverage of those branches cannot select a convenient one.

| Input | Result for a new effect requiring that right |
| --- | --- |
| Identical replay of an admitted decision | Same decision, no second reservation or activation |
| Valid next grant staged early | Current grant only until the boundary |
| Verified skip or effective stop | Refuse that authorization. Advance past a skip with its evidence. |
| Missing decision for the selected epoch, missing predecessor, stale checkpoint or uncertain time straddling a boundary | Defer without extending the old right. Retry on new evidence within the original deadlines. |
| Invalid signature, wrong scope or inadmissible term | Refuse that input. It cannot displace an independently current valid head. |
| Two authentic conflicting decisions for one position or a fork from an old head | Suspend the disputed scope as above. Neither arrival order nor a larger revision resolves it. |
| Recovery after a fork | Require an independently authorized resolution covering both branches, their consumed rights and the new floor. Keep the disputed epoch closed to new use. |

A proven stop of publication does not by itself withdraw existing
influence. When counting a previously admitted contribution,
validate its grant at admission and its influence at evaluation.
Check the counting mandate and release authority separately at
their own effects. A stop of either bars that operation. A release
requiring a stopped publication right cannot borrow another.
Do not require a live right to submit it again. [P113](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#counting)
and P112 still govern restrictions and corrections.
An active I2 blocks submissions under the old and new grants
in scope. An I3 also withdraws covered contributions. An appeal
cannot reactivate an old slot. Use the independent correction
order for any permitted repair.

## 5. Binding an act {#use}

Use [P015-005](contextual-whisper-authorship.md#p015-005-exact-use-profile)
to select one complete tuple of record kind, content schema, topic
key, disclosure scope and signing use. Check selection against G,
the request and the certificate. Keep the P112 operation
`public-publishing` distinct from the P015 signing use
`publication`. A manifest, audience manifest, correction or
retraction cannot borrow another purpose. DOK-09 must admit each
actual tuple. No Cartesian product of lists is an authorization.

Bind U through ticket commitment, possession, prepared certificate,
covered issuance, preview, signature, submission and admission.
Use existing exact-use and presentation contracts where they bind
these facts. Each role verifies its projection. The eligibility
office does not receive the public certificate, nym, source or
case, and the issuer does not receive the participant. Keep the
grant reference out of subject identity and private replay keys.

- **C0.** Recheck the participant's authority over selection,
  certification readback and authorship, module scope, session
  generation and audience. Changing the certificate, U or candidate
  requires fresh review. A recovered result cannot authorize a new
  signature. Only AD retries an authorized delivery.
- **C1.** The sender checks authority again at emission. Agora
  verifies the exact signed envelope and P081 projection before
  consuming a nonce. The reader independently admits the inventory
  and current status before giving weight. A receipt proves only
  the event it attests. Keep the historical publication time,
  first reception and current admission clocks separate.
  A valid profile grant alone cannot activate a participant's
  certificate. A certificate alone cannot establish source weight.

A changed use under an existing request key refuses. A lost reply
resumes only the original durable outcome within its pickup rights.
Neither a new operator, a new process, a grant digest nor a second
issuer front creates a fresh source, quota or replay namespace.
Keep the existing owner-specific replay keys and lifetimes. A new
epoch creates no exception to a longer-lived one-use fence.

Preserve [one initial issue](contextual-whisper-authorship.md#scope-opening-across-renewal-reset-and-recovery)
per binding. Exhaustion, local deletion or expiry cannot reopen
it. Renewal keeps the source and needs the authorized predecessor.
A replacement continues that binding after withdrawal and lease
drain. A new epoch needs its own credential, nym key, private
scoped entitlement, status and source. No private predecessor
pointer may cross the boundary.

## 6. Lifecycle and time {#time}

**F-10 · Interface to DOK-04.** Use the [P112-001 r3 fixture](../112-nymosium/alpha-baseline.md#clocks).
Ticket and certificate each have at most 300 seconds from their
own issue. In r1 start the ticket clock at its issuance
and charge the certificate from creation of the exact signed result
under the release fence. Its signed issue time must be truthful.
An unsigned reservation has no certificate rights. Later deposit,
consumption, activation, return, retry or restore cannot restart a
clock. This conservative budget is the P015 rule for this family.

Check custody readiness before certificate signing. Obtain
durable deposit evidence before one ordered consumption while
the ticket is live. Before return require status covering the
actual committed result including its slot.
Require proof of inclusion in the covered issuance prefix even
when commit and cut have the same timestamp. A previously empty bit
and a higher round number alone prove nothing. Recheck clearance
before release. Do not recover a lost reply as a second issuance.

Compare an earlier snapshot only as a DOK-04 control. It fails
the r1 coverage test. Accepting a pre-allocation round
would require a separate P112/P015 decision proving coverage of
the exact later allocation and all intervening withdrawals.
Keep this check private to the authorized issuance roles. A public
per-issue status revision would allow observers to link a reset.
Retain P015's common public status floor and require current
coverage of the slot before granting weight.

### A usable interval {#window}

Measure times relative to the admitted clock with explicit error
bounds. Use latest possible completion times and earliest possible
expiries. Charge each uncertainty once.

- Check the path to consumption separately, including qualification,
  route, reservation, preparation, durable receipts and serialization.
  Require consumption strictly before the ticket and dependency
  cutoffs. The spent ticket does not time the subsequent publication.
  Apply the protected return and retrieval deadlines independently.
- Account for administrative cuts separately. An effect using a
  previous cut cannot cross its boundary. If the operation permits
  refreshing a guard, charge acquisition of the next cut and
  revalidate the unchanged use before that effect. Missing coverage
  buys no extra review or lease time.
- Let `ready` be the latest of activation, verified status covering
  this issuance, actual return and availability of the exact preview.
  Let `end` be the earliest applicable exclusive limit on the next
  effect, including certificate, grant, epoch, mandate, attestation,
  status, session and route. Require
  `ready + review + sign + delivery + margin < end` for direct use.
  Margin covers only uncertainty and costs still outstanding.
  Check moving proof deadlines from the actual signing instant too.
- Before a ticket, show the participant the content, uses,
  audience and consequences locally.
  Reserve an honest review after the certificate arrives. A slow
  decision never signs automatically. Recheck the real remaining
  interval and consent at effect time. On expiry preserve the
  draft and obtain a fresh decision for a changed result.
  The review budget guarantees an opportunity. It imposes no
  minimum wait on someone ready to decide sooner.
- With [witnessed deferred intake](contextual-whisper-authorship.md#two-clock-sqlite-deferred-admission)
  apply publication checks at authenticated T0 and the separately
  admitted decision and commit checks at T1. Keep T0 ≤ decision ≤
  T1 < epoch end and the applicable five-second commit budget.
  Check the receipt-key window against collection freshness.
  Never import a longer historical receipt window by default.
  T0 cannot refresh status or make a later epoch eligible.
- For each epoch enumerate scheduled cuts that actually cover
  issuance. The first and last usable rounds are the minimum and
  maximum of the rounds passing **all** gates above. An empty set
  means unavailable. A final closure proves history only. With
  aligned 300 s cuts, an opening cut preceding any issue in
  the new epoch and no early issue, the first possible cut is
  start + 300 and the last is end − 300. Either can still fail on costs.
  Preloading a grant does not authorize an early issue.

For signed preparation under the five-minute ceiling, let
d be time to durable issue, w the wait to its first covering cut,
and r the time from cut to readiness including activation. With
no earlier limit, require the following inequality.

`d + w + r + review + sign + delivery + margin < 300`

This bound also applies to renewal. In particular a 300 s wait
alone cannot fit. A schedule with a 300 s period cannot promise
useful service at every phase. DOK-04 must test bounded admission
windows before issuing a ticket, including late or empty rounds.
A lost opportunity never justifies a second initial issue.
Reconcile the reservation and require an independently authorized
path for any fresh ticket. Never backdate, add a special round
or reduce the time reserved for a human.

For a proposed replacement require both quota and capacity
reservations before withdrawing S. Obtain a conservative upper
bound `drain_by` on acknowledged withdrawal and the end of all
old collection leases, including clock error. From that bound
budget fresh qualification, a new ticket, its redemption and
the entire usable path above. Require
`drain_by + stage_two_cost + margin < replace_until ≤ epoch_end`,
with reservations valid through the wait and completion within
the P112 class L limits. The estimate cannot authorize activation.
Prove actual drain against the last status that can carry S, even
after renewal or restore. Following [P015's quarantine](contextual-whisper-authorship.md#source-profile-and-ordering),
let Lend be the greatest exclusive old collection expiry and σ the
permitted certificate skew. Require signed activation no earlier
than Lend + σ. Check both the authenticated publication time and
actual local reception against activation with that tolerance.
Neither can precede Lend. Never add skew to the old lease.
Recheck both reservations, custody readiness, the source head
and time before withdrawal and again before activating a
successor. Use the same reserved units through both stages.
Unknown cost or insufficient time blocks replacement before
withdrawal. Standalone withdrawal remains available without a
successor ticket or issuance quota, including after key loss.
DOK-06/07 own the exact charging and recovery rules.

**Symbolic example, hypothetical seconds.** Issue a ticket at 210
(expiry 510), prepare the signed certificate at 240 (expiry 540),
finish deposit and commit at 270. Publish covering status at 300.
Activation, return and final preview are complete by 335. Assume
all other limits admit the path and one final margin of 10.
Review 90, sign 5 and handoff 30 leave
`540 − (335 + 90 + 5 + 30 + 10) = 70` seconds. Missing that round
moves hypothetical readiness to 635 and the margin to −230.
Stop the attempt. The expired result cannot be returned for use.
These numbers demonstrate arithmetic only.

### Withdrawal and age {#freshness}

From the authoritative restriction commit require effective
withdrawal **or local suspension** everywhere by 900 seconds.
For each consumer prove either delivery and application within
the bound or a local cutoff no later than the last proved complete
instruction horizon plus 900 seconds, shortened by clock uncertainty
and any earlier lease. Apply a known exclusion immediately. A
re-signed snapshot without newer coverage never advances the horizon.
Do not start this clock at notification. Measure delivery, local
suspension and eventual correction separately. No fresh evidence
means no resumption. Never grant new activity from a closing proof.

For independent 300 s rounds of instructions and status, one
missed round can use all 900 s before propagation. Overlap waits
only with a proved order. Test zero, one and two losses and both
clock extremes. DOK-05 must handle an instruction arriving after
private withdrawal joins expire. If completeness cannot be proved,
keep closure unresolved. Do not extend private retention class L to recover it.

**Observed at Node `1e42bfea5`.** The pure
`whisper-core/src/case/adc.rs::threshold_met` permits age ≤ 300.
`LocalAdcCounter::source_window` and the guarded observation in
`whisper-intake/src/adc.rs` require time strictly before the
earliest end, including status issue + 300. The owner also bounds
the proposal in `whisper-case-service/src/authority/adc.rs`.

**Decision for the new path.** These predicates answer
different questions. Passing the point-in-time age test is necessary.
At proposal and again at acceptance require a live half-open
evidence interval for that effect. At commit use the fresh guard,
not the expired snapshot from proposal. At equality the interval is
empty even if the status signature still verifies. Defer for fresh
evidence within consent, never report a low count from missing
coverage. Treating the pure test as sufficient for a fresh commit would
violate this contract.

## 7. Consumers and evidence {#consumers}

### F-06. Deliberate joining {#relations}

Keep [P013-DFR-004](../013-whisper-social-signal-exchange/contextual-grouping-and-joining.md#b-public-relation-and-private-proposal).
Require a locally admitted public target under the same applicable
profile, C and epoch. Check again at signing and independently at
admission. A missing target permits only the existing bounded
evidence-change retry. A proven cross-epoch target is ineligible.
Without the target at the authoring host do not sign. A fresh
target in the new epoch can support a new relation.
Keep earlier admitted edges readable under retention. Neither an
edge nor an old replay supplies an additional source.

### F-07. Independent counting in a continuing case {#counting}

P013 owns [the counting rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#counting-rule)
and the [ADC-015 amendment](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting).
Split the current `LocalAdcCounter` responsibilities as follows.

1. Reopen the registration against its **original** profile,
   admission proof, epoch e0, source S, pinned grouping and consent.
   Keep the original anchor immutable. Resolve the effective
   condition and authorities in case order. The counting audience
   selects one inventory. The release audience selects one
   authorized recipient scope and slot. Bind them separately even
   when equal. They may differ with explicit authorization of both.
   Never combine inventories or infer permission to disclose from
   visibility for counting.
2. Select the epoch of evaluation and prove the same admitted P
   and C from both inputs. Check the original window and its
   narrowing. An intervening authorized skip consumes calendar
   time. It contributes no sources and cannot stretch the window.
3. Independently verify authority to count, this epoch's local
   P091 pin, complete inventory and fresh status. Verify G for each
   contribution at its admission. A later stop on submissions alone
   cannot erase an admitted contribution. Use the actual profile
   of this inventory for opening, paging, sealing and guarding it.
   Today `for_source` checks the anchor against one profile and
   the same profile serves `begin` and proof validation. Keep the
   first check on the historical side. Never satisfy the second
   by passing the historical profile unconditionally.
4. Reuse `evaluate_epoch_sources` in `whisper-core/src/contextual.rs`
   for one verified scope. Validate each contribution's admission,
   status slot and current influence. Deduplicate surviving source
   references. Keep competing views, audiences and epochs separate.
   Preserve the full set V. Check the [one-source assurance](#replacement)
   and compare the size of V with N + 1 in every epoch. Keep the
   original-epoch subtraction in `count_for_disclosure` confined to
   the legacy method. Never fake another epoch to change `threshold_met`.
   Reject bad records. Defer on incomplete membership or conflicting
   status.
5. Keep two bindings separate in this family.

    - **Trigger and consent.** Bind the original, ordered condition
      head and effective terms (including N and mode), authorities,
      both audiences, P, C, e, the contributions' admission grant G,
      method version and exact membership commitment. Reuse
      `membership_commitment` over all selected contribution records
      with their certificate and admission evidence. Neither equal
      source totals nor equal source sets establish this equality.
      A changed binding requires a new proposal and any required
      confirmation. Never substitute another epoch.
    - **Current guard.** At proposal and again at actual commit
      take a consistent inventory revision, current status head,
      evidence bounds, one-source assurance and applicable authority
      cuts. Recompute membership and apply the method on that view.
      Serialize the guard with case acceptance. On a race reacquire
      and recheck before any effect. Keep evidence only
      within each role's admitted view and lifetime. A change of
      revision, status or observation time alone need not replace
      an unchanged trigger if it still qualifies. Never extend a
      trigger, confirmation or other independent deadline on refresh.
      If no longer eligible do not commit. An already accepted
      release replays exactly without recounting.

In the existing implementation `proposal_window` caps validity
at the original observation's deadline. In the new family give
the signed trigger its own explicit end within the condition
and attestation limits. Apply the shorter status lease to each
guard. Confirmation binds the exact signed trigger. Replace
only the guard evidence on refresh. Never renew a signed trigger
in place or detach a legacy confirmation from its attestation.

**Calendar for r1.** At registration require an integer
`1 ≤ h ≤ 13` and derive the exclusive outer counting end
`W = start(e0 + h)`. Evaluate only after registration. In e0
include still-effective reports admitted earlier in that same
epoch, even before the original. Require the initial
`window_end = W` and `W ≤ release_end`. Check the signed
absolute bounds against the admitted calendar. Require an
unambiguous derivation of any omitted representation from the
signed inputs. Use checked instants. The
[original v1 carrier](../../../schemas/whisper-embargo-original.v1.schema.json)
does not by itself prove this relationship.

An accepted narrowing may move either end earlier, including into
an epoch. Keep `window_end ≤ release_end`, intersect with all prior
limits and never round up or restart h. Require
`e0 ≤ e < e0 + h` and actual commitment strictly before both
effective ends. A cutoff in the past closes new commits. Retain
ordered withdrawal and accepted slots. Separately enforce ADC-005
handoff, reply and settlement budgets. For its default policy,
`release_end + 900 ≤ case/not-after` and handoff needs at least
60 seconds after a fresh commit. A longer release deadline cannot
authorize counting past W.

Before offering h show the actual last dates. Require retention of
each necessary proof, case authority and custody through its own
required horizon. Demonstrate a feasible commit in every offered
epoch under stated healthy inputs with aligned grants, including
the last. Mark known skips as unavailable. Never substitute a
later epoch for a skip. Consent does not guarantee future grants,
continuous service or a quorum of reports. Thirteen daily
epochs in the r3 exercise cover a different interval from
thirteen seven-day epochs in the older example.

### F-08. Replacement of the author's source {#replacement}

**Legacy counterexample.** In e0 excluding the original S is
sufficient **while S is counted** and the one-effective-source
invariant holds. If S disappears, the counter cannot infer that
the author is absent. In particular S2 alone can pass the legacy
exact exclusion at N = 1. This is a counterexample to the stronger
promise of another contributor, even though no sources overlap.

Apply [P013-ADC-015](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting) to new conditions
in this family. Bind the complete rule at registration. Require
positive N and a representable N + 1, including on amendment.

**Mandatory one-source assurance.** Reuse the
DOK-05/P081-022 signed status head. Require its logical P015 issuer
under the issuance mandate to attest `proven`, `unknown` or
`violated` for the federation, P and e at each status cut. Cover
all cohorts of that scope. Only `proven` attests that each
recognized holder can have at most one effective source **per C**.
Bind the exact covered slot domain, cut and ordered status
revision in the same signed payload. Publish no occupancy list.
Require the eligibility authority's assured one-entitlement input, one
order across fronts and complete admission, renewal, withdrawal,
drain and activation evidence through that cut. Fence successors
until every older view that could still count the prior source
has drained. A reset or restore cannot drop this obligation.

This is an issuer assertion under explicit trust. The counter
checks signature, mandate, exact coverage, floor and freshness
against the very head used by the guard. Reject substitution.
Unknown, incomplete, missing or stale assurance defers even for
large sets. A demonstrated breach suspends the affected scope
pending independent repair. A lying issuer remains a trust failure.
Test the producer separately against ordered traces. Never infer
uniqueness by comparing opaque references.

**One threshold in every epoch.** Apply `|V| ≥ N + 1` to the whole
set of distinct effective sources in the selected audience, C and
epoch, including e0. The protected original adds no counted report.
A separate eligible report from S or S2 counts under the same slot
and influence checks as any other report. Never subtract S. Do not
test whether the original slot remains reserved for the author or
require a link to S2.

The mandatory assurance bounds the author's weight in V by one.
Meeting the threshold therefore guarantees at least N other
sources. If the author has no counted contribution, the condition
requires N + 1 others.
Show that cost before consent. N is the requested number of
others. Compute the effective minimum once, with checked arithmetic.
A sufficient count still requires every independent release guard.

**Legacy limitation.** Existing private reset can already replace
S independently of this family's introduction. The legacy exact
test can admit S2 alone. Keep its signed rules and expose that
limitation. P013 and P015 own a separate decision on remedies
for live legacy cases. A new C cannot supply their contributions
and a live legacy case alone cannot veto this cutover. The
non-overlap and outstanding-limit checks still apply.

The author is the holder of the recognized entitlement at original
publication. The admitted policy must bound that holder's possible
weight in each selected view by one, including after re-enrolment.
Distinct scoped identifiers alone do not prove this bound. Check
it independently in each epoch without linking holders across them.
A transfer of case control provides no evidence that the new
controller is the original author. This guarantee concerns
other qualified sources within the admitted continuity method.
It cannot establish independent information, distinct physical
people, or truth. It neither identifies nor removes S2 individually.

### F-09. Privacy and scope comparison {#privacy}

Compare the [P112 matrix](../112-nymosium.md#knowledge-matrix),
[combined observations](../112-nymosium.md#view-exceptions) and
[r3 cutoffs](../112-nymosium/alpha-baseline.md#clocks) before B1.
The [decision](#decision) accepts this comparison for design. It grants
no new cell. Check the actual combined views before use.

| Value or observation | Intended role and limit | Admission test |
| --- | --- | --- |
| P, C, e and G binding within exact use | Eligibility and issuer retain only their existing Use/context L views. Public verifier sees the presented use transiently under T. | Publish common policy independently of requests. No issuer view of the participant or eligibility view of the nym. No per-C status requests. |
| Stable C on two public acts | Existing act readers under act scope, V4 timing inference at eligibility | Explicitly test increased ability to recognize the same matter. No case ID, renewal edge, predecessor, private join or source equality across epochs. |
| Epoch-local reservations, slots and withdrawal path | Existing private owners under L, never past final permitted use or epoch end | New scoped entitlement and fresh source each epoch. No derivation from continuity reference. Erase on time even after restore. |
| P091 resolution, original and current counting proof | Local grouping owner and existing P013 holders within their separate grants and deadlines | No new counting-authority access to P112 private fields. No new author indicator, replacement link, disclosure of the private count or new refusal reason. |
| Cohort assurance | Existing status consumers under the same evidence clocks. No retained slot join. | Use fixed cadence and shape even when empty. Compare inference from missing assurance or a cohort incident. No per-holder failure detail. |
| Threshold outcome and time | Counting owner under existing limits. Authorized recipients see the release. | At equal totals and otherwise equal guards require the same eligibility time with or without the author. Check what release reveals about the total to a reader and recipient together in EC08. Require P112 review and P013 notice. |
| Administrative floor and public grant history | Admitted policy consumers under policy evidence retention | No request, subject or case log. Retain only required non-personal ordering evidence. Test joint control, backups, logs and support. |
| Adjudicated acts, corrections, notices and disputes | P113 J and P051 under unchanged R and D, X1/X2 limits | Count findings once on the mandated topic. I2 stops new submissions. I3 also withdraws current influence across covered contexts. Preserve the control topic. |

Public equality of C and known grouping inputs can make a rare
topic recognizable. Compare the extra inference under N17 before
admission. Update the notice and obtain owner review. A new
observation beyond r3, wider permission, new derived identifier
outside its scope, or longer retention requires a successor privacy
decision and matching policy pins before use. Preserve historical
receipts and separate current status without reconstructing erased
withdrawal joins. A challenge or retraction never needs a new right
to publish the original.

## 8. Compatibility and migration {#migration}

**F-05 · Historical boundary.** Dispatch by the authenticated
family before deriving a context or verifying a use. Keep v1–v6
readers, identifiers, signed profile bytes, context preimages,
certificate and status rules, signature purposes and exact replay
semantics for their admitted lifetimes. In particular v2's later
count and a windowed profile's single eligible epoch keep their
own meanings. A matching display label or grouping key is no bridge
between families. Do not recalculate history, translate authority,
copy a reservation or extend a live condition to a new context.

1. **Design.** Admit distinct family and context domains and
   reject unknown, ambiguous or mixed proofs. Bind P and G even
   if a composite profile carries both. Preserve the existing
   P091 pin for each historical profile and epoch. In the new
   family key that local pin by the authenticated policy and epoch
   and check its association with the grant. Keep non-personal
   policy and grant verification inputs available to both readers.
   A missing historical proof yields unavailable history.
2. **Before writing.** DOK-02 owns inner exchange, bootstrap
   policy, signatures, PEX offers and AD delivery identities.
   Require independent positive and refusal vectors, capable
   readers first, version negotiation and bounded recovery of
   in-flight intents. Drain or isolate old writes with their
   original fences. Recover a lost result using only its original
   purpose and authorization. Otherwise stop and reauthorize.
   Rollback cannot re-enable closed writers or reset a spent key.
3. **After cutover.** Qualify actual mixed paths separately.
   Preserve provenance, ordered receipts and the original basis
   for offline verification within retention. No replay can create
   a current admission from historical proof. After private erasure
   never consult a reconstructed issuer or participant linkage.

### Trade-offs {#tradeoffs}

Keeping today's exact profile as C would preserve existing
validators at the price of an unreachable second counting epoch.
Removing the dates from historical digests would break signed
history. A stable policy with independent grants costs an extra
order check and makes equality of the question explicit. The grant
authority must sign a complete cut every g seconds even without
changes. One immutable decision per epoch forgoes mid-epoch grants
after a stop. A proven one-source violation can suspend disclosure
across the entire covered policy and epoch, even in unrelated contexts.

**Cost of binding every selected record.** One source can add
eligible reports without gaining weight. Each new selected record
between proposal and commit makes the trigger stale. In confirm
mode the author must review and confirm again. Repeated changes
can exhaust the window even while the threshold stays met.
Pre-authorization removes the human wait but leaves the race
between proposal and commit.
Measure this cost under the proposed DOK-06 limits. The one-source
invariant alone gives no availability guarantee.

**Rejected alternative.** With positive proof of exclusive S,
the conditional rule could release at N after removing S in e0.
At exactly N counted sources such a release disclosed both that
S was exclusive and that the author was absent from V. Keeping
the choice private did not hide the timing. A fixed N + 1 avoids
that distinction at equal totals and eliminates the extra proof.
It costs one additional source when the author contributes nothing.
It cannot hide all inferences from a threshold crossing.

### Failure modes and mitigations {#failures}

Monitor denied grants, unavailable evidence and exhausted time
separately within the permitted diagnostic views. Treat ambiguous
history as unavailable, proven substitution as refusal and a fork
as a reason to suspend the affected lineage. Reopen on verified
recovery only. A gap does not transfer a reservation to another
epoch. Loss of private evidence after its deadline cannot justify
restoring it. Block any new operation whose proof now depends on it.

## 9. Models and acceptance {#models}

**F-11 · Design obligations for Lean.** Keep separate decisions
over explicit values. For each row show preservation on reachable
steps, one successful trace and a failing trace with the named
guard removed. Replay the same ordered inputs at the indicated
ports. Time is a bounded interval. Include authority and evidence
heads at observation and effect. No proof or runtime result is
claimed here.

| Decision and inputs | Output and invariant | Reachability and counterexample | Replay consumers |
| --- | --- | --- | --- |
| `select_epoch_grant` on P, trust, cut schedule, current complete projection, stops, floor and bounded time | One eligible G, skip, refusal, deferral or suspension. Same trusted prefix gives the same choice. The floor never retreats. | Stage e+1 and switch at the boundary. Drop the floor and restore can revive a stopped grant. EC02–03 | Policy loader, issuer fronts, relay and inventory owner |
| `authorize_epoch_use` on G, C, exact tuple, authority, possession, candidate and current generation | One bound use or no effect. Every signing, emission and admission checks its own rights. Retries reuse one outcome. | Publish once and lose the reply. Drop tuple equality and a grant for another audience passes. EC04 | C0 review and vault, certification, AD, C1 and Agora |
| `select_counting_basis` on original evidence, effective consent, both audiences, admission G, counting authority, inventory, status and scope assurance | One complete set V for one counting audience and epoch under current proven assurance, or no count. Historical and current evidence cannot substitute for each other. | Count in e0+12. Drop epoch equality and two partial inventories appear sufficient. EC05–07 | P013 projection, local counter and independent verifier |
| `evaluate_disclosure_window` on calendar, original, amendments, chosen basis, one-source assurance, trigger, current guard, N, mode, confirmation, release audience, authority, slot and time | Below, unavailable, refused, proposal, one commit or replay. Every fresh commit requires proven uniqueness, at least N + 1 in V, a matching trigger and a live guard in both windows. | Commit at N + 1. Subtract S and eligibility changes at equal totals. Omit the second guard and a narrowed window can still release. EC06–08 | ADC owner, case order, confirmation UI and release reader |
| DOK-04 `plan_release_window` on selected grant, leases, real coverage, route costs, review, losses and clock bounds | Feasible interval or no useful issuance. Every accepted path fits the earliest deadline. | One normal round succeeds. Using nominal cadence after a loss accepts an expired result. EC08 | Ticket office, issuer, participant preview and sender |
| DOK-07 `activate_source_transition` on entitlement scope, current slot, new reservation, quota, status order, recovery and time | Same source on renewal, fenced withdrawal, pending replacement or one successor. Never two effective sources. | Withdraw then activate under proven exclusion. Drop the fence and split readers can count S and S2 together. EC07–08 | Both issuer fronts, status producer and P013 evaluator |

### Implementation recommendations {#reuse}

- Adapt the existing profile parser and grouped preview by family.
  Share checked calendar arithmetic, exact tuple comparison and
  authenticated order validation where the contracts actually
  coincide. Keep grant order, status coverage, case order and
  spending decisions separate. Reuse P081 verification and P091
  retained resolutions. No generic registry or new network
  credential is implied.
- Feed immutable admitted inputs to the P013 evaluator. Separate
  historical opening from current paging and the guarded commit.
  For ADC-015 select the method by authenticated family. Pass
  the full distinct count and requested N. Neither the age of
  the original nor the author's presence selects a threshold.
  Do not map the new method to a legacy label or increment an
  already effective minimum. Test N + 1 exactly in EC06 and EC07.
  Exercise one independent expected-value derivation before
  comparing Node consumers. A shared producer and parser alone
  cannot establish interoperability.
- Use the Whisper branch controls at Node `77760c2bb` in
  `whisper-core/lean-release/AdcBoundaries.lean` and
  `whisper-case-service/tests/support/adc_original/boundaries.rs`
  for comparison. They describe the installed profile mismatch,
  age limits and exact exclusion. An injected distinct source
  models either S2 or another author. These controls establish
  neither an actual reset nor successful cross-epoch operation.
- For each trace pin family, trust and policy revisions, ordinal,
  inputs and previous heads, clock bounds, ordered events, expected
  decisions, counters, visibility and erasure deadlines. Include
  both delivery orders, crash points and independent replay.
  Keep synthetic fixtures apart from protected runtime evidence.
  Qualify positive, refusal and unavailable branches separately.

### Acceptance EC01–EC08 {#acceptance}

Use fresh independent fixtures unless a sequence is specified.
Default to a trusted policy P with one issuer and two fronts,
one admitted topic and rule, two audiences X and Y (default X
for counting and X for release), exact permitted tuples, active
mandates, independent readers and
zero clock error. Use e0 = 1, A = 0 and Δ = 86400 seconds relative
to the fixture origin. Time ends are exclusive. Give each tested
epoch administrative cuts every g = 300 seconds, its own grant,
fresh credentials, admission evidence, inventory, complete status
and distinct local sources. Vary only
the named condition. Assume `proven` one-source assurance and
all required current heads unless varied. A refusal creates no
fresh effect. A deferral also requires a reason and a bounded
way to obtain fresh evidence.

| ID | Input, operation and required observations | Replay map (informative) |
| --- | --- | --- |
| EC01 | Two independent resolvers reorder unrelated terms and translate a label. Same approved descriptor yields the same `gk1` and C. Change one normalized grouping field and expect another C. Replay each row of the [change matrix](#changes), including a counterfeit definition with matching replacement vectors. Refuse it under the old pin. Tighten an allowed first-emission limit from 300 to 240 in G2 and preserve C. Change when the collection clock starts and require new P and C. Switch intake T0 to commit T1 or replace the drain semantics and require new P and C. Read each old signed family unchanged and refuse a mixed-family use. | DFR-001, ADC-002, WA11, WB01/09, N01/16 |
| EC02 | Stage G2 while G1 is active. Without restart select G1 at 86399 and G2 at 86400 and 86401. With clock bounds `[86399, 86400]` defer. Run both [late grant cases](#grant-orders) without backdating. In a separate run sign a skip for e = 2. Refuse use there and allow G3 at 172800. Remove the skip proof and defer G3. | WB05/10, WC11, N06 |
| EC03 | Race identical G2 on both fronts, then incompatible signed G2 in both orders. Expect one installation or suspension respectively. Refuse a shifted interval. Run the [fork and stop orders](#grant-orders). Handover without the floor defers. A new operator cannot refill quotas. | WB01/02/04/05, WC04/06, N04/06/10/11 |
| EC04 | Issue for one tuple, lose the reply after durable consumption, retry on the other front and restart. Recover at most that result with one charge. Vary grant, use, role, certificate, audience and session independently before each effect. Refuse substitution and require fresh preview on change. Reject a mixed offer, old signing purpose or alias of a spent request after migration. | WA02–06/10, WB03/04/09, WC01/03/06/10, N02–04 |
| EC05 | Admit a target and an edge in e0. In e0+1 keep C and replay the old edge historically. Refuse a new edge to the old target. Withhold the fresh target locally and refuse signing. Restore it locally and sign. Withhold it only at the destination and expect unresolved. Admit the target there, then retry the exact edge before its deadline. Admit once. No edge increases the count on its own. | DFR-004, ADC-006, WB09, WC01/02/06 |
| EC06 | Run the [thirteen-epoch vector](#thirteen) and both guard orders. Preserve confirmations only on matching triggers with a fresh qualifying basis. Vary each audience independently. Replay an accepted receipt without reopening a slot. | ADC-004/005/015, WB09, WC02/05/11 |
| EC07 | Run the [replacement vector](#author-vector) including simultaneous renewal, failed second stage and lost response. Verify both readers, both counters and the owner's explanation. Require proof of the one-source invariant before a positive result. | ADC-004/015, WA04, WB04–06/09/10, WC02/05/11, N04/06/09 |
| EC08 | Run the [clock and privacy vectors](#boundary-vectors) under loss, disconnection, restore and ordinary handover. Record useful intervals or no service, each role's actual view and the last time influence remains usable. Compare eligibility times at equal totals with and without the author. | ADC-015, WA02–05/09, WB03/05–08/10/11, WC04/05/07–11, N02/06/09/11/14/16/17 |

#### Late grants, forks and stops {#grant-orders}

In both late cases select G1 at 86399 with current evidence for
the uncontested G1 projection, including stops. At 86400 the
selecting front lacks the G2 artifact. Defer without extending G1.

- Order G2 at 86000 and include it in cut 86400. Deliver G2 and
  that cut at 86410. Revalidate and allow a fresh use at 86410.
- Order G2 at 86405, after cut 86400. Deliver it at 86410 with
  that cut. Defer at 86410 and 86699. Allow a fresh use at 86700
  on receipt of cut 86700 covering G2. Without that cut defer.

Run the following conflicts and stops separately.

- Deliver conflicting G2 decisions at 86000. Suspend G2 and its
  successors. With an independently current uncontested G1 order
  at cuts 85800 and 86100, allow G1 through 86399. Refuse to
  activate either G2 at 86400. Dispute a G1 stop too and suspend
  G1 immediately. With just a missing cut at 86100 defer G1.
- Separately stage G3. Order a G2 publication stop at 86500.
  The signed cut at 86400 permits G2 at 86510 and 86699.
  At 86700 and 86701 refuse new submissions and renewal with
  the covering stop. Withhold cut 86700 and defer instead.
  Defer with time bounds `[86699, 86700]` pending resolution.
  Restore both fronts from 86499 at 86701. Neither can act on
  cut 86400. Reacquire the independent head and enforce the stop.
  Select G3 at 172800 on complete evidence.
- Order the stop just **after** cut 86700 instead. It takes effect
  at 87000. In both orders an independently effective restriction
  at 86510 must already prevent the prohibited action at 86510.

#### Thirteen epochs {#thirteen}

Use confirm mode with fresh confirmation, N = 2, h = 13,
`window_end = 1123200`, `release_end = 1126800` and case end
1127700. Each positive run starts with an unused slot. Observe
at start + 1200, commit at start + 1230 with complete status
issued at observation and all other proofs current. Request at
commit − 5 with TTL 185, giving a handoff deadline at commit + 120
and reply validity through commit + 180. Retain the original
case inputs throughout, without keeping live P112 joins past
cutoff. Where consent fails first, inject the other valid inputs
into the comparison only. Do not solicit confirmation or create
a proposal after the window. Require three distinct effective
sources in one counting audience in every eligible epoch. Supply
current `proven` assurance and no author-specific proof.

| Epoch | Effective inputs | Expected single-epoch result |
| --- | --- | --- |
| e0 | A separate eligible report from S plus two others, one admitted before the protected original | Eligible with three. Count S once. Only the separate legacy control removes S and compares the remaining two with N. |
| e0+1 | Two others, author absent, then three in a separate run | Below with two despite e0. Eligible with three. |
| e0+2 through e0+11 | Three fresh sources in each independent run | One reachable commitment in each run. Skipping an intervening epoch never carries weight. |
| e0+12 | Three valid sources, observation 1038000 and commit 1038030 | Eligible under the last independent grant. |
| e0+13 | Three valid sources, observation 1124400 and attempted commit 1124430 | Refuse solely for the counting window. The release deadline, grant, status, sources, confirmation and handoff budget still suffice. |

Check h = 0, h = 14 and inconsistent initial end as refusals.
Use a synthetic maximum representable count of 10. Refuse N = 0
and N = 10 under the new rule. With N = 9 and ten distinct sources
the count suffices. Repeat at the actual bound when B1 fixes it.
Replay accepted v1 evidence according to its original method.
At W − 1 use three e0+12 sources with status from W − 300
and the same handoff budget. With zero clock error and the guard
still live, allow the commitment at age 299. At W the
next grant cannot extend consent. A release-only narrowing to
W + 30 bars the earlier W − 1 commit for lack of handoff time.
Check that a later amendment cannot widen either bound.

Narrow only `window_end` to 1038030 before observation. Keep
`release_end = 1126800`. A fresh commitment at 1038029 succeeds,
one at 1038030 fails. In a separate run narrow both ends to
1038030. Refuse at 1038029 too, with only one second left for
handoff. Refuse a release end earlier than the counting end.
Return to the window-only change. Separately prepare
under the original terms at 1038000. Race the same narrowing
against commitment at 1038030 in the case order. With narrowing
first reject the stale proposal. With commitment first preserve
the receipt. If order cannot be proved, defer and reconcile the
slot before retrying.

In another run propose at 86390 and try to commit at 86400.
Give both epochs three effective sources. Reject the old basis
even if its status passes the age test. Require a fresh proposal
and confirmation in e0+1. For a signed skip there, refuse new
publication and count no carried weight. For missing history,
defer without asserting a negative threshold result.

**Further EC06 controls.**

- Use three eligible reports in e0 and propose at 1290 on status
  1200. Set the signed trigger end to 1800. Refresh at 1500
  with a new status and inventory revision but unchanged
  membership. Confirm that trigger at 1600 and commit once at
  1610 on fresh evidence. Without refresh defer commitment.
  Repeat with confirmation at 1490, before the refresh. Keep
  that confirmation in force through 1610. Change just one
  contributing record under the same source instead. Require a
  new proposal and confirmation even with identical totals.
  Set the trigger end to 1610 instead and refuse at equality
  even on unchanged membership.
- In e0 start with one eligible record each from B, D and J.
  Schedule attempts only at t = 1200, 1500 and 1800 with fresh
  status at each t. For the first two, propose at t and confirm
  at t + 20. At t + 28 admit a distinct eligible report from B
  into the same inventory before the commit guard at t + 30.
  Keep all earlier records effective and all other guards valid.
  The record count rises from three to four to five. V stays
  {B, D, J}. Both confirmations fail to authorize the changed
  membership. Expect no slot consumption or handoff. At 1800
  propose on all five records, confirm at 1820 and commit once
  at 1830 with no further change. In a separate run narrow only
  `window_end` to 1800 before the first proposal. With the same
  two additions expect no release by expiry and no proposal at
  1800. Repeat both runs in `pre-authorized` mode without the
  confirmation step. Stale proposals still fail. As a control in
  confirm mode, replay the identical B record at 1228 instead of
  adding one.
  The first confirmation remains valid and the slot commits at 1230.
- Admit three reports in G2 before 86500. Apply the publication
  stop at cut 86700. With current influence, separate counting
  and release mandates and an unaffected release path, observe at
  87600 and commit at 87630. Stop counting alone and no proposal
  issues. Stop disclosure alone after proposal and refuse commit.
  Remove one contribution by I3 before observation and expect
  below. No fresh intake under the stopped G2 succeeds.
- In e0+1 authorize counting X and release Y. Use three distinct
  non-author sources B, D and J local to this epoch. With X = {B, D, J}
  and Y empty, commit once to Y. A second route to Y reuses its slot.
  Refuse each unauthorized substitution of X for release or Y for
  counting. Separately set X = {B, D} and Y = {J}. Only X counts.
  Two sources fall short of three. No proposal or release follows.
  Repeat in e0 with fresh local sources. X = {S, B} with Y = {D}
  and X = {B, D} with Y = {S} both fall short. In the second case
  S contributes only in Y. Add J to X in separate runs. Each now
  reaches three and permits one commitment to Y. Use no other
  change of inputs and never move a report between audiences.

#### Author and replacement {#author-vector}

Set N = 1 in e0. The signed protected original S alone adds
nothing to V. B and D represent distinct qualified others.
Exercise these rows independently on both counters.

| V | One-source assurance | Expected |
| --- | --- | --- |
| {S} | proven | Below. The author's separate report counts once. |
| {B} | proven | Below, even if the original slot remains reserved for S. |
| {S2} after drain | proven | Below. Replacement cannot satisfy the condition alone. |
| {S, B} | proven | Eligible with two. Do not remove S. |
| {S2, B} after drain | proven | Eligible with two. No succession lookup. |
| {B, D} | proven | Eligible with two, even without the author. |
| {B, D} | unknown, incomplete, absent or stale | Defer without a threshold answer. |
| {B, D} | violated | Suspend even with two distinct references. |
| {B, D} | valid for another policy, epoch or head | Refuse substitution. |

With no author report, compare a live original reservation with a
withdrawn one in separate histories. Keep the eligible records and
all other guards fixed. In each history {B} falls short
and {B, D} permits a proposal. Supply no author-specific evidence
to the counter. Repeat with fresh sources in e0+1. One is below
and two suffice there too.

On {B, D} withdraw only the uncounted S between confirmation and
commitment. Refresh status with the same eligible records and
`proven` assurance. The same confirmation still permits one commit.
Instead lose that assurance at commitment and defer. Repeat with
`violated` and suspend. No extra reports can repair either result.

Confirm a proposal on {S, B}. Replace S before commitment and
rebuild on {S2, B}. Both sets qualify. Require a new trigger
and confirmation. Refuse both v1 method labels on the new proof,
including `later-epoch-conservative` in a later epoch. Reject any
attempt to select the discarded conditional method.
Separately exercise private reset in the old family. Given the
same-epoch legacy basis {S2}, exact exclusion of S admits at
N = 1 even before migration. Record the limitation and retain
the historical receipt. Reject a contribution from the new C
in that old case. With non-overlap proved, the mere existence
of a live legacy case does not bar a distinct new scope.

For the symbolic path set `drain_by = 600`. Start stage two
at 600 using the [example](#window) shifted by 600, with both
reservations live and the old leases drained. The budget
ends at 1070. Test
`replace_until` at 1069, 1070 and 1071. Only the last permits
starting the replacement. Before withdrawal, refuse each failed
reservation separately and leave S intact. Once withdrawn, try
to activate with the old ticket, a stale collection lease, a
lapsed reservation and at the exclusive cutoff. None can activate.
Never extend the wait across an epoch.

Isolate the collection boundary with Lend = 600 and σ = 5.
Refuse activation set to 604. At 605 test (publication, receipt)
of (599, 600), (600, 599) and (600, 600). Only the last clears
this fence. Exercise both clocks even when the candidate arrived
early. This control alone grants no right to publish.

Race renewal of S with replacement through the other front. If
renewal wins, revalidate withdrawal against the new head. Once
withdrawal wins, old renewal cannot revive S. Crash after withdrawal
and before activation. A refused second stage leaves no effective
source. Lost success restores only the authorized result. Never
count {S, S2} as two under the guarantee. Seed an overlap in the
producer trace and reject that trace even when the counter cannot
detect it. Test independent self-withdrawal without a successor.

#### Clocks, effects and views {#boundary-vectors}

- Repeat the [hypothetical path](#window) in both epochs. Shift
  all times by 85800 within e0 to use cut 86100 and retain the
  70 s margin. Shift by 86100 and the required cut is too late.
  After one or two missed cuts expect no usable result on this
  attempt. In a separate run commit just after the scheduled
  cutoff with no other changes. The next cut comes after lease
  expiry. A commit labelled 300 qualifies for cut 300 only with
  proved ordering before the cut. In the opposite order, or with
  unknown ordering, it cannot use that round.
  Widen clock bounds by the remaining slack and defer
  at equality. A status covering only the previous issue refuses
  activation even with a favorable clock.
- Repeat the [administrative cut checks](#grant-orders) with
  status current throughout. Then hold the grant cut current but
  omit issuance coverage. Neither head substitutes for the other.
- At ages 299, 300 and 301, use an otherwise valid synthetic
  status with a separate expiry at age 400 to isolate the age
  test. Expect true, true, false for age alone and a usable guard
  only at 299. Separately set expiry to 299 and require no fresh
  commit there. The synthetic longer validity grants no extension.
- With last complete coverage at 0, restriction just after 0
  and no updates, stop locally by 900 even offline, earlier on
  lease expiry or clock error. Isolate the outer limit with all
  other guards open. At 899 the limit alone permits use, at
  900 and 901 it requires suspension. The ADC guard above can
  close earlier. In separate runs apply I2 and I3 to one source
  at 600 with current status and its prior admission intact.
  Both deny a new submission, including delayed delivery. I2
  preserves that source's prior weight. I3 removes it immediately
  on application. Check the same restriction across a grant change
  and replay an ordered correction. A stale copy or expired
  evidence cannot resume weight. Leave the unrelated topic alone.
- Commit a withdrawal at 86399. Deliver its instruction only
  after erasing epoch-local joins at 86400. Until the applied
  instruction horizon covers the boundary, accept no final
  status. Recover a complete authorized result with the correct
  exclusion or report unresolved closure. Refuse a premature
  final, a conflicting final and any later attempt to append
  weight to the closed epoch. A complete new epoch can proceed
  only if outstanding restrictions are independently enforced.
- In e0 compare two histories for each N. At 1200 use {B} and
  {S} for N = 1, then in separate runs {B, D} and {S, B} for
  N = 2. At 1500 include another distinct source J in each
  inventory. Start each history with an unused slot and hold
  all other guards, including `proven` assurance, fixed and valid.
  Observe both opportunities with fresh evidence. Follow the EC06
  handoff budget and commit 30 seconds after the first eligible
  observation. In both histories expect no proposal at 1200, a
  proposal at 1500 and one commitment at 1530. Test `pre-authorized`
  and confirm modes separately, with timely confirmation in the
  latter. Match delivery delays. Different records still require
  their own triggers. No earlier release, author-specific query,
  membership flag or successor linkage is allowed.
- As a negative control only, inject the rejected conditional
  calculation with exclusive S in the fixture. Detect the earlier
  proposal at 1200 and commitment at 1230 only when S is absent
  from V. With S present expect 1500 and 1530. This calculation
  must never be selectable in ADC-015.
  With the fixed method compare the combined view of a reader
  who knows totals and a recipient who sees release. Vary totals
  across the threshold separately. A timely release can still
  reveal that enough sources counted. Silence alone does not
  establish why a release was delayed.
- At N = 1 with {B, D} change only the scope assurance from
  `proven` to `unknown`, then to `violated` in a separate run.
  Expect deferral and suspension respectively. Check fixed cadence
  and size and assess what a rare cohort reveals through the
  scope-wide result. Withhold adoption if the existing permissions
  do not cover the observations.
- Replay N17 for two known contexts and again for the same rare C
  in consecutive epochs. Compare one and two reservations, an
  unused reservation, normal silence, renewal and urgent exclusion.
  Observe eligibility joined with public acts, issuer separately,
  readers, relays and permitted coalitions. Expect common scheduled
  traffic, including empty and final rounds. Test ordinary readers
  with and without a private reservation. Status traffic must
  disclose neither a new context nor its occupancy. Require no
  new identifier linking holders across epochs.
  Exercise the nominally separate fronts under shared control.
  Both share issuer data and serialization. Neither may act as
  a second independent issuer or as eligibility.
  With one reservation and one public author in the known
  context, eligibility can infer a singleton under V4. With two
  plausible reservers and no other distinguishing information
  retain both candidates. Do not equate unused tickets with acts.
  Measure timing inference even with no publication. Reject an
  extra link, a case-specific fetch or retention past cutoff.
  Recheck after restore and verify protected remedies during outage.

### Evidence and handoff {#handoff}

Keep historical qualification within its original pins. Preserve
unchanged grouping, single-window relation and v2 ADC results as
controls. Requalify each affected boundary against EC01–08:

- Repeat changed session, preview, signing, migration, delivery
  and recovery paths, including refusal before enqueue and resume.
- At B exercise both issuer fronts, issuance, authorization cuts,
  status, loss, handover, renewal, joining and ADC on SQLite and
  Synapse, both Withheld and Held under obligation. Require native
  Linux x86-64 preflight for Synapse. Record unavailable cells as
  not run.
- At C replay actual two-way traffic with independent consumers.
  Cover epoch change, withdrawal, restore, ambiguous outcomes,
  privacy and expiry, including the C3 sequence 1, 1, 1, 2, 1, 1.
  A later epoch alone does not qualify the entire window.

Qualify new ADC execution separately from the publishing subset.
Other Alpha gates still apply. The replay map locates related
tests. Before each run pin the actual plan version and test
identities, map the obligations above to them and resolve gaps.
Renumbering cannot remove an obligation.

## 10. Joint design decision for revision 1 {#decision}

**2027-01-01. Frozen for design.** P015 owns publication context
continuity. P013 owns the [ADC-015 counting rule](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting).
The project owner accepted both rules and the
[P112 privacy comparison](#privacy) at the common candidate
`d41bc48b832adc7b0f82c4927383e722f9061fee`.

**Decision.** Preserve C across independently authorized epochs
under one stable policy. A new epoch needs its own grant and
evidence. Relations stay within one epoch. A continuing case
retains its original evidence and consent. Count one authorized
inventory at a time. In the new family require proven one-source
assurance and N + 1 distinct effective sources in every eligible
epoch, including e0. The [trade-offs](#tradeoffs) include an extra
source when the author is absent. A change to the selected records
requires a fresh proposal and, in confirm mode, fresh confirmation.

**Frozen scope.** Sections 2–8, the model contracts and reachable
counterexamples of section 9, EC01–EC08 with their detailed vectors
and [local replay obligations](#handoff), and P013's entire
[epoch-counting amendment](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting)
form one revision. Section 1 records motivation. Implementation
recommendations, local file and function names, tracker state,
cost estimates beyond the test inputs, the external implementation
plan, replay map labels including WA/WB/WC, open questions and next
actions stay outside the freeze.

**Privacy disposition.** The design accepts that stable C can
identify the same matter across epochs, that the scope-wide
assurance result may be revealing in a small cohort and that a
release can disclose a threshold crossing. At equal totals and
otherwise equal guards the presence of the author alone must
not change eligibility time. Require the notice before consent.
EC07–08 and N17 must still check the actual observations against
P112-001 r3. Withhold an incompatible deployment. No additional
access, retention or link between successive sources is authorized.

**Inputs.** The common candidate pins the synchronized documents
against Orbidocs `6aad56aba3c6b48b30525b7003ef6853a9f287df`.
P112-001 r3, P113-001 r4, P051-022 r3 and P076-048 r1 retain their
frozen limits. Preserve P015-003/005, P013-DFR-004 and
P013-ADC-004/005 evidence within its original scope. The integration
notes for P024, P035/036/041, P081, P091, P098, P112, P113 and
S001/008/010/011/023/026 describe the new family. P046 retains
ownership of routing. Node `1e42bfea5` supplies implementation
observations only.

**Change rule.** Reopen for any change of identity inputs, grant
order, trust or clock rules, authorized uses, observations,
retention, author guarantee, vectors or required results. Changing
the semantics requires a successor revision and review of each
affected upstream freeze. Date compatible editorial notes. Keep
completed runs pinned to their original inputs.

**Consequences.** B1a can use the context and counting contracts.
The clock examples assume feasible custody, return and receipt
budgets. The P112 comparison leaves the independent checks of
actual controls and evidence in place. DOK-02–09 retain their own decisions and evidence.
P015-012 stays `in-progress` and P013-ADC-015 stays `todo` for
execution. No further owner approval, independent operational
review, write authorization, migration or qualification follows.

### Open questions {#open}

Can a signed current grant head be obtained within the clock
budget without revealing demand? Can a final complete withdrawal
view be proved after L erasure? Can DOK-05/07 establish and
maintain the required one-source assurance across both fronts?
Do the observed cohort results and threshold inferences in the
implementation stay within the accepted comparison and notice?
Return unresolved cases to the named owners before relying on
those assumptions.

### Next actions {#next}

| Track | Required result and order |
| --- | --- |
| DOK-02 | Fix private format identity and migration separately from permission to write and WB09. |
| DOK-03 | Price independently controlled redemption, return, renewal and public cohort routes, including retries, queue and resume refusals. |
| DOK-04 | Measure reservation to consumption, preparation to durable issue, first covered round, activation and return, preview, review, signature and intake, including renewal and replacement. Pin load, propagation, losses and clock bounds. Use DOK-02/03 costs before finalizing cadence. |
| DOK-05 | Bind issuance, instructions, closure, each admitted slot, current weight and signed scope assurance. Decide recovery from missed rounds and correction after cutoff. |
| DOK-06 | Pin subject and possible context budgets, unit, horizon, double-front serialization, capacity and fair reservation before relying on availability. Replay the repeated additions in EC06 and report how often the author must confirm again and whether a commit fits. |
| DOK-07 | Prove effective exclusion before successor activation, including stale readers. Preserve the one-source invariant without identifying successors to the counter. Budget both stages before starting replacement. Retain independent withdrawal when too late. |
| DOK-08 | Establish custody readiness before signature, durable deposit and protected return. Require independent isolation and recovery evidence separately. |
| DOK-09 | Approve exact C0/C1 publication, correction and retraction tuples, ownership and projection before B1. |

Have P015 and P013 independently derive EC01–08, including
the refusal controls. At B1a apply the frozen scope and grant
order. Resolve usable intervals, reservation and withdrawal with
the remaining owners. At B1 fix the
canonical encoding, bounded proof sizes, purpose separation and
interoperability vectors after the required independent reviews.
Do not make the decision depend on the very runtime it enables.

P015-014 supplies issuer vectors after P112-003 and before P112-005.
Its design inputs under DOK-04/05 precede shared formats. Review
the common assumptions and negative traces before B1. If no useful
path fits the admitted bounds, withhold that profile and return
the incompatible assumptions to their owners. A change to a frozen
limit requires its own revision.
