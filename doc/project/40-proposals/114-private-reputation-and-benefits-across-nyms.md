# Proposal 114: Private Accumulation of Reputation and Benefits Across Nyms

Status: **Proposed (Draft)**. Date: **2026-12-29**.
Release scope: **post-Alpha, opt-in**. No admitted suite or runtime claim.

Based on:

- [Challenge 002](../10-challenges/002-sybil.md), [Core Values](../../normative/30-core-values/en/CORE-VALUES.en.md)
  on Creator Credits, the [draft Constitution](../../normative/40-constitution/en/CONSTITUTION.en.md)
  (VII.4–5, X.2, X.7–8, XII.8–14, XV.3) and
  [Sufficiency §§5–8](../../normative/50-constitutional-ops/en/SWARM-ECONOMY-SUFFICIENCY.en.md).
- [Reputation signal invariants](../20-memos/reputation-signal-v1-invariants.md),
  [service credits](../20-memos/service-credits-domain-boundary.md),
  [P051](051-swarm-membership-and-reputation-bootstrap.md#positive-benefits)
  and [P112](112-nymosium.md#benefits).

## Executive Summary

Let a participant receive recognition or earned value for work signed
under several independent nyms, even after discarding a one-use nym.
The participant can see the sources together in their own vault.
A reviewer can verify a contribution, a relying party can check a
reputation threshold and a ledger can credit an account. Each learns
only the facts needed for its decision.

The holder chooses which benefits to collect for a given `participant-id`.
The ledger may see that ID at redemption. A private reputation proof can
also be presented under a fresh nym without publishing the participant ID
or the contributing nyms. Each such use still needs its own admission.

Start with synthetic contributions and a private, domain-specific
reputation predicate. Test funded benefits separately. Keep every
existing Alpha author, enforcement and settlement profile unchanged.

## Context and Problem Statement

Ola maintains a component as Sowa. As Zimorodek she contributes a useful
correction to a discussion. A third, one-use nym reports river pollution.
She deletes that signing key. Three months later, independent evidence
confirms the value of the report.

Ola wants to collect creator credits for the component, demonstrate a
record of useful environmental contributions and collect a funded reward
for the report. She wants neither the component maintainer nor the
discussion group to learn which other acts are hers. The report alone
promises no reward. Each outcome needs its own authority and evidence.

[P015 succession](015-nym-certificates-and-renewal-baseline.md#benefit-binding)
intentionally links two public authors. [P109](109-social-referral-chains-and-conditional-rewards.md#private-claims)
can settle for an absent intermediary because its pilot settlement owner
knows the account binding. Neither property fits this request.

## Proposed Model and Decisions

### Decision record, 2026-12-29 {#decision}

**Options considered.** A public succession chain exposes the history.
An operator-maintained nym-to-account directory makes later joins cheap.
Opening the P112 enforcement deposit for good news would give a reward
issuer an identification channel. Exclude all three from private claims.

**Decision proposed.** Let the holder opt into a separate right to
claim at the time of contribution. Separate the source decision from
issuance, private collection and use. Bind the right to the original
beneficiary without a common public identifier. Use fresh presentations.
Require separate adoption by the federation and each consuming domain.

**First funded experiment.** Identify the beneficiary share at
admission even if its value is unknown. Pin one cap rule for the entire
earning period. Choose [final issuance](#lifecycle) for blind claims.
Reserve the full award before checking the beneficiary's private cap.
Return surplus only in the [pool closing balance](#settlement).
Earlier issuance requires separate review of individual status checks.

**Consequences.** A disconnected holder can receive a later award after
returning within the claim window. This profile cannot promise automatic
credit to an unknown account while its owner stays offline. A participant
can decline a benefit without losing ordinary authorship or appeal rights.
Loss of all claim material can make collection impossible.

### What accumulates {#domains}

| Outcome | Authority and limit | What reaches the destination |
| --- | --- | --- |
| Positive recognition | P051 evaluates a contribution in one domain. Independent validation, conflicts, diversity, decay and correction apply. Personal and non-transferable. | Private evidence held for the participant. A verifier may learn an approved predicate such as "at least two qualifying contributions in this domain". |
| Creator credits | An adopted allocation policy assesses attributable use, maintenance and bounded dependency shares. Enforce diminishing returns, concentration and surplus rules across the beneficiary's nyms. | A right to collect a specified allocation once. Transfer of settled credits depends on their own policy. |
| Service credits | The funding owner reserves a bounded amount in one federation and unit. P016 controls posting. | An authorized credit to an eligible account. ORC uses integer minor units with scale two. No creator-credit conversion. |
| Service use | A provider authorizes a particular offer revision, quantity, audience and expiry. | A limited redemption under the provider's rules. No ledger credit. |

Funding cannot mint recognition. Recognition cannot settle a debt or
increase voting weight. A provider voucher, a gift, an ordinary purchase
and a creator allocation remain different obligations. Keep protective
compute floors independent. Scope all checks to one federation, issuer
mandate, policy revision, purpose, domain and validity interval.

### Prepare once, collect later {#collection}

1. **Before signing**, the node shows the benefit type, operators,
   disclosure, deadlines and recovery cost. With consent, prepare an
   independent claim secret and randomized commitment for this act.
   Protect the secret in [S026](../60-solutions/026-pseudonym-vault-and-key-roles/026-pseudonym-vault-and-key-roles.md).
   Where personal entitlement or per-person limits apply, require proof
   that the commitment binds the same hidden beneficiary authorized to
   perform the act. Possession of a transferable coupon cannot prove it.
2. **At admission**, the source owner assigns a private `share/ref`
   to each authorized beneficiary share, including a sole share. Scope
   it to the act, class and earning period. Reuse it for that share
   across relays, issuers and retries. The amount may be decided
   later. While the nym is live, have it sign the final act
   digest, `share/ref`, purpose, benefit class, earning period, commitment
   and fresh award return public key. Use separate claim material per
   share. Verify admission, share assignment, signature and same-holder
   proof. Countersign a private receipt covering all signed fields.
   Pin the recovery method and deadline. Accept one binding per accepted
   act, share, class and period. Refuse missing or conflicting assignments.
   A receipt cannot make a rejected act eligible. Keep it off public
   records.
3. **Before key deletion**, verify recovery of the receipt, private
   return key and claim secret, or let the holder explicitly abandon
   them. An unregistered period cannot be added after key retirement.
   Store no nym signing key for later collection. A claimant cannot nominate
   a beneficiary retroactively. A retained receipt cannot sign another
   act, reopen a case or restore revoked authority.
4. **When an outcome qualifies**, the source owner records one award
   decision per underlying contribution or allocation, beneficiary share,
   benefit class and authorized period. Pin the earning period at source,
   independently of collection time. Canonicalize aliases, copies and
   revisions before allocation. Match the authorized share to the
   countersigned `share/ref` before assigning value. Corrections preserve
   that reference and supersede the decision in the same lineage.
   A policy change cannot issue the same award again.
   Reject self-awards, collusion and closed referral loops under the
   domain policy. A beneficiary cap spans all participating issuers.
   Only the private limit authority enforces it. The source decides
   the gross award independently of the holder's other awards.
5. **Collect**, using the protected receipt and fresh proof of control.
   The source issuer verifies the original authorization and current
   decision. For capped awards follow the [two reservations](#settlement).
   Issue only the authorized class and privately admitted quantity to
   the bound holder under the [correction rules](#lifecycle). For spendable
   benefits a candidate uses blind issuance with verified attributes
   and a hidden redemption serial. Prove agreement on all constrained
   fields before signing. Persist one issuance result per entitlement.
   Save private retry state before transmission. Recreate tag proofs
   for fresh challenges from the protected credential, keeping raw
   tags and tag proof transcripts out of recovery material.
   A lost reply recovers that result for the same request. A new request
   cannot replace an outstanding claim even after a device restore.
6. **Redeem or present** in a separate exchange. Prove valid issuance,
   scope, beneficiary control and any required status to the destination.
   For an account credit prove entitlement to that destination under
   the policy. For recognition prove only the requested predicate.
   Never send the source receipt, original signature, act ID, nym,
   `share/ref`, commitment or issuance transcript to the destination.
7. **Inspect and challenge.** The holder can locally reconcile each
   source, amount, hold, correction and expiry with its outcome. Offer
   separate protected review at each owner. Preview evidence before
   any voluntary disclosure. Neither party can demand a list of nyms.

An optional local agent may collect under a revocable instruction with
pinned purposes, destinations and disclosure limits. Pause on changed
terms or stale evidence. A batch or a single collection grants no
standing consent. Show the planned joins locally before enabling it.

**Delayed discovery candidate.** Use the return key to seal the decision
to the holder. Retrieve common batches on a fixed schedule, including
empty rounds, and match locally. Retain the encrypted decision through
the agreed collection window. Use independent return keys across benefit
classes and earning periods. A private notification is a hint. Verify
the source decision and current status independently. No per-act lookup
by an identified account, P112 notice address or old nym login. Test
read volume, sparsity and transport correlation before enabling this.

The commitment, receipt and proof relations are design obligations.
Existing nym certificates, signatures and bearer vouchers do not
establish them. A protected report or anonymous help request carries
no benefit binding. A steward publishing a report gains no claim on
behalf of its source. Never condition protection on opting in.

### Private recognition {#recognition}

Keep the original event and subject under P051. A positive reaction or
resource rating cannot become a participant signal by itself. Retain the
independently upheld finding required by P051 for accountable authors.
Require a benefit-specific validation mandate. Review the contribution
on its merits without starting an abuse case or querying its history.
If the applicable procedure requires opening enforcement evidence
to establish entitlement, defer that profile. Never translate social
praise into procedural or contract reputation. The holder cannot sell
recognition or assign it to another participant. Include voluntary
secret sharing in the threat model.

A verifier names the domain, predicate, audience, cutoff, challenge and
freshness budget. Check distinct eligible contributions for the same
hidden holder across all nyms. Within that check, prove distinct
contribution lineages under the current revisions. Two credentials or
two fresh presentations can describe the same contribution. Keep those
comparisons private. Count a public signal and its private derivative
once. Check any required distinct evaluators, exclusions,
corrections and decay within the proof. A threshold over independently
valid positive facts can use a subset. A net score, absence of sanctions
or good standing requires independently certified completeness and
current status. Refuse when either is unavailable. Use approved thresholds
and query limits to prevent reconstructing a score by repeated requests.

Keep private evidence in the holder's vault by default. A receiving
participant profile may record a scoped, expiring result with consent.
A presentation grants no role, privilege or exception. Recheck at use.

### Origin of the beneficiary handle {#cap-origin}

**Candidate for P114-003.** Reuse the [holder proof and scoped tag](112-nymosium/nym-personas-and-operation-proofs.md#counting)
relation with independently admitted benefit credentials. No standing
persona, common secret with publication or P112-018 rollout is required.
Across issuers require one certified beneficiary lineage per
entitlement, including after resets. Serialize enrollment. Review
independent signer entropy for separating beneficiaries who supply
the same holder input. Preserve the effective secret on renewal.
Neither an entitlement reference nor signer input alone may yield tags.
At [share admission](#collection) bind the hidden beneficiary to the
authorized act. Before reserving cap capacity prove privately that
the tag belongs to this same beneficiary, using the countersigned
share evidence. Bind the proof to the authorized obligation, amount,
earning period and fresh reservation challenge.
A different valid beneficiary credential must fail.

Derive the tag scope from federation, domain, cap, pinned cap rule
revision and earning period. Exclude award revision, issuer, route,
nym and claim time. This candidate allows only the holder and the
private limit authority to process a raw tag. Require a P104-reviewed
post-quantum channel. Verify the proof, immediately derive a
domain-separated digest over the canonical scope and tag, and clear
the raw tag and proof transcript on success, refusal or crash.
Keep only the digest as the local handle.
Serialize [reservations](#settlement) against its total. Return the
individual cap result privately to the holder after completion.
Keep local retry evidence without the inputs. A digest alone proves
no privacy.

Review this transient view separately under
[P104](104-post-quantum-cryptographic-migration.md#private-benefits).
A compromised limit authority can copy live tags before erasure and
retain them for later linkage. Compare that exposure and proof cost
with verifying the digest while the tag stays with the holder, using
the [G5 criteria](112-nymosium/nym-personas-and-operation-proofs.md#gates).
P114 grants no raw tag access to a P112 counter.

Keep the tag and handle out of the funding and redemption interfaces.
The limit authority receives no `share/ref`, persona commitment,
enforcement evidence or account. Never derive a tag from those values.

For this experiment, defer both reservations until the holder can present
the proof. A later valuation can remain conditional while the holder
is away. Preserve the original deadline and require reservation
before any funded promise or issuance. Loss of the author key alone
cannot prevent proof from recovered claim material and the credential.
On a new credential lineage the limit authority must verify privately
that it is the first or all earlier authority ended at or before
the start of the relevant earning period. Recheck on renewal and on
late claims for that period. Otherwise require continuity
with the old handle and total or defer. The enrollment authority cannot
reset the allowance. Missing period state never proves a zero total.

### Funded settlement {#settlement}

Reserve value before making an economic promise. One owner serializes
allocation against the available pool, including retries, disputed
shares and allocations across nyms. Apply caps before issuing claims.
A holder's optional presentation of selected awards cannot establish
a complete total for those caps. If the owners cannot enforce a common
limit privately, disable that reward profile.

**Period cap.** At the start of each earning period pin the cap,
its rule revision and its boundary times for all issuers. A new award
policy may change which acts qualify during the period. It cannot
change that cap or start a fresh allowance. Apply a revised cap only
from the next period. Attribute late awards, retries and corrections
to the original period, even when collection occurs later. If that
period can no longer be verified, defer rather than charge a new one.

**Two reservations.** For capped claims use this order.

1. The funding owner reserves the **gross** amount once against the
   shared pool. Reject insufficient cover before any cap check. Bind
   the full hold to this obligation, revision, period, unit and amount.
   Keep the full hold even if the private cap would admit zero.
2. The holder submits the cap proof on a common schedule for the
   pinned earning period. Batch unrelated requests before the limit
   authority sees them, in an order independent of funding time.
   Include the fresh challenge in that schedule. Never probe the
   authority individually beforehand. Apply the same rule to retries
   and any admitted late claim window of that period. If no safe batch
   fits before the original deadline, defer under the expiry rules.
   Never switch periods or send an isolated request. The private
   limit authority verifies the hidden binding to the live hold.
   Serialize against one beneficiary total in authenticated commit
   order across issuers. Reserve the lesser of
   the gross amount and remaining allowance, accounting for pending
   reservations. Keep the difference locked in the pool. Keep the
   decision private to the limit authority pending completion.
3. Before release, prove privately that the issued parts sum to the
   admitted amount for that same live hold, without exposing the split
   to the source, issuer or funder. Require one uniform completion
   for full, partial and zero admission. Zero creates no spendable
   claim. Commit that result before returning the private split to
   the holder. A holder dropping out after learning the amount must
   not signal a refusal to the funder or issuer. Include
   timing, part counts, errors and later pool capacity in this test.
   P114-003 must demonstrate this relation or stop the experiment.

Authenticate and deduplicate each step. A lost reply requires private
reconciliation before retry or release of either reservation. A prior
withdrawal can cancel only a proven unissued obligation. A completed
zero outcome counts as final issuance for this check. On cancellation
release the cap reservation once. Never refund a hold by the amount
refused.
Corrections must supersede the old reservation under the same limits.
An issued award consumes its allowance even if it later goes unspent.

**All routes.** Require the same period total for private claims
and any permitted direct allocations under this cap. If a route
cannot participate in that check, keep it closed.

Use a shared issuance budget across counters. Deduplicate the economic
obligation before choosing a delivery route. A direct payment and a
private claim for the same share must be mutually exclusive. If a
claim is split into denominations, bind the total and the complete
set of parts before release. A retry cannot redraw that set.

Use integer units and a closed funding period. For each shared pool,
reconcile the original amount against disjoint amounts still free,
reserved (including outstanding claims and disputes), settled and
returned. Issuance moves no balance to the holder. A transfer of
settled value is a separate transaction. No unfunded fallback or
implicit conversion between instruments.

The redemption owner must atomically consume a single-use serial and
post the authorized credit, or durably reserve that serial for one
idempotent posting at the ledger owner. Bind the first accepted request
to its destination and terms. A conflicting request fails. An exact
retry returns the original private receipt to its authorized holder.
After uncertain completion reconcile against the original posting
before release, refund or retry. A timeout is never proof of nonpayment.
Use a shared funded account and a fresh destination-side operation ID.
A transfer naming the original nym, contract or unique award would
restore the link. P016 must admit the posting and funding path first.

**First settlement experiment.** Use final issuance under the
[correction rules](#lifecycle). Reconcile blind claims by pool, unit
and earning period. Close that period only after its late claim and
redemption windows, across all replicas. Resolve disputes, cancellations
and in-flight postings first. For finalized gross holds prove internally
that gross equals admitted plus cap surplus, and admitted equals settled
plus expired unspent value. Return the combined residual once to common
circulation. Give the funding owner only the verified cohort balance,
without separate subtotals by cause, award, issuer or beneficiary.
Suppress interim totals and overlapping queries that reveal a single
split by subtraction. If the cohort fails [PB08](#acceptance), keep
the funds reserved under the agreed review and expiry rules.

**Reuse comparison, 2026-12-30.** Apply [Private Reconciliation](112-nymosium/private-reconciliation.md#contract)
to the independently admitted gross holds. In PB07 duplicate a
settlement and omit an equal one. Reject the resulting balance
even though the arithmetic still works. A missing posting keeps
the affected return blocked under the original deadlines. Preserve
the domain's correction, inspection and dispute rights.

After issuance the source must be unable to distinguish a spent claim
from an unused one. Do not query serials by contributor, refund an
individual award on silence or infer nonpayment from an absent
holder receipt. Exclude terms requiring individual
refunds of anonymous remainders until a separate proof is admitted.

For service use, [P021](021-service-offers-orders-and-procurement-bridge.md#private-benefits)
owns the order boundary. Recover the same authorized order and result
after a lost reply. The service may need an operational identity to
fulfil the order. Declare that disclosure before collection.

### Correction, expiry and recovery {#lifecycle}

Pin the correction profile and deadlines for award, challenge,
correction, claim, redemption, dispute and erasure before enrollment.
Use authoritative commit time and half-open windows. Stop fresh use
at the cutoff. Resolve a committed operation from its receipt, even
if a reply arrives late. Pause disputed issuance.

| Single-use profile | Issuance and correction |
| --- | --- |
| Final issuance (first funded experiment) | Issue only after both challenge and correction windows close and pending disputes are resolved. Serialize withdrawal against issuance. A prior withdrawal blocks issuance. After issuance the source cannot identify the hidden serial. A later correction cannot cancel or replace an outstanding token. Allow only separately authorized compensation. |
| Individual status (separate candidate) | Earlier issuance requires a positive P114-003 review and separate admission. Order correction and posting at one decision point across redeemers. Check fresh private status at commit without a per-claim issuer callback. Defer on stale evidence. A correction that commits first bars every outstanding part. |

Both profiles enforce the spending window, beneficiary binding and
single redemption. Reject terms requiring individual cancellation
after final issuance. Never switch profiles to settle a dispute.
For recognition keep the [current predicate checks](#recognition).

- Under individual status, block replacement until every outstanding
  part is invalidated and all prior postings and pending parts are
  privately reconciled. Never reissue the full amount after partial
  spending.
- A committed posting stands under either profile. Compensation needs
  separate authority, evidence and an auditable entry. Reject terms
  requiring unsupported tracing or clawback.
- Expiry returns only confirmed unspent, undisputed value under the
  funding policy. Keep spent evidence through the last possible
  acceptance, reconciliation and appeal. Reject old periods after
  erasure, including after restore. A stale vault snapshot cannot
  recreate a claim, wipe a correction or authorize another collection.
- Before opt-in show what a backup retains. Cover device rotation,
  continuity of the hidden beneficiary, loss of a pending response and
  loss of every copy. Without verified continuity refuse reassignment.
  Never reconstruct entitlement through P112 or an identity search.

### Recognition under a standing nym after Alpha

With [P112 personas](112-nymosium/nym-personas-and-operation-proofs.md#views),
assume observers can already join the selected public acts. Test
whether a collection, cap check or correction reveals an extra link
to a narrow nym or beneficiary. Possession of the standing key,
its succession or a positive balance grants no collection right
for another act. Keep the original private beneficiary check.

## Trade-offs {#privacy}

**Inference.** Even an unlinkable proof can expose a rare payment or
a unique contributor. Aggregate by period, use common denominations
where appropriate, separate collection and redemption in time and
transport, and minimize error, log and notification metadata.
A unique bundle of common denominations can still identify an award.
If a required anonymity set is too small, defer private issuance or
redemption under predeclared terms. Never switch silently to named
settlement. Reserve enough time for delayed claims and disputes.

| Observer | Permitted view | Excluded from the ordinary interface |
| --- | --- | --- |
| Source reviewer and issuer | Authorized evidence, nym if already visible, gross award and uniform completion state | Individual cap outcome, participant key, account, final serial or other nyms |
| Funding owner | Gross amounts and hold times, authorized cancellations and one verified pool balance at close | Individual cap outcome, beneficiary handle and per-award surplus |
| Private limit authority | Gross amount and cap request time, transient period tag and proof, local digest, scoped total and reservation updates for the pinned period cap | Contributions, source share references, public author keys and recipient accounts |
| Redemption owner and ledger | Allowed class, amount, current proof, replay state and the account owner where required | Source IDs, original nym, per-act lookup or issuance transcript |
| Predicate verifier | Requested result, scope, validity and proof | Award list, exact score, other domains or hidden beneficiary identifier |
| Holder | Own evidence and local joins | Other contributors' private records |

A P016 operator can identify its account holder. A private credit
protects the origin of the benefit. It makes no promise of an anonymous
ledger balance. A compromised vault, copied receipts, colluding roles,
shared infrastructure or observable traffic may reveal links. P114-001
must specify controllers, coalitions, retention by field, minimum cohort
and leakage limits. Test combined views with public records and backups.
Do not claim resistance to a coalition without evidence. If a design
requires a standing nym-to-participant join, stop.

**Inference.** The funding owner and limit authority together may
match a gross hold to a beneficiary digest by amount and timing.
This can connect obligations across nyms and identify the authors
where an award is recognizable. Keep these controllers independent.
Batching step 2 reduces timing precision but cannot hide a unique
amount. Measure the combined view in [PB08](#boundary-cases).

**Inference.** A cap across nyms needs one running total per hidden
beneficiary. The private limit authority therefore holds a stable
handle linking every award counted against that cap, even without
a nym, contribution or account. Scope the handle to one federation,
domain, cap, pinned cap rule revision and earning period. The award
policy revision is outside this scope. P114-001 must pin a deadline
for erasing digests, totals and retry state after final reconciliation
and review, including replicas and restored backups. An unresolved
period blocks new claims at that deadline. Never extend retention
silently. Gross holds reduce available liquidity even when an award
is fully capped. Releasing the difference early would expose that fact.
Treat reuse beyond that scope as a standing join and stop.

## Failure Modes and Mitigations

| Failure | Required behavior |
| --- | --- |
| A second issuer or restored replica sees the same basis | Resolve through the same authoritative allocation. Defer on divergent or missing state. |
| A claimant changes amount, domain, beneficiary or policy | Refuse before consuming any right. Never disclose another claimant's state. |
| The ledger commits and the client times out | Recover by private operation ID. Block a second debit, release and refund until reconciled. |
| A delayed award outlives the allowed claim window | Record the disposition, preserve the agreed appeal path and refuse an identity-based override. |
| No safe cohort forms before expiry | Apply the reviewed unclaimed-value rule. Keep earned obligations under reconciliation where expiry cannot extinguish them. |
| A source disappears or a proof suite is unavailable | Preserve local evidence. No unverified weight, payout, named fallback or enforcement opening. |

## Open Questions

1. Which independent authority can validate positive contributions and
   hear corrections privately? Which domains can establish completeness?
2. Can a reviewed suite prove same-holder control, cap compliance and
   valid corrections without a stable join across contexts or operators?
   How do we limit credential lending and prevent issuer tagging?
3. Which instrument admits pooled funding, blind collection and auditable
   compensation? Who holds residual loss after an irreversible payment?
4. Can bounded batch retrieval meet the proposed privacy and delivery
   limits for a holder returning shortly before expiry? Which fallback
   preserves the same disclosure limits if the original carrier fails?

## Implementation Recommendations and Reuse {#reuse}

Keep the domain owners. Test adapters over existing operations before
proposing new ones. Extend an owner only for a demonstrated gap.

| Owner | Reuse | Gap to resolve |
| --- | --- | --- |
| [P015](015-nym-certificates-and-renewal-baseline.md#benefit-binding), [P059](059-participant-and-nym-key-role-derivation.md#benefit-recovery), S026 | Local signing, purpose separation, encrypted backup, restore and rollback checks | Independent claim material and prepared reply recovery after retirement of the author key |
| [P112](112-nymosium.md#benefits), [P113](113-federation-accountability-policies-and-delegated-sanction-authority.md#procedure) | Separation of duties, scoped evidence, inference tests and private review patterns | Separate mandate and knowledge matrix. Never reuse tickets, execution bindings, case references, notice destinations or sanction decisions as entitlements. |
| [P013](013-whisper-social-signal-exchange.md#private-benefits), [P026](026-resource-opinions-and-discussion-surfaces.md#private-benefits), P035 | Verified act, lineage and visibility rules | Receipt external to the public act. No new fields, source counts or publicity rights by implication. |
| [P051](051-swarm-membership-and-reputation-bootstrap.md#positive-benefits) | Validation of contributions, independence and domain policy | Positive decision and correction without a public participant signal carrying nym evidence |
| [P081](081-horizontal-protocol-primitives.md#private-benefits), S043, [P104](104-post-quantum-cryptographic-migration.md#private-benefits) | Scoped requests, suite dispatch, current status, nonce checks and portable verification | New reviewed relations for holder binding and unlinkable claims. A fresh nonce cannot prevent spending one award twice. |
| [P069](069-corpus.md#private-benefits), [P109](109-social-referral-chains-and-conditional-rewards.md#private-claims), [P016](016-supervised-prepaid-gateway-and-escrow-mvp.md#private-benefits) | Allocation evidence, funding, atomic posting, receipts, reconciliation and disputes | Admit one instrument at a time. Keep creator attribution, procurement, referral and settlement decisions separate. |

**Illustrative views for review.** Each row is local to one owner.
No shared record, schema identifier or new service is implied.

| Boundary | Minimum candidate fields |
| --- | --- |
| Vault, encrypted | `claim/secret-ref`, `award/return-key-ref`, `source/receipt` including `share/ref`, `issuer/pin`, `claim/until`, `reply/state`, `redemption/receipt?` |
| Issuer | `basis/local-ref`, `share/ref`, `decision/revision`, `terms/digest`, `correction/profile`, `funding/reservation?`, `issue/retry-state` |
| Funding owner | `pool/ref`, `earning/period`, `unit`, `hold/local-ref`, `amount/gross`, `hold/state`, `pool/close-receipt?` |
| Private limit authority | `cap/ref`, `cap/revision`, `earning/period`, `beneficiary/tag-digest`, `total`, `reservation/local-ref`, `amount/admitted`, `reservation/state`, `erase/at` |
| Predicate verifier | `policy/ref`, `domain`, `predicate`, `audience`, `nonce`, `valid/until`, `proof` |
| Redemption owner | `period`, `unit`, `amount/minor`, `spent/tag`, `destination/local-ref`, `posting/ref`, `posting/state` |

Never carry a source correlation ID through logs, trace context, status
fetches, backups or settlement annotations. Do not use a deterministic
digest of a source reference as a shared secret. Keep local transaction
ownership and existing durable retry paths. Before Schema Gate specify
bounds on bytes, proof work, batch sizes, state growth and deletion.

**Research candidates.** Compare
[blind issuance](https://www.rfc-editor.org/rfc/rfc9578.html)
for single-use benefits with [anonymous credentials](https://anoncreds.github.io/anoncreds-spec/)
for repeated predicates and [asynchronous updates](https://www.usenix.org/conference/usenixsecurity25/presentation/shih)
for delayed recognition. Treat these as design references. None is
admitted by this proposal. Evaluate soundness and long-term unlinkability
separately under P104. A negative feasibility result closes research
only. It cannot pass an admission or implementation gate.

## Acceptance Criteria {#acceptance}

Use at least two participants, two devices for Ola, two issuers,
independent receivers and a controlled clock. Compare owner state,
public artifacts, logs and restored copies. Use synthetic values
and no live funds.
PB05–PB07 isolate accounting. For end-to-end admission embed each
example in a cohort meeting PB08, then repeat with a unique recipient
and require deferral. Small accounting fixtures cannot prove privacy.

| ID | Exercise and required result |
| --- | --- |
| PB01 | Run the [share checks](#boundary-cases) and repeat the river example with an explicit 120-day claim window. Sign and register on day 0, delete the one-use key and disconnect. Award on day 90. Restore the protected material on the second device on day 91. Find the decision in a common batch and collect without the signing key or an identified lookup. Reject a substituted return key, a false notification, late nomination and recovery from the nym alone. |
| PB02 | Combine two distinct approved environmental contributions under different nyms. Prove "at least two" under a third nym. Copies, renewals, a direct duplicate and two assessments of one act count once. Another holder, a different audience or domain and a repeated challenge fail. No public author chain appears. A fresh valid presentation consumes no recognition. |
| PB03 | Withhold a negative event and try to prove a net score from selected praise. Refuse. Correct one of the two awards, advance the status cutoff and reject stale use. Check decay, appeal, reinstatement exactly once and bounded predicate queries. |
| PB04 | Present praise alone, self-reviews, a colluding evaluator ring, a purchase and an unconfirmed finding. No personal grant. Try selling the evidence or redeeming against a different participant. Refuse without touching the original claim. |
| PB05 | In one period reserve 80 and 60 creator units in full for two nyms of one beneficiary under a synthetic cap of 120. Admit 120 privately. Settle 120 and return 20 only at cohort close. Repeat across [policy changes](#boundary-cases). Race issuers, duplicate a dependency path and restore an old snapshot. No second allowance, ORC conversion, recruitment premium or governance effect. |
| PB06 | Reserve 1,500 ORC minor units from a test pool of 2,000. Race a private award against direct payment. Let the private route win. Lose the issuance reply and attempt to redraw the award. Recover the same claim. Redeem concurrently on two devices with different nonces. Drop the posting reply and retry. Exactly one credit of 1,500, 500 free, zero reserved. No simultaneous refund. Reject substitution of amount, currency, policy, account or federation. |
| PB07 | Run the [correction cases](#boundary-cases). Race redemption and expiry. Reject first use exactly at expiry. Recover a committed receipt without reposting. In a separate pool issue 3,000 minor units, settle 2,000 and leave 500 uncertain. Freeze all residual returns until resolution. If the pending 500 committed and the rest expired undisputed, return exactly 500 at close without attributing it. Block a full replacement after partial spending. Reject stale replicas after replay evidence erasure. |
| PB08 | Compare two equally sized reward cohorts with permuted recipients. Run the [cap disclosure test](#boundary-cases). Inspect the declared coalitions, including issuer plus ledger and funding owner plus limit authority. Fail on a cap handle outside the limit authority, a raw cap tag outside the holder and limit views, any archived cap tag or tag proof transcript, a source share reference at the limit authority or destination, a shared key, unique serial visible at both ends, reused receipt, issuer tag or trace join. A singleton amount, unique denomination bundle and isolated timing must trigger the declared privacy limit. Test deferral and expiry without named fallback. |
| PB09 | Decline enrollment and attempt late binding after key deletion. Separately lose all claim copies, exercise a protected report and try to collect using P112 custody, appeal or notice material. Refuse joins. Revoke local automation and change its destination. No further automatic use. Preserve ordinary publication, help, appeal and the original Alpha N05 and P109 gift paths. |
| PB10 | Reconcile the holder's private statement with the two owners' separate receipts. Verify one correction with minimal disclosure. Redeem a service voucher once against the correct offer revision. Reject a second use, expired voucher or changed offer. Neither voucher nor payment changes reputation, eligibility for protected compute or voting weight. |

### Boundary cases for PB01, PB05, PB07 and PB08 {#boundary-cases}

**PB01, private shares.** In the river example close both challenge
and correction windows at the start of day 91 and require no pending
dispute for final issuance. In a separate allocation, register two
authorized shares before their amounts are known. Check both signatures
on each receipt. Reject a missing, substituted or unassigned `share/ref`.
Retry through another issuer, then correct the amount before issuance.
Recover the original binding once per share. Check PB08 for disclosure
of a source reference at the limit authority or destination.

**PB05, policy changes.** In a pool of 140 reserve and admit 80 under
award policy 1. Reserve a distinct 60 under policy 2 in the same
earning period. Keep the original cap of 120. If only 40 remain in a
smaller test pool, refuse the 60 before the limit authority sees it.
In the funded run admit 40 privately. Keep zero free in the pool.
Lose each reservation reply in turn and retry through the other issuer.
Neither the total nor the surplus changes. Reject reuse of a reservation
for a different award. At the next period boundary apply
a new cap and independent handle. A late claim against the old period
cannot consume the new allowance. Defer on missing period state.

**PB05, beneficiary continuity.** Repeat the 80 and 60 across
device loss, re-enrollment and two issuers. Retire the nym before
collection. With recovered evidence admit only 40 more. Without
continuity defer. Supply a successor lineage overlapping this period.
No fresh allowance. In separate reset runs end the prior authority
exactly at period start and one second later. Only the first passes
this bound. Renewal cannot clear an overlap.
Repeat with a direct route for the second allocation
or verify its refusal. Substitute a valid tag proof from another
beneficiary. No cap reservation or issuance. Reconcile the gross hold
before cancellation. Under PB08 compare the next period's independent
digest and verify erasure of the previous state on schedule.

**PB07, pooled return.** Repeat the PB05 arithmetic in a separate
synthetic pool of 140 ORC minor units. Settle 100 of the 120 issued.
While 20 remain uncertain return nothing, even after expiry.
If authoritative reconciliation proves no posting and the unspent
20 expire undisputed, return 40 including the 20 cap surplus.
If the posting committed, return only 20. Require one closing entry
in each run. Lose the reply and restore a replica. Recover the same
entry without crediting the 20 twice or reopening any allowance.

**PB08, cap disclosure.** Embed three gross awards of 60 in a cohort
meeting the declared minimum. Assign them to three holders with
earlier totals of 0, 80 and 120.
At cap 120 admit 60, 40 and 0. Permute the assignments while fixing
gross holds, timing and aggregate settlements. Outside the holder
and limit views, compare the source, issuer and funder observations
before and after closure. Fail on a distinguishable split, including
through proof size, part count, retries, release of pool capacity or
refunds. Disconnect the holder after a zero result and require the
same completed state. As controls, return 20 against one hold or
isolate it by a second balance query. Detect both leaks. A singleton
close must defer.
Inspect archived requests, logs, backups and restored replicas for raw
tags and incoming tag proofs. Test linkage of retained digests under
the [P104 review](104-post-quantum-cryptographic-migration.md#private-benefits).

Combine funding and limit observations in the synthetic harness.
Include the controller of any batching queue, its arrival times
and its erasure deadline in the observation and retention review.
Compare how many holds match each digest under immediate submission
and under the scheduled batches. Include challenge timing, retries
and the final batch for late claims. Isolate a hold by time, then
by a unique gross amount in a full batch. Detect both joins.
Refuse a batch exceeding the declared leakage limit even if the
cohort is large enough. A missed cutoff never renews an allowance
or releases an uncertain hold.

**PB07, correction profiles.** Run the common accounting checks above
for each supported profile. Report their results separately.

- **Final issuance.** Refuse issuance just before the later cutoff
  and at the cutoff with an unresolved dispute. With both windows
  closed and no dispute, race withdrawal against issuance. A prior
  withdrawal blocks the claim. If issuance wins, a later correction
  leaves the token spendable once until expiry, with no replacement.
  Lose the issuance reply, recover that same token and redeem once.
  Require separate authority for compensation.
- **Individual status, conditional.** Only for an admitted status
  mechanism, race correction against posting after a successful
  preflight. If correction wins, reject the posting and every other
  outstanding part. If posting wins, retain that credit and invalidate
  the remaining parts. With one part already spent, refuse a full
  replacement. Defer on stale status. Record an unsupported profile
  as outside the experiment, never as a pass.

## Next Actions

### Implementation Tracker {#tracker}

| ID | Status | Depends on | Owner and completion evidence |
| --- | --- | --- | --- |
| P114-001 | todo | P051 §5, P112-001 r3 | Privacy and policy owners freeze the opt-in boundary, actor views, coalition tests, deadlines, adverse cases and permitted domains. Pin share assignment, gross holds, cap revision, transient tags, digest lifetime and cohort closure by earning period, both correction profiles and the separate mandate for positive validation. Pin PB01–PB10 fixtures. |
| P114-002 | todo | P114-001 | P015 and S026 owners model share assignment, verification of both signatures over `share/ref`, receipt recovery, batch discovery after key retirement, private return-key recovery, loss, rollback and opt-out. Pass PB01 and PB09 with synthetic holders. |
| P114-003 | todo | P114-001 | P081 and P104 owners compare proof profiles, current status, complete cap inputs, correction and spent-state requirements. Verify [handle origin](#cap-origin) across routes, resets and independent issuers under PB05 and PB08. Compare transient tag exposure with a holder-only tag and test funding and limit views together across batches. Require private split verification, uniform zero outcomes and an auditable pooled return. Review final issuance separately from individual status at posting. Record feasibility or stop per profile, including PB08 leakage bounds. |
| P114-004 | deferred | P114-002, P114-003 positive review, P081-019 or separately admitted equivalent | P051 and P081 owners qualify private recognition and threshold presentations under PB02–PB04. Keep personal scoring out of ordinary Nymosium execution. |
| P114-005 | deferred | P114-002, P114-003 positive review, P016 funding decision | Settlement owners qualify final issuance through pool closure under PB06–PB07 and PB10's inspection test. Run the [PB07 status race](#boundary-cases) if separately admitted for testing. Otherwise record it as unsupported. Compare PB07 with [PR05](112-nymosium/private-reconciliation.md#acceptance). Verify conservation and a single pooled return without a serial-to-beneficiary lookup at the issuer. |
| P114-006 | deferred | P114-002, P114-003 positive review, adopted allocation or provider policy | Qualify each branch separately. Creator owners require funding and reconciliation evidence as in P114-005 plus PB05 across issuers, award policy changes and the period boundary. Service owners qualify the P021 voucher branch of PB10 independently of ledger work. No implicit admission of a new unit. |
| P114-007 | deferred | P114-004 or P114-005 or P114-006 for the selected profile | Independent reviewers repeat the applicable vectors end to end, including PB01, PB08 and PB09. Publish bounded evidence and unresolved risks before separate admission. No Alpha dependency. |
