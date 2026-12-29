# Supervised Prepaid Gateway and Escrow MVP

Based on:
- `doc/project/30-stories/story-001-swarm-node-onboarding.md`
- `doc/project/30-stories/story-004-pod-client-onboarding.md`
- `doc/project/40-proposals/011-federated-answer-procurement-lifecycle.md`
- `doc/project/60-solutions/000-node/000-node.md`
- `doc/normative/30-core-values/en/CORE-VALUES.en.md`
- `doc/normative/50-constitutional-ops/en/SWARM-ECONOMY-SUFFICIENCY.en.md`
- `doc/normative/50-constitutional-ops/en/UNIVERSAL-BASIC-COMPUTE.en.md`

## Status

Proposed (Draft)

## Date

2026-03-28

## Implementation Status

The buyer-host service-order closeout slice is implemented as of 2026-08-15.
For both local and remote Dator execution, the buyer host owns hold creation,
result admission, release/refund/freeze transitions, terminal receipt creation,
and replay recovery. Broader gateway payout, federation-scale high availability,
and richer arbiter policy remain outside this slice.

## Executive Summary

Orbiplex already has a procurement lifecycle with explicit offers, contracts, and
receipts, but it still lacks a concrete MVP payment rail for priced work between
participants.

The decision of this proposal is:

1. paid task execution in MVP should run on a supervised federation-local prepaid
   ledger rather than on smart contracts or a crypto-native public rail,
2. economic balances must remain separate from reputation and procedural power,
3. the settlement path should use explicit escrow holds, dispute windows, and
   auditable gateway receipts for fiat-to-credit conversion,
4. the protocol core should continue to stay rail-neutral, while the first concrete
   MVP rail is `host-ledger`.

This keeps the system aligned with the current values corpus:

- reputation remains a safety and routing instrument rather than money,
- economic reward remains auditable but barred from procedural power,
- and the first useful marketplace flow can ship without forcing Orbiplex into a
  crypto-asset or smart-contract-first posture.

## Context and Problem Statement

The current corpus already covers:

- priced responder offers,
- procurement contracts,
- procurement receipts,
- `host-ledger` as an admissible settlement rail,
- a warning that protocol-external payment execution is outside the current Node core,
- the barrier against converting economic reward into procedural power.

What remains underspecified is the first concrete payment model that lets:

- user `A` hold a prepaid balance,
- reserve funds for an accepted offer from node `G`,
- keep the funds blocked while work is delivered,
- release or refund those funds deterministically,
- and account for fiat ingress and egress through trusted gateway nodes.

Without that model:

- `payment/amount` and `payment/currency` stay nominal rather than operational,
- escrow behavior becomes implementation folklore,
- double-spend and timeout behavior remain ambiguous,
- and the bridge between fiat and internal settlement units remains unaudited.

## Goals

- Define the first concrete MVP rail for paid procurement.
- Preserve the current procurement artifacts rather than replacing them.
- Keep economic accounting separate from reputation accrual.
- Support both `full-node` / `hybrid` and later `pod-client` participation.
- Make fiat entry and exit auditable through explicit gateway artifacts.
- Keep the trusted operational core small enough for one federation to run today.

## Non-Goals

- This proposal does not define a decentralized smart-contract rail.
- This proposal does not define cross-federation settlement portability.
- This proposal does not define a final legal or tax compliance model for each
  jurisdiction.
- This proposal does not yet freeze organization-subject identity semantics such as
  `org:did:key:...`; that should be handled in a later identity-focused proposal.
- This proposal does not make `UBC` spendable for market procurement.

## Decision

Orbiplex should adopt the following MVP settlement model for priced task execution:

1. a federation runs one authoritative supervised settlement ledger for MVP,
   where "one authoritative ledger" means one logical settlement authority and
   single-writer source of truth rather than necessarily one physical host or one
   process,
2. users and responders transact in a federation-defined internal unit, with the
   reference MVP symbol `ORC` ("Orbiplex Credit"),
