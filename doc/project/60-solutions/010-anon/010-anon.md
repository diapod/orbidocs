# Orbiplex Anon

`Orbiplex Anon` is a Node-attached outbound privacy component that can realize stronger sender obscurity, relay indirection, and onion-like forwarding for protocol artifacts that request such treatment.

It is not specific to `Whisper`. `Whisper` is only one plausible consumer of this capability.

## Purpose

The component is responsible for the solution-level execution path of:
- outbound privacy posture realization,
- relay-capability discovery,
- derived forwarding nym handling,
- bounded hop-policy enforcement,
- and transport-level downgrade or hard-fail decisions under Node policy.

## Scope

This document defines solution-level responsibilities of the Anon component.

It does not define:
- the semantics of rumors, evidence, or association bootstrap,
- a requirement that every Node deployment ship with anonymous relay,
- application-level disclosure policy,
- or concrete cryptographic implementation details.

## Must Implement

### Outbound Privacy Profile Realization

Based on:
- `doc/project/20-memos/orbiplex-anon.md`
- `doc/project/30-stories/story-005-whisper-rumor-intake.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`

Related schemas:
- `whisper-signal.v1`

Responsibilities:
- inspect outbound routing/privacy intent on protocol artifacts,
- realize allowed profiles such as `relayed` and `onion-relayed`,
- refuse silent downgrade when the caller marked privacy posture as `hard-fail`,
- expose a clear success, degrade, or reject result back to Node egress.

Status:
- `todo`

### Derived Nym and Hop Policy Enforcement

Based on:
- `doc/project/20-memos/orbiplex-anon.md`
- `doc/project/30-stories/story-005-whisper-rumor-intake.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`

Related schemas:
- `whisper-signal.v1`

Responsibilities:
- derive forwarding nyms without exposing stable origin identity,
- enforce maximum hop count and forwarding limits,
- preserve bounded auditability of routing policy without exposing the full route.

Status:
- `todo`

## May Implement

### General Protected Egress

Based on:
- `doc/project/20-memos/orbiplex-anon.md`

Related schemas:

Responsibilities:
- provide the same outbound privacy surface to non-Whisper artifacts,
- remain reusable by future sensitive relay paths such as witness requests or protected archival handoff.

Status:
- `optional`

## AD Privacy Integration: Planned Direction

