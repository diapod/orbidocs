# Proposal 095: Node UI Interaction Layer

Based on:

- [Challenge 095: UI Workspace Continuity](../10-challenges/095-ui-workspace-continuity.md)
- [Core Values](../../normative/30-core-values/en/CORE-VALUES.en.md)
- [HTMX/HATEOAS architecture memo](../20-memos/node-ui-htmx-hateoas-architecture.md)
- [P052: Tauri-Hosted Node UI](052-tauri-hosted-node-ui.md)
- [P091: File-backed Configuration](091-file-backed-configuration-and-explainable-composition.md)
- [Solution 001: Node UI](../60-solutions/001-node-ui/001-node-ui.md)
- [Solution 019: Middleware](../60-solutions/019-middleware/019-middleware.md)
- `node:DEV-GUIDELINES.md` (Layering; Data and Contracts; thin UI boundaries)

## Status

**Proposed**. This document plans implementation; it does not claim a
working Stimulus integration or measured usability improvement.

## Date

2026-10-09

## Executive Summary

Add a small, reusable interaction layer above HTMX, not a replacement frontend.
Keep server-rendered HTML and HATEOAS, the optional Tauri host, and daemon-owned
authority. Prefer **Stimulus without Turbo**, conditional on the compatibility
gate below, to organize local behavior around existing HTML fragments.

The first slice preserves a conversation while opening, navigating and closing
a detail panel. Its purpose is lower cognitive load and stronger human agency:
the interface preserves context without deciding domain outcomes for the user.

## Context and Problem Statement

`node:node-ui/README.md` already describes modal slots, focus and transition
helpers; `node:node-desktop/README.md` separates the user-facing `/app` window
from the browser-first operator console. Consolidate those mechanics rather than
introducing parallel implementations. Conversational clients inspire continuity
of interaction, not claims about their internal architecture or dependencies.

### Current implementation baseline (inspected 2026-10-09)

Facts observed in the Node repository on this date; P095-001 re-verifies them
before any migration:

- HTMX 2.0.8 is vendored together with `response-targets` and the SSE extension
  (`htmx-ext-sse@2.2.4`). SRI appears on an SSE include, but not consistently
  across layouts; the user base also loads SSE without SRI.
- Interaction behavior lives in hand-written global scripts:
  `orbiplex-modal.js` (82 lines), `orbiplex-user.js` (626),
  `orbiplex-user-transitions.js` (86), `orbiplex-question-deadline.js` (26) and
  `orbiplex-csrf.js`. They attach document/body listeners and timers that are
  mostly live for the document lifetime, without a shared per-fragment lifecycle.
  Some timers are released: chat polling stops after detecting a detached history,
  fetch timeouts are cleared, and the question countdown stops on expiry. Global
  delegation alone is not a leak; inventory each owner's acquisition and cleanup.
- The user conversation is a modal (`user/fragments/contact_chat_modal.html`)
  rendered into `#orb-modal-slot`, and `orbiplex-user.js` opens it through its
  own `fetch`, outside HTMX. A detail panel opened "beside" the conversation
  cannot satisfy the proposed non-modal workspace contract without a layout
  decision. The separate chat-history polling fetch also overlaps HTMX/SSE
  refreshes; a manual fetch alone does not prove duplicate request ownership.
  Where the conversation lives is therefore
  a first-slice decision, not a detail (P095-009).
- The operator console and the `/app` shell navigate with `hx-boost` and
  `hx-push-url`. No `hx-history` attribute or `htmx.config` override exists.
  The vendored 2.0.8 implementation uses `sessionStorage` for `htmx-history-cache`.
  *Inference, not a runtime observation:* its enabled default snapshot cache can
  therefore already retain rendered operator, identity and consent pages. This
  exposure is independent of Stimulus and is addressed first (P095-007).
- Node UI responses carry `Content-Security-Policy: frame-ancestors 'none'`
  only; there is no `script-src`. The desktop host configures Tauri with
  `csp: null` and `withGlobalTauri: true`, and base templates contain inline
  scripts. Script in the same JavaScript context can access the exposed IPC API;
  this is not proof that every command is authorized. Window/webview permissions
  and host command checks remain separate. Current middleware paths return HTML
  through `Html(...)` and `fragment | safe`; `normalize_server_html_fragment`
  rewrites presentation and is not an HTML sanitizer. Package admission is not
  fragment isolation. P095-008 must establish a checked boundary, not assume one.
- The desktop proxy's `FORWARDED_RESPONSE_HEADERS` omits CSP, `Cache-Control`
  and `Vary`; server-side header changes alone do not reach the custom-origin
  document. The bootstrap embeds `/app` in an iframe, so blindly forwarding
  `frame-ancestors 'none'` would also break its current handoff.

Baseline evidence: `node:node-ui/static/htmx.min.js`,
`node:node-ui/static/orbiplex-user.js`, `node:node-ui/templates/user/base.html`,
`node:node-ui/src/handlers/ui_surfaces.rs`,
`node:node-ui/templates/middleware/surface.html`,
`node:node-ui/src/security.rs`, `node:node-desktop/tauri.conf.json` and
`node:node-desktop/src/main.rs` (`FORWARDED_RESPONSE_HEADERS`).

## Proposed Model and Decisions

### 1. Preserve ownership

| Owner | Responsibility |
| --- | --- |
| Daemon/services | Domain state, authorization, validation and execution |
| Node UI + HTMX | Server representations, links/forms, requests, swaps and URL history |
| Interaction controllers | Panel visibility, focus, scroll and bounded ephemeral presentation state |
| Tauri under P052 | Native windows, menus and explicitly authorized host integration |

Local presentation state is legitimate; a second domain state machine is not.
Controllers must not infer grants, advance workflows or replay mutations on
reconnect. No daemon credentials reach client JavaScript. A visible action is
not authorization; its owning service checks current authority when invoked.

### 2. Bound the workspace

V1 has a stable main surface, one detail panel and the existing modal slot.
Opening details does not replace the conversation/composer. Panel navigation
uses server-provided links and HTMX requests; close restores focus to the opener
or a documented safe fallback. A bounded, in-memory panel back stack holds only
same-origin route references, not HTML, grants or form contents, and refetches on
return. Panel steps do not write browser history; HTMX alone owns top-level URL
history. Full-page GET representations remain available for those links.

Preserve unsent text during panel operations and transient disconnection; never
automatically submit it. Warn before intentional navigation that would discard
it. Full-reload/crash recovery of drafts is not promised by this slice. Streaming
updates respect a user who has scrolled away from the end and expose an explicit
return-to-latest action rather than forcibly scrolling.

Command palettes, resizable layouts and extra native windows are future clients
of these mechanics, not prerequisites. Arbitrary docking, an SPA router, a UI
description language for plugins and a native-client rewrite are non-goals.

### 3. Stimulus and HTMX can complement each other

The upstream contracts are compatible: Stimulus attaches behavior to HTML and
observes DOM changes; HTMX requests and replaces HTML. This is a design inference
from their documented mechanisms, not a completed Orbiplex integration test.

- Start one Stimulus application per document. Let its DOM observer discover
  swapped controllers; do not rescan/restart it after every HTMX swap.
- Stimulus lifecycle callbacks run asynchronously. `htmx:afterSwap` is not proof
  that a newly inserted controller is connected; use controller/target connection
  callbacks for initialization and an explicit handshake if cross-controller
  readiness is needed. Do not encode timing with arbitrary sleeps.
- Make connection/reconnection idempotent. Release controller-owned listeners,
  timers and subscriptions on disconnect. A stable shell can keep presentation
  state while its child targets change; DOM replacement does not preserve a new
  element's controller instance automatically.
- Each action has one request owner. Controllers may trigger an existing HTMX
  action, but must not also fetch/submit it. Do not introduce Turbo Drive/Frames
  or a second history router. Late responses must not reopen a closed panel or
  overwrite a newer navigation; cancel or reject superseded reads.