3. prepaid balances are funded and redeemed only through trusted gateway nodes,
4. contract execution reserves funds through an explicit escrow hold,
5. settlement uses a dispute window and timeout cascade rather than immediate release,
6. reputation updates remain optional and separate, emitted through
   `reputation-signal.v1` from settlement facts rather than embedded into them.

## Proposed Actors

- `payer`: the asking participant or hosted user whose balance funds the work.
- `payee`: the responding participant that receives settlement for successful
  delivery.
- `gateway node`: a trusted node that converts external money into internal credits
  and optionally back out again.
- `escrow supervisor node`: a trusted node that manages holds, releases, refunds, and
  dispute transitions.
- `arbiter`: an optional actor that resolves disputed or high-stakes settlement.

For MVP, `gateway node` and `escrow supervisor node` MAY be the same operational
service or the same umbrella-organization node class.

## Deferred Deployment Topology Note

MVP does not freeze a concrete HA deployment profile beyond one logical settlement
authority and no split-brain behavior inside one federation.

The storage backend itself should remain replaceable as long as it preserves the
contract semantics above the storage line: append-only settlement facts, atomic hold
creation, deterministic release/refund, and no split-brain settlement authority. In
practice, a future backend swap to MariaDB or a similar replicated relational engine
is admissible if it improves replication, failover, and read scaling without
changing the protocol-visible artifacts.

## Core Model

### 1. Economic Unit

The protocol-visible procurement unit remains an internal settlement symbol, not a
fiat currency.

Reference MVP symbol:

- `ORC`

The protocol should treat `payment/currency = ORC` as the only unit it needs to
understand. Fiat pricing, spreads, and exchange policies remain gateway-local and are
audited through gateway artifacts rather than pushed into the procurement core.

`ORC` uses a fixed decimal scale of `2`. Protocol-visible integer amount fields
therefore carry ORC in minor units, where `1 = 0.01 ORC`, `100 = 1.00 ORC`, and
`1234 = 12.34 ORC`. Human-readable rendering should use `major.minor ORC`, for
example `0.00 ORC` or `12.34 ORC`.

Voluntary exchange still means that a gateway, escrow operator, or provider MAY
refuse a priced path, restrict regions, restrict account classes, or disable one
rail altogether. The protocol should not force a sale. What it must force is the
boundary shape of that refusal: policy-facing `manual-review-only` or `blocked`
paths must remain bounded, auditable, and discloseable rather than collapsing into
opaque operator grace.

### 2. Account Ownership

The settlement ledger should attach balances to accountable participation subjects,
not to raw infrastructure routing ids.

For MVP, the primary ownership shapes are:

- `participant-id`
- `pod-user-id` when a hosted-user flow is involved

The ledger should not treat `node-id` as the economic owner by default, because
`node-id` is the routing and hosting role, not necessarily the spending subject.

### 3. Ledger as Facts, Not Hidden Mutable State

The settlement subsystem should expose:

- an account artifact naming the account and its owner,
- a hold artifact naming reserved funds,
- transfer artifacts naming actual internal movements,
- gateway receipts naming fiat ingress or egress.

The balance itself is therefore a read model derived from append-only facts rather
than the sole source of truth.

## New MVP Artifact Family

The recommended new artifact family is:

1. `ledger-account.v1`
2. `ledger-hold.v1`
3. `ledger-transfer.v1`
4. `gateway-receipt.v1`
5. `community-pool-disbursement.v1`

### 1. `ledger-account.v1`

Purpose:

- identify the settlement account,
- bind it to a participant or hosted-user owner,
- declare ledger scope, unit, purpose, and status.

Semantic minimum:

- `account/id`
- `account/purpose`
- `owner/kind`
- `owner/id`
- `federation/id`
- `unit`
- `status`
- `created-at`

The first MVP should explicitly admit a `community-pool` account purpose. That
pool remains an ordinary ledger account owned by an accountable federation or
organization subject rather than a magical balance class. What differs is its
disbursement control: in MVP the community-pool should be spendable only through
a council-controlled path with explicit audit basis on every outflow.

