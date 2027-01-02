# Orbiplex Whisper

`Orbiplex Whisper` is a Node-attached solution component for privacy-bounded
social-signal exchange and small provenance statements. It prepares rumor-style
signals for publication, preserves their weaker epistemic status, coordinates
thresholded association bootstrap, and may carry bounded `whisper-trace.v1`
assertions without silently escalating either signals or traces into evidence.

`Whisper` does not own transport anonymity. It only declares routing and privacy intent on outgoing artifacts and relies on Node egress to satisfy that intent through whatever outbound privacy capability is available.

For public or federation-scoped signals, `Whisper` may use `Orbiplex Agora` as
the durable public/federated record substrate. Agora carries accepted
`agora-record.v1` envelopes and feeds projections; Whisper still owns the
social-signal semantics, threshold lifecycle, and consent boundary.

Transport qualification on 2026-10-19 is owned by P035-007/009/010, not Whisper:
34 Matrix/five SQLite cases at clean Node `1bc523a6` / Orbidocs `5993f7d0` qualify
confidence-0.5 gossip and the permitted `whisper-signal.v1`, `whisper-trace.v1`
and `whisper-threshold-reached.v1` families, exact author bytes, independent room
history, local-time admission, restart and carrier replay. Both Node and unmodified
Synapse full-PDU gates pass; fresh retrieval from the adopted local retained store
requalifies identically. Evidence:
`node:docs/evidence/matrix-opaque-envelope/2026-10-19-room-recovery-full/README.md`.
This does not qualify all Whisper/issuance flows, elevate signal epistemic status,
prove homeserver federation or imply independent backups/production readiness.

## Certified contextual authorship

The accepted P015 phase-1 profile has a separately qualified 2026-11-04 path:
local Vault nym, recipient-encrypted AD/INAC certification, protected host review/
signing, no-JS UI and contextual signals/thresholds on SQLite and admitted
Synapse. It counts council-admitted participant sources, not nyms or source
nodes. Ordinary confidence0.5 publication, status/expiry/reset, trusted late time,
privacy, restart/replay and full-PDU acceptance are covered by A30/B31 plus six
separate conformance obligations. Exact loose/extracted and fresh primary/
secondary qualification results match. Evidence: `node:docs/evidence/matrix-opaque-envelope/2026-11-04-whisper-authorship/README.md`.

This is a bounded source-specific composition with operator-only payload; it does
not renew the historical node-counting M4 scope. Host/Vault owns keys and signing,
the optional issuer owns policy, AD owns ciphertext delivery, Agora owns immutable
admission facts, and the contextual evaluator owns current eligibility and the
first-emission latch. Matrix time trusts the authenticated admitted homeserver;
PDU signatures/hashes/size are checked in acceptance. Optional stay-ready runtime,
other P015/P081 consumers, rooms/opt-in, Anon, LLR/ADC, federation and global/release
readiness remain outside this qualification. Component status remains partial.

Threshold and association artifacts are public meta-signals, not public gossip.
`whisper-threshold-reached.v1` states that an issuer or projection observed a
policy-defined correlation. `association-room-proposal.v1` states that there is a
redacted/bootstrap-only coordination proposal. Neither artifact is a public social
narrative; promotion to `public-gossip.v1` requires a later, explicit publication
decision.

`public-gossip.v1` is an explicit publication act, not an automatic projection
product. It may be published independently on a public weak-signal path, or after
an opt-in association room decides to make a public statement. An
`association-room-proposal.v1` is therefore a possible precursor to public gossip,
not a prerequisite.

### Participant transport mandate (DOK-11 r1) {#participant-mandate}

