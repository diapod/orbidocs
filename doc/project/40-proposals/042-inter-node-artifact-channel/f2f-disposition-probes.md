# P042-F2F-005: Receiver disposition probes for direct copies

Based on:

- `doc/project/40-proposals/042-inter-node-artifact-channel.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel/f2f-wire-probes.md`
- `doc/project/40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md`
- `doc/project/40-proposals/065-local-relationship-layer/f2f-policy-probes.md`

## Executive summary {#scope}

**Probe plan frozen, revision 1, 2026-12-20.**
[P042-F2F-005](../042-inter-node-artifact-channel.md#f2f-tracker)
remains `todo` until Node reproduces the required results.

Compare a constant and a registered JSON-e Flow at the same receiver.
For the same choice, require the same authorized calls, omissions and
outcome through restart. Only the storage owner can establish that it
accepted a copy.

### Probe plan revision 1 {#revision-1}

The freeze covers the [controls](#controls) for both identity profiles,
the [F-01–F-07 admission checks](#reuse), the paired fixtures, the
[FD01–FD10 probes](#acceptance), their expected observations and the
[completion criteria](#completion). Changing these requires a new plan
revision. The local examples define test inputs only. Schema Gate
remains open and the Alpha gate is unchanged.

Use recorded inputs from the [wire](f2f-wire-probes.md#revision-1)
and [policy](../065-local-relationship-layer/f2f-policy-probes.md#revision-1)
probe plans, both at revision 1. Their Node trials can run independently.
Keep live issuance, transport and storage evidence with their owners.

## One record, three destinations {#delivery-path}

[P042-F2F-003](../042-inter-node-artifact-channel.md#f2f-tracker)
covers [multiplexing through Artifact Delivery (AD)](../042-inter-node-artifact-channel.md#f2f-reuse).
In this example A selects three compatible targets in one parallel
stage through an inline plan or a named route. AD uses INAC for each
direct exchange. Each receiver controls its own disposition.

```mermaid
flowchart TD
    A["A releases one signed record"] --> AD["AD · artifact.delivery.send"]
    AD --> D["D · Agora relay"]
    AD -->|INAC offer| B["B · Local disposition"]
    AD -->|INAC offer| C["C · Local disposition"]
    D --> Published["Published on Agora"]
    B -->|Ready| Push["INAC push to B"]
    Push --> Check["B · AD admission and owner recheck"]
    Check --> Store["Private storage commit"]
    Store --> Receipt["Private Memarium receipt"]
    C --> Refused["Refused before transfer"]
```

P042-F2F-005 isolates the receiver's [three phases](#phases). B checks
the choice from configuration or JSON-e Flow before readiness, against
the transferred bytes and again at commit. C refuses before any payload
reaches it.

With `success/policy` set to `all`, the stage fails even though D
published the record and B kept a copy. Preserve each outcome and
never resend to successful targets. If grants, carriers or retries cannot be
isolated, choose [separate AD requests](f2f-admission-baseline.md#plans)
before the first send.

## Context and controls {#controls}

Run the actual local Node admission path for the reserved classes.
Exercise the check before cached results, local configuration,
evaluator, validation, attempt ledger and recovery. Use these boundaries
to run independently of the other Node trials.

| Source | Supply to this probe | Evidence left to its owner |
| --- | --- | --- |
| [P042-F2F-006 r1](f2f-wire-probes.md#revision-1) | Recorded verified peer and exchange facts, including changes between calls | Typed frames, proofs, session continuity and WSS |
| [P065-F2F-003 r1](../065-local-relationship-layer/f2f-policy-probes.md#revision-1) | Recorded owner decisions, accounting references, limits, revisions and expiry | Live relationship resolution and policy evaluation |
| [P040 r1](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions) | Verified grant facts and recording ports for prompts, issuance, debits, storage and receipts | Real issuance under P024, inventory, durable holds, rotation and return |

Use the [F2F03 fixtures](f2f-admission-baseline.md#fixtures) and
[paired owners](../065-local-relationship-layer/f2f-policy-probes.md#peer).
Start with A sending one released, signed comment to B. B has opted
in, has space and has no relay. Disable display and rotation. Vary
one input per clean run. Keep independent expected results. A recorder
may supply an owner response but cannot fill in a missing binding,
choose a target or suppress a duplicate call.

Keep the identity profile in the verified input. Use V1 in isolation
after cutover. Repeat local decisions with recorded
[successor controls](../042-inter-node-artifact-channel.md#f2f-proof)
and reject mixed profiles. Use the unregistered snapshot for the
standing readable best-effort refusal. Keep new sealed deposits
disabled for an unsupported profile. Run their positive controls
under V1. Report each profile separately. A recorded proof cannot
qualify issuance or a carrier.

## Probe contract and implementation recommendations {#reuse}

F-01–F-07 below refer to the disposition review. They leave the
[admission baseline](f2f-admission-baseline.md#revision-1) intact.
The implementation observations refer to Node `bfb6964e9`.

### F-01. Guard both entry and replay {#binding}

Reserve `f2f-agora-record.v1` and `f2f-memarium-blob.v1`, each with
`application/json`, for one local owner even when intake is disabled.
Require the authenticated remote INAC path. Reject wildcard, ordinary
Flow, relay and local component substitutes. Use the registration
guards in `node:artifact-delivery/src/minimal_trace/admission.rs` as
a starting point. Check their limits and identity assumptions before
sharing them. Keep ordinary AD registrations unchanged.
The current minimal profile requires a 32-byte opaque handle and
caps the buffer at 64 KiB. Reuse its checks only where compatible
with [FW04](f2f-wire-probes.md#fw04).

Carry these facts privately from the trusted host. A test may inject
them at that boundary only. No descriptor metadata, HTTP request,
preflight hint or Flow value can stand in for them.

| Lifetime | Verified facts and checks |
| --- | --- |
| Attempt | Scope the opaque key to the authenticated forwarding participant and receiving owner. Bind both nodes, recipient binding, profile, purpose, class, media type, exact transfer digest, length, native identity when verified, requested and agreed terms, fixed cutoff and the grant ID and signed digest once issued. |
| Local decision | Pin the owner allocation, accounting reference, approval, policy and effective configuration revisions, decision source and resolved target. Bind the actual Flow definition and projection when used. Keep this information local. |
| Exchange | Check the current operation, caller proof, session generation, challenge, correlations, readiness and reservation as applicable to that step. Renew exchange evidence independently of the attempt. |
| Current use | Check the verified pair, blocks, permission for this operation, status, withdrawal and earliest applicable expiry before protected access. Recheck before any new effect. |

Validate the caller and requested scope before looking up an outcome.
Compare the stored binding before disclosure. Resolve a historical
query against the original terms under current query authority.
A changed target cannot redirect that query. Keep a restricted
binding check separate from reading or returning the result.

In `node:artifact-delivery/src/lib.rs`, `admit_standard` can return a
final record before preflight. `admit_minimal` can also return early.
Neither generic key independently proves the participant pair and
grant. Put this check before either shortcut. Reuse the host-supplied
context pattern of `InboundAdmissionRequest.messaging_push` and the
reservation pattern in `node:inac-host/src/messaging_attempts.rs`.
Keep Messaging's types, grants and status operation exclusive to it.

### F-02. One choice and one host effect {#choice}

Resolve one source in B's effective configuration. Validate its result
with one closed decoder in the direct-copy owner. Reject ambiguous
sources, duplicate keys, unknown fields and implicit conversions.

| `decision` | Other required fields | Meaning |
| --- | --- | --- |
| `refuse` | None allowed | End the attempt without a write. |
| `prompt` | `target/ref`, `retention`, `max-seconds` | Request B's approval for those terms on one attempt. |
| `accept` | Same three fields | Request storage within the permission already established. |

Resolve a nonempty local target reference to one approved private
allocation. Require `best-effort` or `committed` as agreed and a positive
integer ceiling in seconds. Check arithmetic and enforce all shorter
limits. Never let a choice supply a grant, owner, claim, status,
rotation rule, view or reply. Only the host constructs the AD result.

The local fixture selects a constant for **standing readable custody**.
B has separately authorized exposure to B's node and a committed hold.
Reuse the [P042 target mapping](../042-inter-node-artifact-channel.md#f2f-disposition).
In the paired run replace only `disposition` with
`"flow/ref": "f2f.custody"` referencing the next fixture. These are
test inputs for the proposed owner, outside the daemon configuration
and wire contracts.

```json
{
  "targets": {
    "friend-copies": {
      "store": "memarium",
      "space": "personal",
      "area": "direct-copies"
    }
  },
  "disposition": {
    "decision": "accept",
    "target/ref": "friend-copies",
    "retention": "committed",
    "max-seconds": 3600
  }
}
```

### F-03. Reuse the pure evaluator {#flow}

Reuse a registered instance and the evaluator limits in
`node:middleware-runtime/src/json_e_executor.rs`. Validate the complete
fixture against the Node schema
`node:middleware-runtime/schemas/json-e-flow-middleware.schema.json`
and load it through the typed executor. Here the host projects just
`{"ceiling": 3600}` from the authorized local policy. This is the
maximum requested duration before applying the grant and owner bounds.

```json
{
  "id": "f2f.custody",
  "module_id": "f2f.receiver",
  "component_id": "f2f.receiver.admission",
  "template_id": "f2f.custody.v1",
  "profile_version": "orbiplex.json_e_flow.v1",
  "context_contract": "f2f-disposition-probe.v1",
  "context_projection": {"ceiling": "$.ceiling"},
  "helper_profile": "orbiplex.json_e.helpers.basic.v1",
  "helpers": [],
  "allowed_calls": [],
  "allowed_decisions": [],
  "limits": {
    "max_template_bytes": 4096,
    "max_context_bytes": 1024,
    "max_output_bytes": 1024,
    "max_evaluation_depth": 8,
    "max_collection_size": 16,
    "max_string_bytes": 128,
    "timeout_ms": 1000,
    "max_flow_steps": 2,
    "max_loop_steps": 1
  },
  "trace_policy": {
    "success_sample_rate": 0.0,
    "failure_sample_rate": 0.0,
    "retain_recent": 1
  },
  "steps": [
    {"kind": "render", "id": "choose", "as": "choice", "template": {
      "decision": "accept",
      "target/ref": "friend-copies",
      "retention": "committed",
      "max-seconds": {"$eval": "ceiling"}
    }},
    {"kind": "respond", "id": "return", "input": "$.choice"}
  ]
}
```

Allow only bounded render and respond steps. Reject calls, decision
hooks, extra grants, raw signals, host time and unapproved projections
before execution. Select only required fields from verified purpose,
permitted outer kind, encoded length and bounded policy outcomes.
Construct the minimal invocation **before** projection. The generic
`inbound_json_e_flow_acceptor_payload` in `node:ad-host/src/acceptors.rs`
includes peer, key and payload. The generic Flow acceptor also decodes
an AD result directly. Reuse its executor setup and rejecting invoker
inside the domain owner, without either generic conversion. Inspect
errors and traces even when sampling is off. Never register a second
acceptor or grant storage capabilities to a Flow.

### F-04. Decide in three phases {#phases}

1. **Prepare.** Apply [FW03](f2f-wire-probes.md#fw03) to the offer.
   There are no payload bytes yet. A claimed family is a hint. If
   possible readable kinds differ in permission, prompt, target or
   required terms, require independent family evidence or refuse.
   Otherwise use only terms safe for all remaining kinds. Resolve the
   disposition before readiness. Only a verified, authorized exchange
   can reserve one push. A probe cannot allocate storage.
2. **Verify.** Check the fresh push proof and reservation on the same
   session. Verify inline placement, actual length and digest. Follow
   [FW02](f2f-wire-probes.md#fw02) for native IDs and family evidence.
   Verify the released readable record using the existing Agora and
   family validators without invoking relay ingest. Verify only the
   outer signed blob and inline ciphertext for sealed custody. Apply
   the actual kind's rules and accounting before allocating space.
   Re-evaluate the choice within the prepared bounds. Reject any
   discrepancy before storage. Never ask a new question on push.
3. **Commit.** Revalidate authority, eligibility, limits, fixed terms,
   approval and the resolved target at the owner commit boundary.
   Include the allocation generation, effective configuration and Flow
   revision even if the labels are unchanged. Compare the validated
   choice again. A changed decision or binding stops the write. Require
   new approval for changed terms. Serialize the final check with
   commit or require a conditional owner commit on those revisions.

### F-05. Compose consent and the prompt {#prompt}

Apply [P065 precedence](../065-local-relationship-layer/f2f-policy-baseline.md#rules)
first. Treat the [P040 grant rows](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
as independent conditions. A denial, block or indeterminate decision
stops both paths before evaluation. A refused standing request cannot
switch to a prompt. An explicit `refuse` always stops intake.
A `prompt` requires a configured prompt rule even if automatic
intake would be permitted.

| Verified input | Choice | Permitted action |
| --- | --- | --- |
| Prompt required, no approval | `accept` | Refuse automatic intake. |
| Explicit prompt rule and valid pre-grant proof | `prompt` | Ask B once for the exact offer. No readiness, debit or storage yet. |
| Same approved prompt, matching single-use `inac.invitation` and fresh grant proof | Same `prompt` | The condition is satisfied for this attempt only. Continue without a second question. |
| Standing readable `best-effort`, unregistered `inac.direct-copy` | Any | Refuse even with a local permit. Never substitute `inac.push` or Messaging. |
| Standing readable `committed` | `accept` | Require current `memarium.custody` and authorized plaintext exposure. |
| Sealed deposit in either agreed mode | `accept` | Require `memarium.custody`. Use the sealed bucket only. |

Bind the question to the pair, attempt, offered descriptor, permitted
kind or safe set, target, terms, deadline and revisions. Repeating
prepare while pending returns the same pending decision. Serialize
approval and attach the issued invitation exactly once. Recheck it on a
fresh grant-bound challenge before readiness. A declined or expired prompt
cannot be revived by retry. Preserve the binding across reconnects
while requiring fresh exchange proofs. Never use `inac_offer_key` alone
or run the ordinary contact creation branch in `node:inac-host/src/lib.rs`.

### F-06. Record the owner's boundary {#effects}

Use the same recording ports for both choices. Record the order,
arguments, results and counts of actual calls, including reads, prompt,
issuance and debit. These are observations of existing responsibilities,
not new public operations. Keep the scripted inventory and failures
independent of the host's decision.

| Boundary | Required observation |
| --- | --- |
| Attempt | Serialize the durable binding before the first debit. Reconcile any earlier attempt first. |
| Grant | Follow [P040 accounting](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#debit). Charge a valid first push once. Keep the debit after a later domain refusal or failed write. |
| Capacity | Check the owner, stable pair reference, kind, full encoded length, limits, existing claims and outstanding reservations. Record the resolved private target. |
| Commit | Compare exact transfer bytes, private provenance, owner, attempt, mode, first durable acceptance time, independent claim and actual end. Reject inadequate promises before commit. |
| Receipt | Bind a bounded private Memarium receipt to the owner commit even with another store. Acknowledge only after both are established. |
| Reconcile and release | Query the original owner by the bound attempt. Release only its provisional allocation after known failure. Repair a missing receipt from the original commit without another payload write. |

Check the [hold calculation](../040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#lifetime)
at the first durable acceptance. Neither staging nor replay sets the
clock. Check required minimum duration before readiness and at
commit. Separate the attempt cutoff from the agreed hold and the debit
history. Compare the proposed port with `retain_inline`, `retain_transfer`,
`retained_result`, `read` and `release` in
`node:artifact-delivery/src/custody/mod.rs` and the erasable Memarium
owner. A parsed envelope in a fact cannot prove exact byte retention.
Keep real limits and implementation choices with P040 and P036.

### F-07. Recover by attempt {#replay}

Use the [attempt table](f2f-admission-baseline.md#attempt) and
[FW07](f2f-wire-probes.md#fw07). Reopen the real local attempt state
and supply the original owner's recorded state separately. Reuse
the interrupted admission tests in
`node:artifact-delivery/src/minimal_trace/admission/tests.rs`.
A retryable AD result alone cannot authorize another effect.

- Serialize concurrent uses of the same attempt. Retry only after
  authoritative proof of no effect, no debit and no pending work, or
  proven non-emission, under fresh authority before the cutoff.
- Reconcile pending work and preserve debits. Missing evidence after
  restart leaves the result unknown. Stop while the outcome is uncertain.
- Authorize historical outcome and live availability independently.
  Serve only the requested metadata. A query may charge its own budget.
  It cannot run the disposition, prompt, mint, push, debit, allocate,
  rotate or extend a deadline. Recover a missing receipt through local
  reconciliation, outside the query.

## Acceptance FD01–FD10 {#acceptance}

Run each common case on both sources from clean state with a controlled
clock. Compare each to the expected trace before comparing them to each
other. For source-specific failures keep the other source as a separate
control. Use independently valid evidence at every unrelated boundary.

### FD01. Equivalent choices (F2F03) {#fd01}

Use the [constant](#choice) and [Flow](#flow) with a 3600 s committed
hold, grant expiry at 7200 s and no tighter bounds. Commit at 10 s.
Require one debit on the metered grant, one claim ending at 3610 s,
one receipt, hidden initial view and identical bytes at the same target.
Compare claim bindings across runs, allowing fresh opaque IDs. Hold
those IDs fixed within each run. Repeat with a threaded reply, textless
opinion and released public rumor with their required proofs. In a
fresh pair use 1800 s in the constant and projected ceiling. Expect
1810 s. This catches a Flow that ignores the input.

### FD02. Invalid configuration or output (F2F03) {#fd02}

Test zero or two sources, missing instance, unknown target, malformed
choice, repeated key, extra field, invalid duration and an AD result
with `status: accepted`. Try a host call, decision hook, clock projection,
over-budget output and forced timeout. Reject before effects with no
fallback. Exercise invalid choices through each decoder entry. Reject
forbidden steps at load even when the branch would not run. Separately
return a valid `refuse` from each source. Observe a policy refusal with
no prompt, debit or write.

### FD03. Crossed owners before lookup (F2F02/04) {#fd03}

Seed a completed attempt and warm the cache. Use A and A2 on one node
and B and B2 on another. First allow each pair on its own attempt.
Then substitute one participant, owner, operation, grant digest, proof
or attempt binding. Try a blocked alias, withdrawn permission and a
caller-supplied context. Require zero protected outcome reads, prompts,
debits and writes on a failed authorization. A foreign, missing or
denied query returns the same unavailable result. A block for B2 alone
leaves B's control intact.

### FD04. One prompt (F2F03/04) {#fd04}

Run every [consent row](#prompt). For the prompted pair use `prompt`
and `best-effort` in both choices. Repeat prepare while pending, after
approval and after restart. Observe one question, one invitation and
one authorized attempt. Replaying a prompt proof for push fails.
Change just the digest, size, terms or owner and require no reuse.
Exercise decline and bypass separately. With automatic contact creation
enabled, no contact, membership or Messaging consent changes.

### FD05. Kind and representation (F2F03/05/06) {#fd05}

Offer an unproven comment where opinions use a different target.
Refuse before transfer. Repeat with common safe terms and verify the
actual family on push. Substitute a conflicting family, wrong signature,
changed bytes under the same native ID and a cheaper bucket hint.
A hint cannot lower the charge. Reject conflicting proofs or terms.
For the signature case try the old transfer digest, then a fresh
attempt authorized for the recomputed digest. Require transfer and
author verification to reject the respective inputs.
Use the [sealed controls](f2f-wire-probes.md#fw02) in both retention
modes. Require the exact outer bytes and zero fetches, decryptions,
inner classification, display or readable fallback.

### FD06. Target and revision changes (F2F03/09) {#fd06}

In a clean run remap `friend-copies` to an approved private store.
Only the payload target changes. Then remap during staging, replace
the allocation, change owner policy or change the Flow behind its
unchanged ID. Inject withdrawal between the last check and commit.
No stale write or silent redirection. Try unsafe Personal, unavailable
storage and a sender-selected target or Flow. Refuse without fallback.

### FD07. Bounds and independent clocks (F2F02/03/09) {#fd07}

Use the [P065 limit rows](../065-local-relationship-layer/f2f-policy-probes.md#limits)
in both group orders. Compare records, bytes and seconds separately.
Removing Ola's override with five live copies preserves five and
refuses a sixth under the new cap of four. Include pending allocations
and a second device. Reject an unmet minimum hold at offer and again
at commit in separate runs.

With a 60 s predicate TTL and proof expiry at 5 s, pass immediately
before 5 s and refuse at equality. Extend only the proof and pass
at 5 s. Negotiate earlier for those runs.
Separately use [FW05](f2f-wire-probes.md#fw05) with readiness at 5 s.
Replace the session at 6 s or expire readiness at 20 s. Neither allows
the old push. Negotiate at 299 s with a 300 s attempt cutoff. Test the
last valid instant and equality for push and commit independently.
For the commit pair, push before the cutoff in both runs. Keep all
other evidence live and never move the cutoff.

### FD08. Interrupted effect (F2F02/03/09) {#fd08}

Race two identical pushes. Inject a storage refusal and a lost receipt
response separately. Interrupt after durable binding, after debit,
after capacity reservation, after commit before receipt and after
receipt before AD records success. Reopen after each fault.
Compare [owner calls](#effects). No second debit, concurrent write,
duplicate claim or premature acceptance. With a known failed write,
release capacity once and preserve the debit. With an unknown result
stop. With a known commit and missing receipt repair only the receipt.
Prove a safe retry separately with no effect, debit or pending work.

### FD09. Readback after a lost reply (F2F02/06/09) {#fd09}

Commit at 10 s, lose the reply and reopen. Allow authorized outcome
readback at 15 s with a spent invitation and full inventory. In the
one-record disposable fixture supply recorded rotation at 30 s. At
31 s observe prior acceptance and no current hold. In a separate run
without rotation use invitation and claim expiry at 600 s. Keep
status evidence fresh. Permit outcome just before 300 s and refuse at
300 s. At 300 s allow only an independently authorized availability
query. Withdraw each query permission in turn. Check the original
deadlines and [query omissions](#replay).

### FD10. Isolation and compatibility (F2F03/08/10) {#fd10}

With and without a local relay observe zero relay calls, public writes,
sync, Messaging cards, forwarding or source credit from admission.
Remove the exact owner and try a wildcard, ordinary Flow and local
submission. Reject these, file bodies, references and streams without
resolution. Check the agreed inline limit and one byte over. Keep
ordinary Agora ingest dependent on its relay and run ordinary AD and
Messaging controls. Inject an unreleased record at B and reject it.
Only the sender trials can prove that A never offered it. Check the
input, success and failure traces and peer replies for seeded private
fields. No raw identifiers, credentials, payload or membership details
may enter the evaluator or diagnostics.

## Trade-offs

The recording owner makes failures reproducible and allows work before
live issuance. It cannot prove storage durability, wire privacy or
session continuity. The restricted evaluator sacrifices general workflow
features to keep the two sources interchangeable.

## Failure modes and mitigations

Two equal results can both be wrong. Check exact calls and forbidden
calls against an independent expectation. Repair just the failed input
for a positive control. Treat a lost binding or missing observation
as a gap. Never patch it in the recorder or infer success from silence.

## Open questions

Can the existing AD binding and recovery operations cover the full
attempt under concurrent replay? Can an existing owner fence commit
against a stale target? Record the smallest failing input and first
boundary of divergence before extending any port or ledger.

## Evidence and next actions {#completion}

For each FD case record P042-F2F-005 plan revision 1, fixture revisions,
Node commit, profile, configuration and registry snapshot, clock,
command, input variation, expected and observed decisions, first
refusal and ordered call counts including zeros. Keep exact comparisons
local and export redacted evidence.

1. Exercise FD01 and FD03 through the real local entry before widening
   the matrix. Retain the smallest counterexample to existing reuse.
2. Close P042-F2F-005 only with reproducible Node results for FD01–FD10.
   Identify blocked cases and missing prerequisites. A refusal cannot
   replace a required positive. This plan alone closes no task.
3. Pass the calls to [P040-F2F-004](../040-custodial-redelivery-and-tombstones.md#f2f-tracker)
   for real inventory and rotation. [P042-F2F-002](../042-inter-node-artifact-channel.md#f2f-tracker)
   joins the live owner, policy and transport. Keep the four-node
   qualification in P042-F2F-004 and the Alpha gate unchanged.