### 2. `ledger-hold.v1`

Purpose:

- reserve funds before work begins,
- define dispute and timeout semantics,
- provide the anchor for release or refund decisions.

Semantic minimum:

- `hold/id`
- `account/id`
- `contract/id`
- `amount`
- `unit`
- `status`
- `created-at`
- `work-by`
- `accept-by`
- `dispute-by`
- `auto-release-after`

Recommended MVP states:

- `active`
- `disputed`
- `released`
- `partially-released`
- `refunded`
- `expired`

### 3. `ledger-transfer.v1`

Purpose:

- record actual internal movement of value,
- bind the movement to a hold, gateway event, or administrative correction,
- distinguish release, refund, and other transfer classes.

Semantic minimum:

- `transfer/id`
- `kind`
- `from/account-id`
- `to/account-id`
- `amount`
- `unit`
- `created-at`
- optional `hold/id`
- optional `contract/id`
- optional `gateway-receipt/id`

The MVP transfer kind set should reserve at least:

- `top-up-credit`
- `escrow-hold`
- `release`
- `partial-release`
- `refund`
- `payout-debit`
- `adjustment`

### 4. `gateway-receipt.v1`

Purpose:

- audit the crossing between external money and internal credits,
- record which gateway node performed that crossing,
- preserve the rate or policy reference used by the gateway,
- make any ingress fee explicit rather than hiding it inside the rate.

Semantic minimum:

- `receipt/id`
- `gateway/node-id`
- `direction` (`inbound` or `outbound`)
- `external/amount` (gross)
- `external/currency`
- `fee/external-amount`
- `fee/rate`
- `fee/destination-account-id`
- `net/external-amount`
- `rate/applied`
- `internal/amount` (net credited to `account/id`)
- `internal/fee-amount`
- `internal/currency`
- `account/id`
- `ts`
- `external/payment-ref`
- `gateway-policy/ref`
- optional `exchange-policy/ref`

For MVP this fee should remain ingress-only and fixed by `gateway-policy.v1`,
while payout-side fees stay deferred. The first useful top-up path is therefore:

1. receive one gross external payment,
2. emit one `gateway-receipt.v1` carrying gross, fee, net, and applied rate,
3. atomically record two internal transfers:
   - net credit to the participant or hosted-user account,
   - fee credit to the `community-pool` account.

This keeps the procurement path and escrow hold logic net-based while making the
community contribution explicit and immediately separated from operator revenue.

`gateway-receipt.v1` should also be signed by the serving gateway node using the
same stack as the rest of the protocol family:

- `orbiplex-gateway-receipt-v1\x00 || deterministic_cbor(payload_without_signature)`

This keeps gateway fee and rate disclosures auditable as first-class signed facts
rather than as mutable gateway-local hints.

### Value ingress paths

Two paths exist for value to enter the system via `gateway-receipt.v1`:

**Automated gateway path** — an external payment processor confirms a
transaction; the gateway node signs the receipt and applies it to the ledger.
Participants: external processor · gateway node · ledger.

**Sovereign manual path** — no external processor is involved. An operator
holding a key at the highest trust level (IAL5, sovereign operator) attests
that value was received out-of-band and signs the receipt directly.
Participants: sovereign operator · ledger.

The receipt artifact is identical in both cases. The difference is the
signer and the verification of their authority.

### 5. `community-pool-disbursement.v1`

Purpose:

- record one council-approved outflow from the `community-pool`,
- name the destination account and allowed public purpose,
- preserve explicit basis and the resulting `ledger-transfer.v1` anchor.

Semantic minimum:

- `disbursement/id`
- `pool/account-id`
- `destination/account-id`
- `amount`
- `unit`
- `purpose`
- `basis/refs`
- `approved-by/id`
- `approved-at`
- `ledger-transfer/id`
- `signature`

In MVP this artifact should remain narrow:

- approved only by canonical `council:did:key:...`,
- council-signed only; federation treasury co-signing is post-MVP,
- limited to `ubc-subsidy`, `infrastructure-support`, and `emergency-relief`,
- explicitly not used for governance rewards, creator credits, or reputation.

