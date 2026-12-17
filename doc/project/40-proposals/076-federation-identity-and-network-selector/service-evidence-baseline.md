# P076-049 – Official service evidence

Status: **Design frozen at project level, revision 3, 2026-12-17.**
[P076-049](../076-federation-identity-and-network-selector.md#service-evidence-cutover)
closes on the service contract and its acceptance criteria. Schema
Gate, signed fixtures, capacity measurements, the combined P105 D9
freeze, federation adoption and runtime qualification remain separate.

Based on: [P076 service cutover](../076-federation-identity-and-network-selector.md#service-evidence-cutover)
and [predictable operator configuration](../../10-challenges/091-predictable-operator-configuration.md).

The existing v1 family and the P105-005 review corpus stay as published.

## Executive summary

A directory operator can move an HTTPS endpoint without asking for a
new endorsement. A federation can require a vote to endorse a directory
and let a different organization endorse an Agora directly. A Guardian
may stop use temporarily only where the federation grants that power.
A stopped or withdrawn endorsement cannot be used through another URL.
An attestor's appointment can end before the endorsement expires.
The directory then loses official status under that grant even if
the pack that introduced it remains valid.

## Context and problem statement

**Fact.** The [common candidate](../105-swarm-genesis-founding-ceremony/root-pack-baseline.md#routes)
has two aliases for one community directory in `founding`. Its node ID
fits neither [passport v1](../../../schemas/capability-passport.v1.schema.json)
nor [passport v2](../../../schemas/capability-passport.v2.schema.json).
The latter serves limited grants. The deployed service
[endorsement](../../../schemas/federation-service-endorsement.v1.schema.json)
and [withdrawal](../../../schemas/federation-service-endorsement-revocation.v1.schema.json)
use Ed25519 and the old IDs. A signature on those bytes cannot authorize
a new identity. [P104 §7.2](../104-post-quantum-cryptographic-migration.md#72-composite-records)
defines how to verify components. P076 defines the message, expected
signers, scope and lifetime.

## Service evidence contract {#contract}

### Revision 1 {#revision-1}

Frozen on 2026-12-17 and superseded by [revision 2](#revision-2).
The original F-01–F-07 and SE01–SE10 separated replay from live use,
required final approval to lift a suspension and made withdrawal
independent of the target's availability. The time amendment was
still pending in that revision.

### Revision 2 {#revision-2}

Frozen on 2026-12-17 and superseded by [revision 3](#revision-3).
The r2 text at `0310b3a8` covered F-01–F-07 and SE01–SE10. Keep its
[attestor time rule](#attestor-time) in F-06 and the associated
[boundary cases](#attestor-time-cases) in r3. Checking only
the grant and passport would allow reliance after the appointment
ends. Checking only today's appointment would invalidate earlier
decisions or hide a gap in authority.

Revision 2 preserved the P024-014 scope, [P107 D32](../107-guardian-powers.md#service-powers),
signed layouts, domains and digest inputs from r1. It used existing
attestor fields and added no wire version.

P076-051 owns the signed integration results and detached evidence limits.
P105-014 and P104-019 measure pack capacity. P105-016 repeats the
checks on the complete composition before D9.

### Revision 3 {#revision-3}

**Accepted and frozen at project level on 2026-12-17.** The reviewed
design at `ee3d04dc` covers F-01–F-07, SE01–SE10 and the fixed
[P076-052 electorate and decision rules](organization-service-decisions.md#decision)
with OA01–OA10. [P107 D33](../107-guardian-powers.md#decision-record)
keeps organization votes separate from Guardian powers. Dynamic
membership remains deferred to P103-020.

Revision 3 lets the combined root require organization votes.
It replaces the single `decision-ref` in the pre-release v2 design
with a signed `decision-refs` map. Revision 2 allowed only Guardian
approval, with one digest or none. Preserve those
decision cases under the new layout. Reject the old scalar shape.
Keep the family names for the single pre-release cutover. The v3
passport, v2 body, act ID, signing domains, service custody and r2
appointment clocks stay unchanged.

A root can require both ballots. An internal vote without an
enforceable rule would leave a verifier unable to tell whether it
took place. Making org voters Guardians would confer unrelated power.
Resolve one optional rule per org, capability and action. Require
[OA01–OA10](organization-service-decisions.md#acceptance) alongside
SE01–SE10 before the combined cutover.

### F-01. Who decides and who signs {#mandates}

In the **combined** revised `federation-root.v1`, add an optional
`service-mandates` array. Absence grants no v2 service mandate.
When present require a nonempty array of closed rows, one per exact
P024-014 `capability-id`, sorted by ASCII ID. The initial vocabulary
is fixed across readers. No patterns, local aliases or inherited
default subject. Each row has:

- `subjects`, a nonempty array of exact `attestation-roots` IDs in
  strictly increasing ASCII order. Use the same ID as `subject-ref`.
  Each must resolve exactly once in this pack. One endorsement names
  one of them. Check its [appointment](#attestor-time) separately.
  A shared key never joins the subjects or pools their signatures.
  A subject outside the row cannot endorse this capability even if
  recognized for other purposes. Match the exact subject type and ID.
  A P107 suspension makes the listed subject temporarily unavailable.
  A removal in the next pack must also update or remove the row.
- `endorse` and `revoke`, each either `direct` or `guardian`.
  `direct` waives only the Guardian vote. `guardian` requires that vote
  for **every** listed subject. Independently resolve any additional
  [organization vote](organization-service-decisions.md#rules) for
  the exact subject and action. Neither replaces custody.
- `org-revocation`, required exactly when an org is listed. Choose
  `any-authorized` or `threshold` as defined in [F-03](#withdrawal).

Example fragments omit the rosters. Replace the illustrative subject
with the actual keyless org ID. The same org may have different duties.

```json
{
  "service-mandates": [
    {
      "capability-id": "agora.relay",
      "subjects": ["org:did:key:z..."],
      "endorse": "direct",
      "revoke": "direct",
      "org-revocation": "any-authorized"
    },
    {
      "capability-id": "seed-directory",
      "subjects": ["org:did:key:z..."],
      "endorse": "guardian",
      "revoke": "guardian",
      "org-revocation": "threshold"
    }
  ]
}
```

Resolve each requested Guardian vote through
[P107 service powers](../107-guardian-powers.md#service-powers).
Reject a dangling gate at pack admission. An optional suspension power
can stop official reliance even on a direct mandate. A missing power
cannot authorize a vote. Only a new pack may change the mandate.
Show resolved policy, exceptions and any active brake at review.

**Example.** Five Guardians, participation four, absolute majority.
Three yes ballots alone fail quorum. Three yes and one abstention
adopt. If a separate directory org has a 2-of-3 signing rule, collect
two valid service signatures from its roster as well. Neither set can
supply the other. An organization need not be the pack signer.

### F-02. Scope and service consent {#scope}

[P024-014](../024-capability-passports-and-network-ledger-delegation.md#service-scope)
owns the `capability-passport.v3` service profile. The operator
signs the exact offer and the target node accepts it. Check the issuer,
node, capability, allowed operations, time and passport withdrawal under
that profile. An endorsement adds no operation or caller. A valid
passport alone conveys no official status. P025 additionally checks the
node's fresh advertisement at registration. At live use match the
authenticated peer. For signed directory answers verify the
[P104-022 query proof](../104-post-quantum-cryptographic-migration.md#query-attestation-digests)
with the expected node descriptor in that passport. The endorsement
does not authenticate a response. Offline root review requires neither
a dial nor a query proof.

For an official bootstrap directory require `trust-level` equal to
`federation-endorsed`, one inline `scope-proof` (the v3 object) and
one inline `endorsement` (v2) on the directory. Require all three
together. Forbid the optional text `passport` on an official entry.
Reject contradictory references. The directory owns one weight,
node and scope across all its `endpoints`.
`passport-ref`, `endorsement-refs` and route pins cannot replace proof.
Leave `personal` and `community` usable without either inline object.

Bind the digest of the complete verified canonical passport, including
its signatures. Keep DNS names, transport addresses and TLS pins in
the route layer. Moving a signed alias requires root approval, without
changing the service claim. A renewed or changed passport needs a new
endorsement. A successor node needs its own passport and endorsement.

### F-03. Restrict, withdraw or replace {#withdrawal}

| Act | Required authority | Result |
| --- | --- | --- |
| Endorse | Listed participant alone or ordinary `federation-root` threshold of the listed org, plus any required vote | One bounded claim for the exact passport |
| Suspend | Explicit P107 power and a verified interim or lasting decision | Block official use for this lineage, node and capability across subjects, grants and routes until all brakes end |
| Revoke | Same subject that endorsed. Participant alone, or one authorized key of that org for `any-authorized`, otherwise its ordinary threshold. Also require any configured revocation vote. | Permanent withdrawal of this endorsement ID |
| Replace | New endorsement under the current mandate with a fresh ID | Verify independently. Cannot lift a suspension or reinstate the withdrawn ID |

Resolve the org's own rule, even where another policy designates pack
signers. A lower founding threshold, C1 consent, personal Guardian
status, Messaging revocation or `service-identity` confers no authority
here. The P076 local multiplicity policy may tighten acceptance of a
grant. It cannot impede a valid withdrawal. Use the same subject's
current roster for a new withdrawal after key rotation. Loss of that
subject's mandate already stops reliance. Reject withdrawal by another
sovereign, even one sharing a signing key.

The [Emergat charter §8](../../../normative/50-constitutional-ops/en/ORBIPLEX-MAIN-ROOT-CHARTER.en.md)
chooses threshold issuance and unilateral org withdrawal for v1.
Direct issuance and direct `any-authorized` withdrawal can express that
choice in v2. Check charter compatibility separately before adoption.
No pack setting silently amends a charter.

### F-04. Signed bytes and verification order {#bytes}

Use closed ASCII objects and strict [P105 input rules](../105-swarm-genesis-founding-ceremony/root-pack-baseline.md#input).
Use JcsV1, UTC instants ending in `Z` and P105 `sha256:` digests
(SHA-256 in unpadded base64url). Hash the exact installed bytes for
Genesis and base pack pins. Hash canonical bytes for service objects.
Reject unknown, duplicate or null members. Keep each family on its own
schema and use that literal as its P104 signing domain.

| Schema | Required members of `body` beyond the common fields |
| --- | --- |
| `federation-service-endorsement.v2` | `passport-digest`, `issued-at`, `expires-at`, fresh `nonce` (32 random bytes, canonical unpadded base64url) |
| `federation-service-endorsement-revocation.v2` | `endorsement-id`, `revoked-at`, `target-body` (the original endorsement body) |

1. Both bodies carry `federation-id`, `genesis-digest`, `base-pack-digest`,
   `node-id`, `capability-id` and `subject-ref`. Pin the verified Genesis
   file and an already accepted base in that lineage. The base is the
   authority used for the act. Never use a candidate to authorize its
   own inline evidence. Genesis can appoint subjects and publish routes.
   Issue v2 evidence once Genesis is pinned. The first inline claim can
   appear in a successor. No digest depends on the file containing it.
2. Compute the act ID as the digest of JcsV1 of `{schema, body}`.
   Use it as the derived `endorsement-id` or `revocation-id` for
   indexing. Do not serialize an act's own ID inside that act.
   Validate the full target body under the endorsement shape.
   Recompute the target ID from the endorsement schema and `target-body`.
   Match lineage, subject, node and capability across both bodies.
   Signature permutations, receipt collection and signing again cannot
   turn the same body into a fresh grant. Index withdrawals by lineage
   and target ID. Accept a valid withdrawal before the matching grant.
3. Derive the [required roles](organization-service-decisions.md#rules)
   from the trusted base. Omit `decision-refs` only for the empty set.
   Otherwise require a closed nonempty object mapping exactly those
   roles to distinct `decision/spec-digest` values. Bind the act ID
   to the P107 intervention for `guardian` and to the
   [organization target](organization-service-decisions.md#proofs)
   for `organization`. Freeze `issued-at` or `revoked-at` before
   voting. Verify every detached final Electum decision and required
   gate by that instant. A late gate requires a fresh body and all
   its votes. Reject missing, substituted and unverified approvals.
4. Sign JcsV1 of the outer object `{schema, body, decision-refs?,
   subject-key?, signatures}` removing only `signatures`. Here `?` marks
   optionality. Insert the domain once in P104 `ctx`. No v1 framing.
   Require a nonempty array of bare P104-020 records in strict ASCII
   `key/id` order. Check every signer and both components. Reject
   duplicates, unauthorized extras, mismatched suites and consent wrappers.
5. The outer pack signs these **complete** objects, including their
   inner signatures. Its digest still covers the exact installed bytes.
   Use the same verification core on a detached copy from any source.
   Keep every vote proof detached and available offline by role and
   specification digest.
   Verify the full dependency set before changing accepted state.

### F-05. Expected keys {#keys}

Require `subject-key` exactly for a participant. Carry the P104-016
signing descriptor (`suite` and `public-key`). Recompute its CID,
`participant:did:obx` and signing `key/id`. Require equality with the
listed participant and sole signer. Use `mldsa87+ed448@v1`.
For an org, resolve the exact `org:did:key` policy and its authorized
descriptors from the trusted base. Use `mldsa87+slhdsa-sha2-256s@v1`.
An org ID never supplies a verification key. Apply [P104 §7.2](../104-post-quantum-cryptographic-migration.md#72-composite-records)
before counting any votes or signatures. Do not fetch a key by ID or
interpret a participant's own descriptor as an appointment.

### F-06. Admission, use and recovery {#lifecycle}

Keep separate results for historical proof, pack admission and current
service use. Give the CLI and loader identical inputs including the
verified chain, clock, active interventions and local withdrawal facts.
Apply the [attestor time rule](#attestor-time) to each service act,
inclusion and use. Never resolve an offline dependency over the network.

1. **Check the base.** For a new standalone act require the current
   verified pack. For a new inline act require the predecessor of
   the pack introducing it. A carried act uses its original base and
   approval evidence. Verify those from the chain, including prior
   pack withdrawals. A detached fact alone cannot establish prior
   admission. If the base changed before first inclusion, issue under
   the new base. Keep valid detached withdrawals effective separately.
2. **Admit a pack.** Check [P105 continuity](../105-swarm-genesis-founding-ceremony.md#continuity)
   before trusting pack data. Neither an unverified predecessor nor
   local acceptance of a discontinuity grants service authority.
   Check the signed succession in order. Require the entire grant
   interval to lie within its passport interval. On each inclusion
   check `issued-at <= pack.issued-at < expires-at` for the grant.
   Require the original subject and approval rule at introduction.
   At each successor check continued authorization under the signed
   roster and mandate. Apply verified pack withdrawals first.
   Reject the candidate as a unit for a contradictory claim, changed
   scope under the same grant or malformed proof. Keep the prior head
   and pins.

   These dates check consistency of signed statements. They cannot
   prove when a signature was made. Do not compare a historical
   inclusion with the reader's clock, local withdrawals or today's
   interventions. Verify its original authority under the chain.
   A later expiry, brake or detached withdrawal changes use only.
   A writer must remove expired or withdrawn claims before signing
   another pack. Keeping a community route requires an explicit edit.
3. **Withdraw.** Verify the signed withdrawal at its own base, even
   if its target has expired or a newer roster signed the withdrawal.
   Recompute the target ID from `target-body`. Require a verified
   target base at or before the withdrawal base, matching coordinates
   and `target.issued-at <= revoked-at`. Do not require the target
   grant, its votes, a live passport or an available directory to
   suppress that exact ID. This negative fact cannot establish a grant.

   The optional `federation-service-endorsement-revocations` pack array
   is nonempty when present. Require complete v2 withdrawals in strictly
   increasing ASCII act ID order and `revoked-at <= pack.issued-at`.
   Retain one valid proof per target. Repeated delivery adds no
   obligation to include duplicate proofs in the pack. Remove the
   corresponding inline claim and its scope proof.
4. **Project current use.** Require the same scope proof, trusted
   lineage, valid time `issued-at <= now < expires-at`, current passport,
   fresh withdrawal view and current authorization on every use.
   Refuse future standalone acts. All required votes must have cleared
   their gates. Recheck the signer set against the effective subject
   and roster, current voting requirements and any active brake.
   A removed subject, lost signing quorum or changed approval rule
   requires new evidence. Check [both roles and pins](organization-service-decisions.md#proofs)
   at every handoff for inline and detached grants. Restoring a prior
   approval rule cannot revive a grant invalidated in the meantime.
   Temporary suspension only blocks use. Recompute on lift.

   Require standalone grants to fit inside the passport interval
   too. Never downgrade a failed official request to community.
   Independent scope-only use needs an explicit local permission.
   A P107 service brake stops official reliance. A constitutive
   suspension of the directory entry stops every route for it.
   Keep unrelated routes and local reads available.
5. **Recover.** Merge signed withdrawal evidence from the verified
   chain, retained local history and [P025 feeds](../025-seed-directory-as-capability-catalog.md#service-feed)
   before computing status. Deduplicate after validation. A valid
   target withdrawal dominates a grant, including across restart,
   restore, reordering and signer rotation. An ID-only list is a
   projection, never proof. A stale or incomplete feed cannot erase
   known facts or establish fresh status. Do not query the directory
   under review to establish its own authority. Missing current facts
   leave use `unverified` until refreshed. Require either verified
   inclusion or retained admission under the historical base for an
   older standalone withdrawal. A gap in that history blocks official
   reliance. A previously verified withdrawal survives a later ballot
   dispute. Require a fresh grant rather than reviving the target.

#### Attestor time {#attestor-time}

The [P105 attestor bounds](../105-swarm-genesis-founding-ceremony/root-pack-shape.schema.json)
apply to the named `attestation-roots` entry for v2 service acts.
They govern neither the operator's v3 passport nor the Guardians'
power to sign the pack.

Use `[valid-from, valid-until)` on the **individual attestor** selected
by the act. Require exactly one matching identity in the authority
snapshot. Never select among duplicate rows by date or array order.
An omitted bound leaves that side unbounded. Reject a present null,
an empty interval or reversed bounds. The row can name a future
attestor. Naming it cannot activate it early. Check all other
authorization requirements independently.

| Check | Authority and instant |
| --- | --- |
| Original endorsement | Check the subject in the verified base at the grant's `issued-at`. Do not authorize an act dated before that base. |
| Original withdrawal | Check the same subject in the withdrawal's own verified base at `revoked-at`, using that base's roster. Require that date to be at or after both the base and the target grant. |
| Signed inclusion | Recheck the grant subject under each including pack at that pack's `issued-at`. A withdrawal already verified at its own base remains effective. |
| Current use | Check the effective attestor at trusted `now`. Lost authority ends present reliance even while the grant and passport remain within their intervals. |
| Replay | Reproduce the original checks at their signed instants. Never substitute today's roster or clock. An expired mandate cannot undo a verified withdrawal. |

A shorter appointment bounds use without rewriting the signed grant.
Require continuous coverage on the signed timeline from the grant
through each inclusion. At a handoff `h` (the successor's `issued-at`)
the predecessor covers the interval up to but excluding `h`. Its
upper bound, if present, must be at least `h`. The successor's
appointment must include `h` itself. Apply this check from the original
base, including first inclusion. An extension at the exclusive end
can preserve continuity. A gap requires fresh evidence under the
[continuity rule](#lifecycle). Backdating the replacement appointment
cannot bridge it.

A valid withdrawal survives a lapse. A temporary suspension remains
a separate check. Signed dates establish consistency, without proving
when a signature was made. See the [time cases](#attestor-time-cases).

### F-07. Capacity and bounded history {#capacity}

Keep only bootstrap directories and their required inline evidence
in the pack. Other services use P025. Before promoting a directory,
require enough space for its withdrawal as well. Serialize the entire
candidate, including each passport and nested signature. Under the
[P104 budget](../104-post-quantum-cryptographic-migration.md#root-pack-byte-budget),
two strong records alone take 92,168 bytes before array punctuation.
Ten such pairs take 921,680 bytes. Count them in `draft_bytes` once.
The complete signed file still has a 1,048,576-byte inclusive limit.

Carry admitted pack withdrawals forward while their targets can
still be used. Reject premature omission even after a roster change.
Keep detached withdrawals in the verified local and P025 histories
for the same horizon, including withdrawals seen before the grant.
Compact only after the target's exclusive expiry with evidence of a
nondecreasing time floor at or beyond that expiry, also on restore.
Never prune on a new pack version, a rotated signer or a shorter local
clock alone. Without that floor keep the fact or block official use.
Historical evidence stays under its own retention rules.

P105-014 and P104-019 must measure normal and withdrawal-heavy packs,
including replacing all active grants at once by their largest
permitted withdrawals and retaining all unexpired predecessors.
Recompute the reserve on roster and rule changes. Refuse excess
composition before signing. Preserve prior state and apply valid
detached withdrawals even if a proposed pack cannot fit. Never
truncate history to fit.
Bound detached evidence separately before materialization or signature
work. P107-004 owns Guardian bundle limits. Include the org roster and
full decision separately in the P076-051 manifest. Publish and test
a finite offline budget including historical inputs, full bytes,
object count, dependency depth and static component checks before D9.
Do not charge that material to P076-048's policy budget or treat the
pack limit as a bound on external evidence.

Derive the required evidence set from the candidate and trusted
inputs. Count every required component verification before crypto,
including all offered signatures in required objects. Share work only
for identical preimage, domain, key, component and signature bytes.
Reject cycles, missing dependencies and unreferenced sidecars. Do not
let the first failing signature or a warm cache alter budget admission.

## Trade-offs

- A common threshold for every act would be simpler. Explicit voting
  gates let a federation separate routine and emergency decisions.
  Gated service changes depend on available decision evidence.
- **2026-12-17.** [First admission](#lifecycle) pins one exact base.
  This avoids inferring authority to issue a new act from continuity
  of an older grant. Even an unrelated pack change during a ballot
  forces a new body and fresh votes. Repeated changes can delay a
  grant or an endorsement withdrawal indefinitely. Compare the two
  timelines in [SJ03](service-evidence-integration.md#base-change).
  Meanwhile either original signer can [withdraw the passport](../024-capability-passports-and-network-ledger-delegation.md#service-scope).
  Where enabled, a [P107 suspension](../107-guardian-powers.md#service-powers)
  stops official use across grants for that node and capability in
  the lineage. Starting it requires authority under the verified
  base. An active brake survives a pack change
  until it ends under [P107 §6](../107-guardian-powers.md#provisional).
- **2026-12-17.** A detached grant can survive a handoff for a reader
  with proof of its own prior admission while a new reader refuses
  the same bytes. Only bootstrap directories can carry inline claims.
  See [operator guidance](service-evidence-integration.md#operator-handoff)
  and the [SJ08 comparison](service-evidence-integration.md#restore).
- A digest of the complete passport makes renewal more expensive.
  It avoids granting official status to a broader replacement scope.
- Binding to a verified Genesis prevents a copied selector or founding
  name from importing another lineage's grants. A first installation
  needing an official directory must ship a pinned chain with a
  successor. Independent bootstrap routes remain available at Genesis.
- An irreversible one-key withdrawal is fast and can interrupt service.
  A federation may prefer a temporary brake and joint withdrawal.
  These choices transfer no power to sign the next pack.

## Failure modes and acceptance {#acceptance}

Use a fresh synthetic lineage with a real service passport, distinct
operator, node, participant M, Guardians and org custodians. Reuse
the P105-005 routes and signing layouts. Preserve the original three
examples. Re-sign outer layers when changing an inner test condition.
Compare stage, reason, accepted state and effective result, including
the refusal path. No test may pass on an unrelated parse failure.

Use the same order in every reader. Enforce raw input limits, parse
and validate shape, check dependencies and static budgets, establish
root continuity, verify grant scope and act identity, verify the mandate
and required decision, then verify service signatures. A withdrawal
checks its target body in place of grant scope. Only then
project current status. Report the first failing stage and stable
owner reason. Within a stage visit node IDs and act IDs in ASCII
order for diagnostics without changing the order of signed arrays.

For r3 extend SE02–SE05 with OA01–OA06, SE07–SE08 with OA07–OA09
and SE09–SE10 with the scalar rejection and OA10. Include independent
organization and Guardian decisions in the withdrawal reserve.
The [appointment cases](#attestor-time-cases) are part of SE01, SE05,
SE07 and SE08. Keep the existing case IDs for cross-reader reports.

| ID | Input and required result |
| --- | --- |
| SE01 | Verify M offline from the carried descriptor. Refuse a missing or substituted descriptor, CID mismatch, second signer, wrong scope, wrong lineage with the same slug, expired passport or passport alone. A route update with the same node and passport keeps the claim. A renewed passport with identical scope needs fresh endorsement. Refuse a second digest for the same passport ID even after re-signing. |
| SE02 | Use a separate 2-of-3 org in a pack signed by another circle. Check its C1 wrapped consents and zero C2/C3 votes. Accept two distinct authorized service records. Reject one, duplicate, foreign, mixed-org or consent records. Promoting a signer into the circle requires fresh bare C1. |
| SE03 | Repeat with the circle in both roles. Founding 2-of-3 can sign the successor with a timely receipt. Ordinary 3-of-3 is still required for the org endorsement. Neither a pack signature nor a vote replaces a service signature. Reject a missing mandatory gate even under unanimous pack signatures. |
| SE04 | Three yes out of five pass the default quorum of three and fail the directory override of four. One more abstention lets the directory vote pass. Refuse a 2:2 majority tie, unanimity with one absence, a disabled required action, pending gate, community veto, backdated act, expired weaker rule or changed target. Under the ratchet reject quorum five falling to four with unchanged three-yes adoption floor. Refuse provisional approvals and unsupported rules. Keep the act fixed and supply a valid bundle compiled with the weaker default. Refuse it. Also refuse a warm-up vote whose gate closes at the exclusive cutoff. A late gate requires a new act and vote. Under the ratchet refuse a switch to direct authority that would remove a member veto. |
| SE05 | Compare direct one-key withdrawal with a gated threshold. Reject a different revoker or mismatched target. Exercise suspension, cooldown, overlapping brakes, lift and expiry. A new ID cannot bypass suspension. Deliver withdrawal before grant and twice. Only a genuinely new grant may restore status after withdrawal. Run interim and final bundles in both orders. A late interim cannot restart an expired or rejected brake. Reject a lift with three yes but quorum four, one still awaiting ratification and a replay against a sibling brake. Refuse to sign away the only lift rule while a known lasting brake remains. |
| SE06 | One Seed Directory D, two HTTPS aliases, weight two, plus the same embedded D at another URL. Require one source and weight two through failover, restart and restore. Suspension covers both aliases. A service brake blocks official use. A directory suspension stops all attempts. A missing proof, stale feed, blocked route or failed official query yields no extra vote. For a signed answer require the P104-022 v2 proof for D and this request. Reject a valid response signed by E, a v1 proof or a missing signature. |
| SE07 | Remove M, rotate org keys below the required support and change the gate. Recheck against the effective root before the next use. Suspend and lift an attestor. No cached label survives. Withdrawal remains effective after the original revoker leaves. |
| SE08 | Reject a new contradictory inline claim without advancing the head. Expire or withdraw a previously valid one and restart successfully without its official status. Restore an older archive against retained withdrawals. Exercise omitted history, the exact expiry boundary, clock rollback and independent community use. Use the replay sequence below. Reject premature omission of a carried withdrawal. A detached withdrawal takes effect without a new pack. |
| SE09 | Verify legacy examples with historical readers only. Refuse v1 bytes, renamed IDs, an unrelated v2 grant passport, old frame, swapped domains, duplicate members, missing components and stripped nested signatures on the revised path. No fallback to a legacy reader. |
| SE10 | Exchange golden payloads, contexts, CIDs, proofs, decisions and complete packs between Rust and Python in both directions. Compare canonical schema and Node mirror, assembly permutations, CLI, startup and restore. Check 1,048,575 / 1,048,576 / 1,048,577 bytes, withdrawal reserve and each detached budget at and over its bound. |

**SE08 replay sequence.** Pin Genesis G. Its direct mandate authorizes
a grant valid on `[10, 30)`, with a matching passport valid on `[5, 40)`.
Use successive UTC instants in the same fixture. Introduce the grant
in B at 12 and withdraw it in C at 20 under B. C removes the claim.
With fresh inputs at 15, B supplies one official source. Replay G, B
and C from scratch at 21 and at 30. Both readers must reach C with
zero official sources. Replaying only G and B at 30 reaches B with
zero official sources. A retained detached withdrawal at 18 also
suppresses use at 19 without invalidating B. A first inclusion dated
30 fails the signed interval check even on a reader starting at 31.

### Attestor time cases (SE01, SE05, SE07, SE08) {#attestor-time-cases}

Require [P076-050 SI04](service-evidence-implementation.md#time) in
both readers. P076-051 repeats it with signed integration fixtures,
including restart and restore. Use the SE08 clock in separate runs
for participant M and an organization. Pin G at 0. Give the attestor
`[10, 20)` in G and B, the passport `[5, 40)` and the grant `[10, 30)`.
Issue under G and include at 12 in B. Keep all other checks valid.
Change one boundary at a time and re-sign affected records.

| Case | Expected result |
| --- | --- |
| SE01 · Issue | With G current, accept a detached grant issued at 10. Refuse issuance at 9 and 20. Omitting the lower bound admits 9. Omitting the upper bound admits 20. With both omitted use a separate base at 8 and reject issuance at 7. |
| SE01 · Resolve | Reject null, equal or reversed bounds and duplicate rows for the same attestor, even with disjoint windows. Permit listing a future attestor without enabling early use. |
| SE05 · Withdraw | Under B accept withdrawal at 19. Carry it in a successor at 20 with the claim removed. Keep it effective after expiry and rotation. Refuse withdrawal at 20 under the expired appointment and at 11 under B. Separately, under G with no lower bound, reject withdrawal at 9 of the grant dated 10. |
| SE07 · Use | With B current, accept use at 19. At 20 retain B and the verified history but give this grant zero official weight. An independently authorized second attestor remains eligible. |
| SE08 · Carry | In separate successors to B, refuse carry at 20 with the unchanged appointment. Accept it at 20 with a continuous extension to 30. At 21 refuse carry despite a replacement window of `[10, 30)`. Preserve B on refusal. |
| SE08 · Replay | Replay each chain from G at 22. Match the head and present use of a reader following each transition. Never re-evaluate past admission at the replay clock. |

Use the same grant for carry tests. A successor that drops the claim
can still pass after a lapse. Reinstating official status then requires
fresh evidence. The original SE08 sequence uses an appointment that
covers the withdrawal at 20. Do not import SI04's shorter window into it.

## Open questions

Which roster and withdrawal histories fit on the qualified hosts?
What detached limits preserve the largest supported decision and its
history? Record measured answers under P104-019 and P076-051 before
the combined gate. No production capacity is claimed here.

## Next actions and implementation recommendations {#handoff}

[P076-050](service-evidence-implementation.md) tracks the implementation
review and SI01–SI10. Include the same [time cases](#attestor-time-cases)
in the isolated and integrated runs. Preserve frozen r2 outcomes
for unchanged policies. Implementation, signed test results and
measurements for r3 remain open.

1. Use [revision 3](#revision-3) for the combined fields. Keep the
   P024-014 service passports and P105-005 common shape unchanged.
   Prepare separate fixtures for the combined profile.
2. P076-050 uses P024-014, P104-016/020 and P105-005 inputs. Extend
   `capability-binding` with one pure, version-specific decision over
   supplied facts. Share the [requirements](service-evidence-implementation.md#requirements)
   with P076-052 and P107-014. Return verified coordinates, signer
   sets, status, proposed pin updates and refusal reasons. Keep
   database access, clocks and network I/O in the callers. Reuse
   P076-018 detached collection, P076-022 operator issuance and
   P076-023 refresh. No new signing engine or directory.
3. P107-014 supplies Guardian decisions and brakes. P076-052 supplies
   the org checks and signed OA cases using P103-019. P025-013 verifies
   registration, withdrawal and per-use projections through the same
   core. P104-013 owns live identity and advertisement migration.
   Do not wait for live transport to produce offline test inputs.
4. [P076-051 candidate 2](service-evidence-integration.md#handoff) joins these
   results with P105-004/006 and P054-14 through
   [SJ01–SJ10](service-evidence-integration.md#acceptance). Hand
   signed combined fixtures and owner reports to P105-016. The latter
   repeats the checks in the complete D9 composition. No circular
   dependency on the combined gate or the first production pack.
