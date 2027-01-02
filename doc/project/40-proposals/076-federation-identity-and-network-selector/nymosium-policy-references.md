# P076-048 – Nymosium policy references

The [revision 2 candidate](#revision-2) is a separate proposal for
P112-001 r4. Existing packs and the frozen tests below retain r1.

Status: **Design frozen, revision 1, 2026-12-16**. This completes
[P076-048](../076-federation-identity-and-network-selector.md#nymosium-policies)
at the project level and supplies the four references to P105-005.
Schema Gate, signed fixtures, the production freeze at P105 D9,
federation adoption and runtime qualification remain separate.

## Executive summary

A Guardian should be able to answer two questions before signing.
Who may act for this federation, and what can that role learn?
Four references select one coherent profile. The pack authenticates
three configurations and one mandate. The mandate names the separately
approved and signed policy. Review all of them offline.

## Context and problem statement

[Resistance to multiple identities](../../10-challenges/002-sybil.md)
must preserve the separation between enforcement and identification.
Two consistent documents could both grant too much access. Verify
the profile independently of the proposed pack.

Based on:

- [P112-001 r3](../112-nymosium/alpha-baseline.md#revision-3)
- [P113-001 r4](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#revision-4)
- [P051-022 r3](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#retention-review)

Use synthetic federation F, preassigned Genesis ceremony G and
jurisdiction J. The design revisions are independent of pack, roster,
document and policy stream counters. Symbols such as M stand for
fixture values. For example, M can have the ID `review-j`.

## Reference contract {#proposed-contract}

### Revision 1 {#revision-1}

The freeze covers the four reference shapes, authority and digest
rules, the independent r3 view check, offline evidence requirements,
transitions, stage-specific decisions and [NR01–NR11](#acceptance).
The J limits are fixed test inputs. [P105-019](../105-swarm-genesis-founding-ceremony.md#nymosium-measurements)
must measure whether the signed material fits before D9. A change to
the contract or its limits requires an explicit design revision.

**2026-12-16 – Revision 1 accounting clarification.** The 256-check
limit applies to the [verification plan](#signature-budget) even when
verification stops early. NR09 and NR10 test the existing refusal order.

### 1. Four closed references {#references}

Reserve these exact top-level keys in the shared pack schema. Outside
Alpha the entire set may be absent subject to [continuity](#transitions).
Require each key exactly once when configured. Take the required
profile from the independently admitted installation or ceremony
context. A candidate cannot opt out of Alpha by omitting the set.
Never infer a missing key from an extension, a cache or a directory.

| Key and sole purpose | Required target schema | Owner of the contents |
| --- | --- | --- |
| `identity/continuity-policy-ref` | `identity-continuity-policy.v1` | P112 continuity, assurance, disputes and rebind authority |
| `nym/issuance-policy-ref` | `nym-issuance-policy.v1` | P112 eligibility, issuer, surfaces, quotas, status and freshness |
| `nym/accountability-policy-ref` | `nym-accountability-policy.v1` | P112 U1, custody, execution, X1 destination proof, protected notices, standing and view limits |
| `sanction/review-policy-ref` | `sanction-review-mandate.v1` | P113 fixed mandate M, policy anchor, powers, safeguards and review |

Each value is an object containing exactly these four members. This
shape example uses the digest of `{}`. It must fail target validation.

```json
{
  "schema": "nym-issuance-policy.v1",
  "id": "emergat-public-issuance",
  "revision": 1,
  "digest": "sha256:RBNvo1WzZ4oRRq0W9-hknpT7T8If536DEMBg9hyq_4o"
}
```

- Require the schema paired with this key, a stable local `id` of 1–64
  ASCII characters matching `[a-z0-9]+(?:-[a-z0-9]+)*` in full and a
  positive integer `revision` at most `9007199254740991`. Reject null,
  wildcards, extra members, embedded documents, paths and URLs.
- Apply [P105 raw input checks and JcsV1](../105-swarm-genesis-founding-ceremony.md#artifacts)
  before a map can lose duplicate names. Hash the entire canonical
  target object as UTF-8 with SHA-256. Require `sha256:` followed by
  exactly 43 unpadded base64url characters encoding 32 bytes. Decode
  and re-encode for equality. Reject alternate spellings. Object order
  and insignificant whitespace in the authoring input do not change
  the digest. Preserve array order. At verification reject supplied
  target bytes that differ from their canonical encoding, even if
  re-encoding would produce the expected digest.
- Resolve by digest from the supplied local set only. Compare the
  target's schema, identifier and revision with the reference and its
  federation, Genesis identifier, jurisdiction and purpose with the
  expected scope. In M use `mandate/id` and `mandate/revision`.
  Check compatibility of all four targets. For each required use the
  effective interval starts at the latest applicable start and ends
  at the earliest applicable expiry. Reject an empty intersection.
  No shared numeric revision or equal digest across purposes is implied.
  Compare time on the same authenticated clock, inclusive at entry and
  exclusive at expiry. Keep enclosing digests out of their inputs.

### 2. Source of authority {#authority}

After [bounded preflight](#signature-budget) at import, verify the
signed pack and its lineage under
[P076-044](../076-federation-identity-and-network-selector.md#guardian-root-signing-policy).
At Genesis require all appointed Guardians and an independently
trusted founding digest at admission. For ordinary succession apply
the trusted predecessor's signing rule. Apply P105 C1–C4 on every
path, including D12 alternatives for C2. A node-local exception cannot
appoint an authority in J. At G4 check the proposed content
prospectively, without assuming pack approval.

Root signatures cover all four references. Each of the first three
pins authorizes the exact configuration for its purpose. No extra
signature over the entire configuration is required. Verify any
required prior adoption, control evidence, roster consent, withdrawals
and service signatures separately. A configuration cannot establish
its own amendment authority.

For the fourth pin follow [AP01](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#offline)
in dependency order when assembling the pack.

1. Establish J1 independently. A1 and A2 jointly approve the
   domain-separated digest of proposed body B, including `issued-at`.
2. Form canonical payload P of `federation-accountability-policy.v1`
   from B and its adoption proof. Verify the detached signatures of
   distinct eligible keys of O over P in the P104 policy domain.
   In J require two of three, with purpose `sanction-policy`.
3. M/1 pins the digest of P without its detached signatures, stream
   S/1, authority, bounds and view. The fourth reference pins M/1.
   B names the mandate by identifier and revision only. Neither B nor
   P can depend on the digest of M or the pack. Bind all three digests
   only in the later private decision.
4. Approve the pack under P076-044. Verify that the authority and
   roster in the authenticated M cover the signing time. Only an
   effective policy can authorize use. Reuse organization threshold
   verification in M.
   This adds no purpose to `custody_policies[]`. Root signing,
   `attestation_roots[]`, service endorsement, policy approval,
   policy signing and deciding a case confer no rights on each other.
   No Guardian overlay may change a pin or an effective rule.

### 3. One independent view check {#view}

P112-003 must supply one canonical data artifact for the
[r3 matrix](../112-nymosium.md#knowledge-matrix).
In accountability use `nym/view-policy-ref` and in M use
`sanction/view-policy-ref`. Both are closed objects with the same
`schema` (`nym-role-view.v1`), `revision` (3) and `digest` using the
target digest rule above. The view is offline evidence. Its digest
covers the complete object including the schema and revision. Exclude
signatures, self-digests and enclosing references.

| Required data | Canonical meaning |
| --- | --- |
| `fields` and `roles` | Maps keyed by 13 field IDs and 21 role IDs, with their scope and allowed operations. Use the fixed IDs below. |
| `cells` | Role ID to field ID to one of `none`, `T`, `E`, `L`, `R`, `D`. Require all 273 entries, including every explicit prohibition. |
| `classes` and `clocks` | Bind each allowed cell to its permitted uses and applicable [start, cutoff, invalidation and erasure rules](../112-nymosium/alpha-baseline.md#clocks), including any shorter purpose limit. Record durations in whole seconds and identify the starting event, boundary and combination rule. |
| `exceptions` and `inferences` | Encode [X1, X2 and V1–V4](../112-nymosium.md#view-exceptions) by ID with actors, authorized observations, prohibited joins, residual inferences and required disclosures. A V entry grants no access. |
| `procedures` | Bind screening, exclusions, protected routes, reply, preview, publication and oversight constraints to the pertinent roles and cutoffs. Include the r3 current-act limit on confirmation. |

Use the following IDs in r3 table order for the initial mapping only.
The wire maps use the IDs. Never derive them from headings at runtime.

```text
fields
participant subject-ref nym commitment handle act case threshold stage
effect pool-locator pool-seed use-context

roles
eligibility issuer execution-custody-quorum binding-check-inside-executor
return-descriptor-pool private-projection finding-reference-key-service
adjudicator-digest-service effect-execution merits-panel
originating-case-owner case-execution-owner notice-routing
appeal-standing-verifier confirmation-draw independent-confirmation
single-finding-appeal proportionality-review reporter-remedy-receipt
authorized-execution-auditor public-verifier
```

Use closed codes and ID maps for unordered sets. Exclude Markdown,
locale, display text and table order. P112-003 must publish a reviewed
encoding and expected digest independently of the pack before use.
The admitted validator compares both pins and the supplied artifact
to that trusted profile. Check every target's effective permissions
against it too. Matching pins alone cannot authorize a wider view.
Reject missing, unknown or ambiguous entries. A new view requires
separate matrix review and validator support.

### 4. Material for offline verification {#evidence}

Use the [P032 verification operations](../032-key-delegation-passports.md#shared-verification-operations)
with family-owned profiles. Acquire documents separately before
verification, for example via authorized [Artifact Delivery](../042-inter-node-artifact-channel.md).
A local manifest lists each object's family, purpose, digest, byte
length and required dependency digests. It is an index, never a trust
anchor. Start at the pack pins and independently trusted authorities.
Derive the required set from the admitted profiles. An index
entry cannot waive a dependency or name a new validator. No
participant or case evidence is needed. Use authenticated capacity
statements for private rosters.

| Supply offline | Check against the expected authority |
| --- | --- |
| Candidate, trusted founding basis or predecessor chain, pack approval at import, current time and withdrawal evidence | P105 lineage, P076-044 quorum, any required time receipt, validity at each authorization and current fitness for use |
| Four targets, r3 view and P with detached signatures | Exact pins and scopes, policy bounds, independent J1 proof, adoption, consent, eligible keys and status at each step |
| Control and recovery evidence bound to each roster revision | Controller and jurisdiction, administration, hosting, logs, backups, emergency paths, operator changes and authenticated withdrawals |
| Procedural authority and capacity evidence for J | U1 only, due service, distinct decision roles, protected filing and redress, disjoint reserves after exclusions and the independent standby pool |

The pinned targets fix the authorized roles, keys, controllers,
recovery boundaries, roster revisions and freshness rules. Bind each
attestation to that scope and revision. Verify its issuer and purpose
against prior authority. A newer observation can refresh the same
facts. It cannot change appointments or control through a side file.
A changed binding requires a successor. Check every permitted
[recovery configuration](../112-nymosium.md#independence).
Test declared capacity with the synthetic [J rosters](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#authority).
Keep live exclusions, position maps and individual files in the
protected services. Require the actual checks again at the draw.

Distinguish two time checks under [P032](../032-key-delegation-passports.md#shared-verification-operations).

- Establish authority at adoption, signing and each historical
  transition from authenticated time and status evidence for that
  event. A claimed `issued-at` alone is insufficient. Later expiry
  alone does not invalidate a historical proof.
- For present use require fresh evidence within the admitted limits.
  Recheck on expiry or a control change. Respect independently known
  withdrawals even if an older snapshot is still within its lifetime.
  Refuse conflicting evidence. Never retry a failed supplied proof
  against a more favorable cached copy. A refresh cannot undo a
  withdrawal.

Only the references enter the pack. Keep restricted evidence under
its owner's access and retention rules. No subject bindings, case
facts, live markers or private rosters in the pack, manifest or
public diagnostics. Do not copy restricted evidence into a public
ceremony export. Verify protected statements locally. Signatures
cannot demonstrate actual control or a successful recovery drill.

**Revision 1 bounds for the J fixture.** Count the four references
inside [P104's pack budget](../104-post-quantum-cryptographic-migration.md#root-pack-byte-budget).
Separately bound the uncompressed local policy material including
its manifest to 16 MiB, 256 objects, 256 KiB for each root target,
16 dependency edges per path, 32 nested JSON containers and 256
component signature checks. Charge input bytes before deduplication.
Charge each object once per purpose and authority context.
Reject duplicate manifest entries, cycles, unsupported encodings
and excess work before use.
Verify the pack chain under its own limits. No network fetch,
executable policy or dynamic installation during verification.

#### Signature budget {#signature-budget}

Before any signature verification, including pack approval, derive
the policy checks for this stage from the admitted profiles and the
bounded dependency graph. Treat supplied claims as unverified. Count
each required component of each signature in every charged object.
A dual signature costs two checks. Multiple paths to the same object
in the same purpose and authority context add no work. A different
purpose or authority context incurs the full charge again.

Count the full plan regardless of cache hits, quorum shortcuts or
failed signatures. Return `over-budget` as soon as the plan requires
a 257th check. Report missing evidence at the step that requires it.
Never execute an unplanned check. Count attempts, including failures,
only to assert that execution stays within the plan. The runtime
counter cannot change the refusal code.

### 5. Activation and handover {#transitions}

Use the existing [restart-only loader](../076-federation-identity-and-network-selector.md#p076-024-restart-only-federation-root-activation)
and [P105 continuity checks](../105-swarm-genesis-founding-ceremony.md#continuity).
Keep staging separate from admission. A future or refused candidate
cannot advance the accepted version or replace the active set.
At startup recheck the actual predecessor and commit the pack, its
four pins or authorized absence, and the accepted version and digest
together. After interruption recover a complete decision only.

| Prior state and proposal | Decision |
| --- | --- |
| Genesis or verified history without a profile, no keys | Unconfigured only outside Alpha. No accountable publication, opening or sanction powers. |
| Any partial set, including one lost on restore | Refuse the candidate. Missing local target files are missing evidence, never evidence of an absent profile. |
| First complete set | Verify all four initial revisions at 1 with no predecessor digests in the targets, common F/G/J, adoption and live evidence. On an existing installation require a valid pack transition. |
| Same pins on a valid new pack | Verify again. Keep the existing identity, validity limits, withdrawals and clocks. Exact replay of the current pack is idempotent. |
| Changed target | Preserve the scoped ID. Advance that revision by one and bind its predecessor digest in the target. Supply intervening authenticated transitions. Unchanged targets retain their pins. Check amendment authority under the predecessor as well as acceptance under the successor. |
| Changed policy P | In fixed mode require M/2 and S/2 for the first change, with the previous payload digest, fresh adoption and signatures and an approved successor pack. Apply the same rule to later changes. No latest-by-time selection. |
| Rollback, equal revision with other bytes, competing successors, foreign lineage or unverified history | Withhold new authority. Preserve the last unambiguous still-valid state. A D11 continuity warning cannot enable this profile. |
| Control, roster or recovery changes | Recheck affected appointments, withdrawals, independent controllers, all quorums, exclusion capacity and notices. Suspend affected new uses while evidence is unresolved, including for a previously active profile. |
| Complete set to no keys | Forbidden in J. Elsewhere require an authorized successor and independent proof of retirement under the prior amendment procedure, bound to that predecessor and the proposed removal. Require a protected continuity plan for existing remedies. Without that procedure refuse removal. |

In fixed mode changing M also requires a fresh B naming the new
mandate revision, even if the rules are identical. Rebuild adoption,
P and signatures. Refuse S/1 under M/2 because B still names M/1.

On first import of a later pack, replay the authenticated chain
from the trusted founding digest to the candidate. Apply initial
revision checks only at the first configured transition.
Verify intervening steps at their own times. Recheck present authority
only for the selected state. Never run old effects during replay.

After activation a missing file, old backup or lapse of evidence
cannot reinstate the predecessor. Check accepted version, digest,
withdrawals and retirement against trusted history independent of
the restored snapshot. If continuity cannot be established, withhold
new authority until reconciliation. Re-enabling a retired profile
must continue its history. A new local name cannot reset an old scope.

Never revive withdrawn credentials. Keep the basis for earlier acts and
recheck current authority before a new effect. Preserve timely filing,
review, correction, erasure and expiry even after retirement. Existing
valid limits run only to their own deadlines unless ended earlier.

For J, compare the [reservation limit](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#reservation-limit)
in old and proposed rules at review. Check actual marker continuity
privately at execution. Keep the original T + 44 day cutoff through
a drop, correction, timeout, restart or policy change. Never overlap
the 30-day input windows. A handover cannot create a reservation
or extend a pending authorization. The I2 marker imposes no condition
on independent I3 review.

### 6. Shared decision and implementation {#validation}

Give one pure evaluator the stage, profile requirement, candidate,
trusted history, admitted validators, evidence and evaluation time.
Return the candidate verdict, reason, verified pins, scope and
interval, plus the surviving authority and its own cutoff. Keep
the active verdict separate. Use stable reason codes in CLI,
ceremony, loader, restore, enrollment and service tests. Present
localized text from these results. Never expose a case-specific
decision or a private roster in this projection.

| Stage | Expected result and permitted use |
| --- | --- |
| G4 or CLI preflight | `reviewable` only for a valid proposed set at its proposed effective time, or `unconfigured` where permitted. Show evidence times and outstanding pack approval. No activation. |
| G5 | Recheck time, status and the exact reviewed inputs before signing. Changed inputs or failed checks stop signing. Return to G4. Signing confers no runtime authority. |
| Signed import | Require pack authorization and validated history. Stage a valid successor as `pending` until an eligible startup, even if already effective. Retain the eligible predecessor. No hot switch. |
| Startup or restore | Recompute with current trusted time and evidence. Only a complete, effective, verified set is `active`. A future set remains `pending`. Allow `unconfigured` only under the transition rules. Never trust a cached verdict. |
| Consumer | Use only the admitted active projection. Recheck freshness, applicable policy at the act and present authority at use. `stale` withholds dependent new operations. Refreshing evidence cannot change active pins. |
| Candidate failure | `refused` concerns only the proposal. Leave accepted history intact. Reassess the active profile against its own expiry, withdrawals and control evidence before any continued use. |

Use the same prospective review for Genesis and successors. Only
Genesis runs the wizard. For a successor supply the predecessor
to CLI review. At G4 retain a private review record binding the
payload digest, profile, trusted basis and exact evidence digests
for G5. An unchanged payload cannot excuse expired evidence. Keep
this record local to the ceremony. Require fresh review on resume
without it. The assembled pack and any required founding time
receipt are checked later at import.

Check the bounded input and reference shape first, then pack authority
where required, lineage, target binding, adoption, policy signatures,
view and role constraints, policy limits and time of use. Report
the first failure in that order. Distinguish at least these reasons
in the shared result. Within a group use the reference order above
and then the order below.

`over-budget`, `malformed`, `incomplete-set`, `unsupported`,
`pack-approval`, `lineage`, `missing-proof`, `digest-mismatch`,
`scope-mismatch`, `adoption`, `policy-signature`, `view-conflict`,
`common-control`, `capacity`, `policy-bounds`, `time-uncertain`,
`not-effective`, `expired` and `stale-evidence`.

Report missing or invalid evidence at the check that needs it.
A pending import before the start carries `not-effective`. Uncertain
time across a boundary withholds new authority. Compare like stages
with like inputs. A prospective G4 result cannot stand in for import.

Share the P105 pack reader and canonicalizer. P112 owns the view,
issuance, status and identity checks. Responsibility owns the
[P113 mandate validator](../113-federation-accountability-policies-and-delegated-sanction-authority.md#validation).
P018 checks the operation vocabulary. The loader composes their
results and enforces continuity. Keep case state and enforcement
out of the root reader. No second rule engine in the UI or CLI.

## Trade-offs

Pinning configurations simplifies offline review. A change to a
configuration needs another pack even when a single service changes.
A service can refresh evidence within its mandate. Letting a directory
or a council select the latest policy would also let it change the
terms Guardians reviewed. J keeps the exact payload fixed.

## Failure modes and acceptance {#acceptance}

Run each check at the layer that owns it. NR01 covers the raw reader.
NR02–NR09 separate admission from live effects. NR11 tests recovery.
P105-019 checks the rule, never the contents of a private projection.
P113-004 and the relevant service owners exercise runtime behavior.
NR10 compares only shared outputs across these boundaries.
For AP02 successors use the G4 review function in predecessor mode
through the CLI. Never present a successor as a new Genesis.

Use one named set across N01, N16 and [AP01–AP02](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#offline).
For a semantic mutation rebuild unrelated proofs, including pack
signatures at import. For a byte substitution keep the original pin.
Vary one condition per run. Compare the reason and the authority left
after refusal, including on restart and restore.

| ID | Input and required observation |
| --- | --- |
| NR01 | Parse raw packs with zero, one, two, three and four keys. Check both profiles. Repeat with duplicate names, wrong schema per key, null, extra member, a URL, wrong digest length, padded or noncanonical base64url, fractional revision, 0, 1, the integer maximum and maximum plus one. Only zero or four well-formed references pass parsing. Zero then fails Alpha admission. Check the integer maximum at parsing independently of revision continuity. |
| NR02 | Replay AP01 rows 0–6. Show J1 approval at +1 h, signatures at +2 h and prospective G4 before pack approval at +3 h. Import just before +4 h is pending. Exercise separate startups at +4 h and +5 h. Both activate. Repeat with one target expiring earlier and with disjoint intervals. End authority at the earlier cutoff and refuse an empty intersection. At t0 + 365 days the policy is expired. Withhold on uncertain time at a boundary. |
| NR03 | Remove each proof in turn. Substitute noncanonical target bytes. Try a control change through a refreshed attestation with unchanged pins. Exchange purpose, F, G or J. Substitute a correctly signed but unpinned policy. Try an endorsement, an attestation key or a Guardian intervention as authority. Refuse each, including after reload. |
| NR04 | Run N01 A–C and the common substitution D. Give both pins the digest of the same altered r3 view. Change only case execution owner's Threshold from `none` to `D`. Refuse against the independent profile. Repeat with an altered cutoff or missing V4. Reordering object members before canonicalization or translating the UI has no effect. |
| NR05 | Exercise N16 in ordinary, emergency and backup configurations. Include common recovery despite distinct keys, a jurisdiction with two of three shares, compromised separation of digest custody, selector or execution control and a depleted appeal reserve. Reject before use. Verify declarations and actual drills separately. |
| NR06 | Run AP02 rows 0–5, including unsupported delegation, expired authority, weaker protected access, defective due service, excessive powers and removal of every pin on a configured successor. No implicit retirement. Outside Alpha test authorized retirement, protected remedies and refusal to restart at revision 1. |
| NR07 | Run AP02 rows 6–9, then pair M/2 with S/1, replay an old pack, omit a predecessor, fork a target revision and change a controller without fresh evidence. Check both a valid and an expired predecessor. Refusal cannot extend either. On fresh import verify the chain from Genesis through an expired M/1 to an effective M/2 approved on time. Never activate M/1 during replay. |
| NR08 | At handover preserve marker expiry and historical authority. At the same scope test one tick before T + 44 days and at the cutoff. Erasure alone cannot create a reservation. Reject reset, overlapping inputs, `R = T + 24 h` or a second veto after partial redraw. With private state unavailable withhold I2. No live marker or case is needed to review the pack. |
| NR09 | Disconnect. Test each material bound at the limit and one over, a cycle and missing material. Check a shared dependency twice in one context and again under another authority. Charge it once per context. Only the within-budget complete input passes. Change an attachment or let evidence expire between G4 and G5. Withhold signing. Replay a still-fresh statement after known withdrawal. Refuse use without fetching a substitute. |
| NR10 | Compare the permitted role, clock and disclosure projections, including X1–V4, at CLI, G4, loader, enrollment and consumption. Compare only shared fields. Exercise protected filing and expiry during a refusal. Inspect exports for restricted material. Run the combined budget and approval failure below. |
| NR11 | Stage a valid future successor. Before activation retain the authorized predecessor and its version. Interrupt startup on either side of activation. After commitment lose the successor evidence, then separately restore a pre-activation backup. Never fall back to the old powers. Without trustworthy recovery evidence suspend new use and preserve redress. Revalidate the accepted set on recovery. |

**NR09/NR10 – Refusal order.** At signed import give CLI and loader
the same well-formed pack with an invalid approval signature. With
256 planned policy checks expect `pack-approval`. A plan requiring
a 257th check must give `over-budget` before any signature verification.
With paired components use 128 and 129 pairs and test 257 directly
as in [P105-019](../105-swarm-genesis-founding-ceremony.md#nymosium-measurements).
Repeat with a warm cache and reversed dependency traversal. Preserve
the active authority.

## Open questions

Do complete signed bundles, including recovery variants, fit the
[J limits](#evidence)? P105-019 owns this measurement. P105-016
checks its report before D9. An overrun requires review. Never
truncate evidence to pass a limit.

## Next actions and delivery order {#handoff}

1. P076-048 is complete for [revision 1](#revision-1) against
   P112-001 r3, P113-001 r4 and P051-022 r3. P105-005 can use the
   contract without waiting for measurements or signed fixtures.
2. P105-005 supplies the common schema, mirror, raw reader and signed
   shape fixtures with and without the four references. Use the
   [P105 review inputs](../105-swarm-genesis-founding-ceremony/root-pack-baseline.md#vectors)
   for NR01. Passing the shape and signature checks confers no
   policy authority. P105-004 implements ceremony
   verification. P105-006 tests continuity with explicit validator
   outcomes, including refusal and recovery across the NR11 commit
   boundary.
3. After P105-005 and their respective prerequisites, P112-003 and
   P113-003 jointly materialize the shared offline fixtures. P112-003
   supplies the first three targets, view, independent pin and N01/N16
   evidence. P113-003 supplies M, B, P, adoption, signatures and
   AP01–AP02. Each owns its validator and supplies test inputs to the
   other without waiting for the other's final acceptance.
4. [P105-019](../105-swarm-genesis-founding-ceremony.md#nymosium-review)
   uses P105-004 to assemble and sign complete test packs.
   Compare offline CLI, G4 review data, loader and restore with the
   actual validators. Record the [offline measurements](../105-swarm-genesis-founding-ceremony.md#nymosium-measurements).
   P105-008 renders the review. P105-016 checks the report and tests
   the combined pack before D9. P113-004 verifies service consumption.
   Operational independence, live decisions and Alpha qualification
   remain separate evidence.

## Revision 2 candidate · Admit a specific Alpha view {#revision-2}

**Design proposal, 2027-01-01 · DOK-05 and DOK-06, F-12.** The
[P112-001 r4 candidate](../112-nymosium/alpha-baseline.md#revision-4)
retains all 273 cell codes but changes permitted derived state,
its clocks and the inferences a participant must know about.
The [r1 verifier](#view) must continue refusing this substitution.
Extend the independently trusted profile selection, preserving
the four references and the shared pack schema.

### Select and verify the view {#r2-view}

Use [r1](#revision-1) in full except for the following explicit
profile differences. The design revision, view revision, target
revisions, policy stream revision and pack version are independent.
Keep the [reference shapes](#references), target schemas, JcsV1
digest rules, authority chain, dependency order, signature and
material bounds, stage and failure order. No fifth pack reference.

| Independently selected profile for this step | Required view in accountability and M | Other bindings |
| --- | --- | --- |
| Frozen r1 | `nym-role-view.v1`, revision 3, trusted complete r3 digest | Original J fixture, X1–X2 and V1–V4, r3 clocks and notices |
| Proposed r2 | `nym-role-view.v1`, revision 4, trusted complete r4 digest | J rules subject to the compatibility check below, X1–X2, V1–V3, extended V4, V5, all inherited and additional bounds and notices |

1. Establish the required profile from the authorized ceremony or
   installation basis and verified history **before** interpreting
   supplied pins. Authorize the exact successor profile independently
   under the existing amendment procedure. Neither a pack nor a
   validator's ability to read both can select the weaker profile.
   Keep the selection and trusted digest in the private G4 record
   for the G5 recheck. Import, startup, restore and use must derive
   them independently. No downstream verifier needs the private
   G4 record.
2. Resolve `nym/view-policy-ref` and `sanction/view-policy-ref`
   offline. Each contains exactly schema, revision and digest.
   Check supplied canonical bytes against the references and
   **both** references against the independently admitted profile.
   For an authorized transition use the proposed effective time
   at G4 and validate the same transition at signed import. Keep
   current authority separate until verified activation.
   Reject omitted, duplicate, unknown or ambiguous entries. A new
   digest with an old revision is never a correction in place.
3. Use the same [role and field IDs and closed categories](#view).
   In r4 encode the following as mandatory rules in those categories.
   Canonical encoding, reviewed IDs for new entries and actual
   digests are P112-003 deliverables.
   Keep revision-specific readers. An r1-only reader cannot infer
   support from the unchanged schema name. If the closed shape
   cannot express the new rules, withhold use and return the
   format decision to P076 and P112. Do not hash this prose,
   substitute the table of cell codes or accept a runtime overlay.

| Category | Additional checks for r4 |
| --- | --- |
| `roles`, `fields`, `cells` | Preserve all direct access ceilings. Verify permitted operations and explicit denials for every role. No new readable join, cross-office account or history query. |
| `classes`, `clocks` | Bind each [accounting projection](../112-nymosium/alpha-baseline.md#r4-accounting), each local hold, pending stop, local opening evidence and [closure buffer](../112-nymosium/alpha-baseline.md#r4-closure) to its owner, source, start, purpose, exclusive limit, earlier cutoffs, invalidation and recovery rule. No new cell code. |
| `exceptions`, `inferences` | Preserve X1–X2 and V1–V3. Require the complete [V4 comparison](../112-nymosium/alpha-baseline.md#r4-tests) and V5, including observable denials, selective loss, public timing, combined control and notice obligations. |
| `procedures` | Require the corresponding checks at enrollment, renewal, settlement, handover and erasure. Include [first credit](../112-nymosium/alpha-baseline.md#r4-credit), loss of the last binding and work across continuous changes. Compare cancellation, restore and failure paths. Reject a policy that weakens an obligation despite matching references. |

The profile fixes the allowed clock rules. The issuance target
binds actual epoch, work interval, capacity, service and closure
parameters within them. Use whole seconds. A missing bound,
incompatible parameter or omitted required notice withholds use.
Compare semantic disclosures across languages. Never put live
totals, occupancy, buffer contents, private evidence or case data
in a pack, offline manifest, user projection or diagnostic.

### Authority, transition and limits {#r2-transition}

For the r2 test family preserve P113-001 r4 decision rules and
P051-022 r3 procedures. Use a **distinct** AP01–02 comparison
with the r4 view in M and accountability. Keep J1 adoption of B,
U1, exclusion, warning, service, appeal, correction, R and D rules.
In J the upgrade requires the separate J1 scope in the instrument
already pinned by M/1. Keep that instrument fixed through the
change. A federation whose J1 covers only adoption of B cannot
upgrade by this route. Any future succession of J1 needs a
separate P113 rule for its source of authority and continuity.
The [P113-001 decision](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#revision-4)
pins P112 r3 for J. The [P051-022 review](../051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#decisions)
does not cover the additional clocks. Require a fresh, recorded
P112/P113/P051 matrix comparison including X2, disclosures and
both sides of the transition. Until then this is a synthetic
variant only. No replacement of either frozen AP fixture.
A changed procedure, power, deadline or required outcome needs
a successor at its owner. Include the proposed J1 scope in the
joint review. Never read it into an earlier instrument.

**New federation.** At the first configured transition start all
four targets at 1 under the selected profile, with no predecessor
digests. For r2 use view 4 even in M/1. Apply the original AP01
times. A prior configuration cannot masquerade as Genesis.

**Existing federation.** Verify every earlier step under its
own admitted profile at its own time. Use [r1 handover](#transitions)
and the predecessor's amendment authority. In the first J upgrade
fixture keep continuity at 1 with unchanged bytes. Advance issuance
and accountability to 2 with predecessor digests. Bind the new
view in both accountability and M/2. Rebuild B naming M/2 and
S/2 with the previous policy digest. Repeat adoption, P and
detached signatures, then build M/2 in [authority order](#authority).
Obtain the separate approval below before signing the successor pack.
Supply fresh evidence for changed controls. No enclosing digest
enters its own input. For later versions advance from the actual
predecessor. Never activate a mixed set.

#### One profile change, current authority at use {#r2-switch}

**Candidate choice, 2027-01-02.** Change profiles at one common
Whisper epoch boundary after draining old issuance. Keep two
checks separate.

1. **Authorize the change once.** Require a signed decision
   under the predecessor's independently verified amendment
   procedure. Bind the federation, Genesis digest, jurisdiction,
   predecessor pack version and digest, old and new profile IDs
   and complete view digests, exact old and new target pins,
   [selection mandate digest](../105-swarm-genesis-founding-ceremony.md#nymosium-file),
   signing mandate and scope, affected issuance scopes and
   exclusive end of old issuing authority.
   For an ordinary switch the same instant starts the new term.
   A [failed switch](#r2-recovery) can leave a gap before a
   replacement term. Verify the decision's purpose, quorum,
   time and status under the previous mandate.
   Supply it as [offline evidence](#evidence) with the successor,
   including on first import. No fifth reference, enclosing successor
   digest or per-epoch approval chain. Require it at G4, recheck
   at G5, import, startup and recovery. Keep the approved change
   in authenticated transition history. A proposal alone has no
   effect. Missing authority, a fork or a broken binding cannot
   authorize the change. In J require A1 and A2 together under
   the [full J1 pinned by M/1](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#j1-view-change)
   on this one statement, independent of their approval of B.
2. **Check authority now.** Reuse the [P015-012 administrative cut](../015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#grants).
   In the J upgrade the issuance target at revision 2 under
   `nym/issuance-policy-ref` designates a fresh grant and cut
   signing key for the same logical authority from the boundary.
   Transfer the complete order, including staged decisions, stops
   and the independent floor. Preserve P and C. Admit the new key
   only through the successor. Never install it as an ordinary
   rotation under the old pin. The grant authority cannot choose
   the profile. No change to the signed cut or its schedule.

Apply the [preconditions for D1](#r2-before-change) before
the decision binds. After pack signing both offices require the
[same assembled file](#r2-file). The [staged grant check](#r2-staged)
applies to both offices.

Obtain each signed head on the ordinary management path,
independently of demand. Verify the complete prefix and the
mandated key for its interval. The whole possible effect time
must fit in `[cut, cut + g)` and the active mandate. Eligibility
checks before reservation, at ticket issue and final consumption.
Each issuer front checks before signing and again before commit
and release. Include renewals and continuations. Missing current
coverage defers. Refuse a wrong key. Never reuse an earlier head,
substitute status or release through the other front on stale
evidence. Preserve [settlement obligations](../015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#order)
for any work already undertaken.

**Prerequisite for migration.** Before committing to the switch,
prove that every old route will lose at least one indispensable
basis at the boundary, even without receiving the successor.
The last old cut must expire there. Enforce retirement of the old
signing capability across all replicas, backups and recovery
paths. Before the boundary verify the enforceable retirement
arrangement. At activation verify that retirement took effect.
On a successful switch too, [verify the end of the old order](#r2-order-proof).
The last scheduled cut can precede the last signed command.
No advance signatures on cuts, overlapping terms or further
old-key cuts. Preserve historical verification. A fresh old-key
cut at or after the switch contradicts the retirement evidence.
Suspend the affected scope and investigate. A disconnected old
verifier cannot detect a still functioning old signer by itself.
For paths without this cut, require independently enforceable
expiry or shutdown by the same boundary. If any path cannot
demonstrate that guarantee, defer migration before authorization.

Use ordinary restart-only profile activation. At the boundary
an office that missed the change lacks a usable old cut. An
office with the new files alone lacks activation. Neither can
issue. After a verified late startup require fresh current
evidence. Startup itself grants no [first credit](../112-nymosium/alpha-baseline.md#r4-credit).
Require the binding at opening and the current total even if
the new cut verifies. Never backdate a grant, reassign an ordinal
or reset q, work, occupied positions or one-issue fences on restart.
Ordinary epoch changes within one active profile still require
no restart. If a scheduled change fails, withhold new issuance
at the boundary. A local rollback cannot cancel that schedule.

Complete or abandon old closure under its original rights. No
transfer of private joins or use of r4 to finish an r3 epoch.
Keep original histories, remedies and deletion deadlines including
the I2 marker through its original limit. A new notice and required
participant authorization precede use of the changed terms.
If the profiles cannot coexist for historical duties, defer the
transition. An ordinary writer handoff within one profile preserves
all outstanding charges and current floors.

Bind accepted profile, trusted view digest and continuity floor
to the atomic startup decision. Check this basis independently
of a restored copy. After r2 activation forbid r1 as a new
authority even under a higher pack version. Continue verifying
earlier acts under r1. Preserve [stage separation](#validation)
and current checks on every new effect. There is no live fallback.

#### Before the first binding decision {#r2-before-change}

**F-01 · Last r1 positions.** Before signing D1, enumerate the
affected policies P from the authenticated scope of the retiring
authority. For each continuing order verify the complete prefix
from its initial pin through the last ordinal before the boundary.
Every such position must already have its grant or an ordinary
signed skip under r1. A stopped grant still fills its position.
An empty position in a complete log fails this check just as
surely as an unknown suffix prevents approval. If still authorized,
order the missing decision under r1 and repeat the check. Never
infer a skip from silence or give K2 power over an r1 epoch.

Use the same scope and proved r1 positions for all approvals.
Serialize the scope check with D1. Recheck a changed order
before D1 binds. A new cut over the same entries is sufficient
to refresh coverage. Until handover require the same proof
for each authorized addition, including after restore.
No addition can widen D1. A new P starting at the boundary has
no prior positions. A new name cannot reset a continuing order.
Withhold an addition that would leave a hole.
Recheck the prefix and intervening stops at handover. Discovering
a defect after D1 binds blocks the affected continuation without
extending K1 or moving the boundary. Keep the final head check
even when every old ordinal was filled before D1.

**F-04 · Room for one correction.** Before signing D1, plan both
the direct transition and one [D2 correction](#r2-recovery) from
the actual predecessor under the [existing limits](#evidence).
Check the proposed targets against all mandatory rules already
decidable at this stage. Refuse contradictory pins. Record a
bounded recovery plan for the permitted correction, including
the original targets and proof of contradiction, both decisions,
corrected dependencies, handover and the file selection evidence
required at each stage. Use upper bounds for future inputs.
No future signature, cut or terminal head is evidence at this step.

Require **both** plans to fit at every offline stage. Count all
applicable byte, object, path, depth and [verification limits](#signature-budget)
in their own contexts, including the separate pack and chain limits.
An unbounded or incomplete plan defers D1. An excess refuses it
before signing. Preserve the prior authority within its own term.
Recheck after a change of inputs and measure actual costs again
at admission. A plan neither authorizes D2 nor guarantees that
every possible repair will fit. Never waive a limit or discard
evidence. D2 must itself fit but needs no reserve for a third
decision. An unexpected excess after D1 can still interrupt
service beyond the fixed end of K1.

#### One assembled successor {#r2-file}

For F-02 and F008 apply [P105's exact file selection](../105-swarm-genesis-founding-ceremony.md#nymosium-file)
to the switch, its corrected successor and subsequent r2 successors.
Check the independent installation basis and the predecessor
circle's ability to select by ordinary quorum in a distinct
signing domain before D1 and at G4 and G5. Require its separate
r2 mandate even if the same Guardians approved the pack. Check
the actual selection only after assembly, at signed import,
startup and restore, including on first contact.

**Chain coverage (F017).** Before first import, startup or
restore, establish the exact file at **each** non-Genesis step
entering or continuing r2, including every skipped activation.
Verify the selection and a complete comparison at that position.
Only an intermediate file can rely on the [single lost site rule](#r2-exclusion)
instead of all site signatures. The file being activated needs
every site. A later set cannot fill a gap.
Defer on missing proof without advancing the floor.

Verify each position under its own phase, duties and authority
at signing. Retain the evidence with the chain. Never require
actual startup at a skipped step, contact with former sites,
revival of old powers or replay of effects. Apply current checks
to the state being activated. Keep Genesis and r1 unchanged.

At each such step compare authenticated statements from the
grant authority, the [registry operator](#r2-command),
eligibility and **every** designated issuer front for the same
position, mandate and selected raw digest. Take the duties and
sites from the verified **incoming** file. Check each duty even
where one office has two. Replacing a lost front requires the new
front's statement and proof of the old front's exclusion, never
the lost front's approval of its own removal. Preserve the full
history and any duty to account for earlier accepted pins during
a dispute. Use the independent pin for Genesis.

**Site keys (F014).** A site is an installation with one durable
acceptance history. One operator can have several sites. Derive
the required duties from the authenticated appointments, including
a separate duty for each front. In the incoming target of
`nym/issuance-policy-ref` pin each stable site ID, its complete
set of duties, one dedicated verification key, suite, scope and
term. Require each duty exactly once. Reject missing or extra
duties, duplicate IDs, a key shared between sites or a key used
outside the two site purposes. An operator name alone cannot
merge sites.

Verify this map under the predecessor's approval of the payload
and the exact target pin before relying on any statement. Two
assemblies of the same payload give the same map. Use the existing
[control evidence](#evidence) to verify possession and recovery
of each assigned key against the proposed map before D1. Withhold
D1 on missing evidence. Recheck at G4, G5 and admission, including
on a correction. For later successors start with the prospective
checks. Before attesting a successor, verify that every earlier
r2 step is established under F017.
For the new step require selection before staging. A site can
close the first phase without a selection, including in the
two-possibility split. Verify its closure against the approved
common payload. Otherwise reconciliation would require the
very selection it must establish. The pack grammar and the
four reference shapes stay unchanged.

The site key has two distinct signing purposes, staging a file
and closing the site for reconciliation. Only these administrative
acts may use it before startup, within the pinned term for that
purpose. The term must cover staging before operational activation.
Bind the federation, position, mandate, issuance target digest,
site ID, complete duties and phase in both purposes. Compare
against the map, including on first contact. Bind the selected
raw digest in the staging statement. In the closure bind both
disputed file digests, the accepted floor and every issued
statement, with explicit proof of any absence under
[P105](../105-swarm-genesis-founding-ceremony.md#nymosium-file).
Check historical authority at signing. A site key confers no
pack approval, vote, grant, cut, registry, ticket, certificate or
status power. In particular neither K1 nor K2 may attest a site.
A lost key alone supplies neither a statement nor a closure.
Keep the original assignments when checking historical proof.

**Staging statements (F013).** At a position each designated
site may attest **one file before reconciliation and one after**.
Bind its duties, verified staging result, prior accepted floor and
phase to the statement. In the second phase bind the unique
resolution too. A statement is issued at its durable write,
before release. Serialize that write with closing the phase.
Replay the same statement on retry. Losing a reply, changing
rounds, rotating keys or restoring a backup cannot give the
site a second choice. Refuse a second digest at the writer.
If conflicting statements surface, apply the
[conflict rule](#r2-late-evidence) to the evidence.

**Every node** needs one complete set of actual site statements
for activation. Never mix phases. Reject a mismatched set.
Preserve the comparison with the choice and floor. A complete
set already binds [reconciliation](../105-swarm-genesis-founding-ceremony.md#nymosium-file)
even before delivery. Only verified startup can activate powers.

**Offline startup (F015).** Check the authenticated chain, selected
file, incoming membership, local floor and other startup guards.
Preserve disputes, resolutions and conflicting evidence with the
floor. A stale copy cannot erase them. Defer on missing required
history. Apply [F016](#r2-late-evidence) on every replay.

An ordinary node outside the designated sites and offices can
verify these proofs offline. Require no fresh reply from a former
site or separate proof of the absence of disputes. Verify a known
resolution. A complete first set remains sufficient for the same
file after reconciliation. If the first set was incomplete and
reconciliation chooses a file for activation, require a full
second set bound to the resolution. Keep independent time,
withdrawal and use checks.

Offices and designated sites still need current evidence from
all sites designated by the file being activated. Check that
no binding conflict or resolution supersedes the comparison.
Check the [pinned freshness and withdrawal rules](#evidence)
on the supplied management evidence at startup, including on
restore. Derive the permitted issuer and age from the authenticated
control policy. Site signatures alone do not refresh this evidence.
Defer without current coverage. A silent site cannot renew expired
evidence. Never query per participant or case.
No node can obtain office powers by taking the ordinary path.

**Cost.** Include key control evidence, statements and closures
in the [two plans before D1](#r2-before-change) at the stages
where they will be needed. Charge one complete statement once
for its site, purpose and authority context regardless of duty
count. Charge all supplied phases, closures and exclusion
signatures separately. Count all checks in the chain and
combined plan, including skipped local activations.
Apply [NR09](#signature-budget)
to the policy dependencies.
No new allowance accompanies a new key.

This check cannot guarantee simultaneous installation. An
office can miss startup after agreeing. Keep the [old key
deadline](#r2-switch) and the independent checks at each effect.
No comparison of local copies can select a file.

Distinguish approval from selection. Missing selection withholds
admission even with valid signatures. It cannot prove the failure
of D1, authorize D2 or justify a sibling. If the approved content
is valid, complete the selection for that content and retain the
exact selected file in the chain. An alternate assembly alone
cannot displace that file or invalidate its authority.

##### One lost installation (F017) {#r2-exclusion}

When exactly one appointed site is lost **before attesting**,
the [predecessor Guardian circle for that position](../105-swarm-genesis-founding-ceremony.md#nymosium-file)
may complete the historical comparison by a separate signed
exclusion. Verify its express mandate and ordinary quorum,
the selection, authenticated loss and exclusion of that site,
and all other sites' matching statements in a single phase.
Silence, an omitted reply, or a later appointment proves none
of these. The missing site must have no known statement when
the exclusion is issued. Account for a possibly lost reply
under P105. Preserve every emerging statement and pin.
Count installations, including all duties at a lost installation.
Never replace two missing sites, combine exclusions or reduce
the threshold.

The record fixes the exact predecessor for ordinary succession.
It cannot start that file, attest the missing duties, replace a
selection or clear missing operational history. Keep that file
inactive. The successor must replace the lost site, cover every
duty and pass its own checks. Verify the earlier comparisons
before staging it. A returning key cannot restore authority.
Loss of two of four sites before they attest can halt the chain
permanently. A missing registry history can still block use
even after successful file succession.

##### Late evidence at a file position (F016) {#r2-late-evidence}

Apply this rule only to assemblies of the same approved payload
at one position. Verify signatures under their original mandates
with [authenticated historical time and status](#evidence).
A claimed date alone cannot establish past authority. Preserve
and report equivocation even by a former site or Guardian.
Exclude a proven double voter or proposer from further selection
there. Refer a suspect active key for replacement. Keep evidence
with the floor and recompute on every arrival and restore.

For each file and phase combine all matching statements, including
those in closures. Count a double signer's evidence once for each
file. Never combine phases, resolutions or positions. A verified
selection with a full set establishes the file. A valid exclusion
with the other sites' statements has the same force for the pin
and conflict check only. A proved acceptance always binds.

| Known evidence at this position | Effect on the chain |
| --- | --- |
| Neither file established | Withhold use. Missing evidence defers. An open dispute or conflicting closures block recovery until the [P105 procedure](../105-swarm-genesis-founding-ceremony.md#nymosium-file) establishes a file. A possible quorum cannot authorize use. Require the applicable proof on restore too. |
| Only X established | Keep X. Retain a second proposal, vote, competing selection, partial Y support or conflicting closure as evidence. None alone reopens X or requires fresh statements. Any reconciliation must preserve X. Verify new evidence even after settlement. |
| X established and a full rival set or proved acceptance of Y | Suspend the chain and dependent use in either arrival order, even after reconciliation or startup. Two different accepted pins have no recovery in r2. |

Reject incompatible resolutions. An isolated contrary signature
cannot clear a prior pin or grant new powers. Keep independent
suspension for different approved payloads and EC03 for grants.

#### Grants ordered before the switch {#r2-staged}

Apply the two authority checks in [P015-012](../015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#grants)
to the **same immutable decision**. Keep the grant's original
policy revision, predecessor, signer, bytes and digest. The new
issuance target has its own revision. Equality of those revision
numbers is neither required nor sufficient.

1. Establish the signer's power under the target then in force.
   Prove the order and time of the entry, including its position
   before retirement. Delivery time and a date supplied by the
   signer alone cannot establish that fact.
2. Verify present authority to adopt the grant under the successor.
   Require the same logical authority, P, ordinal, interval and
   predecessor, with the **entire** set of tuples and bounds
   authorized by the new target. Require the exact entry in the
   transferred order, the current successor cut and every
   applicable stop. A new cut cannot cure a bad signature.

Before approving a switch, compare all decisions already ordered
for affected epochs against the proposed target. Withhold approval
on a mismatch or incomplete history. Use the authenticated head
available for review. Require no future cut for this comparison.
Recheck any intervening entries at handover and at use, including
after a restart. An incompatibility found after the
decision became binding cannot postpone retirement. Refuse use of
that grant for its whole epoch, even for a common tuple. Never trim
or reissue it. Its ordinal stays occupied. Keep signed skips and
stops effective. Missing evidence defers and a fork suspends the
affected scope under P015. A compatible grant can work at the first
new cut without re-signing the grant. All other use checks still apply.

#### Recovery after a binding change {#r2-recovery}

Call the signed change D1, the outgoing key K1 and the intended
successor key K2 in this comparison. Once D1 binds, K1 ends at
the original boundary even if the successor fails G4 or G5.
Distinguish a refused draft **without** D1, which creates no
such obligation. Determine the pack history independently of the
local startup record, including at first import and after restore.

| Proved state | Only admissible path |
| --- | --- |
| The exact pins in D1 preclude any admissible successor under D1 | Retain the actual predecessor. Require a later joint decision D2 under the same amendment authority. Bind the exact digest of D1, that predecessor, the corrected pins, a fresh key K3 and a later aligned boundary. Repeat the other [switch checks](#r2-switch) including the original retirement deadline. Rebuild and authorize the corrected successor from the predecessor. |
| A valid, approved successor exists, even if only an offline office holds it | Follow [ordinary succession](#transitions) from the [selected assembly](#r2-file) of that successor. Wait for its proof if necessary. Include it in the authenticated chain. Advance each changed target from its actual revision. Check the current predecessor's amendment powers and require fresh pack approval. Never issue a sibling from the old predecessor. Preserve acts already authorized under the intermediate pack. |
| Neither case is proved, or the accepted history is disputed | Withhold new authority. A local refusal, a missing file or lack of a startup receipt cannot establish the first case. Two competing decisions without an authorized replacement link suspend the affected scope. |

On the first path prove that **every** pack under D1 must fail.
Before signing D2 and again at admission, verify D1 under the
predecessor and reproduce the failure offline. In J, A1 and A2
authenticate the exact pins in D1. Supply the original canonical
targets and their dependencies with D1 and D2. Each verifier
recomputes the digests and applies the [shared validator](#validation)
under the same mandatory rules for that transition. No separate
authority certifies a refusal.

For example, if D1 pins an M/2 that still names S/1, the
[fixed-mode rule](#transitions) excludes that transition even
with a complete Guardian quorum. Correcting M/2 would change a
pin in D1. A bad copy of M/2 under a valid pin proves nothing
about the original. Nor does a defect confined to an enclosing
pack that could be rebuilt under the same D1. Preserve the normal
failure order at each stage. A refusal code alone cannot prove
the contradiction. Withhold D2 on disagreement or any evidence
of a competing accepted history. The recovery tests inject an
already binding defective D1 to exercise this failure path.

If the content can pass, the prior approval procedure would
have to prove both absence of valid approval and irreversible
closure of all approval paths, including detached material and
recovery. [P076-044](../076-federation-identity-and-network-selector.md#guardian-root-signing-policy)
provides no such negative proof. Withhold D2 in this case.
Missing signatures, statements of refusal, stale evidence,
local clock bounds and lack of reader support cannot close D1.
If the successor is valid and approved, follow it even when the
local verifier must wait for fresh evidence. A valid approved
intermediate with a missing site statement still bars a sibling
and D2. Require the complete historical comparison under
[F017](#r2-exclusion) before activating any successor through it.

In J, A1 and A2 sign the same replacement statement
under the original full J1. Recheck their mandates and the
complete decision chain. A repeat of the same decision is
idempotent. A later date alone resolves no conflict. D2 cannot
repair a fork in accepted packs or authorize the new pack by
itself. No standalone cancellation can extend or revive K1.
A previously approved pack with disputed validity requires
resolution before choosing a path.

On both paths to K3 verify the [history of K1 and K2](#r2-order-proof).
Admit K3 only through the authorized successor target at verified
startup. Preserve every actual K2 entry and enforce the end of
its last usable cut. Once replaced, K2 cannot return. A copy
holding the earlier target must be unable to issue on a K3 cut.
If the approved K2 mandate remains current, a late first start
or a return under that mandate needs no replacement pack.
Neither route revives a retired, discarded or expired key.
Keep existing remedies, orders, consumption and deletion deadlines.

#### Proving the order across an interruption {#r2-order-proof}

Apply these checks on handover, late activation and every
return to service under r2. The grant authority and both offices
verify one continuation from the prior floor through all heads
to an independently current P015 checkpoint, including stops.
Use evidence for the same scope and the actual signing history.

| Key in that history | Required evidence before relying on the recovered order |
| --- | --- |
| Each earlier key that could sign | Disable every signing path, including disconnected replicas, backups and recovery. Account for all outstanding commands and signed decisions, including undelivered ones. Only then independently confirm the terminal position and digest for that key using retirement evidence and the P015 checkpoint. Require no new signature from the retired key. |
| Earlier key proved never to have had access | Prove exclusion across all signing paths, including on restore. This suffices in place of a terminal head for that key. Missing startup receipts or signatures cannot establish exclusion. |
| Current key returning under the same live mandate | Prove the three [return conditions](#r2-return) together. Preserve its own history up to resumption. Do not retire this key merely to prove its past. |

Settle commands under the issuing key's original rules before
closing it. Preserve K1 decisions and require its full terminal
proof. For r2 use [confirmed entries and closures](#r2-command).
A local first start can follow activation elsewhere. Prove the
current key had no earlier signing access or apply the return
checks to its full history. Verify signing authority at each entry.

A cut opens its interval. Neither the last cut nor two matching
local copies prove absence of a later entry. Defer without signing
if a suffix, a possible writer or the outcome of an earlier command
is uncertain. Rotation cannot supply missing history. A genuine
decision outside a proved complete prefix for its position
contradicts the evidence. Suspend the affected scope and
dependent successors. Apply the [pack recovery rules](#r2-recovery)
to disputed pins.

##### Signing and recovering one command {#r2-command}

**F009 · Decision boundary for r2.** For grants, skips and
administrative stops signed under r2, a decision exists at the
independently confirmed durable append of the exact signed entry
to the [P015 order](../015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#grants).
This replaces the F-03 test for whether a signature was ever
computed. Keep K1 and decisions staged under r1 on their original
rules. No change to certificate signing, holder withdrawal,
pack selection or the P015 cut schedule.

**Alpha registry.** The eligibility office runs the independent
P015 order with a dedicated confirmation key. It must have no
control over the grant signing key. The grant signer must have
no control over confirmation. Check administrators, backups,
recovery and emergency access in both directions. Where eligibility
cannot meet this separation, appoint a separate independent
operator for the registry. Key separation alone is insufficient.
Preserve [P112's office exclusions](../112-nymosium.md#independence)
in either arrangement. The registry mandate covers order and
time only. It confers no power to grant, skip or stop.

Pin the operator, key, purpose, scope, term, reporting route and
succession in the issuance policy. In J verify the appointment
before D1 and again at admission. Without a compliant appointment
withhold the transition. On loss of separation defer further
writes and dependent use. Change operators only by authorized
succession with the old writer fenced and its complete history
verified. Keep one exclusive order that cannot be rolled back
across either front, a key change or restore. Prove the actual
separation and recovery in service.

**Issuer copy.** The issuer retains its own durable copy of the
administrative order, shared by its two fronts. Compare against
independently verified registry evidence on updates, at each
required cut and on restore. Report every mismatch, including
a gap or rollback, to the registry and grant authority over the
pinned management route. Alert both offices. Defer on incomplete
history and suspend on authenticated conflict as below. Neither
a report nor this copy can confirm an entry, repair a fork or
replace the registry.

**Registry outage (F012).** No new grant, skip, stop or closure
can commit without the registry. A fresh cut over an unchanged
order can still open on schedule during uninterrupted signing
service. Use the last independent checkpoint and its proofs only
when the grant authority can establish an unbroken continuation
through the cut under the same exclusive writer. Every possible
write must pass its durable reservation barrier **before** it
can reach the registry. Serialize that barrier with the cut.
Bind the last independently verified head to the corresponding
reservation history with all earlier operations settled. Require
no later reservation, unresolved stop or change of writer through
the snapshot. Account for all paths including failover. Silence
and matching copies cannot establish this.

Sign the new cut with that head. Both offices verify the current
cut against the independent evidence and their floors. The issuer
also checks its copy. No new registry reply is needed for an
unchanged entry. On any gap withhold the cut. A returning signer
or restored registry still needs [independent recovery](#r2-return).
Reconcile the registry before resuming writes. A stop obligation
arising during the outage must reach the barrier and hold the next
affected cut even if reservation cannot finish. If stop coverage
cannot be established, miss the cut. Other duties of a failed
office do not transfer.

**Evidence.** Keep this order independent of participant demand.

Bind the command ID, P, kind, position, exact signed entry
digest, previous heads, signing mandate and bounded append time
to that history. Require independently verifiable inclusion at
that position. Preserve the proof separately from the grant,
the two predecessor links and the cut. Neither the grant signer
alone nor its next cut can supply it. Every recipient checks
the proof, including both offices, first contact, handover and
restore. Keep command IDs out of participant records and public
diagnostics. Admit only administrative data in the registry,
copy and reports. No case, exact participant use, reservation,
redemption, source or quota history. Fetch no proof per act.
Keep administrative history available for the dependent chain
without extending any private retention deadline.

**Write and recovery.**

1. Under the exclusive writer durably reserve the ID, exact
   input, mandate, position and prior heads. Exclude competing
   writes. Check the power and time at signing and append. For
   a grant require the whole possible interval through confirmed
   append strictly before its epoch end. Budget the operation
   through confirmation before the next scheduled cut. Defer a
   discretionary start that cannot fit. Never delay protection
   to save a cut.
2. Sign once. Conditionally commit the signed entry in the
   independent order only while that ID is open, its position
   free, its heads unchanged and its mandate still valid.
   Serialize append, closure, handover and cut snapshots. Keep
   the pending write private to the signer and registry. Commit
   enough to recover the exact signed entry and its confirmation
   as one result before releasing either to any reader, replica
   or caller. Recovery may retrieve evidence later. It cannot
   create a timely append retrospectively.
3. On retry refuse a change of input. Recover a confirmed entry
   exactly once even if the reply was lost. Never sign again
   under that ID. A signature alone cannot establish a decision.
   Withhold use without the proof. Missing proof at a reader
   cannot establish absence in the order. Check for conflict
   even when this authorization check fails.
4. To settle without a decision the exclusive registry writer
   establishes the complete current history from the independent
   floor and fences every stale completion path. It atomically
   rechecks absence and permanently closes that ID against any
   append in the same independent order. Preserve proof of closure
   for retry and restore. This needs no retired key signature.
   If append won, recover it instead. Closing an ID changes
   neither decision head nor ordinal. It permits a **new ID**
   only under current time, authority and order checks.
   Non-delivery, a timeout or a local empty log cannot close it.

If either outcome is uncertain, defer dependent cuts, decisions
and use, including after rotation. A successor can verify the
prior outcome but cannot append on behalf of the retired key.
**Conflict takes precedence over missing confirmation.** Under
[EC03](../015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#grant-orders)
an authentic signed contradiction suspends the disputed scope
and its dependent successors **with or without** confirmation.
Compare the signed decision at the disputed position, including
authority, scope, kind, terms and both links. Suspend on conflicting
content, including a G2 against a confirmed skip or a fork from an
old head. This test needs no attribution to a command ID.

**Matching copy (F011).** When A closed and B committed the same
decision, keep only B and its exact bytes, proof and digest. Even
proof of a separate release from A cannot turn identical terms
and links into a fork. Report and investigate that release as a
signing failure. A different signature never inherits B's inclusion
proof. A second delivery of B never installs it twice. Keep ID
closure and incident evidence outside G, U and participant records.

**Grant copy before confirmation.** Closing A settles that ID.
An empty position in a prefix before the grant epoch ends proves
no conflict with a later timely B. On an escaped copy defer use
of the disputed right. Report the incident immediately. Neither
use the copy nor skip over it. Allow a fresh ID for the same
decision only through the ordinary signing and confirmation checks.
Never reopen A. A confirmed match ends this deferral in either
arrival order. Require a covering cut for use. An authentic
contradiction of content or order suspends immediately, even
before epoch end. A match cannot clear a separate suspension.

With an escaped grant from closed A, suspend for an empty position
only once the whole epoch has elapsed and the complete order
excludes any timely append, including outstanding commands. Check
that evidence before a late skip. Uncertain time or an incomplete
suffix still defers. No suspension follows from private computation
alone. A timely B recovered after expiry keeps its place without
reviving the grant. These rules do not relax any stop obligation.
Use only independently covered uncontested earlier authority,
including all applicable stops. An invalid signature alone cannot
displace that authority. A missing proof without contradiction
defers. Loss of the independent history can halt service forever.

**Pending stop.** Closing a failed command ID leaves the
authenticated obligation to stop intact across handover and
restore. Withhold affected cuts until a replacement stop is
confirmed under a fresh ID or the competent authority verifiably
withdraws the still uncommitted request under existing powers.
Assume no withdrawal power by default. Allow settlement and a
mandated stop on the recovered order without the cut they are
holding back. Never reopen an ordered stop. The next timely
cut must cover it. Neither this hold nor a missing cut extends
the last cut or any other deadline.

##### Return under the same key {#r2-return}

Before the first resumed signature verify all three conditions
for the current key, including K2 after an ordinary outage.

1. **Intact order.** Reconcile the entire signing history since
   activation against the independent checkpoint and its verified
   continuation. Preserve staged entries, stops and consumed rights.
2. **Exclusive writer.** Prove that every path to a signature
   used the one durable order and still must do so. Fence stale
   processes and copies at signing, even on a disconnected front
   or after restore. A lock on the restored database alone cannot
   establish this. Keep exclusion in force through each append.
3. **Pending commands.** For each [command in flight](#r2-command) recover
   its confirmed entry or prove its permanent closure in the
   complete order. Preserve unresolved stop obligations.

If any condition is unproved, defer. A valid return needs no
rotation. If the mandate expires or exclusive control cannot
continue, require an authorized successor and proof of the
prior key's end. Keep the original term on a return.

##### Resuming on schedule {#r2-resume}

Resume prospectively on the unchanged P015 schedule. Distinguish
two checks at a late start, a return or a change of key.

1. **Opening cut.** Require an independently current checkpoint
   continuing the prior floor. During a registry outage apply
   the [unchanged order check](#r2-command) only if the signer
   remained in service. On recovery verify the complete order
   through the gap, including stops. The opening cut attests
   that order even if the last epoch has no decision.
   Never sign missed cuts later. Apply this rule to continuous
   service too. If the signer cannot establish the complete prefix
   at the scheduled instant, miss that cut. Later verification of
   an authentic timely cut can allow its use within its interval.
   It cannot create a cut or backdate an effect. If resolution
   comes after a missed cut, wait for the next complete opening
   cut before ordering a successor grant or late skip.
2. **Use.** Both offices also require the complete chain through
   the selected epoch at the current cut. Each intervening ordinal
   needs its original grant or explicit signed skip. Defer on a
   missing link. Apply all stops and [grant checks](#r2-staged).
   No window extension or new allowance compensates for the gap.

#### Closing an elapsed epoch {#r2-late-skip}

Apply this rule from the first epoch under r2. On migration
that epoch starts at the binding end of K1's authority under D1
(86400 in the fixture), even if D2 or a late startup delays
service until 172800. Earlier epochs remain under r1. For a new
federation starting under r2, begin with its first epoch.

After verified startup and the current [opening cut](#r2-resume),
serialize each command in the [P015 order](../015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#grants).
Only the current key may sign a late skip. Recheck these three
conditions under the exclusive writer through append, regardless
of why the decision is missing.

1. **Time.** The whole epoch has elapsed even at the earliest
   possible signing time. Defer a late skip if clock bounds
   straddle the end. Only ordinary authority can decide to skip
   a current or future epoch. Recheck the applicable power at
   signing even for a queued command.
2. **Order.** This is the next undecided ordinal. Prove the
   complete order from the independent floor, including stops
   and commands since the cut. Before **each** late skip settle
   all prior [commands in flight](#r2-command), even during
   uninterrupted service.
   Recover each confirmed entry or prove permanent closure
   of its ID. An unknown outcome defers signing. An unchanged
   cut alone cannot establish an empty ordinal. Check for
   [contradictory signed evidence](#r2-command) even after all
   command IDs have been settled.
3. **Power.** The admitted target of `nym/issuance-policy-ref`
   designating the current key must explicitly grant late skip
   power to the same P015 authority for this scope. Check K2
   against its own target and K3 against its own. Refuse a late
   skip without that power. Succession, D1, D2 and startup cannot
   confer it.

No evidence of an outage is required. On handover, late activation
or return retain the [full continuity checks](#r2-order-proof),
including [same-key return](#r2-return) after failover. Reconcile
contrary evidence held by either office without exchanging
private reservation records.

**Existing decisions.** Verify the authority at signing.
A recorded grant or skip occupies the ordinal even if undelivered.
Verify r2 confirmation or the original r1 evidence.
A stopped, expired or unusable grant still counts as a decision.
Refuse replacement. Only a new late skip requires late skip power.

**New grants.** At or after an epoch's exclusive end refuse a
new grant for that epoch without occupying the ordinal. Recheck
before signing even if the request arrived earlier. If clock
bounds straddle the end, defer both the grant and the late skip.
Late delivery of a decision recorded in time leaves it intact.

**Append.** Bind the preceding epoch decision and the current
administrative head separately. Start from the independent
initial pin for the first ordinal. Include any intervening stop
in the administrative head.
Persist before release. Repeat in order with one signed skip per
proved empty, elapsed epoch. A skip grants no past use, status,
credit or remedy extension.

The next grant may follow the durable skip in the same tick.
Its predecessor is that skip. Neither entry takes effect until
the next scheduled cut covering it. Require a current cut
covering both for fresh use. Replay of the same entry changes
nothing. On restore recover the independent floor and all
subsequent entries before appending. Two authentic decisions for
one ordinal suspend it and its dependent successors in either
arrival order.

### Acceptance extensions for r2 {#r2-tests}

Keep the original [NR01–NR11](#acceptance) unchanged as controls.
In these extensions a recorded decision includes the [proof](#r2-command)
required by its original profile. Test bare signatures separately.
A successor startup includes the [digest comparison](#r2-file)
at each r2 step. Unless a case removes evidence, supply each
intermediate set even in failed-start and recovery controls.
In split-start and lost-update controls both sites stage the
step and compare before one misses activation. Separately omit
the comparison and withhold startup at every site.
Run the same cases under the r2 selection with the substitutions
below. Record each result by design revision, NR case and stage.
Compare equivalent stages and surviving predecessor
authority. For the upgrade fixture use a common epoch boundary at
t0 + 24 h with approval in advance and both old and new proofs
otherwise valid. At t0 + 86399 s retain only r1 authority.
Refuse early use of r2. At t0 + 86400 s and +86401 s require r2
and verified startup for new issuance. Test the profile check
independently of the remaining release time.
With uncertain order neither profile can issue until resolved.

#### Migration controls {#r2-migration-tests}

Use seconds from t0 and g = 300. Hold the same unexpired r1
pack at one office in two histories. Run each with uninterrupted
service, first contact with only the old chain and a restored
copy. Test locally complete r1 history with an omitted successor
separately from a missing link in a supplied chain.

| Case | Expected results |
| --- | --- |
| NR02/11 · No approved switch | With the old key still authorized, a valid next grant and cut 86400 permit r1 at 86400 and 86401. A rejected proposal changes nothing. Withhold the cut and defer in both seconds. |
| NR02/11 · Approved switch, update lost | Cut 86100 is valid at 86399 and expires at 86400. Defer at 86400 and 86401 even on first contact. The new key alone cannot extend r1. Refuse a supplied chain missing a predecessor. With clock bounds `[86399, 86400]` defer. |
| NR02/10 · Staged G2 | Order G2 under target 1 at 80000. Transfer its exact entry. With verified startup, matching target 2, K2 cut 86400 covering G2 and all use guards satisfied, permit r2 use at 86400 and 86401. The unchanged r1 office defers. Separately withhold G2 until 86410. Defer until delivery and allow only a fresh use after verification. |
| NR02/04 · Excess scope | Add one otherwise valid tuple outside target 2. Withhold approval if already ordered at review. Separately order the broader G2 after D1 but before retirement. Under target 2 refuse even a shared tuple through 172799. Reject a trimmed copy. A second authentic G2 is a fork. In the single-grant case preserve its entry for G3. |
| NR02/10 · Current successor | Verify startup and the new cut at 86400. Check r2 authority at 86400 and 86401 separately from grant availability. In the [late grant case](../015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#grant-orders) order G2 at 86405 and deliver at 86410. Defer through 86699. With a fresh proved allowance and other guards satisfied, permit a new use under cut 86700. Late startup cannot fill the gap. |
| NR04/10 · Substitution | Omit the decision, change the predecessor, scope, boundary or either view digest, or substitute a new signing key under r1. Reject the missing or mismatched basis. Withhold migration if an old route can still sign or issue after the boundary. A proved competing cut suspends the scope. |
| NR02/10 · Retired signer | In a separate run prove that the old key signed G2 at 86405. Even with inclusion in the new cut at 86700 refuse G2. Continued signing contradicts the required retirement. Suspend the affected scope. Delivery at 86410 alone cannot establish signing time. An invalid signature alone cannot displace a valid head. |
| NR07 · J1 | Run [both approvals and their omission controls](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#j1-view-change). Verify the same full J1 under M/1 and M/2 in the positive test. Missing statement gives `missing-proof`. Substituting different J1 bytes under M/1 gives `digest-mismatch`. With all pins correct, one signature, a narrower J1 in M/1 or a wider grant first presented for M/2 fails `adoption`. |
| NR08/11 · Late startup | Start the grant authority on time. Order G2 under the new key at 86405. At 86700 supply G2 and the new cut to the restarting office. With a proved continuous binding at 86400 and current unused allowance, allow a ticket subject to the other checks. With only a new enrollment at 86700, defer first credit to 172800 at the earliest. Never reconstruct q from the old profile. |
| NR08/11 · Late participant approval | Repeat late startup with a lawful binding from before 86400 that remains active throughout. Eligibility verifies opening and the current total privately. Withhold a ticket at 86700. After notice and participant approval of r4 at 86701, allow a fresh request at 86702 against that same total. With a gap in binding wait until at least 172800. With only the total unproved defer pending proof. Approval cannot create a balance. Apply [IQ02](../015-nym-certificates-and-renewal-baseline/issuance-quota-and-capacity.md#credit-tests). |
| NR10/11 · Split offices | Upgrade only eligibility, then only the issuer. The stale side cannot issue a ticket, consume or sign as applicable. Never complete a new issue. Repeat with one stale front, a lost reply and restored signer. No double charge or automatic refund. Preserve remedies. |
| NR09 · Budget | Isolate the direct plan. Count one decision object and all dependencies under the [signature budget](#signature-budget). With two required composite signatures of two components each in one authority context, 252 other checks give 256 and 253 give 257. Only the former fits. With the same single decision object, 255 other objects fit and 256 exceed the bound. Expect `over-budget` at either 257th unit. Passing this check alone cannot authorize D1. Charge repeated contexts, bytes, key retirement and chain proofs separately as applicable. Measure recurring service cuts outside offline admission. |

#### Switch preconditions and file selection {#r2-boundary-tests}

Use the migration clock and hold all other guards valid. Compare
the prospective decision with the actual admission separately.
Keep the r1 tests and the raw NR01 readers unchanged.

| Case | Expected results |
| --- | --- |
| NR02/04 · Two policies | At 79000 give P a proved G1 and Q a complete order with no decision for 1 under K1. Withhold D1 for the common scope. Fill Q with an authorized ordinary skip at 79001 and repeat with cut 79200. Permit D1 with both proofs. Separately omit Q's suffix proof and defer. A stopped G1 still fills its position. |
| NR02/11 · Scope race | Add Q with that gap before the D1 write and withhold D1. Reverse the order and withhold Q's addition, including after restore. A genuinely new order starting at 86400 needs no r1 decision. With a missing old position discovered after binding, retain retirement and defer that chain as in [the first covered epoch](#r2-empty-tests). |
| NR09 · Two plans | In one authority context charge four component checks per decision. With 248 other checks the direct and recovery plans cost 252 and 256. Permit D1. With 249 or 250 they cost 253/257 or 254/258. Expect `over-budget` before signing D1 even though the direct path fits. No retirement follows from the refused proposal. Repeat at 254 and 255 other objects with one versus two decision objects. |
| NR09/10 · Other limits | Keep the direct path within bounds. For each remaining limit separately place the correction at the bound, then one unit over. Permit only the former. Omit a required upper bound and defer. After binding D1 inject a repair over budget. Refuse it without restoring K1. A fitting D2 needs no third plan. |
| NR02/04 · Same payload | Keep the ordinary Guardian rule, roster and assignments unchanged at three of five. Assemble one approved payload with ABC and ABD. Verify both quorums and distinct raw digests. Select ABC. Give one office ABC and the other only ABD. Stage only ABC and refuse ABD even with identical target pins. Supply ABC to both, then allow startup under the other guards. Repeat with ABD selected in a separate history. |
| NR04/11 · Missing choice | With no selection proof admit neither assembly. Missing selection alone cannot authorize D2. Lose the reply after selecting ABC and recover the same file. Refuse ABD or a higher version at that position. Separately supply two distinct admissible, approved payloads from that predecessor and suspend. |
| NR02/11 · Installation basis | Omit the independent mandate or recovery basis and defer before D1. Repeat with only J1 or only the incoming circle. Supply D11 without the chain or local operator acceptance and withhold r2 authority. Refuse a contrary choice. Distinguish partial support from another complete set under [F016](#r2-late-evidence). |
| NR02/10/11 · Continuation | Restore one office from before selection and start another with no local history. Both must verify the same choice. With ABC selected, refuse a fully signed next pack linking ABD. Require the exact ABC link and the selection and complete comparison at both positions. No receipt transfers between files. Compare CLI and loader. Never advance on an alternate file, replay an effect or grant credit on retry. |

##### Guardian selection controls · F008 {#r2-choice-tests}

Use [the P105 rounds](../105-swarm-genesis-founding-ceremony.md#nymosium-file).
A through E form the predecessor roster in that order. Write X
for the file assembled with ABC, Y for ABD. Both pass pack
approval. Voter lists below refer to selection unless marked as
exclusion signatures. Use the same threshold of three with a
separate signing purpose for exclusion. Run each row independently.
Unless stated otherwise, start conflict and reconciliation
trials with no established set. Repeat late evidence controls
at first contact, after startup and on restore. For former keys
supply valid historical evidence and deliver it late. Separately
supply only a claimed signing date and reject that proof.

| Case and votes | Required outcome |
| --- | --- |
| NR02/07 · Authority | Give X only its pack signatures. No selection. Supply votes by CDE for X in round 1 under the predecessor mandate. Accept X alone. Reject copied pack signatures, a different domain, a replaced roster and two votes from one seat counted twice. Separately use a valid founding quorum of two of three with ordinary three of three. Two selection votes still fail. |
| NR02/04/11 · Site map | In J appoint the grant authority, eligibility with the registry on one installation, and fronts L and R. Require four distinct site keys for five duties. Repeat with the registry on a separate installation and require five keys, even under the same operator. Drop a duty, assign it twice, duplicate a key or reuse a service key. Refuse each map before D1. Withhold D1 if possession is unproved. Reject a local override of a pinned key. |
| NR02/04/11 · Purposes | Before activation verify one staging signature covering both duties at eligibility. Omit the registry duty, substitute another site, K1, K2, a registry key or a ticket key. Refuse each. Swap staging and closure signatures in either direction and refuse. Verify a proper closure under the original site key. Reject a grant or cut signed with that key. Restore after a key change and refuse a second choice for the same site and phase. |
| NR02/11 · Lost proposer | Lose A after D1 before any vote. B opens round 2 with empty promises from BCD. Select Y on three round-2 votes. Refuse a delayed round-1 vote by C. Keep the original retirement date. Without three promises wait. |
| NR02/04 · Split preferences | Let AB prefer X, CD prefer Y and E prefer a third approved assembly. Allow only A's X proposal in round 1. Count only votes for X. Two in round 1 and one in round 2 cannot select. With votes AB for X, promises BCD carry X into round 2. B must propose X. Without any quorum of votes the successor cannot start. |
| NR04/11 · Hidden choice | Have ABC vote X in round 1 and lose the reply. Round 2 promises CDE must carry X through C. D and E alone cannot choose Y. Restore C without its vote record. Exclude C until recovered. With only DE available defer. Recover C and select X again with CDE. Expect one transition. |
| NR04 · Bad assembly | Inject a purported choice whose exact file violates a mandatory rule, proved by its pinned bytes. Ignore it with proof and select a valid repair under D1 in a higher round. Substitute missing evidence, a damaged copy or later expiry for that proof and forbid replacement. |
| NR04/11 · Equivocation | Give A two signed proposals in one round. Require closure by all remaining seats, exclude A and keep threshold three. With one closure missing wait. With all four and proof of no possible selection, open round 2 under B. Separately select X by ABC in round 1. In round 2 let C falsely promise no vote to B alongside truthful D and E. Inject a selection of Y by CDE. With neither comparison complete, suspend in both orders. With X complete and no other acceptance, keep X as in Partial rival. Do not rely on intersection alone. |
| NR04/11 · Hidden vote | A proposes X and Y in round 1 and withholds its vote. Collect all four other closures. BC voted X, DE abstained. Repeat with D voting Y. In both runs only X could have reached three. No proof of selection yet. Require X even with promises BDE. Refuse Y. Lose B before voting and carry X in round 3. Let CDE select X. Reveal A's vote for X or Y late, once before and once after recovery. An earlier quorum for X selects the same file. One extra vote for Y never suffices. |
| NR04/11 · Two possibilities | Instead let BC vote X and DE vote Y. Neither quorum is proved. Either is possible. Exclude A. Omit one seat or site closure and stay suspended. Verify the site closures under the common approved target without a selection. With complete fencing, no prior pin and no staging statements allow B in round 2 to propose X. Let BCD select X. Reveal A's vote for Y, completing the old ADE proof. Preserve X even on restore. Repeat with that vote known before reconciliation and the same closed histories. Require the same record and result. |
| NR04/11 · One pin in the split | Give one site an accepted Y with ADE proof and a complete Y comparison. Require Y throughout reconciliation and forbid X even if ABC proof appears later. With another site already on X stay suspended. A concealed acceptance of X contradicting the signed floor also suspends on discovery. |
| NR02/04/11 · Outside node | In the split deliver ADE for Y to all designated sites before discovery. Each attests Y. No site starts. Give an ordinary node the complete set with no known dispute. Let it start offline on Y. Every site then closes with no pin and its Y statement. Only Y can survive. Repeat with the node still offline and with the last reply lost. Same outcome. After resolution on Y accept the original complete Y set without a new one. Reject a mixture of phases. |
| NR04/10/11 · Last statement | Race the last Y statement against site closure. If the statement wins, recover it on restore and require Y. With no statement there, all sites closed, no exclusion and no accepted pin, permit X by ordinary quorum under the common record. A late retry cannot complete the old set. Missing proof keeps suspension. A genuine last statement contradicting the closure completes the competing Y set. Preserve Y if X is still incomplete and has no accepted pin. With X established, suspend even after X starts. |
| NR02/04/11 · One per phase | With only part of the Y set issued, retry at a signing site in a higher round and after restore. Replay Y once, refuse X. After valid reconciliation on X allow a new statement for X and require the complete new set to start. Refuse a second digest in that phase too. Separately inject two authentic first-phase statements by one site before either file has a full set. Hold use in either order. Count that site once for X and once for Y when testing each set. Never permit a second write. |
| NR02/04/11 · Fresh installation | Give a new node the old ADE selection of Y and all but the last Y statement. Defer. A missing reply proves no absence. Supply the resolution for X with all closures proving no pin and no last Y statement, then the X selection and full post-resolution comparison. With all startup checks satisfied admit X alone. Repeat from a stale backup. |
| NR02/04/11 · Contradicted closure | Repeat with an authentic last Y statement from the first phase despite the signed closure denying it. The complete Y set counts as acceptance. Deliver the complete Y proof and the purported resolution with the full second X set in both orders. Suspend once both sets are known, even after X started. A resolution alone without a complete X cannot displace established Y. Neither a fresh comparison nor restore permits use. In the control with truthful closures reporting the full Y set, only Y can survive as in Outside node. |
| NR02/10/11 · Silent front | Supply the verified chain, selection of X and complete first set to a new ordinary node. One front is silent and its separate evidence of no dispute has expired. Keep every other check valid. Start offline on X without a query. An office or designated site lacking current coverage defers. Remove one statement and both defer. With no full set and an open dispute, withhold use even after restore. Supply the original full X set and no competing acceptance. Preserve X. After resolution on X repeat offline with the first set alone. In a separate history with no full first set require the full second set. No office rights follow. |
| NR02/04/11 · Partial rival | Select X and supply its four-site set. Separately inject a second proposal, a double vote by an old Guardian, an otherwise valid Y selection or a Y statement by the former front L for that position. Keep X usable. Preserve and report each conflict. Require no fresh replies from former sites. Present one Y statement first with X incomplete and no open dispute. Defer until X is complete, then allow X. Repeat with three Y statements. They still cannot displace X. On the fourth suspend, even without a startup report. Repeat with a proved Y acceptance instead of the fourth statement. |
| NR04/10/11 · Late evidence | Resolve on X with two first-phase Y statements in the closures and no accepted pin. Supply X's full second set. Add a third authentic old Y statement despite its site's contrary closure. Report it and keep X. Try to fill the gap with a statement bound to a different phase. Reject the substitution. Supply the fourth first-phase Y statement. Suspend X and its successors. Reverse the two late first-phase arrivals and restore between them. Require the same result. With X established and Y incomplete, present two incompatible closures. Retain and report both without reopening X. If their statements complete Y, suspend. |
| NR04/11 · Reconciliation | In the false-promise conflict between ABC for X and CDE for Y, account for both branches and exclude C. With all floors proved and only X accepted, allow only X with three remaining votes in the recovery round. Separately with no established file and one unknown office history wait. With all closures proving no pin and no complete comparison, allow either valid assembly by the same procedure. With both X and Y accepted stay suspended, even with unanimous votes or D2. |
| NR04/11 · Common record | For ABC on X and CDE on Y above, exclude C. Give AB and DE the same complete signed closures and floor statements in opposite orders. Require one identical record, even on restore. Omit one required closure or supply two conflicting closures from one site. Neither half may bind or vote on that basis. Repeat with X already established. Preserve X and report the conflict. Do not construct a second record. Replaying a closure under a later proposer cannot change the fence. |
| NR04/11 · Interrupted reconciliation | Use the two choices above with only X accepted. Exclude C. Skip round 3. In round 4 D collects promises ABD. D's old Y vote is evidence only. Require X and reject a Y proposal. Let ABD choose X and lose the reply. In round 5 E collects promises BDE. Require X through B and D. Repeat with no accepted pin and X chosen in round 4. Refuse a fresh choice of Y in round 5. A changed or missing reconciliation record keeps the suspension. |
| NR02/10/11 · Before startup | Compare X at both offices, both fronts, the grant authority and the registry. Repeat with a separate registry operator. Omit one result and defer. Give a front Y instead of the selected X and block startup before it attests. Restore that front with its current floor. Have it verify and attest X, then assemble the full comparison. Start on X only. A second urgent change must link X, even before anyone uses it. No restart can postpone K1 retirement. |
| NR02/11 · Lost front | X and Y replace L by M. Prove L excluded and all required history intact. Verify M under the incoming key. Start with the full incoming set without L. Substitute L's signature for M's and refuse. Omit the exclusion proof and defer. Separately, in the split require M's closure. Reconcile without L's closure even on the first change from r1. Give L a known Y pin supported by the full incoming Y set. Only Y can survive. Repeat for a disputed position where L was still appointed. Removing L later cannot replace its closure with M's. With no established file and no proved loss, wait for L. |
| NR02/04/10/11 · Intermediate step | Select X with L. Let Z link X and replace L with M. Prove L excluded at Z. No node has started on X. With three of four X statements and L's missing, withhold staging of Z. Separately present a complete Z with the same gap in the supplied history. Defer Z at signed import, first startup and restore without moving the floor. M cannot fill the gap. Separately, with L never having signed X, inject the split and let all closures prove nonacceptance. Allow reconciliation on Y without knowledge of Z. Reject Z's link. L's silence alone cannot justify an exclusion. |
| NR02/04/10/11 · Complete history | Repeat with all X statements, including L's. Keep L offline. Start the ordinary node on Z only. A dispute over the earlier position must preserve X. With a known resolution on X retain the complete first set. Separately use a complete second set for X after an incomplete first phase and Z's first set at its own position. Never mix phases within X or replay X's effects. |
| NR02/04/10/11 · Lost site | In Intermediate step prove L lost and fenced before its statement. With three matching X statements and ordinary exclusion signatures ABC from that position, admit X as history only. Refuse startup of X. Let M assume L's duties in Z. With the full Z set and all other proofs start Z on first import and restore. Replace ABC by AB, the next circle, three selection votes, or two J1 signatures. None suffices. Reject a changed duty, lost key, phase or file digest. With two of four sites lost defer Z even with unanimous votes. |
| NR04/11 · Hidden exclusion | With X selected, reveal the three other X statements and ABC exclusion signatures only through closures. The parties know nothing of Z. Only X can survive. Repeat with BC proved, A excluded for a double proposal and its vote unknown. Only X can be carried, but no successor may rely on the exclusion until the actual third signature is proved. Reject reuse at a second position. Restore after a lost reply. Replay the same exclusion once. |
| NR04/11 · Returning site | In Lost site deliver one historical L statement for Y. Preserve it as evidence. Keep X fixed and Z usable. A post-fence signature has no authority. Repeat with a full competing Y comparison and suspend both positions. Independently inject a valid exclusion completing Y against an established X. Suspend in both orders even when only X has been activated. Keep grants and registry decisions subject to their own controls. |
| NR09 · Choice cost | Charge three dual votes as six checks in the chain and combined plan, four as eight. Count all other required proofs too. Repeat with one more check than each limit permits. Refuse before verification. Count actual policy dependencies separately in J. The isolated 248/249/250 controls above keep their other checks fixed. |
| NR09 · Site cost | For Site map use dual signatures and one authority context per site and purpose. Four sites cost eight checks per complete set including eligibility with both duties. Five sites cost ten. Add three dual selection votes for subtotals of 14 and 16 at startup. Count a second set and site closures separately when required. For four sites with four first statements, four closures and four second statements charge 24 site checks before votes and other proofs. Include the bounds in both plans before D1. Exercise each applicable limit exactly and one over. Refuse excess before verification. |
| NR09 · Two steps | For X and Z in Complete history, before any dispute, charge three dual votes and four dual site statements at each position. Expect 28 component checks before other proofs. Repeat with a separate registry site at Z only. Expect 30. A skipped activation saves no evidence. |
| NR09 · Exclusion cost | At X replace one dual statement by three dual exclusion signatures. With four sites expect 6 + 6 + 6 = 18 component checks for selection, remaining sites and exclusion. With five expect 6 + 8 + 6 = 20. Add Z separately. Four sites at each step cost 32 before loss evidence and other proofs. Refuse an overrun without omitting X. |

#### Failed switch controls {#r2-recovery-tests}

Run NR02/04/07/09–11 with D1 binding before 80000 for the switch
at 86400. Inject the defective binding for the contradictory
case, with the old positions filled and correction capacity
reserved. Select each valid successor independently after approval.
In this table let K1 sign its last cut at 86100.
For recovery to K3 prove that K2 never gains signing access,
even on restore. Run [active K2 cases](#r2-return-tests) separately.
Withhold new issuance throughout `[86400, 172800)`. Keep filing
and correction available. At 172799 neither old key can serve.
At 172800 require verified startup before the opening K3 cut.
If the cut is missing, defer until a current cut covers the use.
Repeat with one office offline, split issuer fronts and restore
from before D1. Test first import with the same predecessor.

| Case | Expected results |
| --- | --- |
| NR04/07/11 · Contradictory pins | At 80000 verify that the exact M/2 pinned by D1 still names S/1. Refuse at G4. Separately inject the same invalid content with complete Guardian approval at import and refuse it there too. In both runs reproduce the contradiction offline. A1 and A2 sign D2 for 172800 linking D1. Try signing before 86400 and separately after 86400 under the still valid amendment authority. In neither case extend K1. Accept a properly approved corrected successor from the r1 pack, with rebuilt M/2 and S/2 and issuance target 2 naming K3. Exact replay changes nothing. |
| NR04/11 · Inconclusive refusal | Instead let D1 pin valid M/2 and S/2. Supply a corrupt copy, then separately an inadmissible enclosing pack. Reject each input and withhold D2. With correct content but no quorum in hand, withhold D2 even on receipt of individual Guardian refusals. |
| NR02/11 · Refresh | With valid content and approval, supply only stale control evidence to one office. Withhold use and refuse replacement from r1. Refresh the evidence without changing the pins. Verify the intermediate step at its own time and require its ordinary successor. |
| NR04/07 · No authority | Omit the original target bytes needed to prove the contradiction, supply only one signature on D2 or change the D1 link. Withhold new authority. Two genuine but unlinked decisions, or two competing replacements of D1, suspend the disputed scope. No return to K1. |
| NR02/11 · Approved but unseen | Instead give an offline office the valid approved r2 pack. Even without startup there, reject a second successor of r1. Verify the approved pack and then its authorized successor with issuance target 3 naming K3 and unchanged M/2 if unaffected. Require both complete comparisons even without local activation of the first pack. Withhold on an omitted link or a gap without a valid F017 exclusion. K3 cannot authorize the target naming K2. |
| NR10/11 · Restore | Present an old K1 or discarded K2 signing path after restore. Withhold recovery until K1 retirement and K2 exclusion are proved. An authentic K2 cut contradicts the claimed exclusion. Suspend and reconcile actual effects. A copy with only the old pins cannot issue. |
| NR02/10 · First usable cut | In both valid histories stage G2 and G3 in order under K1 before 86400, within its powers. G2 expires unused. Repeat with a signed skip for epoch 2 and a G3 binding that skip. With verified continuity, compatible grants, timely startup and K3 cut 172800 covering G3, permit new work at 172800. Withhold proof of the intervening decision, stop coverage or the current checkpoint separately and defer. A proved effective stop of G3 refuses its use. |
| NR02/10 · Later order | Keep the proved decision for epoch 2. Order G3 under K3 at 172800 after the opening cut. Defer through 173099 and allow a fresh use under cut 173100 with all prerequisites. Never backfill 172800. |
| NR02/10 · Late skip | On each valid pack path give K3 explicit [late skip authority](#r2-late-skip). Prove the terminal K1 order ends at G1 without G2 or a skip. Cut 172800 covers the complete order but cannot authorize use. After that cut in the same tick persist a skip for epoch 2 linking G1, then G3 linking the skip. Defer through 173099. Cut 173100 covers both. Permit fresh use at 173100 with the other guards satisfied. No effect for epoch 2. |
| NR02/04/10 · Last K1 interval | Order G2 under K1 at 86200 after cut 86100, then stop G1 at 86201. Deliver neither entry to the recovering office until handover. The terminal proof must include both. Refuse a skip even though G2 expired unused. Order G3 after cut 172800 linking G2 and the stop as the respective heads. With all guards satisfied permit fresh use at 173100. A genuine G2 omitted from an attested final history suspends the affected chain. |
| NR04/11 · Incomplete proof | Remove the late skip power and refuse the command. Separately present just cut 86100, attest the end before disabling the last backup, lose the suffix on restore, leave K2 access uncertain, omit the independent checkpoint or use clock bounds `[172799, 172800]`. Defer without signing a skip or G3. A missing decision in a local copy proves nothing. |
| NR02/10/11 · Lost reply and fork | Race the same skip through both fronts and lose the reply after persistence. Order G3 once. At 173100 restore a copy from before the skip. Defer on that copy alone. Recover against the independent current checkpoint and cut 173100 covering both entries. Exact replay leaves one skip and one G3. Separately present authentic G2 and a conflicting authentic skip in both orders. Suspend epoch 2 and its dependent successors. |
| NR02/04 · Longer interruption | Move the authorized K3 boundary to 259200 and prove no decisions after G1. Refuse a single skip spanning epochs 2 and 3 or starting at 3. After the opening cut order separate skips for 2 then 3, then the epoch 4 grant. With all guards satisfied first permit use at 259500. Never close epoch 4 as elapsed at 259200. |
| NR09 · Two decisions | For contradictory pins charge both D1 and D2. With two dual signatures apiece in one context per statement, add eight component checks. With 248 other checks accept the check count and with 249 return `over-budget`. Two objects plus 254 fit and plus 255 exceed the limit. Hold all other bounds valid in each test. Include the original targets, dependencies and distinct authority contexts in the other charges. Separately measure the approved intermediate pack and its real successor. Charge the late skip mandate and planned retirement at offline review. Measure the actual terminal proof at recovery and the signed skips and cuts in service. No future head at G4 or G5. |

#### Empty epochs with and without an outage {#r2-empty-tests}

Use the approved switch at 86400, g = 300 and a verified K1
terminal order ending at G1. K2 starts on time with ordinary grant
and explicit late skip powers. Keep all other checks valid unless
varied. Run each history separately. Both offices must agree.

In the positive control open cut 172800 with no decision for
epoch 2. In that tick persist a skip linking G1, then persist
G3 linking the skip. Defer fresh use through 173099. Permit it
at 173100 under a cut covering both. In each variant run the
specified checks before appending the skip unless stated otherwise.
Replay the lost reply, restore and fork controls from
[failed switches](#r2-recovery-tests) also with uninterrupted K2.

| Case | Expected results |
| --- | --- |
| NR02/10 · No request | Keep K2 running and all scheduled cuts current. Order neither G2 nor an ordinary skip. Expect the sequence above without restart or evidence of an outage. Repeat with approval for G2 delayed until 172800. Refuse fresh G2 and allow the same sequence. |
| NR02/11 · Short outage | Interrupt only in `[100000, 150000)`. At 150000 verify all three [return conditions](#r2-return) before resuming cuts. Still order no G2. Expect the same sequence. Omit a return proof and defer despite an apparently empty local log. |
| NR02/04/11 · Lost reply | Submit G2 at 172750. Lose the reply to its durable signature and entry at 172799. K2 includes G2 in cut 172800 on time. Verify that cut at 172800 and separately at 172801. Refuse the skip, link G3 to G2 after verification in the same tick and first permit use at 173100. Return the original G2 on retry. Never issue under G2. |
| NR02/04/11 · Missed cut | Instead leave K2 uncertain at 172800. Sign no cut, skip or G3. At 172801 recover the original G2 entry from 172799. Refuse the skip. Open the first complete cut at 173100, then record G3 linking G2 in that tick. Defer through 173399 and first permit use at 173400. A signed cut 172800 claiming an empty position contradicts that G2. Suspend on either arrival order. |
| NR04/10/11 · Signing crash | With the same command interrupt before signing and separately after computing a signature but before confirmed append. With full history prove permanent closure before cut 172800. Allow the positive skip sequence in both runs. Retry the closed ID and retain the refusal. Reject changed input. With only proof of no delivery or a restored empty copy defer, even after rotation. Run the [confirmation controls](#r2-confirmation-tests). |
| NR04/10 · Append boundary | At 172799 bound signing and durable append together. If append might reach 172800, defer before signing. With both proved at 172799 and cut 172800 on time, follow the lost reply case. |
| NR04/10 · Expired grant | After cut 172800 request a fresh G2 in that tick and separately at 172801. Refuse each without occupying 2. Repeat with a request queued earlier but first presented for signing at 172800. After proved refusal permit the late skip and G3 in the same tick, with first use at 173100. Without late skip power still refuse G2, refuse the skip and defer G3. |
| NR04/10 · Scope and time | At 172799 refuse to use late skip power for 2. With bounds `[172799, 172800]` defer and sign neither G2 nor the late skip. At 172800, after closing 2 but before G3, refuse a late skip for 3. Separately allow an ordinary skip for 3 only with ordinary power. Queue an ordinary skip for 2 before its end and first try to sign it at 172800 without late skip power. Refuse it. |
| NR02/04 · First covered epoch | Inject a binding D1 despite a missing r1 decision for 1, bypassing only the [precondition](#r2-before-change). At 86400 refuse an r2 late skip for 1 even with a complete order and explicit power for r2. Defer G2. Conversely, in the [D2 case](#r2-recovery-tests) with G1 and no decision for 2, permit K3 to close 2 after cut 172800 even though K3 starts only then. |
| NR02/11 · Two empty epochs | Keep K2 running with no decision for 2 or 3. After cut 259200 persist the skip for 2, then lose the reply to a skip command for 3. While its outcome is unknown defer another skip and the grant for 4. Recover the durable skip for 3 in that tick. Link the grant for 4 to it once. First permit use at 259500. |
| NR09 · Live cost | Compare uninterrupted service with the short outage. Charge settlement at each late skip and return evidence at actual resumption. Neither path requires a proof of outage duration or a new offline approval. |

##### Confirmed order controls · F009 {#r2-confirmation-tests}

Use the empty epoch fixture. Start G2 at 172750 with a verified
bound through 172799. Vary one failure at a time. Repeat on
both fronts, on return and with K3 taking over only after K2
is fenced. At each step verify the order, current cut and
surviving rights separately. Keep [EC02–03](../015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#grant-orders)
as independent controls under the original rules.

| Case | Expected results |
| --- | --- |
| NR02/04/05 · Appointment | In J let eligibility confirm under its own separate key without control of K2. Pass the appointment check. Give it recovery of K2, then separately let the grant signer recover the registry key. Withhold D1 in each run. Admit a properly pinned independent operator instead. Reject an unappointed substitute or missing mandate. At use defer without confirmation even with a current cut. K3 cannot confirm for K2. |
| NR04/05/10/11 · Issuer copy | Copy the confirmed G2 at 172799. Drop the update at the issuer and separately restore a stale registry. Report both mismatches. Defer on a missing suffix. Resume only on verified continuation. Inject a conflicting confirmed head at the same position. Report and suspend at both fronts. A local copy cannot sign a replacement. Repeat with a separate operator. Reject a report containing a participant handle. |
| NR02/05/11 · Registry change | After activation give eligibility recovery control of the grant key. Defer even with two distinct keys. Transfer to an independently authorized operator only after fencing the old writer and verifying its complete history. Keep pending IDs, closures and stops. A fresh empty registry or stale comparison cannot reopen service. |
| NR02/10/11 · Before append | Interrupt before computation and separately after computation with no released signature and no confirmed entry. Close the ID against the complete order by 172799. Open cut 172800, then skip 2 and order G3. Permit fresh use at 173100. With time left, separately close at 172760, admit a fresh G2 command under a new ID at 172770 and confirm at 172780. Refuse the skip. |
| NR04/11 · Closure race | Race closure against a valid append at 172799. If closure wins, the late writer cannot append, even on restore. If append wins, return the original entry and refuse closure. Retry each ID at 172799 and 172801. Same outcome, no second signature. Missing suffix, unknown writer or uncertain outcome defers both operations. |
| NR02/10/11 · Late resolution | Leave the result unknown at 172800. At 172801 prove absence and close the ID. Refuse a fresh G2. First open at 173100, then record the skip and G3. Defer through 173399 and permit fresh use at 173400. If instead the 172799 entry is recovered, link G3 to it without a skip, same first use. Rotation changes neither result. |
| NR02/04/11 · After append | Confirm G2 at 172799. Crash before sending and separately after sending. With an intact cut at 172800 recover the same entry and proof on either side of the boundary. Refuse the skip and use G3 no earlier than 173100. Releasing a pending signature outside the protected write before confirmation fails the signing control even if nobody uses it. |
| NR04/11 · Late copy | Deliver independently seeded evidence of a confirmed skip and an incompatible signed G2 in both orders. Repeat against a different signed G2. Supply the conflicting copy with and without confirmation. On detecting the conflict suspend epoch 2 and successors immediately, even before 172800. Neither a cut nor restart clears it. Never authorize a skip against known G2 evidence. Refuse a forged copy without suspending a valid chain. |
| NR04/11 · Matching copy | With no contradictory evidence defer on a bare signed G2. Recover the exact confirmed entry and replay once. Substitute another valid signature over identical content. It neither inherits the inclusion proof nor shows conflicting terms. Preserve the confirmed bytes and both links. Investigate the second signature. |
| NR04/11 · Two IDs | Close A at 172760 after computing a signature. Confirm B at 172780 for the same position, authority, terms and links with different signature bytes. After 172780 present the A copy and B proof in both orders. Defer while missing proof. Even with proven release from A keep only B and its digest, report the incident and fail the release control. Change the terms, then just one link. Suspend in either order without needing ID evidence. |
| NR04/11 · Identical bytes | Repeat with byte-identical signatures. Deliver B twice and mislabel one reply A. Install B once. Prove separate release from A. Report and investigate, still keep one B in both arrival orders. |
| NR02/04/11 · Copy first | Close A at 172760. At 172765 one front sees the escaped G2 and proves the position empty so far. Report and defer. Admit matching B at 172770 under a fresh ID and confirm it at 172780. Give the other front B before the A copy. Both retain only B, refuse a skip and link G3 to B. No cut can make G2 usable before expiry. Repeat after restore and with identical signature bytes. |
| NR02/04/11 · Early in the epoch | Instead start A at 86405, close it at 86410 and expose the copy to one front at 86415. Confirm matching B at 86420 before the report arrives. Reverse delivery at the other front. With all guards satisfied both defer G2 through 86699 and allow it under cut 86700. Repeat with a conflicting B and suspend both on detection. |
| NR04/10/11 · Final absence | Repeat Copy first without B. At 172799 defer. With time bounds `[172799, 172800]` or a missing suffix at 172800 still defer and forbid a skip. With confirmed closure, proved release and complete evidence of an empty position through the exclusive end at 172800, suspend epoch 2 and successors. Repeat with the copy arriving after the final proof. No skip. With only evidence of private computation use the Before append result. |
| NR02/11 · Skip | Interrupt a late skip after computation. Prove closure before the next cut and record a new skip under a fresh ID with all powers rechecked. Permit one G3 linking the confirmed skip. If the first skip committed, recover it and refuse a second. |
| NR02/04/11 · Stop | In a separate run give G2 valid coverage at 86400. Reserve an authorized stop at 86500, interrupt before append and close only its ID. Miss cut 86700 and defer use on both fronts, also after restore. At 86701 confirm the replacement stop without that cut. Refuse use at 87000 under the covering cut. Without resolution withhold that cut too. Contrast a stop confirmed at 86500 despite reply loss. Refuse from cut 86700 and reject attempted revival. |
| NR02/10/11 · Registry offline | Start from the positive G3 control. Lose only registry service in `[200000, 200900)`. With the unchanged checkpoint, continuous exclusive signer and complete reservation and stop history, sign cuts 200100, 200400 and 200700. Both offices can use G3 under those fresh cuts. No new entry can commit during the outage. With the entire eligibility office down, no new qualification either. |
| NR02/04/11 · Missing continuity | Repeat with a pending stop at 200050, an unknown reservation or a break in writer exclusion, separately. Miss all three cuts. Defer at 200100 on both fronts. Restore the registry at 200900 from before G3. Report the mismatch. With no verified continuation miss 201000 too. In the stop run instead recover fully and confirm the pending stop by 200999. Cover it at 201000 and refuse G3. Never fill missed cuts. |
| NR09/10 · Time and cost | Give an ordinary G2 request at 86405 a worst-case confirmation time of 86700. Defer starting it. Repeat with a bound of 86699 and otherwise valid inputs. Permit the attempt. Charge the mandate and recovery basis offline, measure confirmation, closure, lost cuts and service waits separately. |

#### Late start, same key and succession {#r2-return-tests}

Use seconds from t0, g = 300 and the approved switch at 86400.
K1's final order ends at G1 unless varied. Keep the approved
pack in the chain. Target 2 designates K2. Where K3 replaces K2,
use ordinary approved succession to target 3 at 172800.
Require [late skip authority](#r2-late-skip) in the target
designating the active key.
Supply current authority, verified startup, independent coverage,
both offices and all other use checks unless varied.

For each successful recovery at 172800 with no decision for
epoch 2, open the cut first. In that tick persist a skip for 2
linking G1, then G3 linking the skip. Defer use through 173099.
Permit fresh use from cut 173100 covering both. Never backfill.
Repeat the lost reply, restore and fork controls from
[failed switches](#r2-recovery-tests) on these paths.

| Case | Expected results |
| --- | --- |
| NR02/10 · Late first start | K2 first starts at 172800. Verify K1's terminal head and K2's lack of earlier access. Permit the sequence above under K2. Repeat with G2 ordered by K1 at 86200 after cut 86100. Refuse the skip. Order G3 linking G2 after cut 172800 and permit fresh use at 173100. |
| NR02/10/11 · Returning K2 | K2 opens cut 86400 and fails before the planned G2 at 86405. At 172800 prove all three [return conditions](#r2-return). Permit the sequence under K2 without rotation. Separately omit the G2 command, open an unchanged cut at 86700 and fail immediately afterwards. With no decision for 2 expect the same result. |
| NR02/04/11 · Successor after active K2 | After cut 86400 fail before G2. Replace K2 by K3. Require the terminal heads of K1 and K2. Permit the sequence under K3. Repeat with K2 able to sign but no observed signatures. Still require both heads. With an unproved K2 end defer, even under a valid target 3. |
| NR04/10 · Wrong power | Rebuild each successful recovery for empty epoch 2 without the acting key's skip power. Refuse the skip and defer G3. For K3 repeat with that power present only in target 2. Same result. Separately try to resume replaced K2 or use an expired mandate. Refuse signing. |
| NR02/10/11 · Undelivered grant | Instead persist G2 under K2 at 86405, lose the reply and crash before delivery. On return of K2 and separately under K3 recover G2. Refuse the skip. Order G3 after cut 172800 linking G2. Permit fresh use at 173100. Repeat without late skip power but with grant authority. Expect the same results. With only a restored prefix ending before G2 defer. |
| NR04/11 · Interrupted signing | Leave G2 pending at failure. Establish complete history and permanently close its uncommitted ID before resuming. Permit the sequence even if a signature was computed internally. Separately leave the outcome unknown, the history incomplete or a disconnected copy able to sign. Defer without signing, also on rotation with the same uncertainty. |
| NR04/10/11 · Stale process | On return of K2 try to complete G2 through a pre-crash process. Also give that process the true head after the skip and try an otherwise valid G3 before the current writer signs it. Refuse both at signing even if a stale store accepts the write. Only the current writer may sign G3. Separately supply an authentic conflicting G2 outside the proved prefix. Suspend epoch 2 and its dependent successors on both fronts. |
| NR02/10 · Later outage | Under K2 use a valid G2 at 86700. Open cut 172800 but fail before ordering G3. Return under the same term at 259200 with complete evidence and no decision for 3. After the opening cut persist the skip for 3 linking G2, then the epoch 4 grant. Defer through 259499. Permit fresh use at 259500 under the covering cut. |
| NR09 · Recovery cost | Compare the K1 terminal proof plus K2 exclusion, both terminal proofs, and K1 closure plus the live K2 return checks. Charge each required item at its actual stage. Measure signing and service checks separately. Keep the offline limits and test both sides of each bound. |

#### Profile checks by stage

For semantic variants rebuild valid enclosing proofs.
Keep original pins for byte substitutions. Test semantic omissions
with decodable objects and supported versions. A missing structural
field fails earlier under the [r1 precedence](#validation).
Use one fault per test.
Exercise candidate failures with a valid predecessor, then with an
expired one. Only the former can retain its original powers, and
only while still independently authorized.

| Case | Input and expected result |
| --- | --- |
| NR01 · r2 | Replay RP09 and both raw readers unchanged. Four valid shapes parse even with targets for a different profile. No view choice or activation follows. Reject a fifth policy key outside the closed grammar. |
| NR02 · r2 | Under independently admitted r2, run the fresh AP01 comparison. Approve at +3 h. Import just before +4 h as pending. Activate at verified startup at +4 h. Separately run [migration](#r2-migration-tests), [switch preconditions](#r2-boundary-tests), [selection rounds](#r2-choice-tests), [failed switch](#r2-recovery-tests), [empty epoch](#r2-empty-tests), [confirmed order](#r2-confirmation-tests) and [return controls](#r2-return-tests) under their named NR cases. |
| NR03 · r2 | Remove only the required view artifact and expect `missing-proof`. A changed canonical view under the original pins gives `digest-mismatch`. |
| NR04 · r2 | In N01 keep A and B. In C repeat the stale cell, missing column and notice controls and substitute 3 for 4 in one pin with its own valid artifact, then swap sides. In D supply matching pins and bytes for r3, or re-sign altered r4 omitting V5, the V4 extension, only the work cutoff or only the earlier hold limit. Separately allow first credit at first request instead of opening. With both readers installed expect `view-conflict` even with identical cells. Test r4 against r1 selection as well. Missing validator support gives `unsupported`. |
| NR05 · r2 | Repeat N16. Reject common backup control, a wider settlement recipient or retention of private mappings after L. |
| NR06 · r2 | Repeat AP02 limits. Reject a demand for an individual closure proof in the pack. Withhold an upgrade without prior amendment authority. |
| NR07 · r2 | Run the upgrade above. Require new authorization for M/2 and S/2. Refuse M/2 with S/1. Test unchanged controls and a changed controller. |
| NR08 · r2 | Check unchanged I2 expiry and the original evidence clocks privately. Reject a recreated quota, lost work limit or a changed marker horizon at the responsible service. |
| NR09 · r2 | Repeat all r1 budgets including 256/257 before approval checks. Check both plans before D1. Measure the larger view and actual dependency graph under P105-019. No assumed fit or extra allowance for a second profile. |
| NR10 · r2 | Compare shared fields under each profile in CLI, G4, signed import, loader, enrollment and service projections. Omit only V5 from the displayed notice. Block affected enrollment even with correct pack bytes. Change the trusted profile between G4 and G5. Stop signing and repeat review. Never expose a private counter or a closure reason. |
| NR11 · r2 | Interrupt on both sides of startup. Before commit recover only valid prior authority. After commit restore an old r1 snapshot or supply a successor with r3 pins. Recover the r2 floor independently or suspend new use. Reject downgrade. Repeat without startup at the agreed boundary. No new issue under r1. After verified late startup allow only prospective work under r2. With no authorized change, a rejected draft alone leaves a valid r1 usable. Verify a historical r1 act without reopening issuance. After activation try to finish an r3 epoch with the r4 closure buffer. Refuse that use even with a valid r2 startup. Preserve only the original closure rights and deadlines. |

### Trade-offs, open inputs and proposed decision {#r2-decision}

**Candidate only, 2027-01-01.** Prefer explicit profile admission
over accepting the highest supplied revision. This keeps old
verification possible at the cost of retaining two trusted
definitions and testing an ordered transition. The proposed freeze
covers r1 as inherited, [selection](#r2-view), [handover](#r2-transition)
and [NR extensions](#r2-tests). Exclude exact encodings, digests,
deployments, execution and budget measurements.

For both proposals preserve P112-001 r3, P076-048 r1, P113-001 r4
and P051-022 r3 as recorded at Orbidocs `0dfc2ec5`. Use the
P015-012/ADC-015 decision at `68e1a7e0`, SC and IQ inputs based on
`dfb16318` and SW02 at `0dfc2ec5`. Pin one reviewed common candidate
commit for both proposed deltas and their synchronized inputs
before a separate decision. Record changes to those inputs and
their effect before approval. A changed access, inference, cutoff,
authority, transition or required result after freeze needs a
successor at the owning contract. Preserve earlier evidence.

**Candidate update, 2027-01-02.** Include the
[signed change and key transition](#r2-switch) and [boundary cases](#r2-migration-tests).
A new per-epoch confirmation alone cannot stop a reader that
never required it. Waiting for the entire J mandate to expire
could take 365 days. The selected alternative depends on actual
key retirement and may interrupt issuing until restart. Keep
the r1 grant order and ordinary epoch rollover at P015-012.

**Owner choices for the candidate, 2027-01-02.** Include the
[staged grant test](#r2-staged), [prior J1 authority](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#j1-view-change),
[recovery rule](#r2-recovery) and [failure controls](#r2-recovery-tests)
in the joint review. Keeping a compatible G2 avoids waiting for
the second cut to use it. An incompatible grant can cost an
epoch. Requiring full J1 from the start excludes an upgrade from
a narrower appointment in this revision. Linking a correction
preserves the first retirement date at the cost of a possible
service gap and extra evidence. P105-019 must measure both paths.
The [offline contradiction check](#r2-recovery) distinguishes
pack signatures from admissibility. A viable proposal with
uncertain approval can still stall the transition indefinitely.
The [F008 selection rule](#r2-choice-tests) makes the additional
quorum explicit. An outage proves neither key retirement nor
order continuity.

**Owner choice for the candidate, 2027-01-02.** Include
[late skips](#r2-late-skip) and their [controls](#r2-recovery-tests)
in the proposed scope. P015-012 r1 assigns signing powers to
the issuance policy and fixes order and effect. It imposes no
advance deadline for signing a skip. Apply the r2 scope below.
Keep EC02 with its already staged decision and leave r1
authority unchanged. Closing a proved gap costs one
signature per empty epoch and, in the fixture, 300 seconds before
first use. Loss of a required history can still prevent recovery
indefinitely. No extra reference or per-epoch J1 approval.

**F006, owner decision for the candidate, 2027-01-02.** Extend
the K3 case with K2 excluded to [every interruption under r2](#r2-return-tests).
The narrower rule at `66703f93` could block all later grants
even with complete evidence. Staging one grant cannot cover
an arbitrary outage. Check the current key's explicit mandate,
each earlier key's [final order or exclusion](#r2-order-proof)
and, on return, [continuity under the same key](#r2-return).
This avoids routine rotation at the cost of proving exclusive
control through signing and settling commands in flight.
Changing keys cannot repair an unknown past. Keep r1 unchanged.

**F007, owner decision for the candidate, 2027-01-02.** Include
[empty epochs with and without an outage](#r2-empty-tests).
The [late skip rule](#r2-late-skip) applies from the binding end
of K1 on migration, even across a delayed start. A requirement
to prove an interruption could stall an otherwise complete order
forever when approval arrives late. Require a fully elapsed epoch,
a complete order with no decision after settling commands in
flight and explicit power in the current key's issuance target.
Preserve F006 wherever continuity must be re-established.
Refuse new grants for elapsed epochs without filling the gap.
An authority can still delay a decision and leave participants
waiting instead of announcing a skip in advance. The order shows
the delay. No cause field or extra access follows.

**F-01–F-04 · Owner choices for the candidate, 2027-01-02.**
Include [old positions and the D2 reserve](#r2-before-change),
[exact selection](#r2-file) including the [P105 installation rule](../105-swarm-genesis-founding-ceremony.md#nymosium-file),
[recoverable signing](#r2-command), [boundary tests](#r2-boundary-tests)
and [cut timing](#r2-empty-tests) in the joint review. Check
preconditions before losing the only authority able to finish
r1. A smaller direct plan can fit while excluding repair.
Requiring one selected file costs an independent installation
proof but preserves exact previous links across offices. Treating
different signature sets as interchangeable would break those
links. Silence after signing cannot prove an ordinal free.
The cost of incomplete evidence can be a missed cut or a
permanent halt. Qualify actual signing, installation and recovery
separately. Preserve the earlier mandate and late skip decisions.

**F008 · Owner choice for the candidate, 2027-01-02.** Include
[P105's mandate, selection rounds and reconciliation](../105-swarm-genesis-founding-ceremony.md#nymosium-file),
[pre-start comparison](#r2-file) and [selection controls](#r2-choice-tests).
One vote per position can split five preferences 2/2/1 forever.
Using the ordinary predecessor quorum avoids a separate selector
with a veto. Selection can still stall after pack approval,
especially under a reduced founding quorum. Compare digests
before startup. The project owner accepts the residual risk
that two different accepted pins have no exit in r2. No change
to the raw link, Genesis pin, C2 threshold or J1 power.

**F010 · Owner choice for the candidate, 2027-01-02.** Carry
the sole possible file without claiming a quorum. In the 2/2
split allow reconciliation of two possible choices under the
same mandate without requiring the excluded proposer's vote.
Require the complete fence and site evidence. With one accepted
file preserve it. With none, an ordinary quorum may choose an
assembly even if a hidden earlier quorum for the other appears
later. Keep both accepted pins blocking. Verify the new choice
on first contact and restore. This scope still needs the P105
and P113 assessment.

**F013 · Owner choice for the candidate, 2027-01-02.** Apply
[the two phases](#r2-file) and include issued statements in
[P105 site closures](../105-swarm-genesis-founding-ceremony.md#nymosium-file).
A node outside the offices can have the full set before any
office starts. Preserve that file even if nobody reports startup.
This can constrain reconciliation without a single activation.
A partial set alone cannot select a file. Repeat the
[comparison and restore cases](#r2-choice-tests) at every node.

**F014 and F015 · Owner choices for the candidate, 2027-01-02.**
Include the [site map and offline startup](#r2-file), P105
closures and [key, cost and first-contact controls](#r2-choice-tests).
One key per site binds its duties to one comparison. This adds
key custody and verification work but avoids using an operational
key to authorize its own startup. Require closures from the sites
appointed for the disputed position. A replaced front outside
that set must be excluded. Preserve every known pin. Ordinary
nodes may learn of a dispute late. The full set protects file
identity without exposing each startup to the offices. Repeat
the P112, P015 and P105 reviews of assignments, authority before
startup and evidence budgets. No operational authority follows
from a staging statement.

**F016 and F017 · Owner choices for the candidate, 2027-01-02.**
Extend [startup and restore](#r2-file) to every intermediate
r2 comparison. A check of the last file alone could admit Z
through X while reconciliation still permits Y. A single
[exclusion](#r2-exclusion) can preserve X for succession without
enabling it. This adds a Guardian power and proof costs. Losing
two of four sites before signing can still halt the chain.

Under [F016](#r2-late-evidence) preserve an established position
through reconciliation without renewing the first full set.
A hidden competing set can surface while work continues.
One false closure alone does not prove a full competing set.
On discovery of a second full comparison or other acceptance,
suspend the chain, preserve both histories and report
affected uses. Include [late evidence and two-step costs](#r2-choice-tests)
and [P105 reconciliation](../105-swarm-genesis-founding-ceremony.md#nymosium-file).
Keep independent grant, registry and current authority checks.

**F009 · Owner choice for the candidate, 2027-01-02.** Include
[confirmation and closure](#r2-command) and the [failure controls](#r2-confirmation-tests).
P015 confirms the r2 decision boundary. This supersedes the
F-03 requirement to prove no signature was computed. A crash
before persistence can destroy that evidence. Re-signing the
command would not resolve a failure discovered after expiry.
Require a separately verifiable durable record for authority,
keep the exact G digest and retain EC03 suspension even on a
contradictory signature without confirmation. An unresolved
stop costs service until settled. In Alpha eligibility operates
the registry under separate control from grant signing. Otherwise
a separate operator is required. The issuer keeps its own copy
and reports every mismatch. This adds a dependency on the registry
at decision time. For F011 retain one confirmed decision on
matching content even if the signing boundary failed separately.
A prefix observed before epoch end cannot prove the final absence
of that entry. Otherwise the two fronts could disagree permanently
just because one saw the copy before confirmation.
For F012 test unchanged cuts during a registry outage. Continued
service requires proof of exclusive, uninterrupted control and
complete stop coverage. Without it the next cut is lost. No
change to P015-012 r1.

For this comparison include the IQ02 opening and continuity
controls at `c4e9f635` and the SW02 approval and receipt expiry
controls at `aa0043e6`. A linked correction supplies neither
first credit nor fresh retry authority. Keep the P015-012 grant
order, all four reference shapes and the original J controls.

Review the two proposals together. P112 owns views and clocks.
P076 owns admission. Take SC, IQ and the two proposed deltas as
design inputs together. Resolve P015/P112/P113 holder authority,
P018 correction and P051/P113 compatibility before approval.
Record the basis for using the new profile independently of the
original J approvals. Record each decision separately. Before
approval obtain the P105 and P113 assessment of selection and
its limits. Check the registry mandate, separation and recovery
with P015 and P112. Obtain an independent review of F008,
F009, F016 and F017 on the exact new candidate before approval.
The owner's choices for r2 cannot supply those assessments.
No freeze or qualification follows here. Preserve the
[delivery order](#handoff). P105-005 can deliver the shared grammar and
NR01 independently. P112-003 and P113-003 exchange fixtures
before either validator is qualified. P105-006 tests continuity
with explicit validator outcomes. P105-019 repeats full offline
measurements with real validators before P105-016 and D9.
