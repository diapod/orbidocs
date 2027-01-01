# P015-017 – Authority for independent release in H

Status: **Review plan revision 1 frozen for design on 2027-01-01. Post-Alpha.**
[Tracker](../015-nym-certificates-and-renewal-baseline.md#applicant-authorship-and-exchange-tracker)
status `todo`. No owner finding or new signing permission.

Based on [ADC-014](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release),
[P015's exact-use rules](../015-nym-certificates-and-renewal-baseline.md#embargo-authorship-scope-tracker)
and the [P112-027 E fixture](../112-nymosium/hidden-use-finite-experiment.md#clock).
The [P035-023 review](../035-agora-topic-addressed-record-relay/independent-release-verification.md)
covers the relay and readers.

## Executive summary

At −100 the author approves a text for two readers if laboratory L
publishes River issue 1. At 453 the author can be offline. P015
must show who can still act, what was already decided and what
can stop a new commitment. P013 orders the release. P035 checks
what travels to the readers.

Return two P015 findings independently of P035. First review
the synthetic authorization histories. Later assess the
actual signing and custody paths of a named build before preflight.
Keep live issuance and execution disabled.

## Context and problem

The reference interval is 553 seconds. A preparation Q and an
[issuance lease L](../112-nymosium/alpha-baseline.md#clocks) each
last at most 300 seconds. A grant issued even as late as opening
would expire by 200. Neither the outstanding preparation nor that
grant can be the executor's authority at 453.

The existing P015-005-ADC auxiliary use signs an audience manifest
for an embargo. It cannot authorize a different predicate. The
existing [S026 author-control path](../../60-solutions/026-pseudonym-vault-and-key-roles/026-pseudonym-vault-and-key-roles.md#adc-author-control-signing-component-2026-11-18)
illustrates bounded control of a case. Possession of that key
alone grants no new purpose.

## Review plan, revision 1

### F-01. What survives the opening? {#opening}

Model registration as a completed author act. Verify its exact
authority, status and any required private preparation at that
act. Register the audience-specific authorization only on acceptance
under the [E case rules](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order).
Bind the approved policy, original slot identity, selected mode
and independent bounds on the case and release. A draft, an
unresolved registration or an expired preparation supplies no
such authorization.

Once the case authority accepts the opening, the condition can
outlive the issuing lease. The author signs the audience projection
and the authority verifies it against the complete original before
registration. Bind the projection to the original and payload
commitments. Refuse a missing or substituted projection. After
a lost reply recover the same registered act by authorized readback.
Until the outcome is known, defer. Never reconstruct approval from
a draft or the mere presence of a signature.

At opening preview the [reader disclosures](../035-agora-topic-addressed-record-relay/independent-release-verification.md#readers).
Show that comparing original and effective modes can reveal
a switch to confirmation. Confirmation also reveals that the
author could respond between proposal and commitment. Bind the
permitted evidence to the approval before registration.

The named executor may seek one commit under the effective terms.
It cannot sign as the author. A new approval or confirmation
requires its own valid signing authority. No unattended renewal,
loan of a holder secret or per-use call to eligibility is allowed.

Keep the accepted condition distinct from its private preparation.
Apply [Q, L, H, M and B](../112-nymosium/persona-privacy-baseline.md#clocks)
to their own records, including queues and restored copies.
Erase preparation links by Q. Keep no private copy of a spent
ticket to prove continuing permission. Keep persona registration
openings and participant links out of the case. Cap dependent offline
authority by entitlement and registration horizons. Document
the separate case and custody basis for each retained item.
Review any proposed new view or lifetime under P112-017
before reliance. Defer if the check cannot be
made within the permitted view.

### F-02. Which operation does each signature authorize? {#uses}

Review these semantic uses independently. They are inputs to a
future versioned profile. They allocate no wire identifiers.
Reuse the closed whole-tuple matching discipline of P015-005.
Bind the operation and its signing purpose to the exact declared
publication context, including version, kind, schema, topic,
audience and disclosure scope where applicable. For a nym
signature require the same exact use in the admitted profile
and certificate. Check the actual signer, live signing window
and status at use. Reject an unknown purpose or a tuple
assembled from separately permitted fields.

| Operation | Required authority | Binding and limit |
| --- | --- | --- |
| Open and approve | Author with the exact E use, including explicit auxiliary authority for the audience approval | Fresh case, case control key, ordering authority, scheduled issuer, series, issue, schedule revision and scope, predicate and proof policy, evidence disclosure, redacted payload, canonical audience, named executor, custody, mode and deadlines. Automatic release requires explicit assent. |
| Confirm | Authorized holder of the bound case control key | Current terms, audience, exact proposal, evidence revision and exclusive confirmation end. No standing confirmation. |
| Narrow | Holder of the bound case control key | Original condition, request identity and exact change. No wider audience or switch from confirmation to automation. |
| Withdraw | Holder of the bound case control key | Original condition, request identity and explicit withdrawal. Preserve withdrawal independently of eligibility to publish. |
| Attest publication | Independently admitted bulletin issuer and required order witnesses | Scheduled publication and evidence basis under [P035-023](../035-agora-topic-addressed-record-relay/independent-release-verification.md#evidence). No power over author consent. |
| Prepare and request | Named executor with current mandate and custody | Bind the approved terms to the verified evidence revision, package, audience, route commitment, handoff limit and exact request. No substitution of payload or grant. |
| Commit | Named case authority with the E mandate | Order the exact intent against the effective case state and attest the accepted public projection. A count statement cannot serve this purpose. |
| Publish | Authorized releasing executor | Sign only the final Agora record for this accepted intent under its own publishing authority. Preserve the frozen envelope and delivery binding. No authorship delegation to the relay. |
| Report abandonment | Executor bound to the committed slot | Sign the exact claim against the retained receipt and AD tombstone under the [settlement rules](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#executor-and-accountable-abandonment). A timeout cannot support that claim. The case authority orders settlement. |

The controller signs the command. Only durable case acceptance
assigns its position in the journal.
A withdrawal signed before commitment but accepted afterwards
leaves the committed slot intact. A private control command alone
cannot authorize publication.
Check the case key, purpose and horizon for each command even
when the original grant has expired.

At opening the author approves **which issue** can qualify.
The author cannot attest the future evidence revision. At 450 the
executor binds that revision. Confirmation at 452 binds this
particular proposal. In automatic mode the earlier approval
replaces only the confirmation. It cannot establish current
evidence. A replacement effective by the [commitment cut](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order)
invalidates the earlier proposal in either mode.
A later proposal needs fresh checks and, in default
mode, fresh confirmation. No later proposal is added to the
frozen run.

Reuse typed author commands, verified custody and exact replay.
Keep the author, case controller, executor, case authority and
publisher operations distinct even if one operator holds several
mandates. Reject a signal grant, a P015-005-ADC tuple, an
unrelated case signature, a succession proof or an AD receipt
offered in place of any required operation.

### F-05. Effective rights and custody {#current}

For a fresh request, evaluate these checks at proposal and
again at ordered acceptance. Use [P113 effects](../113-federation-accountability-policies-and-delegated-sanction-authority.md#persona-effects)
and the required [current H round](../112-nymosium/persona-privacy-hidden-use.md#rounds).
In the healthy reference 450 and 453 fall in `[300, 600)`.
Review any stricter effective cutoff separately. The case journal
orders direct commands through acceptance. A round cannot conceal
an intervening withdrawal. Require a live exact confirmation
only at commit in default mode.

| Fact before a new commitment | Expected disposition |
| --- | --- |
| Opening grant has expired normally, registered authority still effective | Preserve the approval. Check every other prerequisite. No new spend for the old use. |
| Registration proved absent or opening proved unauthorized | Refuse. A later grant or restored draft cannot cure it. |
| Effective withdrawal, applicable publication ban or hold, lost publication right or expired dependent membership or registration | Refuse this commitment. A change to source weight alone has no effect on E. |
| Key retired or credential revoked | Stop new uses of that key or credential. Refuse if the order invalidates the opening or ends authority required now. Otherwise preserve the registered approval. Verify historical validity and current rights separately. |
| Executor mandate withdrawn, wrong executor, wrong custody or changed terms | Refuse the incompatible intent. Never substitute a successor, new custodian or new audience automatically. |
| Incomplete authority history, unknown order, missing current status or unavailable required custody | Defer without commitment. A known prohibition prevails. Expiry closes the opportunity. |
| Earlier commitment proved | Preserve it. No new authorization decision on exact replay. Transport and remaining key operations still require their own rights. |

Check the author's applicable publication rights and the
executor's mandate separately. The case authority must verify
current coverage for this exact condition, use and policy through
the required cut. A known prohibition at an earlier mandatory
cutoff applies immediately. Do not infer clearance from silence,
an old grant or a fresh executor credential. A local H+hold
reservation is distinct from a prohibition on release. Renewal
or key succession cannot replace the case authority or reset
the slot.

**Retirement and succession.** Apply [P112-017 r2 F-04](../112-nymosium/persona-privacy-baseline.md#lifecycle)
to a standing opening key K. A completed E registration records
the author's past use of K. The executor exercises the registered
authority under its own key. Under [clock B](../112-nymosium/persona-privacy-baseline.md#clocks)
retirement ends new uses of K and private activity on its
register record. The separate case registration remains
outstanding at most until its own end or B, whichever is earlier.
An order ending that registration or a right needed at commitment
requires refusal. No successor inherits the case key or consent.

For succession initiated while K is active, fence the successor
through the maximum release horizon allowed for the old generation
by the admitted policy. Use the same bound even if no E case
opened. Enforce it at every opening, subject to the earlier
[M and B limits](../112-nymosium/persona-privacy-baseline.md#clocks).
Never report a case, its deadline, withdrawal or early completion
to the key register. Refuse activation before the known bound.
At the bound still require proof that every old right, including
offline verdicts, has ended allowing for clock uncertainty.
Defer on incomplete proof. Never extend retention to supply it.

Keep withdrawal available to the authorized case controller
under a publication ban. After commitment check the executor's
publishing authority again before the final signature. If that
authority has ended, withhold the signature and handoff. Preserve
the consumed slot and follow [settlement](../035-agora-topic-addressed-record-relay/independent-release-verification.md#replay).

The finite model has an ideal clearance input. For a build,
identify who can supply and verify current evidence after the
opening lease ends, including when the author is offline.
Check its binding, expiry and observation path under P112-017.
Reject a design requiring a retained ticket link or an eligibility
callback. If only an oracle is available, mark actual enforcement
unresolved.

For automatic release with the author disconnected, require
prior approved custody of the exact payload and opening with
the named available executor. Under [withheld custody](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#custody-obligations)
an absent author node cannot supply them. Even a valid confirmation
cannot provide missing bytes. Check named recipients, purpose,
local protection and erasure of unused copies on withdrawal,
expiry or release. Bound committed execution material by its
own handoff and reconciliation rules. A failed transfer cannot
be repaired by publishing from another store.

### F-07. Independent evidence and reuse {#returns}

Follow [both stages of the owner procedure](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews).
Bind each precommitted case index digest. Seal the qualification,
spend, expiry, effective authority and signing histories for E
alone across both profiles until both teams have committed both
derivations. Apply the shared procedure to combinations and
corrections. Identify each actor, approved use, clock,
covered prefix and reason for refusal or deferral in the synthetic
reference. Do not export the private trace to the reader.

Apply [HI01](../112-nymosium/hidden-use-counting-experiment.md#action-issuer)
to every reachable H issuance configuration. For E alone test
entitlement where used. Justify unreachable paths. E has no
contribution permissions. Match issuer-visible acts and times
before varying hidden inputs. Test renewal, refusal, lost replies,
restore and shared controllers. A private contribution choice
must induce no grant, poll, spend or new eligibility observation.
Keep one HI01 result per configuration. Review each joint view
separately.

After nomination inspect the actual signer selection, key
ownership, revocation inputs, custody, allowed archives, restore
and instrumentation for each declared scope. Mark each operation
[implemented, oracle or unreachable](../112-nymosium/hidden-use-protected-experiment.md#nomination).
Return a finding on the sealed manifest before preflight.
Measure actual presentations and their distributions only after
clearance. Preserve exclusions in the later assessment.

### F-08. Acceptance {#acceptance}

Apply the named [HA05 controls](../112-nymosium/hidden-use-counting-experiment.md#action-release)
and [HF01–HF02](../112-nymosium/hidden-use-finite-experiment.md#acceptance).
Additional substitutions below test the owner's rule independently.
They do not edit the finite calendar.

| ID | Review and expected result |
| --- | --- |
| ER01 | Accept only the complete [use table](#uses) under the proposed profile. Omit the use from the profile or certificate separately. Swap purpose, author, case key, audience or signer role. Offer an ordinary embargo grant or a timeout as abandonment evidence. Each substitution fails before the unauthorized effect. |
| ER02 | At −100 distinguish confirmation from express advance authority. With custody and current rights, commit once at 453 offline only in automatic mode. With exact confirmation at 452 default mode also commits once. Automatic mode requires no confirmation. An expired or stale confirmation cannot authorize default release. |
| ER03 | Let Q and L expire before publication at 400. Keep the completed authorization under its own bounds and commit once in the healthy automatic run. Refuse an expired opening attempt. Lose the opening reply. Defer while unknown, recover the original registration after Q without recreating a private association and refuse a different projection. Refuse dependent new uses at or after M or B. |
| ER04 | Accept withdrawal at 452 or first at 453 and refuse the commit. With the same prior signature, accept withdrawal second at 453 or at 454 and preserve the one commit. Defer on unknown order. After a switch to confirmation, refuse the pending automatic intent. Refuse fresh commitment at 600. |
| ER05 | Apply [current rights](#current) at proposal and commit. Exercise an effective prohibition, lost executor mandate, revoked required credential, stale round and an unrelated loss of source weight. Expect refusal, refusal, refusal, deferral and no change respectively. Swap current evidence between conditions or between author and executor and refuse. Run the [retirement and withdrawal controls](#er05). |
| ER06 | Repeat both modes with custody available, withheld offline and lost before commitment. No release without approved available custody. After commitment at 453 remove the executor's publishing right before final signing. Expect one consumed slot, no signature, publication or AD handoff. Verify erasure and the separate fate of committed bytes. Check [HA08 parity and gain](../112-nymosium/hidden-use-finite-experiment.md#utility) on the eligible subset. For 100 cases with half offline expect 100 automatic commits and 50 default commits, none unauthorized. |
| ER07 | Check applicable HI01, HA06 and joint histories in H and H+hold. Detect private selection, a callback or cross-purpose grant. No count or draw is reachable from E. A voluntary author choice cannot substitute for exact authorization. |
| ER08 | Supply the independent synthetic record separately from P035. Detect opening H before H+hold derivations are committed (`invalid`) and a mismatched case index (block before execution). Allow pinned E results in IE. Reject reuse of E alone as the joint review. Check the nominated signer and custody path against the exact manifest before P104 preflight. Reject substitution of a build, scope or owner return. No HP04, HP07 or HR06 result follows from a reference review. |

#### ER05 retirement and withdrawal controls {#er05}

Use separate histories with all other requirements satisfied.

| Change | Expected result |
| --- | --- |
| Retire only K after registration. Keep the approved automatic release effective. | One commit at 453 without any new use of K. Repeat with an order ending the registration before 453 and refuse the commit. |
| Authorize succession from active K. For this control set the policy horizon to 600 for every comparable generation. Use zero clock error and later M and B. | Refuse activation at 599. At 600 allow activation only with fresh successor authority and complete proof of the fence. An outstanding offline verdict still blocks activation. Uncertain history defers. Require the same register view and timing with and without a case. |
| While the author is barred from publishing, accept withdrawal at 452 under the valid case key. Lift the ban before commitment. | Withdrawal remains effective. No commit at 453. |

## Trade-offs

Advance approval lets the executor act while the author is
offline. Timely withdrawal depends on the case authority.
An available custodian sees more than an author-only store.
Keeping the material at home can cost the only eligible release.
The common succession bound can delay a holder who never opened
a case. A shorter wait based on actual use would reveal it.

## Failure modes and mitigations

If the status source fails, wait within the existing deadline.
Resolve a lost commit response by authorized readback. A missing
key may prevent an already committed delivery. Record the loss
without reopening the slot or transferring authority.

## Open questions

Which versioned signing domains and offline status evidence can
satisfy these checks within the admitted views? Can a particular
custodian meet the approved lifetime and recovery budget? Require
concrete answers for the exercised build.

## Design decision {#decision}

**2027-01-01. Frozen for design.** Use a registered conditional
authorization. The issuing lease keeps its original expiry.

**Scope.** Freeze F-01, F-02, F-05, F-07 and F-08 including
ER01–ER08 with the [P035-023 plan](../035-agora-topic-addressed-record-relay/independent-release-verification.md#decision),
the [E order](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order)
and the [E review procedure](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-reviews)
at common candidate `aff9e148`. Owner findings, actual builds,
runs, open questions and next actions stay outside the freeze.

**Inputs and changes.** Apply the compatibility record and
[joint decision](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-decision).
A changed obligation or expected result needs a successor
revision. Date compatible clarifications. Preserve earlier
findings with their original pins.

**Consequences.** P015-017 and ADC-014 stay `todo`. No further
owner approval is inferred. This decision records no owner
finding, new signing permission or run.

## Next actions

1. Assign an independent authority reviewer and pin the case
   index with P013 before derivation.
2. Open the E-only records together after both teams commit H and H+hold.
3. On nomination assess the scoped build, then hand the
   authenticated finding to P104-033 for its own decision.
