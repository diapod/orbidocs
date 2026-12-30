# P112-026 – Private Reconciliation of sets and balances

Status: **Design direction accepted, 2026-12-30.** Post-Alpha research.
The model, proof system and operator arrangements remain open.

Based on:

- [Challenge 002](../../10-challenges/002-sybil.md), [Vision](../../../normative/20-vision/en/VISION.en.md)
  and [P081 horizontal primitives](../081-horizontal-protocol-primitives.md#private-reconciliation)
- [P112-024 availability review](private-threshold-counting.md#availability-review)
  and [P112-025 qualification coverage](private-threshold-counting.md#coverage)

## Executive summary

A system should be able to forget individual events while retaining
the ability to show that it accounted for them correctly. Verify
each obligation while its evidence still exists. Keep only the
authorized aggregate and evidence for the agreed review period.

## Problem

Suppose the schedule contains three checks. An operator reports
three outcomes, repeats the first and omits the second. The totals
balance. Every submitted receipt may even be genuine. An auditor
needs an independently established set of obligations to detect
the substitution, including checks nobody attempted.

## Decision and shared contract {#contract}

Adopt *Private Reconciliation* as the working name for the shared
abstraction. Totals alone miss substitutions. Keeping a second log
of individual receipts would defeat erasure. Instead, check the
transition while its inputs exist and carry forward only the
evidence needed for the authorized review.

Each domain supplies its own admission rule, scope, unit, ordering,
authorized changes, deadlines and permitted output. Keep proofs,
keys and checkpoints separate by domain, purpose and epoch. Treat
the following as logical inputs and outputs, with no wire format.
For a complete verdict, the multiset of accounted obligations
must equal the independently established multiset due at the cut.
Include cancelled obligations with their authorized disposition.
Compare occurrences before deduplication can hide a repeated claim.
An exact retry of a recorded transition is the same operation.

1. **Establish the expected set.** Bind the original admissions and
   all authorized changes through the required cut to an independent
   checkpoint. Include every partition, even when empty. An owner
   cannot certify completeness by signing its own selection.
2. **Reconcile privately.** Verify that every expected item has
   exactly one supported disposition and each disposition belongs
   to its own expected item. When allocations split, check that the
   disjoint parts sum to the original amount in its own unit.
   Rejection, cancellation and exclusion each require evidence.
3. **Advance once.** Verify the transition from the last witnessed
   state to the next protected aggregate and coverage status.
   Bind the policy, cut and predecessor. Reject substitution, forks
   and rollback. A retry or handover cannot repeat an increment.
4. **Forget on time.** Verify the update before the earliest input
   deadline. If that fails, carry an incomplete coverage status to
   review. Erase the original rows, openings and working material
   on schedule in either case. A later receipt cannot fill that gap.
5. **Review under the owner's rules.** Check the final evidence
   against the admitted period and mandate before releasing any
   permitted view. Withhold unsafe breakdowns and erase the review
   material at its own cutoff. Neither replay nor review reopens
   an expired record.

Distinguish a verified total, incomplete coverage and a contradicted
claim internally. Disclosure is a separate decision. Even a verified
total or the existence of an investigation may need suppression.
A witnessed update establishes only what the witnesses actually
checked. State explicitly whether the reviewer relies on independent
attestation or can verify a proof of the transition.

## First experiment in P112-024 {#experiment}

Use synthetic inputs and the [MI04 and MI05 histories](private-threshold-counting.md#reference).
Start from [C-02](private-threshold-counting.md#opportunity) and
[C-03](private-threshold-counting.md#input-coverage). Reconcile
each point before the earliest possible close of its window, including
points without a request. Reserve the C-02 budget at admission.
Test the last permitted terminal tick for both verified outcomes.
Do not wait for the epoch to end.

Inside the protected computation, distinguish completed decisions,
lawful cancellations, proven ineligibility, attributed and unattributed
aborts, [missed contributions](private-threshold-counting.md#contribution),
verified owner misses and unresolved points. Only the interruption
categories increment the [C-05 counters](private-threshold-counting.md#availability-review).
Resolve competing failures in the admitted order, once per point.
Use independently witnessed delivery evidence even if the operator
never signs an abort. An omitted batch can affect many real duties
or none. Compare the same outage under different loads.
Apply the cohort test at admission and as points close.
Three attempts on one condition contribute only one independent
condition. Do not retain a contributor list to test this later.

An unresolved point makes coverage incomplete. Verified disjoint
increments then establish lower bounds only. Suppress unsafe bounds
and never release a gap count without separate review. Keep point
identities private and only for their original lifetime. Never retain
a digest per point as a substitute for the erased row.

For example, after three verified aborts by X, erase the three
attempts. At the single delayed review, the reviewer can still
verify three aborts by X if disclosure is authorized. The reviewer
cannot query whether they concerned one condition or three.
In a sparse cohort, suppress even that breakdown.

**Independence.** Give reconciliation a separate mandate and control
from the decision being audited. Test an operator who aborts every
attempt or withholds required contributions, then refuses to assist
the audit. With intact witnesses require independent evidence of
the affected duties and operators. If withholding the operator's
own report prevents this, fail the independence test. Require
evidence for the commitment and delivery duties separately.
Apply [C-05](private-threshold-counting.md#availability-review)
to distinguish an abort left unattributed by witness failure
from a gap in coverage. Never require the implicated party's
assent to report incomplete coverage. A time witness cannot
certify a disposition.
No new observer receives clear attempts or condition identifiers.

Use fixed, padded checkpoint updates, including empty rounds.
[C-06](private-threshold-counting.md#retention) applies to replicas,
recovery, checkpoints and backups. Test loss of the acknowledgement
after durable update separately from loss before the update.
Review after erasure can verify the bounded claim. It cannot
reconstruct the events or establish intent. End any related
investigation by the same audit cutoff.

## Implementation recommendations and reuse {#reuse}

**First artifact.** Model the transition in Lean before comparing
cryptographic implementations. Prove exact coverage, one application
per obligation, conservation, recovery and monotonic expiry. Show
that after erasure no modeled transition can restore a point or
turn a gap unresolved at expiry into a complete verdict for that
period.
Model input authenticity, independent time and durable storage as
explicit assumptions. Exercise them separately on the reference
traces. Lean alone cannot establish physical erasure or privacy.

**Investigate [CONIKS](https://www.usenix.org/conference/usenixsecurity15/technical-sessions/presentation/melara)
first.** Examine its approach to consistent views across epochs
and detection of conflicting histories. Check a fork, a missing
update and a valid checkpoint over an incomplete original set.
Test whether labels, proofs or old checkpoints allow later linkage.
Record the verdict even if negative. Consistent histories alone
cannot show that every scheduled point was accounted for.

Then compare [zkLedger](https://www.usenix.org/conference/nsdi18/presentation/narula)
for complete accounting over a fixed inventory and
[Prio3Histogram](https://www.ietf.org/archive/id/draft-irtf-cfrg-vdaf-22.html#section-7.4.4)
for private category validation. A valid category proves neither
the underlying event nor the absence of omissions. No precedent
licenses an enduring ledger. Require [P104 review](../104-post-quantum-cryptographic-migration.md#persona-review)
of each candidate before adoption.

| Comparison | What stays with the owner |
| --- | --- |
| [P112-025](private-threshold-counting.md#coverage) | Verify the exact live range including unused tickets. Keep eligibility blind to redemption and respect L. |
| [P114](../114-private-reputation-and-benefits-across-nyms.md#settlement) | Keep units and pools separate. Resolve uncertainty before returning a residual once. |
| [P103](../103-electum-decision-and-voting-substrate.md#ballots) | Cover all admitted revisions. Electum decides which ballot counts and what evidence its profile retains or publishes. |

### Evidence for P081-024 {#comparison}

P112-026 supplies evidence. [P081-024](../081-horizontal-protocol-primitives.md#private-reconciliation)
decides which checks can be shared. Record each consumer's owner,
mandate, unit, retention clock and independent test result. Different
sets alone cannot qualify balances.

Run a synthetic amount check now using [PB07](../114-private-reputation-and-benefits-across-nyms.md#acceptance).
Split 3,000 minor units into two settled postings of 1,000 each,
500 pending and 500 expired without dispute. Block every return
until the posting resolves. If it settles, verify 2,500 settled and
exactly one return of 500.
Retry the close after a crash. Replace one of two equal settlements
by a duplicate of the other and require rejection despite the
unchanged sum.

The simulation neither qualifies P114-005 nor depends on its funding
decision. Record independent consumer evidence as pending until
PB07 or an equivalent amount profile actually passes.

## Trade-offs

The reviewer can check coverage after erasure, subject to the
declared trust assumptions. The work must fit before erasure.
Some failures will leave only a gap. A shared implementation
would also have to keep the domains' evidence and access separate.

## Failure modes and acceptance {#acceptance}

| Case | Expected outcome |
| --- | --- |
| PR01 · Replace one scheduled item by a duplicate with the same total. Omit an empty partition or falsely claim ineligibility. | Reject proven substitution or omission. Missing evidence leaves incomplete coverage. No verified zero. |
| PR02 · Replay a durable update after restart. Restore a stale or conflicting checkpoint. | No second increment. Reject rollback and forks. A gap unresolved at expiry survives to review. |
| PR03 · Interrupt three checks and withhold the operator's report. | Replay the MI05 silence, link cut and invalid delivery controls. Verify three affected points in the staggered trial and 30 in the concurrent trial after erasure, without inferring blame. Count one `missed-contribution` for a valid share without its required commitment, also one when both are missing. Reject `unknown` with intact witnesses. On witness loss require independent proof of the abort and witness failure plus a verified tally update before accepting `unknown`. |
| PR04 · Compare one condition with three under matched totals. Repeat with a sparse cohort. | Apply MI04 to observers, checkpoints, review and follow-up. No new link or unsafe release. Verify both erasure deadlines after restore. |
| PR05 · Compare a second domain and run the [amount example](#comparison). | Reject substitution across purposes, epochs or units. A balanced sum with the wrong inputs fails. No return while pending and no second return on replay. Report set and amount evidence separately, including missing independent trials. |

## Open questions

Can an independent verifier check every partition under the
original deadlines without reconstructing the schedule?
Can a coalition infer activity from updates, suppression or
follow-up? Return any new H view or retention requirement to
[P112-017](persona-privacy-hidden-use.md#views) before proceeding.

## Next actions

[P112-026](../112-nymosium.md#tracker) owns the model and first
experiment. Report the assumptions, negative controls and unresolved
claims separately. [P081-024](../081-horizontal-protocol-primitives.md#private-reconciliation)
decides on extraction only after two independent uses qualify.
Including balances requires an independent amount trial.
No new network service or production authority follows.