## Extensions to Existing Procurement Artifacts

### `procurement-contract.v1`

The current contract artifact should remain the business contract boundary, but it
should gain explicit settlement bindings:

- `payer/account-ref`
- `payee/account-ref`
- `escrow/node-id`
- `escrow/hold-ref`
- `deadlines/work-by`
- `deadlines/accept-by`
- `deadlines/dispute-by`
- `deadlines/auto-release`

The current single `deadline-at` is too coarse for a hold-based procurement flow.

`payer/account-ref` and `payee/account-ref` should be canonical role-prefixed
settlement subject references such as:

- `participant:did:key:...`
- `org:did:key:...`

The role is already carried by the identifier prefix, so dedicated
`payer/kind` or `payee/kind` fields would only duplicate information and create
drift risk.

### `procurement-receipt.v1`

The current receipt should remain the auditable procurement outcome, but it should be
able to point clearly at settlement facts:

- `settlement/ref` should resolve to the release/refund outcome in the supervised
  ledger or a gateway-side payout record,
- `outcome` should remain contract-terminal rather than being overloaded with all
  escrow-state detail.

## MVP Lifecycle

The recommended happy path is:

1. the payer tops up `ORC` through a gateway node,
2. the gateway emits `gateway-receipt.v1`,
3. the supervised ledger atomically records:
   - net account credit for the payer,
   - fee credit for the `community-pool`,
4. the payer selects an offer,
5. settlement precheck confirms sufficient available balance,
6. the escrow supervisor creates `ledger-hold.v1`,
7. `procurement-contract.v1` binds to that hold,
8. the responder delivers the work,
9. the acceptance window opens,
10. one of three things happens:
    - payer confirms -> release,
    - payer opens dispute -> arbiter review,
    - payer is silent until timeout -> auto-release,
11. the ledger records release or refund through `ledger-transfer.v1`,
12. `procurement-receipt.v1` records the terminal contract outcome.

Community-pool outflows remain outside this procurement happy path. When needed,
they should form a separate council-approved flow:

1. a council-approved basis is established,
2. `community-pool-disbursement.v1` is signed,
3. one `ledger-transfer.v1` records the actual outflow,
4. the disbursement artifact points back to that transfer.

The MVP lifecycle ends at `procurement-receipt.v1`. Payout to external money is
deferred until a separate compliance review; the first MVP supports top-up only and
keeps egress fee explicitly `null`.

### Buyer-host closeout authority

For a buyer-local service order, the buyer host is the only component authorized to
mutate the settlement ledger or author the terminal procurement receipt. `Arca`
orchestrates and transports intent, while `Dator` reports provider execution facts.
A terminal `service-order.result.v1` delivered through Artifact Delivery is an input
to buyer-host admission, not a settlement command.

Provider-reported `settlement/refs`, `hold/ref`, and `receipt/ref` values are
diagnostic claims only. The buyer host MUST derive authoritative settlement joins
from its own durable service-order, execution, hold, and dispatch-correlation state.

### Closeout transition table

| Current buyer-host state | Admitted fact or action | Execution outcome | Hold outcome | Receipt outcome |
| --- | --- | --- | --- | --- |
| Remote dispatch prepared, active hold | AD result `completed` | awaiting acceptance or manual release | remains active | pending |
| Awaiting acceptance/manual release | payer accepts or operator releases | released | released to payee | terminal success receipt |
| Remote dispatch prepared, active hold | AD result `failed` | failed | refunded to payer | terminal failure receipt |
| Remote dispatch prepared, active hold | AD result `rejected` | rejected | refunded to payer | terminal rejection receipt |
| Dispatch prepared, active hold | AD enqueue or local executor failure | failed | refunded to payer | terminal failure receipt |
| Active execution | `work-by` expires | expired | refunded to payer | terminal expiry receipt |
| Awaiting acceptance | dispute opens | disputed | frozen | pending until resolution |
| Disputed | arbiter resolves for payer | rejected | refunded to payer | terminal dispute receipt |
| Disputed | arbiter resolves for payee | released | released to payee | terminal dispute receipt |
| Terminal result already admitted | same artifact digest is replayed | unchanged | unchanged | unchanged (`already-present`) |
| Terminal result already admitted | different digest uses the same request/correlation | refused | unchanged | unchanged |

