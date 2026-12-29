# P042-F2F-002: Live admission of direct copies

Based on:

- `doc/project/40-proposals/042-inter-node-artifact-channel.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel/f2f-disposition-probes.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel/f2f-wire-probes.md`
- `doc/project/40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md`
- `doc/project/40-proposals/065-local-relationship-layer/f2f-policy-probes.md`

## Executive summary {#scope}

**Draft integration plan, 2026-12-20.**
[P042-F2F-002](../042-inter-node-artifact-channel.md#f2f-tracker)
is `todo`. A sends one authorized copy through Artifact Delivery
(AD) and INAC. B can keep it privately with or without a local Agora
relay. A may report acceptance only after B's storage owner commits
the exact bytes and B records the corresponding private receipt.

[FI01–FI10](#acceptance) compare the actual exchanges and durable
effects on two nodes with the frozen expectations. The plan changes
no schema, frozen revision or Alpha requirement. Node results are
outstanding.

## Context and controls {#controls}

The [wire probes](f2f-wire-probes.md#controls) can stop at a recording
owner. The [disposition probes](f2f-disposition-probes.md#controls)
can start with recorded peer facts. Both can pass even if the bridge
drops the receiving participant, a generic cache answers first or
the actual owner starts the hold when staging begins.

Use the same fixtures through the real path. Share the expected
decisions and vary one input at a time. Never use a recorded success
to replace a live decision. Keep the following results separately
reproducible at the Node revision under test.

| Input to P042-F2F-002 | What to compare in the live run |
| --- | --- |
| [P042-F2F-006 r1](f2f-wire-probes.md#completion) | Repeat FW03, FW05 and the deposit and query steps of FW07 with live authority over authenticated WSS. Check the actual frames against FW01, FW02 and FW04. |
| [P042-F2F-005 r1](f2f-disposition-probes.md#completion) | Compare FD01–FD10 calls and omissions with AD admission, the configured storage owner and private Memarium receipts. |
| [P065-F2F-003 r1](../065-local-relationship-layer/f2f-policy-probes.md#completion) | Resolve real sender and receiver decisions, blocks, limits, revisions and accounting references for the same pairs. |
| [P024-F2F-001](../024-capability-passports-and-network-ledger-delegation.md#f2f-tracker) | B issues and withdraws scoped grants as an ordinary participant. Check the registry and each use. Apply the [profile gates](#profiles) independently. |
| [P040-F2F-004](../040-custodial-redelivery-and-tombstones.md#f2f-tracker) | Run with real inventory, claims and rotation over P040-F2F-002 holds and P036-014 producer bindings. |

Reuse the profiles and process setup from `run_ad_smoke` in
`node:tools/acceptance/story-005-operator/story-005-local-profiles.py`
and the Story-010 owner cases. Provision ordinary participants A and
A2 on one node and B and B2 on the other. Use their actual permissions
and signers. Start with one explicit remote node target on AD, the
[P042 clock](f2f-admission-baseline.md#fixtures), a released signed
comment and B's private `friend-copies` allocation. Start with display,
rotation and B's relay off. Reset stores between variants except where
a case requires prior state. Keep status evidence fresh unless testing
expiry.

## Proposed integration and implementation recommendations {#reuse}

F-01–F-07 label this integration review. Apply the
[frozen admission rules](f2f-admission-baseline.md#revision-1).
Try configuration, a different invocation and composition of existing
ports before extending an interface. The source observations below
refer to Node `635ab2d2a`. They identify checks for reuse.

### F-01. Negotiate on the connection that carries the bytes {#session}

Isolate [the peer leg to B](f2f-disposition-probes.md#delivery-path)
in a single-target AD call. Verify release, classification
and permission to reveal even the descriptor before any peer probe.
Use remote `inac-direct`. Follow [FW03](f2f-wire-probes.md#fw03)
even with an attached grant. Require a location-free `prepare`,
fresh verifier challenges, the exact [support tuple](f2f-admission-baseline.md#admission)
and a one-push reservation. Before readiness B verifies consent,
decides the [disposition](f2f-disposition-probes.md#phases) and
checks the agreed minimum hold. No payload, fetch token, debit or
capacity reservation on an offer. Reject a bare accept. A rechecks
the bound session, deadline and current authority at emission.
Only then allow an inline push within both peers' bounds.

In `node:ad-host/src/transport.rs` supplying a passport can skip the
offer. The standard offer can synthesize a reference from a digest.
Keep these ordinary controls separate. Try `PeerSender::send_bound_to_session`
and `ReplySession::commit_if_current` with the daemon peer runtime.
The latter guards a local commit. Prove that the actual write uses
the generation that returned readiness, even on a reused worker.
Pin the inbound reservation to that generation too. Check both
correlations where their envelopes are still present. An enqueue
check alone leaves a race. If the worker cannot enforce the pin,
stop before emission and record the missing operation for P042-F2F-006.

### F-02. Preserve owner evidence through AD {#handoff}

Route only the exact pairs below to one direct-copy owner. Reserve
them even when disabled. Deny wildcard, generic Flow, local, relay
and ordinary blob dispatch for either class.

| Class with `application/json` | Exact inline representation |
| --- | --- |
| `f2f-agora-record.v1` | The approved signed `agora-record.v1` with required family evidence |
| `f2f-memarium-blob.v1` | A fresh encrypted `memarium-blob.v1` with inline ciphertext |

Trace `handle_push` in `node:inac-host/src/lib.rs` to
`InboundAdmissionRequest` in `node:artifact-delivery/src/lib.rs`.
Use the trusted handoff pattern of `messaging_push` with a distinct
host-verified F2F context. Neither an HTTP field, frame metadata,
a preflight hint nor a template can create this context. Compare the
[FD binding](f2f-disposition-probes.md#binding) at each boundary.

- Scope the opaque attempt key to the verified forwarding participant
  and receiving owner. Keep both nodes, recipient binding, profile,
  purpose, class, media type, transfer digest and length, requested
  and agreed terms and the original cutoff. Once issued, pin the
  grant ID and the digest of the complete signed grant.
  Bind the native ID separately when verified. The SHA-256 digest
  of the whole transferred buffer supplies `artifact/id`.
- Pin local policy, accounting, approval, disposition, configuration,
  Flow and allocation revisions at B. Renew exchange proofs and
  correlations independently of those bindings.
- Check current caller and operation authority before protected lookup.
  Compare the immutable binding before serving a result. Guard both
  `admit_standard` and `admit_minimal` against early replay. If an
  entry cannot preserve the binding, refuse there. Never switch trace
  profiles to make a case pass.

### F-03. Serialize the first use {#accounting}

Distinguish session readiness, a durable attempt and storage capacity.
Follow [P040 accounting](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#debit).

1. On push verify the current reservation, personal proof, complete
   permission row, placement, budgets, actual byte count and transfer
   digest. Reconcile any earlier attempt. A failed transport or
   authority check spends no grant.
2. Serialize the first durable binding before consuming an invitation
   or charging a metered record. Check and consume the grant budget
   atomically across attempts. Keep minimal debit evidence until grant
   expiry. Refuse before readiness if cleanup cannot cover its lifetime.
3. Verify the native bytes and applicable family rules. Recheck the
   disposition against the actual kind within the prepared bounds.
   Reserve capacity against the verified owner, contact, kind and full
   encoded bytes, including concurrent reservations in all caps.
   A later refusal preserves the debit. Release provisional capacity
   once on known failure. Block another write while the result is
   uncertain.
4. Commit under the [owner checks](#storage). Record the private
   receipt idempotently before final AD success and its authenticated
   reply. Repair a missing receipt locally from the original commit.

Today `authorize_push_for_policy` can charge custody before
`reserve_inbound_push`. Outside Messaging the latter can consume an
invitation and return no attempt reservation. A transfer ID alone
cannot distinguish owners. Compare the INAC ledger and the reservation
pattern in `node:inac-host/src/messaging_attempts.rs` before adding
state. Keep Messaging's grant, ledger semantics and status query
exclusive to it.
Where owners have separate transactions, reconcile by the same durable
attempt. A lost acknowledgement cannot authorize a second effect.

### F-04. Keep one owner for the exact bytes {#storage}

Reuse the applicable checks in `node:agora-core/src/verify.rs` and
the blob validators in `node:ad-host/src/acceptors.rs`. Keep family
proof requirements intact. The ordinary Agora acceptor re-ingests
through the local service. A parsed blob fact alone loses the exact
buffer. Neither path establishes a private claim.

Use [P036 producer bindings](../036-memarium.md#f2f-storage) and
[P040's hold calculation](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#lifetime).
Compare `retain_inline`, `retained_result`, `read`, `release` and
`recover` in `node:artifact-delivery/src/custody/mod.rs` with
Memarium's erasable `admission_custody` boundary. If the owner uses
`retain_transfer` internally, keep the peer handoff inline. Check the end
at first durable acceptance. Inline reservation or earlier capture
can start a different clock. Reject an inadequate minimum or excess
retention. Use one payload owner, independent logical claims and a
bounded private receipt in Memarium even with an alternate store.

Recheck current authority, allocation generation, choice and cutoff
under the commit guard. In AD, `open_custody` calls `recover` before
returning the owner. It can commit a reserved claim before the caller
can attach `CustodyOwner::admitted`. Observe the first open itself.
Require the same checks before any recovery commit. If the owner
cannot enforce them, stop reuse at that boundary. A prior commit
permits receipt repair only under its original terms. No change of
owner, new hold or extended deadline.

### F-05. Exercise B's own authority {#authority}

Use [P024 issuance](../024-capability-passports-and-network-ledger-delegation.md#f2f-consent)
and [S006 verification](../../60-solutions/006-capability-binding/006-capability-binding.md#f2f-consent)
with the [P065 consent cases](../065-local-relationship-layer/f2f-policy-probes.md#consent).
The verifier checks the grant. B's authenticated decision supplies the
mandate. A standing rule allows use within its terms. It cannot sign
a new grant. No operator override, service authority or extension of
Messaging's delegation templates qualifies.

Repeat all [four permission rows](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions).

- For prompted readable best effort, the pre-grant proof permits one
  question only. Pin B's answer and single-use `inac.invitation` to
  the attempt. Require fresh grant-bound proof before readiness and
  independent push proof. Never key the prompt by `inac_offer_key`
  alone or take the automatic contact creation branch.
- For pre-issued readable best effort, retain the refusal with an
  unregistered `inac.direct-copy`. Require [P072 registration and parity](../072-capability-registry.md#f2f-consent)
  plus explicit repeatable consent for the positive case. No fallback
  to host-local `inac.push`, Messaging or a prompt.
- Require `memarium.custody` for committed readable copies and both
  sealed modes. Verify permission for readable exposure before sending
  even with display off. For sealed custody authorize only the outer
  envelope. Check live-query and exclusive return support before
  promising recovery.

### F-06. Reconcile under independent authority {#readback}

Reuse correlated replies and the adapter's checks in
`read_peer_admission_status`. Keep `admission/status` exclusive to
Messaging. A generic `ingested` or `already-present` mapped to target
success in `inac_response_to_target_outcome` cannot establish a hold.
Check the bound owner result before reporting acceptance.

After possible emission follow the [attempt table](f2f-admission-baseline.md#attempt).
Use [FW07](f2f-wire-probes.md#fw07) metadata-only `readback` with
a fresh challenge for each purpose. Require current authority before
lookup. Keep historical outcome, current availability and return
separate. Only an authorized known claim can report scoped absence.
A missing row, unavailable query or unbound reply leaves the result
unknown. No query triggers repair, prompt, disposition, issuance,
push, debit, allocation, rotation or extension. Charge only the
query budget.

### F-07. Separate grammar, live authority and payload support {#profiles}

**Observed on 2026-12-20.** Repeating the [shape substitutions](f2f-admission-baseline.md#grammar)
at Orbidocs `b5dbaa25` and Node `635ab2d2a` gives matching copies
of each schema. In both trees AD and INAC admit V1/V2 invitation and
capability shapes. AD rejects both custody versions. INAC admits only
V1 custody. For both reserved classes the INAC schemas still reject
a location-free offer and admit pushes with zero or two locations.
They accept 257 copies of `ó` in one metadata value (514 UTF-8 bytes).
Preserve [FW's earlier observations](f2f-wire-probes.md#controls).
Require FW01–FW04 parity through typed readers, daemon and WSS before
claiming live success. These shape results establish no live behavior.

| Run | Required evidence |
| --- | --- |
| Before cutover | Use the P040 V1 controls. Keep V2 custody, Messaging and service passports as refusals. After cutover run V1 only in isolation. |
| At [P104-013](../104-post-quantum-cryptographic-migration.md#f2f-cutover) | With a warm cache, a pending V1 attempt and a separate committed hold, refuse legacy live authority and mixed profiles. Preserve the existing hold under its terms. No automatic retry as a successor. |
| Live successor | Require [P024-F2F-002 results](../024-capability-passports-and-network-ledger-delegation.md#f2f-probes-r1), P104-013 and [successor wire parity](../042-inter-node-artifact-channel.md#f2f-proof). Repeat the applicable FI cases with current identities and fresh proofs. Check readable family support including P104-023. Keep new sealed deposits off until P036 and P042-F2F-006 prove a compatible signed envelope. |

Report by profile and family. A historical ciphertext is never a
new deposit. Preserve [P040-F2F-005](../040-custodial-redelivery-and-tombstones.md#f2f-cutover)
for actual recovery across the switch.

## Acceptance FI01–FI10 {#acceptance}

Apply each cited FD case with its original controls and omissions
through the live owners. Run common variants with both disposition
sources where applicable. Keep a positive control for each refusal.
Use test clocks, fault barriers and passive observers at real
boundaries. Align both hosts, status checks and storage to one clock.
Use a real epoch as origin for relative seconds. A direct injection
to reach a masked refusal proves only that local check.

### FI01. First private admission (FD04, FW03) {#fi01}

Use the prompted best-effort [fixture](f2f-admission-baseline.md#fixtures)
and a static `prompt` decision. Use safe common terms for every
permitted readable family. A approves at 0 s. Obtain the actual
invitation, negotiate readiness at 5 s and commit at 10 s. With
invitation expiry at 600 s and no tighter bound, expect one use,
one private claim ending at 600 s, one receipt and one bound reply.
Restart both nodes. Verify the exact bytes, transfer digest, native
ID, provenance and unchanged deadline at B under owner control.
Check A's authorized readback. Require zero display and relay calls.

### FI02. Relay independence (FD10, FW02) {#fi02}

Run FI01, FI03 and FI07 with and without B's relay, including
unsupported purpose and failed storage for both classes. Match each
positive claim and receipt by binding and terms across runs. A purpose
refusal precedes payload and debit. Force a definitive write failure
after debit in a separate run. Keep that debit and no claim or success
receipt. Require zero relay ingest, indexing, replication or public
blob writes from direct admission. In a clean ordinary control submit
the same independently released record to a working relay and observe
ingest and index changes. Disable that relay and observe ordinary
handler failure without private fallback.
Withhold the exact F2F owner. Refuse wildcard, generic Flow and
local submissions.

### FI03. One disposition, one effect (FD01, FD02, FD06, FD07) {#fi03}

Use the [constant and registered Flow](f2f-disposition-probes.md#choice)
with committed readable custody, grant expiry at 7200 s and first
commit at 10 s. Require one metered debit, claim and receipt. Compare
the 3600 s and 1800 s cases with ends at 3610 s and 1810 s. Stage
earlier to detect the wrong clock. Compare terms and bindings across
runs, exact IDs within a retry. Exercise an alternate private store
with the same receipt owner. Reject invalid or conflicting choices,
a sender-selected destination, a forbidden call, unsafe defaults,
timeout and insufficient minimum duration at offer and commit.
Change allocation, configuration, policy or Flow under an unchanged
name during staging. No stale commit or fallback.

### FI04. Ordinary consent on shared nodes (FD03, FD04, FW03) {#fi04}

Run the [permission rows](#authority) and [paired substitutions](../065-local-relationship-layer/f2f-policy-probes.md#peer)
with all parties allowed on their own attempts before introducing
blocks. Exercise both operator orders and a warm cache. Change one
participant, owner, operation, grant digest, term, proof or challenge.
Reject before protected lookup or effect. A valid node alone cannot
prompt. A2 cannot obtain A's outcome. A block at B2 leaves B's
positive control intact.

Repeat prepare while pending, after approval, after reconnect and
after restarting the issuer. Require one question and one invitation.
Replay a prompt proof for readiness and a preparation proof for push.
Reject both. Require fresh proof at each step. Try decline, expiry,
prompt bypass and a changed digest. No contact creation, reactivation,
membership or Messaging change even with `contact_creation_after_accept`
enabled. Give A verified withdrawal evidence after readiness but before
dispatch. Separately withdraw at B between debit and commit. Require
zero emission and zero commit respectively. Preserve the latter debit.

### FI05. No transfer on stale support (FD07, FD10, FW04, FW05) {#fi05}

Use a pre-issued custody passport. Observe the offer before any push.
Try a legacy accept, unsupported purpose, stripped selector or proof,
wrong correlation and missing reservation. Send an unsolicited push
from an allowlisted test peer independently. Require no sender payload
on failed negotiation and no receiver effect on the injected push.
Reject file, mailbox, pointer, stream and local shortcuts before upload.
Check the [FW04 bounds](f2f-wire-probes.md#fw04) and one byte over.

Replace the connection after challenge, at 6 s after readiness at
5 s and between enqueue and send on a reused worker in separate runs.
Reject the old proof or reservation at both ends. Replay a previous
reply with both old correlations intact. No payload on the replacement
before fresh negotiation. With proven non-emission repeat negotiation
for the same attempt and succeed once. Otherwise use readback first.

Test reservation expiry at 20 s. With an unused attempt approved at
0 s, negotiate at 299 s. Test push and commit just before 300 s and
at equality independently. For the commit pair push before cutoff in
both runs. Refuse at equality. Repeat the FD07 proof expiry at 5 s
with the predicate still live. Negotiate earlier for that case.
Extend only the proof and pass at 5 s.

### FI06. Verify released bytes (FD05, FW02, FW08) {#fi06}

Repeat readable controls with a threaded reply, a textless opinion
and a released public Whisper record with its actual proofs. Reuse
the [P042 producer fixtures](f2f-admission-baseline.md#fixtures).
Check the exact author buffer before relay stamps. Refuse before
offer when release, anonymity or a required relay observation is
unproven. Keep the reserved `whisper-release` submission on ADC.
At B with different target rules per family, refuse an unproven
family before readiness. Then use common safe terms. Verify the
actual family on push. A cheaper hint cannot reduce the charge.
Test conflicting proof and changed bytes under one native ID.
With the old digest reject at transport before debit. With a bad
author signature and a freshly authorized matching digest reject
at domain verification after the metered debit. No claim in either
case. Use a controlled sender for malformed inputs.

### FI07. Sealed deposit only (FD05, FW02, FW07) {#fi07}

Use [P040's sealed fixture](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
with both retention modes in independent runs. Limit the grant to
one record and the exact encoded size. A saves the protected deposit
tuple and key before sending. Commit at 10 s. Verify the signed outer
ID and exact bytes after restart. Exercise a lost reply at capacity
without a new charge. With a 3600 s commitment and grant expiry at
7200 s check availability at 3609 s and refusal at 3610 s.
Another approved deposit uses fresh encryption, independent authority,
a distinct outer ID and free capacity. Refuse a changed envelope
under the same binding, a nested reference, an unsafe key reference,
declared plaintext, a downgrade and swapped grants. To reach the validator
use a controlled sender, a new attempt and independently valid grants
for each malformed buffer's actual digest and length. No fetch,
decryption, inner identifier, readable classification, view, export
or forwarding at B. Only A checks the encrypted contents. B verifies
the signed envelope. Repeat the [profile transition](#profiles).
Transfer no return bytes as part of this test.

### FI08. Interrupt and resume (FD06–FD08, FW03) {#fi08}

Use FI03's metered custody grant for three separate races. Admit
each contender alone on fresh stores first. Give B enough bytes and
storage slots for both. Keep unrelated rate limits clear.

- Race identical frames on one session. The reservation admits one
  push. A replay caught here cannot test durable deduplication.
- Race matching prepares for the same attempt. Use fresh proofs for
  every permitted exchange. If both reach readiness, race the pushes.
  If an earlier guard excludes the second push, also race verified
  inputs at the durable owner using FD08's inputs. Report that check
  separately from the live path.
- Race distinct approved attempts for the same digest under one
  standing custody grant with one record left. Bind separate keys
  and reservations. Check the grant budget across both workers.

Each fault-free race must yield exactly one debit, one committed
claim and one receipt. Identify the winning binding. A different
attempt cannot read its outcome. Repeat the first two races with
the single-use invitation. No second question or issuance.

Interrupt [the accounting sequence](#accounting) at each durable cut.
For atomic steps demonstrate that no intermediate state survives.
Inspect the actual stores before recovery and observe the first open.
Repeat with a separate payload store. Start each owner first in turn.
Withhold success until the claim and receipt are both durable.

| Last durable fact | Required observation |
| --- | --- |
| Attempt binding alone | No charge or claim yet. Reconcile pending work before considering a retry. |
| Debit, then separately capacity reservation | Preserve one debit. On definitive failure release only allocated capacity once. Stop while the write is uncertain. |
| Staged bytes before first commit | Withdraw authority while stopped. Separately reopen at the attempt cutoff while the hold would still fit. Neither open may commit even transiently. Preserve the debit. Compare with recovery under unchanged valid terms before cutoff. |
| Owner commit without Memarium receipt | Repair only the receipt from that commit. Preserve the original start, deadline and claim. Withhold success until repair. |
| Receipt before AD finality | Reconcile the existing receipt. Separately lose its local acknowledgement after the write. No second receipt, claim or debit. |

Reopen again to check idempotence. A definitive refusal cannot
trigger a fresh push. Exercise the safe retry separately with
current authority and proof that no effect, debit or work remains.

Apply [the allowance rows](../065-local-relationship-layer/f2f-policy-probes.md#limits)
in both group orders. Remove Ola's override at five claims. Keep five
and deny the sixth under the new cap of four. Include pending work,
a second device with its own grant and the [P040 races](../040-custodial-redelivery-and-tombstones.md#f2f-rotation-tests).
No excess usage or eviction across contacts. Refuse a 31-day
metered grant before readiness under 30-day coverage. Test cleanup
with a supported live grant and stale restore. Preserve consumption
or suspend use.

### FI09. Lost reply, rotation and independent queries (FD09, FW07) {#fi09}

Use the loss pattern in
`node:daemon/src/peer_runtime_host/response_loss.rs`. Its
`send_for_response` hook checks a specific admission shape. The
session-bound methods pass through. Observe the actual selected
method and prove one matching reply was discarded before A consumed
it. Never switch send paths to activate the fault.

Run FI01 up to B's commit at 10 s and receipt, with a one-record cap.
Save A's protected tuple before sending. Drop only the final peer reply.
Restart both nodes. Observe the AD worker before any manual query.
A cannot infer acceptance or repeat the push. At 15 s obtain the
authorized historical outcome despite a spent invitation and full
inventory. Use fresh challenges for [readback](#readback).

Also run both the unrotated invitation and sealed deposit with A
offline after loss until 300 s. Without prior readback, use only
A's saved tuple and fresh availability authority to select the live
claim. Outcome lookup must fail then. Keep B's evidence current.

| Separate run | Required observation |
| --- | --- |
| Disposable one-record bucket with `rotate-oldest` active throughout | At 30 s replace the first copy under fresh authority for the same owner, contact, kind, purpose and target. At 31 s read historical acceptance. Verify at B that only the replacement is live. No resurrection, refund or disclosure of the replacement. |
| No rotation, invitation and claim end at 600 s | Outcome succeeds immediately before 300 s and fails at 300 s. Confirm availability at 300 s and just before 600 s. Deny use at 600 s. |
| FI07 committed sealed deposit, lost reply | At 300 s deny outcome and verify availability by the saved deposit tuple under fresh permission. Keep the 3610 s deadline. No return. |
| Withdraw one permission at a time | Preserve the other authorized answer within its own deadline. Swap proofs between purposes. Return the same unavailable result for missing, foreign, mismatched and denied queries. |
| Interrupt before finality or restore with missing evidence | Preserve pending or unknown. No new push, charge or claim. Reconcile locally before a permitted retry. |
| Lose the query reply too | No second payload. Recover the result only under fresh query authority within its own deadline. |

### FI10. Privacy and regression controls (FD10, FW06, FW08) {#fi10}

Seed distinguishable private values. Inspect successful and failed
exchanges, both correlation layers, Flow inputs, local diagnostics
and exported traces. Keep proofs on their authorized exchange only.
No audience list, shared stage key, membership, private allocation
or relay intent on the wire. No raw identifiers, credentials
or content in the evaluator or diagnostics. Reject unfiltered reply
metadata and an unbound success. Deny B2 access to B's private
receipt and bytes at the owner boundary. Check for zero display
events without requiring the later UI scenarios.

Interleave ordinary INAC, AD, Agora and Messaging controls with
reserved operations on the same connection where supported. Preserve
ordinary grants, invitation behavior and the dedicated Messaging
status query. Strip a reserved class or purpose. No generic fallback.
Test a private signal, protected report and a public record forbidding
identifiable delivery. Observe zero peer probes at A. Inject the
unreleased record at B separately and require refusal. No direct
admission creates source weight, a card or a new publication.

## Trade-offs

One explicit target isolates admission from group expansion. Live
issuance and storage expose failures hidden by the isolated probes,
at the cost of more setup. Acknowledgement can lag a durable write
while the receipt is repaired. Its original expiry still applies.

## Failure modes and mitigations

If an earlier refusal masks a later check, keep both the failing
run and a separately authorized control that reaches the intended
boundary. If the owner cannot establish the fate of a write, stop
automatic replay. If an observation is missing, mark it unmeasured.
A zero count needs a working observer with a positive control.

## Open questions

Can the current session pin cover the outbound worker's actual send?
Can the chosen storage owner check revisions on restart and preserve
the exact hold interval? Retain the smallest failing input and first
divergent operation before proposing a port or schema extension.

## Evidence and next actions {#completion}

1. Start with FI01 and its ordinary relay control, then interrupt
   after the first commit. Expand to both disposition sources,
   both transfer classes and the [profile matrix](#profiles).
2. For each FI case retain the Node, fixture, registry, policy and
   plan revisions, command, topology, profile, clock and fault point.
   Compare expected and observed frames, host calls, debit counts,
   claim times, receipt and query results before and after restart.
   Include forbidden calls with observed zeros and the first refusal.
   Use synthetic participants. Compare exact bytes locally and
   export only redacted results.
3. Close P042-F2F-002 only with the [prerequisite results](#controls)
   and reproducible FI01–FI10 evidence for the required profiles.
   Record blocked positives separately. A correct refusal, recorded
   input or successful isolated probe cannot replace a live positive.
4. Pass deposit evidence to P040-F2F-005 for return and P040-F2F-003
   for reconciliation with relay observations. P065-F2F-002 covers
   broader policy changes and backups. P042-F2F-003 exercises actual
   multiplexing and target retries. P042-F2F-004 retains four-node
   qualification. None is a prerequisite for this two-node run.
