# P042-F2F-006: Direct-copy wire probes for AD and INAC

Based on:

- `doc/project/40-proposals/042-inter-node-artifact-channel.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md`
- `doc/project/40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md`
- `doc/project/40-proposals/065-local-relationship-layer/f2f-policy-probes.md`
- `doc/project/40-proposals/024-capability-passports-and-network-ledger-delegation.md`

## Executive summary {#scope}

**Probe plan frozen, revision 1, 2026-12-17.**
[P042-F2F-006](../042-inter-node-artifact-channel.md#f2f-tracker)
remains `todo` until Node reproduces the required results.

Trace the same direct copy from an AD target through the authenticated
INAC exchange to the receiving owner's input. Identify the first
boundary that changes the decision or loses a binding.

### Probe plan revision 1 {#revision-1}

The freeze covers the [controls](#controls) for both identity profiles,
the [FW01–FW08 probes](#acceptance), their expected observations and
the [completion criteria](#completion). Changing any of these requires
a new plan revision. Schema Gate remains open. This freeze approves
no new wire field, passport version or change to the Alpha gate.

Keep the [P042 admission rules](f2f-admission-baseline.md#revision-1),
[P040 permissions](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#revision-1)
and [P065 policy](../065-local-relationship-layer/f2f-policy-baseline.md#revision-1)
at revision 1. Use the [P024-F2F-002 probe plan, revision 1](../024-capability-passports-and-network-ledger-delegation.md#f2f-probes-r1)
for successor inputs. Its issuer and verifier trials remain open.

## Context and controls {#controls}

**Review findings F-01–F-07.** These labels refer to the wire review,
separate from the decision numbers in the admission baseline.
At Orbidocs `090c8d76` and Node `16e6cbe7e`, validation of edited
examples against the two JSON Schema trees gave the following results.
The Rust column comes from reading the validators. No live WSS result
follows from this comparison.

| Mode | AD both trees | INAC Orbidocs | INAC Node | Rust AD and INAC |
| --- | --- | --- | --- | --- |
| `invitation-passport` | V1, V2 | V1, V2 | V1, V2 | V1, V2 |
| `capability-passport` | V1, V2 | V1, V2 | neither | V1, V2 |
| `custody-passport` | neither | V1 | neither | V1 |

Both INAC schemas required one location on an offer but accepted a push
with zero or two. Both accepted 257 copies of `ó` as one extra metadata
value. Rust counts its 514 UTF-8 bytes against a limit of 512.
Keep these as reproductions of the old behavior. Use the gate column
in [P042 F-01](f2f-admission-baseline.md#grammar) as the independent
V1/V2 oracle for FW01.

Run pre-cutover and successor fixtures separately. Pin the P024 keys,
consent decision, signed grant, status, clock and registry revision.
Keep the unregistered refusal after registration and parity enable
the standing best-effort positive. Exercise the selected successor
in isolation before activation. This plan assigns no passport version.

Replay signed transcripts only to compare fixed inputs. For a live
WSS probe, have the controlled caller sign the actual verifier challenge
on that session. Use the same approved grant bytes on retry. Submit
the old caller proof as a refusal control. If no test signer can answer
the new challenge, record the missing positive. Never make a verifier
accept a recorded challenge to complete an exchange.

## Probe method and implementation recommendations {#reuse}

Use one collection of **local test data**. Expand the [six grammar pairs](f2f-admission-baseline.md#grammar)
and [four permission rows](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
separately. A shape test can use an incomplete passport. A permission
test needs a valid signed control with its private decision and status.
Vary one decision input at a time. Recompute dependent lengths, digests
and signatures when testing a policy refusal. For instance, a malformed
signature cannot prove that a valid grant for another owner was refused.
Keep expected observations independent of the validator under test.

For example, the following row requests one variation on an allowed
standing custody exchange. The runner resolves local aliases before
building the frames. None of these test keys belongs on the wire.

```json
{
  "case/id": "FW05",
  "control/ref": "readable-committed",
  "profile/ref": "pre-cutover",
  "change": "replace-session-after-readiness",
  "expect": {
    "old-reservation/usable": false,
    "replacement/payload-count-before-fresh-readiness": 0,
    "attempt/changed": false
  }
}
```

1. Seed the [P042 fixtures and clock](f2f-admission-baseline.md#fixtures).
   Use the [P065 dispatch observations](../065-local-relationship-layer/f2f-policy-probes.md#dispatch)
   as the sender's comparison point. Start with one explicit target.
   Compare a named route and a group after that path works. Preserve
   route limits, classification and each participant's local choices.
2. Run the same AD envelope and corresponding INAC frames separately
   through `doc/schemas` and `node:protocol/contracts/schemas`, with local
   references resolved. Use the typed readers and validators in
   `artifact-delivery-core` and `inac-core`. Exercise authenticated
   component requests at `daemon/src/endpoint_routes/artifact_delivery.rs`
   and `inac.rs`. Compare immediate AD with deferred submission through
   the worker's actual dispatch. A 202 response proves enqueue only.
   Check the INAC route's operation and response schema too. A local
   component may pass shape checks without any remote peer authority.
3. Use [S023](../../60-solutions/023-artifact-delivery/023-artifact-delivery.md#f2f-delivery)
   to observe the accepted target, then run the real AD adapter,
   authenticated WSS codec and [S017](../../60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel.md#f2f-copies)
   peer path in both directions. Compare the reply at A with what B
   sent. The peer path deserializes and validates a typed frame directly.
   Run malformed controls at the peer decoder even when the daemon
   rejects them first. Compare the original JSON with the typed fields
   so a silently discarded selector cannot count as a rejection.
4. Use recording ports for prompts, debits and storage. Observe the
   actual calls and the verified owner input. Never repair a lost
   binding in the recorder. Reuse an existing operation or configuration
   first. If it cannot express the requirement, retain the smallest
   failing frame and seek review of a bounded, versioned change.

Start with these controls in `node:ad-host/src/transport.rs`.

- `remote_explicit_capability_authorization_pushes_without_offer`
  preserves the ordinary fast path. For a reserved class with a grant,
  require an offer first.
- `inline_offer_is_metadata_only_without_a_fabricated_indirect_location`
  supplies a descriptor control. Check it again with the standard
  adapter metadata and both reserved classes.
- `historical_read_uses_only_existing_session_and_both_correlations`
  supplies the response checks for FW05.
- `minimal_push_keeps_the_exact_opaque_handle_across_retries`
  supplies a retry control. Also check the independent artifact digest
  and both recipients in FW06.

Reuse these fixtures without changing the trace profile to obtain a
passing result. Test reserved and ordinary behavior side by side.

## Acceptance {#acceptance}

### FW01. Authorization grammar and scope (F-01) {#fw01}

Use the original `private-whisper.artifact-delivery-envelope.json` and
`push-inline.inac-control.json` as controls. Apply the [F-01 substitutions](f2f-admission-baseline.md#grammar)
for shape only, without sending private content. Compare all six pairs
with the frozen grammar at each applicable boundary. For daemon and
WSS runs use complete examples of the corresponding mode and version.
For the forbidden V2 custody pair, put an otherwise valid V2 passport
in custody mode and require grammar refusal. Record shape acceptance
independently of any later permission refusal.
Reject unknown versions, missing fields, extra authorization keys and
invalid mode pairs. Reject an invalid supplied authorization at the
adapter too. Dropping it and starting an uncredentialed offer fails.

For F2F03/04/06 use [S006](../../60-solutions/006-capability-binding/006-capability-binding.md#f2f-consent)
to check one complete permission row before allowlists, automatic
admission and cached results. Swap caller, issuer, owner, mode, class,
digest and profile separately. Reject missing axes, extra callers,
overlapping profiles in either order, V2 Messaging and V3 service grants.
Use committed readable custody as a standing positive. Test the
[unregistered ID refusal](../072-capability-registry.md#f2f-consent)
separately from explicitly repeatable consent after registration.

After [P104-013](../104-post-quantum-cryptographic-migration.md#f2f-cutover)
keep V1 as an isolated control. Re-run the matrix with the successor.
Check `node:did:obx` at the AD target, issuing node, peer constraint
and authenticated peer. Check `participant:did:obx` at the issuer
binding. Exercise the independent `agora-destination` route in both
trees and the typed reader. At the reviewed revision its
`destination/id` requires `node:did:key` in both schemas. Reject
mixed credentials, stale cached grants and silent fallback. A missing
successor disables that peer path. Report the positive as outstanding.

### FW02. Descriptor and byte placement (F-02) {#fw02}

For F2F03/06 apply this table independently to `f2f-agora-record.v1`
and `f2f-memarium-blob.v1`. Here "pass" covers placement only.

| Location on the reserved class | Offer, including readback | Push |
| --- | --- | --- |
| None | Pass | Refuse |
| Inline only | Refuse | Pass |
| Reference, URL, stream or multiple locations | Refuse | Refuse |

Require remote `inac-direct`. Refuse a local target, mailbox, stream,
file or object handoff before scheduling or upload. On a shared plan
project the class only on the peer target. Check egress on both the
original and projected descriptors. Do not invent a reference from a
digest. Remove the exact handler and try a wildcard with a relay
present. Refuse without fallback, fetch or relay ingest.

For each push verify actual length, transfer digest, content type
and class before owner admission. Test class swaps and altered bytes
under the same native ID. Exercise a malformed push against a valid
reservation. An invalid offer may never reserve.

- For readable copies verify the signed `agora-record.v1`, its
  `record/id` and family proofs.
- For sealed copies B verifies only the signed outer envelope and
  `blob/id`. In an inline [blob](../../../schemas/memarium-blob.v1.schema.json)
  try a referenced `blob/payload`, a wrong decoded length, an unsafe
  key reference and `blob/encryption` set to `none` separately. Reject
  each without fetching. B can check the declaration and ciphertext
  length but cannot attest to the underlying plaintext. A verifies
  the original after recovery. Keep [new sealed deposits](../036-memarium.md#f2f-storage)
  separate from exact historical returns.

### FW03. Negotiation and personal proof (F-03) {#fw03}

For F2F03/04 start with pre-issued committed custody. In a separate
run use prompted readable best effort. Never convert a refused standing
grant into a prompt. Negotiate before payload. Require `prepare` or
`readback` selector on reserved offers. Reject unknown, missing, stripped
or conflicting selectors before generic handling. A legacy receiver's
plain accept cannot establish readiness.

Try this exchange on existing correlated frames. Steps describe facts
to establish, without assigning new operation names.

1. A offers the approved descriptor, attempt, opaque recipient binding,
   purpose, terms, deadline and fresh offer challenge. B issues its own
   verifier challenge on that session. Bound the probe, reveal no private
   state and do not prompt, debit or reserve before verification.
2. For personal consent verify the [P024 caller proof](../024-capability-passports-and-network-ledger-delegation.md#f2f-probes-r1)
   against B's independently approved binding. A pre-grant proof allows
   only a permitted prompt. Pin the resulting invitation on this attempt
   and repeat with a fresh challenge and the exact issued grant.
   Standing consent starts with the grant-bound challenge. For the
   successor compare the P024 signed preimage and role domain at
   both ends, including the grant ID and full signed digest. Reject
   either invalid signature component and stale status after restart.
3. Verify status, scope and the current recipient decision. Require B's
   authenticated [support tuple](f2f-admission-baseline.md#admission)
   bound to A's offer challenge and a reservation for one push.
   Bind the push to a fresh verifier challenge, which B may supply
   with readiness. Recheck authority before dispatch, on receipt and
   at owner commit. Replay the push on the same connection. Require
   zero additional debits or writes. No replacement grant on retry
   or implicit contact.

Use two independently allowed participants on each node. Swap proof,
challenge, operation, peer, recipient, terms or grant without changing
the rest. Refuse before the protected action. Never let a prompt proof
authorize readiness, or a preparation proof authorize a push. A reference
can select only a proof already verified for that exact scope and
session. A missing binding cannot fall back to node trust.

Repeat the prompt with the same sender and descriptor but a different
receiving owner on B's node. The existing `inac_offer_key` alone cannot
select that owner's approval. Refuse before disclosing the invitation.
Give A verified withdrawal evidence after readiness but before send.
Separately withdraw at B after debit but before owner commit. Observe
no emission in the first case and no commit in the second. Preserve
any debit already made.

### FW04. Encoded sizes (F-04) {#fw04}

Measure the serialized offer, challenge, answer, push and readback
with the actual descriptor, grant and proof at each applicable step.
Include maximum legal adapter metadata, JSON escaping, base64 expansion,
the peer envelope and session framing. Record limits and observed bytes
per layer. Exercise the boundary and one byte over with all unrelated
checks valid. Vary one limit at a time where a smaller limit would mask
the result. Keep the first rejection and the largest accepted input.

| Boundary | Control and result |
| --- | --- |
| INAC tokens | Check `correlation/id` and `idempotency/key` with 1 and 256 ASCII token bytes at the grammar boundary. Reject empty, non-token and 257-byte values. A reserved request needs both fields. Require correlation on replies. |
| Flat `meta` | Include existing adapter entries. Check 16/17 properties, 64/65 ASCII token bytes per key and 512/513 UTF-8 bytes per string. Compare 256 copies of `ó` with that value plus one ASCII byte. Reject the excess even when JSON character length passes. |
| Personal evidence | The [composite signature](../042-inter-node-artifact-channel.md#f2f-proof) alone is 4,741 raw bytes. Try a bounded typed proof at negotiation. Refuse splitting it across strings, a bare proof reference or widening general metadata. |
| Inline artifact | Use the smaller approved inline limit. The current INAC default is 64 KiB of decoded payload. Reject oversize before emission without switching to streams or pointers. |
| WSS | At the reviewed Node revision check the 256 KiB incoming frame limit separately from the 1 MiB message limit in `network/src/lib.rs`. Test a single frame and a fragmented message within per-frame bounds. Verify both directions. |

**Implementation note, 2026-12-17.** JSON Schema `maxLength` counts
Unicode code points. Each INAC frame reader must independently enforce
the 512-byte UTF-8 limit on each decoded `meta` string value. In Python
use `len(value.encode("utf-8"))`. Apply the same FW04 boundary vectors
across languages.

Measure request and reply separately. Include the encoded push at
the smaller inline ceiling even when negotiation alone fits. If the
full exchange needs a lower payload limit, require the negotiated
tuple to reflect it before readiness. Reject a larger declared size
before prompting. Never drop proof fields to make the frame fit.

A sender must fit the actual receiver path. A legal message length
alone cannot authorize an oversized single frame. Record an unavailable
measurement if the real encoder cannot produce a boundary input. Test
the decoder separately and keep the encoder gap visible.

### FW05. Session continuity and correlation (F-05) {#fw05}

For F2F02/03 reuse the response checks in
`node:ad-host/src/transport.rs` (`read_peer_admission_status`).
Keep Messaging's `admission/status` body and authority closed.
Check the expected peer, message kind, outer and inner correlations,
operation/status pair, challenge, tuple and remaining time. Mutate
each independently. Require both the worker and the receiving bridge
to preserve authenticated session identity through the exchange.
Trace [the existing peer hook](../../60-solutions/017-inter-node-artifact-channel/017-inter-node-artifact-channel-impl.md)
on both sides. At the reviewed revision `send_peer_inac_frame` decodes
the reply payload. Observe the outer check where the envelope is still
available. Compare each correlation to the corresponding request value.
Replay the first attempt's reply during a second exchange on the same
connection. Even two matching IDs from that old reply must fail.

Replace the connection to the same node after challenge, after
readiness, and between enqueue and send. Repeat on a reused worker.
Pin the actual session generation in host state. Selecting by node or
preventing a new dial alone cannot prove continuity. Reject the old
reservation on both ends. With proven no emission, negotiate afresh
on the new session for the same attempt. If emission was possible,
require [FW07](#fw07) before any retry. An unbound reply cannot
establish admission.

Use independent runs with approval at 0 s. After readiness at 5 s
reconnect at 6 s. Separately keep the session and test reservation
expiry at 20 s. With no earlier push, negotiate at 299 s and cap
readiness at the 300 s attempt deadline. At each expiry check success
immediately before and refusal at equality with the other checks valid.

### FW06. Identity and privacy across targets (F-06) {#fw06}

For F2F01/02/04 give B and C compatible committed terms and distinct
grants. Compare one parallel `all` stage with independent calls in
clean runs. Require one delivery per approved binding on the first
successful pass. A missing C or a second B fails. Capture the actual
frames and receiver observations.
Compare a retry after proven non-emission with a new approved delivery
of the same bytes. Run the lost-reply case separately under FW07.

| Value | Expected relation |
| --- | --- |
| Transfer `artifact/id` | SHA-256 digest of the bytes actually sent. Equal for identical readable bytes. Each fresh sealed deposit has its own outer buffer. |
| Native ID | Verify `record/id` or `blob/id` separately. A custodian sees only the outer ID on a sealed leg. |
| Attempt | One opaque key per approved binding. Stable through retries, distinct across recipients and independent deliveries. |
| Correlations | Fresh per exchange. Verify both layers separately. Neither may encode a shared delivery or stage identifier, even as a prefix. |

At the reviewed revision `next_inac_delivery_correlation_id` includes
delivery and stage IDs. The standard push also uses both in its key.
Test an opaque caller key that differs from both native and transfer
IDs. Verify the descriptor, offer and push still agree on the digest.
Seed distinguishable sentinels. Check the actual offer, push, readback,
outer headers and ordinary diagnostics for these values, other targets,
relay intent, group names and private proof material. Keep required
proofs on the authorized exchange only. Never copy unfiltered reply
metadata to diagnostics. Use the same readable bytes and separately
encrypted copies to distinguish content equality from plan linkage.

Apply the [selector controls](f2f-admission-baseline.md#audience) before
deduplication. Put B and C on one node and reverse the selectors.
Collapse only identical bindings. If a shared stage loses isolation,
choose independent calls before any real send. Keep the original route
and fanout limits across the split. If neither plan preserves them
and the bindings, refuse the peer leg without disturbing D.

### FW07. Evidence, lookup and return (F-07) {#fw07}

For F2F02/04/06/09 pass a verified, owner-scoped binding from INAC
to the AD admission boundary. Reject caller-supplied substitutes.
Check before cached outcomes, generic handlers and any protected
effect. Reuse the [P040 recovery agreement](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return).
Use fresh challenges for each purpose. Readback returns metadata only.
It never prompts, issues a grant, pushes, reserves, rotates or debits
another use. Charge only the query budget.

| Purpose | Probe and expected observation |
| --- | --- |
| Historical outcome | Commit at 10 s and lose the reply. At 15 s allow the exact depositor with current outcome authority despite a spent invitation. At the 300 s attempt cutoff refuse outcome lookup and a new push. |
| Live availability | Use a claim expiring at 600 s with fresh status. At 300 s check independent live-query permission before lookup. Permit the saved deposit tuple without a receipt. A receipt alone grants nothing. |
| Recovery request | Bind a new single-use invitation to the exact `retrieval-request.v1` bytes. Its inner artifact ID selects the deposit. Never substitute a query proof or generic INAC pull. |
| Return | Use the opposite direction, a separate invitation, challenge and attempt for the exact original ciphertext. Verify the exclusive recovery handler. Strip its binding or withdraw permission before dispatch and observe no return or new deposit. |

Use the [P065 clock](../065-local-relationship-layer/f2f-policy-probes.md#peer)
for the first two rows. Keep rotation off. Test outcome lookup just
before 300 s and availability at 300 s with its own authority. Repeat
with a different allowed sender on the same node. Keep missing,
foreign, mismatched and denied queries indistinguishable. Withdraw
authority and replay with a warm cache. Require refusal before protected
lookup or disclosure. Only a known authorized claim can report absence.

After a lost reply inject missing evidence on restart, pending work
and a debit without a final outcome separately. Require unknown or
pending, with no second push, charge or hold. Permit a fresh offer
only on [proof of safe retry](f2f-admission-baseline.md#attempt)
before the original cutoff. In the separate F2F09 one-record bucket,
rotate a best-effort copy at 30 s. At 31 s read historical acceptance
at capacity without a current hold. Compare each call trace with
[P040 accounting](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#debit).

The two recovery legs are outside the reserved deposit classes. Require
exclusive dispatch on each, with independent deadlines and attempts.
B issues the request invitation. A issues the return invitation.
Use the [sealed custody fixture](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
for these legs. Verify availability without the lost receipt first.
A spent readable invitation cannot exercise recovery. Keep the request
bytes fixed, including `requested-at`. Replay the request concurrently
and lose the reverse reply. Require exactly one reverse attempt.
Reconcile that attempt before retry. Never dispatch to the generic
blob handler.

A successful adapter result or generic `already-present` cannot prove
a hold. Run the separate [F2F06 cutover clock](../040-custodial-redelivery-and-tombstones.md#f2f-cutover)
with current query and return authority and unchanged historical bytes.
Record the handoffs here. P040-F2F-005 must prove actual recovery.

### FW08. Compatibility and independent release {#fw08}

On one pre-cutover connection interleave ordinary INAC, a reserved
offer and a Messaging exchange. Preserve ordinary invitation handling,
allowed reference transfers, V2 Messaging and its dedicated status
query. At cutover repeat with each family's admitted profile. Compare
unsupported profiles with their own refusal controls.
An ordinary accept, generic push, wildcard or Messaging grant cannot
stand in for a reserved exchange. Strip the F2F selector or class.
Refuse any attempt to reuse the private binding on the generic path.

Run an independently releasable Agora target D while B is unsupported
or refuses. In the [P035 case](f2f-admission-baseline.md#plans) retain
D's singleton request and journal. Preserve the record, authority, intent
and readback. Repeat with D unavailable and then with a release rule
requiring D first. Only the dependent peer offer must wait for that
prerequisite. Use a comment, a rating without text and a released
rumor with family proofs. A private signal, protected report or
unreleased record must produce no peer probe. Preserve the existing
`whisper-release` submission path.

## Trade-offs

Reusing AD plans, WSS and correlated replies preserves existing limits
and handlers. A fresh verifier challenge costs an exchange. Combine
steps only if the same evidence exists before each protected action.
An isolated fixture makes a refusal reproducible. It cannot prove live
issuance, session continuity on a mock connection or durable storage.

## Failure modes and mitigations

- A schema-only pass can hide a field discarded during decoding. Compare
  the decoded binding and actual handoff, including a stripped field.
- A failure at an earlier gate can mask the intended denial. Supply a
  valid control at the next boundary in isolation. Keep both results.
- If an unsupported peer, missing proof or lost session prevents safe
  delivery, stop that leg. Reconcile uncertain effects before retry.
  Do not silently downgrade, switch recipients or republish.

## Open questions

Can the current control frames carry the challenge, typed proof and
reservation within every applicable limit? Can the worker and bridge
pin one session without changing their public contracts? Answer with
the smallest measured counterexample before proposing an extension.

## Evidence and next actions {#completion}

For each FW case record P042-F2F-006 plan revision 1, the Node and
fixture revisions tested, schema and registry versions, identity
profile, clock, reproducible command, single variation and expected
versus observed result per boundary. Record sizes, the first refusal,
calls made and forbidden calls absent. Use synthetic identities.
Keep raw comparisons local and redact exported evidence.

1. Prepare the V1 controls and the successor cases independently.
   Reuse recorded inputs while upstream issuance is pending. Mark
   unexercised positives explicitly. Before live successor admission
   require P024-F2F-002 Node results and P104-013.
2. Close P042-F2F-006 only with reproducible FW01–FW08 results for
   the required profiles at the actual boundaries, including daemon
   and WSS. Supply the selected encoding, limits and negative vectors
   at Schema Gate. Report the two profiles separately. A legacy pass
   cannot close successor parity. Report blocked cases with their
   missing prerequisite. Neither a blocked required case nor a
   successful refusal can replace its positive control.
3. [P042-F2F-002](../042-inter-node-artifact-channel.md#f2f-tracker)
   repeats admission with real authority and storage. P042-F2F-003
   proves dispatch isolation. P040-F2F-005 exercises live recovery.
   P042-F2F-004 retains four-node qualification. These live runs do
   not block preparation of the wire probes.
