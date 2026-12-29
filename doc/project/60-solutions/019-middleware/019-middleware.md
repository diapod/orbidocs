# Middleware

Based on:

- `doc/project/40-proposals/019-supervised-local-http-json-middleware-executor.md`
- `doc/project/40-proposals/080-multiplexed-middleware-channel-executor.md`
- `doc/project/40-proposals/020-bundled-python-middleware-modules.md`
- `doc/project/40-proposals/027-middleware-peer-message-dispatch.md`
- `doc/project/40-proposals/036-memarium.md`
- `doc/project/40-proposals/042-inter-node-artifact-channel.md`
- `doc/project/40-proposals/044-host-owned-generic-module-store.md`
- `doc/project/40-proposals/045-sensorium-local-enaction-stratum.md`
- `doc/project/40-proposals/048-sensorium-os-connector-action-classes.md`
- `doc/project/40-proposals/049-json-e-middleware-transformer-executor.md`
- `doc/project/40-proposals/053-raw-signal-access.md`
- `doc/project/50-requirements/requirements-010-middleware-executor.md`
- `doc/project/50-requirements/requirements-011-dator-arca-contracts.md`
- `doc/project/60-solutions/013-raw-signal-access/013-raw-signal-access.md`
- `doc/project/60-solutions/015-host-owned-module-store/015-host-owned-module-store.md`
- `doc/project/60-solutions/016-bounded-local-server-runtime/016-bounded-local-server-runtime.md`
- `node/middleware/README.md`

Related schemas:

- `workflow-envelope`
- `middleware-decision`
- `middleware-init`
- `middleware-module-report`
- `local-input-invoke.v1`
- `peer-message-invoke.v1`
- `peer-message-observe.v1`
- `service-dispatch-request`
- `service-dispatch-response`
- `service-offer-publish-request`
- `participant-service-offer-publish-request`
- `catalog-local-query-request`
- `peer-message-dispatch-request`
- `peer-session-establish-request`
- `artifact-read-request`
- `artifact-write-request`
- `notify-emit-request`
- `capability-passport-issue-request`

## Status

Implemented MVP, with active extension points.

Related UI design with a bounded implementation checkpoint (2026-10-18):
[P095: Node UI Interaction Layer](../../40-proposals/095-node-ui-interaction-layer.md)
preserves module-owned HTML surfaces while keeping shared interaction controllers
and shell targets host-owned. It grants no new executable UI or native authority
to middleware packages.

`Proposal 027: Middleware Peer-Message Dispatch` is closed in this solution.
The implemented slice includes built-in capability schema presentation with
middleware fallback for valid unknown schema refs, terminal
`schema-unavailable` fallback, and out-of-process phase/post-chain observer
registration through `middleware-module-report`.

Hard-MVP closure note: the extension points described here are deliberate
future growth seams, not missing MVP runtime. The Node reference implementation
has the host-owned lifecycle, readiness, dispatch, claimed-route, host
capability, observer/audit, raw-signal, and schema-presentation surfaces needed
by the current hard-MVP stories. New executor classes or richer module-specific
operator products should be tracked by their owning proposals rather than
holding the common Middleware solution below `done`.

Post-MVP transport evolution is tracked by Proposal 080 and is complete through
`P080-033`: the checked product-listener inventory, strict channel schemas, shared
bounded WebSocket listener, supervisor integration, transport-neutral dispatch,
lifecycle and dependency recovery, operator inspection, bundled migrations, and
fail-closed legacy retirement are live. All 18 bundled modules use `channel_json`;
eight independently owned product HTTP APIs remain. This extension does not reopen
the completed hard-MVP middleware contract.

## Purpose

Middleware is the Node extension-host layer. It lets a local daemon attach
operator-owned, bundled, in-process, declarative, or supervised behavior without
turning protocol truth, storage guarantees, or host authority into module
folklore.

Middleware is not one fixed web-style interceptor stack. It is a hosting fabric
with several explicit hook surfaces:

- transport lifecycle hooks,
- claimed local routes,
- peer message dispatch,
- broadcast hooks,
- role and service dispatch,
- host capability calls,
- observer/audit surfaces,
- host-owned trace and raw-signal preservation.

The host owns lifecycle, dispatch, validation, capability gates, and failure
semantics. Middleware contributes behavior through declared input chains,
claimed routes, executor configuration, module reports, and explicit host
capability calls.

## Scope

