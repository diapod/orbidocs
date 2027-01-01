# P015-022 – Participant authority for named Whisper publication

**DOK-09 · Revision 1 candidate · 2027-01-01.** Open for review.
Only the accountable Alpha family is in scope. No writer is enabled.

Based on:
- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange/contextual-grouping-and-joining.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

## Executive summary

Ola approves one correction and two destinations. After the first
handoff she loses her session. The next person at the same Node
cannot inspect the work, edit the correction or send the second
copy. Ola can return under fresh admission and reconcile the first
destination without creating a second submission. Before further
emission the host must still prove authority for that exact effect.

One certificate covers publication, correction and retraction for
one exact signal use. Each act still needs its own authority,
review, consent and signature.

Keep three decisions separate. The host checks ownership and
authority. Each relay admits the signed publication under its own
policy. Each reader decides whether the admitted source still
contributes. A success at one boundary cannot decide the others.

## Context and problem

[Epoch use](publication-context-continuity.md#use) binds a complete
use through issuance, review and submission. A protected return
can omit an explicit participant address. Omitting both recipient
comparisons from an older applicant reader would let a valid
certificate stand in for ownership of private work. Adding a
participant identifier to the redemption would violate
[P112](../112-nymosium.md#issuance).

Keep the older paths closed over their own families. In particular
keep both applicant and reply-recipient checks, the v2 signal
local receipt path, explicit operator publication and historical
readers. The [DOK-11 mandate](participant-bootstrap-mandate.md)
for ordinary issuance grants no publication rights here. No
reinterpretation of v4 certificates or v5 signals. The following
names describe decisions for B1, without assigning wire versions.

## Proposed contract

### Exact uses and acts {#acts}

Use P015-012's policy, context C, ordinal e, grant G and use U.
Below, P and Q denote local participants. The profile is identified
separately. For one authorized audience in federation F fix one
topic key T, one exact disclosure D, record kind `whisper-signal`
and an admitted successor schema V with explicit operations.
Require P112 `accountable-nym` and `public-publishing`. Under
[P015-005](contextual-whisper-authorship.md#p015-005-exact-use-profile)
the signing use is `publication`. Require every coordinate together
in the profile, G, authenticated request and certificate. Bind
the holder proof to U. An unknown V, a missing clause or a tuple
assembled from different rows refuses before the effect.
The new use must survive [DOK-02](private-exchange-families.md#families)
unchanged across both private legs, including renewal.

Apply the following closed action rules at preview, signature and
emission. Bind the chosen action and exact target or its required
absence in the signed content. Verify them independently at admission.
An audience, relation or route cannot expand a disclosure. Exclude
both embargo manifests, notices, protected case operations and
private drafts from signal admission. Each needs its own authority.

| Act | Participant check in addition to U | Relay check and counting effect |
| --- | --- | --- |
| `publish` | Fresh statement, no correction target. Review any relations and their exact audience. | Admit a statement under P013. Another eligible statement from the same source changes membership but cannot add a source. |
| `correct` | Target the reviewed current head of this source's statement in the same scope. Compare the head at signing. | Require a valid predecessor, same source and scope, and the closed P013 edit and audience rules. Preserve competing admitted heads. Never count them twice. |
| `retract` | Select a verified statement of the current source in scope. Review exclusion of that entire source, including its other reports in the view. | Require a valid anchor ID and the closed retraction shape. Exclude only the signing source in scope, even with an absent, foreign or retraction anchor. Never grant a vote to the retraction. |

Use [P013's action rules](../013-whisper-social-signal-exchange/contextual-grouping-and-joining.md#contextual-corrections-and-source-retraction)
including the stricter local target check, the relation dependency
rules and the closed list of editable fields. Retain the current
context and epoch for every reference that requires them. Use a
fresh anchor after rollover. Keep route strength and failure policy
at least as protective as each applicable floor. A blocked new
publication cannot bypass its restriction by calling itself a
retraction. Keep independent protected stops, consent withdrawal
and appeals accessible within their own authority under N14.

**Selected scope for r1 · 2027-01-01.** Use one uniform signal
scope. The exact tuple above denotes all three acts and only
those acts. Both the profile and G must admit the complete row
at issue and renewal. Otherwise refuse. Renewal preserves U.
The offices learn their authorized projections of that use.
Neither the chosen act nor its target enters the qualification,
redemption or renewal request. Keep the private exchange operation
and its signing purpose explicit under DOK-02.

At the host require current local authority, a separate preview,
consent and signature for each act. Bind the act and the exact
target or its required absence to the signed content and proof. A successful
publication cannot authorize a correction or retraction. The
public record can reveal the act. Never infer the local checks
from the certificate at the relay.

This choice concerns acts within one signal tuple. Preserve
[P015-005](contextual-whisper-authorship.md#p015-005-exact-use-profile)
selection policies across tuples. The v4 `uniform` set includes
manifest uses and `minimal` can add uses on approved renewal.
Neither rule adds a use here. Redefining the act vocabulary
changes the [use semantics](publication-context-continuity.md#changes)
and requires a new policy and context. G may omit the entire
tuple in a later epoch.

**Negative control only.** In PP01 bind a single act at issuance
instead. Keep the same public prefix and attempted actions.
Compare later histories only where both can reach them. Never
offer this control as a fallback or negotiate it on refusal.

### One local proof at three ports {#ownership}

1. Start under [P024](../024-capability-passports-and-network-ledger-delegation.md#represented-participant-admission-v1).
   Resolve the enrolled partition and activation at the host.
   Check the live session, caller and receiver incarnations, purpose,
   resource and deadlines. For a module require its current delegation
   for that exact operation and scope as well as P's authority.
   Resolve the owner before accessing private state. Reject a
   caller-supplied partition, possession of a reference alone and
   substitution of operator rights, even for the same person.
   Require current permission for each operation. Access
   to previews or status alone never authorizes signature or send.
2. At preparation bind the issuer, local operation, exact scope and
   U, fresh commitment and return-key digest inside that partition.
   Verify the opening against the intended nym and use, the reply
   binding and signed decision against the request, exact certificate
   digest, holder control and public activation evidence. Require
   the issuer to check custody receipts and consumption order
   before release. Never demand its ticket
   log or the custody plaintext.
3. Before releasing any result, seal the verified outcome and
   binding to the exact operation, partition, enrollment, source
   generation, purpose and decision under the existing owner fence.
   Atomically advance its recovery floor. An equal retry reads the
   committed outcome under fresh permission. A conflict refuses.
   With uncertain commit, reconcile that same operation first.
   A stale or incomplete image cannot manufacture positive evidence.
4. Use this same owner predicate for **certification selection**,
   **applicant projection** and **authorship work read**, including
   lists, previews, export and post-restart recovery. Selection also
   requires current usability. A permitted historical view may show
   an expired result as history. It cannot select it for signing.
   Recheck after preparation, at commit and before releasing any
   bytes. Return the same outward denial for foreign and unknown
   references. Keep missing dependencies distinguishable from a
   proved mismatch only inside the admitted owner boundary.

A fresh session in the same eligible enrollment can read the prior
outcome. It cannot continue a challenge, signature or interactive
approval from a lost session. A new enrollment gets no old rights.
Restoring an old activation cannot reactivate work. Apply the same
checks to a recovered certificate after device change.

**Minimum retained evidence.** Keep exchange coordinates only while
needed under the earliest applicable private deadline. Delete the
opening, return secret and transient plaintext on their own clocks.
In the initial sealed commit bind the local work ID, partition,
U, checked outcome and certificate digest to the retained result.
Keep only the projection already allowed for that view.
Do not copy ticket identifiers, commitment openings, reply keys,
request timing or a predecessor chain into the work journal.
Verify the seal, digest and current access on every read.
Do not require the deleted opening again. Without authority for
that projection deny the later read. The shorter applicable P015-011,
[P112 clock](../112-nymosium/alpha-baseline.md#clocks), local grant
and material horizon wins. No read, retry or restore extends it.

**Opening before a first act.** For the new family, establish
[P013's opening witness](contextual-whisper-authorship.md#scope-opening-across-renewal-reset-and-recovery)
at the first verified initial issue in step 3. In the same
fenced commit seal the checked fact that preparation of the first
request followed this participant's local registration. Bind it
to the enrollment, profile, C and e in the private author index,
even with no authored entries. Check registration and request
preparation under the same protected local order.
The date of receipt or renewal cannot prove that order.

Carry that fact only with verified, complete index continuity.
Recheck its binding when signing and advance the index with the
signed act. No copy of the request, exact time, chain or issuer
handle. No exposure at the three ports or outside the host.
Require [P112 review](../112-nymosium/alpha-baseline.md#r4-tests)
before adoption, including an unused certificate in a rare context.
Test erasure by epoch end under r4 even with a longer-lived index.
An earlier index expiry or shorter admitted deadline still wins.
If absent or erased, never infer it from
a later certificate, a blank index or a matching restored pair.
Preserve existing positive ownership proofs for indexed records.

### Commit and handoff {#handoff}

Before review require a complete local author reference index or
the specific positive evidence P013 permits for the target.
An unknown ID is foreign only with the required scope-opening and
continuity evidence. A new device with an incomplete index cannot
make that inference. Reject a known own prior source as an external
target. After renewal keep the source's index and strongest route.
After [separate continuation](source-withdrawal-and-replacement.md#continuation)
the successor cannot link back to its predecessor. Recover the
applicable route and failure floors or block the effect. Do not
transfer a predecessor link across epochs or to an issuer.

Show the exact candidate, operation, target, audience and route,
including each destination authority, consent deadline and loss
of influence on retraction. Bind the reviewed version, source and
index revision, U, certificate, applicable status guard, destination
set and byte limits to the local decision. Recheck fresh status
under the same guard. Routine refresh grants no new scope.
Resolve the actual approved delivery units under [P035](../035-agora-topic-addressed-record-relay.md#publication-intent-and-destination-readback).
Pin finite count and encoded size bounds before accepting a set.
Reject overflow, duplicates and ambiguous aliases before signature.
Any change to reviewed terms requires fresh consent. Check time
[before starting and again at effect](accountable-release-window.md#planning).
Never compress the human review interval to meet expiry.

Under the owner fence compare the reviewed head, rights, status and
index. Commit the signed outcome and index together before exposing
the result. Reconcile any uncertain signature before another attempt.
Bind a private execution origin for each approved effect before
sealing the authorized intent. It commits to the original owner,
activation, producer, approved action and exact destination unit.
One SQLite authority consumes one unit. One approved physical Matrix
room can carry a single submission to several approved observers.
An observation is still per relay. Require that
origin on every participant unit. Deleting the origin or changing
the producer cannot turn such a unit into operator work. Deny
both the owned and ordinary dispatch paths on substitution.
Never place the private origin in the author envelope, room event,
public evidence or client logs.

| Stage | Required check and effect |
| --- | --- |
| Adopt and hand off | Verify the sealed origin against the exact effect and active owner. Require the original, still authorized intent and delivery identities, current producer and route. Commit the durable coordinates before sending. |
| Emit or retry | Only AD retries after handoff. Recheck the live authority for that effect, status, route floor, scope, bytes, deadline and stop at every emission. A change of operator supplies no replacement rights. |
| Recover or stop | Reconcile the original delivery identity. A receipt lost after acceptance gives no second handoff. Only proved absence permits a first handoff while fully authorized. Stop wins before a new effect. Preserve an earlier committed fact. |
| Observe | After stop allow only separately authorized reconciliation of already started units. New remote reads require their own live route and deadline. Read retained facts only within their original access window. |

Distinguish the session required for an interactive action from
independently authorized queued work. Losing the session ends its
authority immediately. Require a still-live, independently approved
execution grant for any unattended effect under the same activation.
Where none exists, withhold emission. A login, a 401 response, a
replayed module command and a fresh read grant cannot authorize a
retry. Never switch to the operator store. Replacing an expired
submission requires fresh approval. Apply P013's distinct recovery
predicates for a statement, a correction and a retraction at
each destination.

### Admission, influence and display {#admission}

At creation bind the P035 unsigned projection excluding nested
claim values. Sign the final envelope including those values.
At intake first verify the complete signed envelope. Recompute
the projection, check the exact candidate, audience, use and
proof against independent receiver policy including
[P081-026](../081-horizontal-protocol-primitives.md#claim-window)
before nonce reservation. Never infer a relay challenge from
an author nonce. Check presenter authority separately under
[P041](../041-agora-ingest-attestation.md). Preserve P035's
exact-record reverification and existing reservation rules.
A reused nonce with changed bytes refuses. A valid proof can
still fail admission. Preserve actual publication, first receipt,
decision and commit times separately.

Only the separately admitted [two-clock SQLite policy](contextual-whisper-authorship.md#two-clock-sqlite-deferred-admission)
uses the following split under [the P015-012 window](publication-context-continuity.md#window).

- At authenticated receipt T0 verify publication authority, request,
  presentation and certificate, including issuer and receiver time
  bounds. Take durable custody of the exact verified bytes, T0
  evidence, missing dependency references and nonce and capacity
  reservations together within the takeover and delivery limits.
  Pending gives no weight.
- On recovery verify those publication facts again at the original T0.
  Do not reserve again. At decision and through actual commit T1
  require the dependency, current admission and presenter rights,
  policy, activation, epoch, fresh status and revocation coverage.
  Never carry an old guard across its cut. If a change requires
  a fresh decision, retain T0 and repeat the decision checks under
  current evidence within the pending budget. Require proved order
  `T0 <= takeover <= decision <= T1 < epoch end` and at most
  five seconds from decision to T1. Preserve all earlier deadlines
  on custody and any shorter limits on the pending decision.
- Missing durable T0 or rollback blocks finalization. A new intake
  must independently pass all current checks and replay fences.
  A queue timestamp cannot replace T0. Preserve the single-phase
  and Matrix clock rules on their own paths.

Apply [DOK-05](status-and-epoch-closure.md#standing) at each reader.
A malformed new record refuses. Missing recoverable auxiliary
evidence defers outside inventory within the original time limit.
Neither poisons a complete view. Damage to an admitted dependency
makes the affected view unknown until repair. A historical receipt
can support the admitted historical path only. It cannot refresh
the submission right or establish current influence.

Project signing, local adoption, handoff, transport, relay admission
and local archival membership separately. Give each destination its
own evidence, revision and uncertainty. A room acknowledgement
alone establishes no relay admission. A remote success cannot
create an authored archive reference without the corresponding
admitted local record. Expose facts only within the authorized
audience. Keep N17 comparisons for every new issuer observation,
including an unused request and a later attempt to correct.

## Acceptance {#acceptance}

Run each change from its own intact fixture. P, Q and operator O
share a Node. Module M and its receiver have current, distinct
incarnations. Only P grants M the reviewed effect. Use one live
federation-scoped tuple on topic T and grant G, source S on slot
3 and an independent source J on slot 6. Assume all unvaried
guards positive. For the direct path use the hypothetical
[DOK-01 clock](publication-context-continuity.md#window).
A ticket at 210, certificate at 240, consumption at 270,
covering cut 300 and preview at 335 permit signing at 430
and admission by 460 with a margin of 10 before 540.
Use independent timely fixtures for later acts. Keep the same
source through renewal, using new positions. The test ceiling
is two distinct destination authorities and one fixed admitted
byte budget per unit. Test the exact limit and one byte over
with valid encodings. B1 pins concrete lengths and readers. In the byte probe take
the budget to be the exact encoded size of the first valid unit
and grow one allowed variable field by one encoded byte. Regenerate
the over-limit fixture independently. Its validity apart from
length gives no right to sign it at the tested host.

| ID | Input and expected result | Replay |
| --- | --- | --- |
| PP01 | Authorize one exact row for T. Sign each admitted act with its own approval and a valid target where required. Compare with the narrow control below. Change only T, D, V, G, epoch, kind or signing use. Mix two valid rows. Each substitution refuses before signing. An ordinary local receipt, old certificate, direct participant signature or `private-nym` refuses on this path. Retain the old positive paths. | EC04, XF01/03, WC03, N02 |
| PP02 | Exercise the three ports with P, then Q, O and M without P's authority. Apply the full matrix below. Only P or a caller expressly admitted for that P action succeeds. | WA04/09, WC03/10 |
| PP03 | Sign a correction for the current S head. Change head between preview and sign. Require new review. Target J, S in a different epoch or a known earlier S from S2. Refuse. With an incomplete index and unknown target withhold the reference. Recover verified continuity and allow an eligible foreign relation in the same epoch. Repeat before a first publication as below. Restore a weaker or unknown route floor and block emission and remote lookup. | EC05, SW02, WC02/03/11, N06 |
| PP04 | Admit two S reports and one J report. Correct S on 5. Count two. Retract S on 7. Count only J. Preserve S exclusion after expiry and later revocation. A fresh S report in that same view adds no weight. Exercise the combined ban and stop and the foreign anchor control below. | SC04, IQ08, WC02/05/11 |
| PP05 | Sign for relays A and B. Substitution of B, adding C, alias duplication or excess size refuses before effect. Issue two SQLite units, then separately one approved Matrix room for both. Room transport succeeds, A admits, B refuses. Show each fact independently. Without a local archival admission no authored archive reference appears. | WC01/06/09/10, N02 |
| PP06 | Race stop against first handoff. Stop first gives none. Acceptance first and a lost response leave one durable handoff. Stop before emission blocks sending. After emission retain its fact, suppress new sends and reconcile only the started unit. Repeat after restart and an operator switch. A 401 never schedules a client retry. | XF06, WC06/10, N14 |
| PP07 | Corrupt the outer signature with a valid inner proof. No reservation. Retry the original valid bytes once and recover their outcome after a lost response. Retarget the nonce or exceed the receiver window and refuse. Withhold one recoverable auxiliary proof and repair on time. Admit once. Separately run the two-clock controls below. Separately damage an admitted slot on restore and withhold the view. | EC05, TW04, SC04, WC03/04/05, N11 |
| PP08 | Run both complete directions with distinct hosts and controls. Compare all allowed views, including a request without publication. Apply both session and privacy controls below. Require independent readback and the correct source count at each receiver. | EC08, WR07/08, WC01/07/08/09/10/11, N02/06/14/17 |

**PP01 · Scope and quota.** Start with one admitted statement
by S. Try correction and retraction separately, with remaining q
of 0, 1 and 2. Require fresh local rights, review, proof and P013
limits for each act. In the renewal cases assume all other guards
permit timely renewal of the same use.

| Profile after publication | Certificate still usable | Fresh certificate needed |
| --- | --- | --- |
| Uniform | Either act can pass even at zero credit. No new issue. | At zero refuse renewal. Otherwise renew once and permit the separately approved act. |
| Publish only (control) | Neither act can pass for any balance. | No balance enables either act. Even a permitted renewal for publication keeps that same scope. |

Charge each actual issue or renewal under [DOK-06](issuance-quota-and-capacity.md#units).
For each act remove only its local permission, then only its
approval in a separate run. Refuse the affected signature even
with a live certificate. Substitute a different act after preview
or reuse its proof on a changed target. No unapproved effect.
Refuse an unknown fourth act at both host and relay.

Omit the row or supply a subset of its three acts in the
profile or G. Refuse on initial issue and renewal. Reject a
partial grant in the reply. No narrower certificate, second
initial issue or automatic widening can repair the refusal.

**PP03 · First relation after renewal.** After local registration
prepare the initial request, receive S and publish nothing. Erase
the private exchange material on schedule. Restart with the sealed
opening fact, complete index and current independent floor. Renew
on a verified predecessor. Permit a first statement referring to
an individually visible, eligible J report absent from P's index
in this same scope. Separately omit the witness, substitute an
opening predating local registration, or restore an old journal
and index together without independent continuity. With no other
proof, expect `author-reference-index-unavailable` and no signature
for the reference. An unrelated statement needs its own checks.

**PP04 · Separate negative controls.** Admit two S reports and
one J report. Ban only new submissions by S. Keep two sources and
refuse all three new acts by S. While the ban remains, exercise
the [separately authorized stop](source-withdrawal-and-replacement.md#authority)
well inside the withdrawal window at zero remaining q. Require no
new certificate or public retraction. After verified exclusion of
all affected positions count only J. Repeat the stop without the
ban and require the same result.
In a third run a retraction accepted at A alone leaves two
sources at B until B obtains valid exclusion evidence in its own
view. It confers no issuer authority and creates no fresh source.

At the host refuse a retraction by S targeting J. Independently
supply an otherwise valid signed retraction by S to the relay.
Try the S anchor, J anchor and an absent anchor in three histories.
Every admitted retraction excludes S alone. Missing required
signed slot data instead gives refusal without any exclusion.

**PP07 · Deferred correction.** Under the uniform row take exact
clocks, the witnessed policy and a pending deadline of 610.
Let B verify the correction before its predecessor arrives.
Take T0 at 430 after signing, durable takeover at 431 within
policy, request and presentation expiry 490 and certificate expiry
540. Admit these proof intervals in the test policy. Install the
valid predecessor at 500 before decision in that tick. Commit
at 501. Require one admission, also after restart and exact retry.
Without authenticated T0 refuse to resume. In a separate run
first presenting those bytes at 500 fails the receiver clock
check even with five seconds of skew.

- Separately take the decision at 500 and try T1 at 505 and 506.
  Only 505 fits. Keep other guards valid.
- With the predecessor available, try a decision at 598 and a
  write at 601. The old guard cannot carry the write past 600.
  Set the submission bit for S on slot 3 in the complete cut
  at 600. Refuse the effect even with timely T0. For a fresh
  decision at 601 and T1 at 602, the same bit already blocks
  the decision. Repeat the fresh decision with that bit clear,
  all other rights current and uninterrupted coverage. Admit
  once. Missing coverage cannot authorize either effect.
- In a separate [TW04](accountable-release-window.md#acceptance)
  run use authenticated T0 at 86260, certificate end 86340 and
  decision at 86397. With timely custody, current guards and
  adequate pending time, only T1 at 86399 can succeed. Refuse
  at 86400 and 86401 despite a new grant.

**WC11 across devices.** Start again with one S report and one
J report. On P's second device renew through the other issuer
front and admit another S report. Count two. Stop S and prove
exclusion of both positions. Count one. After drain and fresh
approval for continuation with quota and capacity under SW03,
admit one new unrelated statement by S2 in the same context
and epoch. Count two. Reverse receipt order on another reader.
Without complete evidence of the exclusion
and one-source assurance withhold a fresh count. No verified
current view counts three. Try re-enrollment and an old device
image. Neither can resurrect S. At rollover start a fresh view
without either weight. Replay the [ADC boundary](publication-context-continuity.md#thirteen)
including N + 1 in the original epoch for the new family.

**Owner matrix.** Before sealing, independently replace the
partition, operation reference, use, commitment, reply key, decision
and certificate. No substitution produces a valid owner seal. Test
each port with each failed preparation, then with each retained
coordinate replaced independently after a valid commit. Omit the
seal and replay a superseded image. Reveal no foreign result,
entry count or private bytes. Allow no effect in those runs.
Expire the authority at entry, after preparation, just before
commit and just before display. A commit ordered first survives
without disclosure to the old session. Lose the reply, retire
the opening and return key, then re-enter as P. With a still
authorized retained result, read it once without reopening issuance.
Repeat at its exclusive erasure deadline. No result or renewed
lease. Substitute a new enrollment with the same name and key.
No old read or write authority transfers.

**Session and privacy.** Start one effect under session authority
alone and another in a separate run with independently approved
queued authority. Log out before emission. Only the latter can
proceed with all execution checks current. Revoke the activation,
module grant or route before the effect instead. Neither proceeds.
Lose authority during display and redact the result. On the same unit
drop the private origin or substitute the origin of a different
destination. Even an active operator grant cannot admit it. A new
session can reconcile only its owner's prior effects. Recheck on
direct POST, AD retry, import, resume and every enabled alternate
adapter.

For PP08 compare renewal before each of the three acts from
the same admitted prefix. Fix the office-visible inputs, including
the schedule and U. Through release require the same field sets,
purposes and message shapes per office and no value identifying
the intended act or target. Allow fresh randomness. Repeat with
no subsequent act. Compare actual timing separately under N17.

Compare sparse and busy contexts over two epochs, with and without
a subsequent act. Include the sealed fact for an unused certificate,
its absence in another enrollment and its erasure at the first
applicable deadline. Recheck after restore. Inspect combined access,
logs, notifications, exports, queues and restored copies. Exclude
local ownership, activation, grant handles, private return
and cross-epoch links from public evidence. Preserve the
[route separation](../../60-solutions/010-anon/whisper-accountable-routes.md#views)
of issuance and retrieval. A named public destination cannot
authorize an issuer callback. Seed one leak in each observer
class and require its detection. Require P112 review before using
a new projection. A wider view, purpose or deadline requires a
successor decision by its owner.

## Trade-offs and open questions

The authoring host needs protected, recoverable local evidence.
After its loss a valid public record can remain readable even when
the participant cannot prove ownership for a correction. Withhold
the operation rather than reconstruct a private link from public
material. A publish-only issue makes correction and retraction
unreachable for that source under unchanged scope. A uniform
issue leaves a wider certificate usable until expiry and depends
on enforcement at every participant port. Even here, exhausted
q can prevent a later renewal. Compare office views on renewal
for each intended action, including abandoned attempts. Test
whether timing alone reveals the intent under N17.

Before pinning signed bytes or return fields, have P015, P013
and P112 check the [selected scope](#acts) against G, act limits
and office views. Obtain the privacy owners' assessment of the
retained opening fact and N17 comparison. The scope choice
does not settle those reviews. Keep the ordinary P076 mandate
work, the delivery of a signer and verifier, and the scope of
P112-006 as separate decisions.

## Next actions and decision for review {#decision}

Proposed design scope for r1 covers the exact act table, owner
proof, handoff order, three admission boundaries and PP01–PP08.
Include the uniform scope chosen on 2027-01-01. Preserve the
publish-only variant solely as a negative comparison in PP01.
Pin the common candidate commit, including the P013, P024,
P035, P041 and UI obligations. Require resolved
dependencies for the affected choices. Compare against P015-012
and ADC-015 r1 at `68e1a7e0` and P113-001 r4. Retain P112-001 r3
and P076-048 r1 as controls. For the sealed local opening fact
require the proposed [P112-001 r4 view](../112-nymosium/alpha-baseline.md#r4-tests)
and [P076-048 r2 admission](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-view).
Neither control authorizes this additional fact.
Record compatibility with DOK-02/03/04/05/06/07 and the independent
custody and return constraints of DOK-08. Revisit any changed
authority, observation, time limit, act or outcome before relying
on it. After freeze such a semantic change needs a successor.

Before B1 settle the approved family and the owner proof. At B1
supply deterministic projection, final signature, audience and
substitution vectors, bounded encodings and the migration gates.
At C replay both directions on ordinary components. Code layout,
deployment, measurements and qualification stay outside the design
decision. P015-022 remains in progress. This proposal grants no
authority, owner approval, qualification or design freeze.
