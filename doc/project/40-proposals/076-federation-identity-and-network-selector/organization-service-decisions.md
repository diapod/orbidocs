# P076-052 – Organization votes on service endorsements

Status: **Design frozen at project level, 2026-12-17.**
[P076-049 revision 3](service-evidence-baseline.md#revision-3) covers
the fixed electorate, decision rules and OA01–OA10 criteria.
[P076-052](../076-federation-identity-and-network-selector.md#org-service-decisions)
remains open for implementation and signed results. Measurements
and D9 approval follow separately.

Based on: [P076 service authority](../076-federation-identity-and-network-selector.md#service-evidence-cutover),
[Electum](../103-electum-decision-and-voting-substrate.md#profiles)
and [Guardian decisions](../107-guardian-powers.md#service-powers).

## Executive summary

A federation can entrust Agora endorsements to a technical association.
Fifteen members decide whether to approve an operator's offer. Two of
three representatives sign the resulting endorsement. The federation
can also require its Guardians to approve that exact act. A reader can
check all three requirements offline.

## Context and problem statement

Revision 2 can verify the representatives' signatures and one Guardian
decision. An internal vote can inform the signers, but a reader cannot
require proof of it. Giving the association Guardian seats changes who
can authorize the next pack. Inferring votes from signatures confuses
the members with the people entrusted to sign for them.

## Revision 3 decision {#decision}

Keep the [mandate](service-evidence-baseline.md#mandates) as the sole
source of appointment for this capability. Add an optional signed
top-level map, `organization/powers`, to the **combined** root.
Use the same [Electum threshold compiler](../103-electum-decision-and-voting-substrate.md#threshold-shorthand)
as P107. Keep separate owners for the electorates and the effects.

### Resolve the required approvals {#rules}

Resolve the exact capability, action and named subject in the trusted
base first. Apply the mandate's Guardian switch to every listed subject.
For a listed org look up its exact ID and action in the new map.
The following table applies to both `endorse` and `revoke`.

| Mandate switch | Matching org rule | Required keys of `decision-refs` |
| --- | --- | --- |
| `direct` | absent | Omit the field |
| `direct` | present | `organization` |
| `guardian` | absent | `guardian` |
| `guardian` | present | `guardian` and `organization` |

Every row also requires service signatures under the named subject's
[own rule](service-evidence-baseline.md#withdrawal). Even
`any-authorized` changes only the withdrawal signature threshold.
A participant can have only the Guardian requirement. Each additional
subject in a mandate is an alternative attestor. To require the
association's vote on **every** endorsement, make it the sole subject.
Show every alternative in review.

Example fragment with abbreviated ID and digest. Assume the association
is authorized for `agora.relay` in the same pack.

```json
{
  "organization/powers": {
    "org:did:key:z...": {
      "roster": {
        "kind": "fixed",
        "revision": 1,
        "size": 15,
        "digest": "sha256:..."
      },
      "verification": {
        "service/node-id": "node:did:obx:...",
        "closure/witnesses": {
          "refs": ["node:did:obx:A...", "node:did:obx:B..."],
          "required": 2
        },
        "clock/policy": "electum-clock.v1",
        "closure-grace": "PT6H"
      },
      "rules": {
        "service.agora.relay/endorse": {
          "voting/profile": "org-member-vote.v1",
          "voting/type": "absolute-majority",
          "voting/quorum": "2/3",
          "voting/deadline": 7
        },
        "service.agora.relay/revoke": {
          "voting/profile": "org-member-vote.v1",
          "voting/type": "electorate-majority",
          "voting/deadline": 3
        }
      }
    }
  }
}
```

All shown object members are required except `voting/quorum` as
specified below. Each map is nonempty when present. Require one
resolvable `attestation-roots` org and its referenced custody policy
per entry. Each rule key is exactly `service.<capability-id>/<action>`
for an existing row listing that org. Match the complete registered ID,
including dots. Reject duplicates, nulls, unknown fields, key aliases,
defaults, wildcards, participants and dangling entries at admission.
Apply P105 integer bounds throughout. Compile voting values with
P103 §8.1, including its explicit synonyms. Preserve the signed bytes.
There is no organization power to suspend, change the root, appoint
another attestor or decide appeals here. Only a successor pack changes
these rules. Guardian overrides, warm-up, community gates and the
[ratchet](../107-guardian-powers.md#accession) retain their P107 scope.
An org decision cannot discharge or relax any Guardian requirement.

### Establish the electorate {#electorate}

The pack pins one fixed roster per organization for all its rules,
including council votes. A different electorate needs a separate org
in this profile. Use positive integer revision and size. Supply the
exact roster offline at review, admission and replay. Hash JcsV1 of
`[org-id, revision, members]` with the [service digest encoding](service-evidence-baseline.md#bytes).
`members` is the strictly ASCII-sorted list of distinct
`participant:did:obx` signing identities of the stated size. Enforce
the measured profile bounds before expansion. An unchanged roster
retains its pin. A changed list requires a new pack and a strictly
higher revision. Compare with the last pin for that org in this
lineage even across removal and return. A gap prevents verification.

Use public role identities suitable for disclosure. Keep the roster
out of the root bytes. It is an independently bounded input, also
when no ballot has opened. A missing file blocks admission. Include
the fixed roster in the P076-051 manifest, including at Genesis.
Do not require an already endorsed Electum service or a lookup.

Require a fresh [decision-bound snapshot](../103-electum-decision-and-voting-substrate.md#electorate)
signed under the named org's ordinary `federation-root` threshold,
even for a single-key withdrawal. Verify it in the snapshot domain.
Match the decision ID to the specification. Match the org, revision
and complete electorate to the root pin.
Require one distinct signing key per member. Recompute each ID from
its carried P104 descriptor. Refuse omissions, duplicate keys and
substitutions even when all representatives sign. This snapshot
authorizes participation. It cannot serve as the service signature.
The federation's `electorate` rule remains with P107-008.
The same key may serve several roles only under independent authority.
A member ballot cannot replace a snapshot or service signature.

### Verify the vote {#verification}

The pack pins `verification` per org. Match these P103 inputs exactly
in the specification, including `windows.closure-grace`. Require a
supported clock with known uncertainty, bounded grace and strictly
ASCII-sorted distinct witnesses with `1 <= required <= len(refs)`.
Recompute each `node:did:obx` ID from its offline P104 signing
descriptor. Reject the instance's key in the witness list.
Enforce [P103 independence](../103-electum-decision-and-voting-substrate.md#service)
from the instance. Distinct keys alone cannot prove operator separation.
Review operator control at appointment. The pins authorize verification
only for these votes. A bundle cannot supply its own trust anchors.

Admit two existing binding profiles. Both use unit weights, no
delegation, no additional filters or gates, `open-live`, no revoting
and a positive integer `voting/deadline` in days of 86400 seconds.
Require `public` visibility. Fix the options to `yes`, `no` and `abstain`.
Before voting, show the action, subject, service node, capability
and passport digest from the frozen body. For withdrawal also show
the target grant ID derived from `target-body`. Require no fetch.
At pack review reject missing authority, unsupported clocks,
unrepresentable deadlines, invalid quorums and unreachable rules.

- `org-member-vote.v1` uses `org-members`. Admit the P103 §8.1
  yes/no rules with a positive reachable `min-yes`. Require a quorum
  count or fraction for simple and absolute majority. For other
  rules omit it and use `min-yes` for participation. Reject plurality.
- `council-approval.v1` uses `enumerated-group`. Require an integer
  `voting/type` of k and `voting/quorum` equal to k, with
  `1 <= k <= size`. These seats need not hold any custody key.

The charter must permit the chosen profile. A legal charter or an
internal advisory vote cannot supply a missing proof to the reader.

For the org vote require the following order. The act time is
`issued-at` or `revoked-at` as applicable.

```text
base.issued-at <= snapshot.created-at <= opens-at < closes-at
closes-at <= witnessed closure <= witnessed finality <= act time
```

Check the exact duration, appointment throughout from `created-at`
through the act and [P103 closure](../103-electum-decision-and-voting-substrate.md#ballots)
within grace. No early closure. Signed snapshot and act dates check
consistency only. They cannot prove signing times. Require witnessed
evidence for the result and refuse an uncertain cutoff.

### Bind decisions to one act {#proofs}

1. Freeze the [body and act ID](service-evidence-baseline.md#bytes)
   before either ballot. Resolve both rules from the same authorized
   base. Initiate the two ballots independently, in either order.
2. Keep P107's intervention, target and disclosure rules for the
   Guardian decision. For the organization, use P103 `decision/target`
   with reference equal to the act ID. Set its `base` and `subject`
   to the respective digests below. Hash each array using the same
   JcsV1 service encoding. Read the row, roster pin, verification
   settings and rule from the trusted pack. Use the literal power key.

    ```text
    ["org-service-base.v1", base-pack-digest, mandate-row, org-id,
     roster, verification, power-key, rule]
    ["org-service-act.v1", genesis-digest, org-id, capability-id,
     action, act-id]
    ```

3. Compare competing decisions only within one role, target and base
   under [P103 §10.1](../103-electum-decision-and-voting-substrate.md#bundles).
   Require a separate final adopted `full` bundle for each role,
   witnessed closure, all required gates and evidence of finality
   by the signed act time. Check the electorate and compiler output
   independently. Resolve the winner before testing adoption. Include
   valid rejections. Never pick the first favorable vote. A full
   bundle cannot prove the absence of competing decisions. Recheck
   on new evidence and withhold reliance on an unresolved contest.
   Separate [known conflicts](service-evidence-integration.md#freshness)
   from proof of the vote carried by a historical pack.
   With a changed base before first admission or a late decision,
   rebuild the body and repeat every required vote.
4. Sign the closed outer projection with exactly the required role
   keys, each mapped to its own `decision/spec-digest`. Neither ballot
   includes either digest in its target. Attaching further valid
   receipts changes neither the act ID nor the service preimage.
   Never combine votes, certificates or signatures across roles.
5. Verify the original votes against their original base. For a grant,
   recheck approval requirements at every verified handoff from that
   base through inclusion and use, including packs without the detached
   grant. For the selected subject, capability and action compare the
   required roles, effective rules and, for an org vote, its roster and
   verification pins. A change requires a fresh grant even if a later
   pack restores the old values. An unrelated edit, such as a change
   only to the org revoke rule, leaves endorsement authority intact.
   A temporary brake blocks use until lifted and rechecked.
6. Verify a withdrawal under its own base and approvals even before
   the grant arrives. Preserve [verified withdrawals](service-evidence-baseline.md#lifecycle)
   after a ballot dispute, roster change or loss of office.

## Trade-offs

**2026-12-17.** Even with `direct` for Guardians, pack signers can
delay the effect of an org vote by repeatedly changing an unrelated
route before [first admission](service-evidence-baseline.md#lifecycle).
Signing a pack gives them no seat in the org electorate. In
[SJ03](service-evidence-integration.md#base-change) the same edit
preserves the detached Agora grant only for readers that can prove
their own admission under G. A [new reader at H](service-evidence-integration.md#restore)
needs a new grant under H and a fresh org vote. Replaying the winning
vote under G cannot supply the reader's missing admission.

The pack commits to who votes. Public offline verification of a full
bundle can reveal membership and individual votes. A digest alone
offers no anonymity. Use roles suitable for this disclosure and show
the exposure before enrollment. Avoid private membership data in
summaries. Two ballots add delay and evidence cost. A federation can
omit the org rule or choose `direct` for Guardians. At verification
every selected approval is mandatory. A single-key withdrawal subject
to an org ballot still depends on the snapshot quorum. Show that
dependency when reviewing emergency procedures.

A withheld earlier decision may defeat a grant after a reader has
relied on it. Carry known competing evidence through [P025-013](../025-seed-directory-as-capability-catalog.md#service-feed)
and retain it across restart. Verification can stop further reliance.
It cannot undo operations already performed.

## Failure modes and acceptance {#acceptance}

Run OA01–OA10 with synthetic keys and signed inputs. Re-sign outer
layers after inner mutations. Use SJ and RC fixture definitions
without depending on their reports. Compare independent Rust and Python
readers at the [same stages](service-evidence-implementation.md#result).
No measured result is claimed here.

| ID | Control and required observation |
| --- | --- |
| OA01 | In the same mandate list org A, org B and participant M. Give only A an exact org rule. Exercise all four rows for A and both actions. B and M follow only the mandate switch. Reject rules for M, an absent org, a different capability, a wildcard, a duplicate or a null. |
| OA02 | For 15 members and quorum 2/3 require at least ten participants. Six yes and four no pass. Eight yes, three no and one abstention pass. Nine yes alone fail participation. Five yes, four no and one abstention fail adoption. For withdrawal seven yes fail and eight pass. Repeat with a 4-of-7 council and three vs four approvals. Refuse k above size or a different quorum. |
| OA03 | Reject a changed member, repeated key, wrong issuer, revision rollback, different roster under the same revision, missing initiation signatures and a reusable or foreign snapshot. Replace a witness or lower its required count in an otherwise valid bundle. Reject both. Accept a snapshot dated at appointment start with a valid window. Refuse one tick earlier, early closure and closure beyond grace. Reject a Guardian or registry snapshot as a substitute. Losing a custody key never grants a member another vote. |
| OA04 | Two of three representatives sign after the member approval. Remove one signature. Then restore both but remove the approval. Both fail. Repeat with one authorized withdrawal signature and the required org vote. Reuse one person in all three roles and require each distinct proof. |
| OA05 | [SJ03](service-evidence-integration.md#votes) with both approvals passes. Remove each reference with its sidecar, then remove only the sidecar. Require refusal in the first case and `unverified` in the second. Supply matching sidecars for swapped role digests. Require `authority/decision-invalid`. Swap orgs, change the action, base, node, nonce or passport and substitute a valid weaker ballot. Reject scalar, empty, extra or duplicate references. Permute bundles and add receipts without changing signed inputs. |
| OA06 | Reject interim, certified, advisory, vetoed, late or superseded results. An unresolved contest gives `unverified`. Verify finality at the act instant and one tick later. Only the former passes. Require both votes again for a rescheduled act. An earlier valid rejection beats later adoption in both arrival orders. At equal closure the lower spec digest wins. Recheck a cached approval and leave the other role independent. |
| OA07 | Carry across a route edit. Change the org roster, remove a gate or change only quorum. Preserve historical acceptance but refuse stale inclusion and present use. Replay [SJ08](service-evidence-integration.md#restore) after restoring the old gate. Only a fresh grant with the required approvals can qualify. Replay a valid gated withdrawal before the grant, twice and after rotation. Never revive that ID. |
| OA08 | At Genesis compare the signed roster, verification pins and displayed rules. Reject a missing roster or an unsupported dynamic authority. Reject an attempt to edit the map by intervention. Keep Guardian ratchet checks, C1–C5, quorum, member gates and service brakes independent. Adding an org ballot cannot compensate for weakening a ratcheted Guardian rule. |
| OA09 | Recover both bundles and the electorate offline. Lose one required input during restore. Withhold the dependent result and keep the prior head. Compare directory weight with the one-vote control. Extra approvals never add observations or weight. |
| OA10 | Exercise both ballots and the largest allowed withdrawal together. At each detached bound and the pack limit check equality and one beyond, including plans with invalid signatures. Recompute both roles on a warm cache. No hidden fetch, unchecked decision, dropped withdrawal or fallback to the scalar shape. |

## Open questions

How large an electorate fits the offline budget? Which federations
can publish full voting records? Measure the former before D9.
For the latter a restricted or certified profile would need a separate
decision about who can independently verify it.

## Next actions and implementation recommendations {#handoff}

1. P076-050 owns both closed v2 layouts, the combined pack schema and
   the [S006 requirements and comparisons](service-evidence-implementation.md#requirements).
   Only the isolated SI tests may substitute fixed role facts.
   P103-019 supplies verifiable organization fixtures using P103-001,
   decision-core, P103-016 and P103-017. Reuse P104 record checks.
   P107-014 supplies only the Guardian decisions and brakes.
2. P076-052 verifies roster admission and actual org approvals against
   the same bounded list used by G4, the CLI, S041 and S006. Reuse
   P076-050 for rule selection, target derivation and the proposed
   roster update. Supply checked snapshot, clock, contest and finality
   facts for the [SI controls](service-evidence-implementation.md#controls).
   Reuse P076-018 collection and P076-022 signing. Keep storage,
   transport and issuing policy out of Electum. No new ballot engine,
   official service dependency or generic command interpreter.
3. Supply the OA fixtures to P076-051 and P105-016 before their runs.
   Include both branches in the existing manifest and static budget.
   Retain rosters, verification inputs, snapshots, votes and signatures
   with the [replay evidence](service-evidence-integration.md#handoff).
   Hand off OA05 partials and OA06 dispute inputs for
   [SJ09 collection](service-evidence-integration.md#exchange) and
   [SJ07 replay](service-evidence-integration.md#split) respectively.
   Close P076-052 on the signed OA owner tests. The joint SJ and RC
   results belong to their consumers.

### Dynamic membership after the fixed profile {#registry}

P103-020 is deferred. A later pack could appoint a registry for
one org with an explicit signer policy and membership change rules.
Pin its authorized revision at ballot opening and require witnessed,
non-equivocating continuity, freshness and rollback protection.
Verify changes offline without reissuing the pack for every member.
A later admission or removal cannot rewrite an open vote. Specify
issuer rotation, competing histories and the consequences for current
grants before enabling this mode. Neither an unpinned list nor a
registry's own assertion is authority. Reject this mode until its
contract and fixtures pass a separate review.
