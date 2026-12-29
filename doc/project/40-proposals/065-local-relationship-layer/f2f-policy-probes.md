# P065-F2F-003: Isolated audience and receiver policy checks

Based on:

- `doc/project/40-proposals/065-local-relationship-layer.md`
- `doc/project/40-proposals/065-local-relationship-layer/f2f-policy-baseline.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md`
- `doc/project/40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md`

## Executive summary {#scope}

**Probe plan frozen, revision 1, 2026-12-17.**
[P065-F2F-003](../065-local-relationship-layer.md#f2f-tracker)
remains `todo` pending reproducible results from Node.

Test the two [S032 host decisions](../../60-solutions/032-local-relationship-layer/032-local-relationship-layer.md#f2f-policy)
in isolation. Demonstrate who A approved, what AD actually hands to
each transport and what B independently permits. The host must preserve
the same decisions across equivalent ways of specifying an audience.

### Probe plan revision 1 {#revision-1}

This design freeze covers the [controls](#controls), the isolated
F-01–F-07 checks, their expected observations and the
[completion criteria](#completion). Changing any of these requires a
new plan revision.
The [policy decisions](f2f-policy-baseline.md#revision-1) remain at
revision 1. The findings describe the review of Node `16e6cbe7e`.
Record the revision actually tested with each run.

## Context and controls {#controls}

Reuse the [P042 fixture and clock](../042-inter-node-artifact-channel/f2f-admission-baseline.md#fixtures)
and the [P065 variations](f2f-policy-baseline.md#acceptance).
Start with one signed, independently releasable comment. Retain the
exact author bytes. A selects Agora D and friends B and C. Use ordinary
participants. A2 shares A's node and B2 shares B's. Give A2 only B2
in `friends`. Seed separate valid proofs and grants for the positive
pairs. Reverse operator and selector order in separate runs.
Start each comparison clean and vary one condition at a time.
Use the [sealed fixture](../042-inter-node-artifact-channel/f2f-admission-baseline.md#fixtures)
for F2F06 and a released rumor with the required proofs for F2F08.

Use the actual relationship projection, resolver, host checks, predicate
and AD dispatch. Supply recorded verified evidence at the boundaries
for representation, grants, session, release, allocation and inventory.
Keep these inputs independent so the host can detect a mismatch. A
recorded final allow or a synthetic list of expected sends cannot
exercise those decisions. Stop at the transport adapter and owner
ports. No peer traffic or live storage commit is needed.

Run the sender and receiver separately. Check each against the fixture
before comparing their bindings in the harness. Keep B's rules out of
A's plan. Record host requests for peer negotiation separately from
AD transport calls. A supplied offer response can stand in for the
remote exchange. The recording adapter cannot prove that INAC sent an
offer or preserved any field on the wire. Repeat at the
[wire and live admission checks](../042-inter-node-artifact-channel.md#f2f-tracker).

## Implementation and acceptance

### F-01. Select for the represented participant {#owner}

The daemon group adapter takes the first configured operator. Reuse
`resolve_group_candidates(owner_ref, class_id)` in
`node:daemon/src/local_relationship_store.rs` with the owner verified
at approval. Preserve selection evidence when producing explicit
targets. Keep the ordinary group adapter as a regression control.

**F2F01/04/10.** Run each selection with both operator orders.
Expect exactly B and C for A and exactly B2 for A2. Repeat with
sharing off, release withheld, disclosure prohibited or representation
missing, expired, ambiguous or forged. Try an explicit node and a
named route against A's block and an operator egress denial. Require
zero negotiation and transport calls for every refused peer.
Preserve D's independently authorized intent.

### F-02. Observe the class before converting it to selectors {#groups}

`resolve_group` in `node:local-relationship-core/src/lib.rs` can return
the same empty vector for three different class states. The daemon
adapter returns `Some([])` for empty `friends` but can return `None`
for empty `trusted`. The latter lets AD consult a configured group.
The existing empty-group test uses the former input. Run both through
the daemon adapter with a configured namesake containing an outsider.
Inspect native expansion without dispatch. Apply the following checks
to the host's approved result, even if the native lookup fell through.

**F2F02/04.** Exercise all [six rows](f2f-policy-baseline.md#groups)
with namesakes. Include an empty custom class and a lookup error.
Distinguish missing from archived using a custom class. Active empty
means zero peer targets. Unavailable membership evidence blocks that
selector. With complete membership, remove C's route. Show B and the
omission of C to A and obtain approval before targeting B alone.
Remove both routes and report two omissions. Neither case is an
empty class. Never select the outsider or suppress independent D.
Change class state or membership during resolution. Retry selection
before approval unless one consistent snapshot is proven.

### F-03. Observe each grant and attempt at dispatch {#dispatch}

Use the [three AD plans](../042-inter-node-artifact-channel.md#f2f-reuse).
At the host capture [approved bindings](f2f-policy-baseline.md#snapshot)
before `resolve_targets`. AD deduplicates by canonical target key and
priority. Two INAC owners on one node have the same node key. Dispatch
can also copy one plan idempotency key to every request.

**F2F01/04.** Compare inline group, explicit nodes and named route by
recipient, destination, purpose, representation, digest, length, terms,
grant and deadline. Keep the native record ID, digest of transferred
bytes and opaque attempt key distinct. Verify each plan's selection
bases separately. Check the exact grant ID and digest within each run.
Across clean runs compare equivalent authority and scope when a prompt
issues a fresh invitation. Keys must be stable within one attempt and
distinct between legs. Allow fresh keys across clean runs. Compare
the expected and observed requests with multiplicity. On the first
successful pass a missing C or a second dispatch to B fails even
when every observed grant is valid.

- Prompt B once and give C pre-issued committed readable custody.
  Bind B's offered terms first and pin the invitation before push.
  Split incompatible terms before dispatch. Separately give both peers
  compatible committed terms and distinct grants. Try one parallel
  `all` stage under the [P042 plan table](../042-inter-node-artifact-channel/f2f-admission-baseline.md#plans).
  Check authorizations and keys at the recording adapter. When the
  shared stage fails isolation, rerun from clean state with independent
  calls. Decide the split before any real send. Keep a destination-bound
  P035 handoff separate.
- Exclude the named route from a nonempty route allowlist while
  permitting the concrete nodes. In a separate peer-only plan set
  `fanout/max-targets` to one for B and C under `all`. Refuse both
  original plans before dispatch. Converting to explicit nodes or
  splitting calls cannot shed a denial or multiply the budget.
- Duplicate B within one intent. In a fresh run put C on B's node
  with distinct valid evidence and a grant for that node. Also vary
  the grant alone for one recipient while holding the node fixed.
  Collapse exact duplicates only. Split distinguishable attempts or
  refuse conflicts in both orders. Never let priority choose the grant.
- Remove B and add a new friend after approval. Neither gets an offer
  on the group's authority. An independently selected B can still
  receive once. A block defeats both bases.
- Change the named route after approval and again before retry.
  Neither change may add a recipient, replace a grant or redirect D.
  After uncertain emission allow only authorized reconciliation.
  In a separate run prove no effect, debit or work in flight.
  Retry only the original target under a fresh offer within the
  original deadline. Compare the attempt key and grant again.

### F-04. Verify the pair before any cached outcome {#peer}

`verify_relationship_policy_evidence` can resolve an operator binding.
That leaves the sending participant unproven. Check [personal evidence](f2f-policy-baseline.md#peer)
for the current operation before consulting prior results. Scope
blocks to the receiving owner across verified aliases and independent
local choices. Apply node-wide restrictions separately.

**F2F02/04.** Give B and B2 opposing choices. Allow A to B and A2 to
B2. Block A2 at B and A at B2. Test all four pairs in both operator
orders. A block belonging only to B2 must leave B's control intact.

Test substitution separately with both senders independently allowed
at B. Use explicit selections. A2 must succeed on its own attempt.
On A's attempt keep the caller node fixed and substitute A2's proof.
In separate runs swap the owner, contact, operation, grant, attempt
or session challenge. Try ambiguous aliases, a missing personal proof
with a valid operator binding and a blocked alias alongside an active
membership. Refuse before any prompt, prior-outcome lookup or write.

Use the [P040 lost-reply case](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#acceptance)
with a recorded outcome at 10 s. Set invitation and claim expiry to
600 s. At 15 s allow A's authorized readback even with the invitation
spent. With A's permission still live, A2 querying A's attempt gets
the same unavailable result as for a missing attempt. Withdraw
readback and refuse A's own query. In a fresh run leave readback
enabled. Check success just before 300 s and refusal at 300 s. At
that boundary only an independently authorized live query may return
availability. No query prompts, debits the grant or resends bytes.

Separately, with an unused grant and a live session, negotiate at
299 s. Cap readiness at the 300 s attempt deadline. Allow a first
push just before the cutoff and refuse it at equality in independent
runs. A fresh challenge cannot extend the attempt.

### F-05. Compose permission and consent {#consent}

`evaluate_predicate` returns the first matching membership. Reuse it
for [one qualifying class](f2f-policy-baseline.md#rules) common to the
operator permission, B's standing rule and the approved predicate.
Verify the predicate's owner, action, scope and limits. Leave seeded
permissions unchanged.

Give A active `friends` and `trusted` memberships at B. Allow both
classes in B's rule and the approved custody predicate. Only `trusted`
permits custody under the seeds. Require success through `trusted`
in both predicate orders. Then restrict B's rule to `friends` alone.
Refuse in both orders. Each check can succeed on its own but there is
no common qualifying class.

**F2F03/04/06.** Exercise each [P040 row](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
at the policy boundary. Start with intake off. A node allowlist alone
never admits. Separately use the [friends-only example](f2f-policy-baseline.md#rules)
without `trusted` membership. Verify success with the explicit operator
permit. Remove that permit, B's opt-in, the predicate match and the
grant in separate runs.
No automatic denial or indeterminate result falls back to a prompt.

| Verified input | Required decision with matching local authority |
| --- | --- |
| Prompted readable best effort | One approved attempt with a single-use `inac.invitation`. |
| Standing readable best effort | Refuse `inac.direct-copy` while unregistered, even with a local permit. Never substitute `inac.push` or Messaging consent. |
| Committed readable copy | Accept only within the approved `memarium.custody` terms. Use this as C's standing control. |
| Sealed best effort or committed | Require `memarium.custody` in both runs. Charge only the sealed bucket. No readable fallback, display or return. |

For each positive row apply the [P040 F2F04 substitutions](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#acceptance)
one at a time, including mismatched digest, extra caller, conflicting
profiles in either order and mode swaps. Refuse before debit. Repeat
with stale or withdrawn authority. With `friends` and `untrusted`
active together, withhold the additional per-contact operator grant.
Neither automatic nor prompted use passes.

For an eligible nonmember enable a separate prompt and automatic
contact creation. Accept once under a one-record cap. Supply one live
claim for that pair. Authorized readback returns the prior outcome.
Try a fresh valid invitation for another record while the first
claim is live. Resolve the same accounting reference and refuse
the second slot. Neither action changes contacts, class membership
or Messaging consent.

### F-06. Bound time, allowances and recovery {#limits}

Predicate validity can outlast the evidence checked at evaluation.
Use all active memberships for [effective limits](f2f-policy-baseline.md#limits),
including a group that supplies only a limit. Pass the stable accounting
reference and bounds to the owner port. Keep P040 in charge of debits.

**F2F07.** Evaluate at 0 s with a 60 s predicate TTL and one required
proof expiring at 5 s. Keep all other inputs valid beyond 5 s. Run
from the same cached decision in independent trials. Allow just
before 5 s and refuse at 5 s. Extend only the proof in a fresh control
and allow at 5 s. A spent grant or expired reservation cannot explain
this refusal. Separately withdraw consent or the grant before push and
before commit. No redirection, new write or cancellation of an existing
promise follows. Evaluate withdrawal of display permission independently.

**F2F09.** In both group orders use the [comment example](../065-local-relationship-layer.md#f2f-overrides).
Compare records, bytes and seconds independently before applying
tighter grant, capacity and disposition limits.

| Preference input | Expected records | Bytes | Seconds |
| --- | ---: | ---: | ---: |
| Default only | 3 | 1048576 | 604800 |
| Both groups | 4 | 2097152 | 86400 |
| Both groups and Ola's override | 8 | 2097152 | 86400 |
| Same with operator cap of five records | 5 | 2097152 | 86400 |

Reject zero, negative or overflowing limits and unknown references.
Remove Ola's override with five live copies. Preserve them and refuse
new allocations. Repeat with a verified device change and outstanding
reservations. Changing a route, grant or claimed kind buys no room.

Inject [recovery inputs](f2f-policy-baseline.md#restore) directly.
Keep both groups active. A verified removal of Ola's override yields
four. A missing preference set suspends intake. Restore an older eight
against a current one and against a later removal. Expect one and
four respectively. With one outstanding claim at a limit of one, deny
a further allocation even after a verified rebind. A reused label or
different owner inherits nothing. Suspend intake for unresolved
references. Without a trusted current revision require a fresh owner
decision and usage reconciliation. Restore no consent. Actual archive
round trips belong to P065-F2F-002.

### F-07. Make the evidence reproducible {#evidence}

Reuse the owner and group scenarios in
`node:tools/acceptance/story-010-operator/`. Its Messaging path is a
regression control. Use [S032's recording boundaries](../../60-solutions/032-local-relationship-layer/032-local-relationship-layer.md#f2f-probes)
to compare the real resolver and receiver decisions with the expected
results above. Record negative effects explicitly, including zero calls
when a check must precede a lookup or prompt.

For [F2F01–F2F10](../042-inter-node-artifact-channel.md#f2f-acceptance)
retain the case ID, variation, plan revision, Node revision, fixture
revision, reproducible command, clock, expected and observed decisions,
calls and omissions. Keep comparisons local and redact exported results.
Inspect both success and refusal traces. For each refusal identify the
first failed check and show a passing control with just that input
repaired. For an unregistered capability use the registry snapshot
as evidence of the missing prerequisite. Keep its positive issuance
case at P024-F2F-001.

| Cases | What this probe can establish | Later evidence |
| --- | --- | --- |
| F2F01/02/04 | Audience, dispatch, authorized lookup and owner isolation | Live peer sessions, target recovery and relay independence |
| F2F03/06/07/09 | Consent, bounds, refusals and requested effects | Actual issuance, disposition, commit, withdrawal, rotation and restore |
| F2F05 | A storage-only decision grants no display or forwarding. Withdrawing B's view leaves D's independent observation intact. | Joined views and owner isolation in the UI |
| F2F08 | At B, A and C have distinct accounting references for the same released rumor. Neither decision awards influence. | Actual source counting and withdrawal |
| F2F10 | Withheld release or prohibited disclosure yields no peer request or sealed substitute. No membership, limit, other recipient or credential leaks into ordinary traces. | Wire privacy and family-specific release checks |

## Trade-offs and failure handling

Try configuration, existing calls and host composition in that order.
A shared call saves work only where independent authority survives.
Replay the smallest failing case through explicit targets before
extending AD. For a missing input record what the host received, what
was required, the refusal and the owning boundary. Keep the failing
control and repeat after any extension. A missing input on a required
positive path leaves that case open.

## Open questions

Can the current calls preserve a complete owner-scoped snapshot,
distinct attempt keys and a verified personal predicate input?
Answer each from the observed handoffs. A split allowed by P042 can
pass the isolation check without establishing shared-stage support.

## Next actions {#completion}

Close P065-F2F-003 only with reproducible positive and negative results for
the isolated checks, including the pending-ID refusal. Preserve the
ordinary Story-010 controls. Supply the results to [P042-F2F-002](../042-inter-node-artifact-channel.md#f2f-tracker).
P042-F2F-005 can use recorded policy outputs independently. Leave live
issuance to [P024-F2F-001](../024-capability-passports-and-network-ledger-delegation.md#f2f-tracker),
inventory to [P040](../040-custodial-redelivery-and-tombstones.md#f2f-tracker),
live policy and both backups to P065-F2F-002, route composition to
P042-F2F-003 and four-node qualification to P042-F2F-004.
