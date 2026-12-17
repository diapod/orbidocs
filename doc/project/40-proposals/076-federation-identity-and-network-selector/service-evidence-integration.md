# P076-051 – Integrating official service evidence

Status: **Integration contract candidate 1, 2026-12-17.**

Based on: [predictable operator configuration](../../10-challenges/091-predictable-operator-configuration.md),
[P076-049 frozen revision 3](service-evidence-baseline.md#revision-3),
[P076-052](organization-service-decisions.md#decision) and
[P076-050](service-evidence-implementation.md#result).
The [owner tracker](../076-federation-identity-and-network-selector.md#service-implementation)
remains open. F-01–F-07 here address integration. No run or measured
limit is claimed.

## Executive summary

A new node verifies the pack that introduced a directory. Before
counting an answer it checks whether that directory can still act for
the federation on this request. A later withdrawal can leave the pack
valid and the directory with zero official weight. The same outcome
must survive restart and recovery from an older archive.

Run [SJ01–SJ10](#acceptance) through the ceremony, daemon and directory
owners with signed inputs. Deliver the r3 results and measured
offline limits to [P105-016](#handoff) before D9.

## Context and problem statement

P076-050 isolates the service verifier with supplied decision and
status facts. Its success cannot establish how a node obtains those
facts, resolves conflicts, or notices a change while a request is in
flight. A persisted official label would obscure those transitions.
Keep each fact with its existing owner and recompute the decision at
the point of use. Reuse the existing services and root fields. Each
owner defines its own authenticated evidence. Use the
[service signature domains](service-evidence-baseline.md#bytes).

## Integration decisions

### F-01. Two independent status views {#freshness}

For current official use require both views below, including for a
direct mandate. For historical admission require the proofs for the
signed transition itself. A stale live view cannot reject that history.

| Owner | Scope and evidence |
| --- | --- |
| [S031 / P025-013](../025-seed-directory-as-capability-catalog.md#service-feed) | Passport and endorsement withdrawals in this lineage. For an org ballot include known competing results and contests for its exact target. Verify each source through its advertised head, including all pages and target proofs. Bound the maximum age by P025 §5. |
| [P107-004/014](../107-guardian-powers.md#service-powers) | Decisions affecting this lineage, directory, attestor and service. Verify the intervention history, including interim and final outcomes, gates, expiry and lifts. An approval bundle alone cannot establish the absence of a brake. |

For each view pin the required sources, their authority, covered
families and scope, and a finite positive maximum age in trusted
local policy. Keep separate checkpoints per source and scope. Bind
each to the policy revision, authenticated head (position and digest),
evidence time and last verified coverage. Require a verified extension
from retained history or a complete replay from a trusted starting
point. For an empty result require the same authenticated coverage.
A cursor, local fetch time or serialized `complete` flag cannot supply it.

For the offline trial pin a distinct head signer for each view,
independent of the service under review. Each owner supplies a
versioned proof and test vectors for the signed bytes, signature
domain, expected keys and ordered range encoding. Authenticate the
header separately from its pages. Bind source, Genesis, view, scope,
range start, position, head digest, range length, range digest and
observation time. Reconstruct the complete range from the trusted
start through that head. Verify the underlying acts separately.
A head signature cannot authorize an intervention or withdrawal.

A [P107 §7.4](../107-guardian-powers.md) disclosure receipt, including
[P106 log inclusion](../106-federation-software-sovereignty.md#updates),
proves publication of one decision. It cannot certify completeness.
Include decisions disclosed through other admitted channels in the
local view even if a checkpoint omits them. Require coverage from
every pinned source. A transport such as Messaging need not prove
that no other messages exist. The report must identify how each
owner establishes coverage and what a withholding source can hide.

For an org ballot use the S031 view to carry competing evidence.
Bind it to the same org, target and base. Verify it through P103-019.
Retain verified evidence arriving by other channels as well. A trusted
head covers its source only. It cannot prove that no ballot was
concealed. A conflict learned after admission affects current use.
Replay admission with its original inputs. Keep P107 responsible
for Guardian conflicts.

At trusted `now` require `evidence-time <= now < evidence-time + max-age`
for every required source, subject to any earlier evidence expiry.
Keep the **highest authenticated head** separate from the **last
fully verified checkpoint**. For the offline profile each source
attests one head per observation instant.

1. Check the header against the pins, scope and trusted time first.
   An invalid signature or future observation advances neither record.
   Persist a higher authenticated position, digest and observation
   time before processing pages. Block positive use while coverage
   is missing, even across restart and while the old checkpoint is
   still fresh.
2. Ignore a delayed copy of a known prefix with an earlier observation
   time. A decrease in position in signed time order is a rollback.
   A different digest at the same position, two heads at one instant
   or a broken extension is a conflict. Preserve the discrepancy
   and withhold use pending independent reconciliation. Never pick
   a fork by timestamp.
3. Advance coverage only after verifying the complete range and its
   continuity, including any pending head. Only a strictly newer
   authenticated observation can refresh an unchanged head. Neither
   an alias nor a repeated page can do so. A timeout before any new
   header leaves the previous deadline and any pending gap intact.

Apply independently verified withdrawals immediately, even from
a partial refresh. Never clear a known brake on omission. Follow the
[P076-050 reason order](service-evidence-implementation.md#result).
With missing status policy, incomplete or stale coverage alone, return
`unverified` with `projection/stale-view`. A verified target withdrawal
still gives `withdrawn`. Missing historical approval evidence instead
blocks the affected historical check at `dependencies/missing-proof`.
Apply [withdrawal precedence](service-evidence-implementation.md#withdrawal-precedence)
separately to an identified target. Preserve each dispute and its
provenance even if a verified withdrawal decides current use.

For first start supply independently pinned sources or an offline
export verifiable against those pins. Never query directory D to
establish D's own authority, even through a different alias or an
embedded instance. Acquire missing material separately. Neither
offline reader may fetch it. Without independent coverage the node
can replay the pack and use permitted local functions. It cannot
count D as official.

### F-02. Count independent observations of the same offer {#identity}

Use these keys after verifying the inputs. Derive the issuer from the
original passport even when the node withdrew it.

| Question | Key |
| --- | --- |
| Which directory answered? | Verified Genesis pin and expected directory node ID |
| Is the passport ID already bound? | Genesis pin, issuer ID and passport ID |
| Which signed offer did it observe? | Passport key above and digest of the complete signed v3 passport |
| Which endorsement was withdrawn? | Genesis pin and exact v2 target act ID |

[S031](../../60-solutions/031-seed-directory/031-seed-directory.md)
must check [binding conflicts](service-evidence-implementation.md#cache)
before merging observations. A conflicting digest at one bound key
cannot form a second offer. Different issuers may reuse the same ID.
For each query group matching verified offers and then count distinct
eligible sources within each group. Apply the same source identity
to subject queries while retaining their own result comparison.
Separate the directory's own service proof from the offers it reports.

Reuse [P054-14](../054-user-maintained-federated-seed-directory.md#directory-source-identity)
for routes, embedded identity, query modes and weights. Replace the
v1 ID-only merge and withdrawal keys on the revised path. Neither
an endpoint nor a bare passport ID can stand in for these keys.

### F-03. Recovery without loss of newer facts {#recovery}

Extend S041's existing profile recovery checks. Compare authenticated
archive inputs with independently retained state in the same lineage
before publishing any current result. Keep the following with the
respective owners.

- S041 retains the accepted head and version floor, actual predecessor
  chain, founding receipts and admission evidence for carried acts.
  Commit the [proposed pin change](service-evidence-implementation.md#continuity)
  only with the accepted head. Keep each org's last roster pin across
  absence. A gap in retained history cannot establish a first pin.
- S031 retains passport bindings, verified withdrawals, authority for
  detached acts, known org contests and competing outcomes, source
  checkpoints and evidence for the
  [nondecreasing compaction floor](service-evidence-baseline.md#capacity).
- P107 retains verified interventions and checkpoints, including final
  decisions superseding interim observations, lifts and cooldowns.

Replay signed packs in order. Never lower a retained floor or select
between divergent histories by wall time. Merge validated negative
facts independently of candidate acceptance. An invalid successor
leaves the old head and pins intact. Commit an accepted head with its
replay evidence. For both views recover pending heads and unresolved
conflicts alongside complete checkpoints. Across stores, withhold
official use until each owner's inputs match the recovered lineage.
Interrupt and resume at each durable boundary. Replaying a checkpoint
twice changes nothing.

Before deleting a withdrawal persist proof of a trusted time floor
at or beyond the target's exclusive expiry. Enforce that floor on
restore. A clock below it cannot authorize use or compaction. When
newer retained state is unavailable, an old archive alone cannot
prove currency, even within its original freshness interval. Require
an independent recovery anchor for the accepted lineage, trusted time
and fresh status coverage established after the loss. Never use the
archive as its own anchor.

### F-04. Recheck before counting {#use}

Pass [S006](../../60-solutions/006-capability-binding/006-capability-binding.md)
a consistent set of verified facts and one trusted instant per
evaluation. Bind the request, operation, caller, expected peer, scope,
grant, accepted head, effective rules, both status views and local
policy. The adapter owns time, I/O and committing the result.

Check eligibility before scheduling. At the point of counting, verify
the answer against the original request and expected source. Evaluate
current use again, including earlier observations contributing to the
same quorum. Fence the count against changes in those inputs and the
next time boundary. On change discard the stale decision and evaluate
again within the original request budget. If the answer no longer
matches or the budget runs out, give it no weight. Never redial to
shop for a different answer. A restart invalidates pending work.

An appointment ending between aliases or during a single request
removes that grant's weight. A verified continuous renewal may restore
use on a fresh evaluation. A directory suspension stops all attempts.
A service brake stops official reliance across grants and routes.
Never downgrade a failed official request to community use.

### F-05. From a vote to an official directory {#votes}

Use a separate signed lineage and a day-scale clock for
[P107-014](../107-guardian-powers.md#service-powers). Keep the direct
SI04 and SI08 second-scale clocks unchanged. Exercise the following
sequence with all other time windows covering their required checks.

1. Pin Genesis G with five Guardians and a separate 2-of-3 org.
   Require a vote to endorse a directory. Set the participation quorum
   to three by default and four for this capability, with absolute
   majority adoption. Configure a seven-day ballot and a seven-day
   community ratification window on the exact rule. Supply the
   P107-008 electorate.
2. Issue the v3 passport after G. Freeze the proposed act dated day 16
   before opening on day 1. Compile the exact override through
   [P103](../103-electum-decision-and-voting-substrate.md).
   Close on day 8 with three yes and one abstention. Verify the
   witnessed `full` bundle, timely disclosure and successful member
   decision by day 15. Check [both target bindings](service-evidence-implementation.md#decision)
   and the effective rule at each required time.
3. On day 16 verify two independent service signatures over the
   act including `decision-refs.guardian`. Introduce it in B on
   day 17. Verify the vote again from the supplied bytes. Neither
   the org signatures nor approval of B substitutes for that vote.
   With only the org appointment changed to end on day 16, rebuild
   the lineage and approvals. Check the detached act under G on
   day 16 before attempting inclusion in B. Require refusal at issue
   even though the vote cleared. A failed carry on day 17 would
   leave the issuance check untested.
4. Exercise [interim and lasting brakes](../107-guardian-powers.md#provisional),
   lift and permanent withdrawal in separate runs. Require an
   independently verified decision for a gated withdrawal. Follow
   each intervention across signed route and roster changes. Apply
   C5 to covered root changes. Never fold an approval into a general
   mandate or let a new pack silently clear a brake.

**SJ03, dual approval.** Repeat from a separate G with the fixed
15-member [organization rule](organization-service-decisions.md#rules)
for `service.seed-directory/endorse`. Keep the two-of-three custody
and the Guardian ballot above. Open distinct ballots on day 1 and
close both on day 8. Use eight yes, three no and one abstention for
the org. Check its pinned instance and witnesses. Supply witnessed
final approvals by day 15. On day 16 sign both `decision-refs` entries
together. Rebuild all pins and signatures. Compare one source of
weight two through its two aliases with the Guardian-only control.

Repeat with only the Guardian switch set to `direct`. Require just the
org approval. Then remove the org rule and its empty containers.
Rebuild from Genesis for each control. With no approvals omit the map.

For SJ04 configure a dual withdrawal in G for a separate branch.
Add the org revoke rule from the example for the directory, select
the Guardian revoke rule and keep threshold custody. Extend the org
appointment to day 30 exclusive. Open both withdrawal ballots under B
on day 18. Close the org vote on day 21 with eight yes and the Guardian
vote on day 25 with three yes under `electorate-majority`, seven days
and no member gate. Verify final approvals by day 26. Sign the frozen
withdrawal dated day 27. In a separate standalone replay omit B and
authorize both acts under G. Deliver the withdrawal before the grant
on restore. Require its own approvals without the target's ballots.

Verify the [OA cases](organization-service-decisions.md#acceptance)
with real snapshots and signed bundles, including a failed carry
after the roster changes. Repeat [SI05/SI07](service-evidence-implementation.md#controls)
with a single authorized revoker and the ordinary snapshot threshold.
Reject a vote substituted for C5.

Use P105-004 predecessor mode for successors. Reuse the G4 review
projection for the CLI. The wizard assembles Genesis only. Recheck
changed evidence and time before signing. Compare the selected
subject, bounds, custody, resolved rules, approvals and remaining
brakes with the loader's independently verified results.

#### SJ03. A route change during the ballot {#base-change}

In a separate G use the [Agora rule](organization-service-decisions.md#rules)
with `endorse` set to `direct` and ordinary two-of-three org custody.
Use a detached `agora.relay` grant for `topic-records`. Keep the passport,
appointment and service keys valid throughout. Freeze the body under G
for issue on day 16. Use the 15-member vote on days 1–8 with the
same tally as the dual case and finality by day 15.
Compare two runs with complete evidence and fresh status views.

1. **Before admission.** Activate a signed successor H on day 4.
   Change only an unrelated community directory route. Satisfy all
   pack checks including any applicable C5 requirement. On day 16
   refuse first admission of the G act even with the matching final
   org decision and both service signatures. Keep H. Rebuild under H
   for day 32. The act ID changes. Refuse the old approval for that ID
   even with fresh service signatures. Accept with a fresh vote on
   days 17–24, finality by day 31 and signatures over the new reference.
2. **After admission.** Admit the original grant under G on day 16.
   Retain verified admission evidence. Apply the same route edit in
   a successor issued and activated on day 17. Recheck the handoff.
   The original grant remains official without a repeat vote.

In the dual directory case also insert H on day 4. Build B on H
with valid pack signatures but the original G act and both approvals.
Refuse B and keep H. Repeat both ballots under H on days 17–24.
Complete all gates by day 31, sign the new act on day 32 and admit
the rebuilt successor on day 33. In separate trials reuse either G
vote, re-sign the service act and pack and require refusal.
Replay each branch offline with the same admission facts.

### F-06. Bound the complete offline input {#manifest}

Reuse [P032 bounded verification](../032-key-delegation-passports.md#shared-verification-operations)
and the [P076-048 manifest pattern](nymosium-policy-references.md#evidence).
Index exact bytes by family, purpose, digest, byte length and dependency
digests. Preserve raw pack pins and family-specific canonical digests.
Derive required entries from the candidate, requested checks and
independently trusted inputs. The manifest cannot appoint a source,
change limits, supply a verdict or omit a required edge. Derive
historical dependencies from the signed chain. For current use add
the status sources required by policy and independently retained
facts, including withdrawals absent from the candidate. A missing
current view cannot invalidate a complete historical check.

Resolve the [SI evidence index](service-evidence-implementation.md#evidence-index)
against the complete graph. Preserve the many-to-one relation from
receipt variants to a role and specification. Include competitors
through the authenticated owner views even when the act omits their
digests. Verify all branches before selecting the winner.

Include predecessor packs, admission and time receipts, authority
history, owner proofs, fixed rosters, instance and witness descriptors,
decision-bound snapshots, both roles' full bundles, competing decisions
for the same targets, status checkpoints and their supporting pages.
Count locally retained inputs needed for replay even on a warm cache.
Keep the candidate pack under its own raw limit. Charge referenced
historical packs to the external budget as well as checking each pack
individually. Never recount nested inline proofs as detached files.

Publish a finite profile with units, supported rosters and history,
then measure the largest supported normal and withdrawal-heavy cases.
Use separate limits for total bytes including the index, bytes per
object, object count, longest dependency path in edges, retained
history length in packs and static component verifications. Count
distinct required objects once by family and digest. Charge shared
bytes once but check every required role and take the longest path
through a shared object. Reject duplicate entries, conflicting
lengths, cycles and unreferenced material.
Enforce raw caps before allocation, then use the
[static plan](service-evidence-baseline.md#capacity) before crypto.
Only the exact comparison tuple there can share a signature check.
Count both components of each composite signature. Keep P107-004
bundle limits and P076-048 policy limits independent.

Supply the signed composition and withdrawal reserve cases to P105-014
and P104-019. These owners measure whole packs, including replacing
all active grants and carrying prior unexpired withdrawals. Never
truncate a history or raise an admission limit to make a run pass.

### F-07. Evidence and owner handoff {#handoff}

| Owner | Evidence required at the boundary |
| --- | --- |
| [P076-050](service-evidence-implementation.md#acceptance) | [SI01–SI10 manifest](service-evidence-implementation.md#case-manifest), both readers, producers, schemas and mirrors. For each substitute cite the actual evidence, its owner and the SJ step replacing it. No test verdict reaches integration. |
| [P076-052](organization-service-decisions.md#handoff) | OA01–OA10 signed inputs, independent org and Guardian decisions and offline failures. Repeat OA01–OA06 in SJ02–SJ04, OA06 in SJ07, OA07–OA09 in SJ04 and SJ08, OA10 in SJ10. |
| P076-051 | Execute every [SE01–SE10](service-evidence-baseline.md#acceptance) requirement through SJ01–SJ10. Supply signed cases, verified feeds and decisions, ceremony and loader results, recovery traces and measured detached limits. |
| [P105-016](../105-swarm-genesis-founding-ceremony/root-pack-integration.md#handoff) | Repeat on the complete combined schema with other purposes, G4 review and the measured SE10 composition before D9. |
| P104-013 and [P104-022](../104-post-quantum-cryptographic-migration.md#query-attestation-digests) | Qualify live registration, peer identity and signed queries separately. Supply signed advertisement and query fixtures to the integration owners ahead of live qualification. |

For every run record revisions, build and schema pins, reproducible
commands, fixture and manifest checksums, initial retained state,
policy pins, clocks and ordered events. For each requested check
compare expected and observed [P076-050 fields](service-evidence-implementation.md#result),
stage and reason, verified coordinates and signer sets, accepted head,
source count, weight, route attempts, checkpoints and durable changes.
Label a pre-dial eligible source separately from a counted response.
Record owner, case ID and outcome for each subcase, including blocked
runs. Retain the public synthetic inputs and redacted reports without
private keys, live participants or sensitive local paths.

## Trade-offs

- Independent status sources add a bootstrap dependency. The node can
  still validate history offline when current official use is blocked.
  Completeness is relative to the pinned sources and time bound.
  Collusion, delayed disclosure and events after the checkpoint can
  leave a fresh view unaware of a decision.
- Rechecking at the count costs work. Reuse exact signature checks
  while recomputing eligibility. A cached label would outlive the
  mandate even when no new pack arrived.
- More retained evidence increases recovery cost. A node unable to
  reconstruct it must report what is missing and withhold reliance.

## Failure modes and acceptance {#acceptance}

Use the [SI corpus](service-evidence-implementation.md#corpus) on a
separate synthetic lineage. Preserve the three P105-005 examples.
Replace every fixed owner verdict with verifiable evidence. Fixed
signed P014 advertisements and P104-022 answers are admissible inputs
to real readers. Injecting the result of either check is forbidden.
Run the entire linked SE case including negative variants. The rows
below add integration checks. Re-sign outer layers after semantic
mutations. A failure at an unrelated stage does not pass.

| ID | Coverage | Required observation |
| --- | --- | --- |
| SJ01 | SE01, SI01 | Register D with its matching advertisement, v3 scope and direct endorsement. At 15 admit B with one eligible official source. Reject stale or substituted advertisements at registration. Repeat the two-caller and Agora cases. A route change preserves the grant. Renewing scope requires a new grant. |
| SJ02 | SE02–SE03, SI02–SI03 | Run separate and shared org rosters through strict assembly and startup. Distinguish wrapped and bare C1, timed founding succession, ordinary org signing and voting. Refuse one missing service signer despite unanimous pack approval. |
| SJ03 | SE04, SI04, SI07 | Run the [day-scale vote](#votes) and compare [route changes before and after admission](#base-change). Three yes alone fail the override. A fourth voter abstaining meets quorum. Require ratification before issue. Reject substitution of the default rule, a late gate and a changed target. At the appointment end require `authority/outside-window` even with timely approval. |
| SJ04 | SE05, SE07, SI05–SI07 | Deliver interim and final bundles in both orders. Exercise overlapping brakes, cooldown, lift, expiry, rotation and a replacement grant. A late interim cannot restart a brake. Deliver the same valid withdrawal twice before delivering its target grant. Suppress that ID once. A lift never clears the withdrawal. |
| SJ05 | SE01, SE05–SE06, SI01, SI05 | Run the [offer collision](#offers) through registration, withdrawal, merge and restart. Require both arrival orders and both issuer and node withdrawals. |
| SJ06 | SE06–SE07, SI04, SI06 | Run the [route and time checks](#routes) with two aliases and an embedded source. Compare quorum, weight and preferred mode. Refuse a wrong node, altered request, v1, partial or missing proof on the signed path. |
| SJ07 | SE05–SE08, SI04–SI08, SI10, OA06 | Vary [freshness](#status-cases) one view at a time. Missing coverage cannot authorize use. A verified withdrawal takes effect despite an incomplete refresh. Preserve admission. |
| SJ08 | SE07–SE08, SI02, SI04–SI08 | Run the [recovery sequence](#restore) for participant and org. Compare cold replay, restart and restore with the reader following each transition. |
| SJ09 | SE09–SE10, SI06, SI09–SI10 | Exchange exact signed inputs both ways between Rust and Python. Compare CLI, loader and Schema Gate at their respective boundaries. Keep v1 on historical readers. Reject a weaker proof under a cached ID, swapped domains, duplicate members and stripped nested proofs. |
| SJ10 | SE10, SI10 | Measure the [manifest](#manifest) and run the [boundary cases](#limits). Hand off signed packs, counts and pins for the separate whole-pack measurements. |

### SJ05. Same ID, different offers {#offers}

D (weight 2) reports issuer X's offer and E (weight 1) reports
issuer Y's offer with the same passport ID. Use distinct serving
nodes under the same capability. Both offers are valid. Neither
offer reaches `min_success = 2` or `min_weight = 3` in separate trials.
Have E also report X's exact offer. X now passes both. Withdraw X's
passport. No X grant survives. Y remains eligible and passes both
once D also reports Y. Both directories retain their own authority.
Repeat with one issuer and two verified digests at the same ID. If
first seen together, bind neither. With a prior binding, preserve it
and reject the conflicting offer. Apply SI05 in both orders. No
rejected duplicate can clear a withdrawal.

### SJ06. Route and time checks {#routes}

Run the [P054-14](../054-user-maintained-federated-seed-directory.md#directory-source-identity)
source checks on capability and subject queries. Two aliases and an
authenticated embedded D give one source of weight 2. An unbound
local copy adds nothing. In preferred mode stop after a valid empty
result. A directory suspension permits zero attempts. Use `cap-query`
for the official signed path. Check D's v2 proof against the original
request, result and trusted time. Verify the signer against the node
descriptor in D's passport. The subject query tests source grouping
under its own policy. It gains no v3 operation.

Under SI04 dispatch at 19 and count at 20 with an answer valid past
20. Require zero official weight and `projection/authority-lost` with
B unchanged. Repeat across failover and while holding D's reply for
E. In separate trials dispatch at 17 and count at 19. At 18 withdraw
D's grant or suspend its service. Expect `withdrawn` or `suspended`,
respectively. Both remove D's weight without withdrawing the offers
that E also reported. Separately expire only the answer at 19. D stays
eligible but the reply contributes nothing.

Reject a stale positive after a head change. With a successor dated 20 but
received at 22, re-evaluate under the verified continuous extension.
A fresh request can use the grant. Restart between dispatch and count
and discard the old answer even under the extension. A handoff at 21
cannot repair the lapse.

### SJ07. Independent freshness {#status-cases}

Start without network access. With independent complete inputs admit
B and authorize use at 15. Remove each current view in turn. Keep B
and report `unverified`. A view supported only by D itself also fails.
In separate runs give one view an authenticated observation at 13
and a three-second maximum age. Keep the other fresh. Expect
`official` at 15 and `unverified` at 16, including after replay of
the same pages. Renew the observation over the unchanged head at 16
and recover use. Reject a future observation. Repeat swapping views.

Keep the other view fresh. Give the complete head 4 observed at 13
a three-second maximum age. Time out at 14 before the next header.
Keep use through 15 and require `unverified` at 16 without a refresh.
Repeat with an invalid signature on head 5. In a separate run
authenticate head 5 at 14 but lose its last page.
Restart at 15. Replaying head 4 from 13 cannot clear the gap.
Require `unverified` until complete verified coverage through 5.
In separate trials after completing 5, ignore that old copy of 4,
block a signed head 4 observed at 15 and block a second digest at 5.
Also block two different positions signed for the same instant.
No failed refresh advances coverage. With otherwise valid inputs
require `projection/stale-view` for each gap or conflict. A verified
brake arriving outside the log still suspends use.

Repeat OA06 after admission of B in the dual SJ03 branch. Deliver the
earlier org rejection through S031, then in a separate run outside
the feed. Verify it independently. In both runs deny current reliance,
preserve B and reproduce that result after restart. An unsigned
objection or a ballot for a different act cannot defeat approval.
Repeat the [SI07/SI10 variants](service-evidence-implementation.md#controls)
with real receipts, a contested closure and competing specifications.
Repeat the [SI05/SI07 controls](service-evidence-implementation.md#controls)
with a contest in the same input set as a first withdrawal and
again after a previously verified withdrawal. Resolve against the
withdrawal in both runs. Only the second retains it. Preserve this
distinction on restart and SJ08 restore.

In the withdrawal trial deliver a withdrawal at 18 on the first
page and lose the second. Verify the withdrawal under B before
advancing the cursor. At 19 require `withdrawn`. Complete the range
with no further withdrawal on the last page. The retained fact
still wins.

### SJ08. Restore and rollback {#restore}

Repeat the [SI08 table](service-evidence-implementation.md#corpus)
and every [appointment case](service-evidence-baseline.md#attestor-time-cases).
Keep withdrawal at 20 in the original SE08 sequence separate from
SI04's appointment ending at 20. In SI04 withdrawal at 19 survives
rotation. A new withdrawal under the expired appointment fails at 20.

Archive B at 15. Retain a detached withdrawal at 18 outside the
archive. Restore at 19 and require zero official sources. In another
run compact only with proof of a floor of 30. Restore the same archive
with a clock reading 19. Never count the grant. At trusted 30 it is
expired even without the compacted fact. In a separate run restore
at 16 with fresh-looking archived checkpoints but no retained state.
Require zero weight until independent recovery. Recover through a
pending head with a missing page and keep zero until verified.

Repeat the withdrawal at 18 with an invalid successor and a crash
between storing the withdrawal and advancing its feed cursor.
Preserve the prior accepted head and the withdrawal.

Repeat SI02/SI06 across removal and return of the pinned org.
Reject a renumbered identical list even with its digest recomputed.
Restore from before removal. Replay through a failed advance to
revision 6 and an accepted change at 5. Match the last pin and head
of uninterrupted replay.

In a separate SJ03 branch admit the dual grant under G on day 16
as a detached fact. Keep it out of the signed packs. Carry the rule
unchanged into B on day 17, remove the org endorsement rule in C on
day 18 and restore it in D on day 19. Keep the appointment, passport,
grant interval and fresh status coverage valid throughout. Compare
continuous replay with restore at D. History passes, use fails at
`projection/authority-lost`. Missing C gives `continuity/history-gap`.
Instead add only an org withdrawal rule in C and remove it in D.
The grant remains usable.
In the inline variant reject C if it still carries the old grant under
the changed endorsement rule. Preserve B.

### SJ10. Capacity and refusal {#limits}

Count bytes before decoding. Take the manifest as the graph root at
depth zero, with edges to the independently required top-level inputs.
Do not flatten transitive dependencies into direct edges. Count each
required predecessor pack once, including Genesis.

Test each published limit at and above its bound. Also isolate every
counter with one valid signed input. Set its test limit to observed
cost, then to one unit less, keeping all other limits sufficient.
This tests a one-unit excess even for paired signature checks. Keep
test overrides out of deployment. Compare permuted input, cold and
warm caches and a bad last component. Require the same static charge.
Over budget, refuse before any signature check. At budget, reach the
bad signature. Check missing dependencies, duplicate entries, cycles
and extra objects separately. Record actual bytes, counts, depth
and planned checks for each case.

Exercise raw packs at 1,048,575, 1,048,576 and 1,048,577 bytes and
depths 64 and 65. Distinguish raw admission from semantic acceptance.
Exercise the [withdrawal reserve](service-evidence-baseline.md#capacity)
under full replacement and roster change. An oversized composition
must preserve the prior head and independent withdrawals.

## Open questions

Which measured detached limits cover the supported history and the
largest admitted P107 bundle on the qualified hosts? Which independent
status sources meet the chosen freshness bounds in each deployment?
Publish the answers and remaining coverage assumptions with the run.

## Next actions and implementation recommendations {#next-actions}

Use the owner fixtures and reader interfaces before running the
integrated cases. Owners can deliver these inputs independently
of the SJ report.

1. Start with SJ01 on G and B, then the detached withdrawal and restore
   in SJ08. Reuse P076-018/022/023 collection, operator checks and
   refresh. Exercise the ordinary interfaces before expanding the set.
2. Add P107, P076-052 and P025 inputs. Reuse S006 for decisions, S007
   for advertisements, S031 for observations and S041 for admission.
   Keep route choice outside the verifier. Compare refusal stages
   before measuring performance or increasing the test composition.
3. Require passing SJ01–SJ10, appointment cases, the OA01–OA10 traces,
   measured detached limits and the [owner report](#handoff).
   Hand the composition to P105-014 and P104-019 for their measurements.
   [RC10](../105-swarm-genesis-founding-ceremony/root-pack-integration.md#budgets)
   consumes both reports before D9. Neither the combined gate
   nor live transport qualification is a prerequisite for this run.
