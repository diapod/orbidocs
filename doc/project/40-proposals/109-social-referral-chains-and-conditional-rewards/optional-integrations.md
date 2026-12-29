# P109 – Optional service integrations

Status: **Deferred design options**

Date: **2026-12-13**

Based on:
- [P109 – Social Referral Chains and Conditional Rewards](../109-social-referral-chains-and-conditional-rewards.md)
- [P021 – Service orders](../021-service-offers-orders-and-procurement-bridge.md)
- [P067 – Shared Offer Catalog](../067-shared-offer-catalog-over-agora.md)

These notes cover the service benefit in P109-008 and the optional work
in P109-010–012. The [pilot and tracker](../109-social-referral-chains-and-conditional-rewards.md#implementation-tracker)
remain independent of these integrations. Reuse an existing service through
its operations. Each extension below needs a decision by the owning service.
The JSON excerpts illustrate joins and payloads, with symbolic references.

## Buying an existing service

Suppose E also offers text editing. A wants that service after a private
introduction. Use the existing exchange for the purchase. Keep the link
between E's scoped identity and the seller private to authorized parties.

1. [Dator](../../60-solutions/004-dator/004-dator.md) owns E's standing offer
   and its revisions. For shared discovery, reuse its signed `offer-snapshot`
   on Agora and the [P067](../067-shared-offer-catalog-over-agora.md)
   projection. The [shared catalog](../../60-solutions/033-shared-offer-catalog/033-shared-offer-catalog.md)
   checks publisher authority and provider signature. Local publication,
   relay admission and visibility in a particular catalog are separate facts.
2. Query `GET /v1/enact/service-catalog` through the authorized catalog or
   [Arca](../../60-solutions/003-arca/003-arca.md). Filter by service type
   and provider. Use the returned provenance to inspect a candidate. Before
   hiring, require E's authorized binding to the provider and agreement on
   the exact signed revision, inputs, units, price, currency and disclosure.
   Never let a workflow silently substitute another provider.
3. Keep the purchase separately authorized. Arca can submit the selected
   order through `POST /v1/service-orders`. Reuse P021 admission and the
   host's retained revision. Refuse stale, withdrawn or mismatched offers
   before purchase. If the agreed order cannot open, record that failure
   against the agreement and resolve it under its terms. Preserve priority.
   Forward only the agreed service input. Exclude referral proofs, codes
   and account mappings from order input, annotations and workflow traces.

The first two objects show fields from `service-offer.v1` and
`service-order.v1` respectively. The third is a proposed buyer-local join
after admission. The buyer keeps the referral link outside both contracts.

```json
{
  "offer": {
    "offer/id": "offer:edit",
    "sequence/no": 7,
    "service/type": "text/redaction"
  },
  "order": {
    "order/id": "order:edit9",
    "offer/id": "offer:edit",
    "offer/seq": 7,
    "service/type": "text/redaction",
    "request/units": 1
  },
  "buyer/local": {
    "agreement/ref": "work9",
    "offer/digest": "signed-revision7",
    "order/id": "order:edit9",
    "question/id": "q9"
  }
}
```

Persist the purchase intent and order ID before submission. Bind the
returned execution reference after admission. The buyer host owns
`procurement-contract.v1` and `procurement-receipt.v1`. Follow its
`question/id` and `contract/id` through the terminal receipt and reconcile
the actual P016 release. A later catalog revision cannot rewrite this join.
Keep the signed work agreement. HTTP 202, an Arca step marked complete,
a Dator result or a provider-supplied receipt reference alone cannot
qualify the work. [P094](../094-operator-task-packs-for-bounded-problem-solving.md)
provides a precedent for explicitly linking an order to domain work.

If submission times out, reconcile the original order before another
attempt. The host can reject a duplicate ID. A duplicate refusal alone
cannot establish the outcome. Never generate a fresh order for an unknown
result. Treat an unavailable authoritative read as pending.

## Where to retain or publish material

Keep bounded private evidence at the decision owner in the pilot. Use
existing services selectively when the audience or storage need changes.
The catalog's replaceable view cannot establish which path arrived first.
The same applies to a replayed Agora topic and an Arca workflow snapshot.

| Need | First service to try | Boundary to verify |
| --- | --- | --- |
| Larger immutable proof or agreement | Evaluate [S023](../../60-solutions/023-artifact-delivery/023-artifact-delivery.md) `artifact.delivery.retain.v2` for sealed bytes | Verify the claim, effective horizon and authorized recovery. Keep private evidence with its owner wherever coverage falls short. |
| Optional off-node recovery | [Agora Vault](../../60-solutions/008-agora/008-agora.md#agora-vault) via scoped `agora.vault.put` and `agora.vault.get` | Use fresh opaque IDs and recoverable recipient envelopes. Public lookup can expose ciphertext and envelope metadata. `dev-key-commitment` cannot recover the content key. Scoped deletion is logical. |
| A private reminder or a community copy of an approved notice | [Memarium](../../60-solutions/002-memarium/002-memarium.md) under the selected space's grants, classification and retention | Admit a separate projection explicitly. A local Community entry alone promises no delivery to members. Its removal cannot cancel an agreement. |
| Restricted discussion | [Room](../../60-solutions/036-room/036-room.md) under verified membership and a suitable live transport, or individual Messaging sends | The live plane has no transcript guarantee. Do not copy private proofs into durable Room records. |
| Public help wanted | [P035](../035-agora-topic-addressed-record-relay.md) root comment with `plain-comment.v1` and ordinary Agora publication readback | Approve the exact public text, author disclosure and audience separately. A topic name cannot enforce confidentiality. |

For example, the public comment body can be as small as this.

```json
{
  "thread/title": "Amplifier repair",
  "body": "Can anyone recommend a vintage amplifier repairer?"
}
```

Publish a fresh notice only on explicit approval. Exclude private request
IDs and digests, codes, routes, commitments, openings, prices and closures.
Explain that readers may retain copies. A reply is a lead. To join a
rewarded chain, use a fresh authorized handoff under the original signed
terms and limits. A public timestamp, forwarded URL or QR scan gives no
priority. Keep the pilot usable with every optional publication disabled.

For a members-only board, first test an approved notice in a Community
space with authorized reads. Check how a second member actually receives
it. If remote retention is necessary, try a sealed notice in Agora Vault
and distribute access privately to current members. Verify membership
before each new disclosure. Use fresh keys for subsequent notices after
removal. Removing a member cannot recall prior copies.
If the service cannot enforce the promised audience or recovery policy,
keep the feature disabled. Never fall back to a public topic.

## P109-011 retention gap

The v1 `artifact.delivery.retain` request binds bytes to a digest. It
has no retention duration or separately releasable claim per use. Its
receipt cannot satisfy R3. Evaluate the claim model used by
[P084-014](../084-sensorium-web-observation-connector.md#web-original-custody)
through `artifact.delivery.retain.v2`. Bind owner, purpose and snapshot
to the bytes. Check the returned claim ID, generation, body digest and
`effective/until`. Retaining bytes grants no read or release permission.

The v2 request caps `requested-retention/seconds` at 2,592,000 (30 days).
In `node:artifact-delivery-core/src/custody.rs`, factory policy defaults
to one day and permits at most seven. The host ceiling is 30 days.
The owner's `extend` in `node:artifact-delivery/src/custody/mod.rs`
counts from `retained/at`. An extension cannot restart the clock.

For evidence admitted on day one of a 30-day search, even the ceiling
can run out before work, conflict, appeal and replay windows close.
Before relying on a reference, require the effective expiry to fall
strictly after the last required read. If that horizon is unknown or
too long, keep the protected evidence at its decision owner under an
adequate retention policy. Refuse enrollment if no permitted store can
cover the obligation. Keep P109-011 open until scoped access, independent
release and sufficient coverage are demonstrated. Replaying a retain
request cannot establish a fresh horizon.

## Small extensions worth testing

Each item below is a design option. Check the owning contract and current
Node implementation before adding an operation. First reproduce the need
through ordinary service calls. Extend the owner only for a demonstrated
gap. Keep the common operation usable without referral terminology.

- **Read an order outcome.** Start with the buyer host's authorized
  `GET /v1/executions/{question_id}` and receipt reads.
  `GET /v1/receipts/{receipt_id}` is an operator surface.
  If a caller lacks a safe join after a lost response, propose a scoped
  buyer-host lookup by authenticated buyer and original order ID. Verify
  the order digest. Return only permitted execution, contract, receipt and
  release references with their status. Never lend an operator session
  to middleware. P109 checks qualification under the signed agreement.
- **Wait for a domain decision.** Arca defines `external_decision`.
  The bundled evaluator in `node:middleware-modules/arca/service.py`
  currently returns `external-decision-not-invoked`. If a workflow needs
  it, complete the generic authorized invocation and resume path. Bind
  the decision to the exact work, caller and purpose. Missing authority
  or a timeout leaves the decision unresolved. Keep review and settlement
  outside the workflow engine. Exercise this with an ordinary workflow
  and with a referral-backed order using the same operation.
- **Retain once and read by scope.** Align with
  [P088-007](../088-pull-based-artifact-acquisition.md) on live references,
  orphan recovery and reclamation. Stage bytes first, then commit a
  verified reference at the decision owner. A failed local commit leaves
  an orphan for reconciliation. Never reclaim a shared object while any
  authorized owner still needs it. Keep the inline path until this works.
- **Index requests for help.** If plain comments cannot support discovery
  by category, expiry and withdrawal, compare P077 and P109 needs. Try
  an independently admitted public request profile on Agora and a distinct
  projection beside P067. Ask the catalog owner to expose a separate
  query over active requests, reusing replay, revision ordering, expiry
  and withdrawal. Require separate publisher authority for demand. An
  `offer-snapshot-publisher` grant covers supply only. A request must
  never appear in a purchasable supply query.
- **Redeem a service benefit.** First try one authorized purchase for the
  beneficiary. If deferred use requires a reservation, let Dator validate
  a provider-approved entitlement for an exact offer revision, units,
  beneficiary and expiry. Bind redemption to one order ID with idempotent
  readback. The buyer host still controls spending. A catalog entry alone
  cannot promise capacity, free service or third-party payment.

## Service integration checks

Run these checks only for the corresponding optional branch. Compare
the owner's committed state with the user's view after restart. Inspect
the actual records leaving the node with synthetic participants and data.

| Case | Exercise | Required result |
| --- | --- | --- |
| R1 | Buy the editing service through Arca and Dator. Admit a higher withdrawal revision before order admission, then in a fresh run replace revision 7 after admission. Drop the submission reply and restart the buyer. Repeat with outcome readback unavailable and with a foreign buyer. | Stale selection stops before spending. An admitted order retains its exact revision. Authorized readback finds one execution. Unavailable readback leaves the result pending. A foreign buyer learns nothing. Only a matching terminal outcome can qualify. No path reaches the catalog or provider order. |
| R2 | Try a domain decision with a missing grant, delayed response and replay after workflow restart. Redeem one test service benefit twice and try another beneficiary. | A wait or refusal cannot fulfill work. A valid decision applies to its bound step once. Only the authorized beneficiary can consume the benefit and only one order can use it. |
| R3 | Interrupt staging before commit. Bind the same bytes to two independent v2 claims. Release one and restart. Test a shorter policy, a last read exactly at expiry and a 30-day search followed by review. For remote custody restore on a clean node. Try foreign access, corruption and an unrecoverable wrap. | Reclaim orphans safely. The second claim retains exact authorized readback until its own expiry. Reject v1 as sole custody, inadequate horizons, corrupt bytes and unauthorized plaintext access. Report unrecoverable content. No recovery reopens the search or changes priority. |
| R4 | Show a notice to two members, exclude a third, then remove one member before an update. Separately publish an approved public notice. Replay withdrawal before an older revision in any indexed variant. | No unauthorized member sees new plaintext. The public record and its metadata expose only approved fields. Stale replay cannot revive a withdrawn listing. Neither notice creates an offer, a handoff, priority or a share. |
