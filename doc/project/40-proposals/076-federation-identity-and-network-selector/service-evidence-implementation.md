# P076-050 – Implementing official service evidence

Status: **Implementation contract candidate 2, 2026-12-17.**

Based on: [P076-049 frozen revision 3](service-evidence-baseline.md#revision-3)
and [predictable operator configuration](../../10-challenges/091-predictable-operator-configuration.md).

The [owner tracker](../076-federation-identity-and-network-selector.md#service-implementation)
remains open. Candidate 2 supersedes candidate 1 at `4a1a989b`.
F-01–F-07 below follow the r3 implementation review. Use the named
anchors for earlier references. The frozen design, vote profiles and
P105-005 examples remain unchanged.

## Executive summary

A new node can accept a pack that once carried a valid directory
endorsement and still give that directory zero official weight today.
Use one verifier for both decisions. Give it the right evidence and
time for each question. Run the first complete example offline with
one direct participant endorsement and its withdrawal. Derive
approval requirements before choosing a signing path. The isolated
tests use fixed decision facts. Signed Electum verification follows
in P076-052 and P107-014 before the joint P076-051 run.

## Context and problem statement

The [common P105-005 examples](../105-swarm-genesis-founding-ceremony/root-pack-baseline.md#vectors)
contain no official claim. The active v1 service verifier consumes a
clock and a set of revoked IDs. Neither the common examples nor a v1
success proves the composite service path. Build a separate signed
lineage and compare independently produced Rust and Python results.

## Implementation decisions

### F-01. From service scope to approval requirements {#passport}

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

#### Derive requirements once {#requirements}

P076-050 supplies a pure S006 resolver shared by producers and
verifiers in each language. Supply the verified base, effective
authority, phase, family and body. Recompute the act ID and resolve one
mandate for the named subject, capability and action. Return the
required service signer policy and zero to two approval requirements
in ASCII role order. Reuse this operation in G4, the CLI, S041 and
the signing path. For a pack without an act, validate all configured
rules and [pins](#continuity) without inventing a target or a ballot.

| Requirement | Derive from the trusted inputs |
| --- | --- |
| Common | Federation, Genesis, base digest, mandate row, subject, capability, action, act ID and signed act time. |
| `guardian` | Only when the mandate selects `guardian` for this action. Use [P107 selection](../107-guardian-powers.md#service-powers) including phase, exact override and null masking. Bind the selected power, electorate, compiled rule and community gate. |
| `organization` | Only for an exact [org rule](organization-service-decisions.md#rules), even under `direct`. Bind org, roster pin, ordinary custody threshold for the snapshot, instance, witnesses, clock, grace and compiled rule. Never inherit a Guardian default. |

Use the [P103-016 compiler](../103-electum-decision-and-voting-substrate.md#threshold-shorthand)
for method, participation and adoption. Keep the deadline and all
gates. Both target references equal the act ID. Derive the org
base and subject from the [two P076-052 arrays](organization-service-decisions.md#proofs).
For Guardians derive the target base from `[mandate-row, resolved-spec]`
after P107 defaults. To complete the Guardian target, P107 supplies
the intervention payload. Freeze its `intervention/id` before opening
the vote. On import take it from the supplied intervention. Check
the pack pin, power, target and action against the requirement.
For the target subject, hash the P107 §7.1 payload omitting only
`decision/bundle`. The act ID alone cannot reconstruct that payload.

#### Compare checked decisions {#decision}

P076-052 uses those requirements to admit the org roster and verify
the actual snapshot, target and vote through P103-019. P107-014
verifies the Guardian intervention, gates and brakes. Each supplies
checked facts with their supporting evidence. S006 compares them
with the independently derived requirements. It never counts ballots.

| Owner output | Required comparison |
| --- | --- |
| Authority and target | Match coordinates, effective rule and pins, exact `decision/target` (reference, base and subject) and the winning `decision/spec-digest` to the signed slot for this role. |
| Approval | Require final adopted `full`, witnessed closure, finality and all gates by the act time. Check the authorized phase at closure, approval and admission. |
| Restrictions | Check the complete applicable view. Match service brakes by Genesis, node and capability across subjects and aliases. Keep directory and attestor suspension distinct. |

Keep validation of the signed role map separate from verification
of the detached results. Apply the [stage order](#result) to each
check.

- Scalar `decision-ref`, an empty map, unknown roles or a duplicate
  digest fail at `shape/invalid-shape`. Omit the map for zero roles.
- A present reference without required evidence gives `unverified`
  at `dependencies/missing-proof`. An extra recognized role with
  evidence fails at `authority/rule-mismatch`. An omitted required
  role fails at `authority/decision-required`.
- A resolved decision for another target or role fails at
  `authority/decision-invalid`. An interim decision can only start a
  brake. Every grant still needs the current brake view for use.

Only isolated tests may supply fixed owner facts. Keep the resolver,
target comparisons, service signatures and status projection real.
A missing required production verifier leaves the dependent check
unverified, including roster admission without a ballot. No external
boolean, serialized verdict or switch can create checked facts.
P076-051 replaces the test inputs with P076-052 and P107-014 evidence.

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

#### Resolve detached evidence {#evidence-index}

Use the [P076-051 manifest](service-evidence-integration.md#manifest).
In a single verified lineage, distinguish three keys.

| Key | Value and purpose |
| --- | --- |
| Family and digest of exact bytes | One bounded object with length and dependency edges. Recompute the byte digest. A new receipt can change this key. |
| Role and specification digest | All candidate bundle keys for one signed slot. Recompute the specification digest under P103. Never substitute a bundle digest. Check each bundle's actual role against the slot. |
| Role, target reference and target base | The contest in this authority scope. Include the exact Guardian power for P107. Validate the decided subject separately for each candidate. |

1. Before crypto, derive a bounded graph from the requested checks,
   signed references, chain and independent status or retained
   evidence. Treat decoded keys as provisional. Locate the bundle by
   recomputed specification digest before matching its role. Swapping
   two signed references with both bundles present resolves both
   dependencies and fails at `authority/decision-invalid`. Include
   competing specifications and contests through owner evidence
   even when absent from `decision-refs`.
   A manifest entry alone creates no dependency.
2. Reject duplicates, cycles and unrelated objects. A repeated
   delivery may point to the same entry. Charge every distinct
   receipt variant and competitor before merging, including invalid
   proofs. Share a component check only on the exact
   [comparison tuple](service-evidence-baseline.md#capacity).
3. Verify the edges and authority independently. Only merge valid
   receipts for the same decision and consistent closure, preserving
   provenance and original bytes. Conflicting signed closures of one
   decision require P103 contest resolution. An invalid attachment
   supplies no vote or evidence of a contest. Check each contender
   against the trusted role, target and rule before ranking. Filtering
   by the cited digest would hide a rejection.
4. For competing valid specifications use the owner's
   [P103 result](../103-electum-decision-and-voting-substrate.md#bundles).
   Earliest witnessed closure wins, then lower specification digest.
   Include rejections before checking adoption. Require the exact
   winner in the signed slot. At first verification a losing or
   rejected decision fails at `authority/decision-invalid`. Never
   rewrite the signed slot. Keep the other role independent.
   [Recheck later evidence](#withdrawal-precedence) for current use.

### F-03. Separate results and withdrawal precedence {#result}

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
requested check. The first failing stage wins within that check.
Within a stage order objects by node and act ID in ASCII order.
Use the canonical input path to break ties. For detached inputs use
the manifest key, never arrival order. Sort missing coordinates last.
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

For current use, apply [verified withdrawals](#withdrawal-precedence)
even on an incomplete refresh.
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

#### Withdrawal and a later dispute {#withdrawal-precedence}

Check a withdrawal on its own evidence path. For a known exact
target evaluate the retained negative fact independently of any
attempt to establish positive authority. Apply the first failure
rule within each check. A failed or disputed proof cannot supply
a new withdrawal or clear one already verified.

| Evidence for the requested act | Result for current use |
| --- | --- |
| Admitted grant, unresolved verified contest, no verified withdrawal | `unverified`, `authority/decision-invalid` |
| A different winner defeats an admitted grant, no unresolved contest or verified withdrawal | `refused`, `projection/authority-lost` |
| Verified contest over a required approval on first examination of an otherwise valid withdrawal | `unverified`, `authority/decision-invalid`. Withhold reliance while unresolved. Install no withdrawal. |
| Verified withdrawal, then a dispute or different winner for the grant or withdrawal | `withdrawn`, `projection/withdrawn`, including on incomplete refresh. Report the dispute on its own path. |

Evaluate all evidence in one input set against the same prior state.
A withdrawal counts as previously verified only with retained proof
of a completed check under its historical base. Visiting its bundle
first in the same set cannot establish that fact. Preserve the
original evidence for replay. An ID, cache flag or rejected pack
cannot establish withdrawal. Lost evidence gives no positive authority.

For the contested first withdrawal, check the exact target, mandate,
other approvals and service signatures independently before letting
the contest block use. An unsupported objection or an invalid service
signature cannot suspend a grant. Keep the first failure for the
withdrawal itself. Never let a bad copy erase a retained contest
or a valid proof. Keep feed completeness separate. A failed page
still cannot advance coverage. The adapters enforce this
[input boundary across pages](service-evidence-integration.md#evaluation)
and retain [admission evidence](service-evidence-integration.md#admission-proof)
for replay. S006 takes one consistent set and no page cursor.

### F-04. Evidence, cache and handoffs {#cache}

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
  used in verification. Never cache approval by act ID alone.
  Recompute use for every request with the current roster, rule,
  clock, caller, peer, brakes, withdrawals and freshness.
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

#### Roster memory and grant continuity {#continuity}

Keep the durable state with S041. For every configured org pass S006
the [last accepted pin](organization-service-decisions.md#electorate)
by Genesis and org ID, including across absence. Distinguish proven
first appearance from missing history. Check the complete offline
roster, size, revision, digest and verifier pins even at Genesis
without a service act. Use the same comparison in P076-052.

The roster digest includes the revision. Verify the proposed pin
over the supplied members at the proposed revision first. To test
for the same list, hash those members again with the **previous**
revision and the same org ID under the P076-052 encoding. Compare
that result with the previous digest. Comparing only the two signed
digests would mistake renumbering for a membership change.

Advance the comparison pin after each accepted step of a replay,
starting from the verified predecessor state. Keep intermediate
updates local to the candidate chain. S041 commits the resulting
pins with the head only on acceptance. Never use a later pin as
the predecessor of a historical step.

| Verified history and proposed roster | Admission |
| --- | --- |
| Proven first appearance or list identical to the last accepted one with the same pin | Accept if the remaining checks pass. |
| Changed list under a strictly higher revision | Propose the new pin. Recheck grants independently. |
| Rollback, different list at the same revision or renumbered unchanged list | Refuse at `authority/rule-mismatch`. |
| Missing roster / missing intervening handoff | `unverified` at `dependencies/missing-proof` / `continuity/history-gap`, respectively. |

For a new standalone act require the current verified head. For a
new inline act require the actual predecessor. A known different
base fails at `continuity/unverified-base` as a refusal. A missing
base leaves the check unverified. A change before first admission
requires a new body and every required vote again, even for an
[unrelated edit](service-evidence-integration.md#base-change).

For an admitted grant keep the original target and votes anchored
to their original base. At **each** verified handoff, even without
an inline claim, compare only the applicable endorsement authority.
Check subject membership, appointment coverage, signer support and
required roles. Compare effective rules after defaults and P103
compilation, including participation, adoption, deadlines and gates.
For the org ballot also compare its fixed roster and verification
pins. A Guardian seat change alone leaves the original approval
intact when requirements and service signer support remain unchanged.
Do not recalculate a past vote with new voters or compare successor
pack digests or whole mandate rows for carry. A route edit or a change
solely to the revoke rule preserves endorsement authority.

An intervening change of a required rule or pin fails carry at
`authority/rule-mismatch` and ends use at `projection/authority-lost`.
A later return to the original values cannot repair that break.
Recheck temporary brakes on lift. Preserve previously verified
withdrawals. Bind cached comparisons to the whole verified path and
decision evidence including contests.

### F-05. Appointment and ballot clocks {#time}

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

For a required org ballot compare the [checked times](organization-service-decisions.md#verification)
in UTC, with the full appointment covering the snapshot through the
act. Apply the same rule to endorsement and withdrawal.

```text
base.issued-at <= snapshot.created-at <= opens-at < closes-at
closes-at <= witnessed closure <= witnessed finality <= act time
```

An appointment miss gives `authority/outside-window`. A verified
violation of the sequence, full duration, grace or finality cutoff
gives `authority/decision-invalid`. A supplied result with a different
clock or witness policy cannot approve the act. Missing required
evidence remains `unverified`. Refuse an uncertain cutoff. P103-019
checks the snapshot and witnesses. S006 compares the returned facts
to the pinned policy and the act. Keep P107 phase and gate checks
independent.

### F-06. Collect signatures for one projection {#signing}

Reuse P076-018 collection, P076-022 operator approval and P076-023
refresh. These are local preparation steps, with no new wire fields.

1. Check the operator's non-own service constraint on its issuance
   path. Verify the passport for endorsement or the exact target body
   for withdrawal. Freeze the base, time and body. Derive the act ID,
   prepare the [role targets](#requirements) and show the required
   votes and service signer policy.
2. Obtain the final decisions independently in either order. Neither
   target includes a decision reference. Freeze the complete outer
   projection with exactly the required references and subject key
   where applicable. With zero votes go straight to this step.
3. Recheck the base, authority and deadlines before signing and
   first admission. A changed base or late gate requires a fresh body
   and fresh required votes. Discard partial signatures for a changed
   projection. Refreshing compatible receipt evidence alone preserves
   the preimage. Reverify the decision before relying on it.
4. Collect typed P037 signatures by family, domain, exact preimage
   and expected signer policy. Never pool contributions by act ID.
   Recheck every signature and signer threshold on assembly. Use the
   same verifier on import. Publish only after successful checks.

## Trade-offs

Retaining proof bytes costs more than retaining IDs. It lets another
reader replay the original authority without asking a directory to
vouch for itself. Rechecking use costs more than caching a label.
It keeps changes of policy and time effective across all aliases.
Offline review cannot establish the freshness of missing feeds.
A separate evidence index lets the same signed act survive additional
receipts. All variants still cost bytes and verification work. The
isolated corpus can test that accounting and comparison behavior.
Only the owner runs can establish that a real vote met its gates.

## Failure modes and acceptance {#acceptance}

### F-07. Common evidence for Rust and Python {#corpus}

Build a separate synthetic lineage using the P105-005 layouts.
Pin exact signed files, raw digests, canonical projections, binary CIDs,
contexts, act IDs, complete passport digests, signer sets, decision
inputs, evaluation instants and expected [results](#result). Include
the initial head, prior conflict and withdrawal facts, and expected
head and official source count after each step. No private keys in
published outputs. Keep the three original examples byte-identical.

#### Case manifest {#case-manifest}

Publish one versioned test manifest for SI01–SI10. Use the existing
[P076-051 dependency graph](service-evidence-integration.md#manifest)
for the objects. Keep the following test data outside signed records.
Never deserialize expected answers as inputs to either reader.

| Section | Required contents |
| --- | --- |
| Identity | Case, variant, parent control, mutation, owner, profile, revisions and checksums for both schemas and readers. |
| Inputs | Exact files and byte digests, graph edges, role slots, contestants, ordered events, requested checks, evaluation instants, caller, peer, policy and the initial state of each owner. Distinguish an empty history from a missing one. |
| Owner substitutes | For each isolated input give its role where applicable, evidence digest, checked fields, scope, replacement owner and OA/SJ case. Omit the entry where no substitute was used. |
| Limits | Pin the test profile outside the evidence. Give finite caps and derived costs for total bytes including index, bytes per object, unique objects, longest path in edges, history in packs, roster size and static component checks. Keep pack and P107 caps independent. |
| Expected per step | Preimages and IDs above, ordered requirements, compared slots and winner, each requested result with stage and reason, signer set, proposed head and pin changes, retained withdrawals, source count and weight. Refusal yields no head or pin update. Preserve independent withdrawal facts. |
| Observed per reader | Command, build and input pins, actual results and differences, including blocked cases. Compare equivalent projections, not localized messages. |

One record per step may reference the previous step's state. Start
each independent branch from the declared snapshot. For each limit
publish an equality control and a one-over mutation, holding other
limits loose within their own caps. A smaller isolated test cap may
make a boundary reachable. Keep fixed decision bytes and results
out of production and report their cost separately from real votes.

#### Direct control {#direct-control}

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

#### SI01–SI10 {#si-cases}

| Case | Required offline result for P076-050 |
| --- | --- |
| SI01 · SE01 | Verify both v3 roles and M in B. At 15 accept B with one official source. Change only a signed route in a successor and keep the grant. Reject a swapped descriptor, role, lineage, inconsistent directory reference or renewed passport under the same claim. Omit `decision-refs`. Assert an empty role list and run the caller cases below. |
| SI02 · SE02 | With a distinct 2-of-3 org verify two bare service proofs. Its wrapped C1 consents count zero for C2/C3 and service signing. Reject duplicates, mixed subjects and unauthorized extra keys. Exercise [roster memory](#controls) even without a ballot. |
| SI03 · SE03 | With the same circle in both roles accept timely founding 2-of-3 for succession. Require ordinary 3-of-3 for endorsement. Neither a vote nor pack approval supplies the third proof. For the same org vary the two voting requirements independently. The service threshold stays three. |
| SI04 · SE01/05/07/08 | Run the [appointment boundaries](service-evidence-baseline.md#attestor-time-cases) for M and an org. Compare [results and reasons](#time) in both readers. At 20 compare use under B with admission of each successor. At 21 a backdated replacement cannot repair the lapse. Repeat with warm caches and a cold chain replay. Pair with the [SI07 day clock](#controls). |
| SI05 · SE05 | Verify a direct withdrawal before its grant under the current base. Deliver it twice and replay after rotation with retained admission. Suppress that ID only. Reject a different revoker, a target body inconsistent with its ID and a one-key withdrawal under a threshold rule. Exercise both withdrawal families below and the [later dispute cases](#withdrawal-precedence). |
| SI06 · SE02/07 | Cache a valid 2-of-3 proof. Resubmit the same body and ID with just one valid signer. Require `signatures/insufficient-signers` with cold and warm caches. Change the roster, witness pin, approval winner, active brakes, feed age and passport digest separately. Restore the original rule after an intervening change as in SJ08. No stale positive survives. Check [signature collection](#controls) across different approval references. |
| SI07 · SE03–SE05 | With fixed decision inputs accept the matching final result plus service proofs. Refuse missing authority, substituted target, weaker default, wrong base, interim approval, late gate and a founding override expiring before final approval. Lifting one of two active brakes leaves the other in force. Exercise the four OA01 role sets on both actions, including a direct org ballot, swapped digests and missing approval vs missing proof. Run the [day clock and receipt variants](#controls). |
| SI08 · SE08 | Evaluate G/B/C from the same supplied history at 21 and 30. Reach C with zero official sources. At 30 B alone after G remains admissible but expired. At 19 a detached withdrawal at 18 suppresses use without changing B. First inclusion at 30 fails. A contradictory successor preserves the prior head. Replay [pin and withdrawal changes](#controls) with the same prior facts. |
| SI09 · SE09 | Refuse duplicate decoded members, nulls, unknown members, renamed v1 bytes, limited-grant v2 passports, legacy framing, swapped domains, missing components and stripped inner signatures. Reject the old scalar vote reference even next to a valid map. Reject cross-projection signature reuse in [SI06](#controls). Never retry a historical reader. |
| SI10 · SE10 | Exchange both directions. Compare signed preimages, contexts, IDs, canonical output from identical detached inputs, ordered reasons and proposed state changes. Sign a well-formed record under the wrong domain and supply a wrong mandate. Fail at authority first. Repeat with shuffled arrival and warm caches. Compare graph accounting, role winners and every [manifest step](#case-manifest). Require typed signing and refuse generic signing for all five domains, including under wildcard permission. |

**SI01, caller and operation.** At 15 change the caller alone.
Both nodes qualify for `cap-query`. Neither qualifies for `cap-node`
under B. In a separate run endorse the [P024 mixed scope](../024-capability-passports-and-network-ledger-delegation.md#service-wire)
under a new passport ID. Only the named node qualifies for `cap-node`.
The other gets `target/scope-mismatch`. Recheck with a warm cache.
Keep admission identical for both callers. On the operator issuance
path attempt an own-service endorsement. Refuse before signing.
Run a detached `agora.relay` grant limited to `topic-records`. Reject `ingest`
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

**SI05/SI07, org withdrawal.** Reuse the two-of-three org in separate
lineages. For `any-authorized` accept one authorized withdrawal
signature with all required votes. Under `threshold` the same signer
alone gives `signatures/insufficient-signers`. In both runs require
two signatures to endorse. With an org ballot, the decision-bound
snapshot still needs two custody signatures. Check the requirement
in SI and verify the actual snapshot in [OA04](organization-service-decisions.md#acceptance).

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

#### Cross-reader controls {#controls}

Run these variants in addition to the table. Preserve the fixed
owner inputs in SI. P076-051 repeats with real signed owner evidence.

**SI02/SI06, roster memory.** Admit an org roster at revision 4 at
Genesis with no ballot. Omit the org in a valid successor. Restore
the same pin. From the same absence separately try revision 3,
different members at 4 and the identical list renumbered to 5.
Recompute the digest for each supplied revision. All three must
fail at `authority/rule-mismatch` despite a valid file and digest.
Reject a candidate with a valid new roster at 6 and an unrelated
invalid signature. Now accept a changed roster at 5. Replay from
Genesis through 5. The failed candidate never advanced the floor.
Remove the roster file, then separately lose a handoff. Compare
the two [missing evidence results](#continuity). Keep the head on
failure.

**SI04/SI06/SI08, carry.** After admission change only an alias,
then only the revoke rule. Replace one Guardian outside the org
roster while preserving the original service signer support and
effective voting requirements. Preserve the grant at each step.
For each change of endorsement quorum, org roster or witness pin,
run two branches with valid pack approvals and no other lapse.

1. Carry the grant inline through the change. Refuse the candidate
   at `authority/rule-mismatch`. Keep the prior head.
2. Omit the grant at the change and admit the successor. Restore
   the original rule or member list with valid pins. Still require
   `projection/authority-lost` for detached use. Keep the original
   historical result.

Repeat the [SJ03 base change](service-evidence-integration.md#base-change)
with fixed facts before first admission. Neither an earlier
verification nor a pending successor counts as admission.

**SI05/SI07/SI08, negative evidence.** Exercise every row of the
[withdrawal table](#withdrawal-precedence) for each required role.
Start with an admitted grant. Compare a contested first withdrawal
with a withdrawal already verified before the dispute.

- Supply the withdrawal and authenticated contest in one check.
  Permute the input order. Neither order may install a withdrawal.
  Resolve the contest against withdrawal and restore eligible use.
  In a separate run with fresh complete views, offer a detached
  withdrawal outside the feed. Keep the contest and corrupt only
  the service signature. The grant remains official.
- First verify the withdrawal without a contest. In a later check
  supply the dispute, then the same adverse resolution. Add a stale
  view and a rejected successor. Still require `withdrawn` for this
  target, zero weight and no head change. A sibling grant has no
  such withdrawal.

**SI06/SI09, signature collection.** In two separate valid histories
use the same act ID with different winning spec digests in one slot.
Verify each complete signed act in its own history. In the second,
substitute the first service signatures without changing the new
reference or its valid evidence. Re-sign the containing pack.
Require `signatures/invalid-signature` cold and warm. Refuse to
combine partial signatures across the two preimages. Adding only a
valid receipt for the same decision preserves the original signatures.

**SI07, day clock.** Reuse the [SJ03/SJ04 schedule](service-evidence-integration.md#votes)
with fixed facts, independently of the direct G/B/C clock. For the
org set the appointment start and snapshot to day 0 plus 12 hours.
Open on day 1, close on day 8 and witness closure at close. Require
finality by day 15 and issue on day 16. For withdrawal under B,
take a fresh snapshot after B on day 17. Open on day 18, close the
org ballot on day 21 and the Guardian ballot on day 25. Complete
gates by day 26 and revoke on day 27.
Use UTC days of 86,400 seconds and the org's `PT6H` closure grace.
Test snapshot start against G on the endorsement branch. For the
withdrawal keep the original grant intact and vary the snapshot
against B. A snapshot before B fails at `authority/decision-invalid`
even inside the appointment. Vary one check at a time.

| Mutation | Expected decision with all other facts valid |
| --- | --- |
| Snapshot at appointment start / one second earlier, still after G | Pass / `authority/outside-window` |
| Appointment ends mid-ballot or exactly at the act | `authority/outside-window` even after successful voting |
| Witnessed finality at the act / one second later | Pass / `authority/decision-invalid` |
| Witnessed closure at close plus grace / one second later | Pass / `authority/decision-invalid` |
| Early closure, wrong duration, substituted clock or witness policy in the vote | `authority/decision-invalid` |
| Correct references but either required owner result unavailable | `unverified`, never substitute the other role |

**SI07/SI10, receipt variants.** Supply two bundles with the same
specification and closure, one with an additional receipt. Require
two charged objects, one decision and unchanged act and signature
inputs. Then supply conflicting witnessed closures of the same
decision. Require `unverified` while contested. In a separate run
add a valid earlier rejection for the same role, target and base.
Witness the adoption one hour after close and the rejection at
close. Give each a distinct specification digest. Only the adoption
is cited. Supply the owner's winner in SI and independently verify
it with real bundles in SJ07. On first verification require
`authority/decision-invalid`. If the rejection arrives after
admission, require `projection/authority-lost` for use.
At equal closure swap which outcome has the lower digest. Compare
both arrival orders with cold and warm caches. The other role
keeps its own winner. A rejection under a different target base
cannot compete. Reject an unrelated sidecar at
`dependencies/invalid-graph`.
Pin the object cap to the two-bundle case's total before adding the
competitor. Require `dependencies/over-budget` with and without a bad
last service signature. Within budget and with an undisputed approval,
the bad signature must fail at `signatures/invalid-signature`.

#### Mutation and reporting rules {#reporting}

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
3. Publish the [requirements](#requirements), [evidence index](#evidence-index)
   and [collection](#signing) fixtures together. Take specification
   digest and target examples from P103-001/017 and P107-003 as
   early contract inputs. Reuse P103-016 and the P107-002 rule
   resolver. SI needs no completed ballot service or integration
   report. Feed the same manifest to Schema Gate, both readers
   and producer tests at their respective boundaries.
4. Close P076-050 only with the four schemas and mirrors across both
   owners, combined root additions, strict readers and producers,
   a [two-reader report](#case-manifest) passing every SI01–SI10
   variant including SI04 and no regression of the common examples.
   Repeat SI04 on restart and restore in P076-051. Hand off the
   competing SI06/SI09 projections and partials to
   [SJ09](service-evidence-integration.md#exchange). Supply the
   same-set and later-dispute controls to
   [SJ07](service-evidence-integration.md#split).
   [P076-051 SJ01–SJ10](service-evidence-integration.md#acceptance)
   owns actual integration with P025-013, P076-052 and P107-014,
   SE06 routing, live loader restart and restore, and the complete
   SE01–SE10 evidence for [P105-016](../105-swarm-genesis-founding-ceremony/root-pack-integration.md#acceptance).
   Keep the SI clocks alongside the joint chain. P104-013 and P104-022 own live
   identity and signed-query qualification respectively.
   Export the SI inputs and expected results separately from the
   isolated substitutes. The [integration report](service-evidence-integration.md#handoff)
   must identify the verified owner evidence replacing each substitute.