For ordinary profile v4, [P015-018 r1](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#selection)
allows an enrolled participant to install a v3 transport grant
under their own custody. The key offer and certification decision
each require explicit approval. A participant may withdraw one reply
invitation without losing the parent. Preserve the applicant's pending
work across a lock or lost response. Withdrawal binds the
exact parent digest. Ending retries at the proved horizon leaves
unconfirmed withdrawals visible as such. Require verified P076-053
support before real export and registration. Verify both private
replies and the certificate separately. This route remains unqualified.

### Proposed Alpha boundary for protected reports {#protected-reporting}

Follow [P013-REPORT-001](../../40-proposals/013-whisper-social-signal-exchange.md#protected-reporting).
Leave private reporting and help with the protected intake owner, including
the independent route for a complaint about the operator. A report creates
no Whisper artifact, nym deposit or source. When retaliation is a risk,
[S010-002-REPORT](../010-anon/010-anon.md#privacy-integration-tracker)
requires anonymous transport and refuses any downgrade.

Only a separately consented public act by the steward enters the normal
P112 publication path. Bind consent to the reviewed redaction and audience.
Recheck the steward's eligibility at publication. Count the admitted source
once across relays and retries. Natural certificate expiry prevents new use
of that certificate. Reuse P015 status through epoch end to remove a revoked
source from current counts without rewriting historical receipts.

### Proposed standing author after Alpha

For [P112-018 NP09](../../40-proposals/112-nymosium/persona-proof-feasibility.md#inference)
test whether eligibility can resolve the sole reporter to a standing
key using only its view and public records. Reject that configuration
before use. Keep the existing disclosure condition and draft private.

For [P112-017 profile H on r2, draft 1](../../40-proposals/112-nymosium/persona-privacy-baseline.md#h-profile)
compare `H` with `r2` and `H+hold` with `r2+hold` separately. Repeat
[NP09](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#vectors)
with the same public reports and swapped applicants. In both hidden-use
runs eligibility receives no outcome after qualification. Check the
current five-minute status round locally for fresh and cached grants.
Defer when current evidence is missing or stale.

In NP08 let both grants expire with the author offline. In both H
profiles I2 preserves live weight in W1 and W2. I3 excludes both
sources privately at [each decision using their weight](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#influence-consumers)
by the required cut, within 15 minutes. Keep control topic Z unchanged.
Publish no per-source I3 update or correction. Check the posting bar
independently at the producer and Agora.

P112-027 keeps [r1 inference controls](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#execution).
Exercise the following mechanisms only where r2 reuses them.
Check both exclusions only in the synthetic reference, even if a
threshold stays met. Run independent [boundary tests](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#boundaries)
at 299, 300, 301, 899, 900 and 901 seconds. These probes cannot
authorize a live schedule. A missing required round defers new
decisions even before the deadline. At two independent readers apply
[P013-ADC-012](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#private-counting-tests)
to released material. Verify that the proof covered the required
cut at commit. A timely first hand-over can precede
later delivery. Never recount on receipt.
Silence alone cannot establish exclusion. Neither a per-source
lookup nor an update to a public slot is part of that proof.
Repeat at both readers for
[the signed coordination pair](#private-coordination) using its
own evidence. Verify a pre-I3 decision received more than 900 seconds
after I3 as history. No reader receives a live threshold bit or a list of
withdrawn sources. Existing v1 behavior stays unchanged.

Under [P112-020](../../40-proposals/112-nymosium/nym-personas-and-operation-proofs.md#counting)
keep the source scoped to the verified matter and epoch even when
the author explicitly reuses a public nym. Check grants for each act
and recheck source status before counting. NP03 and NP08 preserve
disclosure conditions and distinguish a posting bar from removal of
active influence. Test two distinct personas in quiet matters of one
topic. In the public-status control compare rounds before withdrawal,
at its deadline and after correction. Record how timing can link both
histories even when changes are grouped. Preserve the withdrawal
deadline and the existing fresh-key profile.

## Purpose

The component is responsible for the solution-level execution path of:
- rumor intake and local preparation,
- redaction, paraphrase, and idiolect flattening with user approval,
- publication of bounded `whisper-signal` artifacts,
- reception of interest signals,
- threshold recognition,
- and bootstrap of opt-in association rooms.

## Scope

This document defines solution-level responsibilities of the Whisper component.

It does not define:
- concrete module layout in an implementation repository,
- the implementation of transport privacy or onion-like relay,
- final evidentiary case management,
- automatic human enrollment into shared rooms,
- semantic duplicate detection for rumors in v1.

## Post-MVP Extensions

### Artifact Trace Statements

Related schema:
- `whisper-trace.v1`

Whisper trace statements provide a low-cost way to disclose that an artifact was
created, handed to a transport, received, or held. They are signed assertions by
the envelope author, not receipts, attestations, proof of possession, or proof
that the artifact content is true.

The default form contains only SHA-256, byte length, and optional content type or
schema. Digest-only disclosure reduces transferred data but is not anonymous:
predictable content may still be guessed or correlated by digest. Full inline
bytes are allowed only under `digest-and-content`, with an explicit
sender-host-validated `consent/ref`, a hard 32 KiB wire cap, and exact digest and
length verification. The full trace JSON is capped at 128 KiB and the explicit
extension namespace at 8 KiB before signing or admission. The referenced decision must bind the digest, scope,
subject/authority, and validity window; a reference string alone grants no
authority. The ref is sender-local audit linkage, not a network-visible consent
proof, and should not expose a participant id. A trace may reference
`execution-receipt.v1`, an AD delivery fact, or another attestation through
`evidence/refs`; those artifacts remain the evidence authorities.

Trace authoring uses the ordinary signed envelope and existing carriers:

- public or federated traces use `record/kind = "whisper-trace"` and
  `content/schema = "whisper-trace.v1"` under
  `ai.orbiplex.whisper-traces/<trace-kind>`;
- private/direct traces use Artifact Delivery and INAC;
- trace records are excluded from Whisper similarity, threshold, and association
  projections.

Status: `implemented`. The canonical schemas and fixtures, Node schema gate,
transport-independent integrity validation, exact sender-host consent
resolution, authoring and inspection surfaces, metadata-only local read model,
and public Agora plus private AD/INAC carrier smoke are implemented. Trace
publish retries use an atomic idempotency reservation: an active request returns
conflict, a completed request replays its result, and only a failed request may
be reserved again. The local read model applies a 30-day default retention
sweep at startup and on writes; inline content is never retained there.

## Must Implement

### Rumor Intake and Publication

Based on:
- `doc/project/20-memos/orbiplex-whisper.md`
- `doc/project/30-stories/story-005-whisper-rumor-intake.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`

Related schemas:
- `whisper-signal.v1`

Responsibilities:
- capture rumor-style input without flattening it into evidence,
- run bounded local redaction and idiolect-reduction workflows,
- require user approval before publication,
- implement the bounded intake/redaction path as a separately supervised Rust
  middleware package, with its own operator UI surface and without folding raw
  private intake into Agora or the daemon trusted core,
- store raw user input and intermediate redaction drafts only in local/private
  Memarium state before publication, under explicit retention and quarantine
  policy,
- persist private intake stages as sealed `personal` Memarium facts through host
  capabilities rather than by embedding cryptography in `whisper-intake`; the
  stable fact/artifact kinds are `whisper-intake.raw-private.v1`,
  `whisper-intake.redaction-draft.v1`, `whisper-intake.quarantine.v1`, and
  `whisper-intake.candidate-ready.v1`, with idempotency keys derived from
  `intake_id + stage`,
- allow the redaction/sanitization step to be supplied by another configured
  middleware package, so deterministic fixtures, JSON-e/Sensorium actions, and
  future Inquirium-backed model-assisted redaction can share the same downstream
  contract,
- expose model-assisted redaction through a narrow capability boundary,
  preferably `whisper.redaction.prepare`, where the provider returns a local
  redaction draft and never publishes to Agora or marks a candidate approved,
- allow `whisper.redaction.prepare` to be implemented by JSON-e Flow backed by a
  bounded Sensorium OS action, so the first implementation can run a
  deterministic script or local model command while preserving a future path to
  stronger Inquirium/model-runtime providers,
- emit `whisper-signal` artifacts with explicit epistemic class, node-scoped
  routing, nym-authored pseudonymous participation, envelope-level
  `author/nym-proof`, and routing/privacy intent,
- for Agora M4, publish `whisper-signal.v1` directly as the public/federated
  payload, with envelope authorship by `nym:did:key:...` and with nym proof
  attached at the envelope/policy boundary using an inline-first proof with
  optional refs for longer lineage or reputation history,
- keep private-correlation and direct-only whispers off public Agora topics,
- publish only sanitized public/federated signals through Agora when disclosure
  policy allows that surface.

Status:
- `done` for Agora M4. The shared `whisper-core` implementation boundary now
  owns Agora-independent public/private posture parsing, public Agora disclosure
  denial for `private-correlation` and direct-only signals, and deterministic M4
  threshold/proposal id derivation. Agora consumes that core at ingress/signing
  and in replay-fed projections. The Node workspace now also has the first
  bounded supervised `whisper-intake` Rust middleware seed: it owns local-private
  intake, redaction drafts, quarantine/retention metadata, a server-owned UI
  surface, optional supervised middleware auth-token enforcement for non-health
  routes, and a publishable-candidate guard that reuses `whisper-core`. The
  private persistence boundary is now closed at the middleware level: private
  stages are sealed through host `sealer.seal`, written as `personal` Memarium
  facts through `memarium.write`, tracked with local sync status/error state,
  and retried through an operator action. The Node workspace also ships
  `whisper-intake` as an opt-in bundled supervised middleware package so
  Story-005 profiles can enable it without manual binary wiring.
  M4 intentionally stops at a deterministic local provider boundary: JSON-e Flow
  can route `whisper.redaction.prepare` into Sensorium OS, and Sensorium OS can
  run the local fixture or a locally configured model command. The post-M4
  productization slice adds the host-owned provider-policy shape for
  Inquirium/model-runtime providers and a secretless local Inquirium simulator
  acceptance bridge. Production remote model deployments remain an operator
  configuration and runtime concern.

Model-assisted redaction/paraphrase now has a stable host-capability boundary.
The first concrete M4 provider path is deliberately configuration-driven and
local-only: JSON-e Flow calls `sensorium.directive.invoke`, and Sensorium OS runs
a bounded deterministic `whisper.redaction.prepare` action that returns a draft
for human review. The target contract is:

```text
whisper-intake
  -> host capability whisper.redaction.prepare
  -> configured provider
  -> redaction draft
  -> operator approval
  -> publishable candidate
```

The provider may be JSON-e Flow plus `sensorium.directive.invoke`, where
[Sensorium](../030-sensorium/030-sensorium.md) OS invokes a finite,
timeout-governed script or local model command. This keeps redaction algorithm
choice outside the daemon and Agora. `whisper-core` still validates the final
candidate posture, so a provider cannot bypass the `private-correlation` or
direct-only guards.

The boundary uses `whisper-redaction-prepare-request.v1` and
`whisper-redaction-prepare-response.v1`. In the M4 implementation,
`whisper-intake` sends raw private material by value over the loopback
host-capability call, validates the provider response, persists the returned
draft locally, and leaves publication blocked until explicit operator approval.
`raw/private-material` intentionally accepts any JSON value while the
redaction-preparation contract is still settling across deterministic fixtures,
JSON-e Flow, Sensorium OS actions, and future Inquirium-backed model-assisted
providers. Once the stable provider interface is proven, the field should be narrowed to
`object|string`; scalar, array, and `null` payloads are compatibility slack, not
the intended long-term shape.
When model-assisted preparation is explicitly enabled, missing
`whisper.redaction.prepare` support should fail closed through readiness rather
than presenting a misleading prepare button.

Post-M4 productization is tracked in
`doc/project/60-solutions/011-whisper/011-whisper-impl.md`. The closed
productization slice keeps Whisper's domain contract separate from model
adapters: callers still ask for `whisper.redaction.prepare`, while host policy
selects local deterministic, local model, supervised HTTP model-adapter, or
external model-adapter providers. Inquirium/model-runtime provider calls are
authorized by host-owned `runtime/ref` or profile policy and must not accept a
caller-supplied raw model name as an override. The remaining productization
tracker lives with the Whisper implementation note rather than in a workspace
root draft file.

### Interest and Threshold Coordination

Based on:
- `doc/project/20-memos/orbiplex-whisper.md`
- `doc/project/30-stories/story-005-whisper-rumor-intake.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`

Related schemas:
- `whisper-interest.v1`
- `whisper-threshold-reached.v1`
- `association-room-proposal.v1`

Responsibilities:
- register local relevance without premature disclosure,
- recognize threshold crossings under policy,
- implement the M4 smoke rule as data: at least two distinct eligible nodes,
  same `topic/class`, same deterministic `signal/similarity-key`, and a bounded
  time window,
- derive deterministic bootstrap sets,
- publish `association-room-proposal.v1` as an Agora record on a public/federated
  proposal topic with redacted/bootstrap-only content,
- emit deterministic `whisper-threshold-reached.v1` and
  `association-room-proposal.v1` derived Agora records as
  projection-authority-signed,
  issuer-scoped meta-signal claims when policy allows automatic low-impact
  derived publication,
- prevent derived-record loops with deterministic derived ids,
  source-record-kind exclusion, and derivation refs,
- preserve opt-in enrollment and never create automatic human enrollment,
- expose enough projection state for the Story-005 three-node smoke: node A and
  node B publish similar signals, node C runs Agora, and threshold/proposal state
  is rebuilt from accepted public records,
- keep threshold/proposal artifacts semantically below `public-gossip.v1`: they
  may be replayed, disputed, moderated, weighted by reputation, or ignored by
  local policy, but they do not publish the underlying story.

Status:
- `done` for Agora M4. Node's Agora projection store can project public
  `whisper-signal.v1` records, derive deterministic threshold state for two
  distinct source nodes in the same `topic/class` + `signal/similarity-key`
  group, create association-room proposal projection state, and expose derived
  threshold/proposal drafts for projection-authority signing. Agora service can
  sign and ingest those derived records when a host signer is available.
  Direct and daemon-hosted Story-005 smoke coverage proves the same path with a
  real daemon HostSigner.

#### Private coordination in H after Alpha {#private-coordination}

**[P112-025 r2](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#action-review)
was frozen for design on 2026-12-31.**
S011 is to supply three independent references for the
[P112-027 finite model](../../40-proposals/112-nymosium/hidden-use-finite-experiment.md#references).
Review independent release first with P015-017 and P035-023.
Keep the model separate from [P112-029 measurements](../../40-proposals/112-nymosium/hidden-use-protected-experiment.md#acceptance)
and voluntary behavior. On 2027-01-01 the [trial plan](../../40-proposals/112-nymosium/hidden-use-protected-experiment.md#decision),
the [P104-033 review plan](../../40-proposals/104-post-quantum-cryptographic-migration/hidden-use-candidate-review.md#decision)
and their shared manifest were frozen for design at revision 1.
Preflight covers only the named synthetic trial.
None of these functions is available in Alpha.

- [P013-COORD-003](../../40-proposals/013-whisper-social-signal-exchange.md#h-invitation)
  can offer a discussion of an independently known topic, even
  with no reports. Offer only the permission for the preassigned
  purpose. Decide once per matter. Show invitees the
  fixed public policy link with both rates. Keep other meetings
  on the ordinary calendar. Never derive recipients from reports
  or assert a crossing.
- [P013-ADC-013](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#review-reminder)
  can privately prompt the author to review a draft. Require an
  explicit opt-in per contributing original, off by default.
  Show policy minimum N, effective minimum N + 1 and P015's
  one-source rule. Size K against all audience entitlements
  before intake, including people with no drafts.
  One draw applies to all valid requests. A consenting author's
  own source can count. Cover all K places even on cancellation
  or silence. Check current entitlement and cancellation order
  at each retrieval, including retries. Ignore expired prompts.
  Publication requires a separate author act.
- [P013-ADC-014](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#independent-release)
  requires publication of the scheduled issue under public terms
  predating the case, plus confirmation or explicit advance
  authorization for exact release. The contents, draw and
  source count cannot trigger it. The [case authority](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#e-order)
  orders this act without counting. Review the [author's approval](../../40-proposals/015-nym-certificates-and-renewal-baseline/independent-release-authority.md#opening)
  and the [executor's later evidence binding](../../40-proposals/035-agora-topic-addressed-record-relay/independent-release-verification.md#evidence)
  separately. An expired preparation cannot authorize a later act.
  A completed condition still requires current authority and
  available custody at commitment.

Follow the [route assignments](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#action-map).
Apply [MS01–MS07](../../40-proposals/112-nymosium/private-threshold-counting.md#suggestion-tests)
only to suggestions. MS02 and request probes apply only to reminders.
Separate booking, execution and delivery.
Account for a committed action and silence identically. Check
restore after erasure, both groups and the independent timing
and response comparisons.
In [HA01–HA08](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#action-tests)
check I3 inside the private decision for the first two paths.
Neither a message nor silence proves how many sources qualified.
Check independent release at two readers against the accepted
evidence. Reject automatic selection by a private signal even
when the bulletin is genuine. A read or a retry must never
reopen a choice.

Only a correction covered by the cut can restore weight.
An empty set of requesters still requires a decision and cover.
Test an operator alone and again with authorized audience access.
Check current cancellation evidence after settlement. In the
fixture block delivery of prompts from 1200 and invitations
from 43500. Compare useful responses per group, per eligible
recipient and per delivery at matched expected volume.
Loss of the witness after settlement can suppress every pending
prompt while covered batches still arrive. Measure these delivery
losses separately. For [release utility](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#release-utility)
compare advance authorization with default confirmation, both
with the author offline and with timely confirmation.

**Revision 1 control.** For [P013-COORD-001](../../40-proposals/013-whisper-social-signal-exchange.md#private-coordination)
test the [P112-025 coordination fixture](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#coordination-fixture)
in a synthetic model only. In that model a pair is committed
only after a verified positive check and the P015 commit fence.
Show the historical result, for example "The threshold was met
when this room was proposed." Offer a separate opt-in. Show no
count, contributing records, current support badge or list of people
to invite. Derive no bootstrap roster from the hidden sources.

For [P013-COORD-002 r1](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#coordination-participation)
use the closed roster. Without ADC default to separate control of
cases and projection in H. Preserve ADC counting authority over
its cases. Test what a case owner or reader can infer from final
silence even without private projection results. Include the
highest joint consent rate permitted for each view.

The case owner orders signed choices for each original outside
audience status. The reference allows two opt-ins per scoped source
and epoch. Refuse a redundant opt-in locally without charge.
An exact retry spends nothing. Reserve withdrawal and replay
capacity per original. Verify the signature and scope separately
before charging that reserve. Withdrawal needs neither a unit nor
a matching predecessor. Its signed deadline must equal the earlier
of the committed case end and epoch end. Refresh under unchanged
terms preserves consent. Changing terms requires phase closure
and fresh consent in a new epoch.

Count only permission held continuously from cut through evaluation.
Verify all changes through acceptance. Losing a pinned representative
or its permission stops the pair. Any effective audience-visible
retraction in scope between evaluation and acceptance also stops
it, even for an uncounted report. A new report or pending opt-in
alone leaves the basis intact.
A later withdrawal preserves accepted history.
Neither direction requires a new nym use or changes ADC consent.

Follow the [implementation tracker](011-whisper-impl.md#private-coordination)
for recovery, partial delivery and the separate local view. A later
I3 cannot rewrite an emitted pair. Keep any action that needs live
support unavailable without its own fresh authorization. This is a
control model. Even an authorized pair can reveal a private
choice. The [frozen decision](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#design-review)
rejects every H layout enabling either r1 purpose.
Keep both disabled. The qualified paths above remain unchanged.

<a id="planned-assessment-exposure-in-curation"></a>

### Local Assessment Exposure in Curation

The [P013 profile and tracker](../../40-proposals/013-whisper-social-signal-exchange.md#assessment-exposure-profile)
bind rumor judgments to [P026's shared gate](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#6-assessment-exposure-and-sealed-rounds).
P013-AE-001 is `partial`; P013-AE-002 remains planned, separate from implemented
Whisper M4. The [P026 local checkpoint](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#local-pilot-evidence-checkpoint-2026-10-24)
qualifies withholding and later rendering of rumor-shaped credibility/rejection
extension fields through the shared view on a generic open resource reference.
That evidence does not introduce a standalone rumor-overlay admission schema or
qualify the complete real Whisper curation, propagation and attention workflow.
Reuse opinion identity/overlay validation and the Agora host's viewer projection;
do not add a Whisper-specific blind-vote store or hide ratings only in UI. The [review checkpoint](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#local-pilot-review-evidence-checkpoint-2026-10-24) requalifies the common local view and preserves the complete Whisper workflow exclusion.
Peer credibility, rationales, counts and popularity ordering remain withheld
consistently across curation, Agent, search and S039 attention surfaces.

Presentation policy never disables propagation controls, spam suppression or
urgent protective evidence. Rumor arrival counts are not assessment counts.
Optional sealed rounds reuse signed closure/outcomes but do not delay rumor
delivery awaiting quorum. Local hiding makes no claim about other relays or
the independence of a curation verdict. Use the shared negative/replay matrix
and Story-005/Agora fixtures, not a new transport or acceptance framework.

### Projection Authority for Threshold and Proposal Claims

Whisper source records are authored by their nym or other admitted source
identity. Threshold and association-room proposal records are different: they are
derived meta-signals and must be signed by a projection authority.

For M4, that projection authority can be the local projection node or a
short-lived delegated projection key. The signature means "this authority applied
this deterministic Whisper projection rule to these source records"; it does not
mean that the community has accepted the underlying story as public truth.

The same contract should admit stronger future authority without changing the
Whisper schemas. A static committee or reputation-selected committee can provide
selection and quorum proofs beside the derived record, and local policy can
decide whether a single authority, a community-trusted quorum, or a stricter
authority class is required for a given UI or moderation consequence.

## Proposed public rumor copies

[P013](../../40-proposals/013-whisper-social-signal-exchange.md#f2f-whisper)
keeps recipient-bound private delivery separate. For F2F08 and F2F10
check disclosure before the offer and reuse contextual counting after
admission. Receiving another copy never restores withdrawn influence.

For F2F01 supply the required egress classification before adding INAC
targets to an Agora plan. A route change alone cannot supply it.
Use the [classification control](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#plans)
with the existing unclassified relay request, then the authorized
producer classification. Confirm the former stops before a peer offer.
Keep a destination-bound journal separate in both runs.
Use an ordinary released public signal for the positive case.
Keep reserved `whisper-release` submissions on their ADC path.
In F2F10 reject relabeling one as an ordinary direct copy.
For [F2F08](../../40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#acceptance)
require distinct authority for forwarding to the new audience. Charge
the forwarding contact. The author and source count stay unchanged.
In F2F09 use a separate [public rumor allowance](../../40-proposals/040-custodial-redelivery-and-tombstones.md#f2f-limits).
Rotating a local copy cannot undo a withdrawal, reset source counting
or consume the private signal budget.

## May Implement

### Aggregate Topic Notices

Based on:
- `doc/project/20-memos/orbiplex-whisper.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`

Related schemas:
- `whisper-threshold-reached.v1`

Responsibilities:
- emit coarse aggregate notices after threshold crossing,
- keep those notices weaker than case disclosure,
- separate aggregate discovery hints from raw rumor exchange.

Status:
- `optional`

### Dormant-Fact Resonance

Based on:
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/30-stories/story-014-dormant-contest-entry.md`

Responsibilities:
- resolve the versioned JSON decorrelation vocabulary (factory source plus
  local P091 layers) and validate `topic/class` against it;
- derive an epoch pull plan with decoys and pull complete coarse buckets;
- project fact–rumor link decisions and a local "My rumors" view;
- author related rumors that join an existing rumor context;
- hand confirmed contexts to association rooms with explicit sharing controls.

The feature owner and grouping task live in
[P013 dormant-fact resonance](../../40-proposals/013-whisper-social-signal-exchange.md#dormant-fact-resonance-2026-10-27).

Gate A qualified the vocabulary and the author-approved descriptor with
independent configurations, holder verification and epoch-pin replay.
Gate B qualified same-window related authoring and manual private proposals
on SQLite and one stock Synapse homeserver. Scheduled pulling and notice-only
authoring have separate gates.
`node:docs/evidence/whisper-contextual-grouping/2026-11-29-gate-a/README.md`
and `node:docs/evidence/whisper-contextual-grouping/2026-11-30-gate-b/README.md`.

Status:
- `partial`

### Author Disclosure Conditions

**DOK-01 · Design frozen, r1.** [P015-012](../../40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#consumers)
requires a fresh relation target in the new epoch. Preserve the
original evidence and consent of a continuing case. Count with
one inventory and fresh status. Verify the grant at admission.
A later stop on submissions alone leaves admitted weight intact.
[P013-ADC-015](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#epoch-counting)
requires proof of at most one effective source per holder in the
new family. Count the whole set of distinct effective sources.
Require N + 1 in every epoch, including the original epoch.
At least N must then come from others. If the author contributes
nothing, all N + 1 must come from others. Explain the possible
delay before consent.
Keep counting and release audiences separate. Preserve legacy
rules, including the limits of exact exclusion after reset.
Qualify EC05–08 separately.

**DOK-09 · Candidate.** In [P015-022](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-publication.md#ownership)
the host verifies the same owner evidence at selection,
applicant projection and authorship readback. The certificate
covers publication, correction and retraction for one signal
scope. Check authority, review, consent and signature for each
act separately. Keep the approved origin private through AD.
Display admission per relay, then assess current weight
independently. The older participant receipt and operator
paths retain their existing rights.

**DOK-05 · Candidate.** [P015-019](../../40-proposals/015-nym-certificates-and-renewal-baseline/status-and-epoch-closure.md#standing)
keeps a rejected retraction outside the inventory. Loss of an
already admitted binding suspends the dependent count until
repair. Display an unavailable result separately from zero.
Check both paths under SC04 and the historical limit under SC06.
A clear map cannot tell a reader whether a holder asked for
withdrawal. A lost pending request alone cannot explain a
missing final. SC07 checks the resulting inference. A missing
final gives no reason. Check continuing restrictions
in the new epoch independently of closure of the old one.

In the [r4 candidate](../../40-proposals/112-nymosium/alpha-baseline.md#r4-tests)
repeat SC07 with a delayed final and a local outage. Do not
derive a count, grounds or a quota from either. In IQ02 enrollment
without a continuous total waits until at least the next opening,
including the first enrollment, a return after a gap and loss
of state. An uninterrupted change preserves the balance and work
count. In NR11 an office without a current grant cut
cannot issue under the previous profile. Under proposed P076-048 r2,
an [empty epoch](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests)
can delay new tickets even during uninterrupted service. Both
offices wait for a current cut covering the signed skip and the
next grant. Both must verify the [selected pack file](../../40-proposals/105-swarm-genesis-founding-ceremony.md#nymosium-file).
Before activation compare the raw digest across the offices,
issuer fronts, grant authority and registry designated by the
incoming file. Each site signs for all its duties with one
dedicated key. It may attest one file before reconciliation and
one after. On first startup and restore verify every r2 step
after Genesis, even without local activation. An ordinary node
may check the chain offline. Offices and designated sites still
need current evidence. A full first set survives reconciliation
on the same file. Report isolated rival signatures. A complete
comparison or proved acceptance of another file halts the chain.
If one site is lost before signing, that position's predecessor
Guardians can complete the historical link by ordinary quorum
with all other sites' statements. That file stays inactive.
The successor must replace the lost site. Losing two of four
sites can halt succession permanently.
Eligibility keeps the registry with a separate key and no
control over grant signing. Where this separation
cannot hold, require an independent operator. The issuer keeps
its own copy and reports every mismatch. A lost reply leaves an
independently confirmed grant in force within its term. A late
conflicting signature suspends even without confirmation. An
unresolved stop holds back cuts even after command closure.
On registry loss no new decision can commit. A fresh cut may
cover an unchanged order only with proof of continuous exclusive
control, complete history and no pending command or stop.
If the signer misses a cut while resolving an earlier command,
wait for the next current cut covering the required decisions.
Keep withdrawal and protected reporting available.
Exercise IQ03 and IQ07 separately at the offices. No private
totals reach the counter or readers.

Based on:
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/30-stories/story-014-dormant-contest-entry.md`

Responsibilities:
- verify nym-signed embargo manifests and their protected-signal/admission
  bindings; recipients verify the public package without protected text;
- derive similarity keys from author-approved correlation descriptors under
  versioned grouping rules;
- keep protected material within the correlation scope under custody
  obligations;
- count distinct contextual sources per epoch and attest the result;
- release pre-redacted payloads after a release commit accepted by the case
  authority and, by default, the author's confirmation, at most once per
  concrete consented audience descriptor, independently of delivery routes;
- keep disclosure conditions separate from coordination thresholds.

The design and tracker live in
[P013 author disclosure conditions](../../40-proposals/013-whisper-social-signal-exchange/author-disclosure-conditions.md#author-disclosure-conditions).

Status:
- `partial`

### Cooperative Interest Masking

Based on:
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/60-solutions/023-artifact-delivery/023-artifact-delivery.md`

Responsibilities:
- keep one origin-tagged pull plan whose `need`, `decoy` and `cover` entries
  share one executor and one timing rule;
- send and accept bounded, motive-free cover requests through private Artifact
  Delivery under the minimal-trace profile;
- keep cover out of interest profiles, personal memory and source counts;
- support the measured comparison with independent decoys.

The design and tracker live in
[P013 cooperative interest masking](../../40-proposals/013-whisper-social-signal-exchange/cooperative-interest-masking.md#cooperative-interest-masking).

Status:
- `future`

### Historical Authorship of Long-Lived Rumors

Based on:
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/40-proposals/041-agora-ingest-attestation.md`
- `doc/project/40-proposals/035-agora-topic-addressed-record-relay.md`

Responsibilities:
- keep certificate validity, retention, counting horizon and consent validity
  as separate periods;
- store portable admission receipts beside envelope bytes and verify
  historical authorship separately from current status;
- re-contact the author of an old rumor that meets a twin, instead of counting
  the old rumor again;
- keep one continuity key per case, ordered case events and a fresh case
  status, and support case-bound succession of a later nym, delivered only to
  the chosen audience.

The design and tracker live in
[P013 long-lived rumors](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#long-lived-rumors-and-historical-authorship).

The [private-case execution profile](../../40-proposals/013-whisper-social-signal-exchange/private-case-continuity.md)
separates private exchange Gate A from ordinary-v1 SQLite/Synapse continuity Gate B.
The bounded actual two-endpoint direct Gate A is now independently qualified:
production P037 offers, Memarium protected-signal custody, exact pending case
inbox before separately adopted S020 processing, refusal/fault/restart controls
and selected access-class privacy. Loose, extracted and fresh both-store results
agree. Evidence: `node:docs/evidence/private-case-continuity/2026-11-08-direct-gate-a/README.md`.
The [independent LLR-012 campaign](../../40-proposals/013-whisper-social-signal-exchange/private-case-continuity.md#llr-012-independent-gate-b-campaign)
closes Gate B and LLR-008 for ordinary-v1 private full-record SQLite and one
stock Synapse homeserver. Its clean capture, both backend controls, fresh live
SSE, named conformance and retention basis are recorded in
`node:docs/evidence/private-case-continuity/2026-11-15-independent-gate-b/README.md`.
The original bounded subset and its scope correction remain historical; they do
not supply missing witnesses for the independent campaign.
Synthetic-v2 Gate A credentials retain their separate historical scope.
Production v2 issuance, detached ordinary anchors and LLR-009/010/011 remain separate.
Memarium remains the protected-record owner; the case service owns ordered
results, and AD owns transport retry. Minimal AD traces exclude payload/domain
links; authorized receiver-local INAC transport metadata remains visible.
S023-002 scheduled/physical purge is separate. Current remaining composition is
indexed in `node:docs/integration/whisper-private-case-continuity.md`.

The portable receipt format and authenticated admission claim are owned by
[P035-019](../../40-proposals/035-agora-topic-addressed-record-relay.md#portable-admission-receipts-2026-10-27),
not by a second Whisper receipt implementation. The unchanged aggregate-only
promotion rule is in [implementation Layer 7](011-whisper-impl.md#layer-7-threshold-detection-and-durable-promotion).

[P013-LLR-009](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#portable-case-succession-verification)
qualifies bounded portable succession verification through those P015/P035 owners.
The formal macOS result distinguishes independent proof from operator-enabled
attestation. See `node:docs/evidence/private-case-continuity/2026-11-22-llr009-portable-succession/README.md`.
It keeps historical anchor proof, authentic succession and current case authority
separate, with zero-fetch acceptance and no disclosure of a private anchor merely
to complete a package. It applies P032's cross-artifact verification rule;
P076 is one qualified consumer example, not the owner of the Whisper profile.
The [family matrix](../../40-proposals/013-whisper-social-signal-exchange.md#portable-verification-profiles)
also covers signals, notices, embargo proofs and case control without adding
signatures to CIM's intentionally session-authenticated cover requests.

The 2026-11-23 campaign qualified source consent and the exact auxiliary
issuance child, installed private author readback and counting, and release
execution on SQLite and one stock Synapse homeserver.
See `node:docs/evidence/private-case-continuity/2026-11-23-adc-release-closeout/README.md` for the combined runtime and custody scope.

Status:
- `future`

### Shared Implementation Boundaries

The planned continuations share mechanisms according to
[P013's reuse dispositions](../../40-proposals/013-whisper-social-signal-exchange.md#implementation-reuse):
one epoch pull executor, one contextual contribution evaluator with separate
coordination/disclosure policies, one ordered case owner, and P015/P035 proof
verification. AD retains delivery and retry ownership. The recommendations also
identify small head-comparison and prepared-output reuse boundaries without
merging issuer custody, case authority or transport status. These are design
constraints for the existing trackers, not additional implemented capabilities.

In the DFR-002a design the manual port and future scheduled pulls share one
executor. DFR owns attempt reservations, bounded staging and an atomic receipt
marker per snapshot. Agora owns enumeration and coverage. Pulling neither
renews retention nor imports records into Memarium.

The [P035 local qualification](../../40-proposals/035-agora-topic-addressed-record-relay.md#local-qualification-2026-12-26) covers F1.
F2 passed a rehearsal with test credentials. DFR-002a remains open for
the production P104-013 signer and a new end-to-end campaign.

## Out of Scope

- transport-layer anonymity and relay topology
- final governance or adjudication
- automatic exposure of identities to one another
- hard semantic duplicate suppression in v1
- using Agora for private/direct or `private-correlation` whisper bodies

## Consumes

- `whisper-signal.v1`
- `whisper-interest.v1`

## Produces

- `whisper-signal.v1`
- `whisper-interest.v1`
- `whisper-threshold-reached.v1`
- `association-room-proposal.v1`

## Related Capability Data

- [Structured capability catalogue](011-whisper-caps.edn)

## Notes

Whisper intake/redaction is implemented as a supervised `channel_json` middleware
service with a separately owned intake/trace/operator HTTP surface. Shared, transport-independent
semantics belong in `whisper-core`; Agora remains the public/federated record
substrate, and the daemon remains the host/supervisor and capability boundary.

The private persistence boundary is:

```text
whisper-intake
  -> host capability sealer.seal
  -> host capability memarium.write(space = personal)
```

`whisper-intake` should authenticate to the host capability API with the
host-provided capability token and identify itself as `whisper-intake`, so the
daemon can apply the runtime component context. Missing `sealer.seal` or
`memarium-space-access` grants for `memarium/write` on `personal` should surface
in the local readiness gate. Runtime sync is automatic best-effort, but the UI
must provide a manual retry action for operators.

The redaction preparation boundary is:

```text
whisper-intake
  -> host capability whisper.redaction.prepare
  -> configured provider
  -> whisper-redaction-prepare-response.v1
  -> local redaction draft
```

The provider is not a publication authority. It may return `draft-ready`,
`needs-human-review`, `unsafe-output`, `policy-denied`, `model-unavailable`,
`retryable-timeout`, or `failed`; only the first two statuses may carry a draft,
and even then the operator approval transition remains separate.

P090-006e adds opt-in `middleware-observed-result.v1` carriage around this
unchanged response. The host-owned sidecar binds exact bytes; the intake stores
the private result and draft atomically and verifies retained readback. Missing
ancestry remains unknown, including deterministic transformations of arbitrary
Sensorium input. This partial checkpoint does not grant publication authority
or claim the lifecycle complete. Private sync now seals the exact retained
wrapper under a separate descriptor-addressed idempotency key; it does not
rerun redaction. Manual draft writes clear the source association, including
identical-byte writes. Full Memarium transport/recovery qualification and
deferred/terminal recovery remain in the P090 tracker.
The request schema currently leaves `raw/private-material` deliberately broad so
early providers can pass structured intake envelopes, raw strings, or fixture
values through the same loopback-only boundary. The intended stable contract is
to narrow that field to `object|string` after provider behavior and tests have
converged.

When `Monus` is present, Whisper should treat it as an upstream local draft
preparation module rather than as a peer publication authority. Monus may prepare
candidate concern drafts, but Whisper and the host still own the bounded outgoing
publication path.

`whisper-core` now carries production-shaped policy primitives for source class,
routing failure mode, relay evidence, forwarding budget, privacy downgrade
decisions, correlation policy explanations, association-room proposal lifecycle,
and public-gossip promotion. These are data contracts and pure decision helpers;
concrete UI affordances and real relay execution belong in later runtime/product
layers that consume the same data rather than changing Whisper's core semantics.

### Reviewed Harvester v3 continuation (2026-11-05)

P013-WEB and P078 common review own the approved minimized origin and exact
material inventory. Protected preview/sign v2 resolve an immutable current
review; callers cannot replace text, topic, polarity, origin or custody. AD owns
the finite claims and atomic preview-bound holds. First local publication checks
current review, bytes, generations and holds independently of signature creation.

The v3 receiver law covers every existing author class. New reviewed Harvester
production is derived-local; other producers remain v2 pending the named origin
migration follow-up. The epoch-aligned transitional profile stops new operations
for every producer at its end. Fixture qualification may close this milestone
without production adoption; named recipient support, accepted old-node cutoff
and feasible migration or accepted publication downtime remain rollout conditions.
Public gossip preserves exact per-record origin declarations and lineage coverage
under P013's versioned projector. This continuation is implemented in stages and
not yet qualified as a composed runtime milestone.


The separate composed-review qualification ends before protected authoring:
one local draft and exact restart/replay are verified, while fresh signed Gate
A/B and the full v3 window remain open. The independent P084 campaign gate keeps
those obligations missing. See
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-COMPOSED-REVIEW-20261105.md`.

### Custody prerequisite checkpoint (2026-11-06)

The current Sensorium campaign explicitly composes native AD prerequisites and
actual expiry-before-review/new-observation checks: 18/131 requirements verified,
113 missing. The new expiry path ends at a local reviewed draft; it performs no
key unlock, authoring sign or Whisper publication. Full signed Gate A/B, the
fixture-window end and recipient cutoff remain open. Production adoption and
global Whisper readiness are unchanged. See
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-NATIVE-EXPIRY-CAMPAIGN-20261106.md`.

### Issuer authority prerequisite checkpoint (2026-11-06)

The fresh ordinary encrypted-owner attempt reached full issuance request v2 but
refused before a terminal certificate. Separate bootstrap-v2 root authority now
preserves the original v1 signed scope. AD transport admission, local consent,
council certification and P082 recipient authorization remain independent; the
correction grants no publication or raw-original read. Component regressions
pass, while the new ordinary exchange and full signed two-backend qualification
remain open. The historical 18/131 campaign result is not relabelled for changed
runtime/schema bytes. See
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-ISSUER-AUTHORITY-20261106.md`.

### First ordinary v3 certificate checkpoint (2026-11-06)

A fresh ordinary encrypted-owner fixture has issued a v3 certificate over all
four exact TLS/AD phases using separately signed bootstrap-v2 authority.
Independent native inspection verifies `A/issue` and `A/reference-readback`.
Together with fresh same-source R/C/W7/native inputs, the campaign is now
20/131 verified with 111 missing; ordinary/optimized results agree. Original
reports/refusals remain preserved, with process inventory added only in a
separately bound derived view. No Whisper was signed or published.

A separate 128 MiB capacity observation stopped after 2479 retains with an
untyped host cause; a complete DB/WAL copy passes integrity checks. It grants
no load/recovery credit. Full signed SQLite/Synapse, all-producer window-end,
recipient/privacy and remaining load/fault qualification remains open. Existing
P084/P078 and dependent owner trackers stay in progress. This does not adopt
production or renew historical evidence. See
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-FIRST-ISSUANCE-20261106.md`.


### Ordinary cohort scope (2026-11-07)

Exact A2 renewal and separate two-producer v2/v3 end-window controls pass. B and complete independent C/D remain open; successful producer prefixes preserve their refused parent status.
The parent campaign, full Gates A/B and production adoption stay open.
See `node:docs/evidence/sensorium-web/SENSORIUM-WEB-V3-ORDINARY-COHORT-20261107.md`.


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

The [P084 checkpoint](../../40-proposals/084-sensorium-web-observation-connector.md#fresh-expiry-checkpoint-2026-11-12) records the exact R47 source/window, independent expiry result and remaining qualification scope.