Admission MUST validate request id, correlation id, workflow lineage, service type,
provider participant, provider node, source peer, schema, payload digest, and artifact
size before any settlement effect. The source peer MUST come from host-owned Artifact
Delivery admission provenance. A module-relayed `source/peer` field is diagnostic and
MUST NOT authorize settlement. The host issues a one-shot token bound to the acceptor,
artifact schema, and digest, and consumes it when admitting the result.

Terminal rejection versus retryable host failure is an explicit admission datum with
a stable reason code. Arca MUST NOT derive retry policy by matching error text. An
explicit unsupported `answer/format` fails closed; only an absent format uses the
documented `json` default.

Under `manual-review-only`, releasing the buyer-host execution settles the hold and
authors the terminal receipt. It does not implicitly resume an orchestration run
that Arca has already paused; workflow resume is a separate explicit transition.
Because this path already requires an operator release decision, it does not also
open the payer-dispute transition reserved for `AwaitingAcceptance`.
The paid three-node Story-009 acceptance proves this boundary with buyer Arca on
node A and Dator providers on nodes B and C.

### Durability and replay invariant

Closeout is an idempotent fact projection rather than a sequence of untracked
mutations. Durable correlation and candidate execution/ledger/receipt records are
written before the corresponding live read model is replaced. Repeating an accepted
result or release/refund action therefore restores any missing trace projection
without issuing a second transfer. Restart replay MUST reconstruct the same terminal
execution, hold, receipt, and result-admission state.

## Dispute Window and Timeout Cascade

MVP should explicitly support the following operational sequence:

`hold -> delivered -> acceptance window -> release/refund`

with a dispute branch:

`hold -> delivered -> dispute -> arbiter review -> release/refund`

The MVP dispute policy is the smallest acceptable arbiter policy: one arbiter, an
appeal path, and an audit trail. Multi-arbiter or federation-level arbiter policy is
post-MVP.

The timeout cascade should be explicit and contract-bound:

- `work-by`: responder delivery deadline,
- `accept-by`: payer acceptance deadline,
- `dispute-by`: last moment for opening a formal dispute,
- `auto-release`: moment when escrow resolves automatically if the required prior
  conditions are met and no dispute is open.

This avoids deadlocks and griefing through indefinite fund blocking.

## Partial Release Reservation

MVP should reserve the data shape for partial release even if the first shipped UI
supports only simple cases.

Reason:

- real delivery can be partial,
- later introduction of partial settlement is expensive if the hold and transfer
  family assumes only binary outcomes,
- and arbiters otherwise need ad hoc manual bookkeeping that should belong in the
  ledger model.

## Single-Ledger Assumption

The explicit MVP assumption is:

> One federation uses one authoritative supervised settlement ledger for prepaid
> balances, holds, and internal transfers.

This means:

- double-spend prevention is achieved through ordinary serializable ledger
  operations,
- not through distributed consensus among many equal supervisors,
- and federation-scale multi-supervisor split-brain handling is deferred to
  post-MVP work.

## Proposed referral settlement

