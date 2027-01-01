# S010-001 – Routes for Whisper certificate issuance and public status

**DOK-03 · Revision 1 candidate · 2027-01-01.** Proposed Alpha
requirements for [S010](010-anon.md#privacy-integration-tracker)
and [S023](../023-artifact-delivery/023-artifact-delivery.md#whisper-routes).
No route, operator or new transport is approved by this document.

Based on:
- `doc/project/20-memos/orbiplex-anon.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/40-proposals/015-nym-certificates-and-renewal-baseline.md`
- `doc/project/40-proposals/112-nymosium/alpha-baseline.md`

## Executive summary

On a node serving one person, the address for a reply can identify
the applicant. So can a status fetch for one matter just before
redemption. Check both directions of the private exchange before
accepting work. Fetch public status on two independent paths
on a fixed schedule regardless of the person's activity. Demonstrate a timely
successful use as well as refusal when a required route is absent.

## Context and problem statement

[P112 issuance](../../40-proposals/112-nymosium.md#issuance)
separates eligibility from the issuer. Outside the protected ticket
protocol, the issuer must receive neither participant identity nor
identifiers from qualification. Even an encrypted exchange can break
this rule through its outer addressing, bootstrap or diagnostics.
Preserve [P112-001 r3](../../40-proposals/112-nymosium/alpha-baseline.md#revision-3)
and its [reservation disclosure](../../40-proposals/112-nymosium/alpha-baseline.md#reservation-views).

**Observed in Node `68d62afe4`.** The earlier acceptor in
`nym-issuer-service/src/runtime.rs` passes the incoming node peer
to reply dispatch. In `daemon/src/nym_status_host.rs`, `refresh`
requests a profile, context and epoch, and `refresh_one` selects
watched scopes. Preserve those families on their own terms. Neither
the earlier reply nor the earlier status request qualifies for
this profile. Test background workers and restored watches too.

## Proposed model

### Select by purpose {#purposes}

P015 declares purpose, permitted audience, logical issuer, exact
operation, deadline and required protection. S010 assesses observable
data and control on the complete path. Artifact Delivery (AD) admits
the concrete plan, owns the queue and retries, and checks its actual
adapter. Each receiving authority still authenticates the act. These
are semantic inputs to existing ports. DOK-02 owns the mapping to
versioned formats, signatures and replay identities.

| Purpose | Proposed minimum | Limit of authority |
| --- | --- | --- |
| Ticket redemption, including challenge traffic | Two independently controlled intermediaries between applicant and authorized issuer front. Require a live protected reply path before initial handoff. | One authorized item. Include fresh nym possession proof where required. No forwarding of the qualification session. |
| Reply and recovery of the original result | Two independently controlled intermediaries in the return direction. Bind fresh return authority to the original ticket's reply key, issuer, intended recipient, purpose and expiry. | Deliver only the authorized response to its holder. A transient transport address cannot alter the reply key or confer a new issue. |
| Renewal | Repeat both private checks with separate purpose, new route authorization and fresh reply key. | Preserve source continuity within the authorized binding at the issuer. No participant identity or old route handle as continuity proof. |
| Public cohort status and closure | Require two simultaneous, independently controlled paths, each with its own admitted origin-bound HTTPS egress. Only common scheduled public material. | No applicant credentials, personalized scope, ticket, private reply or use as a relay for a private exchange. |
| Public evidence for remote legs | On each public path use the same scheduled cohort fetch and upstream as status. Distribute evidence for all admitted options, including return and alternatives, on every round. | Check local readiness only. No private return capability, chosen route or personalized probe. |

These are hypotheses for review. A hop count alone establishes
no privacy property. An issuer front I1 or I2 is an endpoint of
one logical issuer. Neither front counts as an intermediary. Verify
the signed assignment of each front independently of the connection
peer. A different logical issuer cannot recover the outcome.

### Bound the combined views {#views}

Call the private intermediary adjacent to the applicant A and the
one adjacent to the issuer B. Replies reverse the direction. At each
network boundary include adjacent addresses, connection credentials,
resolution, setup, sizes, times, retries, receipts and failures in
the observed view. Inspect what each operator can actually combine
across both directions, renewal, status, logs, backups and recovery.
The table limits additional observations and does not grant access
to any new P112 field.

| Observer | Intended view and refusal test |
| --- | --- |
| Applicant and local host | The participant sees the intended operation and issuer. Local AD can resolve its authorized adjacent endpoint and plan. Keep protected content and keys in their authorized owners. No export of the local plan, participant mapping or private route reference. |
| Eligibility | Its existing participant, reservation, use and time under r3. No redemption endpoint session, applicant return address from the second exchange, nym or public source assigned by the issuer. Test inference with public certificates separately. |
| A | Applicant connection, adjacent intermediary and opaque hop traffic. No final issuer address, issuer-specific routing label, use or reply key in visible metadata. Test inference from public issue times and acts even when no other operator helps A. |
| B | Adjacent intermediary, issuer front and opaque hop traffic. No original node, participant credential or first-exchange identifier. |
| I1 and I2 together | B as adjacent peer, authorized ticket contents, nym, exact use, possession evidence, bound reply key and ephemeral return authority. No original peer or stable mailbox. Only issuer-authorized links within the binding. |
| Public egress | Fetching node, approved public upstream, timing and encrypted sizes. The upstream sees the egress and public cohort request. Neither receives a private request identifier, selection of an individual matter or participant credential. |
| Reader's access provider | If both public connections use this link, the provider can observe both flows and interrupt both. Compare endpoints, timing and sizes against public acts. Also test any private traffic on that link. No access to protected content is assumed. |
| Route evidence publishers and distributor | Each controller publishes its own service evidence. The control assessor supplies its assessment. The public upstream distributes the common set. Publishers see no reader lookup. The distributor sees the egress and ordinary cohort request, never which option a node checked. |
| Operations and recovery | Apply the union of every accessible view. Reject an administrative, key, monitoring, emergency or restore path that reconstructs a forbidden link. A redacted dashboard alone cannot establish separation. |

**Control test.** Require evidence of separate mandates and actual
control of A and B. Preserve that separation across direction
changes, failover and reuse by another request. A controller seeing
both ends by swapping roles fails. Check office and egress overlaps
against the same joint view. Reject, for example, issuer control of
A or of the egress that sees the fetching node. Two accounts, two
machines or two signatures under one administrator are insufficient.
In this proposed profile separate public egress control from A, B,
eligibility and the issuer. Egress adds the upstream to A's view or
the fetching node to B's. Check actual access as well as mandates.
Record who can recover keys, inspect traffic or read both ledgers.
Unknown control blocks protected use.

Test whether destination-specific relay pools, deterministic sizes
or a unique route reveal a forbidden endpoint even without an explicit
field. Report timing inference and collusion separately. An observer
of both network edges can correlate traffic. Neither this proposal
nor a functional test establishes protection against that observer.

**Which pool can hide the issuer?** For a private path require at least
one other independently operated destination behind B that A cannot
distinguish by the selected peer, advertised policy, access, framing,
direction, message sizes or exchange sequence. Both must be live and
plausible for the same applicant. The second destination may serve
another purpose. It never receives this request or gains authority
to issue. Two fronts of the same issuer count as one destination.
Require evidence for this condition on every usable branch including
renewal, failover and the reverse path. If discovery, a segregated pool
or a failure leaves one possible destination, refuse that path. If
evidence is incomplete, withhold use. Simply adding another name to a
directory cannot satisfy WR07.

**Public evidence.** A can know who uses the node. Given the traffic
interval it can compare public acts and certificate issue times against
the feasible issuance interval, including clock error. A lone matching
nym can identify the likely author or renewal without collusion. This
inference is distinct from a destination exposed directly by routing.
The public egress can also infer presence from the node and service
even without a reservation. Compare that view across epochs against
public acts. Also test selective loss. If one intermediary can
prevent timely use for some nodes, it can learn more from a
subsequent public act than from presence alone. Neither a shared
fetch schedule nor another relay behind that intermediary removes
its control of delivery. Test A separately for the private path.
Report all these risks alongside the P112 N17 comparison and in the
[pre-enrollment disclosure](../../40-proposals/098-alpha-ui.md#whisper-route-disclosure).
A second destination alone cannot resolve these risks. Keep the
affected profile unqualified pending P112 review under the
[change rule](../../40-proposals/112-nymosium/alpha-baseline.md#what-changes-together).
For a new inference require an X or V entry and a test in a successor
revision. No acceptance of these inferences is assumed. No
additional traffic, cover schedule or wider view is authorized here.

In WR08 compare [proposed V4 and V5](../../40-proposals/112-nymosium/alpha-baseline.md#r4-tests)
on each public path and under joint control. Delay one delivery,
then both. Keep all closure fetches after success. Distinguish
local loss from an unavailable response. No catch-up lookup.

### Admission, retry and deletion {#admission}

The local result is either an admitted plan for this attempt,
unavailable evidence, or refusal with a bounded reason. Bind the
decision to the purpose, direction, audience, policy revision,
route, limits and exclusive expiry. For a private exchange bind
the issuer mandate, front, reply key and permitted return as well.
For status and route evidence bind the approved public upstream
and cohort. Admit the public fetch from independent local policy
and current trust material before first contact. The response
cannot authorize the route used to obtain it.
Each controller supplies current evidence for its leg. The local
checker also needs the independent control assessment. No new
end-to-end route token or externally readable list of peers follows.

For remote legs use authenticated evidence distributed on a common
schedule independent of requests. Check locally the admitted controller,
scope, destinations, validity, withdrawal state and completeness of
the current publication. Include discovery, name resolution and all
control traffic in the same comparison. No on-demand lookup of B,
its status service or the return endpoint to establish readiness.
On a miss wait for the next permitted update if the budget allows,
otherwise refuse. A first hop to A cannot serve as cover for an
attempt-specific discovery query.

Before enqueue, a live return means a current local recipient binding
and return capability, authorized hops in both directions and current
service evidence with enough remaining validity and capacity through
the covering cut and planned pickup. No probe confirms future delivery.
Recheck at dispatch and pickup. A failed return cannot release the
item elsewhere or restart a clock.

1. Check authority, purpose and required protection before a
   purpose-bearing lookup, connection or probe. Use locally admitted
   discovery inputs. Require bounded hops, bytes, attempts, elapsed
   time, queue retention and independently admitted adjacent peers.
   Refuse unknown limits, loops within a direction, implicit defaults
   and expansion to additional recipients. Check bootstrap, headers, delivery and
   admission IDs, receipts and tracing against the intended views.
2. Before enqueue require evidence for every required leg, including
   return, from the current policy and approved control assignment.
   Keep the route reference local. Only a scoped, authenticated
   return capability can serve as the issuer's reply address.
   A first INAC consent, an X1 notice address or a named Agora egress
   cannot replace it.
   Missing evidence means no submission, queue item or transmission.
3. Before each transmission recheck the selected hop, remaining
   route, current authority, revocation, time and budget. Repeat
   after every change, restart or retry. A hop authenticates its
   neighbor and validates its authority without receiving the full
   plan. If this separation cannot be demonstrated, refuse the
   profile. No direct or weaker fallback is permitted.
4. On uncertain handoff keep the original outcome unresolved until
   authenticated reconciliation. After a lost reply allow only
   recovery authorized by P015. Preserve the domain intent, reply
   key, consumption and replay fence across fronts. A fresh outer
   attempt must satisfy its own route admission and the existing
   [AD identity rules](../023-artifact-delivery/023-artifact-delivery.md#outbound-authorization-and-recipient-resolution).
   If a changed wrapper would alter frozen bytes, require a separately
   authorized mapping or refuse it. Never mutate the accepted plan,
   renew the ticket or charge another issuance on transport retry.
5. Clear transient material on return, refusal or crash. Limit active
   retry state to the earliest applicable policy, operation, route
   and [r3 field deadline](../../40-proposals/112-nymosium/alpha-baseline.md#clocks).
   Keep only independently authorized local replay evidence under
   its own cutoff. No extra terminal route history, common trace key
   or cross-hop receipt index. Restore cannot revive an expired route.
   If mandatory AD retention exceeds the permitted view or time,
   report the profile unsupported. Never drop a required replay fence
   to make a route fit.

An unexpired ticket cannot cure an expired route. Conversely,
ticket expiry bars new consumption without undoing a committed
result. Test recovery against its own surviving authority and
return deadline. Require sufficient remaining time for all
necessary checks and work. A failure before admission gives no
transport effect. A failure later says nothing about an earlier
handoff to the other side.

### Public status {#status}

For each path pin the public upstream, egress, cohort, schedule,
bounded response shape and retry policy before observing private
demand. Include the same parts even on an empty round. Fetches depend
only on the schedule, authorized service availability and public
delivery state. No per-context query, personal subscription or activation of
a watch on first use. Evaluate reuse of the origin binding from
[named HTTPS egress](010-anon.md#single-hop-https-egress-for-named-agora-publication)
under a separate public policy. Isolate credentials, connections, caches and
diagnostics from the private exchange. Refuse an unapproved target
or redirect before contacting it.

Every connected reader in the cohort fetches the same public set
on schedule, including readers without nyms. Joining eligibility, preparing a
private act or losing a reply cannot start or stop that fetch.
For this candidate include a bounded route section on the same
public path. Controllers supply authenticated service facts and the
assessor supplies current control evidence independently of demand.
Distribution grants no authority. Verify coverage, origin and
validity locally, separately from the issuer's status signature.
Keep personal bindings and the actual selection local. Do not fetch
a missing section from a controller. Missing route evidence blocks
the affected route, without invalidating otherwise complete status.
Missing status cannot be supplied by a route proof. Charge the full
transfer and both checks where required. Bound any operational
records before admission and check their deletion on restore.

Manual refresh, cold start and an expired local view can request
local verification only. Wait for the next permitted fetch when
necessary. The reader uses P081-022 and DOK-05 to check signature,
scope, order, freshness and coverage. A successful transfer alone
cannot authorize return, publication or weight. An unavailable
response proves no absence of issuance.

**DOK-03 choice, 2027-01-01.** Require two independently
controlled public paths carrying the same signed material. Keep
one path only as a control for WR08. Apply [the control test](#views)
between paths, including distribution, administration, emergency
access and restoration from backups. Refuse common control of
the two route services or their supporting infrastructure that
allows one party to observe both reader connections or suppress
both deliveries. Include outsourced operations and shared transit
chosen by the services. The common signing authority remains a
dependency.

One operator delaying its own copy cannot prevent use of a
timely verified copy from the other. The reader's own access
link can still carry both connections. Its
provider can observe or delay both, and correlate the result with
public acts. Do not promise independent connectivity from the
reader. Test this exposure under WR08 even with independent route
operators. If the access provider also operates a service or its
infrastructure, apply the full [combined control test](#views).
Include every service role the provider can exercise.

Every connected reader requests both copies on every round,
including empty rounds. Neither request depends
on the other's outcome. No cancellation on first success, direct
fallback, extra probe or per-node schedule change. Admit each
path before use. Loss of one delivery after admission differs
from loss of independence or authorization. In the latter case
suspend dependent use until a valid pair is established. Never
downgrade to a single path. Keep enforcing verified stops.
Assess results at a common scheduled verification
point within the original time budget. Verify each complete value
against the same authority and floor on both paths. For each
required component of the round one
timely, complete and current copy suffices in the absence of a
verified conflict. Apply verified stops immediately, even before
the scheduled comparison. Never mix fragments across heads, fall
back to an older cut, or resolve conflicts by arrival order.
Apply the [status order](../../40-proposals/015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#advance)
also to late evidence. Authenticate route evidence independently.
Withhold the affected use on contradictory authority. No public
act may identify the supplying path or distinguish copies by a
reader-specific status reference.

One path saves bandwidth and exposes presence to one fewer
operator. It cannot alone support a claim that one operator
cannot prevent an individual fetch. Two paths cost two transfers
and expose presence twice. They cannot protect against joint
control, a missing publication or failure on the private path.
This choice alone gives no approval for accountable issuance.

### Cost handed to DOK-04 {#cost}

For each direction and admitted load record upper bounds on setup,
queueing, transfer at the admitted size, retries, verification and
recovery. Include return readiness before request admission and
actual pickup before return expiry. Supply every return
activation event and exclusive end to DOK-04. Include the wait for
scheduled control evidence as well as payload delivery. Include
the worst phase from publication to the next permitted fetch,
transfer of all parts and verified installation. Charge serial work in order.
For the required pair charge both transfers and checks under
load. Measure the common verification point with both paths and
with each alone delivering on time. Include contention and the
last usable copy. Overlap only when shown on the same timeline.
Pass these bounds to
the [release planner](../../40-proposals/015-nym-certificates-and-renewal-baseline/accountable-release-window.md#inputs).

For example, in the sequential fixture with cut 300, verified status
305, return 320 and preview 335, a verifier relying on a public
fetch at that cut has five seconds to obtain and verify the result.
The authorized return then has fifteen seconds. Measure the issuer's
local coverage check separately if it has no network wait.
An independent 300-second wait for the next fetch cannot meet the
certificate lease. This is a feasibility test, not a measured latency.

For WR05 vary the ticket phase in the [TW02 fetch test](../../40-proposals/015-nym-certificates-and-renewal-baseline/accountable-release-window.md#phase).
With preparation in 20–30 seconds the largest whole-second budget
from cut to verified installation is 94 with proved order and 93
without. For fixed 30 seconds it is 104 and 103 respectively.
Measure all parts and scheduling delay together. Recompute the
window if waiting for route evidence changes the feasible start.
A fetch below 300 seconds alone makes no availability guarantee.

## Trade-offs

A single private relay sees both ends. Two independent intermediaries
cost more and still expose adjacent traffic. A common public fetch
requires review of both presence and the effect of selective
delay, even when requests reveal no private interest. Withhold
adoption pending that review.
The [earlier bounded profiles](010-anon.md#first-bounded-realization)
remain valid only in their scopes. Neither a private-safe INAC
adapter nor [minimal trace](../023-artifact-delivery/023-artifact-delivery.md#minimal-trace-delivery-profile)
proves this composition.

## Failure modes and acceptance {#acceptance}

Use one participant per node, a second participant on another node
where needed, two authorized fronts of one issuer and independent
controls. In the positive case B also serves a live independent
destination J using the same observable traffic pattern. Match the
public directory and the applicant's access to both. Use a separate
control exchange to J and compare A's view. Never send a copy of the
issuer request to J. For the negative case remove J while retaining
both fronts. Repeat private cases for both directions and renewal. Pin policy,
role assignments, access and recovery evidence, every budget,
expiry and permitted transition before testing. For each leg count
attempted connections including failed ones, queue entries, sends
and authorized receipts. Check sender, intermediary and destination
observations separately before comparing them. Use isolated
synthetic runs for detailed comparisons. Bind observations to the
tested policy and build without adding a common identifier to traffic.

In WR01 and WR05 count direct attempts by the applicant to B,
its discovery and status services, resolvers for protected names and
the issuer fronts. Require zero, including failed connections. Expire
B's evidence before enqueue and after restore. Even with a valid ticket
expect no probe and no submission until a permitted update restores
readiness. Detect a seeded lookup made only on redemption.

**WR05 · Distribution.** Compare a reader without a nym, an idle
applicant, a redemption and a renewal on the same public schedule.
Require the same public parts and sizes at egress and distributor,
including before and after enrollment. Count zero reader lookups at
the leg publishers and assessor. Detect a seeded call for B alone.
Remove its proof from both copies while keeping complete status. Expect no private
enqueue and no extra fetch, with status still verifiable. Reverse
the omission and refuse status-dependent use. In WR07 repeat the
control test with eligibility controlling public egress. Refuse it.
In WR07 merge control of the two public paths, then separately
give one administrator emergency access to both or access to
both backups. Refuse each layout before use and after restore
even when each copy verifies. Repeat with a contractor that can
interrupt both distribution services. Include an access provider
in that role and require the same refusal. In WR05 count two scheduled
fetches per reader and round with healthy delivery, one per
path, including when the first reply arrives early.
In WR08 compare egress observations with public activity across
epochs, including connections with no private act.

| ID | Input and expected result | Repeat |
| --- | --- | --- |
| WR01 | Complete challenge, redemption and protected return through A and B, then use a covered certificate. Check both fronts, J and the destination separately. Require no distinguishing routing field or structural pattern at A. No direct applicant connection to either front. Renew with fresh authorization and key, preserving the source. | WB03/04, N02/04 |
| WR02 | Remove each provider, authority or return leg separately before enqueue. Require zero AD submissions and sends. Repeat after handoff and on restored retry. Preserve any uncertain outcome and send nothing further through a failed or weaker path. | WB03/04, N03/04 |
| WR03 | Swap public and private permissions, return key, issuer assignment and recipient one at a time. Try the old node reply address, a qualification ID in a header and an X1 notice grant. Refuse before the affected transmission. Detect a leaked peer in an isolated control. | WB03/11, N02/03 |
| WR04 | Lose the reply after durable issue at I1. Resume at authorized I2 with current equivalent protection. Recover at most the original result. Refuse a changed intent, unauthorized wrapper or changed key. An expired return route alone cannot deliver it. Race both fronts and recover one consumption. | WB04/10, N04/06 |
| WR05 | Compare idle, active and unused reservations at the same public schedule and delivery state. Repeat fresh, missing and stale status, startup, manual refresh, background retry and restored watches. Require the same cohort requests, no direct connection attempts including failed ones, and one timely verified use in the healthy case. Detect a seeded contextual GET. Replay the TW02 fetch limits and their first failing seconds. | WB03/08, WC01/08, N17 |
| WR06 | Remove authorization for one egress and refuse admission. With both admitted, redirect both upstreams or omit the same required status part on both paths. Do not install an incomplete view or fetch directly. Defer a dependent effect lacking current evidence. Then recover via a complete scheduled round within budget or stop at the local deadline. | WB06/08, WC04/08, N11 |
| WR07 | Test common administration, shared backup access, A and public egress together, B and public egress together, and the same controller at A on request and B on reply. Deny independent-control claims and protected use. In the positive case A remains adjacent to the applicant in both directions. Separate functional evidence from independent operation. Remove J, make J unreachable or give it a distinct message size. Refuse all three even with both issuer fronts live. | WB08, WC08, N17 |
| WR08 | Compare sparse and busy cohorts, ordinary lapse and urgent withdrawal, one and two reservations including an unused one across epochs. Inspect each view before and after erasure and restore. Require the declared V4 singleton inference, report X2 timing and reject undeclared joins. Refuse at exclusive expiry and on excess fan-out or loops. Detect a surviving trace identifier after its cutoff. | WB08/10, WC08, N09/17 |

**WR08 · A alone.** For initial issue and one renewal, vary the
public cohort while keeping one person on the applicant node.
Give A only its permitted traffic view and public evidence. Count
plausible nyms before and after the timing comparison. Start with
two otherwise compatible public candidates. In the sparse control
only one issue time is feasible. In the busy control both are.
Expect one and two remaining candidates respectively. Repeat with
no public act by the applicant and an unrelated matching act.
Report the false attribution. A unique match is evidence of a risk,
never proof of authorship. Compare the result with what the user
was shown before enrollment. Record no real identity in the report.

**WR08 · Selective interruption.** Use synthetic histories only.
Hold all readers online, the signed set, intended acts and clocks
fixed. Compare the healthy WR05 run with delayed or missing
delivery for a preselected subset. Vary that subset across rounds.
Use acts requiring the new cut, with no other current proof.
Record how many candidate nodes remain consistent with each
operator's observations after each public act, including when
only one remains. Repeat with ordinary disconnections, unrelated
posts and no intended publication. A missing post proves nothing.

* In a two-reader control with one timely path each, both remain
  possible on availability alone. If only one reader obtains
  the required cut in time, expect one possible node for a
  successful act. Detect the additional inference. Reject a
  claim of protection based on the passive comparison alone.
* With the required pair lose either delivery for that subset.
  With the other complete and timely, require identical eligibility,
  public timing and two possible nodes on availability alone.
  Reverse arrival order. Repeat with an older valid head on one
  path, then with conflicting authenticated heads. The conflict
  suspends the affected view. When one response is stale
  and the other proves the required extension, use the extension
  in both arrival orders. With no timely current copy,
  apply WR06. Detect a conditional second fetch and a public
  reference distinguishing the copies.
* Keep the operators independent. Give one reader a single
  local link for both public paths. Delay both copies on that
  link beyond the common check. Withhold dependent use there
  under WR06. If the second reader has a valid timely copy, only
  that reader remains possible for the successful act in this
  control. Reverse the readers. Compare with a local outage and
  inspect what the access provider can infer from the same
  history, including any private exchange on its link. Neither
  route can restore the failed access link.
* Separately interrupt A on request and reply, including renewal.
  With no authorized timely recovery, expect no new completed
  exchange. Report any corresponding narrowing even with both
  public copies present. Keep the delivery outcome separate from
  an already committed issue. Check WR04 before any recovery.

Record the residual inference, false attributions and actual
budgets with N17 and TW02. Do not retain a live node-to-act map.

## Open questions

Can the proposed operators meet the combined view limits? Require
P112 and P013 to assess selective interruption, presence at
both operators, access provider inference and the additional
cost. Record the privacy disposition and repeat the DOK-04
cost checks before use.
Which AD mapping can preserve scoped
reply authority, retention and exact retry? Which bounded schedules
leave enough time for a participant? Keep all three open until the
responsible owners review the evidence.

## Next actions and proposed decision record {#decision}

**Candidate, 2027-01-01.** Review [purposes](#purposes),
[views](#views), [admission](#admission), [public status](#status),
[cost](#cost) and WR01–WR08 before fixing B1a transport inputs.
Pin the common candidate and reviewed upstream versions at decision
time. Preserve P015-012 r1, P112-001 r3 and existing delivery
families. Return any wider view or retention to P112 for explicit
review and revision before use. Changes to required protection or
expected outcomes after adoption require a new design revision.

S010-002 owns integration. S010-003 owns retained positive and
negative evidence, including actual independence. S023 owns transport
admission. DOK-02, DOK-04 and DOK-05 own format, timing and status
evidence respectively. DOK-08 owns X1 delivery. These remain separate
from adoption of this design and from qualification of other S010
consumers. No implementation, approval or qualification is implied.
