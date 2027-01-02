# Orbiplex Node UI

`Orbiplex Node UI` is a thin control and inspection client for the Node component. It is not the protocol source of truth; it is an operator-facing surface that consumes Node APIs and exposes bounded control, diagnostics, and visibility.

## Purpose

The Node UI exists to:
- inspect Node state and protocol flows,
- expose safe operator controls,
- present provenance and policy context without re-implementing protocol semantics,
- present settlement policy health and disclosure trail context for paid flows,
- adapt to different host environments as thin clients.

## Scope

This document defines solution-level responsibilities of the Node UI component.

Planned federation presentation is tracked in
[P102-006](../../40-proposals/102-community-brand-and-naming-layers.md#102-rollout-and-evidence),
consuming P076-BRAND-001's verified root projection. Replay
[RP02](../../40-proposals/105-swarm-genesis-founding-ceremony/root-pack-baseline.md#acceptance)
through locale selection. Check Polish and Czech as escaped plain
text after admission, with no change to the selected profile.
When the logo is visible,
the welcome screen centers a single column horizontally and vertically in the
available welcome area. The logo comes first, then the name heading, then the
optional tagline. The optional description and the `powered by Orbiplex.AI`
footer sit outside the column. Reuse existing templates and public/private-view
boundaries. Apply the federation's own fallback to optional branding fields
using the proposed UI locale. Federation identity stays with the root owner.
This is a planned capability, not a claim about the current welcome template.

It does not define:
- network protocol semantics,
- canonical persistence of protocol artifacts,
- training or archival logic as a source of truth.

## Architecture Direction

The chosen hard-MVP implementation direction is recorded in:

- `doc/project/20-memos/node-ui-htmx-hateoas-architecture.md`

In summary: the Node UI is a thin HTMX web client backed by a server-side
template renderer (`node-ui` crate, Rust + Axum + MiniJinja) that proxies the
daemon HTTP control API and renders HTML fragments. HATEOAS is the navigational
model. The daemon remains the sole authority; the web server holds no protocol
state.

Implementation-side UI contracts live with the `node-ui` crate rather than in
this solution document. Reusable user-UI primitives, fragment contracts, wizard
extension points, static asset conventions, and examples for adding new
server-rendered screens are documented in `node:node-ui/README.md`. This keeps
the solution layer focused on ownership and architecture while preserving a
single operational source for developers changing concrete templates, handlers,
and CSS/JS helpers.

Proposed participant experience:
[P098: Alpha UI](../../40-proposals/098-alpha-ui.md) defines a default home,
visual baseline, direct and guided interactions, participant entry-point catalog
and operator-configurable composition. It builds on existing owners and does not
change implementation or acceptance status in this solution.

**Planned localization.** [P111](../../40-proposals/111-node-ui-localization.md)
assigns session language selection and message lookup to Node UI. The
shared MiniJinja environment for Node UI and Agora is the integration
point. The proposed English, Polish and Czech catalogs also cover handler
errors, script messages and accessible controls. Preserve owner codes,
authored content and signed bytes. The current English templates and proxy
language headers do not establish this capability. See the
[delivery tasks](../../40-proposals/111-node-ui-localization.md#tracker).

Related bounded implementation checkpoint (2026-10-18):
[P095: Node UI Interaction Layer](../../40-proposals/095-node-ui-interaction-layer.md)
provides shared panel, focus and bounded return mechanics for the first
component/configuration pair over existing HTMX representations. P091's full
pages and panel share owner inspection/preview/write/result contracts. Node
retains separate actual-browser and native WebView evidence, parsed passive
module admission, no-store/history/CSP policy and scoped native IPC. Conversation
migration, broader reuse and whole P095 completion remain outside this checkpoint.
The scoped configuration view also composes P097 participant readiness only for
a matching valid participant session and current unlocked identity, independently
of operator admission. A session-sensitive presentation fence prevents late
responses from retaining that context after session loss. Operational full pages,
including D1 configuration, remain functional without JavaScript. Under the
final review amendment, participant readiness is a separate guarded no-store JS
fragment with its own template context; configuration-owner DTOs remain untouched.
Without JS only a fixed readiness placeholder exists, not participant private
data; a slow readiness owner cannot delay the operational document. A locked-key
reason is shown without exposing the readiness model. Under the
accepted P095 sensitive-view amendment, secret-entry and sensitive unredacted
views return data-free shells; only separate authorized no-store requests after
guard installation deliver their private content. A no-JS document therefore
contains no sensitive payload to restore. Native windows enforce enabled-JS and
nonpersistent input policy, with pinned public configuration readback and actual
restoration/unlock evidence; BFCache and memory HTTP cache are not disabled.
Native host ownership stays in P052; code-coupled details and evidence live in
`node:node-ui/docs/INTERACTION-LAYER.md` and
`node:docs/evidence/configuration-service-control/README.md`.

First-pair closeout (2026-10-19) completes only the agreed D1/D2 delivery gates
on one frozen daemon/UI/Desktop/Messaging set, including actual browser and
application WKWebView S020 remove/start/external-false and presentation rollback.
The following durable-rollback amendment supersedes that candidate's
invocation-only selector. Node UI owns ordinary `node_ui.operator_presentation`
with bundled `full-page` default, lexical file layers and a final explicit CLI
override. Its P091 read adapter reports selected declarations and the independent
active UI launch value; only manual file editing is supported in this slice.
The shared confined source reader is an I/O mechanism, not the semantic owner.
The desktop proxies the already running UI and owns no alternate setting store.
Refused startup sources preserve conservative full-page diagnostic access,
including explicit CLI full-page, without claiming a resolved value or admitted
earlier layer. Explicit panel must resolve. Inspection retains startup refusal
until UI restart even after source repair; manual operations distinguish
`edit-source` from current-refusal `repair-source`. Bind/operator authentication
and owner authority do not degrade with presentation. Read-only result lookup by
approval reference is implemented and qualified for the two owner settings.
Preview displays the opaque reference
before submission; fresh full-page/panel GET forms and CLI read existing journal
facts under current authority, never the old UI token or another approved POST.
Historical result, current application/readiness and owner outage are separate.
Unknown/pending/terminal never authorize resubmission. The owner's bounded
journal, not UI state, retains results across UI restart and later writes.
Its focused qualification passes no-JS full-page 14, browser panel 14 and actual
application WebView profile 13, with real completed-response loss and no repeated
mutation. Common-image D1/rollback/hardening/private regressions pass separately;
an intermediate Logging preview timeout remains unattributed, not explained by
later success. See
`node:docs/evidence/configuration-service-control/OPERATOR-RESULT-LOOKUP-20261019.md`.
Broader P091/P095 and release readiness remain partial.
The bounded startup-availability repair has its own browser no-JS/application
WKWebView qualification, not reassigned historical images; see
`node:docs/evidence/configuration-service-control/PRESENTATION-REFUSAL-REVIEW-20261019.md`.
Full-page presentation suppresses
panel wiring/negotiation while preserving independent privacy, CSRF, CSP/SRI and
history defenses; it neither restores configuration files nor undoes decisions,
receipts or lifecycle facts. A UI-only restart and fresh client document are
required in either direction. Full-page operational forms remain no-JS and an
intentional new change still needs exact owner approval/application. Current
privacy/IPC evidence and retained failure attribution are in
`node:docs/evidence/configuration-service-control/FIRST-PAIR-CLOSEOUT-20261019.md`.
Broader proposal/platform/conversation and release readiness remain partial.

## Admitted Web Finding Review

P084-012c adds an operator queue over the daemon's existing Harvester review API.
The UI projects source classification, provenance and the immutable finding
digest, accepts explicit operator redaction and an optional unpublished local
draft choice, and displays the committed decision. The daemon remains the only
review authority and decision store. Operator auth/CSRF guards apply; source
acquisition, P082 grants and Whisper publication are outside this surface.
Runtime procedure and bounded acceptance live in `node:node-ui/README.md` and
`node:tools/acceptance/sensorium-web-review-ui/README.md`; evidence is recorded in
`node:docs/evidence/sensorium-web/SENSORIUM-WEB-REVIEW-UI-EVIDENCE.md`.

## Middleware Operator UI Extensions

The built-in Node UI should not need compile-time knowledge of every middleware
module and its operator-facing screens. Middleware modules, especially
non-native modules that are not shipped as part of the Node itself, should be
able to contribute their own operator UI fragments through a host-owned
extension surface.

The intended shape is stratified, data-driven registration:

- a middleware package may contribute host-rendered HTML(X) fragments through
  `middleware.package.json` and the `UiSurfaceRegistry`,
- a live middleware module may declare `operator_surfaces` in its
  `middleware-module-report`,
- the Node UI derives a bounded mount point such as
  `/middleware/{surface_id}/...`,
- the Node UI provides the shell, navigation, layout, session boundary, CSRF
  protection, daemon proxy, and route-collision checks,
- the module owns only the semantics and presentation of its own operator views.

The operator boundary is host-owned. Loopback-only development binds may run
without operator authentication, but non-loopback Node UI binds must fail closed
unless explicit operator authentication is configured. Mutating operator routes
must require same-origin browser evidence and a current HTTP-only CSRF cookie;
the daemon authtok remains server-side and is never exposed to browser
JavaScript.

The same server process may host public onboarding, user, pod-user, middleware,
and operator surfaces, but those surfaces are not one security context. The
implementation uses physically separate Axum router strata for public
onboarding, user-mode, pod-user, and operator/admin routes. Public onboarding is
limited to setup flows, user-mode routes require a participant session after
local key unlock, pod-user routes fail closed until a pod-user auth context
exists, and operator/middleware administration remains behind operator auth.
The route classifier remains only a defensive helper and testable policy table;
it is not the sole boundary.

User-action audit is local-first. Node UI writes
`node-ui-user-action-audit.local.v1` JSONL under the node data directory with
action kind, participant id, trust tier, result, reason, and salted hashes of
client IP hints and user-agent values. When the daemon Memarium host capability
is available, the same event may be mirrored best-effort as a Personal-space
Memarium `user-action.v1` fact. That mirror is optional and fail-open for UI
actions; passphrases, tokens, seeds, daemon authtok, and key material must never
appear in either sink. The local audit is compacted into
`<data-dir>/node-ui/security-audit.v1.sqlite` as a rebuildable query projection;
startup and event writes enforce a 90-day retention window, prune older rows,
and rewrite the JSONL from retained projection rows. Operators can inspect this
local audit through `/admin/audit/user-actions`, a read-only HTML view over the
SQLite projection with bounded filters for Unix millisecond time, action kind,
trust tier, result, participant id, and result limit. Malformed JSONL lines are
skipped while building the projection and discarded during compaction.

Recommended middleware package layout:

```text
middleware.package.json
config/
  *.json
ui/
  index.html
  fragments/
  static/
ui-op/
  operator-surfaces.json
```

`ui/` is the renderable HTML(X) root. `ui-op/` is the package-local root for
operator surface declarations, examples, and binding notes corresponding to
runtime `operator_surfaces`. Keeping them separate prevents HTML fragments,
runtime discovery metadata, and daemon config fragments from collapsing into one
ambiguous directory.

Under the [P111 package proposal](../../40-proposals/111-node-ui-localization.md#ownership),
host-mediated views use lookup scoped to their admitted package. For
`server-html`, the proxy passes only the selected language to modules
declaring support. Each module renders its own text. Neither path allows it to
replace host consent, trust or recovery wording.

The rendering modes are:

- `host-mediated`
  - Node UI renders the concrete representation, often from built-in templates
    or from a package's `ui/` directory,
  - the live module report provides presence, navigation, and capability
    metadata.
- `server-html`
  - the middleware module owns the HATEOAS/HTMX representation,
  - Node UI maps the surface through a bounded same-origin route and keeps
    auth/proxy policy host-owned,
  - this is the preferred mode for supervised Python middleware packages that
    render their own operator pages.

This keeps the UI stratified. The Node UI remains a thin host-owned projection
layer, while module-specific operator experience stays with the module that owns
the domain. Adding a new externally supplied middleware module should therefore
require package metadata, runtime `operator_surfaces`, or both; it should not
require editing Rust code in the built-in UI to teach it that the module exists.

Template execution must remain sandboxed and host-owned. A module-provided UI
extension must not receive the daemon authtok, raw ambient filesystem access, or
an unrestricted server-side execution hook. It may render against a bounded
operator context and call daemon or module endpoints only through explicit
host-owned routes.

Python middleware packages may reuse the shared stdlib helper from
`node/middleware-modules/lib/ui/python` to declare `server-html` surfaces, read
the supervised middleware environment, render small HTML documents, and call
host capabilities server-side. The helper is a developer convenience, not a new
UI runtime: state and representation still belong to the middleware service,
while the public route, proxy policy, navigation, and auth boundary remain owned
by Node UI.

### Scoped middleware eligibility review — partial P091 extension

The 2026-10-07 middleware page is a thin client of the existing settings owner.
It presents the selected old/new eligibility and requires approval of the exact
owner review, bound by a short-lived UI receipt in the `middleware-enabled`
scope. The owner keeps full source pins private; the page does not expose their
digests, sizes or equality fingerprints. UI receipt possession neither creates
operator authority nor survives a stale or missing owner review.

A successful mutation renders its acknowledgement directly, without depending
on a later inventory read. Refresh is an explicit read. Saved eligibility,
supervisor readiness and complete child configuration acknowledgement remain
separate: the latter is not implemented by this adapter. Bounded mutation
transport does not retry an ambiguous result. Explicit recovery only classifies
the retained source; it does not start a component. The operator can separately
inspect the existing component lifecycle surface. This does not claim generic
configuration editing or physical task-pack usability acceptance.

## Must Implement

### Node Control Surface

Based on:
- `doc/project/30-stories/story-001-swarm-node-onboarding.md`
- `doc/project/30-stories/story-004-pod-client-onboarding.md`
- `doc/project/20-memos/pod-backed-thin-clients.md`

Related schemas:
- `answer-room-metadata.v1`
- `response-envelope.v1`

Responsibilities:
- expose bounded controls for room participation and answer review,
- show enough room metadata for an operator to understand scope and policy,
- avoid becoming a second protocol authority beside the Node.

Status:
- `partial` — Node UI exposes daemon status, execution lists/details,
  participant accept/reject/dispute controls, review/promotion panels,
  receipts, component registry, workflow runs, and settlement-linked details.
  It remains thin over daemon APIs and is not a protocol authority.

### Provenance and Policy Inspection

Based on:
- `doc/project/40-proposals/004-human-origin-flags-and-operator-participation.md`
- `doc/project/50-requirements/requirements-004-transcript-curation.md`
- `doc/project/50-requirements/requirements-005-transcript-segments.md`

Related schemas:
- `transcript-segment.v1`
- `transcript-bundle.v1`
- `learning-outcome.v1`
- `gateway-policy.v1`
- `escrow-policy.v1`
- `settlement-policy-disclosure.v1`

Responsibilities:
- render provenance and human-origin markers in operator-visible views,
- expose policy and scope information without flattening semantics,
- make unresolved and quarantined states clearly distinguishable,
- render settlement policy degradation, suspension, and manual-review conditions before an operator commits to a paid path.

Status:
- `partial` — execution detail renders status, review state, learning outcomes,
  linked receipts, participant limits, trace/provenance, and settlement context.
  Full transcript/human-origin inspection remains downstream of transcript
  monitoring.

### Settlement Policy Inspection

Based on:
- `doc/project/40-proposals/016-supervised-prepaid-gateway-and-escrow-mvp.md`
- `doc/project/50-requirements/requirements-007-gateway-escrow-mvp.md`
- `doc/project/50-requirements/requirements-008-org-subject-rollout.md`

Related schemas:
- `gateway-policy.v1`
- `escrow-policy.v1`
- `settlement-policy-disclosure.v1`
- `procurement-contract.v1`
- `procurement-receipt.v1`

Responsibilities:
- show the active settlement policies attached to a paid procurement path,
- surface recent settlement disclosure events with their scope and impact mode,
- let the operator inspect why a paid path is blocked, degraded, or forced into manual review,
- preserve audit joins from procurement contracts and receipts back to their governing settlement policies.

Status:
- `partial` — paid execution detail, receipts, ledger accounts/holds, gateway
  top-ups, and manual settlement actions are visible in Node UI. Broader
  disclosure exploration is still an operator-surface hardening item.

### Private reporting and accountability views (planned for Alpha)

Consume the [P076-048 decision](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#validation)
from the owner. Show which authority survives a refused successor.
Keep prospective G4 review separate from current authority. In NR11
show the loss of current evidence without presenting a superseded
policy as active. Check NR04 and NR10 after restore. A missing or stale
mandate must not appear as a sanction or prevent protected filing.

For [P076-048 r2](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-tests)
test the prospective and active views separately. Block new
enrollment under r4 without V4 and V5 disclosures. Expose no
private counters, allocation mask or supposed reason for a
missing final. Never fall back to r3 after accepted activation.
In NR10–11 withhold new issuance on a missing current cut
even when the old pack still verifies. Repeat after a failed
switch with a scheduled correction and after a missed intermediate
pack. Do not offer a ticket on the scheduled date alone.
In the [r2 return cases](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-return-tests)
keep the offer disabled at 172800 and 173099 when the skip and
grant follow the opening cut. At 173100 recheck the full service
decision even when the key is unchanged. For [an empty epoch](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-empty-tests)
repeat with uninterrupted service. Show the same wait without
claiming an outage. An unresolved command still blocks the offer.
If the signer missed 172800, leave the offer disabled at 173100
and 173399. Recheck at 173400. A delayed reply alone cannot
establish that a cut was missed. A withheld D1 schedules no
retirement. A missing file choice after D1 cannot cancel one.
Exercise [pre-start comparison](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-choice-tests)
and [confirmed entries](../../40-proposals/076-federation-identity-and-network-selector/nymosium-policy-references.md#r2-confirmation-tests).
Distinguish missing evidence, suspended authority and a stop in
force. Offer no local override. While an unresolved stop holds
cut 86700 show the wait. Under cut 87000 covering its replacement
keep the offer disabled. Compare the registry operator shown
for eligibility and for a separate appointment after restore.
Reveal no command ID or private history.
In IQ02 compare first enrollment with re-entry after a gap
and after state loss. Explain the wait before enrollment and
show the same earliest opening.
Do not promise a certificate at that time or expose prior use.

For [RC04 and RC08](../../40-proposals/105-swarm-genesis-founding-ceremony/root-pack-integration.md#outcomes)
show the selected rule, disabled actions and outstanding proofs from
the shared G4 projection. Distinguish a future set from the active one.
Leave successor review to the CLI. Keep case state out of the export.

[P098-024](../../40-proposals/098-alpha-ui.md#accountability-views)
uses the protected participant surface. Render the
[P112 knowledge matrix](../../40-proposals/112-nymosium.md#knowledge-matrix)
before enrollment and after material changes. Show actual administrative
and recovery access, the separate execution and projection operator's
ability to link authorized findings, the limits of oversight and residual
risks of collusion. Explain that eligibility sees the participant and,
for the restriction's lifetime, the operation, scope and deadline.
The office receives no stage, grounds, nym or act. It may infer the
stage and, in a sparse topic, identify a nym and act from the timing,
active handles and public status changes. Show the risk from public
panel records. Pool storage links uses within an epoch. A seed copied
at X1 could link epochs until enrollment rotation and could authenticate
a substitute address under the symmetric profile. Eligibility and
execution together could infer who gets notices and when. Check these
[disclosures](../../40-proposals/112-nymosium.md#view-exceptions)
against N02, N07, N16 and N17.

For V3 show the panel's access to the current serious act and its
context under the same deadline. Explain that a recognizable digest
or excerpt can expose the public nym on Agora. Supply no earlier acts
or contexts to independent confirmation. Check AP06 with N16.

Include V4 even when there is no restriction. Eligibility sees the
participant, Whisper context, epoch and reservation time. The issuer
sees nym, context, epoch and timing. Public certificates can reveal
the matter through a known descriptor. If only one person reserved
that context in the epoch, eligibility may infer authorship. A batch
reveals intended matters together before publication, including unused
reservations. Reservation alone proves no publication. Show this at
enrollment, on material change and before batch or refill consent.
Check [N17](../../40-proposals/112-nymosium/alpha-baseline.md#reservation-views)
and, if enabled, NB07.

Include [N02/N08](../../40-proposals/112-nymosium.md#time-inference)
in the enrollment explanation. A decision can narrow the range of
publication times enough for the projection operator to identify
a public act in a sparse topic.

For [DOK-01 r1](../../40-proposals/015-nym-certificates-and-renewal-baseline/publication-context-continuity.md#window)
show publication availability separately from case continuity.
Require a fresh preview if the epoch or grant changes. Keep
the draft when there is too little time. For ADC-015 test both
audiences, both deadlines and the notice before consent. Show
N other sources and the required total N + 1 in every epoch,
including the first. With N = 2 show three in total even when
the author contributes nothing. Explain the possible wait and
what release can reveal. Never display the private count or
author membership. In confirm mode check the warning about repeat
confirmation and expiry. Replay EC06 with two new reports from one
counted source and with an identical retry. Only a change to the
selected records requires a new confirmation in these runs.
Preserve the warning about exact exclusion after a legacy reset.

Keep confidential help and anonymous reporting distinct. Require an
independent route when reporting an operator. On anonymous route refusal,
keep the draft local. Offer locally listed external anonymous channels as
unverified plain text with their provenance. Render no active links, URL
previews or remote assets. Test with network observation that opening
the help view and retrying an unsupported route cause no external requests,
automatic app launch or transfer of draft, identity or case data.

Reuse [S039 private notices](../039-notifications/039-notifications.md#protected-case-notices).
Start no appeal countdown without owner-confirmed receipt. After key
loss, offer private continuity recovery without sending the case or any
appeal context to eligibility. Require a fresh encrypted exchange and
one-use proof of standing for the local case. Keep recovery available
without the former nym or a current publishing certificate. Offer
[P051 recovery](../../40-proposals/051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery)
directly on a private refusal even before the first notice arrives.

For [P051-022](../../40-proposals/051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#vectors) show the remaining
veto and the service basis on each roster. Show any advocate change
and new cutoff. Explain that verified endpoint acceptance must be
recorded before the triggering act for I2. It does not confirm
personal receipt. Explain the [I2 rule](../../40-proposals/113-federation-accountability-policies-and-delegated-sanction-authority.md#counting)
without showing the private count or marker. Explain that the
minimum 44-day interval between reservations survives a break in
the series. The restriction itself lasts 24 hours. Let the person
challenge substitution and the roster. Show any rehearing separately.
Only the person's verified receipt of complete notice starts the
filing period.
Accept a fresh verified reply route at filing after X1 expires.
Without standing proof preserve the filing and offer independent
review without showing protected evidence. Test AP06–AP08
independently of notification state.

Start with one finding. Preview exactly what the panel will see before
filing. In J show only standardized grounds from additional selections
in proportionality review. Require consent after preview. Recheck the
approved scope and panel at submission. Keep the
reporter, target, private binding and case narrative out of shared
navigation and notification previews. Use only the
reporter's authorized case-specific receipt projection. Compare views
and timing across escalation with N08/AP13, and test protected access
and notice separately with N12/N15/N16 and AP14–AP15.

### Participant bootstrap mandate (DOK-11 r1)

For ordinary Whisper A under [P015-018 r1](../../40-proposals/015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#clocks)
show the time remaining to install the grant separately from
the deadline for each reply. A session unlock permits no automatic
acceptance. On a lost response recover the outcome before offering
another action. Test the same participant in two sessions, loss of
supervision and a swapped grant before submit. Keep the pending offer
private and show only current authorized results. No operator fallback.
Distinguish stopping the request, parent or just one reply invitation.
An unused expired child needs a new displayed decision even if the
notification identifier is unchanged. Apply this also after a
proved non-signing closure at step expiry. Show the difference
between a retry still due and expiry without confirmation. Neither
is a remote acknowledgement.

### Optional persona choice after Alpha

Follow the [P098 preview](../../40-proposals/098-alpha-ui.md#persona-review)
and [P112-017 consent rules](../../40-proposals/112-nymosium/persona-privacy-baseline.md#consent).
Show the key, audience, recovery limits and examples of linkable
acts locally. Show all PV1–PV4 risks before enrollment and on material
change, including joint views after restore. Explain the required
credential for mixed counting even with a direct signature and the
separate choice to register a persona. Show the resource's cutoff
and reply deadline, including on restored views. Follow the
[P026 result rules](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#rating-results).
Never prefill a new narrow rating from history. Render a private refusal
without a public activity entry, remote diagnostic or author switch.

Preview the four P112-017
[cases](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#profiles)
separately. In `r2` and `H` only a proven commit survives Q under U.
Both H configurations end eligibility checks at qualification.
Later checks use common current status rounds. Explain how timing
may still identify the author and how withdrawals can link keys.
For [P112-025 r2](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#actions)
preview the audience invitation, private author prompt and
independent release separately. Show the fixed public policy link
on invitations. Explain both rates and loss of the single opportunity
on interruption. Offer only the unchecked permission for the
allocated purpose, independently of actual demand. Preserve
withdrawal and test that excess activation reveals no quota
response. For reminders show policy minimum N, effective
minimum N + 1, the possible contribution of the author's
own report and both rates before intake. One draw applies
to all active requests. Either message is possible with
no support.
Display no count or preselected join or publish action. Explain
publication of the scheduled issue regardless of content. Show
its evidence, audience, approved text, expiry and separate consent
for automation. For [P015-017](../../40-proposals/015-nym-certificates-and-renewal-baseline/independent-release-authority.md#uses)
show the approved issue at opening, then the actual evidence
revision for confirmation. Explain who must hold the payload
and remain available when the author is offline. Show a signed
withdrawal as pending until its ordered outcome is known.
Distinguish the [ordered decision](../../40-proposals/035-agora-topic-addressed-record-relay/independent-release-verification.md#order)
from both recipients' delivery outcomes.
Test silence, withdrawal order and expiry. In the
[last-delivery controls](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#action-observers)
accept only authorized timely messages. A pending reminder
without fresh cancellation evidence stays hidden after restore.
No group result appears for an empty or canceled place.
Use [P112-027](../../40-proposals/112-nymosium/hidden-use-finite-experiment.md#views)
to compare synthetic recipient views, including the absence of a
prompt. [P112-029](../../40-proposals/112-nymosium/hidden-use-protected-experiment.md#projection)
checks actual recipient events and residual timing separately.
Treat a retry that changes the visible sequence as a new event.
Neither stage records real user choices.

For the P112-025 r1 preview include [MV1](../../40-proposals/112-nymosium/private-threshold-counting.md#owner-view)
before enrollment and on material change. Show what a counting owner
with both inventories can infer from two changed decisions. Use
synthetic examples without querying a live condition. Include
[MV2](../../40-proposals/112-nymosium/private-threshold-counting.md#emission-inference)
alone and alongside disclosure. Read the verified historical pair
without a count, report links or a live support indicator. Neither
refreshing the view nor requesting to join may poll the threshold.
In the [P013-COORD-002 r1 preview](../../40-proposals/013-whisper-social-signal-exchange/long-lived-rumors.md#coordination-participation)
show initial exclusion, report, audience, expiry and case-authority
visibility including combined roles. Show how final silence
can reveal participation to a separate case authority or a
reader who expects both sources to opt in.
Show how a proposal can settle a private choice, including when
both permissions were previously unknown. Explain why r1 fails
the [certainty rule](../../40-proposals/112-nymosium/hidden-use-counting-experiment.md#verdicts). Compare ordinary refresh with phase closure
on changed terms. Explain the source limit without showing usage.
Distinguish an exact retry, a free refusal of a redundant opt-in
and a fresh opt-in after recorded withdrawal that can set a new
deadline. Keep an unacknowledged withdrawal pending even at the limit
while the scope remains active. Stop retransmission at the earlier
of the committed case end and epoch end. Show expiry separately
from delivery. A receipt proves recording alone. Test a stale
opt-in, delayed withdrawal at a newer head, lost key and both
orders around acceptance. No grant prompt,
ADC change or automatic join. Hide the control when coordination
is disabled.
In the [MV3 example](../../40-proposals/112-nymosium/private-threshold-counting.md#joint-inference)
show how two valid answers together can reveal the exact count
and, in the original epoch, the author's participation. Withhold
a rejected combination before either query. Use the local profile
decision. Show the risk of repeated aborts without exposing private
operator records. No live probes.
Only `r2+hold` and `H+hold` require the warning before preparation
that an uncertain joint decision after local readiness may block
the affected unit from Q until its own U without publication.
Show the deadline without probing for other people's activity.

Apply the P112-018 verdict for the selected profile locally. Explain
any refusal under
[G1](../../40-proposals/112-nymosium/persona-proof-feasibility.md#inference).
Never offer a warning override or reveal reservation counts. In NP07
distinguish local deletion, registered retirement and expiry of one
grant. In
[NP09](../../40-proposals/112-nymosium/persona-privacy-hidden-use.md#vectors)
compare the preview with Genesis. Check used and unused authorizations
for any later signal to eligibility in either H configuration. Reject
swapped profiles and stale or mismatched consent before disclosure.
Stop dependent new uses on loss of independent control.
Keep the draft private and protected appeals available.

Separate enrollment, registration, issuance, optional plan and act
choices. Require the latest holder-authorized revision across devices
at signing and again at release. Review each route before any offer.
Respect the scope of each cancellation. Defer on stale consent or
incompatible secrecy. Reconcile uncertain delivery without resending
or restoring private data past its deadline. Exercise NP04 and
NP08–NP10, then NP11 and NP12 only for separately admitted ballot
and contact flows.

For an optional [P114 claim](../../40-proposals/114-private-reputation-and-benefits-across-nyms.md#collection)
show the holder's award and private cap outcome locally. Never
attribute a period's aggregate return to an individual award in a
funder's view. Keep claim consent independent of publication.

## Proposed direct-copy views

[P098](../../40-proposals/098-alpha-ui.md#f2f-views) owns F2F05–F2F07
presentation. Reuse authorized domain views, relationship controls and
per-destination observations. Distinguish the forwarding contact from
the author. Never infer relay removal from an unobserved record or
expose a sealed deposit through search or conversation previews.
In F2F02 and F2F09 verify the [evidence distinctions](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#evidence).
Keep a historical result visible only to an authorized viewer.
A rotated copy must never appear available on an old receipt.
For [F2F06 recovery](../../40-proposals/040-custodial-redelivery-and-tombstones/f2f-permissions-baseline.md#return)
show a request as pending until the depositor verifies the returned
bytes. Distinguish an unavailable route from confirmed loss and require
explicit approval to bind a replacement. Check issuer disclosure before
consent and isolate every observation across a change of participant.

Exercise [P065 group outcomes](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#groups)
in F2F04. Show omissions only to the selecting participant. On a
shared node switch owners after preview and require a new approval.
Never display the remote party's class membership or limiting rule.

For [receiver limits](../../40-proposals/065-local-relationship-layer.md#f2f-overrides)
show the owner the effective count, bytes, lifetime and limiting rule
per kind. Distinguish overrides from inherited values. Explain which
future copies may rotate before enabling it. Show sizes and counts
without revealing hidden content. F2F09 must show that changing an
allowance cannot enable unattended intake or remove a live promise.

Use the [F2F09 contact warning](../../40-proposals/098-alpha-ui.md#f2f-limit-warning)
for both membership and preference edits. Render S032's owner-scoped
comparison with localized values. Keep the configured exception
distinct from the capped result. Remove only the chosen field when
restoring inheritance. Cancel leaves the settings unchanged. Refresh
on stale input and clear the preview on owner change.
After [profile recovery](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#restore),
mark unverified settings as inactive. Show which limits require
owner review and whether usage reconciliation still blocks intake.

## May Implement

### Archivist and Retrieval Views

Based on:
- `doc/project/30-stories/story-003-remote-memory-preservation.md`
- `doc/project/50-requirements/requirements-003-memory-archivists.md`

Related schemas:
- `archival-package.v1`
- `retrieval-request.v1`
- `retrieval-response.v1`

Responsibilities:
- show archival status and retrieval metadata,
- provide bounded operator affordances for archival handoff and retrieval inspection.

Status:
- `optional`

## Consumes

- `answer-room-metadata.v1`
- `response-envelope.v1`
- `learning-outcome.v1`
- `archival-package.v1`
- `retrieval-response.v1`
- `gateway-policy.v1`
- `escrow-policy.v1`
- `settlement-policy-disclosure.v1`

## Produces

- no canonical protocol artifacts by default

## Related Capability Data

- `node-ui-caps.edn`

## Notes

Different host-specific clients may exist for desktop, browser, terminal, or pod-backed thin-client contexts, but they should remain thin surfaces over Node behavior.

Settlement inspection belongs in the UI because operators need a bounded view of
why paid actions are available, delayed, or suspended. The UI still must not
become an independent settlement authority.
