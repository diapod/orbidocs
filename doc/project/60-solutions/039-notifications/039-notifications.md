# Notifications

Based on:

- `doc/project/40-proposals/057-user-and-operator-notifications.md`
- `doc/project/40-proposals/006-pod-access-layer-for-thin-clients.md`
- `doc/project/40-proposals/009-communication-exposure-modes.md`
- `doc/project/40-proposals/013-whisper-social-signal-exchange.md`
- `doc/project/40-proposals/052-tauri-hosted-node-ui.md`
- `doc/project/60-solutions/023-artifact-delivery/023-artifact-delivery.md`

Related schemas:

- `notification.v1`
- `notification-create.v1`
- `notification-action.v1`
- `notification-action-result.v1`
- `notification-state-changed.v1`
- `notification-allow.v1`
- `notification-delivery-policy.v1`

## Responsibility maintenance M0 (2026-10-20)

The [S040 contract](../040-capability-limited-restrictions/040-safe-maintenance-contracts.md)
freezes separate future maintenance grants and recipient-bound alert references.
No live registry/policy entry or notification action/delivery is added at M0.
The host operator owner must admit current grants and resolve the actual S039
recipient; absent recipient stays pending. Acknowledgment supplies no authority.
M4/M5/Q qualification and full P051-010 alignment remain open.

## Status

Implemented MVP solution.

Operator notifications, durable queue, action execution, privacy-minimal SSE,
and user/pod-user recipient boundaries are implemented for the MVP slice.
Native desktop OS notification adapters and richer pod-user product UX remain
post-MVP presentation layers.

Responsibility maintenance is an implemented additional consumer at the
2026-10-23 M5 owner checkpoint. Its bounded domain intents and independent control
reserve feed this queue through S020. `operator:default` is the shared mailbox;
access and delivery additionally require the actual current signed operator
binding. Only the canonical operator inbox exposes these notices; general/admin
aliases, counts and SSE do not disclose them. Separate queued, delivered, opened
and acknowledged states remain distinct. Verified archive-backed retrieval permits
closed resident-metadata recovery without waiting for acknowledgment.

The separate final Q passage qualifies the named local API/UI and archive-backed
inspection paths, including recipient binding and canonical-surface isolation.
Earlier owner fixtures and tracing alone do not inherit delivery qualification.
Acknowledgment grants no maintenance, repair or participant authority. v1 remains
authoritative, all D7 components remain false and maintenance is disabled by
default. See
`node:docs/development/RESPONSIBILITY-MAINTENANCE-ALERTS-CONTRACT.md` and
`node:docs/evidence/local-accountability/2026-10-23-maintenance-shadow/passage-1/README.md`.
This fixture qualification adds no independent replica, backup, federation or
release-readiness claim.

## Date

2026-07-03

## Executive Summary

Notifications are the local attention-management layer for users and operators.
They turn node facts, middleware requests, policy decisions, and long-running
work results into durable, recipient-scoped attention items.

A notification is not an event stream, an inbox protocol, or an OS popup. Those
are delivery and presentation surfaces. The notification solution owns the
semantic queue, idempotency, recipient isolation, local policy evaluation,
schema-defined actions, and privacy-minimal state-change pings.

## Context and Problem Statement

Many Orbiplex components need to ask a human to notice something: readiness
blockers, trust remediation, failed deliveries, relevant whispers, contact
requests, and operator questions. If every component emits its own UI fragment
or event stream, attention policy becomes duplicated and unsafe.

The solution creates one local contract:

```text
domain fact / middleware request
  -> notification.create
  -> policy evaluation
  -> durable recipient queue
  -> UI/API projection
  -> optional schema-defined action
```

## Proposed Model / Decision

The daemon hosts the store and host capability, while the semantics belong to
the human-facing UI stratum. Components may request local attention, but they do
not own the UI and cannot inject arbitrary HTML.

The durable store separates mutable queue projection from append-only audit and
transaction facts. `body/input` is accepted only as transient request material;
durable rows keep title, body text, body ref, digest/redacted summary, actions,
and source references.

The queue owner refuses recognizable private ADC documents in create requests
before computing fingerprints or storing previews, action payloads or audit
facts. Recognition covers structured values and complete JSON in text fields.
The host returns `private-custody-carrier-required` for both create and legacy
emit requests.

SSE carries only `notification-state-changed.v1` snapshots: recipient id,
optional notification id, unread count, maximum unread priority, and last
changed timestamp. It never carries title, body, kind, subject, action payload,
or raw input.

## Must Implement

### Notification Contracts and Policy

Based on:

