# P015-013 – Stable authority and identity across private exchange formats

**DOK-02 · Revision 1 candidate · 2027-01-01.** Open for review.
[Tracker](../015-nym-certificates-and-renewal-baseline.md#applicant-authorship-and-exchange-tracker).
No write enablement, adopted grant, migration result or release decision.

Based on:
- `doc/project/10-challenges/002-sybil.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/40-proposals/076-limited-messaging-grants-decision.md`

## Executive summary

Changing the encoding of a request must leave one authorized effect
and one way to recover it. Bind the version inside the signed input.
Select the permission, signing purpose, Artifact Delivery (AD) identity
and replay check from a closed table of operations. Freeze that division
before P112-003. Enable each writer separately. Qualify the actual
transition with ordinary issuance, joining and disclosure together.

For example, Ola loses the reply after handing off a request. Her Node
upgrades. It looks up the original submission under its original name.
It cannot prepare a second version to find out whether the first worked.

## Context and problem

In P015 the same envelope name currently selects a decoder, a bootstrap
family and a replay namespace. It also enters the AD identifier. Copying
that convention for another revision would give one operation two
submission names and two opportunities to act. Removing version suffixes
on read would instead admit combinations nobody authorized.

[P013 private exchange (PEX)](../013-whisper-social-signal-exchange/private-case-continuity.md#private-exchange-and-recipient-keys)
already separates the offer's replay check from its format. A recipient
can sign an offer without granting a transport handoff. Preserve that
distinction. Apply [DOK-01 migration](publication-context-continuity.md#migration)
without changing any historical context, epoch, counting or consent rule.

### Historical readers {#history}

The reference inventory is Node `79e46d1982522e1ec752a8c52a30bbbfba931f10`,
`docs/integration/whisper-enrollment.md` (WB09),
`protocol/src/private_exchange.rs`, `nym-core/src/profile.rs`,
`nym-core/src/sealed.rs`, `capability/src/issuance.rs` and
`whisper-case-service/src/recipient_offers.rs`. Reproduce the following
as reader fixtures. No entry by itself permits a live write.

| Source profile | Certificate | Signal | Issuance request and decision | Sealing prefix for issuance |
|---|---|---|---|---|
| v1 | v1 | v2 | v1 | v1 |
| v2 | v2 | v2 | v1 historical only | v1 |
| v3 | v3 | v2 or v3 | v2 | v1 |
| v4 | v4 | v2 or v3 | v3 | v3 |
| v5 | v5 | v4 | v4 | v4 |
| v6 | v5 | v5 | v4 | v4 |

Keep the profile's operation and scope checks within each row. Expand
`j` over 1, 2, 3 and 4, pairing equal request and decision revisions.
These ten phases retain their exact names and canonical encodings.

| Phase | Payload | Sealed envelope | Recipient |
|---|---|---|---|
| KQ | `nym-exchange-key-request.v1` | `nym-key-request-sealed.v1` | Issuer |
| KA | `nym-exchange-key-offer.v1` | `nym-key-offer-sealed.v1` | Applicant |
| IQ(j) | `nym-issuance-request.vj` | `nym-issuance-request-sealed.vj` | Issuer |
| IA(j) | `nym-issuance-decision.vj` | `nym-issuance-decision-sealed.vj` | Applicant |

* Keep the signing prefix `orbiplex.<payload>\0`, decision domain
  `nym.issuance.decision.vj` and sealing prefix
  `orbiplex.nym-exchange-sealed.vs\0`. Use s = 1 for both key phases
  and the table above for issuance. In particular j = 2 still uses s = 1.
* Preserve the literal envelope as grant family and replay namespace.
  Preserve `urn:orbiplex:nym-exchange:<envelope>:<exchange suffix>`
  with the canonical handle's `exchange:` prefix removed. Retain the
  issuer's verified input binding for each exchange and phase.
* Template `nym-bootstrap-consent` selects j = 1. Its `-v2`, `-v3`
  and `-v4` successors each select only their own j. Each admits exactly
  KQ, KA, IQ(j) and IA(j), subject to its own role and policy checks.
  Preserve the caller `host:nym-bootstrap.accept`, the exact
  `inac-invitation@v1` claims and their original bounds. A shared
  key phase gives no choice of issuance version.

For direct PEX, expand each paired version below in order. Preserve
`whisper-pex-key-offer.vj`, `whisper.exchange-key.offer.vj` and
`orbiplex.whisper-pex-key-offer.vj\0` for the **offer** revision j.
The payload column identifies the subsequent exchange.

| Offer j | Payload | Recipient role |
|---|---|---|
| 1 | `whisper-protected-signal.v1` | `protected-signal-custodian` |
| 1, 5 | `whisper-embargo-custody-transfer.v1`, `.v2` respectively | `held-custody-recipient` |
| 1 | `whisper-held-custody-withdrawal.v1` | `held-custody-recipient` |
| 1, 2, 3 | `whisper-case-command.v1`, `.v2`, `.v3` respectively | `case-authority` |
| 1 | `whisper-case-result.v1` | `case-applicant` |
| 4 | `whisper-join-proposals-request.v1` | `join-holder` |

Keep all nine bindings, including each revision's custody requirements.
The slot `(recipient-key-offer, recipient, sender, exchange)` spans
versions, payloads and roles. A second valid offer with different bytes
conflicts even if it uses another row.

## Proposed decision

### One operation, separate bindings {#families}

Use the following semantic keys for the successor. These are table
coordinates for review and model traces. Wire literals, signing bytes
and the set of writable rows still require adoption by their owners.
Keep successor names disjoint from historical names. A version
changes the representation only if actors, direction, effect, scope,
disclosure and recovery rules all agree. A changed right needs a new
operation and explicit admission. It never resets an existing effect.

| Operation m | Sender to recipient | Bound meaning |
|---|---|---|
| Ordinary key request | Applicant to issuer | Request one key for the pinned ordinary exchange |
| Ordinary key offer | Issuer to applicant | Offer that key against the exact request |
| Ordinary issuance request | Applicant to issuer | Request the single reviewed use |
| Ordinary decision | Issuer to applicant | Return its authorized disposition |
| Qualification request | Participant to eligibility | Qualify the committed use under P112 |
| Qualification reply | Eligibility to participant | Return its ticket or private refusal |
| Redemption request | Holder to issuer | Present that ticket for the committed use |
| Redemption reply | Issuer to ephemeral recipient | Return only the permitted issuer outcome |
| PEX offer for each listed payload purpose | Recipient to sender | Bind one recipient key to the requested role and exchange |

For each of the first eight operations m assign distinct coordinates
`grant(m)`, `sign(m)`, `artifact(m)` and `replay(m)`. Each column is
injective over those rows and independent of the format revision.
For a successor PEX offer use `sign(offer)` with explicit purpose,
payload family, version and role in the signed input, no grant or AD
identifier, and the existing common offer slot. The payload's later AD handoff
retains its own admission and independent outer identity. Neither a
P015 key offer nor a direct PEX offer can stand in for the other.

Require an owner-approved list of **complete tuples**. Each selects
one operation, exact actor and direction, profile, payload and envelope
revisions, canonical preimage, purpose, sealing rules, allowed companion
phases and the applicable grant, AD and replay coordinates. Bind any
additional signed purpose inside a phase separately. A transport row
cannot change the signature on a ticket, application or certificate.
New acts such as renewal require their own review before admission.
Unlisted rows, ambiguous dispatch and free combinations are refused.
Before a concrete successor is admitted the successor write set is
empty. Preserve each current writer's existing admission until its
own cut. A historical mapping never becomes a successor alias.

1. For new conversations require one admitted format per public
   cohort, purpose and round, including its exact companion phases.
   Authenticate the common schedule, policy and reader readiness
   from scheduled evidence before signing or reserving. Select the
   corresponding complete tuple for each phase. Pin the selection
   to the intent. A party lacking support waits or refuses under
   the original deadline. Never probe a peer on demand, negotiate
   a private exception or downgrade after failure.
2. Sign under the selected purpose. Bind the exact version, operation,
   direction, parties as visible in this phase, scope, exchange,
   request or reply linkage, validity and committed content. Bind the
   envelope choice through the signed tuple and authenticated sealing
   context. Recheck all bindings at opening. No signing purpose or
   decoder can be inferred by stripping a suffix.
3. For each new P015 phase reserve one AD name from
   `(artifact(m), fresh opaque phase reference)`. Choose the reference
   once for that phase, independently of other phases and private
   handles. Reuse it for every recovery. Keep the submitting component
   and exact name as the sender's local idempotency key. Apply the
   [visibility limits](#visibility) before handing off. A delivery ID
   exists only after AD admission. Transport retries belong to AD.
   Persist the selected tuple and reference with the prepared
   submission before any external effect. Never mint a fresh
   reference to repair a missing local record.
4. Serialize `(replay(m), local exchange handle)` at the operation
   owner within its existing authority scope, together with the
   [historical slots](#transition) for that operation. Bind actor, peer, selected
   tuple, intent digest, target, lease and exact preparation in the
   protected record. Only authenticated input may occupy the slot.
   A changed version, key, peer, route or digest cannot open a second
   slot. A reply must bind its request. Check the domain's own
   uniqueness rule even for a fresh exchange handle.
   One AD acknowledgment proves neither a certificate nor a case effect.

#### Visibility of the selection {#visibility}

Use the public cohort schedule. Keep the actual selection private.
Only the authorized ends check the selected signing purpose, version,
inner artifact name and exact invitation. Each local owner sees only
the bindings needed for its own grant, AD or replay check. Keep its
ledger key local. Protect operation-specific fields end to end on
private routes. Give each hop an independently opaque name and only
its adjacent authority for the common traffic class. Preserve that
hop's own recovery identity. A hop grant cannot authorize the inner
operation. Require the same visible framing, grant class and size
for the [WR01 comparison](../../60-solutions/010-anon/whisper-accountable-routes.md#acceptance)
in each direction. If an adapter exposes the inner name, purpose,
version or recipient to A, refuse before enqueue.

Set the cohort and switch round independently of private activity.
Check qualification and redemption separately. Do not select either
from the other office's observation. Include rare continuations and
overlap with the public certificate family in N17. If a switch would
expose an unapproved link, withhold WRITE, even with working readers.

At qualification and redemption use separate local handles, phase
references, reply keys and grants. Preserve [P112's private ticket
boundary](../112-nymosium.md#issuance). Never introduce a shared
bootstrap parent, lookup key, sender label or trace across the offices.
Ticket consumption and the release fence remain P112 decisions. No
transport signature may add a participant identifier to redemption.
Exercise the [route checks](../../60-solutions/010-anon/whisper-accountable-routes.md#decision)
and charge the full framing and verification cost to the
[timing analysis](accountable-release-window.md#inputs).

### Authority and admission {#authority}

The [bootstrap owner](../076-limited-messaging-grants-decision.md#related-whisper-authoring-bootstrap)
must separately admit each template and beneficiary class. Bind its
signed policy snapshot to the finite set of allowed rows at issuance.
Intersect with current authority on use. A later catalogue addition
can never widen an issued grant. A retired or unavailable policy cannot
authorize an effect. Preserve the exact peer, direction, family,
artifact ID, digest, caller, cardinality, deadline, withdrawal and
replay checks at child issuance and acceptance. Use a separate single-use
invitation for each authorized handoff. No Messaging permission,
operator privilege or successful delivery supplies missing authority.

The [DOK-11 r1 decision](participant-bootstrap-mandate.md) concerns
the participant's ordinary v3 reply path only. Neither that parent
nor v4 enables a successor. Do not copy the participant binding onto
a redemption return. Where an admitted template cannot express the
required restrictions, leave that writer disabled.

For PEX keep `whisper-pex`, the P091 recipient and role, custody
binding, exchange, recipient and reply keys and expiry. Commit the
request and reply key before obtaining an offer. Check the exact
signed offer before handoff. Its lease is at most 900 seconds, bounded
by the exchange and any earlier controlling deadline. No offered,
unoffered, direct or relay exchange can switch paths in flight. Preserve
the inline-only S023 limit for that route, including the complete
sealed artifact. Oversize input fails before custody.

### Transition and recovery {#transition}

Keep the original workflow's durable selection across the cut. Where
several writers can handle the same intent, all must observe one
authenticated, monotone admission decision. The owner pins the old
and new writer sets and one exclusive cutoff for the first durable
preparation of a conversation under the incumbent rows. Serialize
that preparation with the cut. Pin the selection before any effect,
including a reservation. The successor may start new conversations
from the cut. A prior reservation with no trustworthy selection
requires reconciliation. A claimed start time alone proves nothing.

For a proven earlier conversation, admit its remaining phases and
replies under the pinned rows until the original exclusive end.
Require authenticated continuity at both ends. A first recipient
after the cut needs proof of the earlier durable preparation under
the same order. Check the original policy and current
authority at each effect. The cut closes starts only. It grants no
extra time, invitation or permission. A safety stop or withdrawal
takes effect immediately. Without verifiable continuity, withhold
the handoff or effect. Drain or isolate incompatible writers before
switching. A partition or stale restore cannot reopen the old path.

**Receiver check.** For a local handle and operation, serialize the
lookup and reservation against every applicable owner record, in
both migration directions. Include the successor slot, all historical
literal envelope keys for this operation (all IQ revisions for an
issuance request, never KA or IA), outstanding preparations, effects,
tombstones and retirement fences. Derive this list from the closed
table. KQ, KA, IQ and IA remain four distinct operations. PEX keeps
its common offer slot. Perform the check under one local ordering
across replicas before consumption. If an old receiver cannot join
that order, drain or isolate it too. Never share handles across offices.

An authenticated exact retry recovers only the original authorized
state or retained result. Conflicting bytes, including a re-encoding
under another row, refuse without spending again. If prior state is
uncertain or incomplete, suspend the affected transition. Only proven
absence across the set allows a first reservation, under a live
selection. Keep historical records under their original keys.

| State at cut or restart | Required behavior |
|---|---|
| Unprepared, proven absence of both reservation and effect | Choose a currently admitted row under fresh authority. |
| Prepared, original path still authorized | Resume a prepared phase with the exact bytes, key and consent. Prepare a subsequent phase only with the pinned selection, authorized predecessor and original bounds. |
| Handoff response lost | Query the original component and key. A retained admission resumes readback. Only authoritative absence before expiry permits the same submission with current authorization. Unknown history waits. |
| Effect committed, result missing | Recover only the same authorized result while retained. If unavailable, report the gap. Never reissue to reconstruct it. |
| Stop, withdrawal or elapsed deadline | Refuse new effects. Keep historical reads under current disclosure rules. Settle outstanding identities under their original contract. |
| Conflicting selection, stale restore or uncertain ordering | Reject proven conflicts. Suspend affected writes on uncertainty until the current cut and full applicable history are established. |

Do not translate signed records, slots or tombstones. Do not regenerate
randomness for a retry. If continuing is impossible, a distinct
authorized intent requires prior resolution of the original effect and
a new owner check. Preserve only permitted evidence for its existing
retention period. Prove retirement fences before deleting replay state
needed for active refusals. If this cannot fit the privacy limits,
stop the affected writer. A missing historical private binding cannot
be recovered by linking participants across exchanges.

Coordinate with the [ADC namespace gate](../013-whisper-social-signal-exchange/author-disclosure-conditions.md#executor-and-accountable-abandonment).
The ADC ledger's 4096 lifetime identities include admitted, abandoned
and unresolved reservations. This is an ADC limit. No format upgrade
reclaims a place. At the deadline serialize settlement and admission
against complete history. A retired namespace must refuse stale
submissions even after restore. A bounded diagnostic ledger cannot
qualify long-lived operation.

### Gates and implementation boundaries {#gates}

| Gate | Owner and required evidence | What it enables |
|---|---|---|
| FORMAT | P015 with P013-PEX, S023 and bootstrap owners review the history, mapping, authority, transition and XF01–XF08. Record the design decision and its inputs. | Input to P112-003 and the next inner revision or PEX offer. Historical work can proceed now. |
| WRITE | For the affected operations pin the actual complete tuples and policy, reviewed bytes and independent vectors. Deploy both readers first. Prove negotiation, rejection of mixed rows, authority, capacity, retirement, recovery and writer exclusion on the target installation. Meet the applicable DOK-01, route, privacy and domain gates. | First new write, including a B trial, only within the admitted isolated test profile pending WB09. |
| MIGRATION | After WRITE, qualify the actual mixed deployment and all WB09 paths on pinned builds. Check the ADC namespace gate for operational use. | Evidence for P112-009 and the first release. Does not grant release approval. |

Reuse the phase and offer catalogues for closed dispatch, the owner
journals for selection and result recovery, and
[S023](../../60-solutions/023-artifact-delivery/023-artifact-delivery.md#exchange-families)
for transport. Keep parser support, historical verification and live
authority separate. A reader must reject a mismatched purpose even
when the payload parses. A new reader alone cannot advertise readiness
for its peer. Preserve historical readers through their required
lifetimes even when old writes have stopped.

### Acceptance {#acceptance}

Use two symbolic successor shapes a and b for the same operation
in separate runs or on opposite sides of the common cut. Pair
requests with replies of the same shape. Use handles x and y, two
different peers and an exclusive end at 600. At 450 close incumbent
starts and admit successor starts. Keep authorized continuations
available until 600. Unless a row changes an input, all other checks
succeed. Use independent expected values
and preserve ordered traces through preparation, admission, effect
and recovery. These are design oracles, not wire registrations.

| ID | Input and comparison | Required result |
|---|---|---|
| XF01 | Decode the six historical profiles, ten phases and nine direct offers with pinned golden bytes before and after the cut. Swap v2 issuance sealing to v2 and mix request v3 with decision v4. | Original bytes, prefixes, recipients, IDs, replay and readback agree. Both substitutions fail. No live authority from historical verification. |
| XF02 | For each old template exercise all ten phases. With the proper direction and approvals exactly its four families match. Try v3 for v4, v4 for a, the DOK-11 incoming parent for an outbound request and a Messaging grant for redemption. | Every substitution fails before handoff. A separately admitted parent covering a permits its one exact child. Adding b later to policy cannot widen that parent. |
| XF03 | Hold the handle and content fixed. Compare KQ and IQ in one direction, then versions a and b of IQ from identical starting state. Relabel a signed request as b or as a decision. | The phases have distinct purposes, IDs and slots. Alternative encodings of IQ retain the same four coordinates and phase reference. Signed inputs differ. Both relabelings fail. |
| XF04 | Offer a command v2 to its authority. Retry exact bytes, then change the offer to v3 with command v3 at the same slot. Try a different role, a changed reply key, an expired offer and a relay fallback. | Exact recovery returns the one preparation. All changes fail. Offering alone admits no AD delivery. A separately admitted handoff yields at most one domain effect. |
| XF05 | Run the [cut and receiver cases](#cut-cases) for incumbent IQ(3) and successor a, then a and b. Repeat after restore and with the old process isolated. | One selection, at most one consumption and effect. Recover only the original result. No new incumbent start at 450. Fresh y needs separate authority for a distinct act. |
| XF06 | Lose the AD response. At 599 replay retained, known absent and unavailable histories separately. Race ADC admission with settlement at 600 in both orders. Restore a retired namespace and try reservation 4097 in the bounded ADC ledger. | Read back retained, submit identical live bytes once on proven absence, wait on uncertainty. No first admission at 600, resurrection, new capacity or fresh clock. |
| XF07 | Carry qualification and redemption through disjoint routes. Substitute the first exchange's handle, grant, reply key or participant label in the second. Restore an old-only reader. Run the [cohort and route controls](#route-cases). | Independent authorized paths work. Reject each mixed binding or forbidden observation. Without reader readiness no new write. Preserve existing readers and repeat N02 and N17. |
| XF08 | Replay ordinary issuance, contextual joining Gate B and SQLite and Synapse each with Withheld and Held under obligation across the actual cut. Include lost responses and old readers. | Require all paths and four separately reported ADC cells with witness class, refusal traces and build pins. Missing native Linux x86-64 Synapse preflight means affected runs are not-run. No combined qualification from a subset. |

#### XF05 · Cut and receiver cases {#cut-cases}

* Pin x at KQ 440. Accept KA 448, prepare IQ 455 and return IA 460
  under the same incumbent selection. Separately commit IQ at 449,
  lose its reply and prepare IA at 455 from the retained decision.
  Accept both continuations. Refuse an unprepared incumbent start
  at 450, a substituted predecessor and a first handoff at 600.
  Stop at 452 in a separate run and refuse the 455 handoff.
* At the receiver, commit x in the old row at 449. At 451 race
  exact recovery against x under the new row in both orders. Recover
  the retained result on the old path and refuse the new binding.
  Reverse the occupied and attempted rows with a successor effect
  at 451 and a stale incumbent write at 452. Require the same exclusion.
  Isolate the slot check with authenticated competing preparations
  and both arrival orders. Even without the start check, the first
  reservation excludes the other. Hide one store on restore and
  suspend writes until the full order is proved. A receiver checking
  only the selected envelope would wrongly admit two reservations.

#### XF07 · Cohort and route controls {#route-cases}

With the cohort on a, let only one upgraded node prefer b. Require
format a or no start, with no negotiation traffic. At a scheduled
switch to b, existing conversations keep a. New ones require b. Compare
office observations with the public family and reject a seeded
private version exception. Compare A's request and reply views for
redemption and the independent destination J in WR01. No visible
name, family, grant, size or version may distinguish the operations.
Detect an exposed operation-specific artifact prefix before WRITE.

## Trade-offs

A closed operation table costs a policy review for new authority and
a reader rollout for new encodings. It permits a format change without
granting a second effect. An unchanged versioned wrapper per revision
would keep multiplying replay spaces. One generic grant for all phases
would obscure the recipient's actual consent.

## Failure modes and mitigations

If the old process can still issue independently, stop the cut. If
provenance, lease bounds or current policy cannot be established, leave
the affected work pending or expired. Preserve diagnosis by phase and
failure class without copying exchange handles into common logs. A
recovered delivery, a successful decryption and a valid historical
signature each answer different questions.

## Open questions

Which concrete catalogue entries, signature encodings and template
identifiers will the owners admit for the next writer? Which deployments
can drain old writes and which can prove exclusion while serving both
readers? What measured byte, route and retention costs still fit DOK-04?
Answer before enabling the affected path. Escalate a needed change
to a frozen privacy view or clock to its owner before adoption.

## Proposed decision record {#decision}

**Status.** Candidate only. P015 owns FORMAT with P013-PEX, S023 and
the bootstrap owner. The proposed scope runs from
[historical readers](#history) through [XF01–XF08](#acceptance),
including the three gate boundaries and refusal semantics. Pin the
reviewed candidate commit and its linked inputs at decision time.
Use the inventory commit above for historical vectors, P015-012 r1
at `68e1a7e01b6ca095a82fc0f59e58a6d9af5fcd9b`, P112-001 r3 and the
existing P013, P076 and S023 contracts. Other DOK candidates indicate
dependencies only. No change to prior grants or accepted acts.

**Consequences.** A change to a binding, permitted transition or
expected outcome after adoption requires a successor revision.
Record compatible catalogue additions under their own version and
approval. Recheck affected consumers when an input changes. Concrete
bytes, installation policy, write activation and measured WB09 remain
outside the design decision. P015-013 stays open through migration.

## Next actions

1. Have both sides independently derive XF01–XF07, including the
   negative cases, and reconcile the mappings before FORMAT.
2. At WRITE bind each concrete tuple to the reviewed examples and
   exercise recovery with old and new readers. Report any new view
   or changed timing assumption before enabling the path.
3. At MIGRATION rerun XF08 and retain the separate WB09 evidence.
   Keep the earlier reports pinned to their original scope.