[P109-005 and P109-007](109-social-referral-chains-and-conditional-rewards.md#implementation-tracker)
separate a test allocation from live settlement. A V1 hold binds one payee
and one procurement contract. A pool for intermediaries whose identities are
initially unknown needs its own funding decision. Reuse the ledger owner's
release, freeze, refund and reconciliation boundaries. A committed automatic
release under `self-confirmed` qualifies on the same terms as an accepted
job. Verify the release against the terminal receipt before evaluating the
award. A provider payment cannot double as proof that the intermediaries
received their shares.

## Proposed private benefit settlement {#private-benefits}

[P114-005](114-private-reputation-and-benefits-across-nyms.md#settlement)
requires a separate decision on pooled funding and single-use redemption.
The host still knows the account owner. Keep public author IDs, act
digests and issuance references out of postings and annotations.
The MVP hold binds a known payee and contract. Neither a fictitious
contract nor an administrative adjustment may stand in for admission
of a new transfer class. Use synthetic ORC balances for PB06–PB07.
In the first
[PB07 run](114-private-reputation-and-benefits-across-nyms.md#boundary-cases),
resolve competing withdrawal and issuance requests at the source.
Later corrections need a separate remedy. Only a separately admitted
status profile checks for individual withdrawal at posting. Keep source
share references and private cap handles out of the ledger.
Reconcile uncertain postings before closing the shared pool. Return
only the verified residual. An issuer cannot infer the unspent part
of a particular blind award from missing receipts. Creator credits need their
own admitted instrument and cannot be booked as ORC by renaming a unit.

## Separation from Reputation

Settlement facts and reputation facts should remain distinct artifacts.

Allowed pattern:

- a successful or disputed settlement MAY cause a separate `reputation-signal.v1`,
- that signal SHOULD reference the underlying `procurement-receipt` or dispute
  artifact through `basis/refs`,
- and consumers remain free to ignore, weight, or validate such signals under local
  policy.

Disallowed pattern:

- deriving governance weight directly from economic balance,
- collapsing a settlement receipt into a reputational verdict,
- or making credits a shortcut to procedural power.

## Relation to `UBC`

`UBC` remains a protective floor of participation and care. It must not become the
general spendable balance used to buy market work.

The settlement rail defined here is therefore:

- separate from `UBC`,
- separate from `creator credits`,
- and suitable for priced procurement rather than constitutional protection floors.

This separation does not suspend dignity-safe access constraints. The settlement rail
may refuse a transaction, but it must not condition access on humiliation,
self-abasement, emotional dependency, or other non-policy personal submission.
Manual review remains admissible only when bounded by policy, case, or exception and
when its practical impact is auditable through settlement-facing disclosures.

## Trade-offs

1. Supervised ledger vs smart contracts:
   - Benefit: practical MVP, simpler reversals, clearer operator accountability.
   - Cost: less decentralization and more trust in umbrella-operated nodes.
2. Rail-neutral protocol core vs one concrete MVP rail:
   - Benefit: keeps the core portable while still letting product scope move.
   - Cost: some semantic duplication between generic procurement and rail-specific
     settlement artifacts.
3. Separate gateway and escrow artifacts vs one overloaded receipt:
   - Benefit: better auditability and cleaner role boundaries.
   - Cost: more schema surface and more joins in tooling.
4. Single authoritative ledger vs multi-supervisor federation:
   - Benefit: simpler atomicity and faster MVP delivery.
   - Cost: federation-scale resilience is deferred.

## Open Questions

No unresolved questions remain for this proposal slice. The decisions below
record the approved defaults.

Resolved 2026-07-04:

1. MVP permits top-up into the system only. Payout to external money is deferred
   until after a separate compliance review.
2. Egress fee remains explicitly `null` through the first MVP. A later payout-fee
   patch defines payout-side fees after the inbound path stabilizes.
3. The first community-pool remains council-controlled for MVP. A
   multi-approver treasury path is a next-phase extension.
4. `community-pool-disbursement.v1` stays council-signed in MVP. Federation
   treasury co-signing may be admitted in a later phase.
5. The smallest acceptable arbiter policy for disputes under `host-ledger`
   settlement is a single arbiter with an appeal path and audit trail.

## Remaining Actions

1. Add the separately governed external-money payout and payout-fee slice after its
   compliance review.
2. Define a federation-scale HA profile that preserves one logical settlement
   authority without split brain.
3. Extend the MVP single-arbiter policy only through a later, explicitly accepted
   multi-arbiter proposal.
4. Keep organization-subject rollout and community-pool treasury co-signing in their
   existing separate workstreams.