Compatibility sources, inspected 2026-10-09:
[Stimulus introduction](https://stimulus.hotwired.dev/handbook/introduction),
[lifecycle](https://stimulus.hotwired.dev/reference/lifecycle-callbacks),
[HTMX integration](https://htmx.org/docs/#3rd-party),
[HTMX events](https://htmx.org/events/).

### 4. Privacy, authority and extension boundaries

Ephemeral focus, panel and scroll state stays in memory and is cleared on
logout/identity change. Do not persist conversation text, receipts or sensitive
HTML in browser storage. Disable HTMX history snapshots for sensitive surfaces
with `hx-history="false"`; verify that the pinned version and custom protocol
behave as intended. Navigation restoration always preserves current server-side
authorization and never revives an expired approval.

Durable behavioral preferences belong behind P091's file-backed contract, not
a parallel `localStorage` settings database. Until that owner supports a setting,
keep it session-only or defer it. No broad P091 completion dependency is needed
for the ephemeral first slice.

The middleware HTML extension model remains supported, subject to an explicit
compatibility review of existing executable surfaces. The host owns slots and
allowlisted controllers; module HTML is not permission to register executable
controllers, address unrelated shell targets or invoke Tauri commands. Preserve
existing admission, session and CSRF boundaries, and establish the fragment
isolation missing from the baseline before exposing shared controllers to module
content. Namespaced data attributes are conventions, not security isolation.

## Trade-offs

Stimulus offers lifecycle structure without replacing HTML rendering, at the cost
of a dependency and asynchronous lifecycle coordination. Plain JavaScript remains
the fallback if the spike adds more complexity than it removes. Alpine is an
alternative for local reactive widgets, not a second library to add alongside
Stimulus in this slice. No performance advantage is claimed without measurement.
Plain-JS fallback and UI rollback must retain the independent P095-007/008
privacy/security hardening; rollback never re-enables unsafe snapshots or scripts.

## Failure Modes and Mitigations

| Failure | Required evidence |
| --- | --- |
| Repeated swaps duplicate handlers or requests | Repeated mount/unmount/reconnect produces one action and no residual subscriptions |
| Out-of-order response changes the wrong view | Delayed reads, redirects/triggers and OOB effects after close/new navigation/identity change are rejected before effects |
| Details erase drafts or scroll | Preserve unsent text and intentional scroll; failed Back retains the previous entry; edits after discard consent require fresh consent |
| Modal loses keyboard users | Focus containment/return, Escape, labels and keyboard traversal work; reduced motion is respected |
| Back/logout exposes another identity's content | Old-cache cleanup, cache-disabled history restore, bfcache/pageshow and multi-window identity-transition tests; offline restoration stays locked |
| UI replay revives approval or repeats a write | Expired/refused/ambiguous outcomes stay explicit; no automatic mutation retry |
| Middleware activates privileged shell behavior | Reject scripts, declarative action/target injection, same-origin script sources and response-header/OOB escapes; host commands still enforce authority |

## Implementation Recommendations

1. Inventory `orbiplex-modal.js`, `orbiplex-user.js`, transitions, CSRF helpers and
   current HTMX extensions first. Reuse `#orb-modal-slot`; assign one owner per
   behavior and retire overlapping listeners when migrating it.
2. Keep controllers with `node-ui/static/` and contracts/examples in
   `node:node-ui/README.md` (longer material in its `docs/`). Use explicit
   host-owned registration, small controllers and declarative HTML bindings.
3. Pin and serve Stimulus locally with version, license and integrity recorded;
   no runtime CDN or mandatory new frontend build pipeline. Check compatibility
   against the repository's actual HTMX/extensions and CSP, not just latest docs.
4. Scope shortcuts away from text editing and IME composition. Distinguish a
   non-modal detail panel from a modal focus trap. Announce loading/errors without
   reading every streamed token to assistive technology.
5. Prefer real DOM/browser tests for lifecycle and history. Retain a Tauri
   custom-origin run separately; browser success alone is not WebView acceptance.
   Compare startup, interaction latency and resource use with the same baseline.
6. Keep runnable acceptance beside `node:tools/acceptance/` harnesses and results
   under `node:docs/evidence/`. Update the Node implementation ledger and relevant
   MVP rows only as actual adoption/evidence changes; regenerate derived views.

### Workspace slot topology

The host shell owns three slots. Fragments never create slots; they fill one.

```html
<div class="orb-workspace" data-controller="orb-workspace"
     data-orb-workspace-max-entries-value="8">
  <main id="app-main" data-orb-workspace-target="main">
    <!-- conversation history, composer -->
  </main>
  <aside id="orb-detail-panel" role="complementary"
         aria-labelledby="orb-detail-title"
         data-orb-workspace-target="panel" hidden></aside>
</div>
<div id="orb-modal-slot" class="orb-modal-slot"></div>
```

- `#app-main` keeps the existing `hx-select`/`hx-push-url` navigation and is the
  only target that changes top-level URL history. Moving it inside the stable
  workspace wrapper must also move its replacement templates: one live main and
  panel ID after every swap, with the wrapper outside the replaceable subtree.
- `#orb-detail-panel` is non-modal: no focus trap, no `aria-modal`, Escape
  closes it only when focus is inside it, and the main surface stays operable.
- `#orb-modal-slot` stays the one modal owner for confirmations and short forms.
  A detail panel never opens inside a modal; a modal may open above a panel.

### Panel link and fragment contract

Every panel link keeps a full-page representation in `href` and a fragment
request in `hx-get`. HTMX remains the only request owner; `hx-sync` cancels a
superseded panel read before a controller has to reason about it:

```html
<a href="/app/evidence/{ref}"
   hx-get="/app/evidence/{ref}"
   hx-target="#orb-detail-panel"
   hx-swap="innerHTML transition:false swap:0ms ignoreTitle:true"
   hx-push-url="false" hx-select="unset" hx-boost="false"
   hx-select-oob="unset"
   hx-sync="#orb-detail-panel:replace">Evidence</a>
```

The server selects the representation from `HX-Request: true` and
`HX-Target: orb-detail-panel`, never from a query flag, and answers both forms
with `Vary: HX-Request, HX-Target` and `Cache-Control: no-store` on authority,
identity, consent and conversation surfaces. The fragment root is fixed:

```html
<section class="orb-panel" data-orb-panel-fragment
         data-orb-panel-href="/app/evidence/{ref}">
  <h2 id="orb-detail-title">…</h2>
  …
</section>
```

`data-orb-panel-href` must match the normalized requested path and permitted query,
not an arbitrary response URL. Reject credentials, scheme-relative URLs, unowned
routes and authority-bearing query values. These endpoints are illustrative, not
implemented. Representation headers never grant authorization. The panel title
comes from its heading; it does not change the document title.

Fence the entire panel response, not just its final target: disallow
`HX-Redirect`, `HX-Location`, `HX-Refresh`, URL push/replace, retarget/reswap,
unapproved trigger headers and out-of-band swaps. The host maps authentication
loss separately to a locked shell. `response-targets`, inherited `hx-select`
and response headers must not redirect panel output into the composer or modal.
Keep V1 swaps immediate; delayed/view-transition commits require a fresh ordering
check at the actual DOM commit. `hx-sync` alone does not cover these effects.

### Ephemeral presentation state

Controller instances hold these values in memory only; nothing is written to
`localStorage`, `sessionStorage`, IndexedDB or the URL:

```text
PanelEntry = { href: same-origin path, at most 2048 bytes,
               opener: element id or null }
PanelState = { entries: PanelEntry[0..8], epoch: opaque context token,
               generation: non-wrapping safe integer, open: bool }
TailState  = { pinned: bool, unseen: u16 }
DraftState = { dirty: bool, revision: non-wrapping safe integer }
                                      # per composer element; holds no text
```

- One owner hook at `htmx:beforeRequest` admits the panel read, increments
  `generation` and captures `{epoch, generation, href}` plus the opener in a
  local `WeakMap` keyed by XHR before sending. Derive the opener from the request
  source element or explicit host-owned context, not the ordering of Stimulus
  and HTMX click listeners; an unready owner cancels the request. Close/context
  invalidation advances the fence independently. No wire header is necessary.
  The bundled 2.0.8 does expose
  `requestConfig.headers` on response event details, but local ordering need not
  become a server-facing protocol. Rotate the epoch on identity/context change
  or counter exhaustion; never reuse it when controllers reconnect.
- Reject stale, closed or wrong-epoch responses with `preventDefault()` at
  `htmx:beforeOnLoad`, before response headers cause effects. `beforeSwap` is too
  late for `HX-Redirect`/`HX-Trigger` and extensions can change its swap decision.
  Retain a final exact-slot/epoch check; close/disconnect also aborts in-flight
  reads. Abort alone cannot retract a response already being processed.
- Back refetches the previous `href`; commit the pop/push only after the current
  response is accepted. On failure retain the prior entry and expose the error.
  Eight entries are an upper bound; an accepted ninth drops the oldest.
- The composer text stays in the DOM element that the panel never replaces.
  `DraftState` drives discard confirmation before replacing that composer, using
  `htmx:confirm`. Bind consent to its revision and recheck before destructive
  swap, so typing while navigation is pending cannot silently lose new text.
  Attach `beforeunload` only while dirty; it is best-effort, not a guarantee for
  browser history or native-window closure. P095-004 must cover those paths
  explicitly. It never copies, persists or resubmits the text.
- `TailState.pinned` is true while the history scroller is within 32 px of its
  end, measured before content growth. When new messages arrive unpinned, the
  controller increments `unseen` (saturating at 65535, displayed as `65535+`),
  counting message identities rather than tokens or repeated snapshots,
  and reveals a "Jump to latest (N)" button. A polite live region announces at
  most one count change per two seconds, never streamed tokens.
- Logout, identity change/lock and `orb:local-unlock-required` invalidate pending
  work, clear all four states, remove prior identity content including composer
  text, and close the panel. Privacy invalidation is not vetoed by a dirty-draft
  prompt. Unlock begins a fresh context, never restores an old epoch's draft.

### Controller catalog and registration

V1 registers a closed set of host controllers from one static file,
`node-ui/static/orbiplex-controllers.js`, that calls `Application.start()` once
per document:

| Identifier | Owns | Migrates from |
| --- | --- | --- |
| `orb-workspace` | panel open, close, back, opener focus return, `PanelState` | new; panel logic only |
| `orb-modal` | modal focus containment, Escape, backdrop close, focus return | `orbiplex-modal.js` |
| `orb-follow-tail` | scroll pinning, jump-to-latest, `TailState` | chat-history code in `orbiplex-user.js` |
| `orb-draft-guard` | dirty flag and discard confirmation, `DraftState` | new |
| `orb-shortcuts` | global keys, suppressed in editable fields and during IME composition (`event.isComposing`) | new behavior for existing footer hints |

CSRF stays a non-controller global script because it must cover every request,
including ones issued outside any controller. Stimulus connects only registered
identifiers, so unknown `data-controller` values in fragments stay inert. That
is not sufficient isolation by itself, because an untrusted element inside a
host controller's scope could still name its actions:

- Before DOM insertion, a parser-based admission policy must strip scripts,
  event handlers and unauthorized behavioral attributes (Stimulus controller,
  action, target, outlet and value bindings; existing host `data-*` hooks;
  HTMX executable hooks, target/history/OOB escapes and unsafe URLs). Allowed
  module links/forms stay within their host-mediated mount. Filter response
  control headers too. This policy is new work, not an existing sanitizer.
- Mark the admitted subtree with a host-owned `[data-orb-untrusted]` boundary;
  host controllers reject actions from it, including synthetic event paths.
  Closing is a host-owned control outside that subtree, not a blanket exception.
  Event checks alone do not prevent injected Stimulus targets or values.
- Same-context executable module code cannot be isolated by these attributes or
  CSP alone. If an existing module needs such code, explicitly treat it as
  trusted host code or keep it outside the privileged shell under a separately
  reviewed isolated surface. Do not silently break it or claim it is sandboxed.
- No controller wraps the Tauri bridge. Native integration stays in its own
  host-owned script under P052.

### Browser hardening that precedes the controller layer

#### Sensitive-view amendment — accepted 2026-10-18 {#sensitive-view-amendment-accepted-2026-10-18}

JavaScript is required only for representations containing secrets or sensitive
unredacted data, including recovery/secret-entry views, private message/personal
data and private evidence. Operational redacted configuration (D1), component
status and ordinary navigation retain full no-JS representations. A synthetic
marker on an operational page proves cache restoration, not that its real data
belongs to a sensitive class.

Sensitive views close by construction, not JavaScript detection: a document
navigation returns a data-free shell and explicit guidance that this view needs
JavaScript to protect data, with CLI/desktop alternatives. Only a separate,
current-authorized `no-store` request may return sensitive content. The client
installs its lifecycle/context guard before that request, clears sensitive nodes
on `pagehide`, and reacquires or keeps an empty shell after persisted `pageshow`.
Do not hide already-delivered secret HTML with CSS or place it in HTML/JSON data
islands, URL parameters, browser storage or a second settings store.

Node owns a closed route/template sensitivity catalogue, documented beside its
implementation. Adding a sensitive view requires a catalogue entry and shell,
authorization, no-JS, restoration and late-response tests. Undeclared sensitive
representations refuse rather than fall back to ordinary full HTML. No raw
biosignal HTML view is admitted by the current delivery; a future such view must
enter this catalogue before exposure. Explicit attachments/CLI exports remain
separate authorized operations, not an erasure promise for downloaded files.

Defense in depth retains private `no-store`/`Vary`, short UI sessions and cache
clearing on logout. **Subsequent accepted clarification, 2026-10-18:** do not use
Apple private API/SPI or weaken the Rust `unsafe` prohibition for supplementary
cache controls. This replaces the earlier engine-opt-out recommendation. Managed
windows require JavaScript and public nonpersistent storage; disabled-JS or
persistent Tauri input configuration refuses startup. Qualify actual WebView
configuration and lifecycle behavior separately. BFCache is not disabled; neither
is HTTP cache in memory. Nonpersistent storage is not a BFCache opt-out or an OS
forensic-erasure promise. Missing platform evidence remains explicit and cannot
replace the data-free shell boundary. No property of an arbitrary browser is an
authorization claim.

The closed catalogue currently covers identity secrets/secret entry, participant
readiness inside configuration (a separate fragment, never the operational
configuration document),
key entry, participant private Messaging/contacts/notifications/issuance/outbox,
private case reasons, operator message content and notifications, raw contact and
relationship data, inquiry/execution/Corpus content and exact delegation material.
The exact route/template bindings and negative tests belong to
`node:node-ui/src/private_views.rs`; native unlock is a separate host-owned shell.
Redacted operational status, configuration, component metadata and private-evidence
references alone do not silently broaden this catalogue. A declared sensitive
template on an unbound route must refuse; secret-entry template drift is tested.

These changes reduce existing exposure, need no Stimulus and can land first:

- Disable HTMX history snapshot storage globally, for example with
  `<meta name="htmx-config" content='{"historyCacheSize":0,"refreshOnHistoryMiss":true}'>`
  (both option names are confirmed in the vendored 2.0.8 source). Load before
  HTMX starts. Remove the known `htmx-history-cache` key from current
  `sessionStorage` and legacy `localStorage` at upgrade and identity invalidation,
  together with the owned `htmx-current-path-for-history` metadata;
  never clear unrelated origin storage. Missing-history navigation reloads under
  current authorization. Per-surface `hx-history="false"` is an extra guard.
- Treat HTMX snapshots, HTTP cache and browser back/forward cache as different
  mechanisms. `no-store` and the HTMX options are not a universal bfcache ban.
  Cover `pageshow` restoration, other open windows and offline failure with a
  locked/redacted state until the current identity is revalidated. Record actual
  browser/WebView results, including absence of a stale-content flash before
  revalidation (redact before leaving where required). Do not promise erasure of
  already exported copies.
- Add matching integrity metadata for vendored HTMX, response-targets, SSE and
  the selected Stimulus asset in every owning layout. SRI checks bytes, not the
  trust of a same-origin script supplied by a module.
- Move inline scripts **and event-handler attributes** to static handlers, then
  enforce a tested CSP (including `script-src 'self'`, and a reviewed nonce/hash
  only where unavoidable). Inventory HTMX eval-dependent features and remove or
  replace them; do not enable `unsafe-eval`/`unsafe-inline` to silence breakage.
  Pin an explicit policy for `allowEval` and `allowScriptTags` after that migration.
  Same-origin script URLs must still pass fragment admission.
- P095-007/008 also own desktop forwarding or host reconstruction of cache and
  script policy. Cover bootstrap, `/app` iframe and settings documents without
  accidentally breaking framing or allowing arbitrary embedding.
- Decide `withGlobalTauri` independently of IPC authorization: removing
  `window.__TAURI__` does not remove `__TAURI_INTERNALS__` or isolate scripts
  sharing `/app`. Audit all registered commands, caller window/webview/frame
  context, arguments and permissions in the host. A private wrapper is not a
  security boundary. Keep P052's trusted-shell/native-command boundary explicit.

Additional references: [HTMX history](https://htmx.org/attributes/hx-history/),
[Tauri capabilities](https://v2.tauri.app/security/capabilities/),
[Tauri configuration](https://v2.tauri.app/reference/config/#withglobaltauri),
[beforeunload limitations](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeunload_event).

### Test structure

- Keep the pure parts as plain modules with no DOM access: panel stack
  push/pop/limit, generation comparison, tail pinning arithmetic and the
  draft confirmation predicate. Test them with Node; the existing
  `node:tools/test-node-ui-question-deadline.cjs` demonstrates the lightweight
  runner but mocks DOM access, so it is not itself a pure-module example.
- Test lifecycle, history and focus in a real browser through one pinned driver
  (for example Playwright) recorded as an optional development dependency in
  P095-002. Keep native WebView evidence separate. Direct `tauri-driver` supports
  Windows/Linux, not macOS; on macOS select a pinned test-only embedded driver
  (such as the documented WebdriverIO Tauri service) or retain explicit manual
  evidence. Browser WebKit is not proof of the app's WKWebView/IPC behavior.
  See [Tauri WebDriver support](https://v2.tauri.app/develop/tests/webdriver/).
- Serve interaction fixtures only from test builds, never from a production
  route; exclude embedded drivers/test IPC from release artifacts too. Label any
  mocked backend and untested platform explicitly in the evidence.

## Implementation Tracker

### Separate service-control deliveries — adopted 2026-10-18

Operation-result lookup amendment — adopted 2026-10-19: first-pair previews
display the opaque owner approval reference before submission. After a lost
response or reopened/restarted UI, current authorized operators use a separate
GET lookup form/link, without resubmitting the plan or renewing old UI review
tokens. Full pages remain no-JS. The panel admits only the closed two-setting
result resource with one canonical bounded reference; GET read forms and POST
mutation routes remain disjoint. Its existing eight-entry volatile breadcrumb
stack may retain an opaque result-read href, never plan/receipt/declaration or
authority; close/context invalidation clears it. Unknown, pending and terminal
do not establish non-execution; a historical committed result does not establish
current application/readiness. Retention uses P091's existing bounded journal,
not a UI history store. Owner unavailability stays a separate read failure.

History-pressure/result-recovery amendment — adopted 2026-10-19: configuration
details and the uncertain/error path link to the owner's recent retained results
for that setting. A lost browser response or UI restart must not require copying
the reference from the preview; exact-reference GET remains a second path.
Full pages remain no-JS, the panel retains only bounded read hrefs, and neither
client resubmits a mutation, renews an approval or treats an empty/unknown result
as non-execution. Result support is presentation-catalogue data, not a repeated
template allowlist or an authority grant.

Setting details show owner history pressure. A disabling preview explicitly
discloses any export/checkpoint/prune summary before its single approval; it must
not hide archival behind a direct or ordinary write. P091 owns reservation,
durability, pending/head protection and quarantine. UI rendering neither changes
owner evidence nor performs maintenance on GET.

Each first-pair preview has an inert bounded correlation id and closed owner phase
timings, including an explicit refusal. Only that projection, never source values
or arbitrary owner prose, reaches diagnostics. Client/harness observation treats
an admitted approval and a terminal refusal/unavailable response as different
terminal states; waiting only for an Approve button cannot turn a known refusal
into an unexplained timeout. A preview refusal is not an uncertain mutation.
Controlled contention and a separately counted normal cohort are causal/frequency
evidence for their conditions only. Without the older response/trace, the original
Logging outlier remains unattributed; later successes do not explain it.

Implementation/evidence checkpoint (2026-10-19): the scoped archive/recent-result
and controlled preview flows pass real no-JS/browser-panel/application-WebView
trials; 30 fresh Logging previews per client have owner ids/phases. The final
unchanged images also pass D1 21, lookup 14+14/native13, reviewed pair15/native14
and private browser6/native trusted restores3. One hardening run failed its global
unhandled-JS-error gate and four later trials did not reproduce it. Thus the
campaign is not clean, historical outliers are not explained, and no broader
P095/release promotion follows. Full source/image/candidate and failed-trial
accounting is in
`node:docs/evidence/configuration-service-control/HISTORY-PRESSURE-PREVIEW-20261019.md`.

The managed WebView must not execute slow preview I/O on its custom-protocol
callback. A narrow public asynchronous responder serves only strict, unapproved
first-pair preview forms through one worker with at most eight queued jobs.
Saturation refuses before UI contact. The preview freezes its cookie context,
cannot publish cookies or follow an identity redirect, and is discarded if that
context changes. Recovery, approval/commit and identity transport retain their
existing ordering. This is transport responsiveness, not a new authority, retry
policy or permission to move arbitrary mutations onto background workers. Real
WebView qualification must retain both refusal traces and responsiveness under
the same controlled owner delay, without merely extending observation deadlines.

Presentation review amendment — adopted 2026-10-19: refused startup sources
preserve diagnostic `full-page`, including explicit CLI full-page, with a visible
source refusal and separate conservative launch fact, not a resolved default.
Explicit panel still requires admitted sources. Repair without UI restart leaves
the fallback launch unconfirmed; valid/current-refused sources respectively
offer `edit-source`/`repair-source`. Neither fallback nor repair changes authority,
service configuration, receipts or lifecycle state.
This bounded repair is **done** on a separate frozen candidate: actual browser
no-JS and application WKWebView exercise refusal/repair/confirmed restart;
pair profiles pass 15/14 assertions, D1 21, hardening 10 and private browser 6/native
trusted restores 3. Pins and review evidence belong in
`node:docs/evidence/configuration-service-control/PRESENTATION-REFUSAL-REVIEW-20261019.md`.
That checkpoint did not implement the next lookup row or promote broader task/platform status.

| Next bounded follow-up | Status | Completion gate |
| --- | --- | --- |
| Operation-result lookup by approval reference | done; first-pair scope only | P095-004/005 clients and P091 owner adapters pass no-JS full-page 14, browser panel 14 and actual WebView profile 13, native exit 0. Exactly four approved POSTs/two completed-response losses per profile; GET after UI restart/later writes and held-writer CLI reads do not repeat effects. Concurrent-tab proof is browser-only; forced review expiry is an owner-unit case. Unknown never proves non-execution or renews consent. Shared bounded retention is explicit. |
| Historical Logging preview and older unclassified scheduler 409s | attribution unavailable from retained evidence | Controlled current mechanisms are reproduced/fixed; missing historical response/trace/reason is not reconstructed or marked explained. |
| History pressure, recent results and controlled preview diagnosis | done in the first-pair feature scope; campaign not clean | External false before persistence, visible explicit archive, recent per-setting GET after completed-response loss/UI restart and 30 fresh previews per no-JS/browser-panel/actual WebView profile pass. See the dated Node history-pressure report; whole proposals/general retention stay partial. |
| Diagnose the hardening JS error | scoped mechanism repaired and qualified; unique historical attribution unavailable | Controlled old-loader network failures reproduce undefined rejection in 3/3 Chromium trials and real XHR aborts reproduce it in 3/3 WKWebView trials, with clean controls. The fixed loader/deadline pass browser 12/native 6, D1 21, hardening 10 normal/fault, primary pair 15/14 and private browser 6/native restores 3. Missing historical phase/stack is not reconstructed. |
| Strict-Clippy maintenance and current-base integration | done in the bounded static/code/first-pair scope | Final Node test-only source a7bc322b passes four strict profiles without suppressions, code22, fresh D1 21 and the unfiltered gate: 7868 passed/0 failed/94 ignored, none filtered. Actual browser15/WebView14, lookup14+14/native13, hardening/private/restoration and bootstrap smoke retain runtime source 0cd7b647 on verified byte-identical production images. The closed Task-Pack v1 projection preserves grammar, authority and safety reserve. A separate device-free fixture observer counterexample and retained-entry correction preserve all time/TTL limits; the original unphased timeout remains unassignable. See `node:docs/evidence/configuration-service-control/CLIPPY-INTEGRATION-20261019.md`; failed evidence and broader P091/P095/P096 or release limits are unchanged. |

The 2026-10-19 private-loader follow-up owns the initial guarded GET's Promise
and real source-configured eight-second XHR deadline. It never suppresses global
errors, retries a read/unknown mutation, weakens admission or restores a retired
shell. Current-context refusal keeps the existing data-free invalidation view.
The source/asset-pinned old/fixed cohort uses read-only JS/SRI substitution;
primary-app WebView rollback and sensitive BFCache restores are separate from
auxiliary fault-probe windows. Browser sensitive BFCache admission is not observed.
Public native APIs suffice; no SPI, unsafe exception or release fixture surface
is added. The original missing stack prevents unique incident attribution.
See `node:docs/evidence/configuration-service-control/PRIVATE-LOADER-JS-20261019.md`.
This closes the scoped defect, not P095-004/005/007, broader UX/platform gates or
release readiness, and does not relabel an earlier failed campaign.

The result-lookup candidate also passes common-image D1 21, pair browser 15/native
profile 14, hardening 10 and private browser 6/native trusted restores 3. See
`node:docs/evidence/configuration-service-control/OPERATOR-RESULT-LOOKUP-20261019.md`
for source/image pins, real downstream-response-loss injection, review corrections
and the per-file candidate map. These are focused local delivery proofs, not
conversation/accessibility/platform, historical ergonomics or release closure.

Durable rollback amendment — adopted 2026-10-19: the first-pair Node UI
presentation is ordinary `node_ui.operator_presentation`, with bundled
`full-page` default, lexical file overrides and a final explicit CLI override.
Only UI restart/fresh client navigation applies a new value; the setting owner
reports current resolution independently from its active launch presentation.
Desktop proxies that UI rather than owning another store or launcher flag.
Rollback/re-enable retains P095-007/008 and never undoes service decisions,
receipts or lifecycle facts. Manual file editing and read-only inspection are
the bounded adapter scope. Qualification includes repeated flag-free starts and
browser/actual WebView previews during active S020, separate from the paused
exact-interleaving scenario. The old invocation-only checkpoint below remains
historical evidence, not current operator guidance. See
`node:docs/evidence/configuration-service-control/DURABLE-ROLLBACK-20261019.md`.
This follow-up slice is done on the reviewed common images: actual browser and
application WKWebView pass durable rollback/re-enable, source/current-active
inspection and twelve previews each while periodic S020 remains enabled.
Independent D1, hardening and three trusted native private-view restores pass.
The deterministic busy-guard regression, not a green rerun, establishes lock
independence. Whole task/platform/conversation statuses below remain partial.

P091 and P095 share the
[Node service-control delivery contract](https://github.com/diapod/node/blob/master/docs/integration/configuration-service-control.md).
D1 qualifies full pages for Messaging `enabled` and `logging.level`: real
browser preview, file commit, application or explicit waiting, result, refusal
and recovery. D2 adds the component/configuration detail panel using the same
owner contracts after P095-002 and P095-007/008, then separately qualifies the
actual desktop WebView. Full-page D1 evidence does not complete P095-001/009.
The first D2 pair is the component view and configuration detail; moving the
conversation is outside this delivery. P095-001/009 retain their slot, history,
focus and no-panel-in-modal gates for that pair. A rejected Stimulus spike uses
the documented plain-JS fallback with unchanged owner contracts.

One linked acceptance report records separate D1/D2 status and source revisions.
Use the same operator scenario before/after; qualitative observations state
sample size and bias. D1 pages require full navigation, CSRF, no-store and
isolation from untrusted middleware fragments before exposure. D2 retains every
history, CSP/IPC, response confinement and WebView proof in this tracker.

Statuses: `todo`, `partial`, `done`, `blocked`. Rows initially started `todo`; upstream
documentation compatibility is not runtime completion. P095-007 and P095-008 are
framework-independent hardening steps. The isolated test-only spike may precede
them; production controller adoption may not. P095-001 to P095-005 and P095-007
to P095-011 form the first slice; P095-006 gates broader reuse rather than
expanding it silently. Hardening is not evidence that the workspace is complete.

Scoped implementation checkpoint — 2026-10-18: Node has separately passing D1
no-JS browser/CLI/runtime and D2 component/configuration browser/native owner
flows, including native identity-change, Back and unavailable-owner checks.
The native compatibility spike and actual caller/argument refusals
are distinct from owner/file/process evidence. The
[shared report](https://github.com/diapod/node/blob/master/docs/evidence/configuration-service-control/README.md)
records reviews/corrections, fixture and actual boundaries, restoration details,
the original cache non-observation, missing chronological ergonomic baseline
and platform limits. The subsequent closeout adds actual trusted restoration
in full Chrome configuration pages and application WKWebView HTTP/custom-protocol
top documents. The subsequent sensitive-view amendment keeps operational D1
no-JS while preventing sensitive document navigations from acquiring secret HTML.
Pinned native trials include a real one-time seed acknowledgement and trusted
BFCache restoration after normal navigation, protection-context change and owner
stop. A controlled suppressed-animation baseline reproduces a sufficient native
bootstrap stall; navigation no longer depends on animation callbacks and reveal
waits for iframe load. This does not reconstruct the exact OS trigger of the older
coarse timeout. See `node:docs/evidence/configuration-service-control/RESTORATION-BOOTSTRAP-20261018.md`;
the earlier closeout and failures remain immutable.
Rows
remain partial where their broader gates are not established by this first pair.

First-pair final closeout — 2026-10-19:

| Delivery gate | Status | Exact scope |
| --- | --- | --- |
| D1 full pages/CLI | done | Messaging enabled and daemon logging.level: 21 actual no-JS browser/owner/file/process-or-pending/restart/recovery cases on the final common images |
| D2 component/configuration pair | done | Same owner contracts in browser and actual application WKWebView, forced S020 interleaving and UI-only full-page rollback/re-enable; independent current privacy/IPC regressions |

The [final Node report](https://github.com/diapod/node/blob/master/docs/evidence/configuration-service-control/FIRST-PAIR-CLOSEOUT-20261019.md)
records the common four-image set, all failure/development capsules and scoped
review corrections. Rollback retains independent P095-007/008 hardening and
preserves owner files, completed commit relations, receipt and application facts;
it does not undo a write. The current native panel Back did not observe BFCache
admission; three separate sensitive-view trials observed trusted persisted
restores with the seed absent. The initial asleep-display attempt is blocked,
not a bootstrap failure; fresh actual qualification follows user unlock.
Closed commit diagnostics, crash-fixture preflight and public fixture
pause/idle/resume do not change production policy or repeat uncertain effects.
An earlier missing commit response is not explained by the later pass.
This closes the agreed first-pair delivery gates for P095-001/004/005/007/009/010,
not every task row below. Conversation/drafts/scroll, broader accessibility/IME,
other-platform and release campaigns remain partial. Historical baseline is
unavailable-closed and existing baseline/v1 is retained without an improvement
claim or a new bootstrap population sample.

| ID | Status | Depends on | Task and completion gate |
| --- | --- | --- | --- |
| P095-001 | partial | — | Inventory helpers; select an existing conversation/detail pair and freeze slot, history, draft lifetime and trust boundaries in the Node UI contract. Record listener/timer inventory per script, baseline measurements and rollback path. **2026-10-18:** First pair explicitly changed to component/configuration; stable slots, lifetime/trust inventory and rollback contract are recorded in Node. Historical baseline is unavailable-closed; a pinned scripted baseline/v1 is frozen for future comparisons only. |
| P095-002 | partial | 001 | Spike pinned Stimulus + HTMX in isolated browser/Tauri fixtures: swaps, reconnect, errors, history, SSE and exactly one request per action. Verify both library initialization orders, early XHR fencing before redirects/triggers and target confinement despite response-targets/OOB. Exercise the source-confirmed history options. Record adopt/reject, driver/platform and mock boundaries; retain plain-JS fallback if rejected. **2026-10-18:** Browser and actual WKWebView fixtures pass both orders, 20 swaps each, reconnect, SSE, early response fencing and native IPC checks; the final fixture actually loads response-targets and retains native results separately. |
| P095-003 | partial | 002, 007, 008, 009, 010, 011 | Implement the controller catalog and conversation/detail/return slice using the pure state modules; preserve composer, scroll and focus; retire duplicate legacy handlers, including separate chat-open and overlapping chat-history fetches. **2026-10-18:** The first pair has one Stimulus application with workspace/modal owners, bounded pure href state and final DOM-commit fencing. Conversation/composer/scroll migration and retiring its independent history fetch remain out of scope. |
| P095-004 | partial | 003, 007, 008 | Retain executable evidence for every failure row, including identity change, malicious fragments, stale authority and delayed responses; verify keyboard/IME, accessibility and reduced motion. **2026-10-18:** Real owner/browser/native primary flows and browser privacy/injection/refusal cases pass. Native identity-change, Back and unavailable-owner checks also pass; later actual BFCache admissions are retained for pinned Chrome configuration and WKWebView top documents. The later sensitive-shell amendment and controlled bootstrap fix have separate proofs; final unchanged UI/Desktop/owner binaries passed three trusted sensitive restores, policy/unlock readback, three suppressed-animation starts and seven native D2 cases with an awake display. Broader accessibility/IME and platform gates remain open.  **2026-10-19 scoped follow-up:** Recent result GET after completed-response loss/UI restart needs no remembered reference or repeated mutation. The native bounded public preview worker preserves context and remains responsive under a controlled 5.3-second owner refusal. Same-image pair browser15/native14 and private browser6/native restores3 pass. One hardening run failed its global JS-error gate; four later passes do not explain it, so the campaign is not clean and broader task status is unchanged.  **Private-loader follow-up (2026-10-19):** The scoped undefined-rejection mechanism is now reproduced/fixed with pinned old/current assets and final browser/native regressions; unique attribution of the original missing trace remains unavailable. See the Node PRIVATE-LOADER-JS-20261019 report. Earlier campaign failures and broader partial gates are unchanged. |
| P095-005 | partial | 004 | Verify browser and desktop task completion and bounded resource use against baseline; test rollback without changing domain state; synchronize Solution 001, Node UI docs, ledger and applicable MVP evidence. **2026-10-18:** Primary full-page and panel tasks pass real owner writes and controlled restart. Historical baseline is unavailable-closed and current baseline/v1 is frozen without an improvement claim; broader platform/rollback campaign remains open.  **2026-10-19 scoped follow-up:** Recent result GET after completed-response loss/UI restart needs no remembered reference or repeated mutation. The native bounded public preview worker preserves context and remains responsive under a controlled 5.3-second owner refusal. Same-image pair browser15/native14 and private browser6/native restores3 pass. One hardening run failed its global JS-error gate; four later passes do not explain it, so the campaign is not clean and broader task status is unchanged.  **Private-loader follow-up (2026-10-19):** The scoped undefined-rejection mechanism is now reproduced/fixed with pinned old/current assets and final browser/native regressions; unique attribution of the original missing trace remains unavailable. See the Node PRIVATE-LOADER-JS-20261019 report. Earlier campaign failures and broader partial gates are unchanged. |
| P095-006 | todo | 005 | Reuse the same mechanics on one existing configuration or Corpus inspection surface before extracting a general library; keep writes with their current owners and document remaining platform limits. |
| P095-007 | partial | — | Disable snapshots; purge known prior history/cache keys; add no-store/Vary and desktop propagation; cover all asset includes with integrity. Gate: pre-seeded old snapshots, bfcache, offline Back and other windows after identity change cannot restore prior content; actual browser/WebView limits are recorded. **2026-10-18:** All owning layouts disable snapshots/eval/script tags, purge only owned prior keys and carry SRI/private headers. Real browser restoration/offline/other-window and native identity-change/Back/unavailable-owner checks pass; later trusted actual BFCache admissions remove private markers in Chrome configuration and native HTTP/custom top documents with scripts enabled. Operational no-JS DOM retention is not secret classification. Sensitive shells and three actual trusted seed-view restores pass on final unchanged UI/Desktop/owner binaries after normal navigation, context change and owner stop; effective JS/nonpersistent readback and real native unlock pass separately. BFCache/memory-cache disablement is not claimed. Broader gates remain partial. |
| P095-008 | partial | — | Implement parsed fragment/response confinement or explicitly isolate incompatible surfaces; migrate inline scripts/event attributes and eval features; enforce CSP through HTTP and desktop host pages. Inventory IPC commands and enforce caller/argument scope independently of withGlobalTauri. Gate: script, same-origin src, declarative target/action/OOB and header injections cannot cross module/shell/native boundaries; framing and legitimate settings still work. **2026-10-18:** Parsed passive module admission, inline migration, self/nonce CSP and actual native caller/argument refusals plus legitimate Settings are implemented and reviewed. Executable modules require separate reviewed isolation; broader platform qualification remains open. |
| P095-009 | partial | 001 | Decide where the conversation lives: move it from `#orb-modal-slot` into `#app-main`, or record why the first slice uses another pair. Gate: opening details never stacks a panel inside a modal, and closing a modal restores focus to its opener. **2026-10-18:** The accepted first pair is component/configuration, not conversation. Stable separate modal/panel slots, local modal close and independent focus/Escape are implemented; conversation remains in its current owner without broader migration claims. |
| P095-010 | partial | 001, 009 | Implement panel representation negotiation, authorized full-page fallbacks, validated href metadata, Vary/no-store including desktop transport, and confined response effects. Gate: direct/full/fragment requests, spoofed HX headers, unwanted response headers and OOB are tested; shell IDs remain unique after navigation. **2026-10-18:** Exact dual-header negotiation, authorized full pages, closed href metadata, private headers and early/final response gates pass for the first pair. Other resource pairs/queries are not automatically admitted. |
| P095-011 | partial | 002 | Extract pure stack/epoch/generation, tail and draft predicates. Gate: bounds, drop-oldest, failed navigation, recreated-controller stale reads, safe counter exhaustion, message-count saturation, and typing after discard consent are tested without a browser. **2026-10-18:** Pure eight-entry href/opener stack, unique epoch and non-wrapping generations have focused tests and browser bounds/refetch proof. Tail/draft predicates belong to the deferred conversation slice. |

Closeout qualifier for P095-004/005/007/010 — 2026-10-18: actual BFCache
observations supersede the earlier non-observation only for their pinned
engines/transports. A current-build scripted full-page/panel walkthrough is
not the missing historical ergonomic baseline. Fully disabled page JavaScript
cannot execute the restoration guard. The later accepted sensitive-view amendment
therefore prevents sensitive HTML from entering such a document at all, instead
of claiming that operational no-JS DOM cannot be cached. It also supersedes the
earlier unexplained-bootstrap implementation gap with a retained controlled
counterexample and bounded fix, not retrospective attribution of every timeout.
These broader rows remain partial; consult the restoration/bootstrap follow-up
for current evidence, cache axes, historical refusal limits and platform scope.

Final review amendment — accepted 2026-10-18: configuration participant readiness
is a separate authorized no-store JS fragment. Initial full-page/panel HTML has
only a fixed placeholder and no participant id/status/reasons; ordinary
configuration navigation/forms remain no-JS and do not wait for readiness.
The UI never replaces fields in the configuration owner's inspection DTO.
Locked-key guidance uses `participant-key-locked` without private model data.
The scoped configuration no-JS privacy gate is therefore closed by construction,
not by browser BFCache policy. Native iframe provisional/commit/failure codes
remain unavailable through the approved public boundary; no SPI is authorized.
Frequency samples are independent current measurements, not historical causes.
The lost-code historical CLI refusal is closed as `unattributable`; future CLI
failures have closed machine codes retained by the harness. The pre-change
ergonomic baseline is `unavailable-closed`; a frozen current `baseline/v1` is for
future comparison only. These dispositions close bookkeeping, not broader task,
human-usability, native instrumentation or release gates. See
`node:docs/evidence/configuration-service-control/REVIEW-CLOSEOUT-20261018.md`.

S020 reliability follow-up — 2026-10-18: the configuration consumer's lost
disable after remove/start/false between equal false observations is reproduced
through normal local HTTP and corrected against its application fence. This is
not a UI retry, a longer timeout, a changed enable/stop contract or proof of the
snapshot-less historical attempt's exact cause. D1 regression and the
differential control are retained in
`node:docs/evidence/configuration-service-control/S020-TIMEOUT-20261018.md`;
whole P095/platform/release status remains unchanged.

## Open Questions

- Which existing conversation/detail pair avoids introducing new domain endpoints?
  P095-001 owns this selection; a mocked backend must be labelled as such.
- Does the pinned Stimulus integration simplify maintenance in practice?
  P095-002 decides; do not substitute a broad framework migration on failure.
- Should the conversation leave the modal slot for the main surface (P095-009),
  and does that change the operator console as well as `/app`?
- Can the desktop host drop the global convenience API without breaking existing
  native integration, and which command/window/frame permissions are required?
  P095-008 must resolve actual IPC authority separately from that flag.

### Participant session adapter tracker — 2026-11-06

[P098 §8](098-alpha-ui.md#8-participant-access-contract-memarium-and-whisper)
requires the UI service to convey its verified participant session without lending
operator authority. P024-009 owns the shared contract and P024-010 its host verifier;
P095 owns this producer and presentation lifecycle. Its new restricted adapter
can be qualified independently of local-primary/legacy route migration; consumer
routes still require their own migration and runtime evidence. The existing
private-view and confinement rules still apply. P098 and domain UI completion are consumers, not
prerequisites of this adapter.

**DOK-11 candidate.** For [P015-018](015-nym-certificates-and-renewal-baseline/participant-bootstrap-mandate.md#operations)
use the supervised session owner for each of the four independent
operations. Discard forms and selection bindings on authority change.
Never hold a challenge open across the offline ceremony. Read the
committed outcome under fresh admission after reconnect. The limited
login and stop forms acquire no mandate powers. Repeat BM02, BM04 and
BM07 through P015-010 without making P095-012 depend on that consumer.

**DOK-09 candidate.** For [PP05–06](015-nym-certificates-and-renewal-baseline/participant-publication.md#handoff)
clear participant selections and private results on session loss.
On return, require fresh read authority. Present transport and
each relay's admission separately. An unknown attempt permits
reconciliation only. A 401 must never trigger local resubmission.

#### Limited participant login

The verified supervisor selects one enrollment, a read deadline and an
optional independently approved stop deadline no later than the read
deadline. Start the [P024 login window](024-capability-passports-and-network-ledger-delegation.md#represented-participant-admission-v1)
when issuing that one-use approval. Display the 30-second ceiling and
explain how to request a new sign-in. Keep the manager out of the
limited request handler. A failed proof consumes the approval without
issuing a session or identifying the cause to the browser.

On contention wait at most one second per installation acquisition.
Before consumption, return a retryable busy indication and preserve
the same form and deadline. Never replay a password. Run the derivation
outside the installation mutex under a per-enrollment guard. Recheck
the current supervisor, generation, slot and time under the owner before
consumption. Bind the session and install only separately approved
purposes in that same critical section. Erase owned password buffers
after use. A storage, clock or dependency error incurs no strike.
Authentication failure on an otherwise valid passphrase slot counts as
a mismatch, including indistinguishable damage to the authentication tag.

Count failed interactive custody proofs per enrollment across login,
explicit Vault unlock and UI reconnections on the running host. Five
failures within ten minutes start a full five-minute cooldown. A blocked
request cannot extend it. Clear the count after successful verification.
This local Alpha policy is volatile across daemon restarts. The legacy UI
applies the same timing rule to its separate unlock history.

Abandoning the last handle retires a pending login or bound session at
the next owner observation. Queued module results cannot keep a session
alive. A single HTTP connection closing does not mean logout. Require
explicit revocation when switching and release the final holder on
supervised shutdown. Other active sessions remain independent.

| ID | Status | Depends on | Task and completion gate |
|---|---|---|---|
| P095-012 | partial | P024-010; P095-013a; P095-014 | Cover AS04 and AS11, including stop-all across key lock transitions. Produce the P024-009 admitted context from the verified session through the authenticated UI/host port; preserve participant/operator separation in the daemon client. Bind pending work to identity/session generation and invalidate on logout, expiry, switch or revocation. Prove O/P/Q, forged body/header IDs, bare control credentials and delayed results in browser and supported native transport using a bounded host fixture. No UI-stored domain grants or generic browser signer. Supplies P098-004b/005b/006/009/012/014/015 and P013-DFR-003; those consumers do not gate this task. Node `47ae5379c` tests limited work projection and stale form refusal across the private port. Node `317d62055` exercises two enrolled sessions on a running daemon through the limited channel and P095 screen. It covers session mismatch before reservation, a delayed page after reselection, grant replacement, stop across both key transitions and release after logout or shutdown. Node `15c2be545` also checks the explicit request proof, renders the limited form and returns through browser history to a fresh selection in Chromium. HTMX reaches the installed owner across both key transitions. Logout rejects a stale form and clears the view. Node `4a4192307` binds the limited presentation to the verified read and optional stop generations. The UI checks them before and after rendering and on HEAD without opening work. Chromium exercises the probe on scripted blur and focus across both key transitions and gets a refusal after logout. Node `9fa5547e5` adds actual loopback HTTP login, CSRF and browser isolation for two enrolled participants. The limited session checks the credential on the installed owner. Q sees an empty list and loses the view when its permission is replaced. P retains both stop actions across key transitions. A busy probe returns 503 without a presentation reference. A later successful check can reveal the same document. Supervised launch, enrollment, grants and lifecycle commands are test controls. Node `4321f150d` moves the one-use approval and shared login/unlock budget to the installed owner. Tests cover read-only launch, stale UI replacement, held output across a new login and listener shutdown without explicit logout. Chromium exercises keyboard interaction, viewport changes and focus loss between staging and DOM commit. The P/Q witness at Node `d096c6e62` reopens a [fresh installation](007-pod-identity-and-tenancy-model.md#fresh-installation-custody) after the provisioning process exits. Node `796e1f071` holds P's read before projection and rendered replies before HTTP release. Replacing the read grant, logging out or replacing the stop grant after a successful stop leaves P with an empty 403. Q refreshes throughout. Node `b799ef965` connects the installed owner to the restricted listener through `participant-ui-host`. In a separate process, the test manager uses only public APIs. P stops two distinct operations across key changes while Q has read permission only. A fresh full-read session after reopening the installation confirms both stops on the original work references. Managed deployment, other AS04 changes and native transport stay open. No BFCache hit is claimed. |

### Separate daemon clients and the initial local-primary profile

P098's first home slice admits the session subject matching an explicit local
operator-role binding, even when other participants exist. The sole-participant
rule is a versioned legacy compatibility branch only before that role model is
activated; it is never a fallback for missing role data. This does not establish
independent-participant access. The client API
separation below can precede P024-010/P095-012; the later participant-context
adapter must use the same restricted participant-facing interface.

| ID | Status | Depends on | Task and completion gate |
|---|---|---|---|
| P095-013 | todo | P095-013a; P095-013b; P095-013c | Complete the separate client/state foundation, Alpha route migration and remaining legacy participant-route migration. 013a alone supplies no host authority; 013b qualifies only its explicit Alpha route set. Keep P095-012 independent-participant evidence separate; close this aggregate only when every existing route disposition is resolved by 013b/013c. |

P095-013 has three independently reviewable subgates. New code uses the restricted
boundary immediately; existing routes migrate through an explicit inventory rather
than an unreviewed alias of the old client. Public render/configuration values may
be shared; middleware extensions, closures and constructors must not carry operator
authority into participant state. State separation does not itself authenticate a
participant or grant a domain operation.

| ID | Status | Depends on | Task and completion gate |
|---|---|---|---|
| P095-013a | done | accepted Node UI guard contracts | Establish separate ParticipantState/OperatorState and narrow ParticipantDaemonClient/OperatorDaemonClient ports at a minimal existing module or library test seam. Compile one Router for each state before composing services; participant FromRef, captures, extensions and public constructors expose no privileged transport escape hatch. Include positive compilation controls and forbidden-extraction tests; confirm compiler tests are discovered. No full router migration, live host calls, production AdmittedParticipant construction or general library/framework extraction is required. This type boundary consumes accepted guard semantics; full surface conformance P095-014 joins live routes later. Node `78ddf0e69`, `node-ui/src/lib.rs`. One composed-service test, one positive compilation and six discovered negative compilations. No live authority claim. See Node `9f1fd769d`, `docs/implementation-ledger.toml` (`node-ui-support`). |
| P095-013b | partial | P095-013a; P095-014; P007-LP-001; existing Node UI operator/participant guards | Implement the restricted role-aware local-primary adapter and migrate the explicitly enumerated Alpha route set: /app, its private fragments and contact/chat/P097, attention/history and protected local Responsibility destinations, including their readback/actions. No bound handler, middleware, extension or captured state may access the old privileged client. Match session subject to explicit operator role; sole-participant inference is confined to the declared pre-migration model, never missing/corrupt role data. Adding P/Q preserves O; unsupported actors receive typed refusal. Pin route/extractor/transport coverage, preserve existing protected access, and qualify revocation and browser/native regressions. Inventory remaining legacy routes for 013c; they are outside this completion claim. Any new Alpha-bound destination must first satisfy this boundary. Independent actor admission remains P095-012 and the domain owners. [Local-primary presentation continuity](#local-primary-presentation-continuity) is the first part. Node `e982481bd` binds independent history, proposal and preparation logins to restricted P097 listeners. A separate manager process reopens the signed synthetic installation and rejects an unselected enrollment. A new read-only login restores the reviewed or uncertain state after restart. Restricted route/client migration and conformance remain open. |
| P095-013c | todo | P095-013a; P095-014; P007-LP-001; existing Node UI operator/participant guards | Share the route partition with 013b and migrate the remaining legacy participant routes and their guards/extractors to the restricted state/client boundary, preserving supported behavior and protected access. Until migrated, keep them outside Alpha composition with their existing explicit guards; no broad operator transport may become reachable from an Alpha handler. Record exact route dispositions and regressions. Disabling a supported route merely to close this task is not completion. This can proceed alongside 013b, retains the whole-application separation obligation and does not block delivery of the qualified Alpha route set or the independent session adapter. |

#### Local-primary presentation continuity

The local UI host uses the authenticated control read
`GET /v1/host/identity/participant?view=local-primary-v1`. Its closed
projection contains the selected subject, the P007 selection model and
opaque occurrence, and key state. A legacy singleton is a positive choice
of the legacy model. An unassigned role has no subject. Missing role data,
an unknown view, an obsolete response or a lost witness cannot authorize
a user read. Keep the existing unqualified administrative read separate.
No module acquires this view through the buyer reference.

Pin the session only while acknowledging a successful welcome repair or
key entry under the same subject and selection. Check both again before
a protected read and on release, after collecting bounded HTML. An
unbound cookie cannot acquire a selection at first use. Unrelated
enrollments preserve the selection. Reassignment away and back to the
same person, or reopening the role owner, requires a fresh session.
Only the opaque presentation reference may reach the browser. The
occurrence grants no action, survives no owner restart and supplies no
independent-participant identity. Domain actions still require live checks
at the owner. Streaming and native restoration need their own witnesses.

Compose the local-primary router before merging it into the UI. The
host authenticates the session. The context probe, Contacts list,
chat modal and history refresh accept a probe or one read for the
matched route. The handler receives a renderer and, only for
guarded fragment content, a single-use read. It gets no control transport, caller credential, raw
session table, owner selector or inherited request extension other than
the matched route. Rendering may use a CSRF token without retaining the
security owner. The host checks the subject and selection again before
reading the owner. Filter membership rows by the same subject before
ranking contacts. A failed check during a read invalidates that exchange
even if the key becomes available again before release.

For contact search the host owns the modal, result query and explicit
addition. Treat a submitted form as a selector. Repeat the bounded
invitation-only lookup using the original query and compare the selected
handle, node, route and label with a current result before saving. Keep
the lookup index separate from the raw handle. Discovery does not grant
transport authority. A node route must name the same node. A routing
subject requires its own ID. An incomplete or unsupported route grants
no action.

The contact write and membership append are separate effects. Bind the
owner and actor of the local contacts membership to the current session
subject. Check the selection before lookup, each write and release.
Allow one attempt per effect. A contact result must match the request
before using its ID in the membership append. Report success only when
the returned membership matches that subject, contact, class and local
basis. Distinguish an uncertain save from a saved contact whose membership
is unconfirmed. Losing the selection withholds the response without
undoing an earlier write. Independent participants require separate
admission and isolation of the contact store.

For the local primary role, resolve an exact contact in the local contact
catalogue before querying Messaging or attempting a mailbox fallback.
Use only that contact's keys. A page of contact-display memberships is
neither a conversation grant nor an exhaustive set of contacts.
Keep history reachable after passport withdrawal under the existing
[P032 display rule](../60-solutions/032-local-relationship-layer/032-local-relationship-layer.md#contact-display-read-and-independent-choices-p076-032-2026-10-18).
An unresolved contact has no poll target or composer. A transient failure
must not replace earlier messages with error text. Losing the session
or selection still invalidates the entire view.

Send and mark-read are separate POST actions on this router. Validate
the browser origin, explicit CSRF proof, form size, encoding and
private-content request. The host keeps the form. The renderer can
request its execution once, without changing its fields or purpose.
Derive the recipient from the resolved contact. For mark-read, require
one incoming mailbox row in that conversation and use its message
identity and mailbox. A submitted mailbox can only corroborate the row.

Recheck the session and primary selection before resolving the action,
immediately before dispatch and before releasing the modal. An observed
change before dispatch prevents the write. A change after dispatch
withholds the response. The Messaging owner may already have acted.
Do not replay these POSTs automatically, including after authentication
failure or redirection. On an uncertain result direct the user to check
the conversation. This UI check cannot make the owner commit atomic
with role changes.

Bound both queued and active exchanges, expire unfinished work and
refuse saturation without falling back to the operator client.

The archive panel, its actions and its downloads additionally require
a current, active, locally issued operator binding for the selected
participant. Verify both signed documents and reject imported or revoked
records. Hold the exact signed node acceptance across the exchange.
Recheck this binding and the primary session before reading private data
or dispatching a command and again before releasing the complete result.
A replacement for the same participant cannot complete the exchange.
Withholding the result does not undo a command already dispatched.

Keep the passphrase and validated form on the host. A panel action
requires a guarded private-content request. A native download POST can
return a buffered attachment without that selector. Both require browser
origin and CSRF proof, a closed form for that purpose and a single
dispatch. Bound the daemon archive response to 16 MiB. No archive
operation is implied by a request for the empty shell. Other user
routes and independent participant sessions require their own checks.

The authenticated local-primary home document (`GET /app`) exposes
navigation, placeholders and form protection. Even a fragment selector
on that route must not dispatch a lookup. Check the live session and
primary selection before serving the document and again on release.
Missing session enters setup. Do not synthesize counters, sync status,
health, messages or actions for services that have not reported them.

Serve identity and Messaging preparation independently through
`/app/fragments/home/identity` and `/app/fragments/home/readiness`.
Each requires the sensitive-view gate. Identity requires the same
protected, unlocked participant. Readiness also requires a current
issued-local operator binding. Verify the same binding before releasing
the result. Match the P097 preparation revision, response contract,
subject and both roles. Missing binding offers setup. Unavailable
evidence gives no readiness claim. Only a deferred, unfinished
preparation offers the existing P097 resume action. Returning to home
never submits it. A session change discards pending responses.

This boundary covers the shell and those two fragments. It leaves
onboarding decisions with P097 and does not qualify adjacent rails,
independent sessions or native restoration.

#### Local-primary Messaging preparation

The P097 setup form and its status at `/app/welcome/messaging` and
`/app/welcome/messaging/status` require the same protected exchange as
the readiness fragment. An ordinary navigation receives an empty shell.
The host selects the admitted participant and checks the same signed
local operator binding before the read and before release. Missing or
mismatched readiness cannot expose the node contactability draft.
Setup status may include a bounded observation of that participant's
setup actions. The audit observation alone grants no action.

On the separate supervised review listener, a private POST to
`/app/welcome/messaging` requires the current participant session, both
history and proposal grants, browser origin, CSRF and a single-use form
bound to the displayed checkpoint. A confirmed proposal redirects to
the private GET. Show the contact and route only on a matching current
review. Reloading after an uncertain reply reads history without repeating
the command. This listener cannot approve setup.

Show one contact choice, review or recovery decision at a time. Back
to contact selection uses the same protected POST and a 303 response.
It consumes all displayed selectors, including approval. It cannot
submit a proposal, change the deferral choice or start a setup step.
Do not accept contact data on this request.

For an explicit change from a displayed review, keep only the contact
choice and its matching operation in the transient edit form. Discard
this form on use, document navigation, session loss or after five
minutes. Redirect without extending the deadline. On the private read,
restore the choice only if the entire operation is still current for
the same authorized session. A new review requires a separate proposal.
Going back from recovery offers a fresh choice without contact details.
Neither browser history nor a resume pointer may store the form.

A distinct manager-selected preparation launch on the same path also
requires the original setup approval grant. Display confirmation only
for a matching, unstarted review. Keep the exact choice and operation
at the owner. Require a separate single-use selector, origin and CSRF
on approval. A fresh document or a changed session cannot reconstruct
the form. Redirect to private history after a confirmed command. Loss of
the reply permits a read and cannot start another effect.

The manager may instead launch the supervised onboarding view with
an additional grant for the participant's setup choice. On that same
private GET and POST, offer only the inverse of the current choice.
Keep the comparison version and participant at the owner. Require the
original grants, origin, CSRF and a separate single-use selector. Compare
the full decision history before changing it, including intervening
changes back to the same value. A stale form cannot change the choice.

While deferred, show history and Resume. Do not offer a proposal or
approval. Deferring discards unsaved inputs and browser confirmations.
It preserves prior effects and review deadlines. Resume changes only
the choice. Redirect to a private read after success. If the reply is
lost, recover by reading the current choice without replaying the POST.
The other supervised launches cannot acquire this grant by navigation.

The supervisor can separately authorize a local receipt check in the
onboarding login. Display the action only for an owner-selected uncertain
step while setup is active. Bind one fresh selector to the displayed
card and consume the host form on use or after five minutes. Never
accept a position, operation reference, attempt number or digest from
the browser. Require the same protected POST, original session, grants
and Vault lease. A changed history requires a new display.

After a confirmed check redirect to a fresh read. Only matching owner
evidence can confirm the earlier step. A missing receipt leaves the step
uncertain. The check cannot start or repeat a setup step, contact a
remote issuer or publish a contact address. Reload and Back can read
the result without repeating the check.

A separate supervised login may also grant P097 service continuation.
Name the exact setting and disclose the effect on this node. Use only
the first incomplete step of the current review. Offer no change after
an uncertain start. The user must check the receipt first. The first
Messaging decision after a public listing keeps its separate permission.

Each explicit approval of a setting consumes the form. Match the action
and selector, the displayed active disposition and the approved history.
An intervening defer and resume invalidates the form. P097 compares
the history again when reserving the attempt. Only the owner may supply
the ticket and previous attempt. On a missing reply, reopen history.
A confirmed setting neither proves service readiness nor starts the
next step.

The supervised contact view on `/app/welcome/messaging` requires
[the P097 contact grants](097-fresh-identity-onboarding-and-messaging-readiness.md#public-contact-challenge-after-catalog-enablement).
Show the selected node and eligible history entries before discovery.
Only an explicit choice may request a provider review. Keep the provider
selection, ticket, operation and review binding on the host. Match the
returned node and exact reviewed operation before displaying the entered
contact, delivery target, purposes, participant, verified service,
passport and verification window. Discovery grants no permission to send.

Use distinct single-use forms for sending and redeeming a challenge.
Accept only the local selector, action and CSRF proof, plus exactly one
eight-digit code for redemption. Never return the code. A stale selector
cannot authorize a new action. Back, reload and a missing response must
not repeat a command. Return through a protected read and recheck the
owner before displaying progress. After a challenge starts, do not offer
another send. Withhold code entry after an uncertain redemption.
Confirmation leaves the public listing unstarted.

A separate supervised login on the same path can offer [public
listing](097-fresh-identity-onboarding-and-messaging-readiness.md#publishing-one-controlled-handle).
Disclose this possibility before passphrase entry. The verification
login cannot grant it. Reuse the protected selection, single-use form,
redirect and expiry rules above. Only the explicit review shows the
verified contact, participant, attestor, invitation route, destination,
use and validity. Do not copy those fields into form controls. Offer
publication only when the owner supplied approval for that exact review.

After a lost reply show the uncertain step. A separate POST can check
the stored entry in the local catalog. It cannot publish a replacement.
Once publication starts, stop offering edits on the listing screen.
Only exact confirmation can unlock the first Messaging change.
Name that change on a separate form. No GET, Back or reload may perform
any of these effects.

For POST to `/app/welcome/messaging/defer` or
`/app/welcome/messaging/resume`, require the private representation,
browser origin and CSRF proof. Reject any remaining form fields. The
matched action determines the choice. Only the host may send it to the
P097 owner for that participant, at most once per admitted request.
Check the session and binding before dispatch and on release. Withhold
the navigation on a lost witness. An uncertain reply requires a fresh
read before a person decides to retry. The guarded redirect follows
only an exact recorded acknowledgement. Losing a reply cannot undo a
decision already made.

The setup submission at `/app/welcome/messaging/complete` shares the
private representation gate because validation can return the same
form. The settings transaction, its background execution and issuance
still require separate authority review and migration.

#### Local-primary notification rail

For the local primary, the host owns the sensitive notification
fragment, the page POST and the decision POST. Read the selected
user's unread P057 page first. Fill remaining places only from the default operator's
existing invitation, contact-request and mailbox-open delegation.
Select operator rows through the [P057 primary action page](057-user-and-operator-notifications.md#page-and-continuation).
Resolve the review context only for returned IDs, under a single
bounded deadline. Require the original recipient, admitted family,
delivery, version and still authorized action references. Never expand
the action set from detail. Inconsistent detail withholds the panel.
Keep at most eight rows. Check both the page and each row against
their intended recipient. A missing required page, conflicting
identity or ambiguous selection invalidates the combined view.
Use the owner's observation time for attention and action expiry.
The rendering port receives display fields and host-derived links.
Never follow target paths supplied by notifications. A responsibility
notice for the subject may link to the corresponding local case.

A wake-up carries no notice content or authorization. Before acting,
require browser form protection and rebuild the current eligible list
for the same session. Match the exact notice, action and version.
Recheck the primary selection immediately before dispatch and before
releasing refreshed content. The P057 owner checks the decision.
Dispatch at most once per admitted form, even after authentication
failure. If the result is uncertain, inspect the current inbox before
a new decision.

The compact view is a shortcut. Offer separate personal and delegated
walks at `POST /app/fragments/notifications/page`. Each uses the
[P057 continuation](057-user-and-operator-notifications.md#page-and-continuation)
for just that selection and filter. Keep cursors in protected forms.
Never take a recipient or an operator route from the browser. Show an
exact unread count only for the chosen selection. Indicate uncertainty
when the owner cannot supply one. Keep continuation available across
empty intermediate pages. An elapsed decision can remain visible
without its command. Handled and history views allow navigation only.
The check before a decision on a later page must reconstruct that
same eligible page. A changed or expired walk requires a fresh read.
Keep independent participants and native presentation under their own gates.

#### Local-primary responsibility cases

Keep the case list, inspection and subject actions reachable through
the [AS12 routes](#conformance-cases), including after a notification
is handled or the issuing category is disabled. A case link only
selects a destination. Require the current participant session and
local-primary selection independently of the link. The initial shell
must contain no case data and must not request operator navigation.

The restricted handler can ask for one presentation of the matched
route. The host resolves the subject from the session, checks the
participant context, looks up the case in that subject's list and
checks the inspection against the returned revision, policy and object.
The request supplies no actor, policy, object or arbitrary command.
Use the matched case ID as one encoded path segment. Acknowledgment
and appeal use the revision, decision ID and reasons digest reviewed by
the subject. Only appeal supplies a reason. P051 remains responsible
for admitting the transition and for its time and effect boundaries.

Check the live selection before requesting the signature, compare the
returned command with the entire request and check again just before
forwarding. Each signed command gets one attempt, including on an
authentication failure. Invalidate the exchange on an intervening
authority loss. A fresh inspection and the final presentation check
guard the response. After a confirmed command, the inspection must
reach at least the revision returned by the owner. Show a refusal
code with the refreshed view when the owner denies the command.
An uncertain result requires inspection before further action. Neither
approval nor a transport response establishes that an effect was applied.
Independent subjects still require P051-019 and P051-020.

#### Local-primary event stream

`GET /app/events` is a host-mediated wake-up channel for the current
local primary. Authenticate and bind the presentation before opening
the daemon stream. Recheck it on opening, before each invalidation
and on an idle timer. Losing session, key access or primary selection
ends the stream. Disconnect cancels the upstream even in silence.
Bound stream lifetime, frame size and concurrency separately from
ordinary reads. Reconnect through the same admission checks.

Accept only complete, unambiguous frames. For P057, require the
v2 invalidation for the session user, or the distinct v2
`primary-action-state-changed` invalidation for the default operator.
Neither a full operator event nor an unclassified count can wake
this panel. For the primary's local Messaging invalidation,
require the mailbox change contract and service. The latter carries
no independent recipient binding and grants no independent
participant feed. Emit only the corresponding wake-up name and
`{}`. Discard counts, identifiers, times and upstream diagnostics.
No wake-up grants a read or confirms a decision. A missed wake-up
can be recovered by rereading the owner's authorized projection.

### Alpha surface conformance v1

`alpha-surface@v1` is the P095-014 contract gate. It applies the
[sensitive-view amendment](#sensitive-view-amendment-accepted-2026-10-18)
and [panel contract](#panel-link-and-fragment-contract) to new surfaces.
It does not install a handler. P098-001 inventories **each** method, path
template, audience, owner, representation, form/action, fragment target,
allowed transport, authority profile, private fields and applicable case IDs.
Each route has one owner, one request class and an explicit set of response
classes per representation. Require positive and negative evidence per
supported combination, including the actual transport. An unlisted mapping
or unsupported profile refuses before owner access. Apply the private guard
before panel or module selection. Keep downloads under their separate
export contracts. A static asset or test
fixture cannot qualify a route.

#### Routes and representations

| Request class | Allowed output and owner |
| --- | --- |
| Navigation GET/HEAD, including `/app` | `shell` with neutral bundled navigation and explicitly public P091 values only. Keep route authentication even when the bytes are public. No private projection, counter, personalized permission or owner read. HEAD is bodyless. |
| Non-sensitive full navigation and redacted configuration GET | `full` under the declared audience and existing D1 policy. Public and operator models stay separate. Private readiness, unpublished overrides, custom labels, diagnostics and provenance require their own authorized representation. |
| Classified private GET/HEAD | Direct navigation returns a data-free shell. A protected content GET may return one `private-fragment` for one registered owner slot. Split identity, availability, Resume, attention and activity. Reject duplicate selectors. HEAD never exposes a private body. |
| Private local query POST | `private-fragment` or `limited-card` for the authenticated subject under the declared read effect. Keep owner references in the protected body. A query that advances owner time declares that effect. No implicit external observation. |
| Explicit action POST | `outcome` or `limited-card` after interaction and live owner checks. Result lookup uses a fresh authorized query. Preserve the operation identity after an uncertain response. |
| Paired detail GET | Authorized full representation or confined `panel` for one declared pair. A sensitive pair still requires private admission. Never turn a selector error into a sensitive full page. |
| Supervised module response | `passive-fragment` confined to the admitted mount, inside the applicable privacy boundary. Host mediates all module routes. No executable module page or privileged bridge in this class. |
| Optional observation | Bounded `observation` over the owner-approved P082 read or read-next carrier. Only a declared protected slot consumes it. No acquisition or recording authority follows from viewing. |

Owner DTOs stay separate. Keep typed outcomes, authoritative lookup hints,
permitted actions and validity on their owner projection. Project only
fields admitted for the current subject and return context. A global shell,
client cache or notification cannot become an activity journal. Preserve
each owner's time, identity and activity bound. Show unknown only for
already disclosable metadata. Losing a source invalidates that projection,
while losing the session invalidates all private projections for the session.

#### Conformance cases

Each row names the reusable mechanism and the evidence still owed on the
target route. The implementation paths below are relative to Node. Existing
P095 rows retain their recorded scope and status.

| ID | Exercise and required result | Mechanism and evidence owner |
| --- | --- | --- |
| AS01 | Direct navigation, HEAD, refresh and no-JS with distinct P/Q and operator canaries. Inspect the document, attributes, embedded state, preload, owner requests and response headers. No private models or reads. | `node-ui/src/private_views.rs`, P095-007 and P098 home owner. |
| AS02 | Require one `X-Orbiplex-Private-Content: v1` on classified content requests. Document and iframe selection, a forged selector alone or an unbound template cannot reveal content. Sensitive actions without the guarded representation have no effect. | `private_views.rs`, `security.rs`, P095-008 and the registering owner. |
| AS03 | Vary on representation selectors, retain private no-store and the current presentation context. Seed obsolete HTMX entries. Test browser Back, actual BFCache restoration where available, offline restore and a second window across session change. No stale DOM, snapshots or response reuse. | P095-007, `presentation_context.rs`, `orbiplex-privacy.js` and `orbiplex-private-views.js`. Record unavailable engine evidence explicitly. |
| AS04 | Delay owner read and DOM update independently. Change subject, role, source, permission, instance or selection. At each boundary discard only the affected late output. Clear on logout, expiry or failed context validation. | P095-011 epochs, P095-012 and 013b/c actor checks, P024 live binding and the final presentation fence. |
| AS05 | Require single exact `HX-Request: true` and `HX-Target: orb-detail-panel` for a registered panel. Verify full-page href, target, effects, duplicate headers, failed navigation, stale completion and bounded history. | P095-010/011, `node-ui/src/panel.rs` and `orbiplex-panel-state.js`. The first pair establishes no other pair. |
| AS06 | Reject active content, OOB, target escapes, unexpected headers and native commands in passive fragments. Disconnect or re-admission discards late results. Swaps and remounts neither grant execution nor replay commands. | P095-008, `fragment_admission.rs` and P080-049 for represented calls. |
| AS07 | Without JS keep navigation and admitted non-sensitive full pages usable. For sensitive material give a safe shell and supported alternative. Verify browser HTTP and each supported native HTTP/custom transport separately, including CSRF, headers, history, unlock and command scope. | P095-007/008/010 and `node-desktop/src/main.rs`. Require managed JS and nonpersistent configuration on native. Refuse unsupported transport. |
| AS08 | Public settings include only classified public values. Operator diagnostics and participant choices never cross audiences. Render P091-resolved host theme tokens through the host stylesheet under unchanged CSP. Refuse raw CSS, selectors, URLs and active values. Verify unthemed recovery and visible refusals. | P091 composition and P098 theme consumer, P095-008 CSP. P095-015 stays deferred. |
| AS09 | Exercise a partial publication, pending decision, typed denial and lost reply. Separate transport, admission, consent, first-hand receipt and retention. Return by owner reference. No inferred success, replay, global history or fabricated empty activity. | P098 per-owner adapters, P015 and P035 for Whisper. Use independent owner fixtures for Messaging, notifications and other outcomes. |
| AS10 | End a dependency or revoke view access during loading. Distinguish locked, loading, unavailable and empty. Check that unavailable, private and suppressed entries expose no unauthorized counts, labels or capability hints. | P098 projection and each disclosure owner, P095-012/013b restricted clients. |
| AS11 | With a still-authenticated participant and locked key expose only work code, deadlines and stop-all. Recheck session, subject, operation, CSRF and live stop permission. A lock transition alone preserves that form in either direction. A session, subject or grant change rejects it. No filters, label, content, observation or private result. | P095-012 limited representation, P015-011-LOOKUP and P035 stop. Require B25 on independent participants. |
| AS12 | Exercise `GET /user/responsibility`, `GET /user/responsibility/{case_id}` and `POST /user/responsibility/{case_id}/actions`. Keep protected inspect/appeal reachable when a category disappears. Preserve owner refusal and distinguish approval from receipt. No operator fallback. | P051-019/020, P095-013b/c and P098 protected navigation. Existing operator-backed cases do not qualify P/Q. |
| AS13 | For admitted Sensorium Web and BrainFlow observation, exercise lease loss, source change, reconnect and view teardown. Reject stale frames, bound cursor and sample work. Never start, resume or acquire on render. Stop of observation cannot imply device cleanup. Deny unsupported profiles. | P082 observation, P084 Web, P096 BrainFlow and their P098 adapters. Require separate acquisition, consent and cleanup evidence. |

P095-012 owns the missing shared current-session and limited-card path.
P095-013b/c own the restricted adapters and route partitions. A new pair,
private model, browser or desktop surface must demonstrate its cases before
consumer closure. A missing shared confinement, history or lifecycle mechanism
blocks the affected route pending its P095-007/008/010/011 owner fix and
regression. Record exact route witnesses there. No per-application bypass.

### Alpha surface conformance and advanced styling tracker — 2026-11-06

Existing P095-007/008/010/011 rows retain their partial statuses. Their accepted
contracts apply to Alpha, but neither an unspecified "applicable output" nor
old operator-route evidence qualifies a new participant surface. P095-014 freezes
an independently reviewable conformance profile; P098 owns exercising it on its
new routes. P095-015 is a later styling admission decision, outside Alpha V1.
Neither task depends on P098 completion. P091 still owns declaration composition,
provenance and activation; these rows do not define another configuration system.

| ID | Status | Depends on | Task and completion gate |
|---|---|---|---|
| P095-014 | done | Accepted P095 private-view, fragment, representation and lifecycle contracts | [Alpha surface v1](#alpha-surface-conformance-v1) freezes exact route/representation classes, owner DTO boundaries and case IDs for public initial shells, private fragments, context/cache/history fences, passive modules, no-JS and browser/native transport. Identify reused accepted outputs and their evidence limits without closing unrelated partial rows. Include public versus operator/participant-private configuration metadata and CSP-compatible host theme delivery. Map each case to its existing mechanism and owner evidence; any missing shared mechanism requires a named P095 runtime prerequisite before consumer closure, not an Alpha-specific replacement. A profile freeze is a contract output; new-route runtime evidence belongs to its consumer. Name cross-owner conformance laws for typed outcome/readback, owner-bounded activity, private availability and authority/source/session invalidation without merging their state machines. Bind route cases for Responsibility protected access and optional P082 Web/BrainFlow observation; unsupported profiles refuse. Shell or fragment lifecycle never implicitly starts acquisition, repeats an effect or grants module execution. |
| P095-015 | deferred | P095-014; existing P095 surface-admission contracts | Freeze the admission/isolation profile for a future operator CSS package and synthetic preview: resource/network bounds, privileged-control protection, private-view lifecycle, browser/native behavior, failure refusal and unthemed recovery. Decide the actual permitted style surface; namespaces, signatures and CSS layers alone are not confinement. Record a refusal if no proposed profile preserves these boundaries. P098-013 may implement only an admitted profile; this task supplies no V1 CSS permission. |

## Next Actions

Land P095-007 first: it removes an existing history exposure and does not depend
on the framework decision. Start P095-001 in parallel, then the compatibility
spike. Do not add docking, persistent draft storage or arbitrary native windows
until the first slice passes its gates.


### Agora inline-unlock acknowledgement follow-up (2026-10-19)

P095-004 retains an unqualified integration boundary: the initial P035 full
collector observed HTTP 423 from the presentation-context fence after the Agora
compose handler unlocked a protected participant key during submission. The
context fence must continue rejecting stale/foreign context; investigate a
trusted owner acknowledgement for this explicit transition without granting
module-controlled authority. Determine whether the publication already happened
before its acknowledgement was discarded, and pin retry/idempotency behavior.
The original incomplete P035 collector remains private retained evidence.

P035's three UI history-authoring samples explicitly unlock through the host
before preview. Their eventual transport/recovery qualification does not close
this inline-unlock acknowledgement gate. The owning implementation contract is
`node:node-ui/src/presentation_context.rs`; Node's
`agora-relay-matrix/docs/ROOM-RECOVERY.md` records the observed boundary and scope.
