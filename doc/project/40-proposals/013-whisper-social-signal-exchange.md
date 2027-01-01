# Whisper Social-Signal Exchange and Threshold Bootstrap

Based on:
- `doc/project/20-memos/orbiplex-whisper.md`
- `doc/project/20-memos/orbiplex-anon.md`
- `doc/project/30-stories/story-005-whisper-rumor-intake.md`

Related:
- `doc/project/40-proposals/078-weak-signal-harvester.md`
- `doc/project/40-proposals/079-cross-federation-alliance.md`
- `doc/project/30-stories/story-014-dormant-contest-entry.md` (acceptance story
  for [dormant-fact resonance](#dormant-fact-resonance-2026-10-27))

## Status

Proposed (Draft). Baseline and post-MVP continuations have separate trackers;
none of the continuations below claims runtime completion.

## Date

2026-03-23

Revision: 2026-10-28 ([contract review and F-01–F-24 disposition](013-whisper-social-signal-exchange/contract-review-2026-10-28.md)).

## Executive Summary

This proposal defines the v1 shape of `Orbiplex Whisper` as a privacy-bounded
social-signal exchange layer for rumors, early pattern detection, and later
association bootstrap.

The key decisions are:

1. Whisper exchanges weak social signals rather than confirmed facts.
2. Whisper must keep rumor semantics explicit through the whole flow.
3. Whisper performs local redaction and user-approved rewriting before publication.
4. Anti-Sybil controls in v1 should be budget- and policy-based, not semantic
   duplicate detection.
5. Threshold crossing should lead to a deterministic bootstrap proposal rather than
   automatic human enrollment.
6. Onion-like or relay-based anonymity should live behind a separate outbound
   privacy capability and be requested by Whisper through routing intent rather
   than embedded into Whisper itself.
7. Whisper also carries bounded `trace` statements about artifact creation,
   dispatch, receipt, or possession. A trace defaults to digest-only disclosure;
   inline content requires explicit consent and remains a claim rather than a
   receipt or attestation.

## Context and Problem Statement

Orbiplex currently has room-oriented answer exchange, procurement flows, archival
thinking, and growing support for provenance-rich artifacts. What is still missing
is a bounded way for nodes to share socially meaningful weak signals such as:

- "people in different places may be experiencing the same organizational abuse",
- "users may be hitting the same harmful moderation pattern",
- "a dignity or safety issue may be distributed rather than isolated",
- "ambulance refusal followed by severe complications may be repeating as a systemic emergency-care failure rather than as isolated bad luck",
- "independent inventors in different countries appear to be converging on the same technical approach without prior contact",
- "several communities have independently bootstrapped structurally similar solutions to an unmet need".

The second class of signal — idea convergence — is as important as the first.
Where problem signals serve early detection and collective response, idea signals
serve co-creation: connecting people who have independently arrived at a similar idea
before their paths diverge irrecoverably. Both polarities deserve first-class support.

Without an explicit social-signal layer, nodes either:

- keep such signals entirely local and fail to correlate them,
- or improvise ad hoc messaging that risks oversharing, weak provenance, and
  accidental rumor amplification.

The system needs a middle layer:

- weaker than evidence,
- stronger than private intuition,
- bounded enough to be privacy-aware,
- and explicit enough to support thresholding and association bootstrap.

## Goals

- Define `Whisper` as a distinct protocol family for rumor-style signal exchange.
- Keep rumor semantics explicit and never flatten them into evidence by accident.
- Make local redaction and user approval part of the publication path.
- Support interest registration and threshold detection without premature disclosure.
- Support deterministic association bootstrap after critical mass is reached.
- Keep transport-level anonymity modular through an outbound privacy capability.

## Non-Goals

- This proposal does not define full evidentiary case management.
- This proposal does not define final governance or adjudication procedures.
- This proposal does not define semantic duplicate detection for rumors in v1.
- This proposal does not require onion-style transport for every Whisper message.
- This proposal does not define the full relay/privacy provider contract beyond its
  boundary with Whisper.
- This proposal does not define source-corpus harvesting from documents, mail,
  or configured feeds. Weak Signal Harvester (Proposal 078) is the upstream
  discovery tool that may prepare reviewed local findings before Whisper intake.

## Decision

Orbiplex should treat `Whisper` as a dedicated social-signal exchange layer with the
following v1 lifecycle:

1. local rumor intake
2. local redaction and idiolect reduction
3. user approval of the sanitized result
4. `whisper-signal` publication
5. optional `whisper-interest` registration on receiving nodes
6. `whisper-threshold-reached`
7. `association-room-proposal`
8. explicit local human opt-in into the next-stage room or process

Transport anonymity remains a separate concern:

- `Whisper` expresses routing intent and privacy posture,
- Node egress resolves that posture through any installed outbound privacy or relay
  capability,
- Node decides whether the requested posture can be satisfied, degraded, or must
  fail.

## Proposed Model

### Message classes

The Whisper protocol family has two first-class message classes with different
semantics:

- **social signal** — `whisper-signal.v1`, whose `signal/polarity` is `problem`
  or `idea`; it may participate in correlation, thresholding, and association
  bootstrap;
- **trace statement** — `whisper-trace.v1`, a bounded provenance assertion that
  an artifact was created, handed to a transport, received, or held at a stated
  time. It never participates in social-signal thresholding.

`public-gossip.v1` remains a separate explicit public publication contract. It
is not a Whisper message class and is not silently produced from either a signal
or a trace.

A trace is weaker than an `execution-receipt.v1`, delivery receipt, or
attestation. Its enclosing signature identifies who made the assertion; it does
not prove that the asserted event happened. An optional `evidence/refs` list may
point to independently verifiable receipts or attestations without duplicating
their payloads.

Trace disclosure has two modes:

- `digest-only` is the default and carries artifact digest, byte length, and
  optional media/schema metadata;
- `digest-and-content` additionally carries bounded base64 bytes and requires a
  `consent/ref` validated by the authoring host before publication.

Digest-only disclosure is data minimization, not anonymity. A digest of
predictable or low-entropy material can still support guessing and
cross-context correlation. Classification, recipient, and disclosure policy
therefore apply to both modes, not only to inline content.

For `digest-and-content`, the referenced consent or authorization fact must bind
the exact artifact digest, disclosure scope, author or represented subject, and
validity window. When content contains data about several people, local policy
may require authority from all relevant subjects or refuse inline disclosure.
The reference string alone grants no authority. The v1 wire cap is 32 KiB;
host/federation policy may lower but not raise it.

V1 deliberately does not define a network-visible consent artifact. The
`consent/ref` is a sender-local audit handle and need not be remotely
dereferenceable; it should not disclose a participant id or private policy
record. A federation that later needs portable consent evidence must define a
separate signed contract rather than reinterpret this opaque reference.

The schema requires SHA-256 and a declared byte length. The implementation must
decode inline bytes, enforce the host cap, and compare both byte length and digest
before accepting or publishing the trace. A public relay can validate the
contract and signature, but cannot infer that an opaque consent reference names a
valid local decision; that authority remains on the sender's host.

### 0. Signal polarity

A `whisper-signal` carries one of two fundamental polarities:

- **`problem`** — the signal describes a distributed harm, failure, or dignity risk.
  The lifecycle goal is early correlation and, where critical mass is reached,
  collective response or protective action. The signal grade expresses protective
  risk and urgency. Emergency assistance
  paths may be triggered.
- **`idea`** — the signal describes a convergent idea, creative discovery, or
  emerging approach that multiple people or groups appear to have independently
  reached. The lifecycle goal is to propose co-creation or collaboration between
  parties who have not yet found one another. The signal grade expresses convergence
  strength, co-creation potential, or urgency of matching interested participants. Emergency
  protocols are never triggered.

`signal/polarity` is a mandatory field on `whisper-signal.v1`. The two polarities
share the same lifecycle but differ in urgency, redaction posture, and the nature of
the resulting association room:

- problem → support, coordination, or protective response room,
- idea → co-creation or collaboration room.

### 1. Rumor semantics remain explicit

Whisper artifacts are not evidence artifacts.

The protocol must preserve a lower epistemic class such as:

- rumor,
- weak signal,
- correlated signal,
- only later, if procedurally justified, confirmed case.

This is a semantic safety boundary. The system must not let a rumor become
"confirmed" merely because many nodes repeated it.

### 2. Local redaction before publication

The raw text entered by a user or operator should remain local by default.

A local Weak Signal Harvester (Proposal 078) may prepare candidate findings from
documents, mail, or other configured sources before this step. Such findings are
not Whisper artifacts. They enter Whisper only after local import, grouping,
review, and explicit user/operator action. The Harvester must not publish
`whisper-signal.v1` directly.

Before publication, Whisper should run a bounded local workflow for:

- anonymization,
- paraphrase,
- idiolect flattening,
- privacy and risk review.

The output of that workflow should be user-reviewed and user-accepted before any
network-facing artifact is emitted.

Protective anonymization in this workflow is aimed at people and protected local contexts. It should not blindly erase names of companies, hospitals, ambulance operators, or other institutions when those entities are plausibly part of the harmful pattern and do not require protection.

When a local helper such as `Monus` prepared the draft, downstream policy should
still be able to distinguish user-authored, operator-observed, Monus-derived, and
Monus-plus-Sensorium-derived signals.

For role semantics, the outgoing `whisper-signal` should preserve both:

- `sender/node-id` for the infrastructure actor carrying the publication, and
- a pseudonymous authored role through `rumor/nym`, attached `nym-certificate`,
  and `nym` signature over the outgoing artifact body.

When Whisper uses the nym path, the backing `participant-id` should remain on the
local or issuing side of the boundary rather than being disclosed in the
wire-level `whisper-signal` artifact itself.

The [P112 Alpha profile](112-nymosium.md#admission) requires an
accountable nym for public signals. Check submission rights at publication
and source status at aggregation. Certificate expiry or a bar on new
submissions alone leaves an otherwise eligible source in the count.
Honor a withdrawal of influence even after certificate expiry through
epoch end. Preserve the single P015 source across renewed
certificates and participant keys in the same context and epoch. Keep
private case evidence out of the signal. A trace never adds a source.

The optional post-Alpha [P112 persona profile](112-nymosium/nym-personas-and-operation-proofs.md#counting)
would let the author select a standing public key. Count the eligible
source for the matter and epoch independently of that key. Require
exact grants for the signal and any separate disclosure acts. Keep
the forwarding nym independent. In NP03 pin one counting profile
and test overlap with legacy records. Never pool incompatible counts
to satisfy a release condition. The current fresh-key rule stands.
Reserve before revealing the chosen key to the issuer. In
[NP08](112-nymosium/nym-personas-and-operation-proofs.md#public-correlation)
compare sparse and grouped status changes. Withdrawing influence
in two contexts can link both histories even after a correction.

Before admitting a standing key for Whisper, run the
[P112-018 review](112-nymosium/persona-proof-feasibility.md#inference).
Repeat [N17](112-nymosium/alpha-baseline.md#reservation-views) in NP09.
Compare a sole issuance applicant, an unused successful request
and two possible authors. Only the counter reserves the unit in
this profile. Keep the frozen P112-017 r2 view as the control.
If eligibility alone can reliably match a participant to the public
key, reject that profile under G1 even with the PV2 warning. The
link can expose every signed use of the key. Keep the draft local
and require the author to choose any alternative explicitly.

For [P112-017 profile H on r2, draft 1](112-nymosium/persona-privacy-baseline.md#h-profile)
compare [four configurations](112-nymosium/persona-privacy-hidden-use.md#profiles)
separately. In `H` and `H+hold` qualification ends the involvement
of eligibility in that request. In [NP09](112-nymosium/persona-privacy-hidden-use.md#vectors)
swap the applicants for W1 and W2 while holding public reports fixed.
Check whether eligibility can infer the swap from timing, refusals
or public status changes. Compare with `r2` and `r2+hold` respectively.

In NP08 retain both sources under I2 and withdraw both under I3
within 15 minutes of the decision, with the author offline and both
grants expired. Control topic Z remains unchanged. The feasibility
of hidden use remains open. For each configuration that clears the
handoff, replay both cases with S011 in
[P112-020](112-nymosium.md#tracker).

For author disclosure conditions, [P112-024](112-nymosium/private-threshold-counting.md#contract)
keeps the withdrawal match inside the private threshold calculation.
[P112-025](112-nymosium/hidden-use-counting-experiment.md#fixture) defines
the H histories. P112-027 retains [synthetic controls](112-nymosium/hidden-use-counting-experiment.md#execution)
after the r1 rejection.
Compare a withdrawal that changes the decision with one that
leaves it unchanged. Keep exact counts and
excluded sources out of the result. In both H profiles apply I3
privately at [every use of live weight](013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers).
Readers verify the required cut at release commit. Neither I3 nor
its correction publishes a per-source status change. Test the
[owner's inference](112-nymosium/private-threshold-counting.md#owner-view)
from inventories and successive outcomes. Test [coordination](#private-coordination)
independently and then combine the observations. The experiment
leaves existing rules unchanged.

<a id="private-benefits"></a>

The post-Alpha [P114 example](114-private-reputation-and-benefits-across-nyms.md#collection)
concerns a separately recognized contribution by a consenting public
author. No payment follows from publication or crossing a source
threshold. Keep claim material out of the signal and source count.
Exclude protected intake. Publishing as a steward grants no claim on
the reporter's behalf.

### 2.1. Web-derived origin through publication {#web-origin-publication}

Adopted design extension, 2026-11-04; P013-WEB-001/002 are `in-progress`, not a claim
about current wire formats or prior M4 acceptance. Whisper consumes
[P078 reviewed drafts](078-weak-signal-harvester.md#web-source-retention-and-origin)
backed by [P084 original custody](084-sensorium-web-observation-connector.md#web-original-custody).
At publication admission, this profile requires a current owner-confirmed
original-custody check and the exact reviewed origin summary. Publication must
not silently drop provenance or replace a web-derived origin with `direct-user`.
The review identity binds the approved content, origin summary and custody
claim; changing any of them requires a new review, not an implicit retry.

P013 owns the shared, bounded origin summary for local drafts, signed Whisper
signals and `public-gossip` publication. Its proposed axes are:

| Proposed field | Semantics / initial vocabulary |
|---|---|
| `origin/source-kinds` | Nonempty bounded set: `web`, `personal-report`, `document`, `mail`, `sensorium`, `unknown`; mixtures remain explicit |
| `origin/collection-method` | `manual-selection`, `configured-monitoring`, `media-monitoring`, `mixed`, `unknown`; web alone does not imply monitoring or journalistic media |
| `origin/processing` | Bounded set of material transformations: `extracted`, `summarized`, `grouped`, `model-assisted`, `redacted`; empty means no declared transformation, not proof of an untouched source |

These names/vocabularies are recommendations for P013-WEB-001's schema freeze.
Reuse one closed origin-summary sub-contract and pure validator/projector in the
actual publication families, rather than copying fields or encoding semantics
in free-form `gossip/tags`. Existing `source/class` and `gossip/source-kind`
remain their own authorship/source-posture axes; contextual `source/ref` remains
P015's participant-source identity, not a URL, body digest or article id.
`epistemic/class`, confidence and authority are unchanged by an origin label.

The summary is covered by the ordinary publication signature; it records an
authenticated publisher assertion, not independently proven web provenance.
Public views render a stable label such as "Web source" or "Media monitoring",
with "AI-assisted" separately when declared. Legacy records render origin as
unknown, never personal testimony by default. Promotion to `public-gossip`
preserves the reviewed summary through the same publisher/Schema Gate path.
Readers do not fetch source material to render it. Raw originals, exact URLs,
local finding ids, private artifact refs, body digests and collection timing do
not accompany the label automatically; each needs independent disclosure review.

[P100: Text Origin Labels](100-text-origin-labels-and-propagation.md) proposes
a host-tracked label that can serve as a consistency check for
`model-assisted`: text whose label names a model must not be published without
that declaration. The label does not replace the verified inference lineage
that `model-assisted` already requires, and signed signals keep carrying only
this summary.

Before committing publication, revalidate the finite custody claim through its
owner and bind that result to the exact prepared publication. Expired/missing
material refuses new promotion under this profile. If a committed publication
is later delivered or replayed after expiry, do not rewrite its signed bytes or
pretend continued source availability; current availability belongs to a separate
authorized view. Retention expiry does not retract a public record or grant
indefinite custody. A stronger minimum publication-retention horizon, if wanted,
must be an explicit admitted policy, not inferred from rumor lifetime.

Collection is not corroboration: copies or summaries of one article do not
become independent reports because different nodes republish them. Reuse local
Harvester lineage/dedup and existing correlation policies; do not publish private
hashes for global dedup or conflate content lineage with P015 distinct-participant
counting. This extension makes origin visible; it does not solve syndicated-copy
or Sybil independence. Urgent protection retains its existing path and authority,
without silently waiving the origin claim's meaning.

### 2.2. Package-defined fields in reviewed rumors (planned) {#p013-ext-001}

Whisper is the first proposed consumer of the
[P085-047 extension contract](085-operator-sovereign-extensibility-and-experiment-packages.md#p085-047).
Target a successor to the closed `whisper-signal.v4` body. A middleware or
JSON-e Flow can propose a field before review. Show its name, value, definition
publisher and intended audience to the author; a change invalidates approval
of the previous preview. Preserve the [contextual nym](015-nym-certificates-and-renewal-baseline.md#contextual-whisper-continuation-2026-10-25)
and epistemic class. Even the field name may disclose an affiliation.

Public disclosure is a separate adoption in a successor to `public-gossip.v2`
under [P035](035-agora-topic-addressed-record-relay.md#public-gossip-extensions).
Include only entries explicitly reviewed for that public audience. Keep opaque
private entries out of the public projection. Both current versions retain
their closed schemas.

For the shelter pilot, a participant node and an Agora both recognize an
external publisher's definition once their federation endorses that digest.
Before endorsement, an operator's local admission applies only at that
operator's node or service. The view identifies the publisher, the source of
admission and the author reporting the three places separately.

| ID | Work item | Status | Acceptance |
| :--- | :--- | :--- | :--- |
| P013-EXT-001 | Adopt P085-047 for a reviewed signal and its separately approved public projection | todo | A Flow proposes three available shelter places. A second node without the middleware verifies the signed signal and the field definition offline and attributes the count to the author and the definition to its publisher. Without the definition it still reads the base rumor. A change after review cannot be signed with the old approval. Public readback omits a withheld field, including its name. Claiming the shelter confirmed the count requires separate evidence. |

### 3. Bounded anti-Sybil controls in v1

The v1 baseline should use simpler controls instead of semantic dedup:

- rumor budgets per author scope and time window,
- forwarding budgets,
- derived-nym depth limits,
- hop TTL,
- optional deterministic `signal/similarity-key` for fixture-grade or explicitly
  policy-defined thresholding,
- trust- and policy-aware thresholding.

This proposal explicitly rejects hard semantic duplicate gating for v1, because:

- semantic equivalence is expensive and ambiguous,
- false positives would be operationally harmful,
- the system first needs clean contracts for rumor classification, budgets, and
  disclosure scope.

### 4. Interest without disclosure

Receiving nodes should be able to say:

- "this may matter locally"
- "I am interested in further correlation"

without revealing the underlying person, case, or internal notes.

This lets the system correlate signals before identities are exposed.

### 5. Deterministic threshold bootstrap

When critical mass is reached, the system should not:

- automatically merge people into a room,
- or choose a bootstrap authority ad hoc.

Instead, participating nodes should deterministically derive a small bootstrap set
that publishes an `association-room-proposal` with:

- initial room policy,
- disclosure assumptions,
- bootstrap expiry,
- and moderation or witness expectations.

For Agora M4, the first threshold function is deliberately narrow: at least two
distinct eligible nodes publish public/federated `whisper-signal.v1` records with
the same `topic/class` and deterministic `signal/similarity-key` within a bounded
time window. This is an implementation smoke rule, not a claim that production
Whisper has semantic duplicate detection.

Threshold and proposal records are public meta-signals, not public gossip.
`whisper-threshold-reached.v1` means that a projection or issuer claims a
policy-defined correlation was observed. `association-room-proposal.v1` means
that a redacted/bootstrap-only coordination surface is proposed. Neither record
publishes the underlying social narrative; `public-gossip.v1` is a separate,
later publication step requiring explicit human, collective, or policy authority.
That publication step may be independent of Whisper, or it may follow opt-in
association. An `association-room-proposal` is therefore a possible precursor to
public gossip, not a required precondition.

The signer roles are intentionally split. A source `whisper-signal.v1` is signed
by the source nym or other admitted author. A derived
`whisper-threshold-reached.v1` or `association-room-proposal.v1` is signed by a
projection authority, because it is a claim about a projection result rather than
a firsthand social statement. The first implementation may use one projection
node or delegated projection key, but the protocol should remain compatible with
future static or reputation-selected committee authorities that attach inline
selection and quorum proofs.

#### 5.1. Private coordination in H after Alpha {#private-coordination}

**Control model only, 2026-12-31.** The [P112-025 r1 decision](112-nymosium/hidden-use-counting-experiment.md#design-review)
rejects exact coordination in H and H+hold. The procedure below
defines the observations in a synthetic history. No pair emission
campaign or live activation follows. For the new action see
[the r2 invitation](#h-invitation).

**Proposed on 2026-12-30.** A community may learn that enough
independent sources support proposing a room. It need not learn
how many qualified or which reports counted. Keep M4 and the
existing contextual v2 profile unchanged.

1. At policy admission fix the audience, minimum, schedule and
   first-emission slot for the context and epoch. The projection
   authority verifies this independent mandate. It cannot add,
   move or selectively cancel checks. Only authorized closure of
   the whole phase may cancel future coordination points. Use
   only a context authorized for that audience. A digest
   of a private subject can still identify it. Withhold the pair
   if announcing the matter itself would exceed consent.
2. At a permitted opportunity ask [P112-024](112-nymosium/private-threshold-counting.md#purposes)
   the `coordination` question. Apply [participation](013-whisper-social-signal-exchange/author-disclosure-conditions.md#coordination-independence)
   per contribution before counting. A protected report defaults
   to `excluded`. Explicit `allowed` permits counting only. Compare
   distinct eligible sources to the policy minimum in this epoch.
   Count the initiating source if eligible. No ADC author exclusion
   or later-epoch increment applies.
3. At commit check the clock and the complete basis again. Only
   a verified positive result can freeze an announcement and
   its linked proposal together. All replicas share one check per
   scheduled opportunity. A negative result consumes that check
   and leaves the first-emission slot open. A lost reply never
   authorizes a second query. Defer on uncertain commit history.
4. Verify the signed pair offline against the original decision.
   A later loss of support neither rewrites history nor rearms the
   slot. A new action requiring current support must have its own
   admitted check. Keep it disabled until then. Joining the room
   and releasing protected content require separate consent.

**Participation in H, 2026-12-31.** Under [P013-COORD-002 r1](013-whisper-social-signal-exchange/long-lived-rumors.md#coordination-participation)
the original commits the case key regardless of choice. Only after
registration can that key authorize private changes per report,
audience and epoch. P015 publication rights stay fixed. Use a
closed roster of case authorities. Without ADC, H defaults to
a case authority independent of projection. With ADC the counting
authority remains responsible for the case. Test [HC08](112-nymosium/hidden-use-counting-experiment.md#inference)
in both layouts. With two sources and a known I3,
even a reader may infer participation from the final absence of a
pair. Test the worst permitted joint consent rate for each observer,
including those who know one or both permissions. With two eligible
authors, a room proposal alone can disclose the choice of either
one. That conclusive observation suffices to reject r1. An
equal-output comparison concerns additional exposure only.

Order changes privately, outside audience status. Require the
current private predecessor only to opt in. Set the signed
withdrawal deadline to the earlier of the committed case end
and epoch end. Accept a first delivery once at any head while
the case is active and strictly before that deadline.
Reserve withdrawal and retry capacity per original. Verify the
case signature and scope before charging that reserve. Allow two
opt-ins per source in one context, audience and epoch. Refuse a
redundant opt-in on the same original without charge, using only
its local command history. Exact retries and withdrawals cost no
unit. Refreshes preserving the [epoch terms](013-whisper-social-signal-exchange/long-lived-rumors.md#participation-terms)
preserve consent. A change of terms requires authorized phase
closure and fresh consent in a new epoch.

Count only permission held continuously from the cut through
evaluation. At acceptance verify all intervening changes. Losing
a pinned contribution or its permission invalidates preparation.
Also withhold on any audience-visible retraction in scope between
evaluation and acceptance, even of an uncounted report. A new
report alone or a pending opt-in leaves the basis intact. Never
substitute or recount.
Unknown order defers. Never infer exclusion from missing history.
Neither withdrawal nor expiry retracts the report or changes ADC.

**P112-024 revision 1.** Bind the [scheduled point](112-nymosium/private-threshold-counting.md#opportunity)
to both original slots across replicas. Require [complete prefixes](112-nymosium/private-threshold-counting.md#input-coverage)
and [witnessed acceptance](112-nymosium/private-threshold-counting.md#commit)
of one pair intent. Charge the projection authority and context
for booked capacity. Keep the ADC reserve unavailable to projection.
Check the public authority's limits directly. Only ADC needs
[unlinkable author quotas](112-nymosium/private-threshold-counting.md#author-quota).
The independent policy fixes an exact tick or pools all intakes
for a single private draw per round after its last cutoff.
Compare [epoch and per-round booking](112-nymosium/private-threshold-counting.md#booking-calendar).
Preserve the complete schedule, both slots and cumulative usage
across admission decisions. Check every possible assignment for
peak load, quotas, the margin before the next cut and time for the witness
plan plus reconciliation before erasure. The owner cannot request
another draw. Every observation must fit the same cut and window.
Test delayed evidence, repeated aborts and
[missed contributions](112-nymosium/private-threshold-counting.md#contribution)
on an independent projection. Verify [availability review](112-nymosium/private-threshold-counting.md#availability-review)
after point erasure, including omissions and incomplete coverage.
In [P112-026](112-nymosium/private-reconciliation.md#experiment)
account for every scheduled check even if no pair was announced.

In the reference profile the projection owner must commit the pair
on a positive result while the slot, audience, participation and
other permissions remain valid. Bind any discretion at admission.
Test [an omitted mandatory action](112-nymosium/private-threshold-counting.md#completion)
against a lawful stop and a lost delivery. No automatic publication
or membership follows from oversight. Count the pair as one cohort
unit across both slots and handovers. Require separate closure of
the coordination tally even for an empty epoch. Never borrow ADC
conditions to meet its minimum.
Keep point records, epoch totals and the durable pair separate
under [the retention rules](112-nymosium/private-threshold-counting.md#retention).
Before enabling a combination, apply [MV3](112-nymosium/private-threshold-counting.md#joint-inference).
A crossing and a negative ADC result bound the count. Test unequal
minima with prior knowledge and a permitted later epoch separately.
At equal base minima the total is exact. Only the original epoch
also implies participation by the author's source. Reject any
combination that newly determines either protected fact.

**Candidate artifacts.** Test `whisper-threshold-reached.v3` with
the public scope, epoch and end, projection authority, policy
reference, minimum, threshold ID, decision round and bounded proof
of success at that cut. Bind the audience, proposal intent and
witnessed acceptance interval to the evidence. A reader must be able to
check the authority, policy and required round offline, even after
expiry. A proof from preparation alone cannot establish acceptance.
Omit `sources/distinct-count`, `basis/record-ids`, source tags and
public commitments to enumerable sets. Reuse the shape of
`association-room-proposal.v2` only under an explicit pairing rule.
Its `threshold/record-id` names the announcement. It cannot name
a contributing report. Require the same authority, profile,
context, epoch and threshold ID. Reject old or unknown combinations
in H. These are design candidates only.

**Implementation and acceptance.** Reuse [P015's first-emission checks](015-nym-certificates-and-renewal-baseline.md#h-coordination)
and [S011's projection boundary](../60-solutions/011-whisper/011-whisper-impl.md#private-coordination).
Model the historical pair separately from live status. Neither
reads nor subscriptions may invoke MPC. Use only the
[retained controls](112-nymosium/hidden-use-counting-experiment.md#execution)
from [HC01–HC08](112-nymosium/hidden-use-counting-experiment.md#coordination-acceptance).

#### 5.2. A probabilistic invitation in H {#h-invitation}

**P013-COORD-003, proposed 2026-12-31.** A community can invite
people to talk about a river on its existing calendar even if
nobody has reported anything. Authorize the topic, audience, text
and time independently of reports. Ask for [fresh permission](013-whisper-social-signal-exchange/long-lived-rumors.md#invitation-permission)
to let each contribution affect the chance of sending the invitation.
Keep the choice private. Do not select recipients from the inventory.

Before admission publish the versioned rule for the audience.
Include the scope, calendar rule, minimum, both probabilities,
one opportunity per matter and the possibility of interruption.
Every invitation links to that same rule without a personal
identifier or a tracking request. Never publish the assigned
private tick, selected rate or choice history. Ordinary notices
for other meetings follow their own calendar even after silence.
They consume no private inputs.

**Admission and ownership.** Before intake the independent
P013 policy seals the finite [group partition](112-nymosium/private-threshold-counting.md#suggestion-booking).
Include transitive overlaps, existing commitments and aliases.
Admit at most two groups for the reference community across the
whole plan, including unused allocations. Never split, relabel or
renew to reset that cap. Refuse later scopes bridging both groups.
Each group has one purpose. Offer only the corresponding opt-in,
even if nobody has requested a prompt. The group cap applies
within this community only. Protect capacity separately
for each possible request. A withdrawal cannot redistribute it.

The projection authority owns the invitation slot. Keep it
outside the P015 pair, membership and disclosure journals.
An admitted booking fixes the terms. Reserve execution when due.
At one prebooked opportunity the [r2 calculation](112-nymosium/private-threshold-counting.md#suggestions)
commits the invitation or silence. The projection authority sees
no count or threshold answer. With complete coverage and zero
eligible sources the invitation remains possible. Preserve the
ordinary withdrawal path. Count only continuously eligible
originals. Exclude an original on uncertain withdrawal precedence
under complete coverage. Stop on uncertain authority to act or
missing required coverage.
Hand off the same fixed batch shape on action, silence or abort.
Keep retries on the same decision. Never emit the r1 pair, claim
that people have come forward or update a public interest counter.
Room creation and joining still need their own authority and consent.
No invitation can authorize disclosure.

For the [P112-025 r2 observer reference](112-nymosium/hidden-use-counting-experiment.md#action-observers)
deliver a positive invitation at 43499. At 43500 and 43501
block both first delivery and retry. A case authority learns
the message only with audience access. Hold the roster fixed,
vary one person's permission and score the resulting observation.
Keep the two-author substitution as a separate I3 control.
With zero eligible sources, enumerate the ten HA01 values.
Expect three invitations to the entire audience and seven
silences under perfect delivery.

For the [P112-027 reference](112-nymosium/hidden-use-finite-experiment.md#references)
derive counts, order, delivery and observer views independently
of the P112 model. Pin the version before comparison. Review
the [utility assumptions](112-nymosium/hidden-use-finite-experiment.md#utility)
before running. Justify prevalence, relative value, losses,
cost and nuisance limits separately. Reproducing the arithmetic
leaves utility unresolved. Report ordinary calendar behavior,
no invitation, constant-rate and always-send controls.
For [P112-029](112-nymosium/hidden-use-protected-experiment.md#routes)
pin the invitation workload, deadlines and expected losses in
the candidate manifest. Compare idle and full audiences under
HP04–HP07. Review the measured costs separately under P104-033.
No participant study follows.

| ID | Task | Status | Dependencies | Acceptance |
| --- | --- | --- | --- | --- |
| P013-COORD-001 | Model the rejected exact coordination result in H | todo | [P112-024 r1](112-nymosium/private-threshold-counting.md#design-review), P015 first emission and P013-COORD-002 r1 | P013, P015 and S011 supply independent synthetic histories to [P112-027](112-nymosium/hidden-use-counting-experiment.md#execution). Reproduce MV2, HC02 permission inference and HC08 scores including the zero controls. Combine with P013-ADC-012 for MV3. Record the frozen G1 rejection in P112-018. Skip pair execution. |
| P013-COORD-002 | Supply the [r1 private participation reference](013-whisper-social-signal-exchange/long-lived-rumors.md#coordination-participation) | todo | P013-LLR-006, P013-LLR-008, S026, [P015 scope](015-nym-certificates-and-renewal-baseline.md#h-coordination), P112-024 r1 | P013 and S011 owners model the private order, the shared two-unit limit, free redundant refusals, withdrawal races, expiry at evaluation and acceptance, retry and restore. Check same-original floods, both expiry plans, visible retractions of counted and uncounted reports, offline refresh and phase closure. Test the closed roster, shared control, audience polling and final absence. Score consent separately from authorship. Check the worst admitted joint consent rate, certainty on individual outcomes and equal-output controls. Supply only control histories for P013-COORD-001. Execute shared mechanisms in P112-027 where r2 uses them. Derive [HI01 and HC outcomes](112-nymosium/hidden-use-counting-experiment.md#participation-review) for both permission checks, including separate authorities, I2, I3, correction and erasure. Review actual views with P112-017 and P112-018. No live signing use. |
| P013-COORD-003 | [Neutral invitation](#h-invitation) in H | todo | P013-COORD-002 order and limits, [P112-024 r2 frozen under P112-028](112-nymosium/private-threshold-counting.md#suggestion-review), P015 and S011 | Pin the independent [P112-027 invitation reference](112-nymosium/hidden-use-finite-experiment.md#references) before comparison. Supply the [HA01–HA03 and HA06–HA08](112-nymosium/hidden-use-counting-experiment.md#action-tests) reference. Derive [MS01 and MS03–MS07](112-nymosium/private-threshold-counting.md#suggestion-tests) for invitations, excluding requester probes. Test the group cap, isolation, zero weight, I3, expiry, both withdrawal orders, ambiguous precedence, fixed text and policy link, committed silence, one decision across replicas, ordinary meetings and independent room consent. Derive [HA02 correction rates](112-nymosium/hidden-use-counting-experiment.md#action-cuts) and the last delivery at 43499. Compare the operator with and without audience access. Reject an exact pair or inferred interest. Pin the I workload separately for P112-029 HP04–HP07. |

### 6. Explicit consent gate

Threshold crossing may justify a next-stage room, but not silent enrollment.

Humans must remain opt-in at the point where:

- more information is disclosed,
- identities are correlated more directly,
- or a dedicated room is joined.

## Distribution and Local Storage

A whisper is a content artifact; *how* it reaches receivers is a separate
question. This proposal freezes two coequal distribution mechanisms and
one local storage rule.

### Agora as one distribution surface

A whisper MAY be published as a first-class Agora record (proposal 035)
with:

- `record/kind = "whisper"`,
- `content/schema = "whisper-signal.v1"`,
- `author/participant-id` carrying the `rumor/nym` as a
  `nym:did:key:...` identity (proposal 035 §2 invariant 9),
- `author/nym-proof` carrying inline-first `nym-certificate.v1` material
  sufficient to verify the current nym without remote lookup, plus optional refs
  for longer lineage, audit, or reputation history,
- envelope `signature` produced by the nym's private key,
- ingest admitted by the attestation gate (proposal 041) with the nym
  certificate accepted as the attestation artifact under the topic's
  configured ingest mode.

When a whisper travels on Agora, identity, authorship, timing, the
canonical record identifier, and the signature live in the **envelope**,
not in the `whisper-signal.v1` content body. This mirrors the
envelope-vs-content reconciliation applied to `resource-opinion.v1` in
proposal 026 §2.

| Concern | Where it lives |
|---|---|
| pseudonymous author identity | envelope `author/participant-id` = `nym:did:key:...` |
| nym authorization binding | envelope `author/nym-proof` with inline-first certificate material and optional refs |
| authoring timestamp | envelope `authored/at` |
| canonical signal identifier | envelope `record/id` |
| signature over canonical bytes | envelope `signature` (Ed25519 by the nym key) |
| topic routing | envelope `topic/key` (conventionally `ai.orbiplex.whispers/<topic-class>` for public/federated whispers; `private/<name>` for direct-only INAC artefacts that must never be carried by Agora) |
| whisper semantics | content body validated by `whisper-signal.v1` |

Agora distribution is appropriate when:

- the whisper's `disclosure/scope` is `federation-scoped`,
  `cross-federation`, or `public-aggregate-only`,
- the author wants addressable subject-index presence under a public
  topic,
- the relay operators' ingest policies (proposal 041 §4–§5) match the
  whisper's risk and routing posture.

For `cross-federation` disclosure, Proposal 079's `alliance-policy.v1` may be
one local admission input. It does not replace Whisper's own author,
disclosure, redaction, or publication checks, and it does not transfer Seed
Directory or Agora authority.

Agora distribution is NOT appropriate for whispers whose
`disclosure/scope` is `private-correlation`; those SHOULD travel via
direct node-to-node exchange.

This is a **SHOULD, not a MUST**, by design. On public Agora
deployments the semantics of `private-correlation` are incompatible
with Agora's publication properties (public topic enumeration,
subject-index presence, per-topic digest), and any such deployment
SHOULD refuse these whispers at ingest. A closed / intra-organization
federation (e.g. a corporate deployment whose Agora relay is
authenticated, non-public, and governed by its own ingest policy) MAY
choose to carry `private-correlation` whispers internally, because the
exposure surface of such a relay is already narrowed to the
organization. The rule is therefore scoped to disclosure semantics,
not mechanically to the `agora-record.v1` envelope — operators of
non-public federations are trusted to decide.

### Direct node-to-node exchange as the second distribution surface

A whisper MAY travel directly between participating nodes without
touching an Agora relay. The **wire format remains the same
`agora-record.v1` envelope**, so canonicalization, signature rules, and
self-verification are identical; only the transport and the addressable
scope differ:

- transport: node-to-node authenticated channel realized through the
  outbound privacy capability (see "Transport Boundary" below),
- scope: the receiving set is determined by direct node selection or
  by interest registration (`whisper-interest.v1`), not by public
  topic subscription,
- retention: governed by each receiver's local Memarium policy; there
  is no shared substrate to enforce uniform retention across
  receivers.

Direct exchange is appropriate when:

- `disclosure/scope = "private-correlation"`,
- routing requires `hard-fail` anonymity and no Agora relay can
  guarantee it,
- the whisper is an early pattern probe that has not yet crossed any
  threshold that would justify durable public presence.

### Direct copies of public rumors {#f2f-whisper}

For [P042-F2F-003/004](042-inter-node-artifact-channel.md#f2f-tracker),
reuse the released record and its required verification material. Preserve
the distinction between a public signal and an explicit `public-gossip`
publication. Never promote a private signal for this purpose. Check the
audience, author approval and anonymity posture before even offering a
copy. Direct delivery can expose the association between a peer and a nym.
For F2F08 and F2F10 require [forwarding permission](040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#permissions)
for each new audience. Charge the authenticated forwarding contact.
A return to the depositor grants no new release or source.
Apply the [P042 plan selection](042-inter-node-artifact-channel/f2f-admission-baseline.md#plans)
before adding INAC. In F2F01 refuse an unclassified peer leg. In
F2F10 suppress even a support probe when disclosure is forbidden.

In [F2F08 and F2F10](042-inter-node-artifact-channel.md#f2f-acceptance),
deduplicate exact copies before applying the existing contextual source
rule. No extra source per path, no pooling across audiences or epochs
and no revival of withdrawn influence by replay. Keep private PEX
delivery separate.

### Interest discovery and bounded private dissemination

For `private-correlation` whispers, Agora-discovered topic interest is
**eligibility, not delivery entitlement**.

An Agora topic interest record may say that a node is willing and able to
receive private whispers for a topic class via INAC or another acceptable
private exchange path. It MUST NOT imply that every matching private
whisper must be delivered to that node. The origin node is responsible
only for **bounded initial dissemination** under local egress policy.

A node selecting recipients for a private whisper SHOULD choose a small,
policy-bounded set using criteria such as:

- topic-class compatibility,
- accepted `disclosure/scope`,
- private transport support,
- local egress budget,
- declared intake capacity,
- node or operator assurance,
- diversity across federation, jurisdiction, operator class, or
  reputation band,
- deterministic epoch sampling, so popular topics do not always route
  to the same receivers.

Wider awareness SHOULD be achieved by thresholded aggregate artifacts
and consent-gated follow-up, not by raw private-signal fan-out. A million
nodes expressing general interest in a popular topic therefore does not
create a million-message delivery obligation.

### Holder-assisted redistribution

A node that receives and stores a private whisper MAY later act as an
additional holder and redistributor, but only when all of the following
are true:

- the signed whisper and local Memarium policy allow forwarding or
  custodial redelivery,
- the receiving operator explicitly enables holder availability for the
  relevant class of whisper,
- the node publishes only a bounded availability signal to Agora, not
  the private whisper itself,
- the node enforces the same disclosure, routing, budget, consent, and
  audit constraints that applied to the origin node.

The holder availability signal is a discovery hint, not a public shadow
copy of the whisper. It SHOULD avoid raw `signal/text`, raw keywords,
case-specific timestamps, and other reconstructive metadata. A safe v1
shape should be closer to:

- topic class or coarse topic family,
- accepted private transport profile,
- disclosure scope accepted by the holder,
- capacity and rate limits,
- assurance / relay / witness class,
- optional opaque availability token for correlation with direct
  follow-up.

Publishing holder availability for a private whisper is itself a
disclosure act. Public Agora deployments SHOULD treat per-signal holder
availability as sensitive and may refuse it unless it is sufficiently
coarse, delayed, thresholded, or explicitly authorized by the whisper's
policy. Closed / intra-organization federations MAY use more specific
holder availability beacons when their ingress and visibility policies
make that exposure acceptable.

Holder-assisted redistribution does not require an Agora availability
record. A trusted node MAY contact a peer directly over INAC and offer a
private whisper transfer using a bounded topic hint such as "I hold a
private whisper for topic class X under disclosure scope Y". The peer
MAY then request the artefact, ignore the offer, or ask for operator
review before requesting it.

This offer/request/transfer path is independent of the whisper's origin:
the held whisper may have been authored locally, received directly,
received through a trusted relay, restored from Memarium custody, or
obtained from a later holder. What matters is the signed artefact, its
forwarding policy, local holder policy, and the receiver's intake policy.

Receiver decision policy MAY be:

- **default policy** — deterministic local rules request or refuse the
  offered whisper automatically,
- **operator approval** — the node notifies the operator and requests
  only after explicit approval,
- **advisory automation** — an Inquirium-backed local advisory model evaluates
  the offer against policy and recommends or triggers a request, subject to
  configured autonomy limits and audit logging.

The offer itself MUST NOT contain raw `signal/text`, raw keywords, or
other reconstructive metadata. It should be no more specific than the
minimum needed for the peer to decide whether to request the artefact.

The same whisper MAY move between distribution surfaces over time:
what starts as direct node-to-node exchange and later crosses a
threshold (§5) MAY be republished to Agora as `whisper-durable`
(record kind registered in proposal 035 §3), with the transition
gated by the explicit consent step (§6).

### Memarium as local storage

Regardless of distribution surface, the **local storage of a whisper**
— both authored and received — is the node's Memarium (proposal 036).
Memarium carries:

- the signed `agora-record.v1` envelope byte-identically (requirements-014
  NFR-004), so the whisper remains verifiable and reshippable whether
  it first traveled via Agora or directly,
- the action trace for the whisper's lifecycle (draft, redaction,
  approval, publication, forwarding, interest counting, threshold
  detection),
- the privacy policies that determine whether the whisper can be
  replayed, forwarded, or exposed outside the node.

Memarium is the authoritative local archive; Agora (where used) is a
replicated publication surface. A whisper never stored in Memarium
never existed from the local node's perspective. A whisper stored in
Memarium remains replayable for the custodial redelivery flow
(proposal 040) subject to the node's current retention and disclosure
policy; the author's consent and the receiving relay's current
ingest policy both remain authoritative at each reship.

#### Shared public archive

P013-ARCHIVE-001 owns one host consumer for every eligible public rumor
admitted by local Agora. It runs without a participant or an author
session. Subscriptions only wake the consumer. Each periodic S020 pass
also discovers topics, including those created after startup, through
the [covered P035 feed](035-agora-topic-addressed-record-relay.md#covered-local-admission-feed).
Rotate work across topics in bounded batches under the scheduler deadline.
Resume interrupted pages from the last durable contiguous acknowledgement.
Report incomplete coverage and the owner refusal if a page cannot progress.
Never use a targeted network lookup to repair a gap. A stopped operator
cut under P035 permanently ends this attachment. Keep the last justified
cursor and show incomplete coverage even after relay capacity returns.

The installation owner must explicitly attach the P035 feed. Provisioning
requires an independent, live decision for the registered source and the
protected archive and manager directories. Keep these directories separate
from each other, the module data, the entire participant profile, its
sibling activation directory and any P007 file custody directory. Reject
both nesting directions after resolving aliases at provisioning and launch.
Use the resolved archive and manager paths for the lifetime of the grant.
The installation manager must keep their parents trusted and stable.

Before taking the stopped writer lease, present the resolved deployment
and requested action to the manager. Match both canonical roots, registered
relay allocation, source generation, collection and slot reservation
against an independent selection. A shorter deadline is allowed. Approval
for creation cannot authorize resumption or conversely. Check the selection
again after review. Refusal or a changed mapping at this boundary must
leave both roots and the feed untouched. Recheck supervision and expiry
around every live decision. After writes begin, an interruption can leave
an installed collection or a committed attachment.

With the relay stopped, check the retained interval and capacity before
creating a collection. Seal the installation and initialize its cursor
before attaching the feed. A retry
may finish an interrupted attachment only from the same sealed installation
with intact membership and an initial cursor. After progress, require the
original reservation. Preserve incomplete state for investigation if the
seal or cursor is missing. Provisioning grants no authority to run the job.

For the participant installation, require the [P007 installation manager](007-pod-identity-and-tenancy-model.md#local-ownership-and-role-selection)
for source inspection, stopped provisioning and launch. Bind each decision
to the current daemon incarnation. Review the final host configuration
together with the archive selected for that installation. On every restart
obtain the pairing from the manager's independent inventory. A proposed
startup file cannot establish or replace this pairing.

When one manager reviews the pair, keep that decision live until the host
delivers the daemon, supervision and archive control together. Opening the
stopped host is an intermediate step. Check the pairing before inspection,
at the authority checks for creation and resumption, and before and after
launch admission. Apply the earliest applicable deadline. On expiry or
revocation withhold the handles. A write may already have completed.
Review any interrupted attachment separately before resuming.

After handoff, the opening deadline has served its purpose.
Keep both supervision and the independent
archive grant live. Losing either or beginning daemon shutdown blocks
subsequent reads, writes and releases at their next authority check,
including checks on already open projections.
A restart requires fresh admission even with unchanged identity and custody.
This control does not require an enrolled participant or a browser session.

Before scheduling and on each pass the host verifies the existing cursor, P036
membership history and the covered inventory for the designated consumer.
Check the relay instance and slot reservation in the same snapshot as the
released positions. A release ahead of durable progress blocks the pass.
A backlog or a lost acknowledgement need not block startup. Startup cannot
create a replacement cursor, advance progress or acknowledge a release.

A successful S020 launch covers one bounded pass. Report whether any
positions in the inventory captured for that pass still await release,
including positions on other topics. A failed launch makes no positive
coverage statement. A prior success cannot cover a later gap. This
observation says nothing about later admissions or the current availability
of an individual record. Keep counts, topics and cursors out of this report.

Only this consumer writes the [shared P036 collection](036-memarium.md#shared-public-archive-producer).
For the same public input, policy, clock and state, `public_archive_binding`
has the same result for own and received records. Keep public signed
provenance intact. Local origin, private author workflow and the cursor
do not enter this function. Keep local delivery metadata outside
shared membership. Preserve every admitted public `agora-record.v1`
envelope byte for byte, including superseded statements and retractions.
Exclude drafts, private messages, refusals and pending intake. P013-PA-003 may only read local lifecycle
observations. It cannot append or repair a missing envelope. Remember,
decline, absence of a choice and forgetting leave the shared archive unchanged.

B24 requires local v2 on profile v4 and actual v5 on profile v6 received
from another node via named AD publication to this SQLite relay, including
publication, correction and retraction. This uses the qualified transport
as a fixture. Repeat with no local authors, a paused consumer, late topic
creation, restart and rebuild. Compare all shared traces for the same
document under both origins. Include withdrawal history and verify that
the author path cannot write while the consumer is paused. Existing Agora
receipts may still suggest local origin on a single-participant node.
Disclose this limit on forgetting. B23 and B24 make no erasure or
indistinguishability claim about those receipts.

#### Private authorship memory

P013-PA-003 owns the removable reference used by DFR-003. It is the only
private join between an admitted participant and an archived rumor for
this view. It grants no right to sign, correct, retract or retry. Before
sending, seal the actual `remember` or `decline` choice against the opaque
intent in the participant partition. Offer an unobtrusive opt-out. Never
infer a missing choice from a default, replay or possession of a signature.
Keep the choice outside Agora, AD and the author document.

For `remember`, reserve capacity for the private reference and its later
suppression before recording the first attempt. On exhaustion, refuse
before emission and allow a fresh explicit `decline` without using that
capacity. A reservation carries no authority, choice or retention start.
A retry may reuse the same slot through the original reconciliation
window. Recheck it before sending. A missing slot prevents sending and
creation of a reference. A crash before intent commit leaves at most an
empty reservation that expires at window closure without a Vault session.

The first attributed [local SQLite commit](035-agora-topic-addressed-record-relay.md#guarded-local-sqlite-publication)
anchors memory to the original receipt time. The sole private reference
seals `record/id`, `recorded/at`, `retain/until` and `retention/decision-ref`.
No copy of the label, text, nym, certificate, places, transport or signing
material belongs here. Bind the lifecycle in the removable sealed decision
representation under the [P036 horizon rule](036-memarium.md#removable-authorship-decision).
Use participant Vault secrets and independent domains for the lookup and
suppression tags. The host fence key must not index public identifiers.
Rotate without losing suppression or refuse reconciliation.

On restart, resolve the frozen intent, saved choice, exact first receipt,
local record lifecycle and suppression tag. No signature, remote fetch,
resend or archive write is part of reconciliation. For `remember` alone,
recheck live authority, deadline, same present lifecycle, absence of a
marker and effective decision at the serialized write. Keep at most one
link per participant and record. Erase the pending instruction upon
resolution, forgetting or window closure, no later than the P015 tombstone.
A late receipt or archive write cannot reopen the window.

Show publication and memory separately after restart. An unverified
commit stays unknown. For a confirmed commit awaiting storage, display
the reconciliation deadline. Temporary loss withholds access without
changing the clock. Report the actual expiry on success. At definitive
window closure without a link, report failure only for a confirmed commit
and a pending affirmative choice. Serialize this with creation. For an
absent user keep a private, non-actionable failure notice for at most 24
hours from closure or until acknowledged, whichever comes first. Include
no content, nym, identifiers or links. Never infer failure from an
inaccessible store.

On forgetting, expiry or verified record end, atomically close access and
all recreation paths. Reserve space at intake for a private suppression
tag through the last live reconciliation window and an opaque cleanup
handle usable with a locked Vault. Reject older operations even after
the marker expires. Remove the sealed link, lifecycle, choices, decision
history, indexes and derivatives. Verify physical removal from active
storage, auxiliary files and temporary copies. For SQLite use secure cell
deletion, drain readers and clear temporary journals. If using WAL,
checkpoint and truncate it. Once the authorized removal is durable,
a crash or blocked SQL commit must leave the entry invisible through
the owner. Report pending cleanup until the exact successor is durable.
Resume before serving the partition, without another user decision.
Refuse inconsistent recovery state. A reader holding an earlier snapshot
may retain its old bytes until it releases the snapshot.

An installation may process opaque cleanup handles without opening
a participant Vault. Keep due times confidential outside that Vault
as well. Authenticate the schedule against the installation, partition
and exact inventory. A missing or mismatched schedule cannot authorize
deletion. Check each reference against its sealed deadline before
release even when maintenance is delayed. Opening a schedule grants
neither a content read nor a new retention decision.

Use the separate host-only P024 grant `whisper.participant.memory-reconcile`
with purpose `settle-own-local-memory` on the private memory receiver.
The trusted participant presenter can request `reconcile` after a local
publication result and on return during the original window. Use the same
command and result family as the page below. Bind the work handle and
revision, signed byte digest and destination as in the
[local command](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#participant-local-publication-commands).
Require a current interactive lease. Only the supervisor supplies the
matching profile, live policy and authorized local archive reader.
Resolve the saved choice under the P015 writer even after stop.
Never change that choice, contact the relay, debit a send or derive
memory access from permission to publish or observe.

Return the resulting work revision and one private memory outcome.
`awaiting-receipt` requires a separate admission check. `awaiting-archive`
includes `reconcile/until`. `remembered` includes `retain/until`.
`no-request` means there is no affirmative instruction or link to act on.
`closed` means recreation is suppressed. Neither status reports a failed
publication. Loss of access withholds the result. After a lost reply,
refresh the work selection and reconcile again using the saved receipt.

For a supervised return to a confirmed local admission, the manager
may approve this separate purpose and pin the installed archive before
login. A passive read distinguishes waiting for the shared record from
an available record with an outstanding instruction. While waiting,
show the original reconciliation deadline. Once the record is available,
offer a single-use action only before the earlier of that deadline and
the effective first retention deadline under the applied policy. Compute
the latter from the original admission time without creating a decision.
Show this earlier cutoff. For an existing link use its saved term and
any applicable reduction. If the private term has elapsed, keep the
confirmed admission visible without a save action, even before cleanup.
This passive result does not attest deletion or permanent suppression.
Use the same command under its original grant and
check the current retention policy again when executing it. The form
cannot submit a choice. A saved link shows its own retention deadline.
A missing archive reader may hide the private status without changing
the saved receipt. A new login with observation alone reveals no
memory status.

Hold the private result while rendering it outside the owner locks.
Before release, check the original session, grant generation, lease,
work revision and applied retention policy again. Read the current
memory outcome and its exact deadline under the participant lock.
For a pending or retained reference also verify the shared record's
lifecycle. Forgetting or extending a reference can change this result
without changing the work revision. Withhold an outdated view and
require a fresh selection. This check cannot settle a choice, create
a reference on archive arrival or reverse a completed action.

Before recording a pending ceiling change, preflight every partition,
including retired ones. Report blocked directory ordinals only to the
manager. Preserve the prior policy on failed preflight. A failure after
the pending write still requires resuming that exact transition.

Save the verified signed local receipt in P015 first. For a saved
affirmative choice then mark its private reservation under the partition
writer for expiry. If that step fails, the receipt and outstanding choice
preserve an unresolved memory outcome. Reconcile from that receipt on
return, within the original deadline. Never hide admission because of
a private storage failure. Never infer confirmation from
a reservation created by an older writer. Creation, suppression and
closure consume the same slot. At closure only an outstanding confirmed
slot yields a failure notice. Discard its tag. A delayed cleanup uses
the original close time, even while the participant is locked.

Coalesce concurrent failures into one private indication while at least
one unacknowledged failure is younger than 24 hours. Return no count,
record, time or work handle. Under a live unlocked lease,
`whisper.participant.memory-notice` reads this indication via `notice`
without archive access. Only a positive reply includes an opaque
`notice/binding` for the current session and generation.
`whisper.participant.memory-acknowledge` authorizes `acknowledge` of that
generation alone. On a stale binding or lost reply read again. Neither
command needs the original journal or permits any change to a link.

Use separate P024 grants `whisper.participant.memory-review-extension`
and `whisper.participant.memory-extend` for `review-extension` and
`extend`. Both require an unlocked participant and a verified live
archive lifecycle. The request names a session handle and a positive
total duration in seconds from the original receipt. Show the previous
deadline, requested and effective durations, any clamp and the new
exclusive deadline. Refuse an unchanged or shorter term. A review
does not write a decision. Its binding covers that session, envelope,
lifecycle, active policy, terms and an exclusive review deadline of
at most five minutes or the existing link deadline, whichever comes first.

Confirmation must echo that binding, review deadline, handle and request.
Reconstruct history against its original admitted resolutions and recheck
all preconditions under the participant writer at commit. Append one
fresh private decision, replace the envelope and timer together, and
clear the previous warning. A lost response requires another page.
The old handle cannot append twice. Neither action can publish, recover
an expired link or write to the archive.

The private P024 routes `whisper.participant.memory-list` and
`whisper.participant.memory-forget` require separate current permissions,
one live participant lease and a command bound to that session. Use
`whisper-authored-memory-command.local.v1` and
`whisper-authored-memory-result.local.v1`. Neither operation requires
a surviving P015 intent, certificate or relay receipt. The P015 writer
still serializes the partition and supplies the durable clock floor.

A page examines up to 16 private references in session handle order from
an exclusive authenticated cursor. Recheck the stored deadline, exact
shared lifecycle and current authority before returning an ID. Return
the session handle, record ID, original acceptance time and effective
exclusive deadline. Include a private `retention/notice` only for an
automatic clamp (`default-clamped`) or a shortening under P036
(`ceiling-reduced` with the fixed `effective/at`). Keep the notice
with the link until superseded by a stricter cutoff or erased.
No lookup or activation may disclose a policy identifier or a count.
Follow the cursor even on an empty page. Pages do not share a snapshot.
The handle selects one sealed version and cannot authorize an action.
A stale selection requires a new page. Apply ordinary viewer restrictions
separately before disclosing the public document.

Add the host-only `whisper.participant.memory-visible` permission for the
`visible` action. Pair it with a separate P026 list or continuation in
the same active session. It accepts no participant, record, handle or
cursor. Resolve the ordinary viewer page first, without private inputs.
After the viewer call, intersect only displayed IDs with the current
participant's live references. Verify the sealed version, exclusive
deadline and exact shared lifecycle as for a management read. Never
select an anchor, a lookahead or a record withheld by P026. A missing
reference contributes nothing. Incomplete evidence withholds the result.

Return only the matching IDs in viewer order in a separate private
response. Follow the ordinary viewer cursor, including on an empty
intersection. No private selection changes public page bytes or reaches
the relay. Recheck both permissions and the live viewer before release.
This action cannot list management handles, extend retention or publish.
Management and forgetting remain available without opening a viewer.

In an open management view, clear each row at its own exclusive deadline.
Clear an extension review at its original cutoff, even when it proposes
a later date. A trusted local renderer of the authored list may use one
display deadline for the whole nonempty selection. Use the earliest of
the matched links' deadlines and the current Vault lease end. Recheck
the same selection and cutoff after rendering. Keep this deadline out
of the `visible` response, ordinary pages and empty selections.
Expiry initiates no request. A fresh read must pass all checks again.

Forgetting by handle needs no archive access. Keep suppression only
through the original reconciliation window. After that window remove the
link without creating a marker. A lost acknowledgement requires a fresh
read. Neither operation may scan public records for a participant.

A blocked private removal can leave the partition awaiting cleanup.
On that specific owner response to Forget, redirect to a fresh protected
list read. If cleanup is still pending, show only a private status and
ask the participant to reload. Withhold rows, handles, counts, controls
and any claim that the list is empty. The pending removal may predate
the selected action. Never claim that this particular link was removed.
The owner resumes its saved instruction before serving the list. Neither
reload nor restart repeats a forget command. Other failures remain refusals.

Generic carriers must refuse recognizable private memory documents with
`private-custody-carrier-required` before model observation or dispatch,
event capture, delivery or application backup export. Inspect nested JSON
and complete JSON documents in text fields. Match the private command,
result or reference in `schema` or `content/schema`, the unsealed reference
in `entry/kind`, and the combination of `memarium-retention-decision.v1`
and `record/kind = whisper-authored-reference`. A retention setting or
a public rumor alone does not establish a private link. Producers remain
responsible for unlabelled data, free text and opaque copies.

Exclude these links and their counts from the explorer, diagnostics,
exports, events, traces and model inputs. Explain that public records and
local receipt evidence remain. A single-user node's receipt may suggest
authorship. P015 traces can last about eight days, the source index through
the epoch, and backups and snapshots according to their own policy.
Active-store cleanup makes no media sanitization claim.

### Assessment Exposure Profile

**Partial local continuation, 2026-10-24; separate from the existing M4
qualification.** The [P026 local checkpoint](026-resource-opinions-and-discussion-surfaces.md#local-pilot-evidence-checkpoint-2026-10-24)
records the bounded common-view implementation and its real local host/browser
acceptance. The runtime fixture preserves rumor-shaped credibility/rejection
fields on a generic open resource reference. It does not qualify a new standalone
rumor-overlay schema or the full Whisper curation and propagation workflow.
Rumor credibility/rejection judgments already use `resource-opinion.v1` with
rumor-specific fields. They therefore select the shared
[P026 exposure contract](026-resource-opinions-and-discussion-surfaces.md#6-assessment-exposure-and-sealed-rounds),
not a second Whisper voting or privacy engine. The existing rumor subject key and
`opinion/subject-kind = rumor` identify the binding; canonical kind/id validation
and the admitted rumor overlay must agree with the opinion body contract.

The local profile withholds other people's credibility ratings, rationales,
counts and popularity ordering at the host read boundary until the viewer's
accepted judgment, explicit skip or local encounter window. Curation UI, Agent,
search, notifications and SSE consume that viewer-bound projection; ordinary
rumor arrival and peer-assessment arrival are distinct events. An inbox may
count admissible rumors, but must not disguise hidden assessment activity as
new rumor activity. Raw public relay access remains outside this local guarantee.

Whisper's spread thresholds, anti-spam suppression, budgets and source-diversity
rules continue operating independently. Hiding ratings neither delays urgent
protection nor turns missing ratings into zero credibility. Protective notices
use admitted exception contracts, never a sender's self-assigned safety flag.
An optional sealed assessment round uses P026's signed barrier and outcomes;
it does not hold rumor transmission pending quorum or certify social independence.

### Operator-mediated rumor curation

A node that subscribes to public whispers (Agora) or accepts private
whispers (direct node-to-node) accumulates received rumors in Memarium
as part of the normal ingest path. Memarium is append-only from the
envelope's perspective — a received whisper envelope is never
retroactively mutated or deleted — but the node's local curation state
for that envelope **is** a mutable projection, stored as separate
Memarium facts keyed by the received record's id.

The node surfaces accumulated rumors to the operator through a local
inbox-style view (e.g. "you have 5 new whispers"). For each rumor the
operator can apply one of the curation verdicts:

The inbox/notification distinction is shared with Proposal 057
(`057-user-and-operator-notifications.md`): whispers create local attention
items, while the inbox is only a projection over those items.

- **credibility rating** on a 1..5 scale,
- **mark as spam**,
- **mark as policy-violating** (e.g. abusive, illegal, off-topic for
  this node's federation posture).

Each verdict is expressed as a `resource-opinion.v1` (proposal 026)
whose envelope `record/about` references the rumor's `record/id` —
the same identity under which the whisper is addressable in Agora
and in Memarium. This keeps rumor curation inside the same opinion
mechanism that the substrate already uses for resources, proposals,
and identities; no separate "rumor review" schema is introduced.

This curation target is the rumor record, not a person or other resource
mentioned in the rumor. Country-scoped resource namespaces and compact
related-resource references follow [P026 §1.1–1.2](026-resource-opinions-and-discussion-surfaces.md#11-country-scoped-identifier-namespaces);
they do not change the rumor's epistemic class or disclosure policy.

The concrete mapping (per `rumor-opinion.overlay.v1` defined in
proposal 026 §2.4) is:

- **credibility rating** → `opinion/subject-kind: "rumor"` plus
  `rumor/credibility` integer in `1..5`. The core `opinion/rating`
  field is left unused for rumor curation; credibility is a
  kind-specific dimension orthogonal to the substrate-wide rating
  scale.
- **mark as spam** → `opinion/subject-kind: "rumor"` plus
  `rumor/rejection-reason: "spam"`.
- **mark as policy-violating** → `opinion/subject-kind: "rumor"`
  plus `rumor/rejection-reason: "policy-violation"` (or one of the
  more specific enum values `abusive`, `off-topic`, `duplicate`,
  `fabricated` when the operator chooses a narrower reason).

A single curation opinion MAY combine a credibility score and a
rejection reason, and MAY additionally carry `opinion/text` when the
operator wants to justify the verdict.

Default propagation effect of a verdict, applied by the node's own
outbound policy (not by the protocol):

- **rated**: does not alter propagation; rating is a first-class
  opinion that other nodes may or may not consume through the Agora
  opinion topic for that record,
- **spam**: the envelope is retained locally for audit but is **not**
  rebroadcast, not forwarded via holder-assisted redistribution
  (§Holder-assisted redistribution), and is excluded from threshold
  counting on this node,
- **policy-violating**: same outbound suppression as spam, and
  additionally the node's curation opinion is published so that
  peers relying on this node's judgement can discount the rumor.

The curation opinion itself is an ordinary Agora record and follows
the disclosure and signing rules of proposal 026; it does **not**
inherit the original whisper's `disclosure/scope`. An operator
reviewing a `private-correlation` whisper can still publish a public
"this is spam" opinion about its record id without leaking the
whisper body, because the opinion targets the id, not the content.

No protocol-level deletion of the original whisper is required.
Suppression is a local propagation decision; the verifiable envelope
and its curation verdicts coexist in Memarium as separate facts on
the same timeline.

### Rumors in a Future Resource Perspectives Client {#resource-perspectives-client}

Future design profile, 2026-11-04; the client contract belongs to
[P026](026-resource-opinions-and-discussion-surfaces.md#resource-perspectives-client).
Whisper contributes accessible accounts and their curation, replies and corrections
to a resource-centred view. This can support rumor's social function as distributed,
revisable memory without turning rumor aggregation into a verdict about a person.
P013-AE-003 is deferred and does not block the current alpha or web-retention slice.

[P026's civic-memory example and timeline requirements](026-resource-opinions-and-discussion-surfaces.md#resource-perspectives-client)
connect this memory to accountability across changes of office or institution.
Rumors and opinions retain their distinct status alongside responses, corrections
and repair; Whisper supplies records to that shared projection, not a separate
chronology or an automatic verdict about whom to trust.

Reuse public gossip's envelope `record/about` and `gossip/see-also`, resource
opinions targeting the rumor and existing Agora reply/revision paths. Preserve
the distinction between a rumor about an action in a role, an opinion about that
rumor's credibility, and an opinion about the underlying resource. None transfers
automatically into a judgment of the person, another role, reputation or sanctions.
Related-resource links alone imply neither accusation nor corroboration.

This public-gossip binding does not extend the closed `whisper-signal.v2` body
or generalize the planned `signal/related-to` contract. Access to a protected
signal authorizes neither a public resource association nor disclosure of its
existence through an index, count or link. Reuse existing disclosure/publication
gates and viewer-bound exposure; private correlations require their own admitted
read scope, with no public fallback. Urgent protection retains its existing path.

Keep conflicting accounts, responses, corrections, temporal context and available
origin/lineage visible within that scope; unknown provenance stays unknown.
Threshold satisfaction, a signature or many copies do not establish truth or
independent corroboration. The client reports bounded coverage, not a complete
network consensus. P013-AE-003 qualifies this binding with offline admitted-record
fixtures covering a contested action, a reply/correction, reprints, an unavailable
reference and withheld/protected material. Assert no person-level verdict,
implicit publication or private-reference leak; the joint client UI evidence
belongs to P026-013, avoiding a second renderer or acceptance harness.

## M4 Acceptance Scenario

Agora M4 uses Story-005 as the first full public/federated Whisper smoke:

```text
node A user -> sanitized public/federated whisper signal -> node C Agora relay
node B user -> similar sanitized public/federated whisper signal -> node C Agora relay
node C relay -> replay-fed Whisper projection -> threshold -> association-room proposal
```

The smoke proves only the disclosure-safe public/federated path. A
`private-correlation` whisper submitted to the public relay path must be rejected
or held out of Agora, because private whispers belong to direct exchange, INAC, or
another bounded private transport path, with local Memarium custody. Matrix may be
used later as an optional private transport adapter, but Matrix rooms are not part
of the Whisper or INAC domain model. The threshold result may create an
`association-room-proposal`, but it must not enroll humans automatically.
It also must not be treated as `public-gossip.v1`; it is only a coordination
record until a separate publication decision exists. Public gossip can still be
published independently on the public weak-signal path; the proposal lifecycle is
not a mandatory prerequisite.

## Confidential reporting and public authorship {#protected-reporting}

Under [P112 N15](112-nymosium.md#alpha-gate), a person can seek help
and report abuse confidentially without an identity document, phone,
sponsor or Nymosium certificate. The protected intake owner provides an
independent route when the report concerns the operator. Keep the report
outside Whisper publication, source counting and the attribution deposit.
Where retaliation is a risk, require anonymity even on replies and retries.
[S010](../60-solutions/010-anon/010-anon.md#privacy-integration-tracker)
must refuse unsafe transmission. Keep local help available.

The reporter may separately authorize a named steward to publish a
specific redacted text to a specified audience as the steward's own
public signal. Recheck that consent just before publication. Reuse
Whisper's consent check, the steward's `accountable-nym` and the P015
source rules. Omit case references and identifying details. Neither the
report nor a relay of it supplies independent corroboration. A factual
dispute or a complaint by the subject alone cannot justify identifying the
reporter. Route attempts to expose the reporter for independent review.

| ID | Task | Status | Dependencies | Acceptance |
|---|---|---|---|---|
| P013-REPORT-001 | Keep protected intake separate from publication | todo | P112 N15 intake contract, S010-002-REPORT, P015 | Withhold consent or change the text or audience. Observe no public signal, trace or source. With fresh consent, publish as the steward and replay through two relays. Count at most one source and expose no link to the report. |

## Transport Boundary with Outbound Privacy Capabilities

`Whisper` should not own onion routing or relay topology.

Instead, a `whisper-signal` may carry routing intent such as:

- anonymity requested,
- anonymity required,
- maximum hop count,
- acceptable relay classes.

Node then resolves that intent through some outbound privacy capability if
available. `Orbiplex Anon` is one possible provider of that capability, but
Whisper should not need to know that module by name.

The v1 behavior should support at least:

- `soft-fail`: anonymous routing preferred, but non-anonymous transport may still be
  used if policy allows,
- `hard-fail`: anonymous routing required, and the rumor must not be sent if the
  requested posture cannot be satisfied.

This keeps protocol meaning separate from transport realization.

The planned integration point is AD transport selection, not a Whisper-owned
sender. [S010 Anon](../60-solutions/010-anon/010-anon.md#ad-privacy-integration-planned-direction)
owns the implementation guidance and `S010-001`–`S010-003` tracker for privacy
requirements, metadata limits, route refusal and acceptance. Existing AD/INAC
Whisper delivery does not prove anonymous delivery. Required anonymity must
remain a pre-send gate across retries and fallback, including when the requested
provider is unavailable.

For accountable issuance, the [DOK-03 candidate](../60-solutions/010-anon/whisper-accountable-routes.md#purposes)
requires protection for redemption, reply and renewal even if the
rumor allows weaker transport. Readers use the common cohort view.
Missing status cannot trigger a request for one matter.
Review the first intermediary's timing inference against public
certificates and posts even for one renewal. Fetch public route
evidence with status on the same schedule for all cohort readers.
Explain both timing inference and the visibility of the reading node
to both public intermediaries before enrollment. DOK-03 requires
two independent public paths on every round. In WR08 test what
selective delay can reveal. Use a single path as a control and
review both operators' views with P112. Include the reader's
access provider in that comparison and the enrollment notice.
Even with independent operators it can observe and interrupt
both connections on the same local link.

Acute personal emergencies detected through local Sensorium should still prefer a
local help-mode or emergency-assistance path. Whisper is for correlation-worthy
distributed patterns, not as the default first response to a likely cardiac arrest
or comparable collapse.

Advisory companion: Proposal 077 (Swarm Broadcast Assistance) defines the
assistance path that Whisper deliberately is not — a scoped, user-initiated
broadcast for help — and, together with
`doc/project/20-memos/whisper-corpus-composition.md`, how a Whisper-born
association room may later hire collective expertise.

## Candidate Artifacts

The likely first contract family is:

1. `whisper-signal.v1`
2. `whisper-trace.v1`
3. `whisper-interest.v1`
4. `whisper-threshold-reached.v1`
5. `association-room-proposal.v1`

`whisper-signal.v1` is a **content-body schema** for the Agora record
envelope (proposal 035) and for the same envelope used in direct
node-to-node exchange (see "Distribution and Local Storage"). The
content body carries whisper-level semantics only:

- `signal/polarity` (`problem` | `idea`),
- `epistemic/class`, `signal/text`, `topic/class`, `context/facets`,
- optional `signal/similarity-key` for deterministic threshold smoke and explicit
  policy-defined matching,
- `confidence`, `disclosure/scope`, `signal/grade`, source attribution,
- routing intent (`routing/profile`, `routing/failure-mode`,
  `forwarding/max-hops`, ...).

Identity and authorization that the pre-reconciliation sketch carried
inside the content body move to the enclosing envelope:

- `rumor/nym` → envelope `author/participant-id` as
  `nym:did:key:...`,
- attached `nym-certificate` → envelope `author/nym-proof` carrying
  inline-first certificate material, with optional refs for longer lineage,
  audit, or reputation history,
- nym signature over the body → envelope `signature` over the full
  canonical envelope bytes (Ed25519 by the nym key).

This keeps `whisper-signal.v1` a small portable shape independent of
whether the whisper travels on Agora or directly between nodes, and
prevents the signing domain from being split across two artifacts.

`whisper-trace.v1` uses the same envelope split. The content body carries the
trace kind, author-asserted occurrence time, artifact descriptor, disclosure
mode, consent reference when inline bytes are present, optional causal/evidence
refs, and routing posture. Envelope identity, signature, publication time, and
topic routing remain outside the body. Public/federated traces use
`record/kind = "whisper-trace"`, `content/schema = "whisper-trace.v1"`, and the
conventional topic prefix
`ai.orbiplex.whisper-traces/<trace-kind>`; private/direct traces use Artifact
Delivery and INAC rather than a public Agora topic. The separate record kind is
intentional: Agora projections can exclude trace statements from social-signal
similarity and threshold processing without inspecting the content body.

`whisper-interest.v1` should not mirror that pattern. It remains a node-scoped
local-interest declaration:

- counted and evaluated per participating node,
- carrying `interested/node-id` rather than a participant or nym author,
- and suitable for threshold coordination without turning local readiness into a
  pseudonymous transport-facing identity.

Later additions may include:

- `whisper-topic-interest.v1`
- `whisper-holder-availability.v1`
- `whisper-disclosure-request.v1`
- `whisper-disclosure-decision.v1`
- `whisper-forward.v1`

At least one of those early contracts should also preserve whether the signal was
directly user-authored, operator-observed, or prepared by a local helper such as
`Monus`, so that downstream policy can distinguish user-authored rumors from
monitor-derived ones. If Sensorium materially informed the draft through `Monus`,
that should remain visible as well.

## Trade-offs

1. Whisper vs generic messaging:
   - Benefit: cleaner semantics and safer handling of rumors.
   - Cost: one more protocol family and lifecycle to maintain.
2. Local redaction and approval vs direct publication:
   - Benefit: stronger privacy and less idiolect leakage.
   - Cost: more friction before publication.
3. Budget-based anti-Sybil controls vs semantic dedup:
   - Benefit: implementable now, easier to reason about.
   - Cost: allows some near-duplicate rumors through.
4. Separate `Anon` module vs embedded onion routing:
   - Benefit: cleaner layering and broader reuse.
   - Cost: routing policy becomes a cross-module contract.
5. Deterministic bootstrap vs central coordinator:
   - Benefit: more federated and less monopolistic.
   - Cost: more care needed in threshold and quorum design.
6. Trace statements vs receipts:
   - Benefit: nodes can cheaply disclose content-addressed provenance without
     exposing content or requiring a full workflow receipt.
   - Cost: consumers must preserve the distinction between a signed assertion
     and independently verified evidence.

## Resolved Questions

1. `idea` signals use the same threshold function as `problem` signals in v1.
   This keeps the threshold contract deterministic and avoids a second policy
   surface before production evidence shows a need for divergence.
2. The M4 threshold rule remains the production baseline for v1: two distinct
   eligible nodes with the same `topic/class` and `signal/similarity-key` inside
   a bounded time window. Trust-tier weighting and source-diversity constraints
   are later overlays, not v1 requirements.
3. Rumor nyms and derived forwarding nyms are deterministic per rumor context.
   This gives stable correlation inside one rumor context without introducing
   global cross-context linkage.
4. `whisper-threshold-reached` includes aggregate statistics only. Bounded
   witness references are omitted from the public threshold artifact to minimize
   correlation and disclosure risk.
5. Sensitive rumor classes fail closed for rebroadcast unless a suitable
   outbound privacy capability is present. Classification and redaction are not
   enough by themselves for those classes.
6. Whisper emits threshold and association proposal artifacts. Association-room
   lifecycle, enrollment, moderation, transcript/case management, and later
   room runtime belong to a specialized association/room layer.
7. Curation verdicts are expressed as `resource-opinion.v1` with
   `opinion/subject-kind: "rumor"` plus the `rumor-opinion.overlay.v1`
   fields (`rumor/credibility` in `1..5`; `rumor/rejection-reason`
   as a closed enum). No new opinion subtype is introduced. The default v1
   propagation policy suppresses after K independent trusted-peer spam verdicts,
   where K and trusted-peer scope are local policy parameters.
8. Artifact traces use a separate `whisper-trace.v1` content contract rather
   than a third `signal/polarity`. They are excluded from threshold and
   association projections. Digest-only is the default; inline content requires
   sender-host validation of `consent/ref`, a hard byte cap, and digest/size
   verification.

## Open Questions

None for the v1/M4 hard-MVP slice. Future production deployments may reopen
threshold weighting, source diversity, witness-reference disclosure, and richer
association-room lifecycle policy as post-MVP questions.

## Assessment Exposure Tracker

| ID | Task | Status | Dependencies | Completion gate |
|---|---|---|---|---|
| P013-AE-001 | Bind rumor curation to the common local gate | partial | P026-005/006/007; P057-014 | Reuse the opinion subject key, overlay validation and host projection for curation, Agent, search and attention paths. Retain fixtures proving peer scores/counts/order cannot leak while ordinary rumor delivery, propagation suppression and urgent protection still work. No new rumor-review store or client-only hiding; feed joint evidence into P026-008. The 2026-10-24 P026 local checkpoint proves withholding and later rendering of rumor extension fields through the shared view. Standalone overlay admission and the complete real Whisper curation/Agent/attention/propagation matrix remain outside that qualification; existing M4 evidence is unchanged. Review run 01 requalifies bounded rumor fields through the common view; complete Whisper workflow scope remains unchanged. |
| P013-AE-002 | Optional sealed rumor-assessment profile | todo | P026-010/011 | Select an admitted round/opener policy and reuse the four Agora kinds; test missing reveal, duplicates, partial history and independent propagation. This is separate from local-gate completion and not an alpha dependency. |
| P013-AE-003 | Bind rumors to the future resource perspectives client | deferred | Existing public-gossip/reference and curation contracts; P013-AE-001 for the selected viewer surface | Implement the [rumor binding](#resource-perspectives-client) against P026's client contract; preserve rumor/curation/resource and person/role/action distinctions, replies, revisions, origin and uncertainty. Reuse admission/exposure and existing read APIs; offline fixtures prove no protected-reference leakage, implicit disclosure, duplicate corroboration or person-level verdict. Supplies P026-013 without depending on its UI completion; no new alpha dependency. |

### Shared material-origin law (2026-11-05)

`whisper-origin.v1` is the closed, minimized summary carried by the new reviewed
publication profile. It contains `origin/source-kinds` (web, personal-report,
document, mail, sensorium, unknown), `origin/collection-method` (manual-selection,
configured-monitoring, media-monitoring, mixed, unknown), `origin/processing`
(extracted, summarized, grouped, model-assisted, redacted), and `origin/coverage`
(complete or partial). Coverage describes the reviewed material inventory, not
external truth, corroboration, or completeness of the world. Exact private basis
references stay in the review; the public summary contains no URL, raw digest,
private claim identifier or custody deadline.

Every finding source class has an explicit mapping: document/note/filesystem-text/
markdown to document; mail/mbox/maildir to mail; sensorium to sensorium; manual to
unknown. A verified P084 snapshot overrides its technical carrier with web.
Unknown new classes refuse until mapped. Explicit selection, admitted monitoring
runs and purpose facts ground collection method; receipts of actual material
steps ground processing. Missing grounds remain unknown/empty. A URL alone does
not establish monitoring and a declared author class does not establish origin.

All six current author classes accept all six source kinds at receivers. Author
class describes authorship/preparation posture; producer restrictions remain a
separate admission rule. Summary projection preserves the entire declared value:
it neither drops provenance nor replaces uncertainty. Historical v2 absence stays
distinct from explicit v3 unknown. Source counting still uses distinct source/ref,
never this label. These pure laws and parity checks are implemented; reviewed v3
publication and composed runtime qualification remain in progress.

## Web Origin Publication Tracker

P084 owns original custody and its offline gate; P078 owns review/draft handoff;
P013 owns the public origin contract and publication preservation. Existing
completed baselines remain scoped to their historical evidence.

| ID | Task | Status | Dependencies | Acceptance gate |
|---|---|---|---|---|
| P013-WEB-001 | Freeze shared origin summary and publication/custody boundary | in-progress | Existing P013 publication, P078 finding/review and P084 snapshot contracts | Freeze bounded shared vocabularies, versioning/migration for closed schemas, unchanged P015 source identity, local/private versus publishable fields and exact signature/review bindings. Cover unknown, mixed and media-monitoring cases; no automatic credibility weight, public raw digest or claim that a signature proves origin. Canonical schemas, Node mirrors and consumers change only in implementation. |
| P013-WEB-002 | Preserve reviewed origin through signed publication and reader views | in-progress | P013-WEB-001; P078-015/016; P084-015 | Reuse prepared publication, Schema Gate, signer, existing Agora/INAC carriers and UI projections. Offline owner-path acceptance proves draft-to-signal-to-public-gossip preservation, refusal on origin mutation or expired/missing custody before admission, unknown legacy rendering, committed replay after expiry without rewrite, no raw/URL/digest leaks and no implicit fetch. Copy/summary cases gain no independent-corroboration assertion; urgent protection remains operational. Update owning solutions, Node ledger and retained acceptance scope at closeout. |
| P013-WEB-003 | Migrate remaining Whisper producers to explicit origin v3 | todo | Owner: Whisper producer maintainers; follow-up “Migracja pozostałych producentów Whisper do jawnego origin v3” | Cover each remaining producer, operator UI and qualification. Revisit before production adoption: migration must fit one aligned window or the owner must accept publication downtime; record confirmed recipient support and accepted cutoff of all remaining nodes, including their new v2 traffic. A further profile/window requires a separate continuity decision. This task does not narrow complete v3 receiver support. |

## Next Actions

1. Keep v1 schemas for `whisper-signal`, `whisper-interest`,
   `whisper-threshold-reached`, and `association-room-proposal` synchronized with
   the implementation schema gate.
2. Add one implementation-facing solution component for `Whisper`.
3. Add one implementation-facing solution component for an outbound privacy
   provider such as `Anon`.
4. Define the local Node service contract for Inquirium/model-assisted redaction
   and user approval workflows.
5. Revisit production threshold policy and derived-nym rules after M4 proves the
   deterministic two-node smoke rule.
6. Decide whether a future local module such as `Orbiplex Monus` should be allowed
   to prepare semi-automatic or automatic Whisper drafts from wellbeing-weighted
   local signals.
7. Keep `whisper-signal.v1.schema.json` as a content-body-only schema
   (with `signal/id`, `created-at`, `rumor/nym`, `auth/nym-signature`,
   and `author/nym-proof` living in the enclosing `agora-record.v1`
   envelope per the Distribution section), mirroring the content-body-only shape
   already applied to `resource-opinion.v1.schema.json` for proposal 026.
8. Register `whisper` as a recognized `record/kind` and
   `whisper-signal.v1` as a recognized `content/schema` in the Agora
   relay reference implementation; register
   `ai.orbiplex.whispers/<topic-class>` as the conventional
   public/federated topic-key prefix, and reserve `private/<name>`
   for direct-only INAC artefacts outside Agora.
9. Under [P013-PEX-001](#private-exchange-tracker), use existing AD/INAC
   with declared outbound privacy and recipient/role admission. Memarium is the
   sole persistent store for protected Whisper records on both ends. Typed case
   exchanges persist in their domain owners (LLR-008 authority and S026 workflow),
   retaining exact prepared bytes with the decision. PEX owns no durable store;
   AD owns transport custody and retry. See the
   [ordered case contract](013-whisper-social-signal-exchange/case-authority.md).
10. Wire operator-mediated rumor curation
    (§Operator-mediated rumor curation) into the Node UI whisper
    inbox: per-rumor actions for `rumor/credibility` (1..5),
    `rumor/rejection-reason: spam`, and
    `rumor/rejection-reason: policy-violation`; each action emits a
    `resource-opinion.v1` with `opinion/subject-kind: "rumor"`
    targeting the rumor's `record/id`, persisted as a Memarium fact
    and routed through the node's normal opinion publication path.
    Outbound propagation policy consumes the local verdicts as
    suppression inputs (any `rumor/rejection-reason` present → no
    rebroadcast, no holder-assisted redistribution, excluded from
    threshold counting).
11. Publish `rumor-opinion.overlay.v1.schema.json` as a standalone
    overlay artifact validating the `rumor/*` namespace
    (`rumor/credibility`, `rumor/rejection-reason`), and add a
    worked example pair under
    `doc/schemas/examples/`: one pure-credibility verdict (no
    text, `rumor/credibility: 2`) and one spam verdict
    (`rumor/rejection-reason: "spam"` plus short justification in
    `opinion/text`).
12. Add a bounded `whisper-trace.v1` authoring path that validates consent before
    `digest-and-content`, verifies the exact inline bytes against digest and
    size, signs the ordinary envelope, and routes through Agora or AD/INAC by
    disclosure posture. Keep trace records out of social-signal thresholding.
    Implement in this order: pure decode/digest/size validation; sender-host
    consent resolution; Agora kind/schema and disclosure admission; AD/INAC
    private acceptance; operator/user authoring and inspection; carrier smoke
    tests. No phase introduces a trace-specific transport.

    **Completed on 2026-07-13.** The reference runtime now implements the pure
    integrity/privacy rules, exact sender-host consent binding for inline
    disclosure, strict Agora ingress and a metadata-only projection, private
    AD/INAC acceptance, bounded authoring/inspection UI, and a Story-005 carrier
    smoke covering public plus private traces. The runtime stores no inline trace
    content in either Whisper or Agora trace read models. It also atomically
    reserves idempotency keys, rejects concurrent duplicate side effects,
    bounds full trace JSON and extensions independently of the 32 KiB inline
    artifact cap, prunes the local metadata read model after 30 days by default,
    and verifies in smoke that public and private traces use their declared
    Agora and INAC carriers without private projection leakage.

## Implementation Recommendations: Shared Mechanisms {#implementation-reuse}

Design refinement, 2026-10-28. The reusable-data-abstraction and retrospective
convergence rules in `node:DEV-GUIDELINES.md` apply to the contextual, DFR, ADC,
CIM and LLR continuations together. The decisions below reuse inspected Node
primitives or consolidate two named consumers in the proposed design. They do
not claim that the continuations are implemented or reopen historical M4 evidence.

The objective is a small vocabulary with several operations over it. Keep pure
Whisper rules in `whisper-core`, nym verification in `nym-core`, and effects in
the existing hosted component/adapters. A common function or a small internal
module is preferable to a new crate or universal record hierarchy. Dependency
direction must remain valid; a pure owner must not import an issuer service,
database, transport or UI to obtain a helper.

### Reuse Dispositions

| Shared mechanism and evidence | Receiving abstraction and preserved boundary | Consumers and completion owner |
|---|---|---|
| `node:canonical-json/src/lib.rs`, `node:crypto/src/lib.rs` and the existing per-use signing functions in `node:nym-core/src/lib.rs` | Canonical bytes and strict signature verification, with a closed per-artifact preimage/signing-use wrapper. Preserve the exact domain, omitted signature fields, key role and byte bounds; cryptographic validity adds no authority. | P015-004/005 and ADC-001/004: reuse the primitives and one set of byte-law fixtures; keep purpose-specific admission. |
| `nym-core::PublicationTimeVerifier`, `PublicationAnchor` and `SignalBinding`; P035 pure admission evaluator | The time port remains a narrow record/author-byte/time binding. A verified full admission token projects to it; Matrix time evidence alone is `insufficient-claim` for LLR-002. P035 owns separate full and detached tokens, independent local trust and snapshot-relative history. | P035-019 and first LLR-002 consumer: read-only Agora inspection. ADC-004 and Memarium keep their own runtime gates. Never fabricate a full-signal binding from a public manifest. |
| P032's cross-artifact verification contract; existing inline-proof consumers and P076's qualified carrier as examples | Bounded exact evidence, independent local trust, separate historical/current results and zero-fetch acceptance. The shared operations are below family adapters; case authority and freshness remain Whisper-owned. | [The Whisper profile matrix](#portable-verification-profiles) applies across signal, embargo and case artifacts. LLR-009 composes P015-004, P035-019 and LLR-008; ADC-005 is the other proof-package consumer. No private-body disclosure or P076-038 scope expansion. |
| P015 contextual eligibility and the two P013 consumers of source counts | One bounded per-context/epoch contribution view, followed by separate coordination and disclosure decisions. Preserve source identity and evidence; reduce repeated copies to one eligible source. No truth claim, cross-epoch identity or consent follows from that reduction. | P015 Gate B and ADC-004: one contribution evaluator, separate emission latch and release-commit policy; [counting details](013-whisper-social-signal-exchange/author-disclosure-conditions.md#implementation-recommendations). In H, [P013-COORD-001](#private-coordination) and P013-ADC-012 share a private comparison with distinct questions and commit points. |
| Scope/revision/digest comparison inside `node:nym-core/src/status.rs` (`StatusCursor::advance`) and LLR's case-status high-water rule | A small pure authenticated-head comparison, reused by two domain cursors. Preserve scope, equality, rollback and equivocation laws; leave cumulative revocations, chain continuity, freshness and terminal effects with their owners. | LLR-008 extracts only that comparison when adding the second consumer, retaining P015 regression vectors; [case details](013-whisper-social-signal-exchange/long-lived-rumors.md#implementation-recommendations). |
| LLR case succession/control and ADC amendments, confirmations and release commits | One case request header, acceptance record, fold and transactional acceptance owner. Typed operation bodies keep distinct signers and preconditions. A common revision orders effects; it does not authorize them. | LLR-008 owns ordering and replay; ADC-005 contributes the release transition to that owner, not a second state store. |
| DFR need/decoy plans and CIM accepted cover requests | One local plan-entry abstraction and one executable bucket-job shape. Local causes inform planning but are discarded at the network boundary; only the coarse topic/window survives. | DFR-002 owns the executor; CIM-001/003 add inputs and scheduling through it; [plan details](013-whisper-social-signal-exchange/cooperative-interest-masking.md#implementation-recommendations). |
| `node:nym-issuer-service/src/prepared_exchange.rs` (`PreparedPhase`, `prepare`), plus AD's `InboundArtifactAcceptor` | Reuse AD's acceptor/runtime directly. Reuse the prepared-output law: exact input identity binds one retained byte sequence before hand-over. `PreparedPhase` itself is issuance-family-specific, not a generic Whisper carrier. | PEX-001 and ADC-005 reuse the law and recovery fixtures. Consider extracting only storage mechanics when both concrete adapters exist; no copy of the issuer's key-custody policy or second retry owner. |

PEX-001 also starts from `node:whisper-intake/src/lib.rs`'s
`artifact_delivery_envelope_for_private_record` and `admit_private_agora_record`,
and its existing host-mediated AD acceptor invocation. These are concrete seams
for the current private signal/trace families, not admission for v2 embargo,
case or cover payloads. Extend family-specific adapters and refusal fixtures
behind that boundary; preserve old-family behavior and do not route arbitrary
new messages through a permissive legacy signal parser.

The last row intentionally retains separate domain records. Its extraction
checkpoint is PEX-001/ADC-005 implementation: either share a transaction-borrowing
primitive with both adapters, or record the concrete contract/cost reason for
separation. The issuer's `RevisionStore` also couples its SQL journal to an
independent key-provider fence; it is a recovery precedent, not a ready-made
case database. A database revision, signed source-status revision and case
revision are different counters.

### Portable Verification Profiles {#portable-verification-profiles}

The owner of the general rule is
[P032's shared verification contract](032-key-delegation-passports.md#shared-verification-operations),
also referenced by S014 and `node:DEV-GUIDELINES.md`. Whisper applies it to each
signed family, not only to succession. Existing public keys, nym certificates,
delegation proofs and receipts remain the vocabulary. Prefer a family adapter
over a new wrapper for every artifact; reuse an enclosing admitted bundle when
it already carries the exact required evidence within the same audience.

| Family / completion owner | Minimum portable verification material | Claim that remains separate |
|---|---|---|
| Contextual signals and correlation notices (P015-001/005, P013-ADC-007) | Existing nym-authorship/certificate material with the permitted publication-use tuple; council verification material under local admission. Add the existing P035 admission proof when claiming historical validity. | A valid nym publication does not make its content true or count it as a current distinct source. A private signal cannot be attached to a public notice. |
| Embargo manifests and released records (P013-ADC-001/004/005, P035-019) | Nym-signed manifest and its certificate/use proof, signed admission binding, approved release payload, count attestation and accepted release commit; public signer/delegation evidence only as permitted by each artifact's profile. | The admitted counter attests hidden inputs; the receiver does not independently verify the private body. Historical commit validity is distinct from today's case status and AD delivery. |
| Case control requests and accepted events (P013-LLR-006/008) | The continuity public key with the verified original anchor binding; each request's own signed bytes. Accepted events additionally carry the authority's exact request-bound acceptance and its permitted public signer evidence. | A valid command signature is not ordered acceptance. The case owner still checks current state and operation-specific preconditions; portable proof never commits a transition. |
| Case succession (P013-LLR-007/009, P015-004) | The bounded [succession presentation](013-whisper-social-signal-exchange/long-lived-rumors.md#portable-case-succession-verification): anchor binding, both signatures, successor certificate/source evidence, exact acceptance and fresh case status. | Historical authorship, authentic succession and current case authority are independent results. No source-identity merge or reputation transfer follows. |
| Cooperative cover requests (P013-CIM-001) | Existing authenticated private exchange/session evidence; the request remains unsigned at the application/nym layer. | The general preference for portable signatures does not require adding a public signature or durable identity link to an intentionally session-authenticated request. |

Freeze each new family's byte/item/depth/work limits, supported evidence forms,
disclosure rule and typed missing/stale outcomes in its owning contract task.
Current M4 wire bytes and qualifications stay unchanged. The same pure operations
can serve several representations: exact local resolution, budget accounting,
canonical signature checks and verified binding comparison. Before duplicating
these operations in ADC and LLR, use the P032 convergence checkpoint and retain
shared law fixtures. Current authority, counting, freshness policy, retained
negative knowledge and permission to disclose remain domain decisions.

P081's `ScopedClaimSuiteVerifier` is appropriate when a caller actually asks for
its request/nonce-bound predicates. It is not a generic verifier of arbitrary
stored signatures; succession is not silently converted into a new scoped claim.
P076's tests provide one useful zero-fetch precedent, while Agora's inline nym
and delegation verifiers provide others. None requires a dependency on Messaging.

### Small Operations, Explicit Evidence

Suggested internal operations are `verify_publication_evidence`,
`evaluate_epoch_sources`, `evaluate_disclosure_condition`, `fold_case_event`
and `compile_pull_jobs`. These are design names, not claims about existing APIs.
Use ordinary functions over validated values/iterators; introduce a trait only
where actual representations need the same operations, as with publication-time
evidence. Give ids distinct types where confusing a case, condition, audience,
request or delivery would violate a contract. Do not model all artifacts as one
map with optional authority fields.

Schema Gate remains at wire/middleware boundaries. Pure operations receive
explicit evaluation time, admitted policy and verified evidence; they neither
fetch missing proof nor read the clock. Their outputs bind the evaluated inputs
and distinguish refusal, insufficient evidence and a satisfied predicate. A
satisfied predicate is not an authorized external effect. Owners recheck time
and relevant revisions at the effect's specified commit point.

Do not consolidate these apparent similarities:

- M4 `WhisperContributor.node_id` and contextual `source/ref`: distinct units
  of counting. Reuse collection operations, never substitute one identity for
  the other or reinterpret retained threshold ids.
- Full-private publication proof and detached-public receipt: the latter
  trusts an admitted authority for hidden content. It cannot claim independent
  verification of that content's signature.
- Certificate validity, counting epoch, retention, consent deadline and AD
  hand-over deadline: reuse time arithmetic, keep separate policy fields.
- Nym/source status, case status and AD delivery status: independent authority
  and recovery domains. A newer status or a delivery receipt is not consent.
- P015 sealed issuance and CIM cover requests: the former uses signed private
  exchanges, the latter deliberately avoids a transferable application signature.
  Reusing AD must not silently add one or broaden an issuance crypto domain.

### Milestone Convergence Gate

Before closing P015-004, DFR-000, ADC-000, CIM-000 or LLR-000, review the delivered
functions and data abstractions against this table and their existing counterparts.
Record consolidation, an intentional difference, or an owned deferred extraction
in that milestone's evidence. Run shared law fixtures for each participating
adapter, including wrong scope/purpose, changed bytes under one id, replay after
restart and missing evidence. Domain refusal fixtures remain mandatory. This is
an implementation-closeout check, not an additional runtime service or an alpha
dependency on the post-MVP continuations.

## Private Exchange Tracker

Proposed carrier integration; no new transport. This task makes Next Actions 9
executable. Application profiles own payload/custody/authority; reuse S023 AD,
S017 INAC, Schema Gate and P015 recipient-bound encrypted exchange. Transport
success never means case acceptance, source admission or consent to disclose.

For the next PEX offer apply the [DOK-02 candidate](015-nym-certificates-and-renewal-baseline/private-exchange-families.md#families).
Preserve one recipient, sender and exchange slot across revisions.
Select one format for new exchanges by cohort, purpose and round.
Keep an earlier selection only for authorized continuations.
The offer alone grants no AD handoff. Repeat joining and the four
disclosure cells at WB09 alongside ordinary issuance.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P013-PEX-001 | Recipient-bound private Whisper exchange | done | S023/S017 admission contracts; P015 private exchange binding | Two-node AD/INAC evidence for protected signals and bounded request/reply profiles, named recipient/role admission, replay, restart, lost reply and expiry. Reuse one carrier/acceptor path; encrypt before AD custody. Wrong recipient or scope refuses; logs, notifications, relay queries and fallback paths expose no protected text or author route. No public fallback, new listener or second retry owner. The carrier gate does not depend on ADC/LLR consumers. Use the existing Whisper Intake AD invocation seam with closed family adapters; preserve legacy private-signal/trace refusal tests and bind saved bytes to exact request identity before hand-over. |
| P013-PEX-002 | AD liveness under concurrent status observation | todo | P013-PEX-001 | Reproduce the preserved detached timeout with a 40 ms observer cadence and 15 ms active wait, beside the qualified 200 ms cadence. Instrument queue admission, each AD/INAC hop, custody/retry and domain reception using bounded phase/timing labels without principals or case ids. Separate CPU scheduling, owner-lock wait and SQLite/WAL hypotheses; report measured evidence rather than selecting a cause from timing alone. Declare a finite end-to-end liveness budget under concurrent reads, verify timeout/cancellation and retain refused runs. The closure review also reproduced a result deadline at 200 ms polling after a durable revision-3 closure: idle WSS reads retained the connection timeout and delayed outgoing work. The corrected worker read budget and focused regression do not alone establish the cause of the earlier 40 ms refusal or close this load gate. This follow-up does not silently widen the existing local transport qualification. |

The earlier retained single-relay/case-presentation qualification remains valid
within its recorded scope. The additional
[private-case execution profile](013-whisper-social-signal-exchange/private-case-continuity.md)
now has independently qualified actual two-endpoint direct/minimal-trace Gate A,
including Memarium protected-signal custody, pending/S020 request processing,
fault/refusal/restart and bounded privacy controls. Loose, extracted and fresh
both-store outcomes agree. Evidence:
`node:docs/evidence/private-case-continuity/2026-11-08-direct-gate-a/README.md`.
This closes PEX-001's complete bounded exchange gate; it does not replace
ordinary-v1 SQLite/Synapse continuity Gate B, S023-002 purge or PEX-002's load gate.
Historical credential/backend/privacy claims remain unchanged.

## Contextual participant-source authorship (2026-10-25)

The accepted [P015 contextual profile](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md)
introduces v2 signals and aggregate threshold/proposal artifacts. It counts
council-admitted participant sources within one rumor context and epoch, with
no fallback to a source node, author string or record/about. This is a new
qualification; historical node-counting M4 results remain unchanged. On
2026-11-04 the bounded phase-1 Gate A (certification) and Gate B (ordinary host
and UI authorship on SQLite/admitted Synapse) pass A30/30, B31/31 and six separate
C conformance obligations, with identical loose/extracted/fresh two-store reads.
The source-specific composition and operator-only custody are recorded in
`node:docs/evidence/matrix-opaque-envelope/2026-11-04-whisper-authorship/README.md`.
Optional stay-ready, LLR/ADC, Anon, full Whisper and release readiness are separate.

## Dormant-Fact Resonance (2026-10-27)

Status: proposed post-MVP feature; no runtime claim. This section owns the
feature and its grouping task `P013-DFR-000`. Mechanism tasks stay in the
documents that own each mechanism. The acceptance scenario is
[Story 014](../30-stories/story-014-dormant-contest-entry.md).

### Summary

People record ordinary facts without any social tension, such as "I sent my
poem to a contest". Such a fact is neither a rumor nor an opinion. It may gain
social significance later, when other people publish a rumor that the fact
corroborates. Dormant-fact resonance lets a node discover that connection
without publishing the fact or any query derived from its details:

1. the fact is kept as a neutral personal record in Memarium;
2. a local job generalizes it to terms of a closed decorrelation vocabulary;
3. once per epoch, the node pulls complete coarse topic buckets from rumor
   relays;
4. the node scores pulled rumors against the full private fact, locally;
5. the participant decides whether the rumor concerns the fact, and any
   disclosure uses the existing Whisper paths.

The guiding rule: bring shared questions to private memory rather than send
private memory out as questions.

### Context and Problem

- **Fact.** Memarium can hold such records today, but personal facts have no
  per-fact time horizon
  ([P036](036-memarium.md#fact-retention-horizons-and-personal-records-2026-10-27)),
  and nothing connects a later rumor to an earlier record.
- **Inference.** Publishing every fact as a rumor adds noise and discloses
  personal history. Push delivery requires the network to know who is
  interested. Queries built from free keywords of a rare fact are fingerprints,
  and digests of low-entropy fields such as institution and date can be
  reversed by dictionary, as S022 already notes for derived data.
- **Background, not verified in this repository.** The pattern resembles
  information escrow (Ayres and Unkovic, 2012) and Callisto-style matching,
  where a privately held report gains meaning when an independent report
  matches it. Exposure-notification key download and BIP157/158 client-side
  block filters illustrate that the safest query is a download of public data
  that is matched locally.

### Model

| Layer | Owner | Resolution | Content | Leaves the node |
|---|---|---|---|---|
| 0. Personal record | Memarium ([P036-007](036-memarium.md#fact-retention-horizons-and-personal-records-2026-10-27)) | full | kind, counterparty, times, title, attachments, retention horizon | never through this feature |
| 1. Interest profile | Harvester ([P078-011](078-weak-signal-harvester.md#memarium-dormant-fact-profile-2026-10-27)) | coarse | vocabulary term ids derived from current records | never |
| 2. Pull plan | Whisper (`P013-DFR-002`) | bucket | per-epoch real terms, decoys, windows, byte budget | term ids, window ids, cursors |
| 3. Local match | Harvester ([P078-012](078-weak-signal-harvester.md#memarium-dormant-fact-profile-2026-10-27)) | full | scores, explanations, link-candidate findings | never |
| 4. Decision | Memarium and notifications ([P036-008](036-memarium.md#fact-retention-horizons-and-personal-records-2026-10-27), [P057-015](057-user-and-operator-notifications.md#tracking)) | full | confirmed, rejected or deferred link | never |
| 5. Disclosure | Whisper with Story 005, P015 and P070 | chosen by the participant | related rumor, interest, room participation | only after an explicit act |

#### Decorrelation Vocabulary

Whisper owns the semantics of `topic/class`; the vocabulary makes a coarse,
shared subset of it explicit. `whisper-decorrelation-vocabulary.v1`
(`P013-DFR-001`) is a JSON document validated by JSON Schema, versioned, and
digested over its JCS form. JSON matches P091 configuration files, the schema
gate and the existing canonical digests. It is a node-scoped
[P091 setting](091-file-backed-configuration-and-explainable-composition.md#p013-decorrelation-vocabulary-consumer):

- **Factory source.** The Node distribution ships a versioned vocabulary as
  the factory source of the setting. An upgrade replaces that source, never
  local layers.
- **Local layers.** Operators and power users override it through ordinary
  P091 layers. The vocabulary is an identified collection keyed by term id with
  keyed composition. A layer may add terms; change labels, aliases or parents;
  and retire a term through an explicit `term/status` of `retired`, because
  `null` deletes nothing. A layer may also declare an empty base to build an
  entirely own vocabulary. Each layer names the factory version it was written
  against. After an upgrade, overrides of vanished terms produce a typed
  diagnostic rather than a silent drop.
- **Stable bindings.** A local layer cannot change the topic key of an
  existing term id; that is refused, and a new id must be used instead. Local
  term ids carry a local namespace prefix such as `local.`, so a later factory
  term cannot collide with them.
- **Application.** A changed resolution applies at the next epoch boundary,
  and the pull plan records the `resolution/id` it used. An unavailable
  resolution stops pull planning instead of falling back to a stale copy.

Each term has an id, labels, aliases, an optional parent, its Agora topic key
under the `ai.orbiplex.whispers/` prefix (P046) and its origin (`factory` or
`local`; a federation-provided layer may follow later). Factory terms also carry
a coarse population hint and a flag stating whether they meet the cardinality
floor for pull plans.

Customization has privacy consequences that the contract makes explicit:

- The resolved vocabulary, its version and its digest stay local. They never
  appear in pull requests or rumor records, because the digest of a customized
  vocabulary would be a fingerprint. Rumors carry only the term id in
  `topic/class`.
- Local terms have no trusted population hint, so they are unrated. Pull plans
  exclude unrated terms unless the operator admits them explicitly after a
  warning that such pulls may identify the node. In pull-all mode the
  restriction is moot.
- Decoys are drawn only from rated terms.
- Authoring with a local term warns that readers who use the factory
  vocabulary will not pull that bucket.

The same resolution serves both sides:

- Authors label a rumor's `topic/class` with one term and keep the specific
  details in `signal/text`, `context/facets` and `signal/similarity-key`. The
  burden of specificity sits with the rumor, not with its readers.
- Readers select term ids only. A local model may help choose ids but never
  emits free-text queries. A term below the floor is replaced by its parent.

#### Pull Plan and Buckets

The pull plan (`P013-DFR-002`) is recomputed at epoch boundaries, not when a
fact is written. It contains a bounded number of real terms and decoys sampled
from the population hints, so every plan has the same shape. The node pulls
complete `(term, window)` slices through an [Agora snapshot](035-agora-topic-addressed-record-relay.md#bounded-public-snapshots).
An oversized bucket is split by time window or by vocabulary child, never by a
private facet. When the whole Whisper prefix fits the budget, the node pulls
everything and expresses no interest at all (P035-017).

**Revision of 2026-12-26.** The first manual pull DFR-002a uses S011's
single executor and the pinned epoch resolution. Reserve request and response
cost before enumeration. The F1 threshold test admits an authenticated local
core. F2 requires a signed P035-016a manifest, independent reader trust and
P035-016b verification. Pull every page of the prefix only with complete
coverage and sufficient remaining budget, including equality. Empty requires
an authenticated zero. Excess cost ends the attempt without narrowing the
query. Release the collection locally after complete verification and a
fresh access check. Completion names only this snapshot. A later read of a
`may-grow` window can add records. At local selection, discard expired
observations before checking novelty and capacity, including those that
expired during download. An ID in overlapping verified cuts stays known
until the last applicable deadline. Replay never renews it.
Scheduling, decoys and masking remain
with DFR-002.

The [P035 local qualification](035-agora-topic-addressed-record-relay.md#local-qualification-2026-12-26) covers F1.
F2 passed a rehearsal with test credentials. DFR-002a remains open for
the production P104-013 signer and a new end-to-end campaign.

#### Conjunctions on the Wire

Story 014 asks whether terms may be combined with AND. The v1 default is a
union of single terms, with conjunctions applied locally after the pull:

- in a bucket pull, AND saves bandwidth only if the relay filters inside the
  buckets, and that requires sending the conjunction;
- a conjunction denotes a smaller population than each of its terms, and the
  same conjunction repeated across epochs eases intersection attacks;
- a pre-composed vocabulary term that denotes an intersection is an ordinary
  term with its own floor, so that option remains available.

`P013-DFR-005` measures OR-only against pre-composed conjunction terms on a
fixture corpus and records the decision here.

#### Decisions and Disclosure

A match is a hypothesis of relevance, recorded as a `weak-signal-finding.v1`
candidate. It is not evidence and never counts toward a threshold. The
participant confirms it, rejects it for this rumor or for the whole rumor
context, or defers it. Memarium records the decision once, and both the record
view and the rumor view project it. A confirmed link appears in a local "My
rumors" view (`P013-DFR-003`) beside the participant's own rumors.

For [one selected rumor](036-memarium.md#rumor-side-projection-through-the-supervised-viewer)
admit detail and link reads separately. For [both paged projections](036-memarium.md#personal-projections-over-an-ordinary-viewer-page)
the public viewer determines the page and cursor independently of Personal
links. Continue across empty intersections. Node `313531c9e` and
`86d868439` exercise those reads with two participants and a live
Agora service. The test supplies the finding and audience decisions.
Node `215db6996` also checks the separate visible-memory grant against the
same public page for two participants. A queued read after forgetting drops
the private match and preserves the public record. The test supplies the
audience and retention activation.
Production integration and the composed participant view remain open.

Every further step is an ordinary disclosure: a related rumor authored through
the Story 005 redaction flow under the P015 contextual profile
(`P013-DFR-004`), an interest registration, or joining an association room and
sharing material there (`P013-DFR-006`). A related rumor inherits `topic/class`
and `signal/similarity-key` from the visible signal or optional public notice.
Its relation binds that record/id and target kind, never a hidden signal behind
a notice. It joins the context and contributes at most one qualified source;
a relation itself adds no count.

### Invariants

1. During discovery, no fact text, fine facet, attachment, path or digest of
   fact fields leaves the node.
2. The interest expression is epoch-bound and independent of the time a fact
   is recorded.
3. Discovery fetches complete slices. It never requests individual records
   selected by a local match.
4. Dormant facts never derive Agora topic-interest records
   (see "Interest discovery and bounded private dissemination"); those records
   are public eligibility statements.
5. Matches are findings for review, never threshold input.
6. Derived artifacts (terms, plans, scores, link candidates) expire no later
   than their source record.
7. Each disclosure is a separate explicit act through an existing path with
   its own authorship, classification and consent controls.

### Trade-offs

- Coarse terms raise privacy and recall but cost bandwidth and local work;
  budgets and the pull-all threshold make that cost explicit.
- Epoch cadence delays discovery by hours or days. That suits weak signals;
  this is not an emergency path.
- The vocabulary becomes a coordination point. A poor vocabulary fragments
  correlation, local customization can split readers from authors, and
  mislabeled rumors land in buckets that readers may not pull.
- Relays still learn coarse interests and their timing; decoys spend bandwidth
  to blur them.
- Authoring a related rumor reveals the participant's membership in that rumor
  context to the contextual-authorship issuer, as already accepted by P015.

### Failure Modes and Mitigations

| Failure | Effect | Mitigation |
|---|---|---|
| A rare or local term identifies a participant | A relay links a node to a niche subject | Cardinality floor, parent fallback, unrated local terms excluded by default, pull-all mode |
| A stable term set across epochs | Intersection fingerprint | Bounded plan size, decoys, slow plan change |
| Distinguishable decoys | Real interests exposed | Decoys sampled from rated population hints with identical fetch behaviour |
| Vocabulary digest sent on the wire | Customized nodes become unique | Version and digest stay local; records carry term ids only |
| Alert fatigue | The participant ignores or disables the feature | Score threshold, batched notices, per-epoch cap, suppression after rejection |
| Spurious model-assisted link | False alarm | Findings are advisory, explanations are shown, confirmation is required |
| Crafted bait rumor | Elicits disclosures | Nothing is sent on a match; Story 005 redaction; relay and source labels shown |
| Expired record still matched | Retention violated | Derived artifacts expire with their source; the matcher reads only current records |
| The assistant records facts silently | Covert memory | Capture is an inert proposal executed by the host after acceptance (P066-DFR-003) |

### Open Questions

1. Population hints: how factory and later federation vocabularies estimate
   them without surveilling readers, and how often they are revised.
2. Cardinality floor values, the default epoch length and the pull-all
   threshold.
3. The conjunction rule, pending `P013-DFR-005`.
4. Whether sources joined through an explicit relation should weigh
   differently from independent discovery in production thresholds.

### Dormant-Fact Resonance Tracker

These are post-MVP tasks. Each row records its own status. Mechanism rows close on their own evidence in
their owning documents; the grouping row closes only on the composed Story 014
run.

| ID | Task | Status | Depends on | Completion gate |
|---|---|---|---|---|
| P013-DFR-000 | Story 014 grouped acceptance | todo | P013-DFR-001–006; [P036-004–008](036-memarium.md#fact-retention-horizons-and-personal-records-2026-10-27); [P078-010–013](078-weak-signal-harvester.md#implementation-tracker); [P035-016–017](035-agora-topic-addressed-record-relay.md#decorrelated-bucket-pull-2026-10-27); [P057-015–016](057-user-and-operator-notifications.md#tracking); [P066-DFR-001–004](066-inquirium-assistant-channel.md#dormant-fact-capture-and-rumor-suggestions-2026-10-27); [P015 Gates A and B](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#acceptance-contract) | One retained [Story 014](../30-stories/story-014-dormant-contest-entry.md) run on its fixture profile, over a SQLite relay and a mirror, proves S014-A1 to S014-A11. It includes canary scans of every egress surface and durable AD copy, and the not-related, expiry, below-floor, mislabeled, local-term and pull-all variants. |
| P013-DFR-001 | Freeze the decorrelation vocabulary | done | P091; P046 | `whisper-decorrelation-vocabulary.v1` JSON Schema and a factory JSON shipped with the Node distribution. A P091 descriptor provides keyed composition, explicit retirement, an empty-base replacement and immutable id-to-topic-key bindings; local ids are namespaced. Typed diagnostics follow factory upgrades, resolutions apply at epoch boundaries, and no vocabulary version or digest appears on the wire. Authoring and pulling validate against the same resolution; golden fixtures cover each rule. The 2026-11-29 Gate A verifies one durable resolution across restart and the epoch boundary. Scheduled pulling is DFR-002. `node:docs/evidence/whisper-contextual-grouping/2026-11-29-gate-a/README.md`. |
| P013-DFR-002a | Manual public prefix pull | todo | P013-DFR-001, P035-016b, P035-017 | C/E/F1/F2/G. Signed directory, full receipt and disconnected replay, bounded cost across restart and a later read of a may-grow window. Recheck access after durable consumption even when the reader declines the pages. The composite rehearsal covers this refusal. Formal qualification requires P104-013. Isolate each owner, exact topic window, route, policy and admission epoch, including independent lineages for the same node. Require current local status in federation context and preserve withdrawals across restart. Direct admission cannot satisfy an official service request. No discovery, token forwarding or automatic route substitution. |
| P013-DFR-002 | Epoch pull plan and scheduled bucket pull | todo | P013-DFR-001; P078-011; P035-016–017; S020 | `whisper-pull-plan.local.v1` per epoch, one entry abstraction whose local `origin` is `need`, `decoy` or `cover` ([P013-CIM-001](013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking)): a bounded real-term count, decoys from rated terms, a byte budget and pull-all when eligible volume fits. An S020 job pulls complete slices from configured relays and mirrors into the local rumor store. Tests prove independence from fact-write timing and indistinguishable decoy fetches. Compile coalesced jobs once per epoch; keep local causes outside the executor, persist sampled offsets and cover mixed-origin/restart/incomplete-slice fixtures from the shared implementation recommendations. |
| P013-DFR-003 | "My rumors" view and rumor-side link projection | partial | P036-008; P013-PA-003; P095-012 | A local view lists authored rumors and rumors confirmed as concerning the participant's records, with threshold, proposal, room and curation state. The received-rumor curation view shows link decisions keyed by `record/id`. Link data never enters outbound propagation. Bind list/detail/link decisions to the verified participant; no inferred authorship, cross-nym reverse index or cross-participant references. Reuse P095 guarded-view contracts. Supplies P098-006; that consumer is not a prerequisite. Project optional room/ADC/LLR states only from their owners; distinguish not-applicable, not-yet-available and unknown. This view does not create those workflows or qualify their operational controls; selected profiles requiring them retain their separate prerequisites. [Removable reference](#private-authorship-memory). Node `f0d69fc08` checks the same P026 page and P036 decisions before and after rendering the confirmed list. With a supervised service and a synthetic finding, the empty page kept its cursor. Replacing the decision or either grant withheld the result. This checks the owner boundary only. Node `d6594fcd4` adds a supervised Chromium check with a retained v2 statement and a synthetic finding. P saw the confirmed link before and after restart. Q saw the statement only in Browse. Finding production, browser decisions and deployment policy remain open. Node `75acc605b` withholds the rendered selection if P forgets during rendering. In the separate Chromium check `d26285b5c`, P opened the remembered v2 statement and Q saw an empty private list. After a separate removal P saw an empty list, Q could still read the statement in Browse and the public receipt and membership were unchanged. This covers the supervised local selection only. Node `8631746d7` checks the same private extension terms before and after rendering. Chromium at `93915de53` verifies review without a write, separate confirmation under a short ceiling, isolated return after restart and unchanged public receipt and membership. At Node `cb717c986` the supervised browser test starts after expiry of the P015 journal. S020 keeps the private link at the previous deadline and removes it at the extended deadline without changing the relay receipt or shared membership. The owner test also checks earlier and simultaneous private expiry. Node `b06767514` checks return to the same statement after the P015 buffer expires. Only timely private settlement lets P reopen the statement in My visible statements. Late archiving and explicit forgetting both leave that list empty. Q can still read the statement through ordinary P026 Browse. These are local supervised checks. At Node `5c9b5e4b0` Chromium cleared an open extension review and authored list at the private deadline without a request. The owner refused the expired approval and both fresh lists were empty. At Node `acf2d1c69` the supervised related list and both saved decision views use the earliest finite deadline of the selected [P036 sources](036-memarium.md#link-decision-owner-for-p036-008). At Node `d46a12479` the first review also expires with its selected Personal record, even if a different record in the batch expires earlier. At Node `345fbc86b` the Vault lease also limits populated private panels. In Chromium a simulated return at expiry cleared the panel without a request or a saved choice. |
| P013-DFR-004 | Related-rumor authoring | done | P015 Gate B; Story 005 | Signed signal v4 relations to locally admitted public signals in the same profile and context. See the [joining contract](013-whisper-social-signal-exchange/contextual-grouping-and-joining.md#b-public-relation-and-private-proposal) for evidence-change retry and epoch boundaries. Gate B qualified SQLite and one stock Synapse homeserver within one publication window. `node:docs/evidence/whisper-contextual-grouping/2026-11-30-gate-b/README.md`. |
| P013-DFR-004-RELAY | Author readback per publication destination | done | P013-DFR-004 | The 2026-12-02 A1a campaign passed 17 SQLite scenarios with exact offline replay and 51 component tests. It covered a missing relation target after preflight, bounded exact AD retry before D, signed absence on a closed revision, lost replies and independent destination admission during outage. The topology used two relay owners on one host. Durable deferred intake is tracked in P035-019-DEFER. `node:docs/evidence/agora-publication-delivery/2026-12-02-named-sqlite/README.md`. |
| P013-DFR-004-REVISE | Correct and retract contextual public signals | done | P013-DFR-004-RELAY; P035-019-DEFER; P015 source profile v6; P013-ADC-005-V6 | Qualify ordinary v5 signal authoring under profile v6 on SQLite and Synapse. Cover private-reset reference refusal, route continuity, deferred correction, immutable historical latch, changed ADC evidence at the same N, retraction before or after its target, both orders relative to ADC commit and local reader histories. Qualified on 2026-12-10 in eight ordinary runtime cases on two SQLite relay authorities and two Matrix relay authorities sharing one stock Synapse homeserver. Route rules and retention have named component witnesses. Cross-homeserver federation and the independent operator exercise have separate scope. Evidence: `node:docs/evidence/whisper-publication-revisions/2026-12-10-contextual-revision/README.md`. The 2026-12-11 repeat qualified the same eight cases after review. `node:docs/evidence/whisper-publication-revisions/2026-12-11-contextual-revision/README.md`. |
| P013-DFR-004-OPERATOR | Two-node operator workflow and independent usability | partial | P013-DFR-004-RELAY; P013-DFR-004-REVISE; P026-003-REVISE | The pinned SQLite regression passed in two isolated browser sessions on 2026-12-11. It covers both relay outcomes, local history and retraction, related reply and withdrawal before a pending retry. Earlier operator observations remain partial. Resume the independent usability exercise when the interface clearly leads to the correct review, explains required values and lets an operator find a saved operation after a session reset. `node:docs/audits/WHISPER-OPERATOR-EXERCISE-2026-12-10.md`. The revised driver waits for the recorded AD outcome before requesting remote admission. `node:docs/evidence/whisper-publication-revisions/2026-12-11-contextual-revision/README.md`. |
| P013-DFR-004-RETURN | Return to retained work through ordinary navigation | done | P013-DFR-004-REVISE; [P015-011-LOOKUP](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#retained-operation-lookup); [P035](035-agora-topic-addressed-record-relay.md#operation-stop-and-observation) | Automated U2 in two browser sessions. After session loss, locate the right reply among similar work, read destination outcomes and stop sending without transcribing identifiers. A01–A15 must show no duplicate signature, no emission starting after stop and no remote observation after individual withdrawal. Human usability remains separate. The automated browser exercise and 36 component checks passed the offline predicate at Node `981a9abd6` and Orbidocs `2d451df8` (`20261227-01`). Operator-only retention and fresh replay from ORB and BIGBOY passed on 2026-12-28, including isolated replay on BIGBOY. See the Node report `docs/evidence/whisper-publication-revisions/2026-12-27-operator-return/`. This closes the automated operator scope only. |
| P013-DFR-004-NOTICE | Related authoring from an announcement | todo | P013-DFR-004; P013-ADC-007 | S014-A21: authorize the notice target kind, qualify authoring with only the notice visible, refuse wrong notice publication tuples and keep the hidden signal id private. |
| P013-DFR-005 | Decide the wire conjunction rule | todo | P013-DFR-001; P078-011–012 | A fixture-corpus comparison of OR-only and pre-composed conjunction terms reports local match recall and precision, bytes per epoch and an estimated anonymity-set size per query. The decision is recorded in this section; OR-only remains the default until then. |
| P013-DFR-006 | Association-room handoff with work sharing | todo | P070; S018; P036-007 | After opt-in, the Room handoff offers pasted text, a linked message thread and external links. Sharing a Memarium attachment requires explicit per-share declassification and shows the Room audience; external links carry an outside-guarantees warning. Joining a room shares nothing automatically. |

### Participant intake v1

P013-PA-001 freezes the private owner port. P013-PA-002 implements it.
[P024](024-capability-passports-and-network-ledger-delegation.md#represented-participant-admission-v1)
supplies the participant, generation and exact grant. The direct host receiver
`whisper-intake` admits one [command](../../schemas/whisper-intake-command.local.v1.schema.json)
and returns one [result](../../schemas/whisper-intake-result.local.v1.schema.json).
Require an unlocked participant lease. Bind the input, action and selected
result family before reserving the operation. Maximum JCS size is 128 KiB
per document. Reject duplicates, unsupported versions and unknown fields.

| Action | Exact P072 operation | Purpose | Effect |
|---|---|---|---|
| `list` | `whisper.participant.intake-list` | `list-own-drafts` | Page of authorized summaries. |
| `detail` | `whisper.participant.intake-detail` | `read-own-stage` | Current stage only at the requested revision. |
| `result` | `whisper.participant.intake-result` | `recover-own-write` | Original acknowledgement only. |
| `create` | `whisper.participant.intake-create` | `create-own-draft` | Manual text → raw-private. |
| `receive` | `whisper.participant.intake-receive` | `accept-reviewed-source` | Authorized source → raw-private. |
| `redact` | `whisper.participant.intake-redact` | `edit-own-redaction` | Raw or redaction → redaction-draft. |
| `candidate` | `whisper.participant.intake-candidate` | `edit-own-candidate` | Redaction or candidate → candidate-ready. |
| `quarantine` | `whisper.participant.intake-quarantine` | `quarantine-own-draft` | Live editable stage → quarantined. |
| `discard` | `whisper.participant.intake-discard` | `discard-own-draft` | Live editable stage → discarded. |

Reserve each exact `host/<operation>` as a private host-local route.
No public dispatch, delegation, federation, operator alias or wildcard.
Registration and an active permission are prerequisites to execution.
Never adapt the generic `whisper.intake` grant. P080-049 must test restart
and readmission separately. A supervised projection may only ask for
`list` through a separately registered exact P080-048 mapping with fresh
parent and narrower child contexts. This contract installs no module
route. Keep stage bytes inside the trusted redaction boundary.
Browsing creates no draft, session unlock, certification or publication.

#### Custody and continuations

Use the existing intake stages. Quarantine and discard are terminal.
Limit each private text to 16,384 UTF-8 bytes. Reject blank input.
Assign an opaque random 32-byte draft reference, base64url without padding,
and revision one on creation. Each successful edit compares and advances
that draft revision. Require matching subject, lease, permission, lifetime
and revision again at commit and at release. List and detail offer only actions
permitted by the current stage, live grants and revision budget. Reserve
the last revision for quarantine or discard. Reading and candidate review
do not spend a revision. The writer checks the resulting revision again.
Offer creation only with a live grant and room for both the first stage
and a later terminal transition. Count each pending membership withdrawal
against the draft limit until confirmed. Recheck availability when releasing
the list and again inside the write transaction. Changing the creation
grant alone does not change the page cursor.
Review requires a candidate. The [two reviews](#participant-review-of-a-contribution)
use the current revision, its original provenance and exact topic and body.
Certification, review, signing, submission and disclosure remain independent
owner outcomes. Use P015 for a saved signature and P035 for admission.

Migrate SQLite with a nullable participant owner. Keep NULL rows on the
existing operator-only path. Explicit reassignment requires separate
migration authority and verified provenance. Rollback must refuse to open
a participant store as legacy. Partition material, quotas, operation keys,
stage synchronization and cleanup by participant. Seal all private stages.
Keep one P036-004 decision from creation, bounded by custody. Apply it
on every use. Neither an edit nor a replay renews it. Synchronize exact
stage revisions under [P036-014](036-memarium.md#participant-resource-selection-v1)
using Personal owner-only bindings. Exclude every stage from generic views.
On replacement, expiry or discard withhold stale material immediately,
invalidate prior results that expose bytes and reconcile outstanding
withdrawals. Preserve the private receipt until its own deadline. A sync
failure cannot change ownership or authorize fallback.

Use the installation's [applied pair](091-file-backed-configuration-and-explainable-composition.md#p036-memarium-retention-horizon-consumer)
for Personal / `whisper-intake-draft`. Require a finite default within
the ceiling. Pin the installation, activation generation, resolution and
partition limits. A browser cannot supply this pin. Recheck it under
the session lock before opening the journal and on return from rendering.
Reactivating old values does not revive an old selection. A changed
default applies only to new drafts. Retain the original deadline on reads,
replays and edits. The supervisor must still hold live authority.

Keep the one protected stage in its producer partition. Commit the
synchronization intent beside the stage and receipt before calling the
Personal owner. An immutable Personal entry identifies that exact sealed
revision. List and detail may compare it under their own grants. Receipt
lookup and exact replay return the original result without writing membership.
A missing or unreadable membership journal leaves synchronization unresolved.
It does not invalidate a committed acknowledgement.

Repair requires fresh admission for the exact original write, the saved
intent, its sealed receipt and the same live revision. Verify the producer
and custody again for a received draft. Refuse stale or missing material.
Serialize repair with mutations for that partition. Release the intake
database writer before calling the Personal owner. A retry can complete
an interrupted replacement without repeating intake or delivering
private material to the caller.

Expiry applies on access even if S020 is delayed. Rotate maintenance
across enrolled partitions. Once the draft and receipt window has ended,
remove sealed stages, receipts and synchronization intents in bounded
transactions without opening private material. Preserve the final revision
until its last batch. In that transaction replace the draft slot with an
obligation to reconcile withdrawal for the same private series, revision
and deadline. It contains no material or caller identity. Charge it to
that participant until settled. This removes rows from the live store.
Snapshot, backup and physical media lifetimes remain separate.

S020 may finish that [withdrawal](036-memarium.md#participant-resource-selection-v1)
only with a matching live participant lease. A locked session, a busy
writer, unavailable membership or an interrupted acknowledgement leaves
work pending. Do not unlock, renew a lease, reopen the draft, report a
private count or borrow another participant's grant. Preserve progress
for independent owners.

Use the [P036 keyset rules](036-memarium.md#participant-resource-selection-v1)
on the participant index with immutable creation time and draft reference,
descending. Freeze the insertion boundary. Resolve filters and live
authority before limiting to 1–64 visible summaries. A continuation binds
the view, actor, receiver, policy, filter and lease for at most ten minutes.
A changed continuation requires refresh. Updated stages may change between
pages. Omit expired drafts. Do not expose a count or the last hidden item.

Before dispatch the owner reserves a random private 32-byte operation
reference per mutation for at most ten minutes within the current lease.
A caller cannot supply a new key. Never reuse a retired reference. Bind it under the owner to the exact JCS command and producer
identity when present. Commit mutation, source binding, retention, sync
intent and immutable acknowledgement together. Return `action=result`
for both mutation and lookup. Preserve original stage, revision and time.
Limit lookup to the original draft and custody horizon, including after
discard. Hold an opaque spent key until the end of that window. Exact
retry under fresh admission returns only the saved receipt. Changed input
conflicts. After a lost reply look up that operation first. Missing or
expired receipts give `result-unknown`. Never manufacture absence or
automatically resubmit. An old operation requires a live reservation for
new effects. It cannot be reopened after its window.

#### Reviewed producer boundary

For `receive`, resolve a private, already admitted handoff by reference.
Use [P078's draft](../../schemas/weak-signal-whisper-draft.local.v2.schema.json)
and verify its finding and review digests with their native encodings.
The input to `handoff/digest` is JCS of the following ordered tuple.
Use SHA-256 with the `sha256:` prefix and unpadded base64url.

```text
["orbiplex.whisper-intake-handoff.v1", producerId, producerContract,
 "whisper-intake", receiverContract, subjectRef, handoffRef,
 draftV2, reviewedIntentDigest, claims, custodyUntil]
```

The owner supplies the subject and verified explicit intake intent.
The intent digest covers JCS of
`["orbiplex.whisper-intake-consent.v1", subjectRef, handoffRef, producerId, producerContract, "whisper-intake", receiverContract, draftId, reviewDigest, "accept-reviewed-source"]`.
For both tuples canonicalize all custody deadlines to UTC with nine fractional digits and a final `Z`. Preserve the exact timestamp strings inside draftV2.
Use `draft/id` and `source/review-digest` from draftV2.
Bind each claim in draft order to its immutable original or representation,
snapshot, classification, claim generation, body digest and exclusive
deadline. Require at least one original. Each claims tuple is
`[claimFromDraft, contentDigest, until]`. Use the same digest encoding
for exact content bytes. Custody ends at the earliest applicable horizon.
Recheck producer, receiver, intended participant, review, classification
and all lifetimes before first write. Store only the admitted redacted
summary as private input with protected provenance. Recovery of a committed
write requires no new producer read. No fetch, key use or publication
follows from a reference. The P078 draft still requires its v3 publication
review. Preserve that origin through edits. Withhold the v2 candidate
action on this branch. P078-017/018 own actual producer integration.

Reject malformed documents with `invalid-request`. Reject absent authority
or a locked lease before resolution. Hide foreign, legacy and missing
targets under `not-available`. Return `refresh-required` for stale authorized
revisions, `operation-conflict` for key substitution and `review-changed`
or `custody-expired` for a stale source. Distinguish `source-unavailable`
from `owner-unavailable`. Retry those reads after recovery. Never truncate
an over-budget projection. Return `limit-exceeded`. Exercise wrong subject,
version, producer, claim order, review and expiry without owner effects.

P013-PA-001 closes the contract and compatibility fixtures. Node checks document shapes in
`schema-gate/tests/participant_intake.rs` (b2a6f95de), source handoff in
`whisper-intake/src/reviewed_source/tests.rs` (dde8b6b94) and preview binding in
`whisper-authorship/tests/retained_preview.rs` (20b52799b).
P072 registers nine private operations (c564cc068). Integration and qualification remain with P013-PA-002/003 and P078-017/018.

### Participant review of a contribution

P013-PA-001/003 records two explicit decisions by the admitted participant.
An editor or a model can suggest a candidate. Only the current participant
can approve either review. Keep both bases in the participant's private
partition. The API returns owner-built data. Echoing a digest cannot
authenticate an actor or supply the basis.

1. Before certification, [candidate review](../../schemas/whisper-candidate-review.local.v1.schema.json)
   binds the opaque participant and draft references, draft revision, candidate,
   provenance, audience, conditions, disclosure and exclusive review deadline.
   Show the actual values. No nym is required. Repeating this step clears
   the final decision, even for an identical candidate.
2. After certification, [document review](../../schemas/whisper-contribution-review.local.v1.schema.json)
   binds the same participant and verified first digest to the certification
   reference, certificate digest, profile, context, epoch and exact P015 preview
   digest for this operation. Show the selected nym, exact text, public fields,
   audience and conditions. Derive the exclusive deadline as the earliest
   of the first review, certificate and preview deadlines. Shorten the first
   deadline for any earlier applicable draft or policy limit.

For each basis remove only its own `review/digest`. Compute
`sha256:` followed by unpadded base64url of SHA-256 over JCS of
`["orbiplex." + schema, basis]` with the concatenated domain string first.
Bind the complete schema including its version. The four input digests
identify the owner's exact canonical candidate, provenance, audience and
conditions. Use the existing P015 digest of the preview unchanged.
Preserve the exact UTC timestamp strings when verifying. Rebuild the first
basis from the current authorized draft and verify correspondence to the
P015 document before final review and again before a new signature.

Refuse a change to the first basis until both reviews are repeated.
A change confined to the second basis requires fresh document approval.
Check current authority and both deadlines at the effect boundary.
No approval can issue another signature after success. P015 owns recovery
of a saved result. Signing grants no route, publication or memory consent.

#### Private candidate decisions

P013 owns [candidate commands](../../schemas/whisper-candidate-command.local.v1.schema.json)
and [results](../../schemas/whisper-candidate-result.local.v1.schema.json).
Require separate host-local P024 permissions under `whisper-intake`.
Neither permission authorizes an edit, issuance, document approval or signature.

| Action | Exact operation | Purpose | Effect |
|---|---|---|---|
| `review` | `whisper.participant.intake-review` | `review-own-candidate` | Read the exact current candidate, basis and current approval reference, or null before approval. |
| `approve-candidate` | `whisper.participant.intake-approve` | `approve-own-candidate` | Compare the displayed basis and previous approval. Save one fresh decision and return only its coordinates. |

Require an admitted participant, live lease, matching Personal membership
and current manual candidate. Use the draft deadline for the basis.
Check authority, policy, custody and time again at commit and release.
The owner reserves the operation reference as for intake writes. That
random value becomes the new `approval/ref`. Require an explicit
`previous/approval`, null only for the first decision of this revision.
Compare the exact stage and previous decision at commit. A stale
comparison requires a fresh review. Every new approval supersedes the
previous generation even for identical content.

Keep at most one protected decision per draft, alongside its sealed
stage and under its deadline. Leave the draft revision, material,
membership and stage receipts unchanged. Edits invalidate the decision
in the same transaction. Expiry withholds it and cleanup removes it
with the draft. After reply loss use `review` under fresh admission and
compare the returned reference with the reserved operation. Exact replay
of the current decision may return its acknowledgement. Never reapply
a displaced approval or infer one from a digest. A missing decision
confers no rights. P015 must require the current generation through
the authorized effect. This local contract adds no public route.

After approval, offer an explicit lookup of [local certification options](015-nym-certificates-and-renewal-baseline/authoring-output-retention.md#applicant-selection-and-recovery)
only with an independent P015 grant. Bind the read to the same login, draft
revision, review digest and approval reference. Recheck both permissions and
the original options before releasing the page. A changed decision invalidates
the result even for identical content. An empty list preserves the approval.
Keep selection and reservation references out of the browser.

#### Candidate correspondence for local publication

For the participant path use the existing
[local draft](../../schemas/whisper-signal-draft.local.v1.schema.json)
before P015 derives the signal v2 envelope under the explicit v4 profile.
The earlier intake validator for complete v1 signals stays on the operator
path. Validate the topic with the Agora limit and NFC. Reject host fields,
case extensions and private-correlation at this boundary.

Use unpadded base64url SHA-256 with the `sha256:` prefix over JCS for each
input below. The outer review already binds their names and domain.

| Input | Exact preimage |
|---|---|
| Candidate | Complete admitted draft body, preserving an explicit or omitted schema. |
| Provenance | Nonempty, authorized provenance object at this revision. Manual input uses `{"origin":"manual"}`. Keep producer evidence private. |
| Audience | `[topic/key, disclosure/scope]` |
| Conditions | `[routing/profile, routing/failure-mode, forwarding/max-hops, relay/acceptable-classes, forwarding/budget]`. Encode absent optional fields as JSON null. |

At each final review and before signing, reconstruct the preview with
the original authored time and nonce, the current admitted draft and
the verified certificate. Require the exact P015 document digest, including
the proof. Derive fields for the second review from that same document and
certificate. Check the current owner, revision, review decisions, status
and deadlines separately. No digest comparison establishes those rights.

### Participant access tracker — 2026-11-06

These proposed tasks implement the domain prerequisites of
[P098 §8](098-alpha-ui.md#8-participant-access-contract-memarium-and-whisper).
P013 owns intake custody and the reviewed candidate, P015/S026 own the actor's
retained cryptographic operations, and P026 owns viewer projection. The contract
handoff precedes both runtime paths. P098 remains the downstream UI integration;
no owner task requires its completion. P013-DFR-003 consumes the resulting local
references for My rumors, rather than introducing another authorship store.
The receiver boundary and external-handoff vectors below use owner-admitted
fixtures; they do not wait for a Web/Harvester adapter. P078-018 owns the actual
producer/receiver integration. P013-PA-002 includes authorized draft summary and
result readback before certification or publication becomes available.

| ID | Item | Status | Dependencies | Deliverable and gate | Consumers (not prerequisites) |
|---|---|---|---|---|---|
| P013-PA-001 | Freeze participant intake and candidate handoff | done | P024-009; P036-012; P036-004 | [API](#participant-intake-v1). Freeze participant ownership, producer/view bindings and retention/custody across raw input, drafts, candidate revisions, local SQLite and Memarium synchronization. Define legacy exclusion/migration, bounded list/detail/mutation API and exact candidate/provenance/audience/review-digest handoff to P015. Actor comes from admitted context; IDs are not grants. Freeze schema/route/registry mappings and negative fixtures. Public browse does not create an intake, issue a nym or unlock a key. Include bounded participant activity/status and recoverable-draft references with owner revision, retention, permitted continuation and unknown-result semantics; these are domain read projections, not a UI history store. Include external reviewed-producer handoff: exact source/representation and review digests, classification, finite custody/expiry, intended participant owner and producer/receiver contract versions. Accept only owner-admitted references; a finding, draft intent or source receipt transfers no signing/publication authority. Freeze separate draft/review/sign/submission/disclosure outcomes and authoritative lost-response lookup; incompatible versions or expired custody refuse without refetch or effect replay. [Removable reference](#private-authorship-memory). | P013-PA-002; P015-009; P098-010c |
| P013-PA-002 | Isolate participant intake and retained stages | todo | P013-PA-001; P024-010; P036-014; P080-049 | Implement participant-bound intake, read/edit guards and stage synchronization/cleanup under module and participant authority. Prove O/P/Q isolation in both SQLite and Memarium, explicit legacy attribution, restart/replay, retention and unavailable-owner refusal. Raw/draft stages stay inside the admitted private redaction boundary and outside generic memory discovery. Use candidate fixtures; this task does not require certification/signing or completed UI. Add an explicit nullable participant-owner column to intake SQLite: existing NULL rows remain legacy/operator-only and are never attributed from current login. Participant paths require a non-NULL owner. Partition operation/idempotency keys and stage cleanup by owner; review migration and rollback without exposing one participant through another namespace. Deliver the bounded activity/status/resume projection from the same owner store, with independent continuation and expired-draft behavior. Intake retention remains required here; splitting producer bindings from explorer reads does not defer cleanup. Revalidate producer/receiver subject, source and custody bindings before accepting an external draft; scope its operation key and result lookup to the participant. Preserve exact prior outcomes on lost replies and keep source/owner outages separate from draft absence. Node `98f86ecb0` exercises an in-memory manual draft through redaction, candidate review and applicant selection. P078 fixtures preserve the separate v3 obligation after repeated edits. Node `b67b31235` upgrades operator SQLite without attributing old rows. At `b567e46af` enrollment binds a separate intake file to each random partition. Swapped and missing files fail closed. The v3 binary refused a populated participant fixture without changing its bytes. At `5c6a6a3f9` the private host tests exercise a sealed draft, restart, receipt lookup after editing, refused stale grants and rollback on policy loss. At `3c49ee77c` and `f31a0eab6` the owner and private host tests cover draft pages, a frozen insertion boundary, concurrent changes and refusal of stale or foreign cursors across enrollments and restart. Node `c6fe9e7ab` and `7ed73aaf3` exercise post-commit Personal synchronization and separately admitted repair with a live participant lease. Node `c60bce102` and `0ebc5afd0` exercise bounded time expiry, locked cleanup, withdrawal after restart and contention between two participant partitions. Node `a3c220710` dispatches private commands on a running daemon. Two enrolled participants each fill their own one-draft quota. The owner recovers the exact receipt and candidate approval after restart. Foreign receipts remain unknown and foreign detail unavailable. At `c3a12d095` the registered S020 job purges both approved drafts at expiry with locked Vaults. After restart Q's lease settles only Q's withdrawal. P's review and receipt remain unavailable and the list is empty. The next sweep with P unlocked settles P's withdrawal once. The test supplies policy, permissions, the running phase and session time. Node `29d38c7bc` exercises the separately granted list, detail and candidate review after a P/Q restart. A changed stage, lease, permission or policy withholds the private return. The read-only listener in `e50432395` offers only owner-selected navigation. In `748497b68`, a separate manager recovers Q's dropped write receipt from the original query after restart. P sees an unknown result. Chromium opens P's candidate, Q's raw draft and P's candidate again across separate launches. That version injected retention policy. At `f3f9412ec` the manager applies both settings after approval in a synthetic installation. Chromium repeats the P/Q/P exercise across restarts. In a separate supervised editor at `c25fbe574`, Chromium submits the original, returns through a fresh manager without fetching the first result and saves an edit and a manual candidate. Each edit opens its receipt with a separate read. The form binds the first approval to the displayed revision. Changing the audience invalidates the decision. A new read-only login sees the fresh approval. Q sees no draft. In `26f463da2` Q creates and edits a draft in Chromium while P’s only slot is full. Q recovers both revisions after lost redirects. After Q discards through a separate owner command, a fresh reader sees only the terminal row. P’s approved candidate survives. In `52342a511`, the private host can recover the same receipt after loss of both the redirect and the first read. The 120-second window starts when the owner returns the lookup. Reload discards form handles and obtains fresh authorization. A new login starts at the owner list. In `729cdf55b`, restarting the signed P015 list module requires fresh grants and leaves the private approval with the host. A replacement approval for identical content invalidates the previous lookup. Node `9575f2e96` exercises B11 in a managed test installation. The live session loses approval access after expiry before cleanup. After locked S020 cleanup and restarts, neither participant can recover the old result or see draft material in Chromium. Node `d4c41e058` checks automatic startup and periodic cleanup in that installation. In Chromium at `f4a49244b`, editing text and changing the routing failure mode each require fresh approval across restarts. List and detail preserve the last revision for terminal actions (`53df01b48`). At Node `d7ca64a0e`, after a lost creation reply and owner restart, the participant can edit the saved draft in Chromium. A full partition hides the creation form. Operational dispatch, producer integration and runtime qualification remain open. | P013-PA-003; P098-006; P098-014 |
| P013-ARCHIVE-001 | [Shared archive of admitted public rumors](#shared-public-archive) | todo | P007-LP-002 (supervision); P035; P036-012; P036-014; S020 | One P013 host consumer reads every eligible public rumor admitted by local Agora without local authorship metadata. B24 requires real receipt from another node, topic discovery and recovery of complete shared membership without participant attribution. Node `1f3c2ec53` and `fd156345c` check bounded topic discovery and contiguous SQLite pages. Tests read the exact local v2 publication and resume at a settled v5 signal after a supplied checkpoint. The synthetic dependency has no complete proof and reading from the start refuses. Node `e654c2b7b` tests durable shared membership with exact payloads at the P036 owner boundary. Node `b45457e3f` connects the P013 consumer under fixture grants. Both local B07 paths recover one shared v2 entry after process exit between the P036 append and the cursor update. Node `6f78594b6` reserves each fresh sequence in the admission transaction when coverage is enabled. Node `686c5a3f8` releases only the durable prefix. Both B07 pairs verify one release after restart under a fixture grant with the service stopped. Node `8660a3961` also verifies release against a running supervised SQLite service with fixture grants. After a denied acknowledgement it resumes from the durable cursor without a second append. Node `2b6be31ad` binds a dedicated manager key to one public collection. Node `1f27d4351` adds explicit S020 registration before startup. A supervised SQLite fixture exercises the scheduled job with a denied grant and two topics. Node `a00608d6f` checks the exact installed S027 allocation during daemon startup and exercises a periodic S020 pass and subsequent denial after revocation with a synthetic management decision. Node `a4bc0f90d` distinguishes 64 of 65 covered positions from a settled pass. A supervised SQLite test preserves the gap across restart, serves a new topic, then releases all 66 positions after recovery of the missing author bytes. A separate installed fixture checks the S020 job detail. Node `5d7700ab7` compares the entire reopened P036 history for one signed v2 document in six local variants. Both duplicate orders, refusal of a late ownership claim, declining and forgetting are covered. The comparison preserves links between fresh random references. Node `8433c1064` also runs all six cases with identical metadata references and compares the reopened rows and exact bytes passed to the sealer. Exhausting the references before the first append leaves the original store operation available for retry. A negative control detects a withdrawn personal binding. At `6315067bc` an enrolled relay refuses topic 1,025. On an oversized inventory the consumer preserves the cursor and resumes at the pending record after recovery. At `c3cad8546` the host rejects incomplete attachment, a missing progress database or membership mark, or a changed slot reservation before scheduling. The startup test preserves outstanding work. At `eb62dd3f6` the embedding manager can initialize a stopped registered source or resume an interrupted attachment (P035 `ebd437ed9`). The installed test starts the relay separately and checks refusal after reservation loss. At `013700996` the local browser exercise uses a separate P007 manager process to check the stopped source generation (P035 `776d6318c`) before first enrollment. The exercise supplies synthetic approval. At `c6a202ea4` the Chromium exercise combines a local v2 receipt and a separate AD process delivering v5 publication, correction and retraction to the same SQLite database. With fixture credentials and synthetic approval, it checks all four shared entries and the active private files after forgetting and restart. The supervised installation checks now exercise stale management on reopen, release of either handle and shutdown with both retained. An open projection and a later scheduled pass lose authority. Node `f5a3bc22d` checks two supervised restarts with a blocked release on the first topic. The new topic advances past both v1 signals while only its individually visible envelope enters the shared collection. Recovery releases the older position with unchanged membership. At `55e21e817` both installed receivers discover a new 65-position topic without an author session. A cursor failure, a release failure and a missing envelope leave the prefix intact. Only the two public entries join the original three or four. At `b9704571a` the mixed browser exercise ran with one enrolled participant and again with two. Private forgetting cleared the authored view while ordinary browsing and shared history survived. The extra topic uses v1 fixtures and the AD sender uses fixture credentials. At `1efe3073d` the mixed browser test restores both selections from a private manager inventory with a separately held digest. Restart refuses a changed collection. On 2026-12-28 the received-only development run with a freshly issued remote certificate verified the original, correction and retraction on both SQLite relays after restart. The receiver recovered the three shared entries after a process exit between append and acknowledgement. This run used the archive consumer directly. Standalone management and the joint test with the installed receivers, late topic and fresh issuance remain open. | P013-PA-003 |
| P013-PA-003 | Compose participant browse and contribution | todo | P013-PA-002; P015-010; P026-015; P013-ARCHIVE-001; P036-004; P036-006 | Integrate admitted rumor browsing and private intake through exact v2 review/certification/sign/publication/result readback. Preserve separate effects, source/trace versions and consent; never fall back to the local-primary author or operator viewer. Prove a real owner/module workflow with O/P/Q, changed review, locked key, lost response, cross-participant operation refs and withheld curation fields. Retain local authored-result references for DFR-003. Feed relevant exposure evidence into P013-AE-001/P026-008; broader matrices remain open. Whisper owns contribution orchestration and its authorized result projection; consume P015 cryptographic results without duplicating them. Keep signed, submitted, transport-acknowledged and disclosed states distinct, including uncertainty. [Removable reference](#private-authorship-memory). [Two reviews](#participant-review-of-a-contribution). Node `434193c0e` saves the first decision with the sealed draft. The session fixture at `c8198671d` reopens it for P015 selection and preparation. At `c84bd7265` the session fixture reopens the exact preview and records final approval under an issued test certificate. At `122ae907f` the participant session signs through S026 and recovers the exact signed result by the original reference after restart. The fixture supplies the issuance and recovery witnesses. At `49d1e8cbb` the paired component test takes that path from private draft through local SQLite admission. It recovers the original receipt after stop and restart with a single author signature. At `6a93c968b` B07 runs the v4 issuer in process and reopens the participant owner after issuance. It recovers the same draft approval and uses the published status for the final review and a single v2 signature. Peer carriage, INAC notification and consumption and supervisor permissions are supplied by the test. Node `a3c220710` also exercises an installed supervisor up to preparation. Adopting a v4 profile on restart enables a previously unavailable issue choice. Reusing the choice cannot create a second preparation. At `02929377d` the supervised B07 client follows P's draft through issuance, signing and local publication to a separate SQLite Agora test process. After a lost first request, an explicit retry and one credential refresh, the relay commits the same bytes and loses the reply. P reopens the work, stops emissions and recovers the original receipt twice with one signature. The fixture supplies supervision and carries issuer envelopes in process. Installed module dispatch and end-to-end qualification remain open. Node `603f474f6` checks a live grant for one record in the local archive. Supervised fixture tests cover absence before ingestion, grant loss and the same lifecycle after relay shutdown. Node `ded9544c6` exercises the participant owner with a real local receipt and supervised archive, from awaiting storage to one sealed decision anchored to the original acceptance. `7f70b1146` exercises recovery between the private write and P015 settlement. Permissions and clock are fixtures. Node `1d8aa0402` tests private removal during the P015 read window, a supplied matching end, restart and locked S020 marker expiry against the persisted P015 clock. Node `43a92e951` drives the P036 journal through the end of membership before and after private settlement. Reopening and importing identical bytes into a fresh collection cannot revive the link. Only the test writer can end membership in this fixture. Node `9413d0bec` checks 38 shared retention traces against Lean `29bc65408`. The P015 owner uses the observation rule at `2860e378e`. Node `6ffadfe8a` adds scheduled expiry without a session after the reconciliation window. A full-slot synthetic checkpoint exercises rollback with a pinned reader. Node `613c91e85` reserves capacity before the first local debit. Full-partition refusal preserves the option to decline explicitly. In the two-participant owner test at `efbd22647` (B16/B21), Q fills and reads the last slot while P is at capacity and busy. At the grace deadline S020 removes Q’s expired links without a Vault session. After the lock is released and the host restarts, it removes P’s expired links. The test supplies archive availability and policy. At `6fd18f1e6` the participant owner lists and forgets a private reference after P015 journal expiry. A restart test uses a fixture signature and verifies that the shared entry survives. At `a35af46e9` and `39ea33650` a third local B07 client reconciles its saved receipt under a separate participant grant across a supervised archive pass. The private link stays forgotten on return. This uses fixture policy and archive authority. At Node `305e96395` the local owner checks B20 notice expiry, maintenance without a session and acknowledgement on return. Node `8359c5432` checks the B21 reduction rule with nine shared Lean and Rust vectors. Node `4bc33b1b6` persists a supplied ceiling reduction and private notice per partition. Tests cover locked maintenance, legacy timer recovery and an interrupted pass across two participants. Node `0e72a34d7` checks each saved decision under its original policy. Node `597c765ff` separates review and confirmation of an extension. Node `8ebd281ab` checks the extension after P015 expiry with both class maps read from P091 files. A lower ceiling invalidates the old review. Node `9ece4b69c` replays the admitted retention layers after restart without consulting the replacement files. Node `cd5e471b5` persists and reopens the prior pair in private installation history. At Node `635f53878` the participant owner resolves historical inputs from the selected sealed decisions before review and again before confirmation. Node `edf10952e` resumes interrupted policy activation across two enrolled partitions. Node `73a9d0d75` checks the applied generation on the paired participant path. An unconfirmed increase withholds list, reconciliation and extension while forgetting remains available. Node `b4bda57a8` checks removal with a pinned reader, three process exits and twelve shared Lean and SQLite cases. The owner resumes the approved action before serving the partition. Node `763d8c039` checks a first issue option in supervised Chromium and an empty P015 list after changing and approving the audience. The owner test at `cb7da52fb` covers an eligible v4 issue option, independent read grants and replacement of the same candidate approval during rendering. Node `4309ab568` checks a separately admitted P015 preview for an existing certification after restart. The result remains readable when the preparation witness is no longer current. Revoking read access during rendering withholds the page. Node `1a3799e21` tests the private controls separately. At Node `310b160cf`, supervised Chromium selects the existing certificate for the newer approved draft after restart. Losing the redirect and reloading twice returns the same unsigned document and digest without another preparation or contact with the status endpoint. The browser cannot request issuance or sign. Node `f826a0436` checks the missed memory deadline after restart from a signed local relay receipt. In `7690ac997` four fresh supervised Chromium sessions start from an overdue confirmed reservation. Only the affected participant sees the notice. Dismissal needs a separate grant and survives restart. Node `48590c009` covers five B20 orders with the supervised relay, the shared consumer and the private expiry pass on a controlled clock. Only a private link committed in time survives. Late return after archive admission still gives a temporary notice. The signed checkpoint and grants are fixtures. Node `9010aa9d2` tests the private metadata page with the installed archive. Replacing the list permission or revoking archive access during rendering withholds the page. A separate permission allows forgetting a selected link even if the archive goes offline. Node `97bc8cede` tests paging and confirmation at the UI boundary. Node `26e2a13de` checks the list in four fresh Chromium sessions on the same managed installation. P forgets a private reference after Q sees an empty list. P returns to an empty list and the relay receipt and shared membership are unchanged. Node `3f3af8757` checks B19 separately at the participant command port with synthetic grants. After logout S020 removes the suppression marker at the cutoff. After restart the owner refuses both the original and the current request without restoring the private link or removing the shared entry. The browser test does not exercise this late replay. Deployment, operator activation controls, migration, notice delivery, P026 content presentation, visible cleanup recovery and qualification remain open. Node `f0510da25` checks the exact draft revision and the detail grant on return. Chromium at `bef54c3bb` resumes a selected draft after refresh, refuses stale forms and starts a fresh owner list after each manager restart. Node `1a539257a` and `ba853db45` separate participant approval of the final document from preview. In Chromium, after losing the response the participant reopened the same review and read its decision without signing or sending. This supervised session uses an existing certificate. The later signature and publication require separate authority. Node `aa13c76dd` and `37c47f192` exercise an additional signing grant bound to the current Vault and reviewed work. After a lost signing response the browser recovered the same record ID twice and the owner test counted one signature. The approval-only login has no signing control. Node `42fe66c09` and `8b0c97476` follow the same reviewed document across separately authorized supervised logins. The participant signs, chooses local submission and remembering, recovers the first SQLite receipt and finds one private reference after restart. The 30 days start at the first acceptance. The installation supplies an existing certificate. On 2026-12-28 the supervised P013-PA-003 replay qualified at Node `60424c5a5` and Orbidocs `1930a4c6`. The 31 drivers include Chromium, the local SQLite service and a separate AD sender. The 79 named B01–B27 owner checks include certificate replacement. The mixed and received-only archive runs reproduced four, four and three exact commits across the single-participant, P/Q and recipient installations respectively. Deployment and fresh issuance in this flow remain open. | P013-DFR-003; P098-006; P098-014 |

**P013-PA-003 · DOK-11 r1.** For fresh participant issuance,
consume P015-010 under [P015-018 r1](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#decision).
Keep the approved draft within its existing retention window when
the mandate is missing or the request expires.
Neither intake approval nor acceptance of a parent authorizes a reply,
a signature on the contribution or publication. Replay BM06 and BM07
when composing the UI. Draft work remains independent.

## Author Disclosure Conditions {#author-disclosure-conditions}

**DOK-01 · Design frozen, r1.** [P015-012](015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#consumers)
keeps the grouping question stable. A new relation needs a target
in its own epoch. A continuing case may use one fresh inventory
at a time within its signed window. [P013-ADC-015](013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting)
requires proof of at most one effective source per holder in the
new family. Count the whole set of distinct effective sources.
Require N + 1 in every epoch, including the original epoch.
At least N must then come from others. If the author contributes
nothing, all N + 1 must come from others. Explain the possible
delay before consent.
Keep counting and release audiences separate. Preserve legacy
rules, including the limits of exact exclusion after reset.

**DOK-09 · Candidate for P013-PA-003.** For the accountable
[participant path](015-nym-certificates-and-renewal-baseline/participant-publication.md#acts)
one certificate covers publication, correction and retraction
for one exact signal use. Require separate authority, review,
consent and signature for each act, including after renewal.
At the host require a verified own statement for retraction.
At the relay a valid retraction excludes its signing source
in scope even if its anchor is absent or foreign. It cannot
exclude the other source or stop renewal at the issuer.
For PP03 seal the verified [opening fact](015-nym-certificates-and-renewal-baseline/participant-publication.md#ownership)
in the private author index with the first issuance result,
even before a first publication. Require continuity at signing.
In PP04 refuse retraction under a submission ban and exercise
separate withdrawal at the issuer while that ban continues.
Exercise PP05–06 with partial handoff. A remote success alone
creates no local archive reference. Preserve earlier profiles.

**DOK-05 · Candidate.** [P015-019](015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#standing)
keeps a rejected retraction outside the inventory. Loss of an
already admitted binding suspends the dependent count until
repair. Display an unavailable result separately from zero.
Check both paths under SC04 and the historical limit under SC06.
A missing final gives no reason. Check continuing restrictions
in the new epoch independently of closure of the old one.

Under [proposed V5](112-nymosium/alpha-baseline.md#r4-closure)
compare a late final with loss of delivery. Either can matter
to an observer of a rare topic. Never infer a sanction from
silence or ask for a private explanation to complete a count.

**H, [P112-025 r2](112-nymosium/hidden-use-counting-experiment.md#actions).**
[P013-ADC-013](013-whisper-social-signal-exchange/author-disclosure-conditions.md#review-reminder)
can privately remind the author to reconsider a draft. Each
contributing original needs a separate opt-in, off by default.
Policy fixes N before intake. Apply N + 1 without exclusions
under P015's one-source guarantee. One draw governs all valid
requests. Each has the full chance even if others ask. Check
all audience entitlements against K before intake, irrespective
of drafts. Cover all K places even without requests.
Publication requires a new decision by the author. [P013-ADC-014](013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release)
can release approved material when a specific scheduled public
bulletin appears, regardless of its contents. Require a public
schedule and scope predating the case, plus confirmation by default
or explicit prior authorization. Neither path changes an existing
embargo. Both are design proposals.

For independent release the [case authority](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order)
orders the decision without invoking the counter. The author
approves the issue. The executor later binds the verified
revision. Use the [frozen revision 1 plans](013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-decision)
to review [authority](015-nym-certificates-and-renewal-baseline/independent-release-authority.md)
and [publication](035-agora-topic-addressed-record-relay/independent-release-verification.md)
before the finite comparison. Review each build separately.

Proposed post-MVP continuation; no runtime claim. The
[owning design and tracker](013-whisper-social-signal-exchange/author-disclosure-conditions.md#author-disclosure-conditions)
now live in a sidecar. [P013-ADC-012](013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting)
adds a post-Alpha review of threshold evidence for P112. The P013
owner retains control of the question, inventory, consent and commit.
A positive result alone never releases content. For a room proposal
use the separate [P013-COORD-001 tracker](#private-coordination).

An optional [confidential affiliation review](013-whisper-social-signal-exchange/author-disclosure-conditions.md#confidential-affiliation-review)
may inform the author's disclosure decision. P015 owns consent, identity binding
and the bounded attestation; P013-ADC-010 owns its private presentation. A
relationship is neither proof of a trap nor grounds for discrediting a
whistleblower. This post-MVP profile does not change source counting or block
the existing disclosure path.

Verification work proceeds from the [S027-009-06 Lean pilot](../60-solutions/027-messaging-middleware/027-messaging-middleware.md#lean-delivery-pilot)
to [P013-ADC-011](013-whisper-social-signal-exchange/author-disclosure-conditions.md#lean-release-model),
then new ADC-005/LLR-011 Rust behavior. The model gate covers release ordering,
consent and recovery; implementation correspondence and runtime qualification
remain separate. Existing LLR qualifications and the alpha scope are unchanged.

<!-- Compatibility anchors for the former inline section and its subheadings. -->
<a id="author-disclosure-conditions-2026-10-27"></a>
<a id="summary_1"></a>
<a id="context-and-problem_1"></a>
<a id="roles-and-payloads"></a>
<a id="same-matter-descriptor-grouping-rule-and-key"></a>
<a id="ambiguous-reports-proposals-not-merges"></a>
<a id="counting-rule"></a>
<a id="attestation-and-verification"></a>
<a id="release"></a>
<a id="amendments-and-withdrawal"></a>
<a id="custody-obligations"></a>
<a id="coordination-independence"></a>
<a id="optional-public-notice"></a>
<a id="confidentiality-from-correlators"></a>
<a id="condition-states"></a>
<a id="condition-proposal-and-execution-states"></a>
<a id="invariants_1"></a>
<a id="trade-offs_2"></a>
<a id="failure-modes-and-mitigations_1"></a>
<a id="open-questions_2"></a>
<a id="author-disclosure-condition-tracker"></a>

[Continue to the complete section](013-whisper-social-signal-exchange/author-disclosure-conditions.md#author-disclosure-conditions).

## Cooperative Interest Masking {#cooperative-interest-masking}

Proposed post-MVP continuation; no runtime claim. The
[owning design and tracker](013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking)
now live in a sidecar. The domain, decisions and task ids are unchanged.

<!-- Compatibility anchors for the former inline section and its subheadings. -->
<a id="cooperative-interest-masking-2026-10-27"></a>
<a id="summary_2"></a>
<a id="context-and-problem_2"></a>
<a id="one-plan-three-origins"></a>
<a id="cover-requests"></a>
<a id="delivery-through-artifact-delivery"></a>
<a id="shared-timing"></a>
<a id="multi-epoch-cover"></a>
<a id="participation-and-budgets"></a>
<a id="not-memory-not-support"></a>
<a id="effect-recovery-classes"></a>
<a id="effectiveness-must-be-measured"></a>
<a id="invariants_2"></a>
<a id="trade-offs_3"></a>
<a id="failure-modes-and-mitigations_2"></a>
<a id="open-questions_3"></a>
<a id="cooperative-interest-masking-tracker"></a>

[Continue to the complete section](013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking).

## Long-Lived Rumors and Historical Authorship {#long-lived-rumors-and-historical-authorship}

Accepted execution contract: [private case continuity](013-whisper-social-signal-exchange/private-case-continuity.md).
PEX and LLR-001/008/007 remain unqualified until their separate A/B gates pass.

Proposed post-MVP continuation; no runtime claim. The
[owning design and tracker](013-whisper-social-signal-exchange/long-lived-rumors.md#long-lived-rumors-and-historical-authorship)
now live in a sidecar. The domain, decisions and task ids are unchanged.

<!-- Compatibility anchors for the former inline section and its subheadings. -->
<a id="long-lived-rumors-and-historical-authorship-2026-10-27"></a>
<a id="summary_3"></a>
<a id="context-and-problem_3"></a>
<a id="four-periods"></a>
<a id="historical-admission-evidence"></a>
<a id="meeting-a-twin-after-a-year"></a>
<a id="case-continuity-key-and-case-bound-succession"></a>
<a id="case-state-and-currency"></a>
<a id="signature-uses-and-certificate-scope"></a>
<a id="invariants_3"></a>
<a id="trade-offs_4"></a>
<a id="failure-modes-and-mitigations_3"></a>
<a id="open-questions_4"></a>
<a id="long-lived-rumor-tracker"></a>

[Continue to the complete section](013-whisper-social-signal-exchange/long-lived-rumors.md#long-lived-rumors-and-historical-authorship).


### Pre-release schema migration: portable case custody (2026-11-02)

The case tuple in whisper-signal.v2 is all-or-none and independent of ADC. Embargo
requires the full tuple; manifest and signal values must agree. This widens v2 in
place under the pre-release policy. An older validator refuses a case without ADC;
the exact previous schema is pinned in the Node migration vector. Frozen source
manifests and historical evidence retain their original schema digests.

This stage also removed inline line/succession from nym-certificate.v1, prohibited
succession in nym-renew-request.v1 (replacing it with a separately domain-bound
control proof), and replaced active nym-succession.v1 with v2. Before first release,
widening requires an explicit note and vectors; narrowing additionally requires
that no admitted artifact/evidence uses the removed form. After release, use a new
version or explicit profile, never an in-place semantic change.

### Public gossip origin lineage for the reviewed v3 milestone (2026-11-05)

The accepted preservation law uses a bounded `whisper-origin-lineage.v1` value
when projecting contextual signals into `public-gossip.v2`. Each selected public
Agora record reference keeps its exact origin declaration. A v2 signal has
`state = absent`; a v3 signal has `state = declared` and its complete minimized
origin value. Declared unknown is never substituted for absent legacy metadata.
The selected set and its explicit complete/partial coverage survive projection
without dropping a member, uncertainty, kind or processing step. Canonical
ordering does not add a source. No private snapshot, raw body digest, URL, claim,
retention horizon or prepared token belongs to this public value.

The projector is pure law owned by Whisper core. Agora resolves immutable
lineage from its already admitted record and author-byte history; a caller cannot
provide replacement origin. Versioned promotion drafts retain this value in the
existing promotion owner transaction. Historical drafts and `public-gossip.v1`
retain their original bytes and semantics. A draft is not a publication or a
verification of its source assertions. Actual public publication still requires
its explicit redaction/approval and existing signer/relay admission. Runtime
qualification of this continuation remains open under P013-WEB-002.


### Scoped reviewed-v3 Matrix first pair (2026-11-07)

Two ordinary reviewed producers published v3 from the same 507-byte synthetic
article. Independent C admitted two participant sources and published one threshold
and one proposal; this is collection without a corroboration or unique-human claim.
Original first-basis/current-view checks also verify unchanged contribution after
certificate expiry, an independent read-only client and all four complete PDUs.
P013-WEB-001/002 remain in progress: gossip/origin, remaining producers and window
controls still need their own qualification.

The independently composed campaign verifies **25/131**, with **106 missing**,
and identical ordinary/optimized incomplete results. Runtime/capture Node
`985964ee83` / Orbidocs `2b5ea4fd` and corrected reader Node `d83a9a0f` remain
separately pinned. Both original reader refusals and every source observation are
preserved; no certification/publication retry, production adoption or historical
gate renewal follows. Current implementation evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-MATRIX-FIRST-PAIR-20261107.md`.

### Later 2026-11-07 fixture replica/window checkpoint

The source-bound campaign now verifies **29/131**, with **102 missing**, identically
in ordinary and optimized readers. Exact-predecessor A2 renewal on a distinct
registered node of A's participant retains one source and no first emission at
independent C. A newly started C reads the same signed records after the single
aligned window ends. Runtime `985964ee83` / `2b5ea4fd`, capture `845bf6f7` /
`ca9b73c9` and window reader `fb4301fb` remain separate pins. Earlier source-bound
reports and the original four-PDU scope remain unchanged.

This adds two replica/source-count and two window/history obligations. It does
not qualify certificate-at-boundary, all-producer end refusal, old-node v2 cutoff,
complete public/P082 direct-peer/Room/gossip privacy or full Gate A/B. Production
is not adopted. The remaining fixture matrix and existing parent trackers stay
open; another profile digest does not automatically preserve source continuity.
Current implementation evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-REPLICA-WINDOW-20261107.md`.

### Later 2026-11-07 SQLite/late-receipt checkpoint

The SQLite/late-receipt fixture checkpoint verifies **32/131**, with **99 missing**,
identically in ordinary and optimized readers. One reviewed Harvester v3 owner
completed protected UI preview/sign across restart, SQLite publication (201) and
a signed receipt. A new SDK receiving store first admitted the exact original
author bytes/receipt after certificate expiry plus skew, using the real clock,
and retained its facts across close/reopen. This is not an HTTP import, common
SQLite threshold/room proof, second publication or full Gate A/B.

Runtime `985964ee83` / `2b5ea4fd`, capture `fe7c595e` / `65a4b8a3`, receiver
build `2995a9f7` and final reader `ba4a235b` stay separate. All previous29
original predicates reverify. The earlier wrong-backend runtime refusal,
unattempted late SDK, incomplete reader and empty-stderr campaign refusal remain
preserved; corrections use new cases or read-only views, without retrying an
uncertain publication. Backend readiness now precedes certification. The bounded
thirteen-root retention review leaves all217 exact-copy candidates blocked;
no retirement action or production adoption occurred. Parent trackers and the
remaining99 obligations stay open, including all-producer end refusal, boundary/
old-node-v2 cutoff and full P082/gossip privacy.

Current implementation evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-SQLITE-LATE-RECEIPT-20261107.md`.

### Native owner-policy checkpoint (2026-11-07)

The native policy checkpoint verifies **37/131**, with **94 missing**,
identically in ordinary and optimized readers, exit 2. All previous32 original
predicates reverify. Five native AD/P091 obligations add inactive/complete
adoption, editorial versus normative factory identity, separate ceiling refusal
and unchanged old claim terms. Eleven actual system-clock stages include restored
controls and owner reopen; three coherently rehashed scratch substitutions each
refuse and restore the original positive.

Native build `190552c41`, capture `a8933630` and final reader `714e0bc10` remain
separate from existing runtime `985964ee83` / normative `2b5ea4fd`. Original
rehearsals, cold-WAL collector refusal and hold-field reader refusal remain
preserved; the successful runtime was not repeated for reader correction.
Full gates and production adoption remain open, and parent statuses are unchanged.

This adds no window-end/certificate-boundary, legacy-recipient cutoff or new
Whisper publication proof; those mandatory rows remain open.
Policy checkpoint evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-NATIVE-POLICY-20261107.md`.

### Native claim and transfer checkpoint (2026-11-07)

The native claim checkpoint verifies **41/131**, with **90 missing**, identically
in ordinary and optimized readers (incomplete, exit 2). All previous37 original
predicates reverify. Four native AD obligations add same-key parameter conflict,
overlapping concurrent retain and lost-response reopen/retry, atomic transfer/
claim/first-result commit, and explicit live extension with real expiry controls.
Four coherently rehashed scratch substitutions each refuse with a restored
original positive. The native build/capture `069e95bbd` and corrected reader
`b7d0d6fc8` stay separate from unchanged runtime `985964ee83` / normative
`2b5ea4fd`; the original reader expiry-model refusal remains preserved.

No new publication, window-end or legacy-recipient cutoff proof is added.
Full gates and production adoption remain open; parent statuses are unchanged.
Claim checkpoint evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-NATIVE-CLAIMS-20261107.md`.

### Native legacy checkpoint (2026-11-07)

The native legacy checkpoint verified **43/131**, with **88 missing**,
identically in ordinary and optimized readers (incomplete, exit 2). All previous41
predicates reverify. Two native AD rows add digest collision/monotonic interest
through ordinary release, actual expiry/sweep and unadopted reopen, plus explicit
native operator-method release with a withdrawn admission witness. Same-object,
managed-only GC and healthy controls establish the causes; four rehashed scratch
substitutions each refuse and restore the original. Native build/capture/reader
`6fcf49a3d` / `35c23a9c` remains separate from runtime `985964ee83` / normative
`2b5ea4fd`. Both pre-effect preparation refusals remain preserved.

No window-end, receiver-cutoff or new publication proof is added.
Full gates and production remain open; parent statuses are unchanged.
Legacy checkpoint evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-NATIVE-LEGACY-20261107.md`.

### Original bytes and explicit revalidation checkpoint (2026-11-07)

At this original-byte checkpoint the campaign verified **48/131**, with **83 missing**,
identically in ordinary and optimized readers (incomplete, exit 2). All previous 43
cases reverify. Five composed predicates cover exact original transfer/inline
representation custody, actual gzip and typed ISO-8859-2 refusal without handoff,
original-preserved extractor omissions, acquisition horizons and three explicit 304
through delayed review, restart and replay. Two owners are reaped; no unsolicited
fetch or renewed claim occurs. Six coherently rehashed controls per mode each
refuse then restore original positives. 73 Python tests per mode pass.

Capture `dade45982` and corrected reader `945a2bf9c` / Orbidocs `e37021ad` remain
separate from the pinned runtime `985964ee83` / normative `2b5ea4fd`. The original
capture runs once; three reader precondition refusals remain preserved. No
production Rust, schema or capability contract changed. Ten-root catalog/dry-run
review records 158 selected files/6264441 bytes, seven exact duplicate-output
candidates 1767461 bytes and zero eligible. Active 48 evidence/authority remains
protected; no retained deletion/move/retirement authorization/execution occurred.

Protected authorship, all-producer window end and old-node cutoff remain separate; this fetch/review case signs or publishes nothing.
Full gates and production remain open; parent statuses are unchanged.
Original-byte checkpoint evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-ORIGINAL-BYTES-20261107.md`.

### Finding origin and adopted monitoring checkpoint (2026-11-07)

The original-input campaign verifies **51/131**, with **80 missing**, identically
in ordinary and optimized readers (incomplete, exit 2). All previous 48 cases
reverify. Three new rows cover all nine canonical finding-class mappings,
non-web Sensorium/mixed material, and collection bound to an adopted configuration
after its real 60-second interval. Thirteen immutable reviews replay across an
actual owner restart, with two web snapshots and four exact custody refs.
Scalar metadata cannot create web, monitoring or model lineage. These synthetic
operator-inline finding classes imply no mail/filesystem/device acquisition or
signed author-class reception. Scheduler is disabled; due execution is explicit.

Collector/reader `bfb0d90b0` / Orbidocs `f2abbe21` remain separate from runtime
`985964ee83` / normative `2b5ea4fd`. Six coherently rehashed controls per mode
refuse, each followed by a restored-original positive; 82 Python tests per mode
pass. The original capture is unchanged and runs once. Six-root catalog/dry-run
review records 138 selected files/4863454 bytes, three duplicate-output candidates
1294585 bytes and zero eligible. Active qualification and authority dependencies
remain protected; no retained deletion/move/retirement authorization/execution.
These numbers are run observations, not contract thresholds.

Full processing/inference provenance, signed v2 absence versus v3 unknown,
author-class reception, mixed authorship holds, clock/load/fault, all-producer
window/cutoff, P082/gossip privacy and full two-backend gates remain open. Parent
statuses and production adoption are unchanged.
Current measured evidence: `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-ORIGIN-MONITORING-20261107.md`.


### PEX-001 scoped carrier qualification, 2026-11-07

The admitted single-relay S010 profile passed independently from case semantics:
real WSS/AD/INAC fixtures cover both directions, missing relay, policy withdrawal
on retry, expiry, wrong role/recipient, restart and lost response. Ordinary native
source/authority/audience actors prove actual domain receipt and exact saved
ciphertext replay. Legacy protected signal/trace refusal regressions also passed.
Only AD retries; no direct/onion downgrade exists. The loopback-only exception is
explicit and is not physical-host or global-observer evidence. Destination scans
cover source-route canaries; the relay legitimately knows its neighboring source.
Bounded raw/JSON/base64/SQLite scans do not inspect encrypted or forensic media.
See `node:docs/evidence/portable-admission/2026-11-07-case-continuity-qualified` and `node:docs/audits/ACCEPTANCE-LLR007-LLR008-PEX001-2026-11-07.md` for source pins and limits.
P015-011 tracks the pre-existing authoring replay retention gap; Memarium remains
the accepted sole-custody design for protected records, not a claim that this gap
has been erased by the PEX transport gate.


### Manual v2 response compatibility in the transitional profile (2026-11-07)

Manual signal-v2 commands under exact-use profiles use separate local readback
v3 and a named response union; historical v1 and reviewed signal-v3 readback v2
retain their contracts. This repairs an observed host response-gate refusal
without changing signed signal bytes or end-window admission. The owning
contract is [P015's manual reply decision](015-nym-certificates-and-renewal-baseline/contextual-whisper-authorship.md#manual-v2-authoring-under-exact-use-profiles-2026-11-07).
Component checks do not close P013-WEB-001/002 or qualify all-producer cutoff.


### Receiver and closed-window checkpoint (2026-11-07)

Node runtime/capture `78911310` and Orbidocs `7a3a3b4f` independently re-execute
7/131 requirements (124 missing), identically with ordinary and optimized readers.
A issue, exact predecessor-bound A2 renew and B issue each publish reviewed v3
through the ordinary SQLite UI. C verifies one source across A/A2; actual A/B
reception produces a threshold and Room proposal after correcting the fixture's
effective exact consumer list. Operator status access is a separate authority
boundary from a supervised module's live channel.

The original R37 parent refuses during post-certificate-expiry S020 polling:
the selected D job is interrupted after 17231 ms against 9999 ms; its refresh
takes 14313 ms. This is not complete contribution-after-expiry qualification.
Separate 21 all-producer v2/v3 end-window refusals and a before-end-adopted,
after-end four-record C read pass native ordinary/optimized inspection. No failed
parent is relabelled, no historical runtime counts are added, and full Gates A/B
and production adoption remain open. A follow-up removes duplicate constructor
recovery in the existing single slot, preserving profile, capacity and media
guards; its native qualification remains open. Exact identities and limits:
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-RECEPTION-WINDOW-20261107.md`.


### Exact-renew readiness checkpoint (2026-11-08)

The runtime056 R38 parent remains refused: A publishes reviewed v3, while A2's
exact renew records busy admission followed by original-request expiry. No
complete C/D or post-certificate-expiry contribution follows. A Python fixture
prerequisite now binds A's actual predecessor and observes fresh S020 status
before preparing A2, without changing a prepared deadline or any owner lease.
All 566 regressions and six focused normal/optimized controls pass; native
qualification of this orchestration change is still open. The independent
runtime789 seven-of-131 subset is not transferred to a new source. Exact scope:
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-RENEW-READINESS-20261108.md`.


### Paused qualification checkpoint (2026-11-08)

R39 independently verifies 9/131 (122 missing) on retained runtime056 and
capture8b07, identically with ordinary/optimized readers. Exact A2 renew,
same-source and independent A/B reception, ordinary UI/receipts, all-producer
window refusals and historical C read pass. The complete post-certificate-expiry
proof correctly refuses: outer S020 success contains no-work and the retained
evaluation is stale. Unchanged public records do not establish that subclaim.
Work is paused at the owner's request; no new window or production adoption.
The original runtime and reader results remain unchanged. Resume basis:
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-RENEW-RECEPTION-20261108.md`.

### Fresh expiry checkpoint (2026-11-12)

The [P084 checkpoint](084-sensorium-web-observation-connector.md#fresh-expiry-checkpoint-2026-11-12) records the exact R47 source/window, independent expiry result and remaining qualification scope.
