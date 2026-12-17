# P076-050 – Implementing official service evidence

Status: **Implementation contract candidate 1, 2026-12-17.**

Based on: [P076-049 frozen revision 3](service-evidence-baseline.md#revision-3)
and [predictable operator configuration](../../10-challenges/091-predictable-operator-configuration.md).

The [owner tracker](../076-federation-identity-and-network-selector.md#service-implementation)
remains open. F-01–F-07 on this page refer to the implementation review.
The baseline numbers its design decisions separately.

## Executive summary

A new node can accept a pack that once carried a valid directory
endorsement and still give that directory zero official weight today.
Use one verifier for both decisions. Give it the right evidence and
time for each question. Run the first complete example offline with
one direct participant endorsement and its withdrawal.

## Context and problem statement

The [common P105-005 examples](../105-swarm-genesis-founding-ceremony/root-pack-baseline.md#vectors)
contain no official claim. The active v1 service verifier consumes a
clock and a set of revoked IDs. Neither the common examples nor a v1
success proves the composite service path. Build a separate signed
lineage and compare independently produced Rust and Python results.

## Implementation decisions

### F-01. Start with the service passport {#passport}

[P024-014](../024-capability-passports-and-network-ledger-delegation.md#service-wire)
owns the two v3 schemas, role proofs, operation and caller checks,
withdrawal and passport ID conflicts. Import its verified output.
Keep the complete canonical passport bytes. A signature made again
over the same offer can change its digest. Retry with the original
bytes. A renewed passport needs a new ID and a new endorsement.

For inclusion verify the service identity and signed scope as a whole.
Pack admission authenticates no caller and promises no particular
operation to every reader. For use, require an exact operation row.
The caller is the requesting node. The service peer must match the
passport's node. Supply both identities from the responsible adapter
for a live check. An unresolved caller never satisfies a named list.
Evaluate local policy, including stricter endorsement multiplicity,
only for the applicable request. Neither local policy nor a live
feed decides whether a historical inclusion was valid.
[P104-022](../104-post-quantum-cryptographic-migration.md#query-attestation-digests)
owns signed query answers. A valid endorsement cannot replace that proof.

### F-02. Schema and signing boundaries {#families}

Publish each canonical schema under `doc/schemas/` and its identical
Node mirror under `protocol/contracts/schemas/`. Register each family
at Schema Gate ingress and export. Use the existing schema sync and
mirror checks. Do not edit generated schema pages.

| Owner | Family | Signed bytes and result |
| --- | --- | --- |
| P024-014 | `capability-passport.v3` | One offer, two independent role proofs. Hash the entire signed object for `passport-digest`. |
| P024-014 | `capability-passport-revocation.v3` | One original role withdraws that exact passport. Verify against the original passport. |
| P076-050 | `federation-service-endorsement.v2` | Sign the [outer projection](service-evidence-baseline.md#bytes) binding the passport digest. |
| P076-050 | `federation-service-endorsement-revocation.v2` | Same projection under its own domain. Recompute the target ID from the original schema and `target-body`. |
| P076-050 with P105-005 and P107-001 | Combined `federation-root.v1` | The pack signs every nested proof. Only the outer pack's `signatures` are omitted. |

Keep the [r3 field sets](service-evidence-baseline.md#bytes) closed.
Use the exact schema literal for each v2 domain, once in P104 `ctx`.
The act ID hashes only JcsV1 of `{schema, body}`. The service signature
also covers any required `subject-key` and `decision-refs`. Verify every
bare record in ASCII `key/id` order against the [expected keys](service-evidence-baseline.md#keys).
Do not count pack signatures, C1 wrappers or ballots as service proofs.

For the combined profile extend the single P105 schema in place.
Keep the common review corpus and its shape unchanged. Never select
a legacy reader after a failed revised read. Check the following.

- Admit only the [mandate rows](service-evidence-baseline.md#mandates)
  and signed withdrawal history, plus the [org rules](organization-service-decisions.md#rules)
  specified in r3. Validate roster and Electum authority pins offline.
  P107-001 validates the required powers in both phases. With no
  mandate, refuse the act. Listing an attestor alone grants no power.
- An official directory requires exactly one v3 `scope-proof` and
  one v2 `endorsement` on the directory. Require `seed-directory`,
  the same node and lineage and the complete passport digest. Forbid
  the text `passport` at this tier and either inline proof on other
  tiers. If present on this directory, `passport-ref` must equal the
  inline passport ID and every `endorsement-refs` entry must match
  the derived endorsement ID. Do not apply this directory check to
  unrelated pack-level metadata.
  No endpoint, alias or reference adds authority or weight.
- Enforce [P105 raw input checks](../105-swarm-genesis-founding-ceremony/root-pack-baseline.md#input)
  before map construction. Preserve raw pack pins and canonical object
  digests separately. Bound detached inputs independently and compute
  the [static verification plan](service-evidence-baseline.md#capacity)
  before signature work. A cache hit never reduces that budget.
  Reject unreferenced sidecars. Do not fetch a missing dependency.

### F-03. Attestor time {#time}

Implement the [appointment rule](service-evidence-baseline.md#attestor-time)
once in S006 for participant and org attestors. Resolve the exact
subject in each supplied authority snapshot. Pass parsed UTC instants
and preserve signed strings. Do not import v1's 30-second tolerance.

| Check | Input and expected result |
| --- | --- |
| Resolve | Require a unique attestor row. Missing or duplicate references fail closed. Reject null, empty and reversed windows. Do not use the appointment as a filter to select a row. |
| Issue or withdraw | Compare `issued-at` or `revoked-at` with the selected appointment in the act's verified base. Outside it return `authority/outside-window`. An act predating its base or a withdrawal predating its target fails earlier at `target/invalid-interval`. |
| Admit or replay | Supply the verified handoffs from the original base. The predecessor covers up to the handoff and the successor covers the handoff itself. A lapse gives `authority/outside-window`. A missing chain gives `continuity/history-gap`. Preserve the prior head. |
| Use | Check the effective appointment at the caller's single trusted `now` on every request. With the grant and passport still valid, later loss of authority gives `refused` with `projection/authority-lost`. Preserve verified history and admission. |

A required vote still needs its independent witness. An act's date
cannot prove timely approval. A valid withdrawal remains decisive
after its signer's appointment ends. In [SI04](service-evidence-baseline.md#attestor-time-cases)
exercise both a grant that loses authority and a withdrawal that
survives that same boundary. Do not cache either conclusion by time
of verification alone.

### F-04. One decision over supplied facts {#result}

Extend S006 `capability-binding` with a pure v2 operation. Its inputs
are the requested check, expected coordinates, bounded evidence,
verified base and lineage, effective authorities, [decision facts](#decision),
clock, withdrawal view and local policy. S041 supplies verified pack
continuity. S031 supplies the feed evidence. Keep storage, network
access, vote counting and committing a head outside this operation.

Return independent fields. These names describe local results, without
adding members to signed records. Use `not-requested` for an omitted
check and `not-evaluated` for a check blocked by an earlier failure.

| Field | Values | Question |
| --- | --- | --- |
| `scope` | `verified`, `refused`, `unverified` | Is the passport valid for its historical offer or for this operation and caller now? |
| `history` | `verified`, `refused`, `unverified` | Was the service act valid under its original authority? |
| `admission` | `accept`, `refuse`, `unverified` | May S041 admit this signed inclusion or omission after continuity checks? |
| `use` | `official`, `absent`, `withdrawn`, `suspended`, `expired`, `refused`, `unverified` | May this request rely on official status now? |

Return the verified coordinates, act ID, distinct verified signer IDs
and a stage and reason for each failed check. Untrusted identifiers
never populate verified output. Keep historical and current scope
results separate when both are requested. Only `accept` permits a head
change and only `official` permits official reliance. For admission
replay the [inclusion checks](service-evidence-baseline.md#lifecycle)
in chain order. Require verified historical scope and endorsement
for every official entry. Apply pack withdrawals before checking for
contradictions. An invalid inclusion leaves the prior head intact.
A failed current check cannot change historical admission. Conversely,
scope can remain valid when the endorsement alone has been withdrawn.
`absent` means no claim on a permitted non-official path.
A malformed claim never becomes absent.

Use the [verification order](service-evidence-baseline.md#acceptance) for each
requested check. The first failing stage wins. Within a stage order
objects by node and act ID in ASCII order. Use the canonical input
path to break ties. For detached inputs use the manifest key, never
arrival order. Sort missing coordinates after present ones.
For the same object use the following reason order, left to right.
Keep more detailed owner errors subordinate to this shared result.

| Stage | Ordered reason codes |
| --- | --- |
| `input` | `byte-limit` first, then the first `depth-limit`, `invalid-json` or `duplicate-member` in wire order |
| `shape` | `wrong-family`, `invalid-shape`, `invalid-order` |
| `dependencies` | `missing-proof`, `invalid-graph`, `over-budget` |
| `continuity` | `wrong-lineage`, `unverified-base`, `history-gap` |
| `target` | `invalid-passport`, `passport-conflict`, `scope-mismatch`, `invalid-interval`, `target-mismatch` |
| `authority` | `no-mandate`, `outside-window`, `rule-mismatch`, `decision-required`, `decision-invalid` |
| `signatures` | `wrong-key`, `invalid-signature`, `insufficient-signers` |
| `projection` | `withdrawn`, `expired`, `not-yet-valid`, `suspended`, `authority-lost`, `stale-view`, `local-denial` |

Never read past a hard limit for diagnostics. A missing mandatory
signed member fails shape. A missing required external
proof, unavailable base, gap or stale feed gives `unverified` for the
affected check. A known contradiction gives `refused` (`refuse` for
admission). Never commit results from a failed candidate. Process
independently verified withdrawals on their own path. A rejected
pack can neither supply those facts nor discard them.

For current use, apply confirmed withdrawals even on an incomplete
refresh. A verified withdrawal of that exact target gives `withdrawn`.
Expiry of a passport or grant gives `expired`. A future interval gives
`refused`. A temporary brake gives `suspended`. A lost mandate, changed
rule or lost signer support gives `refused`. Keep historical authority
checks at their own stage. Use `projection/authority-lost` only for
later loss of authority. A service brake blocks official use. A
directory suspension blocks every route. Neither permits automatic
fallback to community trust. At integration apply the
[two freshness checks](service-evidence-integration.md#freshness)
and [recheck before counting](service-evidence-integration.md#use).
The adapter supplies one coherent input per evaluation, including
when a request spans an appointment boundary.

### F-05. Withdrawal and reuse of prior checks {#cache}

Keep two separate kinds of state in the owning adapters.

- **Evidence.** Partition withdrawals by verified lineage and family.
  For v2 use the target endorsement ID. For v3 use the original
  issuer, passport ID and complete passport digest. Retain the
  signed proof and authority needed for replay, including the verified
  admission of older detached facts. An ID set is only a projection.
  Preserve earlier proofs on partial refresh.
  Apply the [retention floor](service-evidence-baseline.md#capacity).
  P025-013 owns durable feed checkpoints and recovery.
- **Derived results.** Prefer reusing primitive signature checks with
  the [exact comparison tuple](service-evidence-baseline.md#capacity).
  If caching verified history, bind the complete canonical signed
  object, verified base, passport and all evidence and policy inputs
  used in verification. Never cache approval by act ID
  alone. Recompute current use for every request with the current
  roster, rule, clock, caller, peer, brakes, withdrawals and freshness.
  An unavailable dependency cannot restore a previous positive result.

Verify an endorsement withdrawal at its own base and time. Require
the same subject, matching target coordinates, earlier or equal target
base and the correct withdrawal rule. A valid negative fact can arrive
before the grant, without the target's vote, live passport or directory.
It proves no positive claim. Verify all of its **own** required votes.
In contrast, passport withdrawal needs the original signed passport.
Keep unresolved scope unavailable until that evidence arrives.
Never let local issuance multiplicity prevent a valid withdrawal.

Deduplicate only verified evidence. A failed delivery, an invalid
duplicate or expiry of a signing mandate cannot clear a verified
withdrawal. Withdrawing a passport blocks every endorsement of that
passport. Withdrawing one endorsement leaves other grants independent.

Check passport conflicts by lineage, issuer and passport ID. A new
verified digest at an already bound ID fails `target/passport-conflict`.
Preserve the accepted binding. If two verified digests first appear
in one input set, refuse both and install neither, in either order.
Replay signed packs in chain order with their own prior bindings.
Keep local observations out of that history. Enforce them again
for live use. A conflict cannot suppress an independently verified
withdrawal. Never index a claim on the strength of an ID alone.

### F-06. Verified decision input {#decision}

[P107-014](../107-guardian-powers.md#service-powers) owns Guardian
rules, decisions, community gates and brakes. [P076-052](organization-service-decisions.md#proofs)
owns the org rule and supplies the P103-019 result. Derive required
roles from the verified base. Compare each result through the same
internal interface in ASCII role order. Never accept an externally
asserted boolean, serialized verdict or unsigned replacement for
the detached evidence.
Keep independently verifiable bundles available offline.

| Input from the owner | Comparison by the service verifier |
| --- | --- |
| Authority | Match federation, Genesis, base pack digest, subject, capability and action to the requested check. |
| Effective rule | Independently compare the mandate row, power key, resolved rule and role-specific target base. Include the org roster and verification pins where applicable. Preserve the method, participation quorum, adoption threshold, deadline and gates. |
| Target | Require the act ID and exact P103 `decision/target`. Rebuild the Guardian intervention or the org base and subject digests by role. Match `decision/spec-digest` against that role in the signed `decision-refs`. |
| Approval | Require final adopted `full`, verified closure and completion of every required gate by `issued-at` or `revoked-at`. Check the authorized phase at closure, approval and admission. |
| Current restrictions | Require a complete view for the decision time. Match service brakes by Genesis, node and capability across subjects and aliases. Keep directory and attestor suspension distinct. |

Reject scalar `decision-ref`, empty maps or unknown roles at
`shape/invalid-shape`. An unexpected recognized role fails
`authority/rule-mismatch`. A missing required role fails
`authority/decision-required`. Omit the map for zero approvals.
Every grant still needs the current brake view for use.
A present expected reference without its bundle yields `unverified` at
`dependencies/missing-proof`. A supplied, well-formed bundle for
another target fails `authority/decision-invalid`. An interim
decision can only start a brake.
Check [approval continuity](organization-service-decisions.md#proofs)
along the entire verified chain. An intervening change of a required
rule or pin fails carry at `authority/rule-mismatch` and ends current
use of a previously admitted grant at `projection/authority-lost`.
Bind cached comparisons to the verified path and decision evidence,
including known contests. No positive survives a gap or a later
conflicting result that defeats its approval. For a known earlier
winner defeating an admitted grant, deny use at
`projection/authority-lost`. For a verified unresolved contest
report `unverified` at `authority/decision-invalid`. A verified
withdrawal still stands.

Use fixed owner inputs in isolated tests only. P076-051 replaces them
with verified P107-014 and P076-052 results. No test constructor or
configuration switch may manufacture a checked decision in production.

## Trade-offs

Retaining proof bytes costs more than retaining IDs. It lets another
reader replay the original authority without asking a directory to
vouch for itself. Rechecking use costs more than caching a label.
It keeps changes of policy and time effective across all aliases.
Offline review cannot establish the freshness of missing feeds.

## Failure modes and acceptance {#acceptance}

### F-07. Common evidence for Rust and Python {#corpus}

Build a separate synthetic lineage using the P105-005 layouts.
Pin exact signed files, raw digests, canonical projections, binary CIDs,
contexts, act IDs, complete passport digests, signer sets, decision
inputs, evaluation instants and expected [results](#result). Include
the initial head, prior conflict and withdrawal facts, and expected
head and official source count after each step. No private keys in
published outputs. Keep the three original examples byte-identical.

Start with Genesis G appointing participant M and granting a direct
`seed-directory` mandate. Pin G before issuing the passport. Use
distinct operator and node keys and a non-own service for M. Issue
a passport covering `cap-query` and `revocations` with `public` as
the sole caller for each. Endorse it under G. Introduce the complete
proof on a two-route directory in successor B.
In C withdraw the act under B and remove the inline claim. Use the
[SE08 times](service-evidence-baseline.md#acceptance) as seconds
from Genesis at `2026-01-01T00:00:00Z`. Supply fresh external facts
unless a case varies them. Add separate org and Guardian cases.
Keep the same signed records for byte comparisons.
Independently generated signatures need only cross-verify.

For SI01 and SI08 replay each row independently from G. Request
historical scope and history for the same grant, admission of the
supplied chain and current use of that grant for `cap-query`. Supply
the expected service node and a permitted caller as fixed inputs.
Use subject-default multiplicity. The last column counts distinct
eligible official sources before any dial. A live answer must still
pass SE06. C removes the claim and carries its withdrawal. Looking
up the old grant therefore yields `withdrawn`, while inspecting C
alone for an inline claim finds none.

| Supplied chain and facts | Now | Historical scope / history | Admission | Use | Head | Official sources |
| --- | --- | --- | --- | --- | --- | --- |
| G, B | 15 | verified / verified | accept | official | B | 1 |
| G, B and a verified detached withdrawal at 18 | 19 | verified / verified | accept | withdrawn | B | 0 |
| G, B, C | 21 | verified / verified | accept | withdrawn | C | 0 |
| G, B, C | 30 | verified / verified | accept | withdrawn | C | 0 |
| G, B | 30 | verified / verified | accept | expired | B | 0 |

Keep the withdrawal proof available through 30 for this comparison.
Test lawful compaction separately under the nondecreasing time floor.
At 15 with stale feeds return `unverified` for use and retain B. At 19
with a verified withdrawal and an incomplete refresh still return
`withdrawn`. Never reuse the fresh 15 result for either check.

| Case | Required offline result for P076-050 |
| --- | --- |
| SI01 · SE01 | Verify both v3 roles and M in B. At 15 accept B with one official source. Change only a signed route in a successor and keep the grant. Reject a swapped descriptor, role, lineage, inconsistent directory reference or renewed passport under the same claim. Exercise the caller cases below. |
| SI02 · SE02 | With a distinct 2-of-3 org verify two bare service proofs. Its wrapped C1 consents count zero for C2/C3 and service signing. Reject duplicates, mixed subjects and unauthorized extra keys. |
| SI03 · SE03 | With the same circle in both roles accept timely founding 2-of-3 for succession. Require ordinary 3-of-3 for endorsement. Neither a vote nor pack approval supplies the third proof. |
| SI04 · SE01/05/07/08 | Run the [appointment boundaries](service-evidence-baseline.md#attestor-time-cases) for M and an org. Compare [results and reasons](#time) in both readers. At 20 compare use under B with admission of each successor. At 21 a backdated replacement cannot repair the lapse. Repeat with warm caches and a cold chain replay. |
| SI05 · SE05 | Verify a direct withdrawal before its grant under the current base. Deliver it twice and replay after rotation with retained admission. Suppress that ID only. Reject a different revoker, a target body inconsistent with its ID and a one-key withdrawal under a threshold rule. Exercise both withdrawal families below. |
| SI06 · SE02/07 | Cache a valid 2-of-3 proof. Resubmit the same body and ID with just one valid signer. Require `signatures/insufficient-signers` with cold and warm caches. Change the roster, witness pin, approval winner, active brakes, feed age and passport digest separately. Restore the original rule after an intervening change as in SJ08. No stale positive survives. |
| SI07 · SE03–SE05 | With fixed decision inputs accept the matching final result plus service proofs. Refuse missing authority, substituted target, weaker default, wrong base, interim approval, late gate and a founding override expiring before final approval. Lifting one of two active brakes leaves the other in force. Exercise the four OA01 role sets on both actions, including a direct org ballot, swapped digests and missing approval vs missing proof. |
| SI08 · SE08 | Evaluate G/B/C from the same supplied history at 21 and 30. Reach C with zero official sources. At 30 B alone after G remains admissible but expired. At 19 a detached withdrawal at 18 suppresses use without changing B. First inclusion at 30 fails. A contradictory successor preserves the prior head. |
| SI09 · SE09 | Refuse duplicate decoded members, nulls, unknown members, renamed v1 bytes, limited-grant v2 passports, legacy framing, swapped domains, missing components and stripped inner signatures. Reject the old scalar vote reference even next to a valid map. Never retry a historical reader. |
| SI10 · SE10 | Exchange both directions. Compare signed preimages, contexts, IDs, canonical output from identical detached inputs, ordered reasons and proposed state changes. Sign a well-formed record under the wrong domain and supply a wrong mandate. Fail at authority first. Repeat with shuffled arrival and warm caches. Require typed signing and refuse generic signing for all five domains, including under wildcard permission. |

**SI01, caller and operation.** At 15 change the caller alone.
Both nodes qualify for `cap-query`. Neither qualifies for `cap-node`
under B. In a separate run endorse the [P024 mixed scope](../024-capability-passports-and-network-ledger-delegation.md#service-wire)
under a new passport ID. Only the named node qualifies for `cap-node`.
The other gets `target/scope-mismatch`. Recheck with a warm cache.
Keep admission identical for both callers. Also run a detached
`agora.relay` grant with only `topic-records` allowed. Reject `ingest`
and any attempt to use that grant for a bootstrap directory.

**SI05, distinct targets.** Use two valid grants for one passport.
Withdraw one grant. Its sibling remains usable. Withdraw the passport
by its node. Both grants now lose that scope. A second issuer's
passport with the same ID remains usable. On a fresh reader deliver
the node withdrawal first. Require `unverified` until the original
passport arrives. Verify the withdrawal before allowing use and
obtain the same result. Under the original issuer test two different
verified digests at one ID in both arrival orders, with and without a
prior binding. Neither an invalid duplicate nor a rejected successor
may erase the verified withdrawal.

**SI07, missing or conflicting evidence.** Start with a valid gated
act. Remove only the external decision bundle. Expect `unverified`.
Then omit the signed reference too and sign again. Expect
`authority/decision-required`. In a third run supply a complete
decision for a different target under the same base and rule. Use
that decision's actual reference and re-sign the unchanged act body
with it. The dependency resolves but does not approve this act.
Expect `authority/decision-invalid`. Repeat for each role in a dual
act with the other approval intact. For an omitted reference remove
its sidecar too, keeping the dependency graph exact. When removing
the last reference omit the map. Reject a duplicated digest in two
slots at `shape/invalid-shape`.

Re-sign unaffected outer layers for semantic mutations. Test malformed
wire bytes at raw ingress. For threshold tests supply a nonempty
well-formed array so shape validation cannot mask the signer result.
Only a refusal at the intended stage passes. Keep historical positive
examples on their own path. Compare schema and mirror verdicts on
identical inputs. Exercise the raw pack reader at 1,048,575, 1,048,576
and 1,048,577 bytes and at depths 64 and 65. Distinguish passing the
raw limit from passing shape. Check each test manifest limit at and
one over its bound, including a required proof with a bad last
component. Publish reproducible commands, revisions, checksums and
actual results with the owner report.

## Open questions

Which measured limits fit the largest supported offline lineage?
P076-051 owns the measured detached limits. P105-014 and P104-019 own
pack capacity and withdrawal reserve. Use explicit finite test budgets
for the isolated checks. No production capacity follows from them.

## Next actions and implementation recommendations {#handoff}

1. Land the [P024-014 wire contract](../024-capability-passports-and-network-ledger-delegation.md#service-wire)
   and tests for both roles. Share the P105-005 input and custody rules.
   Start SI01 with the direct route. Keep live transport outside the test.
2. Reuse P104-016 descriptors, `CompositeProof` and the P104-020
   component verifier from the federation crypto work. Share projection
   helpers only where the omitted fields agree. A single-`proof` helper
   cannot prepare the two-proof passport. Keep family decisions out of
   the generic signer. Reserve all five service domains for typed entry
   points and refuse generic signing even under wildcard authorization.
3. Reuse P076-018 collection, P076-022 operator approval including the
   non-own check, and P076-023 refresh. Keep the common verifier pure.
   Feed the same corpus to Schema Gate, both readers and producer tests.
4. Close P076-050 only with the four schemas and mirrors across both
   owners, combined root additions, strict readers and producers,
   SI01–SI10 evidence including SI04 and no regression of the
   common examples. Repeat SI04 on restart and restore in P076-051.
   [P076-051 SJ01–SJ10](service-evidence-integration.md#acceptance)
   owns actual integration with P025-013, P076-052 and P107-014,
   SE06 routing, live loader restart and restore, and the complete
   SE01–SE10 evidence for [P105-016](../105-swarm-genesis-founding-ceremony/root-pack-integration.md#acceptance).
   Keep the SI clocks alongside the joint chain. P104-013 and P104-022 own live
   identity and signed-query qualification respectively.
   Export the SI inputs and expected results separately from the
   isolated substitutes. The [integration report](service-evidence-integration.md#handoff)
   must identify the verified owner evidence replacing each substitute.