Planned 2026-10-11; the `todo` runtime status above is unchanged. Realize outbound
privacy intent through the host's
[S023 Artifact Delivery](../023-artifact-delivery/023-artifact-delivery.md)
transport-selection boundary. Consumers such as
[P013 Whisper](../../40-proposals/013-whisper-social-signal-exchange.md#transport-boundary-with-outbound-privacy-capabilities)
declare requirements; they do not construct relay chains or depend on the Anon
module name. Anon provides a narrowly admitted privacy realization behind that
boundary, not a second component-facing delivery API or admission registry.

### Implementation Recommendations

Keep privacy requirements as data: required/preferred profile, allowed relay
classes, hop/byte/time budgets, linkability scope and explicit downgrade permission.
First map those requirements onto existing routing contracts; freeze missing
schema extensions before exposing an adapter. A selected route must satisfy the
required profile before enqueue/send; re-evaluate after route changes and on retry.
If no compatible adapter exists, `hard-fail` means refusal without transmission.
An allowed downgrade is an explicit decision visible to the authorized caller,
not a successful anonymity claim.

Use existing host sealing/key-custody and AD lifecycle primitives, but do not claim
that `inac-direct` provides anonymous or onion routing. INAC may carry a protected
hop only after the profile proves that its session identity, envelope and receipt
metadata expose no more than the declared threat model permits. Each relay
authenticates and authorizes its own hop; no hop receives ambient onward authority.
The final domain acceptor remains the sole owner of end-artifact admission.

The profile must specify what the origin, each relay, destination and operator can
observe. Protect source/destination correlations, stable ids, timing and return
paths across AD recipient expansion, delivery ids, ledgers, logs and retries.
Minimize retention and bound loop/replay handling. If the existing AD metadata
model cannot meet the requested profile, report it as unsupported and close that
gap before claiming anonymity; do not weaken the claim or invent new cryptography.
The first slice may prove refusal and explicit downgrade without implementing
onion routing. Reference `node:DEV-GUIDELINES.md` for authorization-before-effects,
bounded lifecycle and honest recovery semantics.

For [P112 N15](../../40-proposals/112-nymosium.md#alpha-gate), apply
the same AD check to confidential reports, help requests and replies.
Where retaliation is a risk, anonymity is mandatory. Exclude an implicated
operator from the route and processing of the report. Resolve an independent
recipient through the protected intake owner. If route or recipient
assurances are missing, retain access to local help and report the refusal
privately. Never queue a weaker route or forward to the usual operator.
Neither the named Agora proxy nor encryption alone proves anonymity.
External channels listed by [P098](../../40-proposals/098-alpha-ui.md#accountability-views)
are offline guidance only. Never resolve, probe or select one as a fallback.

### Whisper timing input to S010-001 (DOK-01 r1) {#whisper-timing-input-to-s010-001-candidate}

For [EC08](../../40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#boundary-vectors)
give DOK-03/04 separate route costs for redemption, protected
return, renewal and public cohort status. Include discovery,
queueing, route changes, misses and resume after expiry. Reject
weaker fallback before queue and on resume. Check two rare epochs
and an unused reservation for new links. Route qualification
and the choice of intermediaries remain open.

For the [DOK-04 candidate](../../40-proposals/015-nym-certificates-and-renewal-baseline/accountable-release-window.md#inputs)
bound the phase between status publication and the common fetch
under load. Compare aligned and independent schedules without a
request-triggered fetch. A transfer duration alone omits this wait.

### Whisper issuance and status (DOK-03 candidate) {#whisper-routes}

[S010-001, Whisper scope r1](whisper-accountable-routes.md#purposes)
proposes two independently controlled intermediaries for private
redemption, return and renewal. Evaluate the more limited public
cohort fetch separately. Compare the combined views across attempts
and over both directions. The first bounded realizations below
remain scoped to their original consumers.
Two fronts of one issuer cannot supply the destination diversity
required by WR07. Check service and return evidence without a
request-specific lookup. WR08 compares public acts under ordinary
loss and selective interruption. Require two independent public
paths on every scheduled round. Use one as a control only.
WR07 rejects shared control, emergency access or backups at
the route services and their suppliers. WR08 also tests the
reader's own provider seeing or delaying both public connections.
Operational independence remains to be demonstrated.

### Post-Alpha persona reservations {#persona-transport}

[P112-018 F-06](../../40-proposals/112-nymosium/persona-proof-feasibility.md#transport)
reviews whether an admitted route can carry a private request and
reply without exposing a failed attempt outside the allowed views.
Use S010-001 to describe each observer. Include discovery, return
traffic and retries in NP04, both on an idle path and under load.
A named Agora egress result supplies no such evidence. Reject a
route that distinguishes denial from abandonment for an observer
required to see identical traffic. No automatic fallback.

For [both H profiles](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#inference)
repeat NP06 and NP09 with the same public acts and swapped targets.
Check whether discovery, route selection, issuer, deadlines or
retries identify the target at eligibility. Include a participant
with a known restriction. Compare the eligibility traffic for a
redeemed and an unused ticket through cleanup. A use-specific status
request fails even without a clear payload. Alignment alone cannot
clear this review.

### Privacy Integration Tracker

This is the single-source tracker for the S010/P013 AD integration, not a claim
that anonymity is implemented.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| S010-001 | Freeze privacy profile and metadata threat model | in-progress | S023 routing/admission contract | Record observable data per actor, request/result shapes, hop authority, budgets, downgrade/refusal rules and metadata-retention limits. Evaluate AD ledger/recipient expansion and whether INAC is suitable per hop. Review [DOK-03 r1 and WR01–WR08](whisper-accountable-routes.md#acceptance) before B1a for accountable Whisper, including the distributor of route evidence, the joint view at public egress and selective interruption on each path. Keep unsupported guarantees explicit. |
| S010-002 | Compose privacy provider with AD route selection | todo | S010-001 | Reuse declared middleware/host adapter contracts, sealer and AD lifecycle; unavailable required privacy refuses before enqueue/transmission, allowed downgrade is visible, and retry/fallback cannot weaken a hard requirement. No consumer-owned relay topology or private delivery queue. |
| S010-003 | Retain privacy and failure-boundary acceptance | todo | S010-002 | Prove missing-provider refusal, policy changes during retry, relay failure, bounded loops, duplicate/replay handling, return-path scope and diagnostic redaction. Any implemented multi-hop profile has retained per-actor metadata evidence against S010-001; direct TLS/INAC success is not anonymity evidence. Reconcile Node ledger with only the proven profile. |
| S010-002-REPORT | Enforce mandatory anonymity for protected intake | todo | S023 route selection, P112 N15 intake contract | For Alpha, withhold the required provider before enqueue and, separately, before retry after restart. Verify zero transmissions, no fallback, no notification to the implicated operator and no report data in diagnostics. Test replies too. This refusal check can close independently of full S010-002/003 and cannot qualify anonymous delivery. |
| S010-002-AGORA | Realize a single-hop HTTPS route for named Agora publication | done | S010-001 (profile-specific limits below); S023 exact named routing | Prove the scoped Matrix publication and live relay readback path defined below. Show refusal before transmission with missing or changed authority, and retain observations at the origin, the egress, the homeserver and both relays. This row can close independently of the broader S010-002 and S010-003 profiles. `node:docs/evidence/agora-publication-delivery/2026-12-03-named-room-egress/README.md`. |

## Out of Scope

- rumor semantics and threshold policy
- final disclosure decisions
- application-level room bootstrap policy
- mandatory deployment in every Node

## Consumes

- artifacts carrying outbound routing/privacy intent, including `whisper-signal.v1`

## Produces

- delivery outcomes for Node egress under direct, relayed, or onion-relayed posture

## Related Capability Data

- `anon-caps.edn`

## Notes

Anon may be attached as a separate process or service. Callers should depend on the declared outbound privacy capability, not on the module name itself.

## First bounded realization

The [case-authority contract](../../40-proposals/013-whisper-social-signal-exchange/case-authority.md)
adopts a single-relay profile behind AD selection. Origin, relay and destination
have separate hop authority; the destination sees the relay, not origin metadata.
Required privacy has no downgrade. Three local loopback processes qualify this
profile separately from the domain verifier. This contract is not implementation
or evidence of onion, collusion-resistant or globally anonymous delivery.


The AD single-relay foundation now distinguishes explicit one-way custody from
request/response. Audience presentations carry no return capability; omitted
mode preserves legacy scoped responses. Mode and exact circuit policy remain
bound across restart/retry and retain finite custody horizons. A separate
three-loopback-process WSS/AD/INAC fixture observes one-way receipt, exact source
replay and no return output with raw privacy scans. Domain ports remain fixtures:
this does not close S010 or PEX retained qualification, implement onion routing,
or establish resistance to relay/destination collusion or physical independence.


### Single-hop HTTPS egress for named Agora publication

Design decision for [P035 publication](../../40-proposals/035-agora-topic-addressed-record-relay.md#publication-intent-and-destination-readback),
2026-12-02. Implementation and qualification are tracked in S010-002-AGORA.

The first positive non-direct profile uses one explicitly adopted HTTPS
forward proxy with CONNECT for the Matrix Client-Server origin and each
approved Agora readback origin. The operator controls the egress and admits
the exact upstream HTTPS authorities and bounded connection use. The origin
holds its publication and relay credentials and performs normal upstream TLS
verification inside the tunnel. Ambient proxy selection, redirects, TLS
interception and direct fallback are excluded from this profile.

The source requests `relayed / hard-fail` for this path. The provider must meet
the declared relay class and hop constraints. One egress cannot satisfy
`onion-relayed`. The PEX circuit remains the sealed, bounded artifact exchange
for its admitted families. HTTPS tunnelling preserves the caller's authority
checks at each request boundary and does not add another enqueue or retry owner.

| Actor | Observable material in the bounded profile |
|---|---|
| Origin | Adopted egress, upstream identities, the exact author material and all requests. |
| Egress | Origin connection identity, upstream authority, encrypted traffic sizes and timing. |
| Homeserver | Egress connection identity, the admitted Matrix account and device, room, transaction and event. |
| Each Agora relay | Its room observation and admitted readback inputs, including the intent key in the signed binding. Its HTTPS handler sees the egress connection and can correlate requests for the same attempt. |

Use upstream credentials and account/device metadata that do not identify
the origin node or participant to the destination for this profile. A token,
client certificate, forwarded origin header or account binding that reveals the
origin makes the route ineligible. A signed author nym and its declared scope
remain visible to the ordinary recipients of the record. The profile protects
the origin network address from upstream peers that do not collude with the
egress. It provides no guarantee against timing correlation, a colluding
egress, or an upstream with independent identity evidence.

AD binds one egress route to the exact handoff. Current consent, egress
adoption, upstream identity and credential scope are checked before the Matrix
identity probe, audience check and event send. Agora applies the same checks to
its challenge and signed readback requests. A changed origin or relay binding,
withdrawal, expiry or missing provider stops new effects. Failure keeps any
unresolved admission unresolved. A retained authenticated fact remains
verifiable without an egress.

Qualify on separately controlled origin, egress and upstream endpoints.
Observe the socket peer and metadata at the homeserver and at both relays,
including after restart and loss of the Matrix acknowledgement. With the
egress removed, prove zero direct requests while preserving confirmed
historical readbacks. Verify that an unrelated upstream cannot be reached
using the admitted route. Report the observed metadata and actor topology
without publishing addresses, credentials or per-intent route correlations.
The PEX-001 evidence does not establish these properties for Agora.

The 2026-12-03 A1b run measured three separately observed HTTPS upstreams
with 18 matched requests across the homeserver and the two relays.
A blocked egress yielded zero direct requests and historical readback
still verified. The unrelated upstream refused with HTTP 403. The fixture
used one homeserver on a single host. Onion routing, collusion and timing
correlation retain separate acceptance criteria. `node:docs/evidence/agora-publication-delivery/2026-12-03-named-room-egress/README.md`.


### Ordered-case runtime qualification, 2026-11-07

The narrow S010 single-relay profile is qualified with PEX-001 for real loopback WSS/AD/INAC and ordinary source/authority/audience actors. Missing relay and withdrawn retry policy hard-fail. This is no onion, collusion, physical-host or global-observer guarantee; S010 parent scope remains open.
See `node:docs/audits/ACCEPTANCE-LLR007-LLR008-PEX001-2026-11-07.md` and `node:docs/evidence/portable-admission/2026-11-07-case-continuity-qualified`. Earlier staged pending claims are superseded only for this bounded profile.

The boundary review confirms one sticky admitted relay per destination, an operator-only privacy profile projection and no downgrade. It fixes an idle WSS service-budget defect but leaves PEX-002 concurrent-observer liveness open. See `node:docs/audits/REVIEW-LLR007-LLR008-PEX001-2026-11-07.md`.