- `doc/project/40-proposals/057-user-and-operator-notifications.md`

Related schemas:

- `notification.v1`
- `notification-create.v1`
- `notification-allow.v1`
- `notification-delivery-policy.v1`

Responsibilities:

- define typed notification queue records and create requests;
- scope idempotency by `(sender/id, idempotency/key)`;
- enforce `NotificationAllow` for external middleware;
- evaluate local delivery policy before interrupting or pinging recipients;
- keep structured `body/input` transient and out of durable storage.

Status:

- `done`

### Durable Queue and Audit

Based on:

- `doc/project/40-proposals/057-user-and-operator-notifications.md`

Related schemas:

- `notification.v1`

Responsibilities:

- persist notifications across daemon and UI restarts;
- keep a temporal event log as the recovery source of truth;
- maintain a current queue projection for low-latency reads;
- keep JSONL audit as a redacted diagnostic/export mirror;
- support opened, handled, snoozed, delete, collapse, supersede, and
  idempotency conflict paths.

Status:

- `done`

### Host Capability and Legacy Bridge

Based on:

- `doc/project/40-proposals/057-user-and-operator-notifications.md`

Related schemas:

- `notification-create.v1`

Responsibilities:

- expose `notification.create` as the canonical middleware entry point;
- bind sender identity to authenticated component identity;
- adapt legacy `notify_emit` into the same queue and policy path;
- deny unknown or unauthorized sender/kind/recipient combinations fail-closed.

Status:

- `done`

### Operator and User Presentation Surfaces

Based on:

- `doc/project/40-proposals/057-user-and-operator-notifications.md`
- `doc/project/40-proposals/006-pod-access-layer-for-thin-clients.md`

Related schemas:

- `notification.v1`
- `notification-state-changed.v1`

Responsibilities:

- expose list/detail/opened/handled/snooze/delete routes;
- render operator and admin inboxes;
- expose user and pod-user scoped read/action routes with caller-binding
  isolation;
- publish privacy-minimal SSE pings and refresh read models after reconnect.

Status:

- `done` for the MVP surfaces; first-class pod-user session UX remains product
  hardening.

<a id="planned-assessment-exposure-rendering"></a>

### Local Assessment Exposure Rendering

