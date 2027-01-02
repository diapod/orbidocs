# P105-016 – Root pack integration before D9

Status: **Integration contract candidate 1, 2026-12-17.**

Based on: [predictable operator configuration](../../10-challenges/091-predictable-operator-configuration.md),
[P105-005](root-pack-baseline.md#decisions),
[P076-049 r3](../076-federation-identity-and-network-selector/service-evidence-baseline.md#revision-3),
[P076-052](../076-federation-identity-and-network-selector/organization-service-decisions.md#rules),
[P076-050](../076-federation-identity-and-network-selector/service-evidence-implementation.md#result)
and [P076-051](../076-federation-identity-and-network-selector/service-evidence-integration.md#handoff).
The [tracker](../105-swarm-genesis-founding-ceremony.md#implementation-tracker)
stays open. The fixtures and measurements below are required work.

## Executive summary

D9 needs one revised `federation-root.v1` accepted on the same bytes
by the ceremony and the node. Show what each key authorizes, which
successor can become the head and what operations remain available.
Run one signed chain with all twelve purposes, real policy evidence
and service decisions. Keep a minimal pack as a separate positive
control. Release the combined format only after [RC01–RC10](#acceptance).

## Context and problem statement

The common candidate admits five purposes. Its three signed examples
exercise that slice, including synthetic policy references. A service
reader can pass SJ03 with a smaller pack. Neither result tests whether
a Guardian can review the full authority graph, sign a pack that fits
and reproduce its effects after a restart. P105-016 owns that comparison.
Family owners keep their bytes, clocks, decisions and refusal codes.

## Integration decisions

### F-01. Resolve each purpose once in its scope {#resolution}

Extend the [common inventory](root-pack-baseline.md#inventory) in place
at cutover. Keep one policy per org, a unique `policy/ref` and only
referenced policies. Replace the five-rule ceiling in the combined
shape with the size of the [closed inventory](../105-swarm-genesis-founding-ceremony.md#custody-purpose-revision)
(twelve). Enforce uniqueness by purpose within each policy even when
the objects differ. Resolve every role before counting signatures.

| Purpose | Selection and cardinality in the combined profile |
| --- | --- |
| `federation-root` | Exactly one ordinary rule per policy. Only `guardian/root-signing-policy-ref` selects the circle for pack signing. For a service act require its `subject-ref` in the exact capability row's `subjects` in `service-mandates`. Resolve it once in `attestation-roots` and check the appointment at each [required instant](../076-federation-identity-and-network-selector/service-evidence-baseline.md#attestor-time). A listed org uses its own ordinary rule for endorsement and the configured revocation mode for withdrawal. A permitted participant signs alone. Resolve the Guardian and org approvals separately for each subject and action. |
| `capability-issuance` and `capability-revocation` | Both or neither per issuing org. Resolve the pair in that org. Keep threshold issuance and single-authorized-key withdrawal separate. |
| `agora-authority` | At most one per named org. Resolve the act's org, namespace, mode and TTL under [P105 §6](../105-swarm-genesis-founding-ceremony.md#agora-custody-rule). |
| `artifact-schema-endorsement` | At most one per named org. Require the exact definition, version, subject and mandate under [P076-045](../076-federation-identity-and-network-selector.md#artifact-definition-mandate). |
| `document-index` | At most one pack-wide. Without it no authoritative index signature can resolve. |
| `software-release`, `conformance-policy`, `conformance-emergency` | One of each pack-wide for the [P106 software profile](../106-federation-software-sovereignty.md#authority). Omit the set in the minimal control. |
| `rebuilders` | One pack-wide exactly when `rebuilders-custody?` is true. Otherwise use the P106 delegation path. |
| `electorate` | At most one pack-wide. Required for any member gate, including one in a selectable founding phase. Apply [P107 §10](../107-guardian-powers.md#rotation) to retention and changes. |
| `service-identity` | At most one pack-wide. Test the rule and consent. Technical credential issuance stays deferred under P107-012. |

For a pack-wide role refuse a second rule even in another org with
identical keys. No array order breaks ties. Missing optional authority
grants nothing. Fail a required missing rule even in a signed pack.
The four [Nymosium references](../076-federation-identity-and-network-selector/nymosium-policy-references.md#references)
and fixed P076-052 electorates add no custody purpose. Ordinary org
custody authenticates its decision-bound snapshot in that domain.
Voters acquire no signing seat. Compare the selected org and policy, sorted
descriptor CIDs, suite, mode, threshold and owner constraints per role.
Never pool signatures across orgs, purposes or proof domains.

Derive [C1–C4](../105-swarm-genesis-founding-ceremony.md#continuity)
independently. An incoming endorsement-only org seat needs wrapped
consent and contributes zero to C2/C3. One wrapper per CID covers all
new assignments outside pack signing. Promotion to a signing seat requires
a bare record. Adding both kinds requires both records. Listing a
participant alone creates no seat. Compare C2 against the predecessor
and C3 against the candidate, including the ordinary quorum when the
designated rule changes. Check the majority floor on both phases.

### F-02. Preserve absence and explicit null {#nulls}

Keep the [common null rule](root-pack-baseline.md#inventory) for common
fields, including the extension exception. In the combined schema
allow null only where an owner admits it. For [P107](../107-guardian-powers.md#root-fields)
these are power map values, `guardian/term`, `guardian/min-ial`,
`guardian/ial-procedure` and `voting/community-gate`, also in permitted
`guardian/warm-up` overrides. Validate every phase, including one that
is inactive at review. Keep service objects and appointment bounds
under their own closed schemas.

For example, omit `service.agora.relay/suspend` to use a configured
`service/suspend`. Set the exact key to null to disable suspension
for Agora alone. A disabled approval required by a `guardian` mandate
makes that configuration invalid. Never infer direct authority.
Show the selected key, source phase, voting type, participation quorum,
adoption threshold and member gate. Apply the ratchet to effective
changes including deletion of a mask. Show the [Ulysses pact](../105-swarm-genesis-founding-ceremony.md#ulysses-pact-review)
when enabled. Evaluate the separate founding signature cutoff from
the predecessor and its time receipt.

Resolve defaults and overlays for review and use. Never write them
back into the signed pack. Remove only the top-level `signatures`
member for the root payload. Preserve every nested proof, explicit
null, array order and owner-defined signing preimage.

### F-03. Compare outcomes at the same boundary {#outcomes}

Use one bounded input set, trusted basis and clock per comparison.
The following are local observations. No extra result enters the pack.

| Boundary | Required decision and surviving state |
| --- | --- |
| G4 and CLI | Use the same prospective projection. Bind payload, evidence digests, profile, authority and evaluation time. Show outstanding pack approval and the effect at the proposed transition. Use `--previous` for successors. The wizard creates Genesis only. |
| G5 or CLI signing | Recheck authority, evidence, time and the reviewed inputs before signing. Return to review on change. In predecessor mode check C5 for the planned signing path. The detached time receipt can only follow assembly. |
| Strict verification | Check final bytes, lineage, applicable C1–C5, every signed service inclusion or omission and the [policy set](../076-federation-identity-and-network-selector/nymosium-policy-references.md#validation). Determine actual C2 from the evidence and recheck C5. No head change. |
| G8 or signed import | Reverify the assembled file and offline inputs before installation. A valid successor is pending until eligible startup. Reject a bad claim, missing mandatory authority or invalid target as a unit. Missing historical evidence blocks verified admission. Keep the prior accepted head, floor and pins. |
| Startup and restore | Recheck the actual predecessor and signed history. Commit the effective head, accepted version and digest, four pins or authorized absence, and required replay evidence together. Recover either complete state after interruption. Never promote a future set or roll back after loss of evidence. Preserve filing, appeal and correction. |
| Use | Re-evaluate the admitted head at trusted `now`, even after candidate failure. Check the [two status views](../076-federation-identity-and-network-selector/service-evidence-integration.md#freshness) independently. Incomplete current coverage alone leaves admission intact and gives zero official weight. An independently verified withdrawal remains effective even on an incomplete refresh. Recheck J independently. |

Return S006 `scope`, `history`, `admission` and `use` with the
[P076-050 stages](../076-federation-identity-and-network-selector/service-evidence-implementation.md#result).
Use the same [role requirements](../076-federation-identity-and-network-selector/service-evidence-implementation.md#requirements)
for G4 and the loader. Verify roster pins even without a ballot.
Compare the proposed pin updates in both readers. Only S041 commits
them with the accepted head. Keep signed historical facts separate
from current results. On restart preserve both the highest
authenticated head and the last fully verified checkpoint for
each source. Never import facts from a rejected pack. Verify
independent negative evidence on its own path. Keep the
[D11 local exception](../105-swarm-genesis-founding-ceremony.md#continuity)
separate. On an explicit fresh-install decision, report
`continuity-unverified` and leave predecessor checks unresolved until
authenticated replay. Neither that state nor a local D12 discontinuity
confers official status or J authority. Never retry a failed official
request as a community request.

### F-04. Build a joint signed lineage {#chain}

Keep the [three common examples](root-pack-baseline.md#vectors) intact.
Build separate, reproducible inputs with synthetic keys and verifiable
proofs. Include a signed minimal org pack outside Alpha with one
designated policy, a charter and no optional authority. Use the same
combined readers for both controls and the following chain. The letters
in the first column are fixture labels only. Compare the same detached
inputs for byte equality. Independently generated signatures need only
verify against the same preimage.

| Pack | Inputs, order and expected change |
| --- | --- |
| G, Genesis | Use [AP01](../113-federation-accountability-policies-and-delegated-sanction-authority/alpha-baseline.md#offline) with the preassigned ceremony ID, adoption at t0 + 1 h, policy issue and signatures at +2 h, pack approval at +3 h, effectiveness at +4 h and verification at +5 h. Supply all four verified J references and the independent P112 r3 view. Keep the P113 r4 marker outside the pack. Exercise all twelve purposes, including root-appointed rebuilders and the electorate. Five Guardians sign. A separate service org needs two of three. Mandate Guardian approval for endorsement and direct threshold withdrawal from the start. Publish one community directory with two ordered HTTPS aliases, pins, one node ID and weight two. No inline claim. Pin the resulting signed file digest separately from the ceremony ID. |
| B, day 17 | Issue and accept the v3 passport at t0 + 6 h for `seed-directory` and `cap-query` with expiry on day 90. Use the [SJ03 ballot](../076-federation-identity-and-network-selector/service-evidence-integration.md#votes) on days 1–8, ratification by day 15 and the endorsed act on day 16, expiring on day 60. Bind the act to G's file digest as both Genesis and base. Verify the detached full decision and two org signatures. Set `trust-level` to `federation-endorsed` with `scope-proof` and `endorsement` inline. Retain the same routes. |
| C, day 20 | Extend the service org's appointment at its exclusive end on day 20 through day 90 exclusive. Replace one Guardian under the ordinary signature path. Require incoming consent, outgoing quorum and candidate ordinary quorum. Preserve the service roster, vote requirements and original approval under G. Carry the grant unchanged. |
| D, day 24 | Under C issue a withdrawal on day 23 using `revoke` set to `direct` and `org-revocation` set to `threshold`. Include it, remove both inline proofs and explicitly restore community trust. Advance only the issuance policy pin to revision 2 under the required amendment authority. Keep the other three pins and their clocks. |
| E, day 45 | Approve a fresh body under D with a new nonce, ballot on days 25–32, ratification by day 39 and issue on day 40 with expiry on day 80. Bind the same passport and the new base D. Include the new grant and retain the withdrawal of the first ID. Change a document-index seat with fresh C1. Neither the replacement nor the custody change clears a service brake. |

Keep this Guardian-only control. For RC04 also replay the
[SJ03 dual vote](../076-federation-identity-and-network-selector/service-evidence-integration.md#votes)
on a separate G to B chain. Verify roster, instance, clock, grace
and witness pins at G4 and admission. Refuse a missing descriptor or
a substituted witness policy. Check the
[nested ratification](../076-federation-identity-and-network-selector/service-evidence-integration.md#ratification)
on both branches. Shift its clock by 24 days for E and bind E's
own tally. Compare both final approvals and the service signatures.
For RC05 attempt to substitute each ballot for the required root
decision. Include the dual withdrawal in RC10.

Use days from t0. Install each accepted pack before its first use.
For every successor verify the exact previous raw digest. For G verify
the independent founding pin before admitting the first service act.
Set the circle threshold to three of five. In G require absolute
majority, participation four instead of the default three and member
ratification for `service.seed-directory/endorse`. Keep this rule
through E. Freeze each proposed body before its ballot. Configure
the initial org appointment from t0 through day 20 exclusive in G
and B. Use ordinary succession without a covering root power in the
control. Exercise C5 on a separately rebuilt variant. Refresh all
required evidence at each use. Keep the
[SI04 and SI08 clocks](../076-federation-identity-and-network-selector/service-evidence-implementation.md#corpus)
as separate runs, including their original negative cases. Do the same
for the direct, participant, overlapping-roster and founding variants.
Supply a permitted caller, the expected serving node and fresh
independent withdrawal and intervention coverage. Use the same
`cap-query` operation at each step. Label the following results as
pre-dial eligibility. Counting a response also requires [SJ06](../076-federation-identity-and-network-selector/service-evidence-integration.md#routes).

| Active head and check time | Inline claim | Original grant at use | Eligible official sources / weight |
| --- | --- | --- | --- |
| G at +5 h | `absent` | `not-requested` | 0 / 0 |
| B on day 17 | `official` | `official` | 1 / 2 |
| C on day 20 | `official` | `official` | 1 / 2 |
| D on day 24 | `absent` | `withdrawn` | 0 / 0 |
| E on day 45 | `official` for the new ID | `withdrawn` | 1 / 2 |

Check the original grant and inline entry separately. D withdraws the
endorsement only. A node or issuer withdrawal of the passport in a
separate run also defeats E's new endorsement. Count a community route
only under its own policy.

For a delayed startup, stage C at day 20 and activate it on day 22.
At day 20 B's named attestor loses authority. Require `use=refused`
with `projection/authority-lost` and zero official weight until C
activates. Discard old answers and use a fresh request on day 22.
Move C's signed handoff to day 21 instead. Even with a backdated
appointment, refuse carry at `authority/outside-window` and keep B.
Rebuild all dependent IDs, approvals, signatures, receipts, hashes
and pins when changing a base. Preserve a stale layer only when testing
that specific failure. Never splice owner examples into a new chain.

### F-05. Check C5 separately from the service vote {#c5}

Use the [P107 C5 rule](../107-guardian-powers.md#c5) at each transition.
Check both outstanding obligations and proposed changes.

1. Independently of the diff, replay the authenticated intervention
   history through the handoff under the rules and rosters at each
   base. Apply P107 §7.4 disclosure, conflict order and successive
   target states. Require the candidate to carry every resulting final
   lasting change or its authorized lift. Leaving a field unchanged
   cannot hide a missing fold. A pending gate cannot justify a fold.
2. Compare the authenticated predecessor with the candidate. Resolve
   custody changes by org and purpose, directory changes by node and
   document changes by role. Include absence, null and signed order.
   Apply the predecessor's powers even when the candidate deletes or
   weakens them. For each covered change require independent approval
   if its rule has a member gate or its `min-yes` exceeds the C2
   threshold. Check this even if every Guardian signed.

For each required decision supply the P107 intervention and P103
bundle offline. P107-003 owns the exact target encoding. Bind
`root/pack-digest` to the predecessor for a new change. Require
`power/key`, `target/ref`, `target/base` and `effect` to commit to
the typed coordinate, prior value and proposed effect. Recompute the
target from the diff. Check both P103 `decision/target` and the
`subject` digest of the intervention without `decision/bundle`.
Keep evidence detached, indexed by those signed coordinates. Avoid a
dependency on the final pack digest. Bind lifts to their original
interventions. Require the document adoption basis where applicable.

For an existing fold verify each link against its actual target base.
An authenticated final decision covering the exact change can satisfy
both checks. Require independent historical coverage for the relevant
powers, even for an empty result. A supplied bundle alone cannot prove
completeness. Keep live brakes separate. Neither service approval referenced by
`decision-refs` can replace a root change decision or vice versa.

**RC05 controls.** Use separate variants of G and B. In each, issue the
service evidence on day 16 before voting on the exact directory change.
Extend the appointment in G through day 90 exclusive. When voting,
open on day 17, close on day 24, disclose promptly and complete any
ratification by day 31. Issue B on day 32. Stop this branch at B.
Run strict verification after collecting the required evidence.

- With ordinary C2 of three of five require unanimous approval for
  directory changes. Repeat with a field floor of three and mandatory
  member ratification. In the latter case the gate alone requires C5.
- In a separate variant set ordinary C2 to five of five and founding
  C2 to three of five, with an unchanged circle and a unanimous field
  rule without a member gate. Use the predecessor's witness and set
  `until` to day 35. With three signatures and a timely receipt,
  require the field decision. At cutoff equality three signatures
  fail C2 even with that decision. With five signatures apply the
  ordinary threshold regardless of an optional receipt. Without an
  outstanding fold this last case requires no separate field vote.
  Test with and without the field decision in independent histories.
  Keep the service approval valid throughout these comparisons.

### F-06. Bound work before verification {#budgets}

Publish a finite supported composition before running the comparisons.
Bound the entire offline input, including indexes, pack history,
historical C5 coverage and review attachments. List every input's
owner, length, digest, context and dependencies. Derive required
objects from trusted policy and requested checks. Reject unowned
extras. An input manifest cannot set the verifier's limits.

| Accounting boundary | Meter |
| --- | --- |
| Pack | At most 1,048,576 raw bytes and 64 containers of depth per file. Include nested signatures once and the final top-level evidence. Recompute the [withdrawal reserve](../076-federation-identity-and-network-selector/service-evidence-baseline.md#capacity) on every change. |
| J | Keep [NR09](../076-federation-identity-and-network-selector/nymosium-policy-references.md#evidence) independent. Count uncompressed bytes before deduplication including the manifest, up to 16 MiB, 256 objects, 256 KiB per root target, 16 edges per path, depth 32 and 256 planned component checks under its purpose and authority rules. |
| Service | Apply the measured [SJ10 manifest](../076-federation-identity-and-network-selector/service-evidence-integration.md#manifest), including referenced predecessor packs, proofs, decisions, receipts and both status views. Charge required retained input on a warm cache too. |
| P107 and total | Apply P107-004 limits even to a standalone C5 proof. Bound total raw bytes, per-object bytes, count, history, depth and static checks across all inputs. Report each owner charge even for shared objects. Reuse physical verification only under the exact [signature comparison tuple](../076-federation-identity-and-network-selector/service-evidence-baseline.md#capacity) and within owner rules. |

Enforce ingress bounds before allocation. Separate admission inputs
from optional current-use checks. A failed use-only plan withholds
use. It cannot change a completed independent admission check.
For each requested operation build all applicable static plans
before the first signature check. Include root approval, every C1
assignment proof, applicable receipt and all offered signatures in
required objects. Count both components, including checks a cache hit,
early failure or quorum could skip. Use attempted checks only for
assertions. On a preflight failure start no signature verification.
Report the failing boundary and its native code. A check blocked by an
earlier step has no invented verdict.

For reproducible diagnostics read the candidate first, then manifests
and objects in canonical key order. Stop at a hard read limit.
Otherwise finish raw and shape checks needed to plan, then compare
plan failures in fixed order (J, service, P107, total). Retain each
owner's order, including [NR10](../076-federation-identity-and-network-selector/nymosium-policy-references.md#signature-budget)
and the S006 dependency order. Break ties by canonical input path or
manifest key after the owner's ordering. Compare all reached outcomes.
A missing current view affects only the dependent use check.

Measure complete signed bytes and work separately. Replace all active
grants together with their largest permitted withdrawals while carrying
all still-required older withdrawals. Repeat on roster changes. Refuse
a promotion without reserve before signing. Keep the accepted state and
independently verified withdrawals. Never truncate a proof to fit.

### F-07. Separate delivery from qualification {#dependencies}

| Input needed before D9 | Producer and boundary |
| --- | --- |
| Common and family fixtures | P105-005 supplies RP inputs first. P105-017 with P076-045, P106-002 and P107-001 extend them independently. P105-004 and P105-006 verify the assembled result. |
| Service and C5 evidence | P076-050 supplies the [SI manifest](../076-federation-identity-and-network-selector/service-evidence-implementation.md#case-manifest) and P076-052 supplies OA. [P076-051 candidate 2](../076-federation-identity-and-network-selector/service-evidence-integration.md#handoff) maps each isolated result to verified owner evidence, including P054-14 for count-time changes, P107-014 with P107-008 for member gates, both signed ranges and anchored admission replay. P107-003/004 also supply C5 targets, coverage and bounded verification. |
| Four policy references | P105-019 uses the P112-003 and P113-003 validators. Deliver the projection and measurements before the full wizard. |
| Capacity | Supply the composition to P105-014 and P104-019 before closing RC10. Only the root measurements of those tasks gate D9. |

No producer waits for P105-016 to close. End-to-end live identity
and signed-query qualification remain with P104-013 and P104-022.
Use verifiable signed inputs in the offline runs. Never inject an
owner verdict into the combined tests. Exercise member ratification
for service approval now. Reject `guardian/community-rotatable?` set
to true, D12 `decision-bundle` and unsupported selection modes while
their separate implementations remain deferred.

## Trade-offs

A singleton for a federation-wide role keeps resolution deterministic.
Adding parallel mandates later needs an explicit selector. Testing
combined inputs costs more than joining reports, but catches competition
for pack space and proof substitutions across owners. A missing live
view can leave an admitted directory temporarily unusable.

## Failure modes and acceptance {#acceptance}

Run the complete [RP](root-pack-baseline.md#acceptance),
[SJ](../076-federation-identity-and-network-selector/service-evidence-integration.md#acceptance)
and [NR](../076-federation-identity-and-network-selector/nymosium-policy-references.md#acceptance)
cases through their owners and repeat on the combined profile. SJ
includes every linked SE01–SE10 and SI01–SI10 subcase. Preserve the
original expected results at the same boundary. Re-sign surrounding
layers for semantic mutations. A refusal for the wrong reason fails.
Use independent profiles for siblings at the same version.

| ID | Owner coverage | Additional required observation |
| --- | --- | --- |
| RC01 | RP01–RP04, RP10, SJ09 | Run the canonical schema and Node mirror through Schema Gate. Strictly verify both signed controls in Python and Rust in both directions. Compare raw pins, canonical payloads, domains, nested signatures, extensions, Unicode, selector, roles and route order. Replay SJ09 partials across approval references. Reject a draft at signed ingress and an old development pack under the new reader. |
| RC02 | RP05, SJ02 | Compare all twelve resolved roles against an independent expected table. Fit all twelve in one policy in a shape test. Refuse an unknown purpose, two rules for the same purpose in one policy or an unresolved reference. Run signed split and shared rosters. Reject a duplicate singleton across orgs, an unpaired Messaging rule, bad Agora bounds, a missing electorate and either rebuilder mismatch. Repeat the P105-017 optional mandate and withdrawal checks. |
| RC03 | RP06–RP07, SJ02 | Verify C1 bare, wrapped, both and promotion. Remove each proof separately. Exercise a timely predecessor witness, equality at `until` and an absent receipt with reduced and ordinary signatures. Founding 2-of-3 does not satisfy ordinary 3-of-3 service custody. Test both supported D12 paths, a wrong selector and D11. Reject disabled C2′ even with a service vote. |
| RC04 | SJ01, SJ03, RP04 | Run the single and dual G to B controls. Reject a missing org vote, swapped roles and a changed roster under the original pin. Compare G4 and CLI resolution of three vs four participants, three yes with and without abstention, the SJ03 ratification controls and both org signatures. Omit then mask an exact service override. Exercise both warm-up phases, a dangling mandate, an expired appointment, an altered nested proof and a ratchet violation. Change only a custody rule in a valid pack and require failure under the original signatures. |
| RC05 | SJ03–SJ04, RP07 | Run the [C5 controls](#c5). Remove or swap the two approvals and change only one alias. Reject a pending fold, missing historical coverage, an unrelated lift and a changed document without its basis. Omit a final change by copying the predecessor entry. Require refusal even with an empty field diff. Replay two successive changes and a losing competing decision in either arrival order. Accept the final winning state or a valid lift. A brake survives changed keys, routes and grant IDs. |
| RC06 | RP08, SJ01, SJ05–SJ06 | Run the signed two-alias directory through admission and restart. For a verified answer require one trust entry, one observation and total weight two even with the same authenticated embedded node on another route. An unbound local copy adds nothing. Test independent directories and conflicting offers. A stale alias, wrong peer or invalid query answer adds no weight. Repeat the P054-14 attempt bound and SJ05–SJ06 races with an offer withdrawal and an off-feed rejection. |
| RC07 | SJ04, SJ07–SJ08 | Compare B through E, the delayed C startup and the gap. Restore the last org pin across absence and distinguish first verification during a contest from a later dispute over a verified withdrawal. Replay the original SI08 chain after expiry. Drop each status view separately. Expect `use=unverified` with `projection/stale-view` on otherwise eligible requests. With a verified withdrawal expect `withdrawn` even during an incomplete refresh. Reject omission of the unexpired withdrawal. |
| RC08 | RP09, NR01–NR08, NR10 | Run G and D with actual validators and AP01–AP02. Compare G4, G5, signed import, loader and consumer at shared stages. Synthetic pins fail activation. A substituted view, unauthorized revision or missing evidence blocks the proposed set despite valid service proof. Recheck changes between review and signing. Compare only permitted disclosures. In Responsibility reserve a synthetic marker on day 18. Across D and E keep the original deadline. Check one tick before day 62 and erase at that cutoff. |
| RC09 | RP06, SJ07–SJ08, NR11 | Re-sign D with one corrupted signature component on its withdrawal. Separately supply the issuance target with changed canonical bytes under D's unchanged pin. Expect S006 `signatures/invalid-signature` or J `digest-mismatch` respectively. Each leaves C and its pins intact. Independently deliver the valid withdrawal against C and require zero official weight. Admit the corrected D. Interrupt valid startup before and after commitment. Compare replay, restart and older-backup recovery against a continuous reader, including accepted floor, pins, status progress, remedies and no fallback after evidence loss. Replay SJ07–SJ08 across the owner commit and a lost cursor. |
| RC10 | RP01, RP10, SJ09–SJ10, NR09–NR10 | Measure the joint chain, both full ballots, nested vote, SJ10 ranges and journal evidence, withdrawal reserve and each offline boundary at the limit and one beyond. Repeat cold, warm and in permuted input order. With bad pack approval and 128 planned signature pairs in J expect `pack-approval`. With 129 pairs expect `over-budget` before signature work. Exercise 257 directly on the same counter. Exceed both J and service plans and report J first. With J within bounds expose the service excess at `dependencies/over-budget`. Reject an oversized recovery with a correct raw pin and preserve the previous output and head. |

## Open questions

Which roster, history and withdrawal combinations fit with the full
offline proofs? Require the combined RC10 run alongside measurements
from P105-014, P104-019, P107-004, SJ10 and NR09. An unsupported
required positive case blocks D9. Route a format or limit change
back to its owner before repeating the run.

**Additional comparison if P076-048 r2 is selected.** Retain
G with r3 as the original control. For RC08–RC10 repeat the J
portion with the [r2 authorizations](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-transition),
including fresh r4 and an authenticated change from r3.
Compare staged and surviving authority after interruption.
For the signed change and grant-key rotation start a separate
federation with the full J1 already pinned in M/1. Keep that
pin in M/2. With the original, narrower M/1 refuse the change
even if both signers agree. Pack D's ordinary issuance revision alone
cannot change the profile. Test an unexpired r1 prefix without
the update at the first new cut. Check the old reader's loss
of issuing authority separately from pack chain verification.
In [failed switch trials](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-recovery-tests)
repeat RC08–RC10 on both histories. Compare the linked correction
from the original predecessor with succession through the approved
intermediate pack. Replay the same incompatible pins with and
without a signing quorum. Contrast a valid successor with stale
local evidence. Only the pinned contradiction proves failure
in these trials. Include each required decision and retirement
proof in its owner's budget. An offline reader missing the
intermediate pack cannot select the shorter chain on its own.

Under [the r2 boundary controls](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-boundary-tests)
repeat RC08–RC10 with two continuing policies. Leave the last r1
position open for only one and withhold D1. Separately require
room for the correction before D1. Compare 248 and 250 other
checks with all other limits satisfied. The direct transition
fits in both runs. Only the former leaves room for D2.

Use the ordinary three-of-five rule without roster changes.
Compare two valid assemblies of the same payload. For RC08
require both offices to stage only the [selected raw file](../105-swarm-genesis-founding-ceremony.md#nymosium-file).
Verify the separate predecessor mandate and ordinary quorum.
Test [F008](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-choice-tests)
with a lost proposer and a prior vote carried into a new round.
After a double proposal distinguish a sole possible file from
a proved quorum. Verify the [pinned site keys](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-file)
and full duty sets before accepting statements. Test wrong keys
and swapped purposes. Replace a lost front, checking the incoming
assignment and exclusion of its predecessor. In a dispute require
closures from the sites appointed for that position, including
any removed later, subject to [F017](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-exclusion).
Keep every known pin. Withhold staging of Z on an incomplete X.
Separately prove the loss of L before signing. Require a distinct
exclusion purpose and the ordinary quorum of X's predecessor.
Recover the signatures from Guardian closures without knowing Z.
Keep X on a possible quorum but require actual proof to proceed.
For RC09 lose the selection reply and restore a stale copy.
Reject a continuation linking the other file even under valid
signatures. At first startup and after restore supply the X to Z
chain from [Intermediate step and Complete history](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-choice-tests).
Omit the last X statement alone. Defer Z at signed import and
startup without advancing the floor. Supply the missing statement
under its original key and duties. Start Z without activating X
or contacting its former front. Repeat with the three other
statements and a valid exclusion instead. Admit only Z, with
replacement and all its duties proved. Two missing sites defer.
Require the applicable phase separately for X and Z. Block startup on
a missing or mismatched comparison between offices. Include
an ordinary node outside the offices.
Start that node offline on a complete comparison with one silent
front. Defer at the offices if their current coverage is missing.
Race the last statement against closure. With no site started,
require either a full set or a verified F017 exclusion with all
other statements to establish the file. Test both orders on
restore and refuse a comparison across phases. A full first
set remains sufficient after resolution on that file.
Distinct accepted pins stay suspended.
With one pin replay [interrupted reconciliation](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-choice-tests).
Build the common record in both arrival orders, require the
same result and carry only post-fence votes. In the 2/2 split
repeat without either quorum proof. Fence every designated site
at that position and restore after a late vote completes the
old losing quorum.
Keep the resolution. Distinguish an old selection with an
incomplete comparison from a complete set contradicting a site
closure. In the first case check the resolution and its new set.
In the second suspend the chain in both arrival orders, including
after restore.
Repeat [F016](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-evidence)
at X with Z active. Retain and report a late proposal or vote
from a former Guardian and a rival statement from a former
front. Keep serving with only partial support for Y. Rebuild
the evidence across restore. Complete Y using statements in
the closures and late evidence. Suspend X and Z on that last
statement or on proof of another accepted file. Conflicting
closures alone cannot reopen established X. Repeat without an
established file and keep the open dispute suspended.
For RC10 charge three dual votes as six chain checks and count
them in the total. In NR09 Site cost add eight or ten checks
for four or five dual site statements at startup. Count one
statement with two duties once in the same context. Charge each
required phase, closure, possession proof and other dependency
at its actual stage under the applicable limits. Bound the work
before D1 without requiring future statements at G4. Check the
site and vote subtotals of 14 and 16 separately from the total.
For the two-step chain verify 28 with four sites at both steps
and 30 with five at Z only. Charge 18 or 20 for a single step
with one exclusion, respectively for four or five sites, before
the separate loss evidence. Verify 32 for four sites at both
steps with one exclusion at X. Check bounds with the full
history, including late evidence, before starting verification.
Retain the original RP10 comparison with identical records.

For RC08–RC10 compare the pinned [late skip power](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-late-skip)
and retirement arrangement offline. At recovery compare the
terminal K1 evidence with a prefix missing G2 ordered at 86200.
Repeat the [return controls](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return-tests).
Distinguish exclusion of K2, a final head after K2 could sign
and continued K2 authority under the same approved target.
Preserve the accepted intermediate pack wherever it exists.
After a lost reply check G2 ordered at 86405 on both paths
with active K2. A new pack cannot establish a missing suffix.
For [empty epochs](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests)
compare the same approved target with continuous K2 and with
a return at 150000. Expect identical late skip power at the
loader. At signing defer on an unresolved G2 in either history.
Keep the loader verdict separate from the service traces for
a lost reply and a missed cut. Compare first permitted use of
G3 at 173100 and 173400 respectively with the other guards valid.
For [F009](../076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-confirmation-tests)
verify the registry appointment and handover plan offline.
Compare eligibility with an independent operator. Reject shared
control of registry and grant signing even through recovery.
In service check the issuer copy and reporting on every mismatch.
Measure append, confirmation, closure, suspension and missed cuts
there. No live future proof at G4.
An expired grant request cannot fill the position.
Charge the actual evidence at the stage that verifies it.
No earlier stage can require a future head.
Require the corresponding NR09 report before D9. Keep the r1
service fixtures and all original budgets.

## Next actions and implementation recommendations {#handoff}

1. Share unsigned inputs and expected tables first. Reuse P105-005
   parsers, P104-020 records, P105-004 strict assembly, P105-006
   continuity and P105-017 mandate checks. P106-002 and P107-001
   supply the remaining schema cases. P107-003/004 supply C5 inputs.
   These deliveries can proceed before the RC report.
2. Start with G and B. Reuse S041 for admission, S006 for decisions,
   S031 for observations, P107-014 for Guardian votes, P076-052
   for org votes and P105-019 for the policy projection. Then run the
   complete chain and negative cases.
   Do not add a combined verifier that duplicates the owners. Supply
   the same G4 projection to P105-008. Defer the full wizard run to
   its owner. No live network is needed for offline review.
3. Attach RP, SJ and NR reports and repeat their checks as mapped
   above. Require the [signed pack measurements](../105-swarm-genesis-founding-ceremony.md#pack-size-acceptance)
   from P105-014 and the root slice of P104-019, the SJ10 service
   report and the [P105-019 report](../105-swarm-genesis-founding-ceremony.md#nymosium-measurements).
   Compare predicted and actual bytes, planned and attempted checks,
   first overflowing cases and remaining capacity per boundary.
   Include 1,048,575, 1,048,576 and 1,048,577 bytes through ceremony,
   startup and archive recovery, plus the trailing-space variant.
4. Retain the synthetic inputs and a replay manifest per RC case.
   Pin source revisions, schema and build digests, exact commands,
   clocks, initial trusted state, inputs, mutations and expected vs
   observed decisions by reader and stage. Include failure codes,
   surviving authority, recovery state, weight and owner evidence.
   Keep restricted evidence with its owner. Export no keys with
   signing capability, private rosters, case state or live markers.
   Use only public synthetic role identities for OA fixtures.
5. Require a reviewed pass for every case and the coordinated D9
   change to canonical schema, Node mirror, readers, bundled pack
   and independent pin. Keep old bytes and pins in historical tests.
   No dual reader. Positive C2′ awaits P107-009, community selection
   P107-010 and technical issuance P107-012. Reject unsupported modes
   now. Live network qualification, DHT discovery and hardware trials
   keep their own gates.
