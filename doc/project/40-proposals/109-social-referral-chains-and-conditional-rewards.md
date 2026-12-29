# Proposal 109: Social Referral Chains and Conditional Rewards

Status: **Proposed (Draft)**

Date: **2026-12-13**

Based on:
- `doc/project/10-challenges/002-sybil.md`
- `doc/project/30-stories/story-010-message-to-a-friend.md`
- `doc/project/30-stories/story-006-voluntary-swarm-exchange.md`
- `doc/project/30-stories/story-007-settlement-capable-node.md`
- `doc/project/40-proposals/077-swarm-broadcast-assistance.md`
- `doc/project/40-proposals/060-messaging-middleware.md`
- `doc/project/40-proposals/011-federated-answer-procurement-lifecycle.md`
- `doc/project/40-proposals/016-supervised-prepaid-gateway-and-escrow-mvp.md`

## Executive Summary

A participant can ask friends to help find someone willing to do a favor,
make something or join a project. A friend can pass the request to someone
they know without publishing that person's skills or contact details. The
requester may promise a fixed reward or a share of the agreed fee to the
people whose introductions lead to completed work under the agreed terms.

The [Gift-only referral](#gift-only-referral) profile is an optional alpha
goal. Three participants can ask for help, introduce a willing volunteer
and respond through private Messaging. Alpha can ship without this profile.

The separate reward pilot uses five nodes and test credits. **The requester
chooses the provider. The provider's first valid, durably accepted path
determines who gets credit for the introduction.** A shorter path arriving
later cannot displace it. Forwarding alone earns nothing.

Both profiles propose a passive, typed Messaging attachment. This draft
adds no wire format, grant or settlement authority.

## Context and Problem Statement

Someone who can repair a vintage amplifier may never list that service.
Ola knows Adam, who knows Ewa, who knows the repairer. A private introduction
can succeed where a catalog search fails. The person asking for help wants to
recognize that contribution without turning every friendship into a sales lead.

The [Vision](../../normative/20-vision/en/VISION.en.md)
and [Core Values](../../normative/30-core-values/en/CORE-VALUES.en.md)
preserve gift and voluntary exchange. The project Constitution draft grounds
audit and recourse in [Article XII.6](../../normative/40-constitution/en/CONSTITUTION.en.md#const:art-12.6)
and separates economic reward from authority in
[Article XII.14](../../normative/40-constitution/en/CONSTITUTION.en.md#const:art-12.14).
Apply the relevant federation's adopted terms and the applicable
[sufficiency and common-circulation rules](../../normative/50-constitutional-ops/en/SWARM-ECONOMY-SUFFICIENCY.en.md)
to rewards distributed through the system. Keep private external commitments
within the scope the parties explicitly accepted.

[Swarm assistance](077-swarm-broadcast-assistance.md) proposes directed help.
[Procurement](011-federated-answer-procurement-lifecycle.md) covers a selected
responder. Neither defines who introduced that responder or how a conditional
reward is shared. A recommendation also carries no implicit sponsorship,
guarantee of competence or liability for the provider's conduct.

The [MIT Red Balloon Challenge](https://news.mit.edu/2009/red-balloon-challenge-1211)
provides a precedent for rewarding successive introductions. Here the
requester fixes a separate referral budget and the parties agree on what
counts as completed work.

## Proposed Model

### Gift-only referral

Ola (A) asks Adam (B) whether he knows someone who could help restore her
amplifier. Adam forwards her signed request to Ewa (E) with his own private
note. Ewa recognizes Ola as an existing contact and offers to help. Ola
closes the search. Adam learns that it ended. Ola and Ewa keep their
conversation private.

**Optional alpha scope (P109-013–015).** Both the introduction and the
help are gifts. Sign the profile choice with the request ID, shareable
brief, audience, expiry and limits. Allow one intermediary and at most
three distinct recipients per sender. Apply the shared rules for
[forwarding](#carrier-and-consent) and [replies](#reaching-the-requester).
Show **I can help**, **Ask for details**, **Decline** and, only where
allowed, **Forward to a contact**. Preview the exact disclosure. Declining
is local. Offering help sends a voluntary reply without committing to work.

Use the shared identity and signed handoff checks below. Keep no ranking
of paths. A closes the search with a signed decision bound to the profile
and request digest. Relay it along the existing handoffs subject to consent,
without identifying a volunteer. Stop new referral actions on known closure
or at expiry. A checks that the search is open when admitting an offer.
Late replies remain ordinary messages and cannot reopen the search.
Closure cannot recall disclosed copies or revoke ordinary Messaging grants.

The two commitments, first-path receipts, work agreements, review and
settlement below belong to the reward pilot. The gift profile needs none
of them. A free repair with paid introductions still uses the reward
pilot. Introducing compensation requires a new request and fresh consent.
Never convert a gift or its earlier handoffs into a claim.

### Two commitments

In the reward pilot the requester signs a **referral request**. It specifies
what may be shared, the eligible audience, expiry, forwarding limits,
conditions for earning a reward, its maximum cost, the allocation rule
and how to challenge a decision. The requester and the chosen provider
later agree on **the work** and its acceptance criteria. Either commitment
can independently be a gift.

The pilot permits one selected provider and one completed job per request.
A search can close without a hire. The requester's decision to hire requires
the provider's agreement. Neither opening the card nor volunteering commits
anyone to work, spend funds or accept future messages.

### Carrier and consent

Show a readable summary beside the sender's note. Offer the same explicit
actions as for gifts, subject to the applicable limits. For rewarded
requests also show the funder, terms, funding status and sender's
potential benefit.
Let the recipient decline rewarded requests separately and forward without
taking a share. A community donation needs an explicit choice.

> **Looking for someone to restore a vintage amplifier.** Please keep the
> original sound. The repair fee is negotiable. I offer 120 test ORC in total
> for introductions, shared equally once the repair qualifies under the
> agreed completion terms. Each person may privately ask up to three contacts.
> A path can include up to five intermediaries. The search closes at 12:00 UTC
> on 2027-01-12.

- Forward the signed request, any permitted private invitation and only the
  evidence needed for the next hop. The forwarder may add a fresh note.
  Earlier notes, conversation history, address books and private details
  stay local. Apply classification, recording and disclosure rules at
  every hop.
- Require explicit recipient selection and permission to forward, an authorized
  send and current receive consent on each delivery. Enforce expiry, size,
  maximum intermediaries and per-forwarder fan-out before dispatch. Agents
  need an explicit scope and share their principal's budget.
- Default to **three distinct next recipients per sender per request**.
  Apply it to the requester too. Reserve each slot atomically with the
  outgoing handoff. Retain it across restart, alternate paths and devices.
  A retry reuses that handoff. If consent lapses, return a slot only
  after durable cancellation prevents every queued send and the owner
  can prove that no copy left the node by any route. Record cancellation
  and slot release together, once. Exclude that unsent edge from closure.
  Any actual disclosure, including a mailbox deposit, consumes the slot.
  Uncertain dispatch keeps it reserved. A lost acknowledgement, decline
  or silence cannot restore it. Apply stricter local limits and
  cross-request abuse controls. Depth remains a separate bound.
- Keep the attachment passive. Validate it before enabling actions. An unknown
  profile may be displayed as unsupported under local policy. It cannot
  trigger forwarding, a claim, a grant, a tool call or settlement.

### Reaching the requester

**Existing consent (P109-004 and gifts).** E resolves requester A
through an existing verified contact and checks A's binding to the signed
request. E can volunteer or ask a question through ordinary Messaging with
A's current receive grant. An A-to-E reply needs its own permission. With
no authorized route, stop and show the missing permission. This path needs
no invitation, code service or simulated first contact.

**Optional first contact (P109-009).** A can sign a fresh invitation ID
into the request. In a separate confidential attachment A signs that ID,
the request digest, a return locator and a generated
[P058 code](058-contact-catalog.md#recipient-issued-contact-invitations).
Show A who may learn and forward this locator. Verify both signatures and
the destination before presenting a proof. An alias also requires current
generation and binding checks. Reuse the
[generated `ask` rules](058-contact-catalog.md#shareable-contact-text)
with separate typed fields. Exclude `once`, manual codes, pairwise nyms and
receive grants. Keep the attachment out of path proofs, public copies,
notifications, logs and settlement.

The code permits only a signed `contact-request.v1` to A. Wait for A's
decision and check the resulting grant before sending a claim or question.
Never fall back to an unguarded request. This branch depends on P058-022 and
[S027-017](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#contact-invitation-acceptance).
A one-request reply grant would require a separate
[P076 decision](076-limited-messaging-grants-decision.md#decision).

Only for this branch, withdrawal closes the linked search to new claims and
agreements, including those from existing contacts. Serialize closure against
selection at A. Require an active linked code at commit and reconcile any
interrupted update before admitting further claims. Closing the search also
retires its code. Existing agreements, grants, other codes and admitted
contact prompts keep their own lifecycles.

Keep the ordinary P058 admission policy unchanged. With `code required`,
retiring the last active code leaves ordinary new requests closed across
restart. Warn A of this consequence and show the resulting status. Never
enable or disable that general policy as a side effect of a search.

### Evidence and ownership

These are candidate **roles** for the reward pilot. Reuse an existing signed
record or a local fact where it carries the required meaning. Freeze names
and schemas only after the reuse review. For gifts use only the
[shared subset](#implementing-gift-only-referrals).

| Candidate | Owner and minimum binding |
| --- | --- |
| `referral-request.v1` | Requester signs a stable request ID, roster issuer and scope, shareable brief, optional invitation ID, verifier keys and purposes, closure audience, conflict and confirmation windows, clock, deadlines, limits, review terms and reward policy. A material change requires a new request and explicit closure or supersession of the old search. |
| `referral-hop.v1` | Each sender, starting with the requester, signs the request digest, previous proof digest, intended next participant, handoff ID and any waiver. Bind each successor to the preceding recipient. |
| `referral-receipt.v1` | The recipient signs each valid handoff's digest, request digest, scoped sender and recipient, first or alternate disposition and a hiding commitment to the first path at this recipient. |
| `referral-claim.v1` | A willing provider signs a response bound to the request, its first receipt and the selected path. The requester verifies the evidence before selection. |
| `referral-closure.v1` | A signs the request digest, terminal search decision, `closed-at` and `conflict-by`. A hire binds the provider's request-scoped ID and the exact commitment from its first receipt. A close without hire carries neither. |
| `referral-award.v1` | The designated settlement owner verifies and records the signed agreement, immutable path and commitments, qualifying work outcome, policy revision, eligible shares and disposition of any remainder. |
| `referral-settlement.v1` | The settlement owner joins that award to each obligation, hold, transfer, refund or external confirmation. Reuse existing receipts wherever sufficient. |

**Pilot identity.** The agreed roster issuer checks the consenting
participants. Separate verification from routing.

- Carry the issuer's signed binding of requester, request ID, participant's
  scoped ID and verification key with the proof. Use a request-specific
  key. Exclude addresses, account references and route-bearing certificates.
- The immediate sender privately matches the next peer's binding to an
  authenticated local contact route before signing. Keep that mapping local.
  The recipient checks its own binding. A's optional invitation discloses
  only A's approved return locator to the permitted audience.

Multiple routes for one participant must resolve to one scoped ID. Reject
unknown bindings, second IDs and conflicting keys. The pilot trusts the
issuer to enforce uniqueness. Unrelated pseudonyms cannot establish it.

The first handoff binds the request digest. Each subsequent handoff extends
the previous signed proof. Preserve the exact signed bytes across carriers
and retries. Verify origin, continuity, audience, validity, depth and absence
of repeated participants before admission. Relays and mailboxes earn no
shares. Neither the requester nor the provider may earn one on their own job.

For the bounded pilot, disclose the ordered pseudonymous proofs to participants
who need them for verification, with that disclosure visible before forwarding.
Restrict account bindings to the settlement owner. Even pseudonyms can reveal
relationships. Keep proofs out of public indexes, traces and notifications.
Define retention through the dispute and replay windows, then minimize retained
evidence. Stronger path hiding needs its own proof and disclosure design.

### First valid path per provider

1. After ordinary message admission, validate the referral separately. A queued
   message, mailbox deposit, transport acknowledgement, UI open or unverified
   copy has no priority. Check the deadline at referral admission.
2. One designated store per participant atomically records the first valid
   path, commitment opening and signed receipt under the requester's scoped
   identity, request ID and local participant. Bind the terms digest to that
   key. A conflicting digest under the same ID is a conflict. Devices,
   carriers and sending contacts share that decision.
3. Concurrent valid arrivals compete for one durable insert. The first commit
   wins. Exact replay returns that handoff's receipt. A different valid route
   gets its own alternate receipt, even after restart. A forwarder extends
   only its first accepted path and carries the receipt with its sealed
   opening forward.
4. A provider volunteers explicitly. The requester and provider bind the
   claim, path and receipt commitments to their signed work agreement. Each
   provider has an independent first path. The requester chooses the provider.
   Commit the hire, signed closure and durable distribution intent together
   at the requester. A personal decline leaves the first valid path intact
   if the parties reconsider within the same search. A path rejected at
   validation never gained priority.
5. On a qualifying work outcome, verify the frozen path and terms again.
   Reconcile missing inputs before release. Evidence that contradicts or
   invalidates the signed agreement constitutes a conflict. Never promote
   an alternate to make payment possible.

### Receipts, notice and recourse

**First receipt.** At first admission, sample fresh secret randomness once.
Commit to the request, recipient and ordered signed prefix through the
incoming hop, excluding the receipt being created. Use a domain-separated
digest over canonical inputs and that randomness. A bare digest of likely
paths could disclose the winner by enumeration. Every valid sender to this
recipient gets the **same commitment** in its own signed receipt. Persist
the return intent with admission. Use an agreed private channel or scoped
readback. A receipt grants no general Messaging permission.

**Verification without calling intermediaries.** At admission, seal the
opening separately for each authorized verifier named in the signed terms.
Bind the request digest, hop, commitment, verifier key and purpose as
authenticated context. Persist the sealed bytes for exact replay. Carry
them with each first receipt in the onward proof, including the provider's
own receipt in the claim. Alternate senders get no opening. A verifies
every prefix from the claim before hiring, even if B is offline. Retain the
evidence for authorized settlement and review. A missing, swapped or invalid
opening blocks selection. Never request a plaintext fallback.

**Closure to all branches.** A sends the same signed closure down every
dispatched or possibly dispatched handoff, including losing branches.
Each participant verifies A's signature and request binding before relaying
to its own recipients. Recheck consent, reuse the durable outbox and
deduplicate per request, closure digest and outgoing handoff. Retain a
private readback for delayed peers. Stop new forwards on closure and cover
in-flight handoffs on recovery. Preserve conflicting signed closures for
review. Nobody needs E's list of alternate receipts or a central copy of
the contact graph.

The audience sees the selected provider's scoped ID and hiding commitment,
without the ordered path, price, opening or contact routes. Disclose that
audience before volunteering. A cancellation or expiry announces no hire.
Compare only receipts **from that provider for that request**. Suppose E
acknowledges C's path first but presents D's path to A. C receives A's
closure via A → B → C, independently of E. C can submit E's signed receipt
and A's inconsistent closure. B's receipt from C covers a shorter prefix
and cannot be compared directly to E's commitment.

**Private outcome.** Both parties sign the selection. Bind each winning
prefix commitment to the agreement and award. The settlement owner signs
the outcome. Send each winning intermediary, including anyone who waived a
share, the selection, work result, individual disposition, deadlines and
challenge route through the agreed private channels. Retry across restarts.
Keep evidence out of notification text. A local alert proves no delivery.

**Review.** Name an independent arbiter, independent substitute and appeal
route in the signed terms before forwarding. Exclude the requester,
provider and interested beneficiaries from deciding the case. Reuse the
[P016 review and audit rules](016-supervised-prepaid-gateway-and-escrow-mvp.md#dispute-window-and-timeout-cascade).

At pilot enrollment, verify each participant's private Messaging route
to the arbiter and substitute, outbound permission, their receive grants
and separate permissions for replies. Check the reviewer's route and
grants to the settlement owner too. Keep routing data local. Refuse
incomplete enrollment and recheck consent at each send. On loss of access,
show the failure and use only an authorized substitute under the terms.
Any receipt holder can submit the signed receipt and conflicting closure
directly through Messaging without A's or E's cooperation.

**Conflict window for every branch.** Fix a finite positive interval in
the signed request. Compute `conflict-by = closed-at + conflict-window`
once from the search closure commit. Verify both signed times against
the terms and the pilot's controlled clock. Replay, delayed delivery and
the work outcome cannot move the cutoff. An unverifiable closure time
blocks release pending reconciliation.

Count a report through `conflict-by` inclusive when the designated
reviewer durably admits it. Return a signed acknowledgement bound to
the request, report and admission time. A local queue entry or transport
acknowledgement cannot establish timeliness. At enrollment, verify that
the substitute can recover the complete private admission record on
takeover without a reply from the arbiter.

**Confirmation and takeover.** The signed terms set a finite positive
confirmation window. Set `confirm-by = conflict-by + confirmation-window`.
After `conflict-by` the active reviewer signs a confirmation bound to the
closure and cutoff. It lists unresolved timely reports, even if the list
is empty. The settlement owner accepts the primary arbiter's confirmation
through `confirm-by` inclusive while that mandate is active. If no valid
confirmation has been committed by then, the settlement owner records
takeover by the substitute once, including on restart. Recusal or loss of
access can trigger earlier takeover. Only one reviewer acts at a time.

The substitute reconciles all admissions through the original cutoff and
issues a signed confirmation under its own authority. A late reply from
the former arbiter cannot reverse takeover or clear a hold. Preserve any
conflicting evidence for review. Incomplete records or continued silence
leave funds pending reconciliation at `dispose-by`. No timeout or restart
resets a deadline or grants clearance.

The active reviewer verifies the signed facts and openings. Open review
for a conflict from any branch or a missed required notice to a winning
intermediary. An alternate, its silence or missing closure on that branch
alone triggers no review. Route late evidence through the agreed appeal
procedure. A proven conflict over a settled share requires a linked
correction. Keep each winner's separate right to challenge its own share.

**Trust limit.** Comparison detects conflicting signed decisions. It cannot
prove that a recipient suppressed an unrecorded arrival or guarantee that
every branch relays closure. Private agreements may also go unseen.
Independent writers, collusion resistance and omission detection remain open.

### Rewards and settlement

The requester chooses the pool and allocation before forwarding starts.
Keep the provider's compensation separate. State who funds each benefit and
whether a percentage is additional to the fee or deducted with the provider's
explicit agreement. A fixed amount uses integer minor units. For a percentage,
freeze the unit, accepted price basis, basis points, cap and rounding rule.
Use checked arithmetic. For a basis in minor units, compute
`min(cap, floor(basis * share_bps / 10000))` once for the whole pool.
Require `0 <= share_bps <= 10000`, nonnegative amounts in one unit and an
agreed price before applying the formula. Warn both parties before agreement
that a share, the rate and path length may reveal the provider's fee. Offer
a fixed pool when this inference would be unacceptable.

| Benefit | Treatment |
| --- | --- |
| Service credits | Start with test balances. A funded offer needs evidence of a bounded reservation on an authorized ledger. |
| Service use | A voucher for a Dator offer requires the offer revision, provider authorization, units, expiry and redemption evidence. Assign an indivisible voucher to a named position or omit it. |
| External money, goods or a favor | Record the explicit obligation and the agreed evidence of fulfillment. A local receipt cannot establish an external payment or handover by itself. |
| Creator credits | Consider only an authorized transfer of existing credits if the relevant policy allows it. An introduction creates no creator entitlement. |
| Recognition | A separately reviewable contribution signal may cite the outcome. The requester cannot promise reputation points, routing privileges or voting power. |

A bundle lists independently verifiable benefits. Show partial fulfillment
until every obligation has a terminal outcome. Refuse unsupported terms
before acceptance. The initial experiment covers one fixed, divisible pool.

**Allocation.** Default to `equal`, with weight 1 per intermediary. Keep
`geometric` for comparison only, doubling from 1 nearest the requester toward
the provider. Normalize to the fixed pool. Floor each share and distribute
remaining minor units by descending fractional remainder, breaking ties in
path order from the requester. For 120.00 test ORC and weights 1, 2, 4 the
shares are 17.14, 34.29 and 68.57.

Calculate shares once on the frozen path. A voluntary waiver returns to the
funder unless explicitly donated under the terms. A share finally disallowed
on review returns **only to its funder**. Neither changes anyone else's share.
A direct match returns the whole unused pool. Never increase it for extra hops.

**Qualifying work outcome.** Use the authoritative evidence named in the
agreement. Explicit acceptance, a final decision confirming completed work
or a committed `self-confirmed` auto-release after delivery can each qualify.
For escrow, reconcile the terminal procurement receipt with the actual
[release outcome](016-supervised-prepaid-gateway-and-escrow-mvp.md#dispute-window-and-timeout-cascade).
An elapsed timer, a missed work deadline, delivery alone, an open dispute,
manual review, refund or unknown release cannot trigger payment. A gift of
work can qualify through agreed completion evidence without an escrow hold.

**Independent share deadlines.** Measure finite notice, challenge and
disposition offsets from each share decision, at or after closure.
Before signing the request, reject terms unless the notice offset precedes
the challenge offset and the disposition offset strictly exceeds both
the challenge offset and the sum of the conflict and confirmation windows.
This leaves time for takeover even if work qualifies at closure. Recheck
`notice-by < challenge-by` and `max(confirm-by, challenge-by) < dispose-by`
when deriving the actual deadlines.

Allow the promised challenge interval even for notice at `notice-by`.
Count verified private availability through `notice-by` inclusive. Accept
challenges through `challenge-by` inclusive. No read acknowledgement is
required. Refer a missed notice to the active reviewer. Going offline
never restarts or extends a deadline.

Release no referral funds until the common conflict window has closed
and the reviewer has accounted for timely reports. Each share also
requires `now > max(conflict-by, challenge-by)`. Hold only amounts
affected by unresolved reports or review. A conflict over the entire path
can affect the entire pool. Keep provider settlement separate. For the
test-credit pilot, the settlement owner privately binds each eligible
scoped ID to an authorized account at enrollment. No intermediary has to
reconnect for selection. By `dispose-by` automatically credit each cleared,
undisputed entitlement to that account exactly once, even if unclaimed.
Absence forfeits nothing. At that cutoff send unresolved disputes to the
agreed appeal procedure. Record missing clearance or uncertain transfers
under reconciliation. Timeout authorizes no payment or refund.

<a id="private-claims"></a>

**Alternative under review.** [P114](114-private-reputation-and-benefits-across-nyms.md#collection)
allows later collection under a separate holder-presented profile.
The pilot above retains its private account binding and automatic
posting deadline. A future agreement would have to name the claim
window and unclaimed-share rule up front. Never switch modes during
settlement, expose the referral path to redeem a claim or add a
benefit to the gift-only profile.

**Settlement.** At agreement, authorize evaluation of the signed promise
by the designated settlement owner. Require no further requester signature
after a qualifying automatic release. Create at most one award per request
and agreement across all qualifying signals. Recheck funding, challenge
windows and disputes before referral release. Persist the plan before
dispatch. Give each benefit and beneficiary a stable operation
ID derived from that award. On interruption, reconcile each result with its
owner before retrying. An unknown result stays pending. A settled transfer
requires a linked correction or compensation to reverse it.

Search expiry or cancellation stops new referrals and selection. Check current
status with the requester before binding work. Disconnected nodes may still
hold stale copies. Closing a search cannot erase an existing agreement, earned
shares or earlier disclosures. Keep work, acceptance and dispute deadlines
separate. Freeze contested amounts and expose the reason and review path to
the affected parties without publishing their relationships.

## Implementation Recommendations and Reuse

**Reuse the service through its contract.** Keep referral rules in the
component that validates introductions. Call the existing owner for a
catalog search, order, receipt, delivery or retained object. Never open
another owner's database, import Arca's or Dator's implementation or add
a referral branch to their dispatch loops. An owner can serve a second
use case when its authority, visibility and recovery rules still hold.

The table identifies candidate dependencies. The examples below distinguish
existing operations from proposed integrations. None is evidence of a
working referral implementation.

| Existing owner | Reuse first | P109 boundary |
| --- | --- | --- |
| [P003](003-question-envelope-and-answer-channel.md) and [P077](077-swarm-broadcast-assistance.md) | Question identity, scope, expiry and help modes | Add referral terms only where requested. An ordinary call for help remains unpriced by default. |
| [P060](060-messaging-middleware.md) and [S027](../60-solutions/027-messaging-middleware/027-messaging-middleware.md) | Compose, inbox, recording lineage, outbox, deduplication and [S023 delivery](../60-solutions/023-artifact-delivery/023-artifact-delivery.md) | First try a bounded typed JSON body presented as a card. Verify signature coverage and a full send/readback before deciding whether a general attachment manifest is needed. |
| [P058](058-contact-catalog.md#recipient-issued-contact-invitations) and S027-017 | Recipient-issued request code, admission limits and independent withdrawal | Only P109-009 links one generated code to one search. Keep the existing-consent pilot independent. |
| [P015](015-nym-certificates-and-renewal-baseline.md) | Evaluate contextual nyms, scoped verification, renewal and revocation | Keep the roster until a replacement preserves one ID per participant per request through key changes without cross-request linkage. A certificate alone cannot prove uniqueness. |
| [P057](057-user-and-operator-notifications.md) and [S039](../60-solutions/039-notifications/039-notifications.md) | Private inbox, durable queue and deduplicated local actions | Point to protected receipt status and review. Verify remote delivery and access separately. |
| [P065](065-local-relationship-layer.md), [S032](../60-solutions/032-local-relationship-layer/032-local-relationship-layer.md), [P047](047-classification-label-propagation.md) and [P076](076-limited-messaging-grants-decision.md) | Local contact selection, disclosure checks and existing grant evaluation | A relationship label confers no permission. Never forward a relationship-specific nym as a general locator. |
| [P013](013-whisper-social-signal-exchange.md) | Review forwarding limits and scoped pseudonym patterns | A referral needs explicit attribution. Keep Whisper's protected authorship and propagation rules independent. |
| [P032](032-key-delegation-passports.md) and [P037](037-generic-signing-service.md) | Existing signing, canonicalization, verification and key-role checks | Verify the original request independently of each carrier signature. Bind each hop to its purpose and exact predecessor. |
| [S005](../60-solutions/005-sealer/005-sealer.md), S023 and [P104](104-post-quantum-cryptographic-migration.md) | Local sealing, authenticated context and recipient envelope profiles | Qualify recipient key binding and offline opening separately. Local sealing alone cannot make evidence readable by another node. Keep verifier keys distinct from signing keys. |
| [P011](011-federated-answer-procurement-lifecycle.md) and [P021](021-service-offers-orders-and-procurement-bridge.md) | Selected responder, offer revision, contract, acceptance and receipt where applicable | Human work can originate without a catalog offer. Document missing acceptance evidence before extending answer procurement to other work. |
| [P016](016-supervised-prepaid-gateway-and-escrow-mvp.md) | Host-owned ledger, holds, release, refunds and disputes | Reuse the execution owner's timeout cascade and reconciliation. The current hold names one payee and a procurement contract. Qualify multi-beneficiary funding separately. Never manufacture a procurement contract to unlock a payment. |
| [S028](../60-solutions/028-temporal-storage-convention/028-temporal-storage-convention.md) | Durable owner facts, atomic transitions, replay and projections | Persist first admission and payout intents at their owners. Rebuild views without replaying external effects. |

Keep validation, path selection and allocation as deterministic operations
over explicit inputs. Share their test vectors across carriers. Separate
the requester's closure from the settlement owner's per-share decisions.
Reuse the local outgoing handoff records for closure delivery. Index each
share's deadlines and transfer by its stable operation ID. On restart,
resume only outstanding work. Rebuilding an inbox must never restart an
appeal window or transfer.

### Implementing Gift-only referrals

Reuse the common parts of P109-001–004 as they become available. Either
profile can supply the first implementation. Keep one card renderer and
one set of signature, audience, expiry and forwarding checks.

1. Compare P003 identity, scope and expiry with the private request.
   Keep its question publication and answer channel out of this flow.
   Try a small inline `application/json` body in `message-envelope.v1`.
   Prove the exact signed bytes survive P060/S027 compose, S023 delivery
   and inbox readback. Verify the signed profile before enabling actions.
   Refuse mixed terms, missing or unknown profiles and stripped reward
   terms. Never infer a gift from a zero pool.
2. Reuse the pilot's route-free scoped bindings and signed handoffs for
   A → B → E. Verify the original request and each intended recipient.
   Keep contact selection in S032. Apply P047 disclosure, P076 grant and
   P060 recording checks again at dispatch. E replies directly to A by
   ordinary Messaging, correlated to the request digest. Missing authority
   stops the reply. Never borrow B's route, forward a grant or start
   P109-009 automatically.
3. Apply S028 to the [P109 admission key](#first-valid-path-per-provider).
   Bind the signed digest once. Reject changes under the same key. Show
   one actionable card across routes while preserving separate messages.
   Enforce depth on the verified handoff being extended. Reuse the sender's
   slot and handoff intent, the requester's closure intent and S027 outbox
   recovery. Recheck closure and expiry on retry. Verify A's signature
   and binding before applying closure. Preserve an early closure until
   the card can be checked and keep the decision through expiry. Bound
   pending records by local retention limits. Store no commitments to
   a winning path, sealed openings or reward evidence. Add no parallel
   queue, ledger or public directory.

### Private facts and their owners

Take the AC01 path with AC05's gift of work. E repairs the amplifier for
free. A and E sign their work agreement privately. A records the selection.
Both parties keep the agreement and the agreed completion evidence. The
settlement owner verifies only what it needs to decide the promised reward.
There is no standing offer, service order or procurement record to create.

These JSON excerpts illustrate separate views of that run. Letters stand
for request-scoped identities. Short labels stand for exact digests, opaque
local references and stable operation IDs. Values are schematic. They omit
signatures and other required fields and cannot be submitted as artifacts.
The first view belongs to E and the second travels down both branches.

```json
{
  "admission/key": ["A", "r7", "E"],
  "request/digest": "d7",
  "first/handoff": "ce",
  "first/commitment": "k7",
  "proof/ref": "local:proof7",
  "receipts": [
    {"handoff": "ce", "disposition": "first", "commitment": "k7"},
    {"handoff": "de", "disposition": "alternate", "commitment": "k7"}
  ]
}
```

```json
{
  "request/digest": "d7",
  "decision": "hired",
  "closed-at": "2027-01-10T12:00:00Z",
  "conflict-by": "2027-01-12T12:00:00Z",
  "provider/scoped-id": "E",
  "first/commitment": "k7"
}
```

This example assumes a 48-hour conflict window. The signed request sets
the duration for its search.

Store each required signed prefix once. An immutable local link to the
previous proof can share a prefix across outgoing handoffs. Resolve
and check the links locally before sending the bounded, self-contained
proof with its sealed openings. A receiver must never have to dereference
another participant's store. Each sender keeps its own outgoing edges for
closure. The receipt list above is a read view over keyed facts.

For AC01 the test ledger uses two decimal places. The settlement owner's
private plan can refer to the selection and outcome by immutable references.

```json
{
  "agreement/ref": "work7",
  "outcome/ref": "accepted7",
  "award/id": "award7",
  "benefit/id": "pool7",
  "unit": "test-ORC",
  "pool/minor": 10000,
  "allocation": "equal",
  "shares": [
    {"participant": "B", "minor": 5000, "operation/id": "op7b"},
    {"participant": "C", "minor": 5000, "operation/id": "op7c"}
  ]
}
```

Bind the award to the request and agreement once. Derive each operation
from the award, benefit and beneficiary. A second outcome for the same
work cannot create another award. A changed amount under an existing
operation ID is a conflict. Persist notices, decisions and transfers as
separate facts. Keep account bindings out of these views.

### Commit and recovery boundaries

Apply DB01–DB11 in `node:DEV-GUIDELINES.md` at each owner. Distinguish the
facts needed for recovery, pending work and rebuildable inbox or catalog
views. The following units have separate commit points.

| Owner | Commit together | On interruption |
| --- | --- | --- |
| Recipient | Unique admission key, terms digest, first proof and openings, signed receipt and return intent | Recover exact bytes. A new valid handoff adds its own receipt against the frozen commitment. |
| Sender | Fan-out slot, signed handoff and intent for the authorized recipient | Recheck consent and reconcile the same handoff with Messaging. Release once only on proven non-dispatch and durable cancellation. |
| Requester | Signed agreement, selection, closure and distribution intent | Resume outstanding edges. Never reopen selection from an empty inbox. |
| Reviewer | Report, admission time and acknowledgement intent | Recover timely reports across takeover. Confirm only from a complete record. |
| Settlement owner handling review | Active reviewer and either a verified confirmation or a takeover decision | Serialize confirmation against timeout. Resume the recorded mandate and original deadlines. |
| Settlement owner | Unique award, share plan and pending operations | Read each effect back from its owner. Keep uncertain results pending. |

For SQLite, prepare signatures and sealed bytes outside the writer lock.
Use `BEGIN IMMEDIATE` for read-before-write. Recheck the expected prior
state, expiry and authority at commit. A losing writer discards its draft
and retries against the committed first path. Only committed receipts may
leave the owner. Apply S028 within that transaction. Dispatch after commit
through Messaging or AD with a stable ID and bounded retry policy. Keep
transport retries with the carrier.

Check `node:docs/development/reuse-index.v1.json` for the owner's existing
transaction and replay helpers. If a separate private stream is needed,
compare the [Memarium owner journal](../60-solutions/002-memarium/002-memarium.md)
with the required atomic writes. Its Agent handle is restricted. A new
owner would need a separate scope and recovery contract. Keep one
authoritative history for each decision.

Reuse [S043](../60-solutions/043-horizontal-protocol-primitives/043-horizontal-protocol-primitives.md)
for causal references and execution receipts where the profile admits them.
Use [S020](../60-solutions/020-scheduler/020-scheduler.md) for due work and
[S029](../60-solutions/029-bounded-deferred-operations/029-bounded-deferred-operations.md)
for bounded waits when needed. A worker wake-up only asks the owner to
recheck the deadline. No trace, execution receipt or deferred status can
choose a path or establish that a transfer settled.

Before implementing the order-sensitive Rust transitions, reuse the
Messaging Lean pilot (`node:messaging-core/lean`) and its trace format
where applicable. Model one durable writer per key and a ledger that
recognizes stable operation IDs. Exercise both arrival orders, rollback,
replay, lost acknowledgement and a report at the cutoff. Check
that a valid path can win and that no replay can replace it or credit a
share twice. Compare the same traces with the named Rust transitions.
Verify actual crash recovery and ledger behavior separately.

See [optional service integrations](109-social-referral-chains-and-conditional-rewards/optional-integrations.md)
for purchases through Arca and Dator, evidence custody and public or
restricted listings. The pilot needs none of these extensions.

At Schema Gate, check [S019](../60-solutions/019-middleware/019-middleware.md)
and [S034](../60-solutions/034-api-surface-projection/034-api-surface-projection.md)
for every new boundary. Reuse canonical encoding and signature verification
from the owning profile. Freeze only the fields that must cross it. Keep
private joins local. Record a proposal for the owning service before
changing its contract. Generalize across services only where a second
consumer shares the relevant authority, replay and retention rules.

## Trade-offs

- The gift profile tests whether a friend can connect a request to the
  right skills among existing contacts. It cannot yet introduce strangers
  who have no authorized way to reply. That case needs P109-009.
- A first valid arrival preserves the contribution of a longer route. Choosing
  the shortest route would let a late shortcut displace earlier work. Local
  ordering is reproducible under one owner but trusts that owner.
- First arrival can encourage racing even when forwarding earns nothing
  immediately. Limit fan-out and prompts, preserve the gift path and expose
  conflicts of interest. A requester and provider can still bypass the system.
- A fixed pool bounds spending. With three intermediaries, the last can
  increase a combined share from 4/7 to 12/15 under `geometric` by appending
  a controlled identity. Under `equal` the change is 1/3 to 2/4. A provider
  inserting a final identity would obtain 8/15 or 1/4 respectively. These
  fractions precede rounding. Neither rule prevents invented identities.
- For P109-007 compare a third rule. For `n >= 1` intermediaries pay each
  `floor(pool / 2^(n-1))` minor units and return all unused units to the
  funder. Adding one identity at most preserves a single intermediary's
  combined share. A provider starting at zero can still gain. Measure the
  disincentive to longer useful paths before considering adoption.

### Anti-pyramid test

Under [SUFFICIENCY §§6.2–6.3](../../normative/50-constitutional-ops/en/SWARM-ECONOMY-SUFFICIENCY.en.md),
the rewarded contribution is a documented introduction that led to completed
work. Arrival order only resolves competing paths to the same provider.
An earlier timestamp carries no premium. The proposed pilot passes the
three §6.3 design checks under the following conditions.

1. Entry and forwarding are free. The funder supplies a fixed or capped pool
   independent of participant inflow. Only a documented introduction leading
   to qualifying work can earn a share. Recruiting or inviting earns zero.
2. Precedence applies to one request and provider. Seniority creates no
   continuing bonus, downstream claim or right to future work.
3. Stop all recruitment. Existing obligations remain payable in full from
   their agreed funding, with no contributions from new participants.

Reject any variant that fails a check. Live funding, concentration limits
and compliance with the applicable surplus policy still need P109-007.

## Failure Modes and Mitigations

| Failure | Required response |
| --- | --- |
| Gift profile unavailable or inconsistent with the signed terms | Keep the card inert. Preserve ordinary Messaging and the independent alpha release path. |
| Forged, truncated, reordered, cyclic or out-of-scope evidence | Reject before reserving priority. Preserve the ability to accept a later valid path. |
| Concurrent dispatch, redelivery or crash during admission | Serialize the durable decision. Resume from admitted input or the stored receipt without creating another winner. |
| Lost reply permission or withdrawn forwarding consent | Stop the affected operation, keep prior commitments visible and require fresh authority to resume. |
| Arbiter silent at `confirm-by` | After the inclusive cutoff, transfer review once to the designated substitute. If neither reviewer confirms, record reconciliation at `dispose-by` without paying or refunding. |
| Lost settlement acknowledgement or disputed completion | Reconcile by operation ID, freeze disputed value and expose unresolved obligations. Never infer payment from delivery. |
| Excessive propagation or disclosure | Enforce local limits and refuse expansion. A recipient can decline or block future rewarded requests independently of ordinary correspondence. |

## Open Questions

1. What evidence can constrain omission or conflicting first receipts across
   independently operated devices without exposing the social graph?
2. Which authority can reserve a pool before the beneficiaries are known?
   Compare a dedicated reservation with an atomic group of supported holds
   once the path is fixed. Until qualified, show only a promise or test funds.
3. Which acceptance and dispute procedures suit off-node work, shared projects
   or several successful providers? The first trial covers one provider.
4. Outside the controlled pilot, how will reviewers verify closure time
   and detect backdating without relying solely on A's clock?

## Next Actions

### Acceptance for Gift-only referrals

Use three independent participant nodes and the participant UI. Start with
verified contacts and directional permissions for A → B, B → E and E → A.
Run without invitations, mailbox failover, AI, procurement, balances or
reviewers. These checks gate only the gift profile. If it is incomplete,
omit it from alpha and keep ordinary Messaging available.

| Case | Stimulus | Observable pass condition |
| --- | --- | --- |
| G01 | A asks B for help with a private note. B previews and forwards to E. E offers help, then A closes the search. | E verifies A's original brief and sees only B's new note. A receives the offer once. The closure reaches B and E without naming a volunteer or quoting the reply. No agreement, award, reputation change or transfer occurs. |
| G02 | Decline locally. Separately revoke B → E before dispatch, withhold E → A and try forwarding beyond E. | Decline sends nothing. Blocked actions explain the missing permission or depth limit. No invitation, alternate route or extra disclosure occurs. |
| G03 | Lose acknowledgement and restart B. Redeliver to E, then separately authorize A → E and deliver the same request directly. | One logical forward and one actionable card survive. Each message keeps its own note. Retries reuse the slot. Neither route gains priority. |
| G04 | Deliver closure to B before queued dispatch. In a separate run let B send, then deliver closure to E before the card. Restart and replay. Try a forged closure, a stale reply and dispatch at expiry. | Only verified closure or expiry stops an otherwise authorized dispatch. Replay never reopens the card. A late message creates no active offer. Ordinary conversation retains its own grants. |
| G05 | Tamper with the brief, omit the profile, mix in a reward or replay a rewarded card as a gift. Repeat with the feature disabled. | Invalid or unsupported cards stay inert. Ordinary authorized messages still round-trip with the feature absent. |

For G03 also run AC12's four-way slot race at the sender boundary with
four distinct eligible contacts. Require at most three disclosures across
restart. Only proven non-dispatch plus durable cancellation frees a slot.
This check needs no additional live nodes or reward-pilot enrollment.

### Acceptance for competing paths

Run five independent participant profiles with scoped roster bindings,
authorized adjacent sends, agreed private receipt and closure channels,
an independent arbiter, a substitute and isolated test balances. Verify
the enrolled review routes and grants in both directions. Exercise AC09
separately without prior E-to-A consent. Use Messaging and control delivery
order at the carrier boundary. Inspect committed receipts, readback and
ledger effects. Never seed a winner by editing the database. Advance the
test clock across each share's deadlines independently.

AC12 uses direct delivery in the pilot. Only when
[S027-013](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#offline-mailbox-failover)
is available, repeat revocation after mailbox deposit but before delivery.
The slot stays spent and the deposit gives no priority. This variant
does not gate P109-003 or pilot qualification.

```mermaid
flowchart LR
    A[Requester A] --> B[Contact B] --> C[Contact C] --> E[Provider E]
    A --> D[Contact D] --> E
```

| Case | Stimulus | Observable pass condition |
| --- | --- | --- |
| AC01 | A offers 100.00 test ORC with default shares. Deliver A → B → C → E first. Restart E after commit and before acknowledgement. Redeliver, then deliver A → D → E. E volunteers, A selects E and accepts the completed work. | E returns the same first receipt to C on replay and an alternate receipt to D with the same commitment. B and C each receive 50.00 once after qualification and their respective windows. D receives zero. Total debit is 100.00. |
| AC02 | Use a fresh request, deliver the shorter route first and reverse the sender timestamps. | D receives 100.00. B and C receive zero. Reopening or replying to a later copy cannot switch the path. |
| AC03 | Release both valid attempts together, force both possible commit orders in separate runs and interrupt one before commit. | Exactly one durable path per run, matching the first successful commit. A rolled-back attempt has no precedence. No mixed path or double award survives replay. |
| AC04 | Deliver an invalid path first, then a valid one. Try a changed reward under the same ID, a loop via a second route for B, an unlisted peer, a binding for another request and a proof for another recipient. Inspect E's copy. | E verifies earlier signatures without B's route, account or address book. Only verified next-peer bindings extend the path. Invalid inputs gain no priority. Conflicts cannot overwrite an accepted request or trigger payment. |
| AC05 | Let D and E both volunteer. Select E even if D volunteered first. Repeat with a direct provider, an unpaid introduction and a volunteer doing the work for free. | Only the chosen provider's first path qualifies. A direct match has no intermediaries. An unpaid introduction creates no referral hold or transfer. Free work can still trigger a promised fixed referral reward. |
| AC06 | Revoke consent before a queued forward, withhold reverse permission, expire or cancel the search, then contest an agreed job. | No unauthorized dispatch or reply. No new agreement after closure. Existing obligations survive and contested funds stay frozen until resolution. |
| AC07 | Lose a payout acknowledgement after the first credit. Restart the settlement owner and replay the completion twice. | One award, one transfer per entitled beneficiary, conserved minor units and stable references. Pending outcomes reconcile before any retry. |
| AC08 | Check the 120.00 geometric example and split 100 minor units equally three ways. Test waiver and disqualification. In separate two-person vectors apply 500 basis points to 19999 and 30000 minor units with cap 1200. Inspect the agreement preview. | Geometric matches the example. Equal gives 34, 33, 33. Disallowing the first returns 34 to the funder, leaving 33 and 33. Only a voluntary waiver permits donation. Percentage pools are 999 and 1200, split 500/499 and 600/600. Reject mixed units. Show the fee inference warning before agreement. |
| AC09 | Optional first contact. Remove E-to-A consent. Try a substituted locator, a mismatched code, refusal and approval. Race withdrawal against hiring in both orders, including cached routes. Repeat under ordinary open and code-required policies with one or several codes. | Reject mismatches before presentation. Only the contact request reaches A before approval. Withdrawal first blocks hiring across restart. Agreement first preserves obligations. Ordinary policy, other codes, prompts and grants survive. Retiring the last required code leaves ordinary new requests closed. |
| AC10 | After B forwards to C, take B offline through selection. Restart C. Repeat with a missing, swapped or unreadable sealed opening. Restore B and replay closure. | A verifies every prefix and can hire E without contacting B. Invalid openings prevent hire. Relays cannot read another participant's opening. B resumes delivery to C. Both branches receive the same signed closure without a path or price. No payment step is required. |
| AC11 | Deliver work under `self-confirmed`. Keep A silent. Observe the deadline before and after the owner commits release. Replay release and late acceptance. Separately test missed work, refund, open dispute, review and a final decision confirming completion. | No award from time alone or a nonqualifying outcome. Confirmed auto-release or a qualifying final resolution yields one award per agreement with the same shares as AC01. No second confirmation from A is needed. |
| AC12 | E declines C's path, then reconsiders after D's introduction. Race four recipients for three slots. Revoke consent before dispatch, after direct delivery and with an unknown send result in separate runs. Restart and replay cancellation. Limit depth to one intermediary and include a private note. | C's path retains priority. Only a proven unsent, permanently cancelled handoff frees one slot once. The cancelled send cannot resume. Direct delivery consumes the slot. Uncertain dispatch prevents replacement. Retries reuse slots. No fourth disclosure or extra hop. Earlier notes, address books, rosters and payout accounts stay private. |
| AC13 | Stop new enrollment before the AC01 job completes. Replay with only introductions and no completed work. Repeat a new job with the former winner absent. | No entry fee or recruitment payment. The original job remains payable from its pool. Introductions alone earn zero and earlier winners have no claim on the new job. |
| AC14 | E acknowledges C first but presents D's path to A. Silence E after hire. C sends E's receipt and A's closure via ordinary Messaging to the enrolled arbiter. Repeat with recusal, a missing grant, an honest alternate, another provider, an unreachable losing branch and no hire. | C detects the mismatch through B and receives a signed admission acknowledgement. The reviewer verifies the conflict without D's receipt. Recusal uses the authorized substitute. Missing permission blocks the affected send. No false review from a shorter prefix, another provider, a matching alternate, a silent losing branch or no hire. |
| AC15 | On the AC01 path delay B's notice past its deadline while C has timely notice. Also try B offline with timely private availability but no acknowledgement. Exercise exact deadlines, a path conflict, recusal and crash during final credit. | B and C can retrieve signed outcomes and individual decisions. Notice and challenge at their limits count. Missing notice for B alone sends only B's share to independent review. C receives 50.00 on schedule. Unclaimed undisputed credit posts once by the cutoff. A path conflict holds all affected shares. Neither party judges the case. |
| AC16 | Complete work before `conflict-by`. Admit C's AC14 report exactly at the cutoff. Repeat with a late report, no conflict, replayed closure and both deadline orders. Confirm exactly at `confirm-by`, then separately silence the arbiter through restart. Try a late primary reply and silence from both reviewers. | Timely confirmation prevents takeover. On timeout the substitute takes over once and preserves the timely conflict. Late evidence takes the appeal route. Replay preserves deadlines. A cleared share pays once after both windows and valid confirmation. Missing confirmation at `dispose-by` yields reconciliation and zero transfers or refunds. |

For AC16 also try a 30-day conflict window and a one-day confirmation
window. Reject disposition offsets of 30 and 31 days before signing.
With a seven-day challenge offset, accept a 32-day disposition offset
and complete work the day after closure. Repeat with a challenge offset
equal to the disposition offset and require rejection. With no reports
and a silent primary, verify that the substitute's signed confirmation
allows an otherwise eligible share to settle once.

### Implementation tracker

All work below is prospective. Run the smallest complete development path
before a fresh formal acceptance run. Keep implementation, component tests,
multi-node evidence and public readiness distinct.

The [optional checks R1–R4](109-social-referral-chains-and-conditional-rewards/optional-integrations.md#service-integration-checks)
apply only to the corresponding branches of P109-008 and P109-010–012.

P109-013–015 form an independent, optional alpha branch. Neither alpha
release nor P109-006 depends on it. Passing G01–G05 establishes no
reward-pilot qualification.

| ID | Task | Dependencies | Status | Acceptance |
| --- | --- | --- | --- | --- |
| P109-001 | Map owners and freeze the minimal referral profile | P003, P060 | todo | Before Schema Gate map pilot examples to existing operations, private facts or contract gaps. Specify route-free bindings, verifier keys and sealed openings, signed closure, `conflict-by`, `confirm-by`, reviewer enrollment and takeover, pre-signing deadline checks, slot release, retention and refusal vectors. Reserve optional invitation binding. Plan the admission and settlement model traces. P077 is advisory. |
| P109-002 | Deliver and render a passive request card | P109-001, S027 send/readback, S023 | todo | Verify body round trip, signatures, explicit actions, refusal and local disclosure in AC06, AC08 and AC12. Use existing contacts without invitation services or fixtures. |
| P109-003 | Admit and forward bounded paths | P109-002, S028 | todo | Check the admission and forwarding observations of AC01–AC04 and direct-only AC12. Compare model and implementation traces. Prove atomic precedence, portable keys, sealed openings, limits and recovery. Verify bounded point reads as history grows. |
| P109-004 | Bind work under existing consent and distribute closure | P109-003, P011 | todo | Exercise selection and consent in AC05–AC06. Pass AC10 and AC14 through signed closure, ordinary Messaging to the enrolled reviewer and independent verification. Require no allocation or payout decisions. |
| P109-005 | Allocate, notify and reconcile test rewards | P109-004, P016 | todo | Run AC08 fixed and percentage allocation vectors after P109-001. Own all share decisions, notices, review and payment checks in AC01–AC08 and AC11–AC16. Compare payout traces with the model. Prove deadline validation before signing, reviewer takeover, automatic release, conservation and recovery. |
| P109-006 | Qualify the existing-consent race | P109-005 | todo | Replay AC01–AC08 and AC10–AC16 through real Messaging in both arrival orders with invitations and mailbox failover disabled. Record refusals, recovery, anti-pyramid checks and redacted balance deltas. |
| P109-007 | Decide live funding and anti-collusion controls | P109-006, P016 | deferred | Prove reservations, release, disputes and refunds. Compare equal, geometric and the per-head halving rule with an extra identity controlled by an intermediary or provider, including rounding and unused funds. Evaluate P015, concentration, recourse and §§6.2–6.3 before live use. |
| P109-008 | Extend benefits and carriers selectively | P109-006, relevant owners, P109-010 for service benefits, P109-007 for live value | deferred | Each added rail proves authority, partial failure and fulfillment independently. Each carrier repeats precedence and disclosure tests. For a service benefit pass the redemption part of R2. |
| P109-009 | Enable optional first contact | P109-004, P058-022, S027-017 | todo | Freeze the private invitation and withdrawal binding with P058 and P076. Pass AC09 through the participant UI. This branch is independent of test settlement and never gates P109-006. |
| P109-010 | Link a real catalog order to a private agreement using test balances | P109-006, P021, S003, S004, S033 | deferred | Pass R1 through ordinary service operations. If a workflow needs external fulfillment, pass the decision part of R2. Document any missing scoped read with the buyer host owner. |
| P109-011 | Evaluate optional evidence storage and recovery | P109-006, S023, S028, S008 for remote recovery | deferred | Close the [v2 retention gap](109-social-referral-chains-and-conditional-rewards/optional-integrations.md#p109-011-retention-gap) and pass R3. V1 lacks independent claims. Prove coverage beyond the 30-day ceiling where necessary, scoped release and recovery. Check P088-007 and require a recoverable P104 profile for new remote copies. Keep admission independent of remote custody. |
| P109-012 | Evaluate opt-in public or restricted discovery | P109-006, relevant publication owners | deferred | Pass R4 for the intended audience. Compare a comment or scoped notice with the need for an indexed demand profile. Document a second consumer and missing operations before extending P067. |
| P109-013 | Define the signed gift profile and passive card | P003, P060, P037, S027 send/readback, S023 | todo | Map shared request fields and proof bindings at Schema Gate. Prove the G01 card round trip and G05 refusals through ordinary Messaging. |
| P109-014 | Forward gifts and return offers under existing consent | P109-013, S032, P076, S028 | todo | Pass G01–G04 for scoped handoffs, direct replies, slot limits, closure and restart. Reuse carrier recovery and compare any new order-sensitive transitions with the Messaging model traces. |
| P109-015 | Qualify the optional alpha experience | P109-014 | todo | Pass [G01–G05](#acceptance-for-gift-only-referrals) through the participant UI. Check privacy and the absence of economic effects. Verify ordinary Messaging independently with the profile omitted. |