Status: `partial`, tracked once in
[P057-014](../../40-proposals/057-user-and-operator-notifications.md#assessment-exposure-at-rendering-boundaries),
using [P026's viewer-bound projection](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#viewer-bound-api-projection).
Render assessment notices from the current admitted recipient view, not a sender's
raw verdict, title or claimed urgency. Reuse registered renderers/actions, caller
binding and sealed storage; an unavailable view never falls back to peer content.
Recheck deferred delivery and reads, including previews and future OS delivery.

Hidden peer activity must not generate per-assessment queue rows, unread-count
changes, SSE pings or version churn visible to that recipient. Existing minimal
SSE payloads do not prove this stronger property. Preserve ordinary content
arrival and admitted urgent protection as separate lanes; a protective kind cannot
smuggle ratings or popularity aggregates. Retain refusal, restart, stale-queue and
two-viewer fixtures in the common exposure acceptance. No duplicate notification
transport or UI-only redaction is needed.

The first registered `resource-assessment.v1` adapter retains an Agora-owned
subject reference and resolves the current recipient view at rendering time.
It strips old sender body/title/actions/urgency; withheld rendering creates no
queue, idempotency, rate-limit or SSE effect. These informational notices remain
polling-only and are excluded from generic unread/priority counts and the global
SSE bus even after release. Existing admitted protective paths retain their owner.
Focused store/renderer and synthetic-owner host fixtures cover this adapter;
[P026's checkpoint](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#local-pilot-evidence-checkpoint-2026-10-24)
records real common-view host/browser acceptance separately. An automatic notice
producer, recipient-partitioned event delivery and complete cross-recipient
end-to-end qualification remain open. The [review checkpoint](../../40-proposals/026-resource-opinions-and-discussion-surfaces.md#local-pilot-review-evidence-checkpoint-2026-10-24) retains one shared generic-attention exclusion policy and synthetic-owner refusal/restart tests; no producer or multi-user promotion follows.

### Schema-Defined Actions

Based on:

- `doc/project/40-proposals/057-user-and-operator-notifications.md`

Related schemas:

- `notification-action.v1`
- `notification-action-result.v1`

Responsibilities:

- render only schema-defined action widgets;
- dispatch registered action refs through daemon-owned handlers;
- reject expired, replayed, stale-version, unauthorized, or unwired actions;
- record action-submitted audit facts with bound actor identity.

Status:

- `done`

### Manual inference exchange attention surface (planned)

[P101](../../40-proposals/101-manual-inference-exchange.md) uses the existing
notification/action path to point an explicitly attending operator to a pending
inference exchange. The owner creates this request deterministically, without an
Inquirium call. Assistant-channel cards and the separate pending-work view share
the same renderer and authenticated action endpoints; neither requires a model to
start or to render an error/cancel action. Reuse Interaction Broker readiness and
completion facts rather than adding notification-owned request state.

Notification metadata and previews contain no export packet, source context or
pasted answer. Before packet display/download/copy, the owner applies the exact
export grant and acknowledgement. Copy is a separate explicit user action after
admission; there is no automatic clipboard write or browser automation. The new
response-import control is a fixed, host-owned bounded form, not an extension of
the model-selectable free-text question vocabulary. It accepts untrusted text via
the same owner endpoint used by the offline human stand-in. Import requires the
bound principal or explicit delegated scope plus normal session/CSRF protections;
notification ownership and administrative role alone cannot answer another
principal's request. The owner validates nonce, framing, version, limits and
current authority before completion; the UI renders its typed result.

| ID | Task | Status | Acceptance |
| --- | --- | --- | --- |
| S039-MEX-001 | Render attended exchange requests through existing actions | todo | Depends on P101-003/004. With no model configured, authorized operators can review the export acknowledgement, copy, import and cancel through one owner path. Foreign-principal, stale, oversized and expired submissions refuse. Packet canaries never enter notifications or previews; model output cannot request the import widget. No programmatic clipboard write precedes explicit consent and click. |

### Protected case notices (proposed Alpha integration) {#protected-case-notices}

[P113 oversight](../../40-proposals/113-federation-accountability-policies-and-delegated-sanction-authority.md#oversight)
requires separate private notices for a person affected and a reporting
party. For a pooled destination the case owner must verify the
[P112 X1 proof](../../40-proposals/112-nymosium.md#return-pool)
for that dispatch before encrypting to the person's one-use key.
Routing sees only the sealed envelope and
a one-use address. Expose no participant, nym, case or effect identifier
to that layer. Reuse the local S039 queue and recipient-bound action for
a generic prompt at the receiving end. Resolve the protected view at use.
Keep notice content, links and return material out of previews, durable
notification bodies, event streams, diagnostics and audit exports.

P051 owns confirmed receipt, objection and appeal clocks, bounded deferral
and escalation to an independent route. Dispatch, queue insertion, opening
or dismissing a prompt cannot establish receipt. The appeal window does
not start without proof of receipt from the intended recipient.
Keep filing available throughout. [Recovery before first notice](../../40-proposals/051-swarm-membership-and-reputation-bootstrap.md#pending-notice-recovery)
uses a protected action outside the notification queue.
Use the same boundary for [protected replies](../../40-proposals/051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#continuation)
after the initial route expires. P051 verifies standing and the new
destination. No key or proof enters S039. A roster prompt cannot start
a veto window. Require verified endpoint acceptance outside the queue.
For [substitute service](../../40-proposals/051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#service-checks)
P051 verifies appointment and acceptance separately. A replacement
advocate needs new service. P051 also verifies [earlier warning](../../40-proposals/051-swarm-membership-and-reputation-bootstrap/alpha-procedure-review.md#notice-proof)
for I2. Acceptance by the person's endpoint must be verified and
recorded before the triggering act. Neither an advocate nor S039
can supply that proof. Never forward the person's notice to the
advocate or infer any receipt from silence.

Keep the [sealed return pool](../../40-proposals/112-nymosium.md#return-pool)
outside S039. Eligibility forwards the same scheduled batch on normal
reconfirmation and recovery. No case-driven request, replacement
destination or pool locator belongs in a notification or its logs.

For appeal the standing verifier checks a one-use proof against the local
case. On key loss recheck continuity privately at eligibility without
revealing the case, the notice or the purpose of appeal. Require fresh
standing and a new end-to-end exchange to a fresh return key and address.
The owner issues a new authorized notice. Never forward the original
content or envelope. Under [P112 N02 and N07](../../40-proposals/112-nymosium.md#acceptance)
inspect routing and recovery views against the role matrix, including
after restart. Reject stale, reused and wrong-case proofs.

Treat compelled release as a separate incident. Notify the affected
person privately as soon as permitted, including after a deferred notice
survives restart. The case owner tracks any bar to notice and its review.
No notification action grants disclosure.

Separate acknowledgment of filing and neutral procedural closure from
a remedy receipt. In the reporting person's protected view show only
`pending`, `applied` or `corrected` for their own remedy. Consume the case
owner's confirmed execution and correction receipts. A decision alone,
an uncertain delivery or a dismissed prompt cannot establish execution.
Do not emit notices for changes in a private escalation threshold.
Under P112 N08 and P113 AP13, compare the same report with and without
earlier findings. Observe identical reporter prompts, release timing and
receipt state for the same remedy, with no sanction stage, duration or
history. Exercise wrong-recipient refusal and replay under N12 and AP15.

## May Implement

### Native OS Notifications

Based on:

- `doc/project/40-proposals/052-tauri-hosted-node-ui.md`
- `doc/project/40-proposals/057-user-and-operator-notifications.md`

Related schemas:

- `notification-state-changed.v1`

Responsibilities:

- project local notification state into native desktop notification APIs;
- preserve redaction and quiet-hours policy;
- never make OS delivery the source of notification authority.

Status:

- `deferred`

## Out of Scope

- arbitrary HTML/HTMX fragments supplied by middleware;
- cross-node notification aggregation;
- using notification action buttons as direct domain authority;
- persisting raw `body/input`;
- treating SSE as a full event replay log in MVP.

## Consumes

- node facts and diagnostic refs;
- middleware `notification.create` requests;
- local attention and authorization policy;
- recipient/caller binding state.

## Produces

- durable notification queue projections;
- notification audit facts;
- `notification-state-changed.v1` SSE payloads;
- action result records.

## Related Capability Data

- `039-notifications-caps.edn`

## Matrix recovery attention (P035-013, 2026-10-23)

The accepted additional consumer projects committed Agora recovery attention into
this queue through a host-owned, durable, idempotent source adapter. It preserves
recipient policy, metadata-only SSE, current authority and notification/task CAS.
Acknowledgment does not retry history. Only ordinary retry is batchable; explicit
gap acceptance and implausible-delay override remain single reasoned actions.
Focused qualification passed on 2026-10-23 at clean Node `885a78fd` / Orbidocs
`b16312f6`: 12 Synapse cases and five SQLite controls (four runtime, one separate
conformance), with actual queue/API/private UI, reply-loss/crash, restart and
carrier/S039 replay. The S039 guarded representation remains private; the new
redacted recovery control page separately supports no-JS preview/confirmation.
Actions preserve the originally inspected task CAS and notification version and
recheck current authority; they never replace stale revisions with fresh ones.
Identical source/legacy, extracted and fresh dual-store qualification is recorded
in `node:docs/evidence/matrix-opaque-envelope/2026-10-23-recovery-attention/README.md`.
This closes P035-013, not OS delivery, generic notification readiness or P035-014.

## Optional evidence-supervision consumer (P035-014)

The opt-in module requests notifications through the ordinary `notification.create`
and narrowly granted NotificationAllow policy. It owns a topology/freshness thread
and separate store/bundle integrity threads, stable incidents/generations and a
transactional outbox. Reading or handling an item never repairs or retires evidence.
S039 acceptance precedes outbox confirmation. Missing daemon/package availability
means no off-session alert; status/restart expose stale observations. This accepted
consumer is focused-runtime-qualified on 2026-10-23 through eleven real background/
S020/S039/UI cases, crash-after-acceptance idempotency and projection replay. See
`node:docs/evidence/matrix-opaque-envelope/2026-10-23-replica-supervision/README.md`. It
installs no permanent OS watchdog and does not change generic S039 readiness.


Independent signed instances need no legacy module HTTP credential to consume
`notification.create` through their authenticated channel. Before dispatch the
host rechecks the exact current admitted registration and delegates to the same
schema-gated notification owner. NotificationAllow remains mandatory; neither a
claimed sender nor an allow rule authenticates an unregistered module. No new
host capability, evidence-store knowledge or repair authority follows.


## Local assessment audit consumer (2026-10-30)

P026's routed queue/idempotency/transaction/event/audit populations use isolated
SQLite ownership, bounded writer quotas and terminal fences. S029 receives exact
recoverable receipts; shared transactions and stronger full-audit floors protect
the unit. Schema v7 makes the selected previous writer refuse. Deletion is logical,
not free-page/WAL/backup erasure; historical mixed JSONL is not adopted.
The [P026 stage closeout](../../40-proposals/026-assessment-dependent-context.md#local-stages-0203-closeout-2026-10-30)
pins Node `da1d14a7` / Orbidocs `127843fb`, five ordinary cases and 172 separate
component checks with 70 controls per mode/location. The capability catalog is
unchanged: this composes existing owner ports and scheduling, and adds no generic
grant-bearing operation. Historical evidence, unknown coverage, models and release
scope remain separate.