Planned catalog consumers:
[P028 descriptor acquisition](../../40-proposals/028-service-schema-catalog.md#cross-node-descriptor-acquisition)
and [P029 template sharing](../../40-proposals/029-workflow-template-catalog.md#cross-node-template-sharing)
reuse this solution's hosted-service/catalog declarations and S023 AD
send/acceptor seams. A module's local catalog query is not artifact delivery.
Remote imports enter a schema-specific authoritative domain acceptor and remain
inert until the ordinary owner explicitly validates/activates them. Do not create
catalog-specific peer listeners, download workers or middleware-chain admission
fan-out. P028-001–003 and P029-001–003 own the planned work and acceptance evidence.

This solution defines the common middleware model used by Node-attached
extension mechanisms.

It includes:

- input chain names and hook meaning,
- executor classes,
- module init/report semantics,
- host-owned lifecycle and readiness,
- claimed local route dispatch,
- peer-message and broadcast dispatch,
- observer/audit hooks,
- host capability bridge usage,
- module-local durability through the host-owned module store,
- raw signal and component path trace semantics,
- operator UI extension expectations.

It does not define:

- concrete Python or Rust module internals,
- one global ordering for every possible module,
- public federation trust semantics,
- capability passport semantics themselves,
- Memarium, Sensorium, Dator, Arca, or Agora internals beyond their middleware
  attachment points.

## Model

An Orbiplex middleware module is a hosted extension participant.

It may be:

- an in-process Rust handler compiled into the daemon,
- a declarative `json_e` or `json_e_flow` transformer,
- a bounded command/stdio executor,
- an unmanaged local HTTP JSON endpoint,
- a supervised local HTTP JSON service,
- a supervised multiplexed channel service,
- a bundled module distributed with Node,
- an operator-installed module package with UI assets and route claims.

The daemon sees every variant through host-owned contracts:

- init/report,
- input-chain registration,
- invoke envelope,
- response/decision validation,
- host capability grant,
- trace and audit event.

The preferred design rule is: use the least powerful executor that can express
the behavior. A JSON transformation should not become a supervised service only
because it is convenient. A long-lived connector should not become an in-process
core handler only because that is faster to write.

Domain organs may use middleware modules without turning those modules into
organ-specific plugins. [Sensorium](../030-sensorium/030-sensorium.md) is the
reference case: `sensorium-core` is the Sensorium mediator/organ boundary, while
`sensorium-os` is a separate connector middleware module with its own action
catalog. A connector action is not a middleware module; it is an operation
declared by a connector and mediated by the organ's public capability surface.

JSON-e Flow uses different vocabulary. The `json_e_flow` engine is an executor
backend; each concrete flow configuration is treated as one operational
middleware component. It is not a Sensorium-like organ and it does not mediate a
family of connectors.

The same distinction applies to pure `json_e`. `json_e` and `json_e_flow` are
mechanisms; the registered definition is the middleware component. A flow or
template config is therefore a thin middleware instance with its own identity,
bindings, limits, trace surface, operator status, and lifecycle, even when the
code executing it is the shared daemon-hosted JSON-e executor.

P091's scoped 2026-10-23 implementation connects an existing node-file Flow
instance's `limits.max_flow_steps` to shared configuration resolution and exact
native executor consumption. The original file loader supplies host-only origin
metadata; package-owned and programmatic profiles keep their existing owners
and are not implicitly migrated. A managed source refusal cannot select a
legacy profile. Redacted operator save/reset uses the shared temporal writer;
separate process restart and durable instance/resolution/generation ACK precede
an Active claim. Neither save nor inspection runs a workflow or renews authority.
The proof uses actual bounded native execution, not a model or hardware run.
Other settings, generic controls, installed/supervised Python migration and full
UI/platform acceptance remain open. See
`node:configuration-flow/README.md` and
`node:docs/audits/P091-FLOW-FILE-TO-CONSUMPTION-2026-10-23.md`.

P091's supervised Arca startup pilot (2026-10-23) additionally resolves the one
`catalog_peer_max` facet from ordinary files, privately provisions before channel
creation and confirms actual Python consumption through the existing authenticated
P080 read edge and channel-only receipt. Only the host's durable exact
instance/resolution/generation ACK supports current consumption, independently
of component readiness. Save/reset and explicit component restart are separate;
reads and receipts cannot run workflows or renew authority. Managed refusal has
no legacy fallback. The 16 KiB carrier, explicit compatibility profile and one
public address do not complete installed-helper delivery, other Python owners
or live Arca definition/run migration. Candidate-bound browser/WebView evidence
and limits are recorded in
`node:docs/audits/P091-ARCA-MANAGED-CATALOG-2026-10-23.md`; whole P091 remains
partial.

Observed Flow results carry host-owned provenance outside template values
(P090-006d). The opt-in P090-006d1 recovery checkpoint journals exact call
sources before aggregation, pins the admitted invocation/configuration and
clock, and reuses committed sources after interruption. An unresolved dispatch
intent never grants permission to invoke again. Current authority is required
before new effects; decision-offer and deferred-operation continuation need
their own adapters. This is scoped source recovery, not generic exactly-once
execution. See the Node integration contract:
`node:docs/integration/middleware/MIDDLEWARE-RESULT-PROVENANCE.md`.

## Package And Config Files

Layered config directories and signed middleware package artifacts ignore
generated/editor entries before parsing or hashing:

- names starting with `.`, `~`, or `__`,
- names ending with `~`,
- files ending in `.bak`, `.temp`, `.tmp`, `.cache`, or `.pyc`,
- directories named `tmp`, starting with `_tmp`, or starting with `__`.

This is part of the package-signature contract. Runtime by-products such as
Python `__pycache__/*.pyc` files, editor backups, and scratch trees do not
change the semantic package artifact. Real package/config files remain inside
the signed surface and still make the sidecar stale when changed.

### Standard Files And Directories

The middleware host uses two separate trees under a node data directory. They
must not be treated as interchangeable.

```text
<data-dir>/
  control/
    middleware-settings.json
  middleware/
    <module-id>/
      config/
      data/
      bind
      pid
      authtok
  middleware-packages/
    <package-id>/
      middleware.package.json
      config/
      ui/
      ui-op/
      actions/
      lib/
      .signatures/
```

`<data-dir>/control/middleware-settings.json` is the existing host-owned protected
decision source, separate from middleware package and ordinary configuration
fragments. P091's 2026-10-18 amendment records `operator-decision-wins`, sparse
new decisions and protection of `legacy-unattributed` entries; implementation
and migration evidence remain separately tracked. A seeded `enabled` value is
an ordinary declaration and cannot establish operator consent. Suppressing
runtime eligibility must not block preparation of package/factory
`50-<module>.json` fragments or trigger process startup.

Factory `seed_config` retains whole-object/disabled behavior when the optional
`seed_config_pointers` is absent. With true, the list selects module-relative
RFC 6901 values and required parent objects; an empty list creates no file.
Reject a list with false/absent `seed_config`, malformed or missing pointers,
duplicates, overlaps and traversal into array elements before writing. Objects
and arrays may be selected whole. Remove materialization metadata from runtime
and seed content. The host owns authorized create-only materialization through
the shared writer: existing configured modules or seed files are preserved,
deleted fields are not refilled on update, and disabled modules may be seeded
without starting. See
[the P091 amendment](../../40-proposals/091-file-backed-configuration-and-explainable-composition.md#adopted-service-control-delivery-amendment-2026-10-18)
and [Node delivery contract](https://github.com/diapod/node/blob/master/docs/integration/configuration-service-control.md).

Omitted values in newly published selective sources inherit factory values;
an omitted `enabled` must not acquire historical implicit-module opt-in meaning.
The host retains the source/address profile `explicit-enabled-inheritance:v2`
in the publication fact, outside configuration JSON, through later ordinary
edits. Unregistered historical declarations keep their named legacy behavior.
This profile is neither a writer permission nor consent, and cannot regenerate
deleted fields. An unfinished seed publication has an explicit bootstrap
recovery operation, classified before ordinary daemon configuration is loaded;
recovery does not start the module.

`<data-dir>/middleware/<module-id>/` is the node-owned active runtime home for
one concrete module instance. It is writable by the host and, where explicitly
granted, by the module.

- `config/` contains active local configuration for that module instance:
  operator-edited fragments, generated active config, detached signature
  sidecars, and other node-owned configuration artifacts. It is the right place
  for configuration that changes because this node's operator changed runtime
  policy.
- `data/` contains module-owned durable runtime state, caches, local databases,
  offer stores, checkpoints, or projections.
- `bind` records the current local endpoint only for an independently retained
  product HTTP listener; channel-only modules do not create it.
- `pid` records the currently supervised process id when a module is running as
  a child process.
- `authtok` and similarly named token files are host-owned local credentials.
  They are runtime material, not package content.

`<data-dir>/middleware-packages/<package-id>/` is an installed package artifact.
It is conceptually read-only after install, except for package upgrade,
reinstall, or detached signature writes under `.signatures/`.

- `middleware.package.json` is the package manifest and declares package
  identity, contributed modules, UI surfaces, and config fragments.
- `config/` contains package-shipped declarative config fragments. These are
  factory/package fragments, not mutable runtime config. They are included in
  the package hash/signature surface. Changing them means the package artifact
  changed and must make the package sidecar stale.
- `ui/` contains host-rendered HTML(X) fragments and static assets consumed by
  Node UI.
- `ui-op/` contains operator-surface declarations, examples, notes, and
  metadata that a live module may mirror through `middleware-module-report`.
- `actions/` contains package-shipped scripts or action assets, when the
  package exists to extend an executor such as Sensorium OS.
- `lib/` contains package-shipped helper libraries. A supervised module may
  prefer host-provided libraries when the host exposes them, but vendored
  helpers remain package content.
- `.signatures/` contains detached host/operator signatures for the package
  artifact. Signature files are excluded from the signed package hash so the act
  of signing does not mutate the artifact being signed.

The boundary is deliberately strict:

- package `config/` is source material for activation and merge;
- runtime `middleware/<module-id>/config/` is active node configuration;
- effective runtime config is a projection assembled by the daemon and should
  not be written back into package config fragments;
- operator-managed sidecars authorizing effective configuration live in the
  active runtime configuration area, not in the package-shipped config tree.

### Participant entry declarations (P098-002b)

The Alpha package reader recognizes `middleware.package.v2`. This is a local
manifest revision inside the existing whole-package artifact. The signature
covers the complete manifest, including all participant metadata. Modifying
an entry invalidates the package approval. The artifact and signature
domains retain their existing purpose. A v1-only installation must skip or
refuse the new package. Version 1 remains operator-only. New readers reject
a reserved `participant_entries` field on v1, even an empty or null one.

The v2 reader admits at most 1 MiB, 65,536 JSON nodes, 64 levels and
65,536 bytes per string under the P091 object admission rules, including
duplicate rejection before mapping. The host bounds acquisition of either
revision at 1 MiB per regular manifest and refuses a linked manifest or
package directory. Existing host fields retain their original semantics.
Only a package directory with the ordinary artifact manifest can contribute
participant candidates. Host-specific narrower package profiles such as
P096 instance selection and known Sensorium capsules retain their v1 checks.

The optional top-level `participant_entries` array is closed at 64 entries.
Absence or an empty array contributes none. Each element has exactly the
following required fields. No action, participant identifier, grant,
private context, URL or executable content has a field in this contract.

| Field | Admission |
|---|---|
| `entry_id` | Unique dotted name, at least two segments, at most 96 ASCII bytes. |
| `surface_id` | One segment naming exactly one of this same manifest's `ui_surfaces`. |
| `suggested_category` | One segment. Placement follows the current P091 navigation declaration. |
| `order` | Integer from 0 to 65535. |
| `audience` | Literal `participant`. This requests a boundary check and carries no authority. |
| `label`, `description` | Each has exactly `pl` and `en` plain text, at most 80 and 240 UTF-8 bytes per language respectively. |

A segment matches `[a-z][a-z0-9-]{0,31}`. Text follows P098 navigation
constraints. The host renders it as escaped text. A nonempty section
requires a package and module identity, each up to 96 bytes of dot-separated
segments, and at most 64 local surface declarations with unique segment IDs.
Reject the complete section on any invalid entry. The surface reference
does not authorize using an operator mount, rendering a module template
or disclosing a manifest to a participant.

Package discovery retains candidates separately from operator navigation.
The Node UI bounds the complete scan at 64 participant entries across
packages before deduplication. On overflow, unreadable packages or invalid
manifests, it withholds all participant candidates for that scan. Operator
diagnostics identify the refusal without printing participant copy.
A collision of package, surface or entry ownership cannot select the first
loaded candidate. Fail closed on ambiguous candidates until a fresh complete
scan. Installation is distinct from authenticated package admission, explicit
module instance selection, current participant authorization and execution.
The live host must match the signed package and surface, validate current
owner and occurrence identities, and use the P080 participant channel
contract before any rendering or invocation. Never infer that contract from
an operator report. These are design requirements. Delivery and evidence
are tracked in [P098](../../40-proposals/098-alpha-ui/delivery-plan.md).

## Hook And Dispatch Map

This diagram is the middleware analogue of a netfilter hook map. It does not
show one mandatory flow. It shows the legal hook points and the places where a
message may be handled, transformed, observed, forwarded, or routed into a host
capability.

```mermaid
flowchart TB
  classDef hook fill:#f3ead7,stroke:#7a5a21,stroke-width:1px,color:#1f1a12
  classDef host fill:#e6f0ef,stroke:#2e635f,stroke-width:1px,color:#10201f
  classDef module fill:#edf0fb,stroke:#475d9c,stroke-width:1px,color:#101526
  classDef store fill:#f4edf7,stroke:#725078,stroke-width:1px,color:#201123
  classDef terminal fill:#f7eeee,stroke:#8a4848,stroke-width:1px,color:#271010

  Input["External or local trigger"]:::host
  Raw["Dispatch trace context\ncausality_id, component_path[], optional raw_signal"]:::host
  PreInput{{"pre-input"}}:::hook

  Input --> Raw --> PreInput

  PreInput --> LocalIngress{"Local HTTP request?"}:::host
  PreInput --> PeerIngress{"Peer message?"}:::host
  PreInput --> BroadcastIngress{"Broadcast event?"}:::host
  PreInput --> WorkflowIngress{"Role/service task?"}:::host

  LocalIngress --> ClaimedRoute{"claimed local route\n/v1/enact/*"}:::hook
  LocalIngress --> InboundLocal{{"inbound-local\ngeneric chain"}}:::hook
  ClaimedRoute --> RouteOwner["exclusive route owner module"]:::module
  ClaimedRoute --> Local503["503 if claimed owner not ready"]:::terminal
  RouteOwner --> LocalResponse["local HTTP response"]:::terminal
  InboundLocal --> LocalDecision["middleware decision\ncontinue/respond/drop/route"]:::module

  PeerIngress --> InboundPeer{{"inbound-peer"}}:::hook
  InboundPeer --> BuiltInPeer["in-process protocol handlers\ncapability, schema, ledger"]:::host
  InboundPeer --> SidecarPeer["out-of-process peer handlers\nchannel_json or explicit product adapter"]:::module
  BuiltInPeer --> PeerOutcome{"handled/respond/passthrough"}:::host
  SidecarPeer --> PeerOutcome

  BroadcastIngress --> InboundBroadcast{{"inbound-broadcast"}}:::hook
  InboundBroadcast --> BroadcastDecision["broadcast middleware decision"]:::module

  WorkflowIngress --> RoleDispatch["role/service dispatch"]:::host
  RoleDispatch --> JsonEFlow["json_e_flow"]:::module
  RoleDispatch --> SupervisedRole["supervised role module"]:::module
  JsonEFlow --> HostCalls
  SupervisedRole --> HostCalls

  LocalDecision --> HostCalls["host capability bridge"]:::host
  PeerOutcome --> PreSend{{"pre-send"}}:::hook
  BroadcastDecision --> PreSend

  HostCalls --> Signer["signer.*"]:::host
  HostCalls --> Sealer["sealer.*"]:::host
  HostCalls --> Memarium["memarium.*"]:::host
  HostCalls --> ModuleStore["module store"]:::store
  HostCalls --> Artifacts["module artifacts"]:::store
  HostCalls --> Notify["operator notifications"]:::host
  HostCalls --> Catalog["offer/catalog query and publish"]:::host
  HostCalls --> ArtifactDelivery["artifact-delivery.*\nroutes, deliveries, admissions"]:::host
  HostCalls --> InacDirect["inac.*\ndirect artifact channel"]:::host
  HostCalls --> PeerDispatch["peer.message.dispatch\npeer.session.establish"]:::host
  HostCalls --> PassportIssue["capability.passport.issue"]:::host
  ArtifactDelivery --> InacDirect
  ArtifactDelivery --> AgoraPublish["Agora publish adapter"]:::host
  InacDirect --> PeerDispatch

  PreSend --> Egress["peer/local/broadcast egress"]:::terminal
  PreSend --> Drop["drop or deny"]:::terminal
  Egress --> Audit{{"audit"}}:::hook
  Drop --> Audit

  PreInput -. "phase observer" .-> Observers["phase observers"]:::module
  InboundPeer -. "phase observer" .-> Observers
  PreSend -. "phase observer" .-> Observers
  Audit --> PostChain["post-chain observers"]:::module
  PostChain --> Trace["trace/middleware\ncomponent_io_trace summaries"]:::store
```

## Input Chains

Middleware modules register interest through transport-defined input chains.
The known chain names are:

| Chain | Meaning | Typical use |
|---|---|---|
| `pre-input` | First host-owned pass before the request enters a concrete dispatch family. | Local policy, redaction, normalization, raw-signal preservation. |
| `inbound-local` | Local HTTP request dispatch, including `/v1/enact/*` claimed routes and generic local request hooks. | Operator/local app extension surfaces. |
| `inbound-peer` | Peer message dispatch after network/session decoding. | Capability presentation, offer catalog, artifact channel, peer workflow messages. |
| `inbound-broadcast` | Broadcast event hook. | Broadcast moderation, annotation, local policy. |
| `pre-send` | Last mutation/decision point before peer/local/broadcast egress. | Response shaping, metadata, deny/drop. |
| `audit` | Post-dispatch audit surface retained for compatibility. | Audit sinks and legacy observers. |

New consumers should prefer phase observers and post-chain observers for
visibility. Dispatch handlers may short-circuit; observers are meant to see
what happened even when a handler claimed the message.

Out-of-process peer observers register either with
`input_chains[].observer = true` for `pre-input`, `inbound-peer`, or
`pre-send`, or through `observe_chains[]` for those same phase observers plus
`post-chain`. The daemon invokes them with `peer-message-observe.v1` through a
bounded fire-and-forget queue. Observer failures are diagnostics; they do not
alter dispatch.

## Executor Classes

| Executor class | Power level | Host contract |
|---|---:|---|
| in-process handler | High, host-trusted | Rust trait object, no HTTP serialization. |
| `json_e` | Low | Pure JSON transformation, host-validated output. |
| `json_e_flow` | Low/medium | JSON-e renders step inputs; host executes declared effects. |
| `nse_rhai` | Medium | In-process scripting for bounded policy logic. |
| `command_stdio` | Medium/high | One-shot command process with bounded input/output. |
| `local_http_json` | High | Unmanaged loopback HTTP adapter. |
| `http_local_json` | Retired | Unsupported historical supervised loopback executor. Config and package manifests naming it fail before effects; no runtime or schema remains. |
| `channel_json` | High | Preferred supervised module executor: strict contracts, bounded session/correlation core, shared WebSocket listener, supervised Python runtime, lifecycle, fairness/cancellation, module HTTP/UI bridge, operator facts, and bundled cohorts. Intentional product HTTP listeners remain separate domain surfaces. |

The executor class is not the authority boundary by itself. Authority comes
from host-owned grants: module authtok, capability passport, local config,
dispatch gate, schema validation, timeout, size limits, and audit policy.

### Proposed direct-copy decisions {#f2f-flow}

For [P042-F2F-005](../../40-proposals/042-inter-node-artifact-channel.md#f2f-disposition)
reuse a registered JSON-e Flow instance with an explicit input projection,
bounded render and respond steps and empty `allowed_calls`. Its local
output has the same contract as the static choice. Validate both in
the domain acceptor. Keep owner resolution, grant checks, quota, writes
and release in host services. In F2F03 compare both choices and reject
a missing instance, forbidden call or invalid response before any write.
This profile adds no general storage capability to AD admission.

Use the frozen [P042-F2F-005 probe plan, revision 1](../../40-proposals/042-inter-node-artifact-channel/f2f-disposition-probes.md#revision-1).
Load the [FD01 executor fixture](../../40-proposals/042-inter-node-artifact-channel/f2f-disposition-probes.md#flow)
through `JsonEFlowExecutor`. Supply only the minimal invocation before
applying `context_projection`. Restrict steps to render and respond.
Check `allowed_decisions`, extra grants and host values independently
of `allowed_calls`. In [FD02](../../40-proposals/042-inter-node-artifact-channel/f2f-disposition-probes.md#fd02)
reject a direct AD result even if the generic Flow acceptor would
decode it. Inspect internal step traces and error paths in FD10.
Sampling settings alone cannot protect the evaluator's input.
In the [F2F03 fixture](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-baseline.md#fixtures)
invoke the evaluator only within the exact local-copy owner. Neither
a Flow output nor sender metadata can supply the verified grant,
declare protocol support or authorize replay.

Use recorded [P065 decisions](../../40-proposals/065-local-relationship-layer/f2f-policy-baseline.md#rules)
for P042-F2F-005. It can run independently. In
[P065-F2F-003](../../40-proposals/065-local-relationship-layer/f2f-policy-probes.md#controls)
exercise the host that produces those decisions. Compare only the
bounded output. A host refusal stops both paths. In F2F03
give the template only permitted purpose, outer kind, length and
bounded policy outcomes. In F2F09 reverse group order and lower a cap.
Both paths must see the same effective constraint without receiving
contact IDs, memberships, grant bytes or the underlying counters.

Use [FI03](../../40-proposals/042-inter-node-artifact-channel/f2f-admission-integration.md#fi03)
to repeat FD01 and FD02 with the real policy and storage owner.
Change the registered template under the same name during staging.
The host must detect the revision change before commit. Compare
the effective target and hold with the static control, including
the shorter duration.

### Multiplexed Channel Direction

P080's active channel uses V2 hello, acceptance, frame and host-capability-call
contracts. Unchanged payloads retain their own versions; historical V1 schema
validation is not live fallback. An optional `response/schema` selects an exact
successful representation, not capability identity or authority. Unsupported
selection refuses before dispatch and a mismatched product is not accepted.
The host composition layer owns domain projection. Supervised module inference
grants are operator-owned, restart-bound configuration, using the same bounded
grant contract as JSON-e Flow; reports cannot create authority.

Proposal 080 defines `channel_json` as the supervised module transport. One shared
loopback WebSocket listener is host-owned;
each supervised module initiates one authenticated session and receives independent
logical calls correlated by request id. Existing invoke payloads, decisions, module
reports, hooks, and host-capability gates remain authoritative.

The session is not a grant and is not a durable work queue. Disconnect fails
in-flight calls with typed retryability; domain retries still require their existing
idempotency or Deferred Operation contracts. Public, peer-facing, browser-facing, or
provider-facing product listeners remain outside executor-listener removal, but their
host lifecycle and middleware attachment still migrate to the channel. Node UI
reaches channel-backed `server-html` surfaces through a daemon-owned bridge rather
than by learning module transport endpoints.

The transport-free `middleware-channel-core` validates synchronized contracts through
the Node schema gate and owns limit, identity, direction, sequence, in-flight, and
correlation invariants. The implemented runtime layers add one bounded shared
WebSocket listener, per-launch file-backed credentials, schema-gated init/report,
heartbeat readiness, bounded reconnect, supervised shutdown, and a reusable Python
client. The daemon consumes `middleware_channel_services`, owns one channel
supervisor, resolves declared service types to channel targets, and provisions
modules through the existing host-capability admission boundary. The complete
bundled cohort contains all 18 factory modules. Model-runtime can bind a `runtime/ref` to a channel
module id and declared invoke path while retaining host-owned model selection,
policy, and response validation; Story-005 verifies invocation plus
stop/non-routable/restart without a per-adapter listener. Bundled factory data names
the executor and whether a product listener remains. Host-only modules allocate no
ports. Agora, Arca, Attestation, Contact Catalog, Dator, Messaging, Recovery, and
Whisper retain independently authenticated product listeners; their host lifecycle
and middleware dispatch still use `channel_json`. The checked inventory requires a
unique loopback endpoint for each retained listener. The supervisor owns its stable
local bearer at `<middleware_home>/authtok`, passes the token-file path and header
name separately, and keeps that product credential distinct from the per-launch
channel credential. Reconnect-grace exhaustion or a failed application-heartbeat
proof terminates and cleans the current child before bounded restart policy applies.

Module-to-host channel calls carry an explicit `operation`. `invoke` enters the
ordinary capability dispatch path. `lookup` is restricted to an empty
`host-capability-routing-request.v1`, reuses the host-owned routing read model,
and never executes the provider. Missing local providers remain explicit `404`
lookup data, which preserves thin-node discovery semantics without a silent
transport or authority fallback.
Channel-owned mixed modules publish a `bind` marker only for a real retained product
listener and remove it on shutdown; channel-only modules publish no bind marker.
The retired `http_local_json` supervisor, routing fallback, runtime contract, schema,
and compatibility projection are removed. Daemon config, persisted settings, loose
config artifacts, and package manifests naming the retired executor are rejected
before effects with migration guidance. Product HTTP listeners remain separate from
this host-transport retirement, and no legacy config is silently reinterpreted.

### Component Composition and Recovery

Supervised channel components may carry one
`middleware-component-contract.v1`. `provides[]` and `requires[]` bind capability
refs to canonical contract digests, while `effects` is keyed by unique effect id and
inherits ownership from the enclosing component. The daemon rejects missing,
mismatched, incorrectly pinned, ambiguous, unknown, or cyclic composition during
preflight. `optional` tolerates complete capability absence, not an incompatible
present provider. Runtime lifecycle uses the resulting deterministic graph:
providers start first, dependents stop first, and operator stop/restart acts on the
affected subgraph rather than one arbitrary executor.

V1 deliberately carries no per-effect ordering or deadline fields. Lifecycle order
derives only from the exact `requires[]` graph, while execution deadlines remain
owned and enforced by the selected executor or runtime contract.

Provider loss is an explicit `dependency_unavailable` transition. New routing is
withdrawn before bounded shutdown, and a dependent resumes only after all exact
requirements are observed ready again. Starting a process does not declare it ready.
Reconciliation has its own daemon schedule; health/status reads do not mutate the
lifecycle. Operator lifecycle receipts enumerate the ordered component closure that
was started, stopped, or restarted. This differs from `operator_stopped`, which
expresses intent and is not auto-recovered by reconciliation.

The bounded graph is rebuilt from current declarations rather than cached. This is a
deliberate authority-safety choice: config and contract revisions cannot leave stale
dependency edges active in memory.

HTTP supervisor construction refuses the whole snapshot if any configured executor
cannot be materialized. Runtime hot-apply stages replacement states and publishes the
runtime plus contract snapshots under one lifecycle guard, so reconciliation cannot
act on a half-applied graph revision.

After bounded channel-child shutdown, the supervisor idempotently removes its PID,
launch-token, and product-listener `bind` runtime markers. Cleanup remains complete
even when forced termination prevents module-language finalizers from running.

The same contract classifies effects as `ephemeral-revertible`,
`transactional-withheld`, `compensatable`, or `irreversible-external`. Imperative
disposers are admitted only for typed host-local resources; transactional and
compensatable effects require durable, external, or federated scope. Durable and
federated effects retain their history and recover through journal replay,
tombstones, supersession, or compensation; local deletion is not represented as
remote undo.

## Module Init And Report

Supervised and attachable modules report themselves to the daemon after
readiness. The report is the host's local registry input.

The report may declare:

- an optional descriptive `adapter_manifest` for model-runtime adapters; the
  middleware schema admits the data, while Inquirium/model-runtime remains the
  semantic validation authority,

- module identity and description,
- module role,
- input chain subscriptions,
- observer subscriptions,
- local route claims,
- host capability handler registrations,
- workflow-kind handlers,
- service types handled,
- published offer ids,
- raw signal access requirements,
- operator UI route/template metadata.

The report grants nothing by itself. It describes a module. Actual authority is
granted through local config, module authtok binding, capability passports, and
host-owned policy.

## Claimed Local Routes

`inbound-local` supports exclusive route ownership for local HTTP paths.

Rules:

- relative route claims resolve under `/v1/enact/`,
- absolute claims must remain under `/v1/enact/`,
- only one ready module may own a `(METHOD, path)` pair,
- a known claimed route whose owner is not ready returns `503`,
- local HTTP still receives `pre-input` before the claimed owner sees the
  request.

This gives modules UI/API extension points without making the daemon know the
module's domain-specific routes.

## Planned Local Capability Guidance

[P072](../../40-proposals/072-capability-registry.md#planned-local-capability-guidance-and-controller-discovery)
owns local catalog semantics;
[P080-GUIDE-001](../../40-proposals/080-multiplexed-middleware-channel-executor.md#planned-local-capability-guidance-contributions)
owns optional provider contributions and transport conformance. Status: done
for the local GUIDE slice. Module reports accept optional `capability/guidance`,
and attach admission checks provider, exact request schema and examples. A
supervised Python module's channel report now contributes one guided and one
unguided capability to actual host list/describe; a separate direct host call
confirms handler carriage. A separate signed, operator-admitted instance now
proves report provenance through launch integrity and scoped host projection.
The configured Python channel client proves one canceled in-flight host catalog
call and one consumed late result under its existing host binding. The
supervisor-owned test verifies the successful host list response before holding
its delivery at the channel adapter; client readiness and complete observation
publication are explicit. This proves delayed delivery, not host preemption; see
`node:docs/audits/REVIEW-LOCAL-CAPABILITY-GUIDANCE-2026-10-19.md`.

Reuse existing report descriptions and `api/surface`; an optional pinned guidance
artifact belongs to an already admitted capability/provider/contract binding.
Missing guidance is valid. Admission rejects foreign or malformed bindings and
resolves content only through bounded local artifact/package access, never
arbitrary paths or URLs. The package does not acquire registration or execution
authority by supplying usage notes. A signed, operator-admitted source can
establish provenance, not a semantic review of the notes. The original
operator-configured fixture alone did not prove a signed source; the separate
independently materialized instance now supplies that evidence.

Independent instance admission binds the package, operator decision and
launched process to its reported provider identity. It does not create a
module-to-host capability binding. A configured channel module's catalog call
uses its existing authenticated host binding and the Agent's caller scope;
transport cancellation cannot grant the caller access to the result.

Use existing host-capability invocation over P080 and the common Rust/Python
clients. Routing `lookup` keeps its current meaning. No per-module prompt
executor, startup/shutdown inference hook or extra channel is introduced.
P091-GUIDE-001 now adds a host-owned, guidance-only operator overlay through the
P091 resolver and explicit plan/commit boundary. Middleware still supplies its
own optional default and never acquires operator authority from that overlay.
Focused C/H evidence is in
`node:docs/audits/REVIEW-CAPABILITY-GUIDANCE-OVERLAY-2026-10-23.md`.
P093-GUIDE-001 later adds private-package visibility; neither follow-up blocks
the first local catalog slice.

## Host Capabilities

Middleware does not receive ambient host power. Effectful operations cross the
host capability bridge.

Common surfaces include:

- signer and shared-secret operations,
- sealer operations,
- Memarium read/write/index/cache,
- module store records,
- module artifact read/write,
- operator notifications,
- offer catalog query/publish,
- peer message dispatch and peer session establishment,
- capability passport issue/presentation support,
- Sensorium directive/action invocation through Sensorium-owned surfaces.

The host may gate these calls through module authtok, caller binding, capability
passports, revocation freshness, local allowlists, timeout, and audit sinks.

`capability.passport.lookup` is a stable host capability bridge contract, not a
messaging-private helper. A hosted middleware supplies a capability id, required
scope selectors, freshness requirements, and a request timestamp. The daemon
selects only active cached passports whose typed scope matches the selectors and
whose revocation view is fresh enough. The caller receives either a usable
passport/ref or a structured refusal such as `not-found` or `revocation-stale`.
Modules must not scan passport storage directly or infer revocation freshness
from local cache presence.

## Raw Signal And Trace

Every middleware passage has a host-owned trace context:

- `causality_id`,
- `component_path[]`,
- current payload,
- optional preserved `raw_signal`,
- optional `component_io_trace[]`.

`component_path[]` is always host-owned and append-only. Raw signal and full
component I/O trace are preserved only when configured by a flow/module that may
need them. Preservation and exposure are separate:

- the host may preserve raw context internally,
- only a middleware that declared and was allowed to access it receives it in
  the projected payload,
- final results do not leak raw context by default.

See `doc/project/60-solutions/013-raw-signal-access/013-raw-signal-access.md`.

## Operator UI Extensions

Middleware modules, especially non-native modules, may provide operator-facing
UI fragments and route registrations. The built-in Node UI should not need
domain knowledge for every future module.

The host owns:

- package discovery,
- route mounting,
- template/static asset boundaries,
- auth and operator session context,
- collision handling,
- readiness/health display.

The module owns:

- UI intent,
- labels,
- templates/assets,
- module-specific operator workflows.

Package admission does not grant executable same-context UI or native authority.
The host admits a passive representation or requires a separately reviewed
isolated executable surface, as constrained by P095. Media type and HX headers
are not trust selectors: JSON/plain bodies on a UI proxy must not become active
markup in an HTML consumer. This presentation rule does not change the module's
separate domain API contract. Node's current code-coupled boundary and qualified
limits are in `node:node-ui/docs/INTERACTION-LAYER.md` and the shared P091/P095
evidence report, not inferred from the module's signature or controller name.

## Failure Semantics

Failure policy is host-defined and hook-specific.

Known classes:

- fail closed: block operation,
- fail open: record and continue,
- fallback: execute a host-defined safe default,
- retryable unavailable: surface `503` where local dependency freshness or
  readiness is the problem,
- deny/drop: explicit policy decision.

Middleware may report an error, but it does not decide final system semantics
outside the contract of the hook it is attached to.

## Out Of Scope

- Treating module reports as authority grants.
- Letting modules mutate host-owned trace fields directly.
- Public federation trust decisions for module packages.
- Durable storage of raw signal by default.
- One global order for all modules across all hook families.
- Replacing capability passports, caller binding, or dispatch gates.

## Related Capability Data

- `019-middleware-caps.edn`
